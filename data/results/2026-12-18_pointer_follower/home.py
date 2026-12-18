"""Decompose returns home and compare intact multiword lines on even folios."""
from follower import options, save, Counter, demo
from gate import corpus, triples, readings
from direct_reader import decode


def routes(ws, mode):
    choices = readings(ws)
    def visit(i, last, phase, moved, balance, states):
        if i == len(ws):
            yield states
            return
        turn = {'hold':False, 'still':not moved, 'returned':moved and phase==0,
                'invariant':not any(balance), 'second':False, 'home':phase==0}[mode]
        for p,xs,q in choices[i]:
            target = 2 if mode == "second" and not phase else (last-int(turn))%4+1
            if i and p+1 != demo.advance(target,xs[0]):
                continue
            b = list(balance)
            b[xs[0]-1] -= 1
            b[xs[-1]-1] += 1
            value = (phase+xs[-1]-xs[0])%17
            yield from visit(i+1, (q+1)%4, value, moved or len(set(xs))>1, tuple(b),
                             states+((p+1,xs,value),))
    yield from visit(0,0,0,False,(0,)*17,())


def run(out):
    stats = []
    ledger = []
    for src,fold in [('zl',1),('zl',0),('it',0)]:
        counts = Counter()
        for loc,f,words in corpus(src):
            if f!=fold:
                continue
            for i,ws in triples(words):
                counts['sites'] += 1
                for mode in ('hold','still','returned','invariant','home','second'):
                    count = sum(1 for _ in routes(ws,mode))
                    counts[mode] += count==1
                    if mode in ('hold','home','second'):
                        assert count == decode(ws,{"hold":0,"home":3,"second":5}[mode])
            if fold or len(words)<2:
                continue
            ws = tuple(words)
            counts['lines'] += 1
            for mode in ('hold','home','second'):
                opts = list(routes(ws,mode))
                counts[mode+'_full'] += bool(opts)
                counts[mode+'_unique'] += len(opts)==1
                for path in opts:
                    ledger.append(dict(src=src,loc=loc,mode=mode,text=' '.join(ws),
                          route=' / '.join(f'{p} [{",".join(map(str,xs))}] {v}' for p,xs,v in path)))
        rec = dict(src=src,fold=fold,**counts)
        stats.append(rec)
        print(rec)
    save(out/'lines.tsv',ledger)
    save(out/'home.tsv',[{k:r.get(k,'-') for k in stats[-1]} for r in stats])


if __name__ == '__main__':
    run(options())
