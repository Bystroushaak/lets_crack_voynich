"""Enumerate every opposite-copy trigger set on input 10."""
from pathlib import Path
import sys
import argparse
from itertools import product
from collections import Counter
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'2026-12-18_pointer_start'))
from baseline import (save, load, sample, outside, folio, readings, FIXED, target, lru_cache)
from delay import demo
from transfer import number
from marks import CASES
from direct_reader import pr, alternatives

SIZE = 1<<17
ALL = (1<<SIZE)-1
MASKS = np.arange(SIZE,dtype=np.int32)
BITS = [0]+[int.from_bytes(np.packbits((MASKS>>j)&1,bitorder='little').tobytes(),'little') for j in range(17)]
BENCH = sum(1<<j for j,w in enumerate(demo.TABLE[3]) if w in ('ch','sh'))
assert BENCH==(1<<11)|(1<<15)
PAIR = np.array([i for i in range(SIZE) if i.bit_count()==2])


def options():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=HERE)
    return p.parse_args().out


def name(m):
    return ' '.join(str(x+1) for x in range(17) if int(m)>>x&1) or '-'


def first(arm,xs,m):
    if xs[0]==10:
        return 3 if len(xs)>1 and m>>(xs[1]-1)&1 else 1
    if xs[0]==13:
        return 1
    return arm


@lru_cache(maxsize=90000)
def count(ws,m=BENCH):
    states = Counter({(0,0):1})
    for i,group in enumerate(readings(ws)):
        new = Counter()
        for (u,v),n in states.items():
            arm = target(u,v,FIXED)
            for p,xs,q in group:
                if not i or first(arm,xs,m)==p+1:
                    new[(q+1)%4+1,(v+xs[-1]-xs[0])%17]+=n
        states = new
        if not states:
            break
    return sum(states.values())


def screen(ws):
    once = multiple = 0
    for route in product(*readings(ws)):
        phase = 0
        live = ALL
        for (_,xs,q),(p,ys,_) in zip(route,route[1:]):
            phase = (phase+xs[-1]-xs[0])%17
            arm = target((q+1)%4+1,phase,FIXED)
            if ys[0]==10:
                z = BITS[ys[1]] if len(ys)>1 else 0
                live &= z if p==2 else ~z if p==0 else 0
            elif p+1!=(1 if ys[0]==13 else arm):
                live = 0
                break
        multiple |= once&live
        once |= live
    return once & ~multiple


def windows(docs,odd):
    return Counter(ws[i:i+3] for loc,ws in docs.items() if outside(loc) and folio(loc)%2==odd
                   for i in range(len(ws)-2))


def score(windows):
    raw = Counter()
    for ws,n in windows.items():
        b = screen(ws)
        assert bool(b&1)==(number(ws)==1)
        assert bool((b>>BENCH)&1)==(count(ws)==1)
        if b:
            raw[b,not {'dy','daiin'}.intersection(ws)] += n
    total,rest = np.zeros((2,SIZE),dtype=np.int32)
    for (b,clean),n in raw.items():
        d = np.unpackbits(np.frombuffer(b.to_bytes(SIZE//8,'little'),np.uint8),bitorder='little').astype(np.int32)*n
        total += d
        if clean:
            rest += d
    return total,rest


def run(out):
    data = []
    arrays = {}
    groups = {}
    for src in ('zl','it'):
        docs = sample(src)
        for odd in ((1,0) if src=='zl' else (0,)):
            ws = windows(docs,odd)
            total,rest = score(ws)
            for clean,d in [(False,total),(True,rest)]:
                label = src+str(odd)+('_other' if clean else '')
                arrays[label]=d
                best = min((int(i) for i in np.flatnonzero(d==d.max())),key=lambda i:(i.bit_count(),i))
                if odd:
                    groups[label] = best
                rec = dict(sample=label,sites=sum(n for t,n in ws.items() if not clean or not {'dy','daiin'}.intersection(t)),
                           base=d[0],bench=d[BENCH],pair_max=d[PAIR].max(),
                           pair_match_or_beat=sum(d[PAIR]>=d[BENCH]),pair_ties=sum(d[PAIR]==d[BENCH]),
                           best=name(best),best_count=d[best],best_ties=sum(d==d[best]))
                print(rec,flush=True)
                data.append(rec)
    save(out/'summary.tsv',data)
    candidates = [0]+list(map(int,PAIR))+list(groups.values())
    save(out/'pairs.tsv',[dict(mask=i,slots=name(i),**{k:m[i] for k,m in arrays.items()})
                           for i in dict.fromkeys(candidates)])
    save(out/'winners.tsv',[dict(label=k,mask=i,slots=name(i),
                            **{l:m[i] for l,m in arrays.items()}) for k,i in groups.items()])


if __name__=='__main__':
    run(options())
