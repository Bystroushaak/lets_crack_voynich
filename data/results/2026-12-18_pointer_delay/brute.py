"""Enumerate every program through three marks by direct propagation of word readings."""
from itertools import combinations, product
import numpy as np
from delay import options, save, readings, load, Counter
from marks import CASES, show
from transfer import FIXED, number
from direct_reader import decode


def count(table,ws):
    states = {(0,0):np.ones(len(table),dtype=np.int32)}
    for i,words in enumerate(readings(ws)):
        new = {}
        for (arm,slots,q) in words:
            for (p,v),n in states.items():
                if not i or slots[0] in (10,13):
                    if i and arm!=0:
                        continue
                    a = n
                else:
                    actions = table[:,v]
                    ok = (actions==(arm-p)%4) | (actions==arm+4)
                    a = n*ok
                key = ((q+1)%4,(v+slots[-1]-slots[0])%17)
                new[key] = new.get(key,0)+a
        states = new
    return sum(states.values(),np.zeros(len(table),dtype=np.int32))


def run(out):
    stats = []
    for k in range(4):
        positions = np.array(list(combinations(range(17),k)),dtype=np.int32)
        actions = np.array(list(product(range(1,8),repeat=k)),dtype=np.int8)
        table = np.zeros((len(positions)*len(actions),17),dtype=np.int8)
        if k:
            table[np.arange(len(table))[:,None],np.repeat(positions,len(actions),axis=0)] = np.tile(actions,(len(positions),1))
        rec = dict(marks=k,programs=len(table))
        keep = np.ones(len(table),dtype=bool)
        for loc,old,new in CASES:
            a = count(table,tuple(old.split()))
            b = count(table,tuple(new.split()))
            keep &= (a==1)&(b==0)
            rec[loc]=int(keep.sum())
        stats.append(rec)
        print(rec)
        if k<3:
            assert not keep.any()
        else:
            assert keep.sum()==1
            assert {i:int(j) for i,j in enumerate(table[keep][0]) if j}==FIXED
    save(out/'brute.tsv',stats)
    data = []
    for k in (0,3,5,'three'):
        totals = Counter()
        for row in load(out/'natural.tsv'):
            if row['change']!='split_or_join':
                continue
            left,right = sorted((tuple(row[name].split()) for name in ('zl','it')),key=len)
            assert len(left)==1<len(right)
            if not row['common_tail']=='-':
                totals['tail']+=1
            for n in (0,1):
                if n and row['common_tail']=='-':
                    continue
                suffix = tuple(row['common_tail'].split()[:n])
                x,y = [(number(w+suffix) if k=='three' else decode(w+suffix,k)) for w in (left,right)]
                side = 'both' if x and y else 'joined' if x else 'split' if y else 'neither'
                totals[f'{n}_{side}']+=1
        print(k,dict(totals))
        data.append(dict(rule=k,**totals))
    keys = list(dict.fromkeys(k for r in data for k in r))
    save(out/'joins.tsv',[{key:r.get(key,0) for key in keys} for r in data])


if __name__ == '__main__':
    run(options())
