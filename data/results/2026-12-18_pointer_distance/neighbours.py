"""Reassign the right contact at fixed visible initial and line or side."""
from collections import defaultdict
from passage import HERE, np, save, read, options, start_word
from bench_search import pr

N=9999


def changes(a,b):
    if (a['prev'],b['first']) not in {(16,12),(8,15),(8,1)}:
        return 0,0
    p=a['last']
    new=(p+1)%4+1
    old=start_word(p,a['phase'],b['first'])
    change=int(new==b['need'])-int(old==b['need'])
    return change,change if (p,a['prev']) in ((2,16),(4,8)) else 0


def evaluate(src,data,level,rng):
    groups=defaultdict(list)
    for r in data:
        r['prev']=int(r['previous'].split()[-1])
        qend=(r['need']-int(r['length']))%4+1
        if (r['last'],r['prev'])==(3,1) or (qend,int(r['inputs'].split()[-1]))==(3,1):
            continue
        tag=r['loc'] if level=='line' else r['loc'].split('.')[0]
        groups[tag,pr.split(r['word'])[0]].append(r)
    hist=np.zeros((N,2),dtype=int)
    nets=np.zeros(2,dtype=int)
    exact=np.zeros(2)
    swappable=mixed=0
    for group in groups.values():
        n=len(group)
        swappable+=n if n>1 else 0
        if not any(r['prev'] in (8,16) for r in group):
            continue
        grid=np.array([[changes(a,b) for b in group] for a in group])
        seq=np.arange(n)
        obs=grid[seq,seq].sum(axis=0)
        nets+=obs
        exact+=grid.sum(axis=(0,1))/n
        if np.all(grid+grid[0,0]==grid[0:1]+grid[:,0:1]):
            hist+=obs
        else:
            mixed+=n
            shuffles=rng.permuted(np.broadcast_to(seq,(N,n)),axis=1)
            hist+=grid[seq,shuffles].sum(axis=1)
    for i,name in enumerate(('three','guarded')):
        yield dict(src=src,level=level,model=name,n=sum(map(len,groups.values())),
                   swappable=swappable,varying_either=mixed,net=nets[i],
                   expected=round(exact[i],3),mean=round(hist[:,i].mean(),3),
                   sd=round(hist[:,i].std(),3),ge=int(sum(hist[:,i]>=nets[i])))


def run(out):
    data=read(HERE.parent/'2026-12-18_pointer_prior')
    rng=np.random.default_rng(5991)
    rows=[]
    for src,allrows in data.items():
        for label,subset in [('all',allrows),('odd',[r for r in allrows if r['odd']]),
                             ('even',[r for r in allrows if not r['odd']])]:
            for level in ('line','side'):
                rows.extend(dict(subset=label,**x) for x in evaluate(src,subset,level,rng))
    save(out/'neighbours.tsv',rows)


if __name__=='__main__':
    run(options())
