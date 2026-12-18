"""One initial setting per order. Keep every uninterrupted path to the first failure."""
import numpy as np
from random import Random
from runs import (FROZEN, START, write, datasets, save, options, prefix)
from survival import experiment

ANY=frozenset((0,v,0) for v in range(17))


def run(out):
    docs,truth=datasets()
    settings=Random(6032)
    random_phase={}
    for r in truth:
        groups=[tuple(map(int,g.split())) for g in r['inputs'].split(' / ')]
        v=settings.randrange(17)
        cells=write(r['start'],groups,v,'A'*(len(groups)-1))
        ws=tuple(''.join(c[-1] for c in row) for row in cells)
        random_phase[r['loc'],r['pos']]=ws
        r.update(phase=v,rotated=' '.join(ws))
    save(out/'phases.tsv',truth)
    docs['random_free']=docs['random_zero']=random_phase
    rng=np.random.default_rng(6032)
    rows,orders,curves=[],[],[]
    for name in ('zl_runs','firm','it_runs','random_zero','random_free'):
        d=docs[name]
        start=START if name=='random_zero' else ANY
        for ws in d.values():
            k=prefix(ws,FROZEN,start)
            if start==ANY:
                assert k==max(prefix(ws,FROZEN,frozenset({s})) for s in ANY)
            if name=='random_free':
                assert k==len(ws)
        for mode in ('first','initials','two'):
            r=experiment(name,d,FROZEN,mode,rng,orders,curves,start)
            rows.append(r)
            if mode=='first':
                print(name,r['extra'],r['expected'],r['ge'],r['full'],r['expected_full'],flush=True)
        save(out/'initial.tsv',rows)
        save(out/'initial_curves.tsv',curves)


if __name__=='__main__':
    run(options())
