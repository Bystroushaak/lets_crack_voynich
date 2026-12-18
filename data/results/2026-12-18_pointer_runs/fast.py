"""Use multiplicities and merge identical states before picking the next word."""
from collections import Counter
from functools import lru_cache
from math import factorial,prod
from runs import START, BUCKETS, prefix, pr, step


def histogram(ws,rule,mode,start=START):
    n=len(ws)
    signs=[pr.split(w)[0] for w in ws]
    tags=[i if i==0 or (mode=='two' and i==1) else
          signs[i] if mode=='initials' else '*' for i in range(n)]
    totals=[prod(factorial(k) for k in Counter(tags[i:]).values()) for i in range(n+1)]
    remaining=Counter(zip(tags,ws))
    slots=list(remaining)
    keys=[BUCKETS.index(pr.bucket(pr.split(w)[0])) for _,w in slots]
    choices={t:[j for j,(tag,w) in enumerate(slots) if tag==t] for t in set(tags)}
    # Mixed radix digits store the number of copies remaining for each word.
    strides=[]
    radices=[]
    radix=1
    for v in remaining.values():
        strides.append(radix)
        radices.append(v+1)
        radix*=v+1
    @lru_cache(maxsize=60000)
    def advance(states,j):
        return tuple(step(states,slots[j][1],key,rule) for key in BUCKETS)
    @lru_cache(maxsize=180000)
    def visit(i,code,before):
        # before is the frontier after i words, pending the following initial.
        if i==n:
            return ((i if before[0] else i-1,1),)
        scores={}
        for j in choices[tags[i]]:
            copies=(code//strides[j])%radices[j]
            if not copies:
                continue
            states=before[keys[j]]
            if not states:
                scores[i-1]=scores.get(i-1,0)+copies*totals[i+1]
                continue
            after=advance(states,j)
            if not any(after):
                scores[i]=scores.get(i,0)+copies*totals[i+1]
                continue
            for k,v in visit(i+1,code-strides[j],after):
                scores[k]=scores.get(k,0)+v*copies
        return tuple(sorted(scores.items()))
    result=dict(visit(0,radix-1,(start,)*3))
    visit.cache_clear()
    advance.cache_clear()
    assert sum(result.values())==totals[0] and prefix(ws,rule,start) in result
    return result
