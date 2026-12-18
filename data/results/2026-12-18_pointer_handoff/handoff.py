"""Find pointer handoffs that produce unique triples under the frozen I586 table."""
from collections import Counter
from functools import lru_cache
from itertools import product,combinations
from pathlib import Path
import argparse
import sys
import numpy as np

HERE=Path(__file__).resolve().parent
DATA=HERE.parents[1]
sys.path.insert(0,str(HERE.parent/'2026-12-18_i586_reader_limits'))
import spans as pr
pr.load(DATA)
sys.path.insert(0,str(HERE.parent/'2026-12-18_pointer_count'))
from train import corpus,save

# A rule is a clockwise displacement after the ordinary step and a list
# of (one-based input slot, zero-based destination) replacements.
RULES=[(step,tuple(zip(slots,arms))) for k in range(3) for step in range(4)
       for slots in combinations(range(1,18),k) for arms in product(range(4),repeat=k)]
ALL=(1<<len(RULES))-1
assert len(RULES)==8980


def name(rule):
    step,exceptions=rule
    return '+'+str(step)+''.join(f' {x}>{a+1}' for x,a in exceptions)


def next_arm(rule,q,x):
    step,exceptions=rule
    return dict(exceptions).get(x,(q+step)%4)


@lru_cache(None)
def bits(q,x,p):
    return sum(1<<j for j,rule in enumerate(RULES) if next_arm(rule,q,x)==p)


@lru_cache(None)
def paths(word,end='$'):
    t=pr.split(word)
    def extend(i,p):
        if i==len(t):
            yield ()
            return
        for piece,need,x in pr.OPT[p].get(t[i],()):
            j=i+len(piece)
            if t[i:j]!=piece:
                continue
            if need is not None and need!=(pr.bucket(t[j]) if j<len(t) else end):
                continue
            for tail in extend(j,(p-1)%4):
                yield (x+1,)+tail
    ways=[]
    matrix=[0]*16
    for p in range(4):
        for slots in extend(0,p):
            q=(p-len(slots))%4
            matrix[4*p+q]+=1
            ways.append((p,slots,q))
    assert tuple(matrix)==pr.wordrelation(word,end)
    if end=='$':
        assert sorted((p,xs) for p,xs,q in ways)==sorted(
            (p,tuple(xs)) for p in range(4) for xs in pr.UP.read(word,p+1))
    return tuple(ways)


def readings(ws):
    return [paths(w,pr.bucket(pr.split(ws[i+1])[0]) if i+1<len(ws) else '$')
            for i,w in enumerate(ws)]


def permit(route):
    result=ALL
    for (_,_,q),(p,xs,_) in zip(route,route[1:]):
        result &= bits(q,xs[0],p)
    return result


@lru_cache(maxsize=60000)
def result(ws):
    seen=multiple=0
    for route in product(*readings(ws)):
        valid=permit(route)
        multiple|=seen&valid
        seen|=valid
    return seen,seen^multiple


def triples(words):
    for i in range(len(words)-2):
        yield i,tuple(words[i:i+3])


def fit(out):
    yes=np.zeros(len(RULES),dtype=np.int64)
    unique=yes.copy()
    samples=Counter(ws for loc,fold,words in corpus('zl') if fold for i,ws in triples(words))
    for ws,n in samples.items():
        for v,totals in zip(result(ws),(yes,unique)):
            if v:
                raw=np.frombuffer(v.to_bytes((len(RULES)+7)//8,'little'),dtype=np.uint8)
                totals+=np.unpackbits(raw,bitorder='little')[:len(RULES)]*np.int64(n)
    rows=[dict(index=j,rule=name(rule),overrides=len(rule[1]),step=rule[0],
               windows=samples.total(),paths=int(yes[j]),unique=int(unique[j]))
          for j,rule in enumerate(RULES)]
    for k in range(3):
        part=[r for r in rows if r['overrides']==k]
        top=max(part,key=lambda r:r['unique'])
        print(top,'ties',sum(r['unique']==top['unique'] for r in part))
    save(out/'rules.tsv',rows)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=HERE)
    fit(parser.parse_args().out)
