"""Fixed-start passage samples, reader and planted messages."""
from collections import Counter,defaultdict
from functools import lru_cache
from pathlib import Path
import argparse
import csv
import random
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'2026-12-18_pointer_distance'))
from walk import write, CONTACTS
from passage import sample, readings, outside, folio, save, next_arm, paths as original
from handoff import paths
from bench_search import pr

BUCKETS=('$','o','k')
FROZEN=frozenset(CONTACTS)
START=frozenset({(0,0,0)})


def options():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=HERE)
    return p.parse_args().out


@lru_cache(None)
def stable(w):
    free=paths(w)
    return bool(free) and all(paths(w,key)==free for key in BUCKETS[1:])


def discover(docs):
    lines,runs={},{}
    for loc,ws in docs.items():
        if not outside(loc) or folio(loc) in (54,57,107) or len(ws)<4:
            continue
        lines[loc,1]=ws
        i=0
        for j in range(len(ws)+1):
            if j<len(ws) and stable(ws[j]):
                continue
            if j-i>=4:
                runs[loc,i+1]=ws[i:j]
            i=j+1
    return lines,runs


def agreements(runs,docs):
    firm=[]
    for name in ('tokens.tsv','tokens_it.tsv'):
        with (HERE.parents[1]/'corpus'/name).open() as f:
            firm.append({(r['page']+'.'+r['locus'],int(r['place'])) for r in csv.DictReader(f,delimiter='\t')
                         if r['kind']=='P' and r['before']=='.'})
    gaps=firm[0]&firm[1]
    return {(loc,pos):ws for (loc,pos),ws in runs.items()
            if docs.get(loc,())[pos-1:pos-1+len(ws)]==ws and
            all((loc,j) in gaps for j in range(pos+1,pos+len(ws)))}


def plant(runs):
    rng=random.Random(603)
    pool=[paths(w)[0][1] for ws in runs.values() for w in ws if len(paths(w))==1]
    artificial,shuffled,truth={},{},[]
    for key,ws in runs.items():
        start=rng.randint(1,4)
        groups=[rng.choice(pool) for _ in ws]
        cells=write(start,groups,0,'A'*(len(ws)-1))
        text=tuple(''.join(c[-1] for c in row) for row in cells)
        artificial[key]=text
        shuffled[key]=ws[:1]+tuple(rng.sample(ws[1:],len(ws)-1))
        truth.append(dict(loc=key[0],pos=key[1],start=start,text=' '.join(text),
                          inputs=' / '.join(' '.join(map(str,xs)) for xs in groups)))
    return artificial,shuffled,truth


def datasets():
    zl,it=sample('zl'),sample('it')
    zl_lines,zl_runs=discover(zl)
    it_lines,it_runs=discover(it)
    art,shuf,truth=plant(zl_runs)
    return dict(zl_runs=zl_runs,it_runs=it_runs,firm=agreements(zl_runs,it),
                planted=art,shuffled=shuf,zl_lines=zl_lines,it_lines=it_lines),truth


@lru_cache(maxsize=60000)
def step(states,w,key,rule):
    new=set()
    for p,xs,q in paths(w,key):
        for last,v,u in states:
            if last and p+1!=next_arm(last,v,u,xs,rule):
                continue
            new.add(((q+1)%4+1,(v+xs[-1]-xs[0])%17,xs[-1]))
    return frozenset(new)


def prefix(ws,rule,start=START):
    state=start
    for i,w in enumerate(ws):
        key=pr.bucket(pr.split(ws[i+1])[0]) if i+1<len(ws) else '$'
        state=step(state,w,key,rule)
        if not state:
            return i
    return len(ws)


if __name__=='__main__':
    data,truth=datasets()
    for k,d in data.items():
        print(k,len(d),Counter(map(len,d.values())),sum(not stable(w) for ws in d.values() for w in ws if paths(w)))
    assert all(prefix(ws,FROZEN)==len(ws) for ws in data['planted'].values())
