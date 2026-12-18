"""Enumerate f107r.19 suffixes with both kinds of gap."""
from itertools import product
from walk import write, CONTACTS
from passage import HERE, options, rules, read, save, sample, paths, string, readings


def merge(ws,mask):
    words=[ws[0]]
    for gap,w in zip(mask,ws[1:]):
        if gap=='C':
            words[-1]+=w
        else:
            words.append(w)
    return tuple(words)


def run(out):
    models=rules(out,read(HERE.parent/'2026-12-18_pointer_prior'))
    assert models['guarded']==CONTACTS
    words=sample('zl')['f107r.19']
    assert words==sample('it')['f107r.19']
    data=[]
    for name in ('base','short','three','guarded'):
        rule=models[name]
        for i in range(len(words)-1):
            ws=words[i:]
            groups=readings(ws)
            for breaks in product('AC',repeat=len(ws)-1):
                mask=''.join(breaks)
                merged=merge(ws,mask)
                if not all(readings(merged)):
                    continue
                for v in range(17):
                    candidates=paths(merged,rule,v)
                    if not candidates:
                        continue
                    kept=set()
                    for route in product(*groups):
                        slots=[xs for p,xs,q in route]
                        trace=write(route[0][0]+1,slots,v,mask,rule)
                        if all(row[0][0]==r[0]+1 for row,r in zip(trace,route)):
                            assert tuple(''.join(c[-1] for c in row) for row in trace)==ws
                            kept.add(string(tuple((p+1,xs) for p,xs,q in route)))
                    assert len(kept)<=len(candidates)
                    data.append(dict(model=name,start=i+1,visible=len(ws),mask=mask,phase=v,
                                     joined=len(candidates),respect=len(kept),paths=' | '.join(sorted(kept)) or '-'))
    save(out/'suffix.tsv',data)
    for name in ('base','short','three','guarded'):
        for field in ('joined','respect'):
            subset=[r for r in data if r['model']==name and r[field]]
            if subset:
                n=max(r['visible'] for r in subset)
                best=[(r['mask'],r['phase'],r[field]) for r in subset if r['visible']==n]
                print(name,field,n,len(best),best[:5])


if __name__=='__main__':
    run(options())
