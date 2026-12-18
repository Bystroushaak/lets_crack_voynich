"""Combine independent passage histograms by direct probability convolution."""
from collections import defaultdict
import csv
import numpy as np
from runs import save, options


def run(out):
    groups=defaultdict(list)
    with (out/'orders.tsv').open() as f:
        for r in csv.DictReader(f,delimiter='\t'):
            groups[r['sample'],r['mode']].append(r)
    result=[]
    for (name,mode),items in groups.items():
        score=np.ones(1)
        full=np.ones(1)
        observed=whole=always=never=0
        for r in items:
            n,t,b,k=map(int,(r['n'],r['permutations'],r['whole'],r['reached']))
            always+=b==t
            never+=b==0
            observed+=max(0,k-2)
            whole+=k==n
            p=np.zeros(n-1)
            for kv in r['distribution'].split():
                x,m=map(int,kv.split(':'))
                p[max(0,x-2)]+=m/t
            assert np.isclose(p.sum(),1)
            score=np.convolve(score,p)
            full=np.convolve(full,[1-b/t,b/t])
        for a in (score,full):
            assert np.isclose(a.sum(),1)
        result.append(dict(sample=name,mode=mode,n=len(items),never=never,always=always,
                           mixed=len(items)-never-always,observed_mixed=whole-always,
                           expected_mixed=round(np.arange(len(full))@full-always,4),
                           whole_tail=round(full[whole:].sum(),9),
                           extra_tail=round(score[observed:].sum(),9)))
    save(out/'distribution.tsv',result)


if __name__=='__main__':
    run(options())
