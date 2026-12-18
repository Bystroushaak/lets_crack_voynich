"""Hide the two boundaries of every uniquely read I588 held triple."""
from space import HERE,OLD,Path,save,prepare,paths,demo,csv,argparse


def run(out):
    rows=[]
    with (OLD/'triples.tsv').open() as f:
        for r in csv.DictReader(f,delimiter='\t'):
            if r['actual7']!='1':
                continue
            words=r['text'].split()
            text,g=prepare(words)
            total,path=demo.read(words)
            assert total==1
            key=tuple(x for i,p,x in path)
            a=path[0][1]
            options=list(paths(text,2))
            feasible=[(p,x,b) for p,x,b in options if len(b)==2]
            assert [(p,x) for p,x,b in feasible if b==g]==[(a,key)]
            for mode in ('words','words_start','words_start_slots'):
                if mode=='words_start':
                    feasible=[t for t in feasible if t[0]==a]
                elif mode=='words_start_slots':
                    feasible=[t for t in feasible if len(t[1])==len(path)]
                rows.append(dict(src=r['src'],loc=r['loc'],pos=r['pos'],text=r['text'],given=mode,
                                 paths=len(feasible),inputs=len({x for p,x,b in feasible}),
                                 layouts=len({b for p,x,b in feasible}),
                                 first=int(all(g[0] in b for p,x,b in feasible)),
                                 second=int(all(g[1] in b for p,x,b in feasible))))
    save(out/'triples.tsv',rows)
    summary=[]
    for src in ('zl','it'):
        for mode in ('words','words_start','words_start_slots'):
            samples=[r for r in rows if r['src']==src and r['given']==mode]
            assert len(samples)=={'zl':435,'it':397}[src]
            row=dict(src=src,given=mode,sites=len(samples),
                     **{k:sum(r[k]==1 for r in samples) for k in ['paths','inputs','layouts','first','second']})
            summary.append(row)
            print(*row.values())
    save(out/'triple_summary.tsv',summary)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=HERE)
    run(p.parse_args().out)
