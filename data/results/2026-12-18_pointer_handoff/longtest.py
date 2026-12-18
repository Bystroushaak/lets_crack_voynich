"""Exact chance of a long unique path somewhere on even folios under a line shuffle."""
from fractions import Fraction
from functools import lru_cache
import math
from handoff import Counter,pr,paths,RULES,next_arm,corpus,HERE,Path,argparse,save
from trial import picks


def profile(w):
    return pr.split(w)[0],bool(paths(w))


def blocks(ws,n):
    # The next first sign is fixed. For an interior position require
    # a possible reading in that context, for an endpoint in isolation.
    marks=[profile(w) for w in ws]
    groups={m:set(w for w,h in zip(ws,marks) if m==h) for m in set(marks)}
    heads=[pr.bucket(x) for x,_ in marks]
    viable=[]
    for i,mark in enumerate(marks):
        if i+1<len(ws) and any(paths(w,heads[i+1]) for w in groups[mark]):
            viable.append(True)
        else:
            viable.append(False)
    return [(i,j) for i in range(len(ws)) for j in range(i+n,len(ws)+1)
            if marks[j-1][1] and all(viable[i:j-1])]


def probability(ws,n,rule,intervals):
    # Draw labelled positions uniformly without replacement. Skip slots whose
    # contents are irrelevant to every possible interval.
    types=sorted(set(ws))
    inventory=tuple(ws.count(w) for w in types)
    pos=sorted({i for a,b in intervals for i in range(a,b)})
    by_position={i:[j for j,t in enumerate(types) if profile(ws[i])==profile(t)] for i in pos}
    @lru_cache(None)
    def choices(i,left,prefix):
        if i==len(pos):
            return 0,1
        k=pos[i]
        total=win=0
        for j in by_position[k]:
            if not left[j]:
                continue
            word=types[j]
            step=prefix+(word,) if i and pos[i-1]+1==k else (word,)
            good=any(unique(step[-(b-a):],rule) for a,b in intervals if b==k+1)
            if good:
                future=1
                for m in pos[i+1:]:
                    future*=sum(left[z] for z in by_position[m])-sum(profile(ws[z])==profile(ws[m]) for z in pos[i:pos.index(m)])
                success=future
            else:
                success,future=choices(i+1,left[:j]+(left[j]-1,)+left[j+1:],step)
            win+=success*left[j]
            total+=future*left[j]
        return win,total
    wins,total=choices(0,inventory,())
    expected=1
    for cat,num in Counter(profile(ws[i]) for i in pos).items():
        expected*=math.perm(sum(profile(w)==cat for w in ws),num)
    assert total==expected
    return wins,total


def unique(words,rule):
    prev=None
    for i,w in enumerate(words):
        m=[0]*4
        end=pr.bucket(pr.split(words[i+1])[0]) if i+1<len(words) else '$'
        for p,x,q in paths(w,end):
            m[q]+=1 if prev is None else sum(v for a,v in enumerate(prev) if next_arm(rule,a,x[0])==p)
        if not any(m):
            return False
        prev=m
    return sum(prev)==1


def run(out):
    rule=RULES[picks(out)[-1]]
    rows=[]
    for src,n in [('zl',10),('it',11),('it',10)]:
        miss=Fraction(1)
        for loc,fold,words in corpus(src):
            if fold or len(words)<n:
                continue
            intervals=blocks(words,n)
            if not intervals:
                continue
            win,total=probability(words,n,rule,intervals)
            found=int(any(unique(words[a:b],rule) for a,b in intervals))
            assert not found or win>0
            miss*=1-Fraction(win,total)
            rows.append(dict(src=src,n=n,loc=loc,intervals=len(intervals),found=found,success=win,
                             orders=total,rate=round(win/total,9)))
        print(src,n,sum(r['src']==src and r['n']==n for r in rows),1-miss,float(1-miss),flush=True)
    save(out/'longtest.tsv',rows)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=HERE)
    run(parser.parse_args().out)
