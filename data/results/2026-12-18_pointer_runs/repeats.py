"""Follow-up on adjacent repetitions that can return to the same writer state."""
from collections import Counter, defaultdict
from functools import lru_cache
import numpy as np
from runs import (sample, discover, FROZEN, paths, next_arm, options, pr,
                  stable, write, save)


@lru_cache(None)
def loop(w):
    if not stable(w):
        return False
    for p,xs,q in paths(w):
        if xs[0]!=xs[-1] or next_arm((q+1)%4+1,0,xs[-1],xs,FROZEN)!=p+1:
            continue
        a,b=write(p+1,[xs,xs],0,'A')
        assert a==b and ''.join(c[-1] for c in b)==w
        return True
    return False


def evaluate(src,docs,rng):
    draws=9999
    kinds=('loop','without_ykeey','longer','other_stable')
    actual=Counter()
    expectation=Counter()
    hist=defaultdict(lambda:np.zeros(draws,dtype=int))
    records=[]
    for (loc,_),ws in docs.items():
        duplicates={w:n for w,n in Counter(ws).items() if n>1 and stable(w)}
        if not duplicates:
            continue
        for mode in ('all','initials'):
            groups=defaultdict(list)
            for i,w in enumerate(ws):
                groups[pr.split(w)[0] if mode=='initials' else '*'].append(i)
            for indices in groups.values():
                n=len(indices)
                edges=np.flatnonzero(np.diff(indices)==1)
                if not len(edges):
                    continue
                members={w:k for w,k in duplicates.items() if w in {ws[i] for i in indices}}
                if not members:
                    continue
                order=rng.permuted(np.broadcast_to(np.arange(n),(draws,n)),axis=1)
                for w,k in members.items():
                    mask=np.array([ws[i]==w for i in indices])
                    assert int(mask.sum())==k
                    observed=int(sum(mask[edges]&mask[edges+1]))
                    perm=mask[order]
                    counts=(perm[:,edges]&perm[:,edges+1]).sum(axis=1)
                    exp=len(edges)*k*(k-1)/(n*(n-1))
                    if mode=='all':
                        records.append(dict(src=src,loc=loc,word=w,loop=int(loop(w)),
                                            count=k,adjacent=observed,expected=round(exp,5)))
                    categories=['other_stable']
                    if loop(w):
                        categories=['loop']
                        if w!='ykeey':
                            categories.append('without_ykeey')
                        if len(pr.split(w))>1:
                            categories.append('longer')
                    for kind in categories:
                        actual[mode,kind]+=observed
                        hist[mode,kind]+=counts
                        expectation[mode,kind]+=exp
    data=[]
    for mode in ('all','initials'):
        for kind in kinds:
            values=hist[mode,kind]
            obs=actual[mode,kind]
            data.append(dict(src=src,mode=mode,kind=kind,observed=obs,
                             expected=round(expectation[mode,kind],4),mean=round(values.mean(),4),
                             ge=int(sum(values>=obs)),le=int(sum(values<=obs))))
    return data,records


def run(out):
    rng=np.random.default_rng(6033)
    totals,records=[],[]
    for s in ('zl','it'):
        rows,details=evaluate(s,discover(sample(s))[0],rng)
        totals.extend(rows)
        records.extend(details)
    save(out/'repeats.tsv',totals)
    save(out/'repeated_words.tsv',records)


if __name__=='__main__':
    run(options())
