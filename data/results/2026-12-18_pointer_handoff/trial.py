"""Frozen rules versus same-line labelled alternatives on held triples."""
from handoff import (HERE,Path,pr,Counter,corpus,save,RULES,name,result,product,triples,
                     readings,next_arm,argparse,np)
from collections import defaultdict
import csv


def picks(out):
    with (out/'rules.tsv').open() as f:
        rows=list(csv.DictReader(f,delimiter='\t'))
    best=[max((r for r in rows if int(r['overrides'])==k),key=lambda r:int(r['unique']))
          for k in range(3)]
    assert int(best[-1]['unique'])==max(int(r['unique']) for r in rows)
    return [0]+[int(r['index']) for r in best]


def alternatives(words,iso,i):
    profile=[(pr.split(w)[0],any(m)) for w,m in zip(words,iso)]
    for j in range(len(words)):
        if j==i or profile[j]!=profile[i+1]:
            continue
        for k in range(len(words)):
            if k!=i and k!=j and profile[k]==profile[i+2]:
                yield words[i],words[j],words[k]


def metrics(ws,ids):
    allowed,single=result(ws)
    return tuple(int(v>>j&1) for j in ids for v in (allowed,single))


def hidden(ws):
    routes=Counter()
    for path in product(*readings(ws)):
        moves=sum(a[2]!=b[0] for a,b in zip(path,path[1:]))
        routes[moves]+=1
    return routes


def run(out):
    ids=picks(out)
    trials=[]
    resets=[]
    ledger=[]
    panels=[]
    for src in ('zl','it'):
        n=0
        observed=Counter()
        matched=Counter()
        variable=Counter()
        by_page=defaultdict(Counter)
        hide=Counter()
        for loc,fold,words in corpus(src):
            if fold:
                continue
            iso=[pr.wordrelation(w) for w in words]
            for i,ws in triples(words):
                n+=1
                seen=metrics(ws,ids)
                population=list(alternatives(words,iso,i))
                values=np.array([metrics(r,ids) for r in population])
                expected=values.mean(axis=0)
                assert np.allclose(expected[0],pr.exact_null(words,iso,i,i+3)[0]/len(population))
                rec=dict(src=src,loc=loc,pos=i+1,text=' '.join(ws),assignments=len(population))
                for j,v in enumerate(seen):
                    observed[j]+=v
                    matched[j]+=expected[j]
                    variable[j]+=int(0<expected[j]<1)
                    by_page[loc.split('.')[0]][j]+=v-expected[j]
                    rec['actual'+str(j)]=v
                    rec['expected'+str(j)]=round(float(expected[j]),8)
                paths=hidden(ws)
                m=min(paths,default=-1)
                hide[m,'windows']+=1
                hide[m,'unique']+=paths[m]==1
                hide[m,'unique_any']+=sum(paths.values())==1
                rec.update(minimum=m,cheapest=paths[m],all_paths=sum(paths.values()))
                ledger.append(rec)
        assert observed[0]=={'zl':312,'it':276}[src]
        assert observed[1]=={'zl':273,'it':239}[src]
        for j,rid in enumerate(ids):
            a=2*j
            b=a+1
            r=dict(src=src,index=rid,rule=name(RULES[rid]),windows=n,
                   feasible=int(observed[a]),expected=round(matched[a],3),
                   unique=int(observed[b]),expected_unique=round(matched[b],3),
                   excess=round(observed[b]-matched[b],3),variable=variable[b])
            trials.append(r)
            print(*r.values(),flush=True)
            for page,row in sorted(by_page.items()):
                panels.append(dict(src=src,index=rid,page=page,feasible=round(row[a],8),unique=round(row[b],8)))
        for m in (-1,0,1,2):
            r=dict(src=src,minimum=m,windows=hide[m,'windows'],unique_min=hide[m,'unique'],
                   unique_any=hide[m,'unique_any'])
            resets.append(r)
            print(*r.values(),flush=True)
    save(out/'trial.tsv',trials)
    save(out/'hidden.tsv',resets)
    save(out/'triples.tsv',ledger)
    save(out/'pages.tsv',panels)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=HERE)
    run(parser.parse_args().out)
