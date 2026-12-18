"""Cross-check all observed prefix lengths and enumerate short controls by brute force."""
from itertools import permutations
from collections import Counter
import csv
from runs import (FROZEN, datasets, options, original, prefix, readings, next_arm, stable, pr, write)
from survival import histogram


def independent(ws,rule):
    states=[(0,0,0)]
    for i,group in enumerate(readings(ws)):
        new=[]
        for p,xs,q in group:
            for prev,v,u in states:
                if i and p+1!=next_arm(prev,v,u,xs,rule):
                    continue
                new.append(((p-len(xs)+1)%4+1,(v+xs[-1]-xs[0])%17,xs[-1]))
        if not new:
            return i
        states=new
    return len(ws)


def brute(ws,rule,mode):
    c=Counter()
    for tail in permutations(ws[1:]):
        if mode=='two' and tail[0]!=ws[1]:
            continue
        if mode=='initials' and any(pr.split(a)[0]!=pr.split(b)[0] for a,b in zip(ws[1:],tail)):
            continue
        c[independent((ws[0],)+tail,rule)]+=1
    if mode=='two':
        n=ws[1:].count(ws[1])
        return {k:v//n for k,v in c.items()}
    return dict(c)


def run(out):
    data,truth=datasets()
    n=checks=0
    for name,docs in data.items():
        subset=Counter()
        for ws in docs.values():
            for rule in (FROZEN,frozenset()):
                k=prefix(ws,rule)
                assert independent(ws,rule)==k
                assert bool(original(ws,rule))==(k==len(ws))
                if name=='planted' and rule==FROZEN:
                    assert k==len(ws)
                n+=1
            if len(ws)>6:
                continue
            key='context' if any(not stable(w) for w in ws) else 'repeat' if len(set(ws))<len(ws) else 'ordinary'
            if subset[key]>=8:
                continue
            subset[key]+=1
            for mode in ('first','initials','two'):
                assert brute(ws,FROZEN,mode)==histogram(ws,FROZEN,mode)
                checks+=1
    print('prefix checks',n,'short histograms',checks)
    with (out/'summary.tsv').open() as f:
        for r in csv.DictReader(f,delimiter='\t'):
            sample=data[r['sample']]
            rule=FROZEN if r['model']=='I599' else frozenset()
            assert int(r['extra'])==sum(max(0,prefix(ws,rule)-2) for ws in sample.values())
    print('totals checked')


if __name__=='__main__':
    run(options())
