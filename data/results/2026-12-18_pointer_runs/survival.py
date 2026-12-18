"""Count all permissible orderings by first failure, then sample joint totals."""
from collections import Counter
import numpy as np
from runs import datasets, FROZEN, START, options, prefix, save
from fast import histogram


DRAWS=19999


def experiment(name,docs,rule,mode,rng,orders,curves,start=START):
    model='I599' if rule else 'I594'
    keys=dict(sample=name,model=model,mode=mode)
    ns=Counter()
    observed=Counter()
    expected=Counter()
    scores=np.zeros(DRAWS,dtype=np.int64)
    whole=np.zeros_like(scores)
    varying=actual=full=0
    mean=expected_full=0.
    for (loc,pos),ws in docs.items():
        n=len(ws)
        k=prefix(ws,rule,start)
        hist=histogram(ws,rule,mode,start)
        total=sum(hist.values())
        ns[n]+=1
        observed[k]+=1
        actual+=max(0,k-2)
        full+=int(k==n)
        expected_full+=hist.get(n,0)/total
        varying+=len({max(0,x-2) for x in hist})>1
        for x,t in hist.items():
            expected[x]+=t/total
            mean+=max(0,x-2)*t/total
        if len(hist)==1:
            scores+=max(0,k-2)
            whole+=k==n
        else:
            lengths=np.array(list(hist.keys()))
            cdf=np.cumsum([t/total for t in hist.values()])
            cdf[-1]=1.
            sample=lengths[np.searchsorted(cdf,rng.random(DRAWS),side='right')]
            scores+=np.maximum(0,sample-2)
            whole+=sample==n
        if rule and (mode=='first' or name=='zl_runs'):
            orders.append(dict(**keys,loc=loc,pos=pos,n=n,reached=k,permutations=total,
                               whole=hist.get(n,0),distribution=' '.join(f'{a}:{b}' for a,b in hist.items()),
                               text=' '.join(ws)))
    for length in range(1,max(ns)+1):
        curves.append(dict(**keys,length=length,eligible=sum(t for j,t in ns.items() if j>=length),
                           reached=sum(t for j,t in observed.items() if j>=length),
                           expected=round(sum(t for j,t in expected.items() if j>=length),4)))
    return dict(**keys,n=len(docs),varying=varying,words=sum(t*j for j,t in ns.items()),
                length=sum(t*j for j,t in observed.items()),expected_length=round(sum(t*j for j,t in expected.items()),3),
                extra=actual,expected=round(mean,3),sd=round(scores.std(),3),ge=int(sum(scores>=actual)),
                le=int(sum(scores<=actual)),full=full,expected_full=round(expected_full,4),
                mean_full=round(whole.mean(),4),full_ge=int(sum(whole>=full)))


def run(out):
    docs,truth=datasets()
    save(out/'plants.tsv',truth)
    rng=np.random.default_rng(603)
    rows,orders,curves=[],[],[]
    for name,passages in docs.items():
        for rule in (FROZEN,frozenset()):
            if not rule and name in ('shuffled','planted'):
                continue
            for mode in ('first','initials','two'):
                r=experiment(name,passages,rule,mode,rng,orders,curves)
                rows.append(r)
                if mode=='first':
                    print(name,r['model'],r['extra'],r['expected'],r['ge'],r['full'],r['expected_full'],flush=True)
        save(out/'summary.tsv',rows)
        save(out/'curves.tsv',curves)
        save(out/'orders.tsv',orders)


if __name__=='__main__':
    run(options())
