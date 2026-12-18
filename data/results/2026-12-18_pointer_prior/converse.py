"""Test ending information while holding the previous pointer and first input fixed."""
from collections import Counter, defaultdict
from endings import HERE, Path, read, pr, save, np, argparse
from prior import simulate, DRAWS


def check(rows,rng):
    signs=sorted({r['sign'] for r in rows})
    groups=defaultdict(lambda:np.zeros((len(signs),4),dtype=np.int64))
    for r in rows:
        groups[r['last'],r['first']][signs.index(r['sign']),r['need']-1]+=1
    actual=informative=sites=0
    expected=0.
    null=np.zeros(DRAWS,dtype=np.int64)
    for table in groups.values():
        u,v=table.sum(1),table.sum(0)
        if np.count_nonzero(u)<2 or np.count_nonzero(v)<2:
            continue
        n=table.sum()
        sites+=n
        informative+=1
        expected+=(u*(u-1)).sum()*(v*(v-1)).sum()/(n*(n-1))
        actual+=(table*(table-1)).sum()
        null+=simulate(table,rng)
    return dict(n=len(rows),groups=len(groups),informative=informative,sites=sites,pairs=actual,
                expected=round(expected,3),mean=round(null.mean(),3),ge=int(sum(null>=actual)))


def run(out):
    table,stats=[],[]
    rng=np.random.default_rng(59802)
    for src,rows in read(out).items():
        n=Counter(r['first'] for r in rows)
        q=Counter(r['first'] for r in rows if r['need']==4)
        for r in rows:
            r['sign']=pr.split(r['before'])[-1]
        for sign in sorted({r['sign'] for r in rows}):
            sub=[r for r in rows if r['sign']==sign]
            prev=Counter(r['last'] for r in sub)
            p4=[r for r in sub if r['last']==4]
            exp=sum(q[r['first']]/n[r['first']] for r in p4)
            act=sum(r['need']==4 for r in p4)
            table.append(dict(src=src,ending=sign,n=len(sub),**{f'P{p}':prev[p] for p in range(1,5)},
                              to4=act,expected=round(exp,4),excess=round(act-exp,4)))
        for label,subset in [('all',rows),('odd',[r for r in rows if r['odd']]),
                             ('even',[r for r in rows if not r['odd']])]:
            stats.append(dict(src=src,subset=label,**check(subset,rng)))
    save(out/'final_signs.tsv',table)
    save(out/'converse.tsv',stats)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=HERE)
    run(parser.parse_args().out)
