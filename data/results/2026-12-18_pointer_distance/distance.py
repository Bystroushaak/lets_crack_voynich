"""One opposite-pointer mark at a slot displacement across a gap."""
from pathlib import Path
import sys
import argparse
import csv
from collections import Counter
import numpy as np

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'2026-12-18_pointer_prior'))
from endings import read, save
from prior import folio, fmt

FAMILIES=('directed','short')


def options():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=HERE)
    return p.parse_args().out


def pattern(d,family):
    return min(d,17-d) if family=='short' else d


def score(rows,family):
    sites=Counter()
    for r in rows:
        if r['first'] in (10,13):
            continue
        d=pattern((r['first']-r['prev'])%17,family)
        alt=(r['need']-r['last'])%4==2
        sites[d,'gain']+=alt and not r['active']
        sites[d,'loss']+=r['active'] and not alt
        sites[d,'n']+=1
    for d in range(9 if family=='short' else 17):
        a,b=sites[d,'gain'],sites[d,'loss']
        yield dict(family=family,mark=d,triggered=sites[d,'n'],gain=a,loss=b,net=a-b)


def grid(rows):
    a=np.zeros((17,17),dtype=np.int32)
    for r in rows:
        if r['first'] not in (10,13):
            a[r['prev']-1,r['first']-1]+=int((r['need']-r['last'])%4==2)-int(r['active'])
    return a


def control(rows,orders,family):
    a=grid(rows)
    i,j=np.nonzero(a)
    d=(orders[:,j]-orders[:,i])%17
    if family=='short':
        d=np.minimum(d,17-d)
    d+=np.arange(len(orders))[:,None]*17
    scores=np.bincount(d.ravel(),weights=np.tile(a[i,j],len(orders)),
                        minlength=len(orders)*17).reshape(-1,17).astype(int)
    scores=scores[:,:9 if family=='short' else 17]
    assert [r['net'] for r in score(rows,family)]==scores[0].tolist()
    assert np.array_equal(scores[0],scores[1])
    return scores


def run(out):
    data=read(HERE.parent/'2026-12-18_pointer_prior')
    fits,summary,selected,draws,changes=[],[],[],[],[]
    for rows in data.values():
        for r in rows:
            r['prev']=int(r['previous'].split()[-1])
    train=[r for r in data['zl'] if r['odd']]
    spellings={(r['before'],r['word']) for r in train}
    rng=np.random.default_rng(599)
    orders=np.array([np.arange(17),(np.arange(17)+7)%17]+[rng.permutation(17) for _ in range(9999)])
    for family in FAMILIES:
        odd=control(train,orders,family)
        winner=np.argmax(odd,axis=1)
        mark=int(winner[0])
        print(family,'selected',mark,'net',odd[0].tolist())
        for src,rows in data.items():
            for fold in (1,0):
                test=[r for r in rows if r['odd']==fold]
                tests={'all':test,'start':[r for r in test if r['pos']==2],
                       'fresh':[r for r in test if (r['before'],r['word']) not in spellings],
                       'exclude':[r for r in test if folio(r['loc']) not in (54,57,107)]}
                for label,subset in tests.items():
                    if fold and label=='fresh':
                        continue
                    base=sum(r['active'] for r in subset)
                    for result in score(subset,family):
                        record=dict(src=src,odd=fold,subset=label,n=len(subset),base=base,**result)
                        fits.append(record)
                        if result['mark']==mark:
                            selected.append(record)
                if fold and src!='zl':
                    continue
                perm=control(test,orders,family)
                values=perm[np.arange(len(orders)),winner]
                summary.append(dict(src=src,odd=fold,family=family,selected=mark,net=values[0],
                                    median=np.median(values[2:]),ge=int(sum(values[2:]>=values[0])),
                                    zero=perm[0,0],zero_wins=int(sum(winner[2:]==0))))
                draws.extend(dict(src=src,odd=fold,family=family,draw=i-1,mark=winner[i],net=values[i])
                             for i in range(2,len(orders)))
        for src in ('zl','it'):
            for r in data[src]:
                if r['first'] in (10,13) or pattern((r['first']-r['prev'])%17,family)!=mark:
                    continue
                win=(r['need']-r['last'])%4==2
                if win!=r['active']:
                    changes.append(dict(family=family,mark=mark,net=1 if win else -1,**r))
    for name,rows in [('fits',fits),('selected',selected),('summary',summary),('draws',draws),('changes',changes)]:
        save(out/(name+'.tsv'),rows)


if __name__=='__main__':
    run(options())
