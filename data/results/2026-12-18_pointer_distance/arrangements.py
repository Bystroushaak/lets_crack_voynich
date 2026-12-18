"""Enumerate legal orders by discarding impossible prefixes only."""
from collections import Counter
from itertools import product, permutations
from walk import write, CONTACTS, DEMO
from passage import HERE, options, rules, read, save, sample, paths, string, readings, next_arm
from bench_search import pr


def arrange(words,rule,free):
    found=Counter()
    groups=readings(words)
    assert all(len(g)==1 for g in groups)
    cells={w:g[0] for w,g in zip(words,groups)}
    assert len(cells)==8 and all((p-j)%4!=2 or x!=1 for p,xs,q in cells.values()
                                 for j,x in enumerate(xs))
    def visit(prefix,mask,init,v):
        if len(prefix)==8:
            found[prefix]+=1
            if found[prefix]==1:
                trace=write(cells[prefix[0]][0]+1,[cells[w][1] for w in prefix],init,mask,rule)
                assert visible(trace)==prefix
            return
        _,u,q=cells[prefix[-1]]
        for w in words:
            if w in prefix:
                continue
            p,xs,_=cells[w]
            if (free or len(prefix)==1) and p==q:
                visit(prefix+(w,),mask+'C',init,(v+xs[-1]-u[-1])%17)
            if (free or len(prefix)>1) and p+1==next_arm((q+1)%4+1,v,u[-1],xs,rule):
                visit(prefix+(w,),mask+'A',init,(v+xs[-1]-xs[0])%17)
    for w,(_,xs,_) in cells.items():
        for init in range(17):
            visit((w,),'',init,(init+xs[-1]-xs[0])%17)
    return found


def visible(trace):
    return tuple(''.join(c[-1] for c in row) for row in trace)


def run(out):
    words=sample('zl')['f107r.19'][-8:]
    assert tuple(g[0][1] for g in readings(words))==DEMO
    initial=lambda ws:tuple(pr.split(w)[0] for w in ws)
    signs=initial(words)
    fixed={seq for seq in permutations(words) if initial(seq)==signs}
    assert len(fixed)==12
    models=rules(out,read(HERE.parent/'2026-12-18_pointer_prior'))
    counts,examples=[],[]
    for name,rule in [('base',set()),('single',{(4,8,15)}),('guarded',CONTACTS)]:
        exact=[]
        for mask in product('AC',repeat=7):
            for v in range(17):
                trace=write(2,DEMO,v,mask,rule)
                if visible(trace)==words:
                    exact.append((''.join(mask),v))
        for free in (False,True):
            found=arrange(words,rule,free)
            assert found[words]==sum(free or m=='CAAAAAA' for m,v in exact)
            counts.append(dict(model=name,gaps='any' if free else 'CAAAAAA',
                               possible=len(found),unique=sum(n==1 for n in found.values()),
                               same_initials=sum(seq in fixed for seq in found),original=found[words],
                               original_paths=' '.join(f'{m}/{v}' for m,v in exact if free or m=='CAAAAAA') or '-'))
            if free:
                for seq in sorted(fixed):
                    examples.append(dict(model=name,text=' '.join(seq),paths=found[seq]))
    save(out/'orders.tsv',counts)
    save(out/'initials.tsv',examples)
    with (out/'examples.tsv').open() as f:
        import csv
        for r in csv.DictReader(f,delimiter='\t'):
            ws=tuple(r['text'].split())
            rule=models[r['model']]
            results=[]
            for route in product(*readings(ws)):
                p=route[0][0]+1
                if int(r['start']) not in (0,p):
                    continue
                trace=write(p,[g[1] for g in route],int(r['phase']),'A'*(len(ws)-1),rule)
                if visible(trace)==ws:
                    results.append(string(tuple((row[0][0],tuple(c[1] for c in row)) for row in trace)))
            assert set(results)==set(r['paths'].split(' | ') if int(r['n']) else []),r


if __name__=='__main__':
    run(options())
