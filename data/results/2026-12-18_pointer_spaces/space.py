"""Enumerate legal I588 paths while treating spaces as unknown."""
from pathlib import Path
from functools import lru_cache
from collections import Counter,defaultdict
import argparse
import sys
import re
import csv

HERE=Path(__file__).resolve().parent
OLD=HERE.parent/'2026-12-18_pointer_handoff'
sys.path.insert(0,str(OLD))
import hold_last as demo

SPLIT=re.compile('ch|sh|.')
TABLE=[[tuple(SPLIT.findall(w)) for w in arm] for arm in demo.TABLE]


def save(path,rows):
    with path.open('w') as f:
        out=csv.DictWriter(f,fieldnames=rows[0].keys(),delimiter='\t',lineterminator='\n')
        out.writeheader()
        out.writerows(rows)


def prepare(words):
    text=[]
    gaps=[]
    for w in words:
        if text:
            gaps.append(len(text))
        text.extend(SPLIT.findall(w))
    return tuple(text),tuple(gaps)


def split(text,gaps):
    return [''.join(text[a:b]) for a,b in zip((0,)+gaps,gaps+(len(text),))]


def graph(text):
    arcs=defaultdict(list)
    for i in range(len(text)):
        for p,row in enumerate(TABLE,1):
            for x,w in enumerate(row,1):
                if (p,x)==(3,1):
                    # q sees the next piece even when there is a space.
                    opts=[tuple('q'),tuple('qo'),tuple('qok')]
                else:
                    opts=[w]
                for piece in opts:
                    j=i+len(piece)
                    if text[i:j]!=piece:
                        continue
                    if (p,x)==(3,1):
                        nxt=text[j] if j<len(text) else None
                        if len(piece)!={'o':1,'k':2}.get(nxt,3):
                            continue
                    if i==0:
                        arcs[0,0].append((j,p,x,False))
                    else:
                        arcs[i,p%4+1].append((j,p,x,False))
                        for last in range(1,5):
                            if demo.advance(last,x)==p:
                                arcs[i,last].append((j,p,x,True))
    return arcs


def counts(text):
    states=defaultdict(Counter)
    states[0,0][0,0,0]=1
    arcs=graph(text)
    for i in range(len(text)):
        for last in range(5):
            for j,p,x,gap in arcs[i,last]:
                for (start,g,k),n in states[i,last].items():
                    states[j,p][start or p,g+gap,k+1]+=n
    return sum((states[len(text),p] for p in range(1,5)),Counter())


def paths(text,limit=None):
    arcs=graph(text)
    @lru_cache(None)
    def possible(i,p):
        if i==len(text):
            return 0
        return min((gap+possible(j,q) for j,q,x,gap in arcs[i,p]),default=10**6)
    cap=len(text) if limit is None else limit
    def visit(i,p,start,xs,gaps):
        if i==len(text):
            yield start,xs,gaps
        else:
            for j,q,x,gap in arcs[i,p]:
                if len(gaps)+gap+possible(j,q)<=cap:
                    yield from visit(j,q,start or q,xs+(x,),gaps+(i,) if gap else gaps)
    yield from visit(0,0,0,(),())
