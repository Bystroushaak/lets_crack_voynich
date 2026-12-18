"""Count paths for complete excerpts, including alternatives at each word."""
from functools import lru_cache
import csv
from collections import Counter
from distance import read, save, HERE, options, grid, fmt, np, folio, pattern
from prior import readings, outside, sample
from opposite import start_word
from narrow import minimal

PAIRS=[(u,x) for u in range(1,18) for x in range(1,18) if x not in (10,13)]


def rules(out,data):
    with (out/'summary.tsv').open() as f:
        choices={r['family']:int(r['selected']) for r in csv.DictReader(f,delimiter='\t')}
    odd=[r for r in data['zl'] if r['odd']]
    for r in odd:
        r['prev']=int(r['previous'].split()[-1])
    g=grid(odd)
    prev=int(g.sum(1).argmax())+1
    entry=max(sorted({x for _,x in PAIRS}),key=lambda x:g[:,x-1].sum())
    pair=max(PAIRS,key=lambda t:g[t[0]-1,t[1]-1])
    selected={'base':set()}
    for family,mark in choices.items():
        selected[family]={(u,x) for u,x in PAIRS if pattern((x-u)%17,family)==mark}
    selected['outgoing']={(u,x) for u,x in PAIRS if u==prev}
    selected['incoming']={(u,x) for u,x in PAIRS if x==entry}
    selected['pair']={pair}
    for v in (8,16):
        selected[str(v)]={(u,x) for u,x in PAIRS if u==v}
    selected['either']=selected['8']|selected['16']
    selected['three']={(16,12),(8,15),(8,1)}
    selected['guarded']={(2,16,12),(4,8,15),(4,8,1)}
    return {k:frozenset(v) for k,v in selected.items()}


def next_arm(last,v,u,xs,rule):
    x=xs[0]
    if xs[:3]==(10,12,9) or xs==(10,16):
        return 3
    if (u,x) in rule or (last,u,x) in rule:
        return (last+1)%4+1
    return start_word(last,v,x)


@lru_cache(maxsize=24000)
def paths(ws,rule,phase=0,arm=0):
    groups=readings(ws)
    if not all(groups):
        return ()
    def walk(i,last,v,u,trace):
        if i==len(groups):
            yield trace
            return
        for p,xs,q in groups[i]:
            if i:
                if p+1!=next_arm(last,v,u,xs,rule):
                    continue
            elif arm and p+1!=arm:
                continue
            yield from walk(i+1,(q+1)%4+1,(v+xs[-1]-xs[0])%17,xs[-1],trace+((p+1,xs),))
    return tuple(walk(0,0,phase,0,()))


def string(trace):
    return ' / '.join(str(p)+':'+fmt(xs) for p,xs in trace)


def checks(out,models):
    examples=[]
    with (HERE.parent/'2026-12-18_pointer_bench_entry'/'examples.tsv').open() as f:
        tests=[(r['loc'],r['text'],0,0) for r in csv.DictReader(f,delimiter='\t')]
    tests.extend([('f54v.4','dar chor cheky chol okaiin chody chol dy',0,0),
                  ('f57r.5','qokcho daiin cheeodam',0,0),
                  ('f107r.19','cholal dy cheeody okeeey cheodaiin aldy',16,0),
                  ('f108r.8','qokar ch okeey',0,3)])
    for loc,text,v,p in tests:
        ws=tuple(text.split())
        for name,rule in models.items():
            traces=paths(ws,rule,v,p)
            examples.append(dict(loc=loc,text=text,phase=v,start=p,model=name,n=len(traces),
                                 paths=' | '.join(map(string,traces)) or '-'))
    save(out/'examples.tsv',examples)


def run(out):
    data=read(HERE.parent/'2026-12-18_pointer_prior')
    models=rules(out,data)
    checks(out,models)
    pairs=[]
    for src,rows in data.items():
        for odd in (1,0):
            test=[r for r in rows if r['odd']==odd]
            for name,rule in models.items():
                gain=lost=0
                for r in test:
                    u=int(r['previous'].split()[-1])
                    if (u,r['first']) in rule or (r['last'],u,r['first']) in rule:
                        alt=(r['need']-r['last'])%4==2
                        gain+=alt and not r['active']
                        lost+=r['active'] and not alt
                pairs.append(dict(src=src,odd=odd,model=name,n=len(test),gain=gain,lost=lost,
                                  net=gain-lost,marks=' '.join('>'.join(map(str,t)) for t in sorted(rule)) or '-'))
    save(out/'contacts.tsv',pairs)
    totals,changes=[],[]
    for src in ('zl','it'):
        stats={(name,odd):Counter() for name in models for odd in (0,1)}
        for loc,ws in sample(src).items():
            if not outside(loc):
                continue
            odd=folio(loc)%2
            for i in range(len(ws)-1):
                for j in range(i+2,len(ws)+1):
                    seq=ws[i:j]
                    base=paths(seq,models['base'])
                    assert len(base)==minimal(seq)
                    full=i==0 and j==len(ws)
                    if not base and not all(readings(seq)):
                        continue
                    for name,rule in models.items():
                        new=paths(seq,rule)
                        c=stats[name,odd]
                        c['read']+=bool(new)
                        c['unique']+=len(new)==1
                        c['gain']+=not base and bool(new)
                        c['loss']+=bool(base) and not new
                        c['same']+=len(base)==1 and new==base
                        c['swap']+=len(base)==len(new)==1 and new!=base
                        c['ambiguity']+=len(base)==1 and len(new)>1
                        c['full']+=full and bool(new)
                        if (full or len(seq)>=5) and base!=new:
                            changes.append(dict(src=src,loc=loc,pos=i+1,full=int(full),model=name,
                                                old=len(base),new=len(new),text=' '.join(seq)))
        for (name,odd),c in stats.items():
            totals.append(dict(src=src,odd=odd,model=name,**c))
        print(src,'done',flush=True)
    save(out/'spans.tsv',totals)
    save(out/'long.tsv',changes)


if __name__=='__main__':
    run(options())
