"""Count all legal left extensions and compare length-matched sets of six excerpts."""
import sys
import argparse
import re
from pathlib import Path
from collections import Counter, defaultdict
from functools import lru_cache

HERE = Path(__file__).resolve().parent
OLD = HERE.parent/'2026-12-18_pointer_delay'
sys.path.insert(0,str(OLD))
from delay import save, load, sample, readings
from transfer import number, outside, FIXED, target
from three_marks import read


def options():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=HERE)
    return p.parse_args().out


def folio(loc):
    return int(re.match(r'f(\d+)',loc)[1])


def targets(src):
    return {(r['loc'],int(r['pair'])-1,tuple(r['recorded'].split())) for r in load(OLD/'preceding.tsv')
            if r['src']==src}


@lru_cache(maxsize=30000)
def support(ws):
    choices = readings(ws)
    mask = 0
    if all(choices):
        # At a word boundary the stored state is the last pointer used.
        for initial in range(17):
            live = {(0,initial)}
            for i,opts in enumerate(choices):
                new = set()
                for p,xs,q in opts:
                    for last,v in live:
                        wanted = 1 if xs[0] in (10,13) else target(last,v,FIXED)
                        if not i or p+1==wanted:
                            new.add(((q+1)%4+1,(v+xs[-1]-xs[0])%17))
                live = new
                if not live:
                    break
            if live:
                mask |= 1<<initial
    return mask


def verify(ws):
    a = support(ws)
    b = sum((1<<v) for v in range(17) if read(ws,v)[0])
    assert a==b, (ws,a,b)
    return a


def sites(src):
    chosen = targets(src)
    assert len(chosen)==6 and len({loc for loc,i,x in chosen})==6
    marked = {l for l,i,x in chosen}
    result = []
    for loc,words in sample(src).items():
        if not outside(loc):
            continue
        for n in (4,5):
            for i in range(1,len(words)-n+1):
                ws = words[i:i+n]
                if number(ws)!=1:
                    continue
                tag = 'target' if (loc,i,ws) in chosen else 'excluded' if loc in marked else 'control'
                assert read(ws,0)[0]==1
                before = words[i-1]
                whole = (before,)+ws
                maybe = verify(whole)
                alone = bool(readings(whole)[0])
                assert not maybe or alone
                placements = [(w,)+ws for j,w in enumerate(words) if not i<=j<i+n]
                possible = [support(t) for t in placements]
                prior = [bool(readings(t)[0]) for t in placements]
                result.append(dict(src=src,kind=tag,loc=loc,position=i+1,length=n,end=int(i+n==len(words)),
                    before=before,text=' '.join(ws),phases=' '.join(str(v) for v in range(17) if maybe>>v&1) or '-',
                    zero_fail=int(not maybe&1),any_fail=int(not maybe),missing=int(not alone),
                    blocked=int(alone and not maybe),alternatives=len(placements),
                    mean_zero=sum(not m&1 for m in possible)/len(placements),
                    mean_any=possible.count(0)/len(placements),mean_missing=prior.count(False)/len(placements)))
    assert sum(r['kind']=='target' for r in result)==6
    return result


def exact(rows,group,match_end,key,balanced=False):
    # Coefficient counts for selecting at most one window from each line/folio.
    def category(r):
        return r['length'], r['end'] if match_end else -1
    ref = [r for r in rows if r['kind']=='target']
    goal = Counter(category(r) for r in ref)
    if balanced:
        assert not match_end
        goal = Counter({(4,-1):3,(5,-1):3})
    labels = sorted(goal)
    need = tuple(goal[k] for k in labels)
    observed = sum(r[key] for r in ref)
    units = defaultdict(Counter)
    for r in rows:
        if r['kind']!='control' or category(r) not in labels:
            continue
        unit = r['loc'] if group=='line' else folio(r['loc'])
        units[unit][labels.index(category(r)),r[key]]+=1
    counts = Counter({((0,)*len(need),0):1})
    for choices in units.values():
        nxt = counts.copy()
        for (used,k),ways in counts.items():
            for (idx,hit),multiplicity in choices.items():
                if used[idx]<need[idx]:
                    dest = used[:idx]+(used[idx]+1,)+used[idx+1:]
                    nxt[dest,k+hit]+=ways*multiplicity
        counts = nxt
    hist = [counts[need,j] for j in range(7)]
    tot = sum(hist)
    tail = sum(hist[observed:])
    return dict(src=ref[0]['src'],unit=group,match_end=int(match_end),metric=key,observed=observed,
                total=tot,at_least=tail,fraction=round(tail/tot,8) if tot else '-',
                **{f'n{i}':v for i,v in enumerate(hist)})


def run(out):
    data,summary,stats = [],[],[]
    for src in ('zl','it'):
        rows = sites(src)
        data.extend(rows)
        for group in ('target','control'):
            for n in (4,5,0):
                r = [x for x in rows if x['kind']==group and n in (0,x['length'])]
                rec = dict(src=src,kind=group,length=n or 'all',windows=len(r),lines=len({x['loc'] for x in r}),
                    **{k:round(sum(x[k] for x in r),4) for k in ('end','zero_fail','any_fail','missing','blocked',
                                                               'mean_zero','mean_any','mean_missing')})
                print(*rec.values())
                summary.append(rec)
        for unit,edge in [('line',False),('line',True),('folio',False)]:
            for k in ('zero_fail','any_fail','missing'):
                rec = exact(rows,unit,edge,k)
                stats.append(rec)
                print(*list(rec.values())[:8])
    save(out/'windows.tsv',data)
    save(out/'summary.tsv',summary)
    save(out/'sets.tsv',stats)


if __name__=='__main__':
    run(options())
