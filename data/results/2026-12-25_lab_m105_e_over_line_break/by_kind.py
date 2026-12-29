import sys, random
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"))
import harness as h
def kind(w): return 'ee' if 'ee' in w else ('e' if 'e' in w else '-')
for r in ('zl','it'):
    P=[[list(l.words) for l in p[1:]] for f in h.load_b(r).values() for p in f if len(p)>=4]
    def count(P):
        c=defaultdict(int)
        for p in P:
            for a,b in zip(p,p[1:]):
                if a[-1]!=b[0]: c[kind(a[-1]),kind(b[0])]+=1
        return c
    real=count(P); rng=random.Random(1); D=[]
    for _ in range(400):
        Q=[rng.sample(p,len(p)) for p in P]; D.append(count(Q))
    print(r, sum(real.values()))
    for k in sorted(real):
        v=[d[k] for d in D]; m=sum(v)/len(v); s=(sum((x-m)**2 for x in v)/len(v))**.5
        print('  last',k[0].ljust(2),'first',k[1].ljust(2),real[k],f'{m:.1f} z {(real[k]-m)/s:+.1f}')
    for name,f in (('ee flag agree (M101)',lambda a,b:(a=='ee')==(b=='ee')),('any e agree',lambda a,b:(a=='-')==(b=='-')),('both have e, same length',lambda a,b:'-' not in (a,b) and a==b)):
        t=lambda c:sum(n for k,n in c.items() if f(*k))
        v=[t(d) for d in D]; m=sum(v)/len(v); s=(sum((x-m)**2 for x in v)/len(v))**.5
        print('  ',name,t(real),f'{m:.1f} z {(t(real)-m)/s:+.1f}  as high {sum(x>=t(real) for x in v)}/400')
