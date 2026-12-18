"""Measure the fitted third-input exception independently of the simpler rule."""
from bench_search import (options, load, save, sample, outside, folio, readings, first, count, number,
                          target, FIXED, Counter, BENCH, pr, alternatives, CASES, demo, lru_cache)
from opposite import read


def contact(arm,xs):
    if xs[0]==10 and len(xs)>2 and demo.TABLE[2][xs[2]-1] in ('d','e'):
        return 1
    return first(arm,xs,BENCH)


@lru_cache(maxsize=90000)
def guarded(ws):
    states = Counter({(0,0):1})
    for i,group in enumerate(readings(ws)):
        new = Counter()
        for (u,v),n in states.items():
            arm = target(u,v,FIXED)
            for p,xs,q in group:
                if not i or contact(arm,xs)==p+1:
                    new[(q+1)%4+1,(v+xs[-1]-xs[0])%17]+=n
        states = new
        if not states:
            break
    return sum(states.values())


def run(out):
    data = []
    changes = []
    signs = Counter()
    for loc,old,new in CASES:
        assert [guarded(tuple(w.split())) for w in (old,new)]==[1,0]
    for src in ('zl','it'):
        docs = sample(src)
        for odd in (0,1):
            c = Counter()
            for loc,ws in docs.items():
                if not outside(loc) or folio(loc)%2!=odd or len(ws)<2:
                    continue
                shapes = readings(ws)
                iso = [pr.wordrelation(w) for w in ws]
                for i,w in enumerate(ws[1:],1):
                    for p,xs,q in shapes[i]:
                        if p in (0,2) and xs[:2] in ((10,12),(10,16)):
                            signs[src,p+1,xs[1],xs[2] if len(xs)>2 else 0,w]+=1
                    old = any(first(p+1,xs,0)==p+1 for p,xs,q in shapes[i])
                    new = any(contact(p+1,xs)==p+1 for p,xs,q in shapes[i])
                    c['new_entries']+=new and not old
                    c['lost_entries']+=old and not new
                    for n in (2,3):
                        if i+1<n:
                            continue
                        t = ws[i+1-n:i+1]
                        a,b,g = number(t),count(t),guarded(t)
                        assert read(t,guard=True)[0]==g
                        c[f'base{n}']+=a==1
                        c[f'unique{n}']+=g==1
                        c[f'lost{n}']+=a==1 and g!=1
                        c[f'blocked{n}']+=a>0 and not g
                        c[f'new{n}']+=g>0 and not a
                        c[f'vs_bench_loss{n}']+=b>0 and not g
                        if n==3 and not odd:
                            alts=list(alternatives(ws,iso,i-2))
                            c['matched']+=sum(guarded(x)==1 for x in alts)/len(alts)
                        if (n==2 and old and not new) or g!=b:
                            changes.append(dict(src=src,loc=loc,pos=i+2-n,text=' '.join(t),base=a,bench=b,guard=g))
                c['lines']+=1
                c['whole']+=bool(guarded(ws))
                c['line_loss']+=bool(number(ws)) and not guarded(ws)
                assert guarded(ws)==read(ws,guard=True)[0]
            print(src,odd,dict(c),flush=True)
            data.append(dict(src=src,odd=odd,**{k:round(v,4) for k,v in c.items()}))
    save(out/'guard.tsv',[{k:r.get(k,'-') for k in data[0]} for r in data])
    save(out/'guard_changes.tsv',changes)
    save(out/'third.tsv',[dict(src=s,arm=p,second=y,third=z,word=w,n=n)
                          for (s,p,y,z,w),n in sorted(signs.items())])


if __name__=='__main__':
    run(options())
