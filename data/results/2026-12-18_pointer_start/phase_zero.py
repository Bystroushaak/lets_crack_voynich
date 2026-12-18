"""Read the zero-only exception directly from the signs and test its transfer."""
from functools import lru_cache
from baseline import save, options, outside, sample, folio, FIXED, target, Counter
from delay import demo
from conflict import phased, CASES
from priority import BASE, LOCAL, paths
from direct_reader import pr, alternatives


@lru_cache(maxsize=60000)
def decode(ws,initial=0,mode='zero'):
    @lru_cache(None)
    def visit(i,j,p,u,v):
        if i==len(ws):
            return 1,()
        total,chosen = 0,None
        for x in range(1,18):
            if j:
                arms = [(p-2)%4+1]
            elif i:
                arm = target(p,v,FIXED)
                if x==13 or (x==10 and not (arm==3 and (mode=='local' or (mode=='zero' and not v)))):
                    arm = 1
                arms = [arm]
            else:
                arms = range(1,5)
            new = (v+x-u)%17 if j else v
            for arm in arms:
                pieces = ('q','qo','qok') if (arm,x)==(3,1) else (demo.TABLE[arm-1][x-1],)
                for piece in pieces:
                    if not ws[i].startswith(piece,j):
                        continue
                    a,b = i,j+len(piece)
                    if b==len(ws[i]):
                        a,b = i+1,0
                    if (arm,x)==(3,1):
                        nxt = ws[a][b] if a<len(ws) else None
                        if piece!={'o':'q','k':'qo'}.get(nxt,'qok'):
                            continue
                    n,tail = visit(a,b,arm,x,new)
                    if n and chosen is None:
                        chosen = ((i,arm,x,new,piece),)+tail
                    total += n
        return total,chosen
    return visit(0,0,0,0,initial)


def run(out):
    examples = []
    summary = []
    for loc,old,new in CASES:
        assert [decode(tuple(w.split()))[0] for w in (old,new)]==[1,0]
    for src in ('zl','it'):
        docs = sample(src)
        row = docs['f107r.19']
        assert row[6:]==tuple('cholal dy cheeody okeeey cheodaiin aldy'.split())
        for i in range(8):
            for ws in (row[i:],row[i:7]+('dych','eeody')+row[9:]):
                possible = [j for j in range(17) if decode(ws,j)[0]]
                assert possible==[j for j in range(17) if phased(ws,j)[0]&1]
                if src=='zl':
                    print(i+1,' '.join(ws),possible)
        n,path = decode(row[6:],16)
        assert n==1
        if src=='zl':
            for j,w in enumerate(row[6:]):
                pieces = [cell for cell in path if cell[0]==j]
                examples.append(dict(word=w,arms=' '.join(str(t[1]) for t in pieces),
                       inputs=' '.join(str(t[2]) for t in pieces),end=pieces[-1][3],
                       copy=' '.join(t[-1] for t in pieces)))
            save(out/'trace.tsv',examples)
        counts = {odd:Counter() for odd in (0,1)}
        for loc,ws in docs.items():
            if not outside(loc) or len(ws)<2:
                continue
            odd = folio(loc)%2
            c = counts[odd]
            c['lines']+=1
            c['full']+=bool(decode(ws)[0])
            iso = [pr.wordrelation(w) for w in ws]
            for i,w in enumerate(ws[1:],1):
                if w in ('daiin','dy'):
                    c[w]+=1
                    c[w+'_after']+=bool(decode(ws[i-1:i+1])[0])
            for i in range(len(ws)-2):
                t = ws[i:i+3]
                b = paths(t,BASE)
                score = decode(t)[0]
                assert (score==1)==bool(phased(t)[1]&1)
                assert decode(t,0,'base')[0]==b
                assert decode(t,0,'local')[0]==paths(t,LOCAL)
                c['triples']+=1
                c['unique']+=score==1
                c['lost']+=b==1 and score!=1
                c['gained']+=b!=1 and score==1
                if not odd:
                    alt = list(alternatives(ws,iso,i))
                    c['matched']+=sum(decode(a)[0]==1 for a in alt)/len(alt)
        for odd,c in counts.items():
            if odd and src=='it':
                continue
            rec = dict(src=src,odd=odd,**{k:round(v,4) for k,v in c.items()})
            print(rec)
            summary.append(rec)
    save(out/'home.tsv',[{k:r.get(k,'-') for k in summary[0]} for r in summary])


if __name__=='__main__':
    run(options())
