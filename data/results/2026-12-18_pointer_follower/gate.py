"""Fit one alignment mark, without a supplied endpoint. Refit on shuffled coordinates."""
from follower import options, save
from handoff import corpus, triples, readings
from itertools import product
import numpy as np

RULES = [(-1,0)] + list(product(range(17),range(1,8)))
M, A = np.array(RULES,dtype=np.int16).T


def rule_name(i):
    m,a = RULES[i]
    if not a:
        return 'hold'
    return f'{m}:' + (f'+{a}' if a<4 else f'P{a-3}')


class Dataset:
    def __init__(self,src,fold):
        routes = []
        starts = []
        self.sites = 0
        for loc,f,words in corpus(src):
            if f != fold:
                continue
            for i,ws in triples(words):
                self.sites += 1
                begin = len(routes)
                for route in product(*readings(ws)):
                    # One-based slots, zero-based arms. q is the ordinary next
                    # pointer, so q+1 is the last pointer actually used.
                    borders = []
                    for (_,xs,q),(p,ys,_) in zip(route,route[1:]):
                        borders.extend([xs[0]-1,xs[-1]-1,(q+1)%4,p,ys[0] in (10,13)])
                    routes.append(borders)
                if len(routes) > begin:
                    starts.append(begin)
        self.starts = np.array(starts)
        self.rows = []
        for u,x,last,target,reset in np.array(routes,dtype=np.int16).T.reshape(2,5,-1):
            ordinary = np.where(reset,0,last) == target
            switched = np.where(A[:,None]<4,(last+A[:,None])%4,A[:,None]-4)
            success = np.where(reset,0,switched) == target
            self.rows.append((u,x,ordinary,success))

    def scores(self, order, index=slice(None)):
        valid = True
        phase = 0
        for u,x,ordinary,success in self.rows:
            phase = (phase+order[x]-order[u])%17
            valid = valid & np.where(phase==M[index,None],success[index],ordinary)
        n = np.add.reduceat(valid, self.starts, axis=-1, dtype=np.int16)
        return (n==1).sum(axis=-1)


def run(out):
    data = [Dataset('zl',1),Dataset('zl',0),Dataset('it',0)]
    print('triples', [d.sites for d in data])
    rng = np.random.default_rng(591)
    base = np.arange(17,dtype=np.int16)
    raw = [d.scores(base) for d in data]
    assert [r[0] for r in raw] == [435,435,397]
    best = int(np.argmax(raw[0]))
    print('selected', best,rule_name(best),[r[best] for r in raw],
          'training ties',int(sum(raw[0] == raw[0][best])))
    table = [dict(index=i, rule=rule_name(i), odd_zl=a,even_zl=b,even_it=c)
             for i,(a,b,c) in enumerate(zip(*raw))]
    save(out/'gates.tsv',table)
    draws = [dict(draw=0,**table[best])]
    for k in range(1,1001):
        order = rng.permutation(base)
        scores = data[0].scores(order)
        i = int(np.argmax(scores))
        a,b = [d.scores(order,i) for d in data[1:]]
        draws.append(dict(draw=k,index=i,rule=rule_name(i),odd_zl=scores[i],even_zl=a,even_it=b))
    save(out/'refits.tsv',draws)
    for name in ('odd_zl','even_zl','even_it'):
        x = np.array([r[name] for r in draws[1:]])
        orig = draws[0][name]
        print(name,orig,'median',np.median(x),'match or beat',int(sum(x>=orig)),'ties',int(sum(x==orig)))


if __name__ == '__main__':
    run(options())
