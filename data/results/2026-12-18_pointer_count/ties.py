"""Refit after changing every exact nearest-centre tie consistently."""
from train import HERE,Path,corpus,prepare,TARGET,arrays,costs,FIELDS,save,argparse,np
from gaps import NEAR,MID,HIT,R,ITEM,A,N,SIGNS,details,BETWEEN
from cost import domain
from screen import FAM,flexible,selected
from envelope import relaxed


def use(rule):
    # These are process-local arrays used by I584's gap and prefix tests.
    cells=np.arange(A)
    delta=(MID[None,:]-cells[:,None]+A//2)%A-A//2
    distance=abs(delta)
    original=distance.argmin(axis=1)
    forward=(distance*2+(delta<0)).argmin(axis=1)
    hit=(HIT>=0)&(distance[cells,HIT]==distance.min(axis=1))
    by_arc=np.where(hit,HIT,original)
    NEAR[:]=dict(original=original,forward=forward,arc=by_arc)[rule]
    after=(cells-MID[NEAR]+A//2)%A-A//2>0
    BETWEEN[:]=(ITEM[NEAR]!=ITEM[(NEAR+1)%N])&after&(R.item<0)
    relaxed.cache_clear()
    return int(sum(NEAR!=original))


def candidates():
    result=[]
    for rule in ('pair','clip'):
        for g,o in FAM:
            valid,_=flexible(rule,g,o)
            for d in (1,-1):
                result.extend((rule,g,o,d,h) for h in selected(valid))
    return result


def run(out):
    rows=[]
    for loc,f,words in corpus('zl'):
        if not any(TARGET.search(w) for w in words):
            t,e=prepare(words)
            rows.append((loc,f,t,set(e)))
    stats=[]
    local=[]
    for rule in ('original','forward','arc'):
        changes=use(rule)
        for h in (173,174,175):
            pools=domain('pair','follow',2,h)
            for j in (11,13):
                ray=int(details(h,'follow',2,1)[j])
                nearest=NEAR[ray]
                local.append(dict(rule=rule,h=h,arm=2,slot=j+1,ray=ray,selected=nearest,
                                  sign=SIGNS[nearest],arc=HIT[ray],prefixes=' '.join(''.join(w) for w in pools[1][j])))
        settings=candidates()
        for kind in ('short','relax'):
            values=costs(rows,arrays(settings,kind),'word')
            for f in (1,0):
                keep=np.array([fold==f for _,fold,t,e in rows])
                totals=values[keep].sum(axis=0)
                for j in np.flatnonzero(totals==totals.min()):
                    key=settings[j]
                    stats.append(dict(rule=rule,changed=changes,eligible=len(settings),fold=f,
                                      kind=kind,**dict(zip(FIELDS,key)),escapes=int(totals[j])))
                    print(*stats[-1].values(),flush=True)
    use('original')
    save(out/'ties.tsv',stats)
    save(out/'local.tsv',local)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=HERE)
    run(p.parse_args().out)
