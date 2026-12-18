"""Match predecessor readability and the phase sensitivity of the excerpt itself."""
from baseline import load, options, exact, verify, save, Counter
from itertools import product
from statistics import median


def tally(rows,field):
    # Reuse the binary stratum slot of the exact sampler for richer categories.
    strata = [dict(r,end=field(r)) for r in rows]
    return exact(strata,'line',True,'any_fail')


def run(out):
    data = []
    summary = []
    for src in ('zl','it'):
        rows = [r for r in load(out/'windows.tsv') if r['src']==src and r['kind']!='excluded']
        for r in rows:
            for field in ('length','end','missing','any_fail'):
                r[field]=int(r[field])
            phases = verify(tuple(r['text'].split()))
            r['breadth']=phases.bit_count()
            r['band'] = 1 if r['breadth']==1 else 2 if r['breadth']<=4 else 3 if r['breadth']<=8 else 4
            data.append({k:r[k] for k in ('src','kind','loc','position','length','text','breadth','band','missing','any_fail')})
        for label,field in [('length',lambda r:0),('readability',lambda r:r['missing']),
                            ('breadth',lambda r:r['band']),('both',lambda r:(r['missing'],r['band']))]:
            result=tally(rows,field)
            if label=='length':
                assert any(r['src']==src and r['unit']=='line' and r['metric']=='any_fail' and
                           r['match_end']=='0' and int(r['total'])==result['total'] and
                           int(r['at_least'])==result['at_least'] for r in load(out/'sets.tsv'))
            del result['match_end']
            print(src,label,result['fraction'],result['at_least'],result['total'])
            summary.append(dict(match=label,**result))
        for kind in ('target','control'):
            sub = [r for r in rows if r['kind']==kind]
            print(kind,Counter(r['band'] for r in sub),'median count',median(r["breadth"] for r in sub))
        probs = [float(r['mean_any']) for r in rows if r['kind']=='target']
        target = sum(r['any_fail'] for r in rows if r['kind']=='target')
        prob = 0
        for draw in product((0,1), repeat=len(probs)):
            if sum(draw)<target:
                continue
            weight=1
            for hit,p in zip(draw,probs):
                weight *= p if hit else (1-p)
            prob+=weight
        print(src,'same-line predecessors',round(prob,8))
    save(out/'sensitivity.tsv',summary)
    save(out/'breadth.tsv',data)


if __name__=='__main__':
    run(options())
