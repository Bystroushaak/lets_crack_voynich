"""Enumerate the orders of the longest new complete outside ZL line."""
from itertools import permutations
from bench_search import options, save, sample, load, Counter, count, number
from guarded import guarded
from narrow import minimal
from delay import prepare
from opposite import read


def initial(w):
    return prepare((w,))[0][0]


def run(out):
    data = []
    docs = sample('zl')
    lines = [r for r in load(out/'lines.tsv') if r['src']=='zl' and r['base']=='0']
    best = max(lines,key=lambda r:len(r['text'].split()))
    assert best['loc']=='f54v.4'
    ws = tuple(best['text'].split())
    assert ws==docs[best['loc']]==sample('it')[best['loc']]
    hist = Counter()
    for seq in sorted(set(permutations(ws))):
        fixed = list(map(initial,ws))==list(map(initial,seq))
        n,m,g,r = number(seq),count(seq),guarded(seq),minimal(seq)
        if fixed or m or r:
            assert read(seq,narrow=True)[0]==r
            assert read(seq)[0]==m and read(seq,guard=True)[0]==g
        for match in ('all','initials') if fixed else ('all',):
            hist[match,'orders']+=1
            for key,score in (('base',n),('bench',m),('guard',g),('narrow',r)):
                hist[match,key]+=score==1
                hist[match,key+'_any']+=score>0
        if n or m or g or r or fixed:
            data.append(dict(text=' '.join(seq),initials=int(fixed),base=n,bench=m,guard=g,narrow=r))
    save(out/'orders.tsv',data)
    for match in ('all','initials'):
        print(match,{k:v for (a,k),v in hist.items() if a==match})
    for j in range(len(ws)):
        w = ws[j:]
        print(' '.join(w),[v for v in range(17) if read(w,v)[0]])


if __name__=='__main__':
    run(options())
