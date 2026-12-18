"""Visible ending controls and an exploratory half-turn at one unmarked phase."""
from prior import HERE, fmt, csv, save, test, np, argparse, Path
from bench_search import pr


def read(out):
    data={'zl':[],'it':[],'firm':[]}
    with (out/'sites.tsv').open() as f:
        for r in csv.DictReader(f,delimiter='\t'):
            for key in ('last','need','first','odd','pos','step','firm','impossible'):
                r[key]=int(r[key])
            xs=list(map(int,r['previous'].split()))
            r['phase']=(xs[-1]-xs[0])%17
            r['active']=str(r['phase']) in r['phases'].split()
            data[r['src']].append(r)
            if r['src']=='zl' and r['firm']:
                data['firm'].append(r)
    return data


def turns(src,subset,rows):
    for phase in range(17):
        if phase in (9,12,14):
            continue
        test=[r for r in rows if r['phase']==phase and r['first'] not in (10,13)]
        gains=sum((r['need']-r['last'])%4==2 for r in test)
        lost=sum(r['need']==r['last'] for r in test)
        assert lost==sum(r['active'] for r in test)
        yield dict(src=src,subset=subset,phase=phase,n=len(rows),base=sum(r['active'] for r in rows),
                   affected=len(test),gain=gains,lost=lost,net=gains-lost)


def run(out):
    tests,marks,check=[],[],[]
    rng=np.random.default_rng(59801)
    for src,rows in read(out).items():
        for label,subset in [('all',rows),('odd',[r for r in rows if r['odd']]),
                             ('even',[r for r in rows if not r['odd']])]:
            for match in ('final','two','line'):
                tag=[dict(r,lang=r['loc'] if match=='line' else
                          pr.split(r['before'])[-(1 if match=='final' else 2):]) for r in subset]
                stats,res=test(tag,1,True,rng)
                tests.append(dict(src=src,subset=label,match=match,**stats,p44=round(res[3,3],3)))
            if label!='all':
                for sh,part in [(label,subset),(label+'_start',[r for r in subset if r['pos']==2])]:
                    marks.extend(turns(src,sh,part))
        for r in rows:
            x,p,q=r['first'],r['last'],r['need']
            reason='priority' if x in (10,13) else 'opposite' if (q-p)%4==2 and q!=4 else 'other'
            if x not in (10,13):
                assert bool(r['impossible'])==(reason=='opposite')
        for label,part in [('all',rows),('start',[r for r in rows if r['pos']==2])]:
            blocked=[r for r in part if r['impossible']]
            fixed=sum(r['first'] in (10,13) for r in blocked)
            check.append(dict(src=src,subset=label,total=len(part),blocked=len(blocked),
                              priority=fixed,opposite=len(blocked)-fixed))
    summary=[]
    for mode in ('odd','odd_start'):
        win=max((r for r in marks if r['src']=='zl' and r['subset']==mode),key=lambda r:r['net'])
        summary.extend(dict(train=mode,**r) for r in marks if r['phase']==win['phase'])
    save(out/'matched.tsv',tests)
    save(out/'marks.tsv',marks)
    save(out/'selected.tsv',summary)
    save(out/'blocked.tsv',check)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=HERE)
    run(parser.parse_args().out)
