"""Conservative switch. Compare the number of paths on every contiguous excerpt."""
from bench_search import (sample, options, outside, save, number, Counter, readings, FIXED, target,
                          lru_cache, first, CASES)
from opposite import read
from three_marks import read as old_read


@lru_cache(maxsize=60000)
def minimal(ws):
    states = Counter({(0,0):1})
    for i,group in enumerate(readings(ws)):
        new = Counter()
        for (u,v),n in states.items():
            arm = target(u,v,FIXED)
            for p,xs,q in group:
                wanted = 3 if xs[:3]==(10,12,9) or xs==(10,16) else first(arm,xs,0)
                if not i or wanted==p+1:
                    new[(q+1)%4+1,(v+xs[-1]-xs[0])%17]+=n
        states = new
        if not states:
            break
    return sum(states.values())


def run(out):
    data = []
    changes = []
    for loc,old,new in CASES:
        assert [minimal(tuple(t.split())) for t in (old,new)]==[1,0]
    for src in ('zl','it'):
        stats = {g:Counter() for g in ('outside','examples')}
        for loc,words in sample(src).items():
            group = 'outside' if outside(loc) else 'examples'
            c = stats[group]
            if len(words)>=2:
                c['lines']+=1
                c['full']+=bool(minimal(words))
            for i in range(len(words)-1):
                for j in range(i+2,len(words)+1):
                    ws = words[i:j]
                    a,b = number(ws),minimal(ws)
                    c['spans']+=1
                    c['old_ok']+=a>0
                    c['new_ok']+=b>0
                    c['old_unique']+=a==1
                    c['new_unique']+=b==1
                    c['gain']+=not a and b>0
                    c['lost']+=a>0 and not b
                    c['old_count_changed']+=a>0 and a!=b
                    if a or b:
                        n,t = read(ws,narrow=True)
                        assert n==b
                        if a==1 and b==1:
                            c['trace_changed']+=old_read(ws)[1]!=t
                    if (a and a!=b) or (j-i>=5 and a!=b):
                        changes.append(dict(src=src,loc=loc,pos=i+1,text=' '.join(ws),old=a,narrow=b))
        for group,c in stats.items():
            print(src,group,dict(c),flush=True)
            data.append(dict(src=src,group=group,**c))
    save(out/'narrow.tsv',data)
    save(out/'narrow_changes.tsv',changes)


if __name__=='__main__':
    run(options())
