"""Refit the whole I586 setting family on lines with no a i+ n target."""
import argparse
import csv
from collections import Counter
from functools import lru_cache
from pathlib import Path
import re
import sys
import numpy as np

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'2026-12-17_pointer_cost'))
from cost import geometries,arrays,costs,menu,save,read,groups,prepare,FIELDS
from lookahead import read as lookup
from gaps import SPLIT

TARGET=re.compile('a(i+)n')


def mask(word):
    return TARGET.sub('a?n',word)


@lru_cache(None)
def corpus(src):
    rows=[]
    for loc,words in groups(src,read(src)):
        if loc.startswith(('fRos.','f108v.')):
            continue
        fold=int(re.match(r'f(\d+)',loc)[1])%2
        rows.append((loc,fold,words))
    return rows


def refits(out):
    with (out/'train.tsv').open() as f:
        for r in csv.DictReader(f,delimiter='\t'):
            a,b,c,d,h=[r[k] for k in FIELDS]
            yield int(r['fold']),r['kind'],(a,b,int(c),int(d),int(h))


def run(out):
    train=[]
    for src in ('zl','it'):
        occurrences=Counter()
        widths=Counter()
        runs=Counter()
        for loc,f,words in corpus(src):
            counts=[len(m[1]) for word in words for m in TARGET.finditer(word)]
            occurrences[len(counts)]+=1
            runs.update(counts)
            widths.update(len(TARGET.findall(w)) for w in words)
            if not counts and src=='zl':
                text,e=prepare(words)
                train.append((loc,f,text,set(e)))
        print(src,'runs',sorted(runs.items()),'per word',sorted(widths.items()),'per line',sorted(occurrences.items()),flush=True)
    records=[]
    settings=geometries()
    for kind in ('short','relax'):
        values=costs(train,arrays(settings,kind),'word')
        for f in (1,0):
            keep=np.array([fold==f for _,fold,t,e in train])
            scores=values[keep].sum(axis=0)
            best=int(scores.argmin())
            row=dict(fold=f,kind=kind,lines=int(keep.sum()),
                     signs=sum(len(t) for _,fold,t,e in train if fold==f),
                     **dict(zip(FIELDS,settings[best])),escapes=int(scores[best]),
                     ties=int((scores==scores[best]).sum()))
            records.append(row)
            print(*row.values(),flush=True)
    save(out/'train.tsv',records)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=HERE)
    run(p.parse_args().out)
