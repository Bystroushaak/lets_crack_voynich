"""Cross-check all three writer modes on each second and third input."""
from itertools import product
from random import Random
from bench_search import sample, outside, count, save, options, Counter, number, folio, pr, alternatives
from narrow import minimal
from guarded import guarded
from opposite import read, write
from bench_replay import text


def run(out):
    data = []
    rng = Random(1594)
    for mode, scorer in [('simple',count),('guard',guarded),('narrow',minimal)]:
        kw = {} if mode=='simple' else {mode:True}
        c = Counter()
        for arm,x,y in product(range(1,5),range(1,18),range(18)):
            groups = [[1], [10,x]+([y] if y else [])]
            trace = write(arm,groups,0,**kw)
            s = text(trace)
            n,r = read(s,0,**kw)
            assert n==scorer(s) and n>0 and (n>1 or r==trace)
            c['targeted']+=1
        for _ in range(500):
            groups = [[rng.randint(1,17) for _ in range(rng.randint(1,6))] for j in range(4)]
            groups[1]=[10,rng.choice((12,16))]+groups[1][2:]
            trace = write(rng.randint(1,4),groups,0,**kw)
            s = text(trace)
            n,r = read(s,0,**kw)
            assert n==scorer(s) and n>0 and (n>1 or r==trace)
            c['random']+=1
            c['unique']+=n==1
        print(mode,dict(c))
    for src in ('zl','it'):
        lost = []
        docs = sample(src)
        for loc,ws in docs.items():
            for i,w in enumerate(ws[1:],1):
                if w=='osh' or w.startswith('ochk'):
                    lost.append((loc,i+1,w))
        print(src,'internal osh or ochk...',len(lost),lost[:10])
        for odd in (0,1):
            c = Counter()
            for loc,ws in docs.items():
                if not outside(loc) or folio(loc)%2!=odd:
                    continue
                iso = [pr.wordrelation(w) for w in ws]
                for i,w in enumerate(ws[1:],1):
                    if w in ('daiin','dy'):
                        t = ws[i-1:i+1]
                        assert minimal(t)==count(t)
                        c[w]+=bool(minimal(t))
                        c['prefix_'+w]+=bool(minimal(ws[:i+1]))
                for i in range(len(ws)-2):
                    t=ws[i:i+3]
                    c['unique']+=minimal(t)==1
                    if not odd:
                        alts=list(alternatives(ws,iso,i))
                        c['matched']+=sum(minimal(a)==1 for a in alts)/len(alts)
            data.append(dict(src=src,odd=odd,daiin=c['daiin'],dy=c['dy'],unique=c['unique'],
                             prefix_daiin=c['prefix_daiin'],prefix_dy=c['prefix_dy'],
                             matched='-' if odd else round(c['matched'],4)))
    save(out/'narrow_test.tsv',data)
    for t in (('chal','ochaly'),('chalochaly',)):
        print(t,'old simple guard narrow',number(t),count(t),guarded(t),minimal(t))


if __name__=='__main__':
    run(options())
