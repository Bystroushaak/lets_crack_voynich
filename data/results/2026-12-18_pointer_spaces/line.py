"""Measure ambiguity and the minimum number of disclosed true spaces."""
from itertools import combinations
from space import HERE,Path,Counter,save,prepare,split,counts,paths,demo,argparse


def run(out):
    original=demo.SAMPLE.split()
    detail=[]
    summary=[]
    changes=[]
    anchors=[]
    for n in (10,11):
        words=original[:n]
        text,g=prepare(words)
        true=set(g)
        reference=sum(1<<j for j in g)
        count,path=demo.read(words)
        assert count==1
        length=len(path)
        key=bytes(x for i,p,x in path)
        expected=counts(text)
        counted=Counter()
        cases=['none','start','words','words_start','words_start_slots','original']
        logs={c:[0,set(),set(),Counter(),Counter(),Counter()] for c in cases}
        for start,xs,gaps in paths(text):
            counted[start,len(gaps),len(xs)]+=1
            keep=['none']
            if start==4:
                keep.append('start')
            if len(gaps)==len(g):
                keep.append('words')
                if start==4:
                    keep.append('words_start')
                    if len(xs)==length:
                        keep.append('words_start_slots')
            if gaps==g:
                keep.append('original')
            code=bytes(xs)
            layout=bytes(gaps)
            bits=sum(1<<j for j in gaps)
            for c in keep:
                log=logs[c]
                log[0]+=1
                log[1].add(code)
                log[2].add(layout)
                log[3].update(gaps)
                log[4][bits&reference]+=1
                if code!=key:
                    log[5][bits&reference]+=1
        assert counted==expected
        for c,(total,inputs,layouts,places,matched,different) in logs.items():
            row=dict(words=n,given=c,paths=total,inputs=len(inputs),layouts=len(layouts),
                     same_input=total-different.total(),forced=' '.join(str(j) for j in g if places[j]==total) or '-',
                     extra_paths=matched[reference]-1)
            summary.append(row)
            print(*row.values(),flush=True)
            for j in range(1,len(text)):
                detail.append(dict(words=n,given=c,position=j,before=text[j-1],after=text[j],
                                   written=int(j in true),paths_with_space=places[j],total=total))
            for target,other in [('path',matched),('input',different)]:
                found=[]
                tolerance=int(target=='path')
                if other[reference]<=tolerance:
                    for m in range(0,len(g)+1):
                        for subset in combinations(g,m):
                            want=sum(1<<j for j in subset)
                            if sum(v for mask,v in other.items() if mask&want==want)<=tolerance:
                                found.append(subset)
                        if found:
                            break
                anchors.append(dict(words=n,given=c,target=target,minimum=len(found[0]) if found else '-',
                                    sets=len(found),example=(' '.join(map(str,found[0])) or '-') if found else '-'))
        for typ in ('delete','add','move','relocate'):
            possible=set()
            for a in (true if typ!='add' else {0}):
                for b in (set(range(1,len(text)))-true if typ!='delete' else {0}):
                    if typ=='move' and abs(b-a)!=1:
                        continue
                    possible.add(tuple(sorted((true-{a})|({b} if b else set()))))
            for alt in sorted(possible):
                variants=split(text,alt)
                nr,other=demo.read(variants)
                if nr:
                    assert bytes(alt) in logs['none'][2]
                changes.append(dict(words=n,edit=typ,removed=' '.join(map(str,true-set(alt))) or '-',
                                 added=' '.join(map(str,set(alt)-true)) or '-',paths=nr,text=' '.join(variants),
                                 input=' '.join(str(x) for i,p,x in other) if nr==1 else '-'))
        del logs
    save(out/'summary.tsv',summary)
    save(out/'places.tsv',detail)
    save(out/'changes.tsv',changes)
    save(out/'anchors.tsv',anchors)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=HERE)
    run(p.parse_args().out)
