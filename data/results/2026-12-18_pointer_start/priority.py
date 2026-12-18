"""Refit the two priority maps after the three fixed marks."""
from itertools import product
import numpy as np
from baseline import (options, save, sample, outside, folio, readings, FIXED, target, Counter, lru_cache)
from transfer import number
from marks import CASES
from direct_reader import pr, alternatives

BASE = '11111111'
LOCAL = '11311111'
MAPS = [''.join(p) for p in product('1234',repeat=8)]
ALL = (1<<len(MAPS))-1
TABLE = np.array([list(map(int,p)) for p in MAPS],dtype=np.int8)
MASK = {(i,p):int.from_bytes(np.packbits(TABLE[:,i]==p,bitorder='little').tobytes(),'little')
        for i in range(8) for p in range(1,5)}


def position(x,arm):
    return arm-1+(4 if x==13 else 0)


def valid(ws):
    once = multiple = 0
    for route in product(*readings(ws)):
        keep,phase = ALL,0
        for (_,xs,q),(p,ys,_) in zip(route,route[1:]):
            phase = (phase+xs[-1]-xs[0])%17
            arm = target((q+1)%4+1,phase,FIXED)
            if ys[0] in (10,13):
                keep &= MASK[position(ys[0],arm),p+1]
            elif arm!=p+1:
                keep = 0
                break
        multiple |= once & keep
        once |= keep
    return once & ~multiple


def fits(docs):
    totals = np.zeros(len(MAPS),dtype=np.int32)
    triples = Counter(ws[i:i+3] for loc,ws in docs.items() if outside(loc) and folio(loc)%2
                      for i in range(len(ws)-2))
    for ws,n in triples.items():
        mask = valid(ws)
        if mask:
            totals += n*np.unpackbits(np.frombuffer(mask.to_bytes(8192,'little'),np.uint8),bitorder='little').astype(np.int32)
    def score(i):
        return -totals[i],-MAPS[i].count('1'),i
    any_map = min(range(len(MAPS)),key=score)
    complete = [i for i,p in enumerate(MAPS) if len(set(p[:4]))==4 and '1' in p[4:] and '4' in p[4:]]
    full = min(complete,key=score)
    print('best',MAPS[any_map],totals[any_map],int(sum(totals==totals[any_map])),
          'complete',len(complete),MAPS[full],totals[full],int(sum(totals[complete]==totals[full])),flush=True)
    return totals,dict(base=BASE,local=LOCAL,best=MAPS[any_map],complete=MAPS[full])


@lru_cache(maxsize=90000)
def paths(ws,rule):
    choices = readings(ws)
    if not all(choices):
        return 0
    states = Counter({(0,0):1})
    for j,group in enumerate(choices):
        new = Counter()
        for (p,v),ways in states.items():
            a = target(p,v,FIXED)
            for q,xs,t in group:
                wanted = int(rule[position(xs[0],a)]) if xs[0] in (10,13) else a
                if j and wanted!=q+1:
                    continue
                new[(t+1)%4+1,(v+xs[-1]-xs[0])%17]+=ways
        states = new
        if not states:
            break
    return sum(states.values())


def run(out):
    data,examples = [],[]
    for src in ('zl','it'):
        docs = sample(src)
        if src=='zl':
            totals,programs = fits(docs)
            for name,rule in programs.items():
                for loc,a,b in CASES:
                    examples.append(dict(name=name,rule=rule,loc=loc,old=paths(tuple(a.split()),rule),
                                         shift=paths(tuple(b.split()),rule)))
            save(out/'priority_examples.tsv',examples)
        for odd in ((1,0) if src=='zl' else (0,)):
            by = {k:Counter() for k in programs}
            for loc,ws in docs.items():
                if not outside(loc) or folio(loc)%2!=odd or len(ws)<2:
                    continue
                iso = [pr.wordrelation(w) for w in ws]
                for name,rule in programs.items():
                    c = by[name]
                    c['lines']+=1
                    c['full']+=bool(paths(ws,rule))
                    for i,w in enumerate(ws[1:],1):
                        if w in ('daiin','dy'):
                            c[w]+=1
                            c[w+'_after']+=bool(paths(ws[i-1:i+1],rule))
                            c[w+'_possible']+=bool(readings(ws[i-1:i+1])[0])
                for i in range(len(ws)-2):
                    t = ws[i:i+3]
                    original = number(t)
                    assert original==paths(t,BASE)
                    matched = list(alternatives(ws,iso,i)) if not odd else []
                    for name,rule in programs.items():
                        c = by[name]
                        n = paths(t,rule)
                        c['triples']+=1
                        c['unique']+=n==1
                        c['lost']+=n!=1 and original==1
                        c['gained']+=n==1 and original!=1
                        c['expected']+=sum(paths(t2,rule)==1 for t2 in matched)/len(matched) if matched else 0
            for name,rule in programs.items():
                c = by[name]
                if odd:
                    assert totals[MAPS.index(rule)]==c['unique']
                rec = dict(src=src,odd=odd,name=name,rule=rule,**{k:round(v,4) for k,v in c.items()})
                if odd:
                    rec['expected']='-'
                print(*rec.values(),flush=True)
                data.append(rec)
    save(out/'priority.tsv',data)


if __name__=='__main__':
    run(options())
