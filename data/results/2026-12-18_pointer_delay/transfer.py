"""Use the fitted program on other folios. Replay the examples at different starts."""
from delay import (options, load, save, sample, moves, compatible, safe, lru_cache, re,
                   Counter, demo, readings, decode)
from marks import CASES, terms, accept
from direct_reader import alternatives, pr

FIXED = {9:7,12:1,14:3}
PROGRAMS = {'hold':{},'step':{0:3},'second':{0:5},'three':FIXED}


def outside(loc):
    return int(re.match(r'f(\d+)',loc)[1]) not in (40,58,80,108)


def target(p,v,program):
    action = program.get(v,0)
    return (p-1+action)%4+1 if action<4 else action-3


def walk(ws,name='three'):
    words = readings(ws)
    if not all(words):
        return
    def visit(i,p,v,route):
        if i==len(ws):
            yield route
            return
        for arm,xs,q in words[i]:
            if i and arm+1!=demo.advance(target(p,v,PROGRAMS[name]),xs[0]):
                continue
            new = (v+xs[-1]-xs[0])%17
            yield from visit(i+1,(q+1)%4+1,new,route+((arm+1,xs,new),))
    yield from visit(0,0,0,())


@lru_cache(maxsize=90000)
def number(ws,name='three'):
    return sum(1 for _ in walk(ws,name))


def unique(ws):
    if number(ws)!=1:
        return None
    r = next(walk(ws))
    return r[0][0],(r[-1][0]-len(r[-1][1]))%4+1,sum((xs for p,xs,v in r),()),r[-1][2]


def transfer(src,docs):
    counts = Counter()
    for loc,words in docs.items():
        if not outside(loc):
            continue
        if len(words)>=2:
            counts['lines']+=1
            for name in PROGRAMS:
                counts[name+'_full']+=bool(number(words,name))
        iso = [pr.wordrelation(w) for w in words]
        for i in range(len(words)-2):
            counts['sites']+=1
            ws = words[i:i+3]
            for name in PROGRAMS:
                counts[name] += number(ws,name)==1
            for name,k in [('hold',0),('second',5),('step',3)]:
                assert number(ws,name)==decode(ws,k)
            assert number(ws)==accept(terms(' '.join(ws)),FIXED)
            alts = list(alternatives(words,iso,i))
            for name in ('hold','three'):
                counts[name+'_expected']+=sum(number(x,name)==1 for x in alts)/len(alts)
            if not safe(words[i+1]):
                continue
            for start in range(i,-1,-1):
                old = words[start:i+2]
                if not all(readings(old)):
                    break
                a = unique(old)
                if not a:
                    continue
                for _,pair in moves(words[i:i+2]):
                    other = words[start:i]+pair
                    if not compatible(a,unique(other)):
                        continue
                    shared = False
                    outcome = 'open'
                    for j in range(i+2,len(words)):
                        if not safe(words[j]):
                            continue
                        x,y = [number(z+words[i+2:j+1]) for z in (old,other)]
                        if not (x and y):
                            outcome = 'recorded' if x else 'shifted' if y else 'neither'
                            break
                        shared = True
                    for policy in ('all','pair') if start==i else ('all',):
                        counts[policy+'_tests']+=1
                        counts[policy+'_'+outcome]+=1
                        if shared and outcome in ('recorded','shifted'):
                            counts[policy+'_late_'+outcome]+=1
    return dict(src=src,**{k:round(v,4) for k,v in counts.items()})


def run(out):
    docs = {src:sample(src) for src in ('zl','it')}
    examples = []
    for loc,s,t in CASES:
        original = docs['it'][loc]
        ws = tuple(s.split())
        start = next(j for j in range(len(original)) if original[j:j+len(ws)]==ws)
        assert number(ws)==1 and number(tuple(t.split()))==0
        path = next(walk(ws))
        for w,(p,xs,v) in zip(ws,path):
            examples.append(dict(loc=loc,word=w,start=p,slots=' '.join(map(str,xs)),disc=v,
                                 next_pointer=target((p-len(xs))%4+1,v,FIXED)))
        print(loc,'start',start+1,'from line start',number(original[:start+len(ws)]),
              'through line end',number(original[start:]),'full line',number(original))
    save(out/'examples.tsv',examples)
    data = []
    for src,lines in docs.items():
        rec = transfer(src,lines)
        print(rec,flush=True)
        data.append(rec)
    keys = list(dict.fromkeys(k for r in data for k in r))
    save(out/'transfer.tsv',[{k:r.get(k,0) for k in keys} for r in data])


if __name__ == '__main__':
    run(options())
