"""Move P4, clockwise and counterclockwise to every ordered trio of positions."""
from itertools import permutations, product
import numpy as np
from delay import (sample, options, save, safe, moves, readings, compatible, lru_cache, Counter,
                   allocations, load)
from transfer import outside, number
from marks import terms, next_pointer

ORDER = list(permutations(range(17),3))
ACTUAL = ORDER.index((9,12,14))
ALL = (1<<len(ORDER))-1
table = np.zeros((len(ORDER),17),dtype=np.int8)
for i,slots in enumerate(ORDER):
    table[i,list(slots)] = (7,1,3)


def pack(a):
    return int.from_bytes(np.packbits(a,bitorder='little').tobytes(),'little')


def unpack(bits):
    return np.unpackbits(np.frombuffer(bits.to_bytes(len(ORDER)//8,'little'),np.uint8),bitorder='little')


@lru_cache(None)
def ok(v,mask):
    return pack(((1<<table[:,v].astype(np.int32))&mask)!=0)


def assemble(term):
    bits = ALL
    for v,m in term:
        bits &= ok(v,m)
    return bits


@lru_cache(maxsize=60000)
def starts(ws):
    a,b = readings(ws)
    out = []
    once = multiple = 0
    for (p,xs,q),(r,ys,t) in product(a,b):
        v = (xs[-1]-xs[0])%17
        if ys[0] in (10,13):
            m = ALL if r==0 else 0
        else:
            m = ok(v,sum(1<<j for j in range(8) if next_pointer((q+1)%4,j)==r))
        if m:
            out.append(((p+1,(t+1)%4+1,xs+ys,(v+ys[-1]-ys[0])%17),m))
            multiple |= once&m
            once |= m
    return [(route,bits&~multiple) for route,bits in out if bits&~multiple]


@lru_cache(maxsize=40000)
def admitted(ws):
    # Recurse by complete words, avoiding a long Cartesian product.
    choices = readings(ws)
    if not all(choices):
        return 0
    current = {(0,0):ALL}
    for i,group in enumerate(choices):
        states = {}
        for (u,v),m in current.items():
            for p,xs,q in group:
                if i==0:
                    b = m
                elif xs[0] in (10,13):
                    b = m if p==0 else 0
                else:
                    b = m & ok(v,(1<<((p-u)%4))|(1<<(p+4)))
                if b:
                    key = (q+1)%4,(v+xs[-1]-xs[0])%17
                    states[key] = states.get(key,0)|b
        current = states
        if not current:
            return 0
    bits = 0
    for b in current.values():
        bits |= b
    return bits


def run(out):
    docs = {src:sample(src) for src in ('zl','it')}
    ledger,draws = [],[]
    for src,lines in docs.items():
        alternate = docs['it' if src=='zl' else 'zl']
        keys = ('eligible','recorded','shifted','late_recorded','late_shifted','unique_triples')
        counts = {k:np.zeros(len(ORDER),dtype=np.int32) for k in keys}
        for loc,words in lines.items():
            if not outside(loc):
                continue
            for i in range(len(words)-2):
                once = multiple = 0
                for route in terms(' '.join(words[i:i+3])):
                    m = assemble(route)
                    multiple |= m&once
                    once |= m
                if once:
                    counts['unique_triples'] += unpack(once&~multiple)
                a = words[i:i+2]
                if not safe(a[-1]) or not starts(a):
                    continue
                for delta,b in moves(a):
                    still = 0
                    for (left,x),(right,y) in product(starts(a),starts(b)):
                        if compatible(left,right):
                            still |= x&y
                    if not still:
                        continue
                    counts['eligible'] += unpack(still)
                    common = 0
                    for j in range(i+2,len(words)):
                        if not still:
                            break
                        if not safe(words[j]):
                            continue
                        tail = words[i+2:j+1]
                        x,y = admitted(a+tail),admitted(b+tail)
                        for result,w in (('recorded',x&~y&still),('shifted',y&~x&still)):
                            if not w:
                                continue
                            counts[result] += unpack(w)
                            if common:
                                counts['late_'+result] += unpack(w)
                            if w>>ACTUAL&1:
                                seq = a+tail
                                ledger.append(dict(src=src,loc=loc,pair=i+1,old=' '.join(a),new=' '.join(b),
                                    tail=' '.join(tail),common=common,result=result,
                                    agreed=int(allocations(seq,alternate.get(loc,()))),
                                    from_line=number(words[:j+1]),through_end=number(words[i:]),
                                    whole=number(words),recorded_at_pair=number(seq),
                                    shifted_at_pair=number(b+tail)))
                        still &= x&y
                        common = j-i-1
        ref = next(r for r in load(out/'transfer.tsv') if r['src']==src)
        for k,name in zip(keys,('pair_tests','pair_recorded','pair_shifted','pair_late_recorded','pair_late_shifted','three')):
            assert counts[k][ACTUAL]==int(ref.get(name,0))
        counts['net'] = counts['late_recorded']-counts['late_shifted']
        print(src, 'actual, median, match or exceed including fitted placement, ties')
        for k,v in counts.items():
            print(k,int(v[ACTUAL]),np.median(v),int(sum(v>=v[ACTUAL])),int(sum(v==v[ACTUAL])))
        for i,(p,c,d) in enumerate(ORDER):
            draws.append(dict(src=src,P4=p,clockwise=c,counterclockwise=d,**{k:v[i] for k,v in counts.items()}))
    save(out/'placements.tsv',draws)
    save(out/'decisions.tsv',ledger)


if __name__ == '__main__':
    run(options())
