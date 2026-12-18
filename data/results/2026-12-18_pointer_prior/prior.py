"""Measure prior-pointer information conditional on each incoming input sequence."""
from pathlib import Path
from collections import defaultdict, Counter
import csv
import argparse
import sys
import numpy as np

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'2026-12-18_pointer_constraints'))
from constraints import sample, outside, folio, readings, fmt, save
from opposite import start_word, opposite
from verify_contacts import direct

DRAWS=9999


def extract(src):
    marks={}
    path=HERE.parents[1]/'corpus'/('tokens.tsv' if src=='zl' else 'tokens_it.tsv')
    with path.open() as f:
        for r in csv.DictReader(f,delimiter='\t'):
            if r['kind']=='P':
                marks[r['page']+'.'+r['locus'],int(r['place'])]=r['before'],r['language']
    results={}
    for loc,ws in sample(src).items():
        if not outside(loc):
            continue
        paths=readings(ws)
        for i in range(1,len(ws)):
            if len(paths[i-1])!=1 or len(paths[i])!=1:
                continue
            (p,u,q),=paths[i-1]
            (a,xs,_),=paths[i]
            last=(q+1)%4+1
            assert last==(p-len(u)+1)%4+1
            assert direct(ws[i-1],ws[i][0])==f'{p+1}/{fmt(u)}'
            assert direct(ws[i],ws[i+1][:1] if i+1<len(ws) else '')==f'{a+1}/{fmt(xs)}'
            phases=[]
            y,z=(xs[1:]+(None,None))[:2]
            for v in range(17):
                arm=start_word(last,v,xs[0])
                if xs[0]==10 and opposite(y,z,False,True):
                    arm=3
                if arm==a+1:
                    phases.append(v)
            step=int(q==a)
            gap,lang=marks[loc,i+1]
            results[loc,i+1]=dict(src=src,loc=loc,pos=i+1,lang=lang,odd=folio(loc)%2,gap=gap,
                before=ws[i-1],word=ws[i],left=p+1,previous=fmt(u),last=last,
                inputs=fmt(xs),first=xs[0],length=len(xs),need=a+1,phases=fmt(phases) or '-',
                step=step,impossible=int(not (phases or step)))
    return results


def agrees(r,t):
    fields=('before','word','left','previous','inputs','need')
    return t and r['gap']==t['gap']=='.' and all(r[k]==t[k] for k in fields)


def simulate(table,rng):
    # Shuffle right labels among left pointers, equivalent to shuffling predecessors.
    left,right=table.sum(1),table.sum(0)
    score=np.zeros(DRAWS,dtype=np.int64)
    remain=np.repeat(right[:,None],DRAWS,axis=1)
    for count in left[left>0][:-1]:
        available=remain.sum(axis=0)
        need=np.full(DRAWS,count)
        for row in remain:
            if not row.any():
                continue
            other=available-row
            # numpy requires strictly positive population when drawing.
            draws=np.zeros_like(need)
            live=need>0
            draws[live]=rng.hypergeometric(row[live],other[live],need[live])
            need-=draws
            available=other
            row-=draws
            score+=draws*(draws-1)
        assert not need.any()
    return score+(remain*(remain-1)).sum(axis=0)


def test(rows,width,language,rng):
    groups=defaultdict(lambda:np.zeros((4,4),dtype=np.int64))
    for r in rows:
        key=tuple(r['inputs'].split()[:width]),r['lang'] if language else '*'
        groups[key][r['last']-1,r['need']-1]+=1
    null=np.zeros(DRAWS,dtype=np.int64)
    actual=informative=sites=0
    expected=0.
    residual=np.zeros((4,4))
    for table in groups.values():
        u,v=table.sum(1),table.sum(0)
        if np.count_nonzero(u)<2 or np.count_nonzero(v)<2:
            continue
        n=table.sum()
        residual+=table-np.outer(u,v)/n
        informative+=1
        sites+=n
        expected+=(u*(u-1)).sum()*(v*(v-1)).sum()/(n*(n-1))
        actual+=(table*(table-1)).sum()
        null+=simulate(table,rng)
    return dict(n=len(rows),groups=len(groups),informative=informative,sites=sites,
                pairs=actual,expected=round(expected,3),mean=round(null.mean(),3),
                ge=int(np.sum(null>=actual)),le=int(np.sum(null<=actual))),residual


def run(out):
    sources={s:extract(s) for s in ('zl','it')}
    sets={s:list(r.values()) for s,r in sources.items()}
    for s,t in [('zl','it'),('it','zl')]:
        for k,r in sources[s].items():
            r['firm']=int(bool(agrees(r,sources[t].get(k))))
    sets['firm']=[r for r in sets['zl'] if r['firm']]
    save(out/'sites.tsv',sets['zl']+sets['it'])
    rng=np.random.default_rng(598)
    bounds,tests,cells,mechanism=[],[],[],[]
    for name,data in sets.items():
        for label,subset in [('all',data),('multi',[r for r in data if r['length']>=2]),
                             ('line_start',[r for r in data if r['pos']==2])]:
            bounds.append(dict(src=name,subset=label,n=len(subset),active=sum(r['phases']!='-' for r in subset),
                continuous_only=sum(r['phases']=='-' and r['step'] for r in subset),
                impossible=sum(r['impossible'] for r in subset)))
        counter=Counter((r['first'],r['last'],r['need'],r['impossible']) for r in data)
        for (x,p,q,b),n in sorted(counter.items()):
            mechanism.append(dict(src=name,slot=x,last=p,need=q,blocked=b,n=n))
        for label,subset in [('all',data),('multi',[r for r in data if r['length']>=2]),
                             ('odd',[r for r in data if r['odd']]),('even',[r for r in data if not r['odd']])]:
            for language in ((False,True) if label in ('all','multi') else (False,)):
                for width in (99,1,2):
                    params=dict(src=name,subset=label,lang=int(language),width=width)
                    stats,res=test(subset,width,language,rng)
                    tests.append(dict(**params,**stats))
                    for i,j in np.ndindex(4,4):
                        cells.append(dict(**params,last=i+1,need=j+1,excess=round(res[i,j],4)))
        print(name,bounds[-3],tests[-18],flush=True)
    save(out/'bounds.tsv',bounds)
    save(out/'tests.tsv',tests)
    save(out/'cells.tsv',cells)
    save(out/'mechanism.tsv',mechanism)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=HERE)
    run(parser.parse_args().out)
