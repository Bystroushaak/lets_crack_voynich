"""Replay the writer at every phase and check the permutation statistic analytically."""
from collections import defaultdict, Counter
from itertools import permutations
from prior import HERE, csv, argparse, Path, simulate, np
from opposite import write


def run(out):
    bysource=defaultdict(list)
    calls=0
    with (out/'sites.tsv').open() as f:
        for r in csv.DictReader(f,delimiter='\t'):
            u,xs=(list(map(int,r[key].split())) for key in ('previous','inputs'))
            start=int(r['left'])
            desired=int(r['need'])
            possible=set()
            for v in range(17):
                a,b=write(start,[u,xs],v,narrow=True)
                assert a[-1][0]==int(r['last'])
                if b[0][0]==desired:
                    possible.add(a[-1][2])
                calls+=1
            phases=set() if r['phases']=='-' else set(map(int,r['phases'].split()))
            assert possible==phases
            step=write(start,[u+xs],narrow=True)[0][len(u)][0]==desired
            assert step==bool(int(r['step']))
            assert (not possible and not step)==bool(int(r['impossible']))
            bysource[r['src']].append(r)
            if r['src']=='zl' and r['firm']=='1':
                bysource['firm'].append(r)
    with (out/'tests.tsv').open() as f:
        for r in csv.DictReader(f,delimiter='\t'):
            if r['subset']!='all' or int(r['lang']):
                continue
            bins=defaultdict(list)
            for x in bysource[r['src']]:
                bins[tuple(x['inputs'].split()[:int(r['width'])])].append((x['last'],x['need']))
            obs=mean=0
            pairs=lambda vs:sum(n*(n-1) for n in Counter(vs).values())
            for values in bins.values():
                left,right=zip(*values)
                if len(set(left))<2 or len(set(right))<2:
                    continue
                obs+=pairs(values)
                mean+=pairs(left)*pairs(right)/(len(values)*(len(values)-1))
            assert int(r['pairs'])==obs and round(mean,3)==float(r['expected'])
    u=[0,0,1,1,2,2]
    v=[0,1,1,1,2,3]
    counts=np.zeros((4,4),int)
    for i,j in zip(u,v):
        counts[i,j]+=1
    exact=Counter(pairs(zip(u,w)) for w in permutations(v))
    sampled=Counter(simulate(counts,np.random.default_rng(59)))
    assert set(exact)==set(sampled)
    assert max(abs(exact[i]/720-sampled[i]/9999) for i in exact)<.03
    print(calls,'writer runs. Exact toy histogram',exact,'sampled',sampled)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=HERE)
    run(parser.parse_args().out)
