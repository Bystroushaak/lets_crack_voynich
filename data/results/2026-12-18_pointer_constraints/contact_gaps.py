"""Minimum misses with optional continuous motion at the written gap."""
from pathlib import Path
from constraints import HERE, csv, save, argparse, defaultdict
from verify_contacts import direct


def solve(rows,width):
    groups=defaultdict(list)
    for r in rows:
        key=r['left'],(r['right'].split('/')[1].split()+['0'])[:width]
        groups[key[0],tuple(key[1])].append(r)
    fail=unresolved=ignored=0
    examples=[]
    for group in groups.values():
        def cost(p):
            errors=[r for r in group if r['free']!=p]
            skips=[r for r in errors if r['continuous']]
            return len(errors)-len(skips),len(skips),p
        costs=[cost(str(p)) for p in range(1,5)]
        fail+=min(n+m for n,m,_ in costs)
        n,m,ptr=min(costs)
        unresolved+=n
        ignored+=m
        for r in group:
            if r['free']!=ptr:
                examples.append(dict(loc=r['loc'],pos=r['pos'],before=r['before'],word=r['word'],
                                     wanted=r['free'],chosen=ptr,action='continue' if r['continuous'] else 'miss'))
    return dict(n=len(rows),groups=len(groups),fixed_misses=fail,optional_misses=unresolved,
                ignored=ignored,joined=sum(bool(r['joined']) for r in rows),
                changed=sum(r['changed'] for r in rows)),examples


def run(out):
    rows=[]
    with (out/'sites.tsv').open() as f:
        for r in csv.DictReader(f,delimiter='\t'):
            if r['single']!='1':
                continue
            joined=direct(r['before']+r['word'])
            same=r['left']+' '+r['right'].split('/')[1]
            r.update(joined=joined,continuous=same in joined.split('|'),
                     changed=any(path!=same for path in joined.split('|') if path))
            rows.append(r)
    data,trace=[],[]
    focus=[r for r in rows if r['src']=='zl' and r['agree']=='1' and r['before']=='chdy'
           and r['right'].split('/')[1].split()[:2]==['10','16']]
    assert all(not r['joined'] for r in focus)
    save(out/'chdy.tsv',focus)
    for w in ('raly','saly','chdyra','chdyr','aly','chdysaly'):
        print(w,direct(w) or '-')
    for src in ('zl','it'):
        for subset in ('pairs','agreed','first','first_agreed'):
            sub=[r for r in rows if r['src']==src and ('first' not in subset or r['pos']=='1')
                 and ('agreed' not in subset or r['agree']=='1')]
            for width in (1,2,3):
                result,ex=solve(sub,width)
                data.append(dict(src=src,subset=subset,width=width,**result))
                if subset=='first_agreed' and src=='zl' and width==1:
                    trace=ex
                if subset=='agreed' and width==2:
                    assert result['optional_misses']==1
                    assert solve([r for r in sub if r['loc']!='f103v.46' or r['pos']!='6'],width)[0]['optional_misses']==0
    with (out/'conflicts.tsv').open() as f:
        lookup={(r['src'],r['subset'],int(r['width'])):int(r['minimum_misses'])
                for r in csv.DictReader(f,delimiter='\t')}
    for row in data:
        assert row['fixed_misses']==lookup[row['src'],row['subset'],row['width']]
    save(out/'gaps.tsv',data)
    save(out/'skips.tsv',trace)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=HERE)
    run(parser.parse_args().out)
