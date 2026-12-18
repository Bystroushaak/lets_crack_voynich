"""Recompute the original votes directly from the archived word lists."""
from collections import Counter
import csv
import argparse
from pathlib import Path


def load(path):
    with path.open() as f:
        return list(csv.DictReader(f,delimiter='\t'))


def run(out):
    scores=load(out/'scores.tsv')
    for src in ('zl','it'):
        train=load(out/f'training_{src}.tsv')
        test=load(out/f'types_{src}.tsv')
        alltypes={r['word']:r for r in train+test}
        for r in train+test:
            r['xs']=tuple(map(int,r['inputs'].split()))
        for i,field in enumerate(('word','visible')):
            total=Counter()
            for r in test:
                xs=tuple(map(int,r['inputs'].split()))
                pool=[s for s in train if r[field]!=s[field] and s['xs'][0]==xs[0]]
                for j in (1,2,3):
                    pool=[s for s in pool if s['xs'][:j]==xs[:j]] or pool
                    votes=Counter(int(s['pointer']) for s in pool)
                    counts=[votes[p] for p in (1,2,3,4)]
                    credit=12//counts.count(max(counts)) if votes[int(r['pointer'])]==max(counts) else 0
                    assert counts==list(map(int,r[f'votes{i}_{j}'].split()))
                    assert credit==int(r[f'credit{i}_{j}'])
                    total[j]+=credit
            for line in scores:
                if line['src']==src and line['exclude']==field:
                    assert float(line['correct'])==round(total[int(line['width'])]/12,3)
        for row in load(out/f'align_{src}.tsv')[::67]:
            shift=list(map(int,row['shifts'].split()))
            keys=Counter(tuple((x-1+shift[(int(r['pointer'])-1-j)%4])%17+1
                               for j,x in enumerate(r['xs'])) for r in alltypes.values())
            assert sum(n-1 for n in keys.values())==int(row['miss'])
            assert sum(n-1 for k,n in keys.items() if len(k)>=3)==int(row['long_miss'])
        print(src,'verified votes',len(test)*6,'alignment checks',len(range(0,4913,67)))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=Path(__file__).resolve().parent)
    run(parser.parse_args().out)
