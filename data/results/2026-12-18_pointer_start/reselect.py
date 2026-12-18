"""Reapply the delayed-decision rule before measuring phase sensitivity."""
from baseline import (options, targets, sample, outside, save, verify, OLD, load)
from placements import (ORDER, ACTUAL, np, admitted, unpack, starts, safe, moves,
                        compatible, product, terms, assemble)

INDEX = {p:i for i,p in enumerate(ORDER)}
TRANSLATE = np.array([[INDEX[tuple((x-v)%17 for x in p)] for v in range(17)] for p in ORDER])
assert np.array_equal(TRANSLATE[:,0],np.arange(len(ORDER)))


def phase_count(ws):
    masks = unpack(admitted(ws))[TRANSLATE]
    assert sum(int(x)<<i for i,x in enumerate(masks[ACTUAL]))==verify(ws)
    return masks.sum(axis=1)


def unique(ws):
    once = multiple = 0
    for route in terms(' '.join(ws)):
        hit = assemble(route)
        multiple |= once&hit
        once |= hit
    assert once==admitted(ws)
    return once & ~multiple


def candidates(words,i):
    a = words[i:i+2]
    if not safe(a[-1]) or not starts(a):
        return
    for _,b in moves(a):
        live = 0
        for (u,p),(v,q) in product(starts(a),starts(b)):
            if compatible(u,v):
                live |= p&q
        common = False
        for j in range(i+2,len(words)):
            if not live:
                break
            if not safe(words[j]):
                continue
            suffix = words[i+2:j+1]
            x,y = admitted(a+suffix),admitted(b+suffix)
            if common and live&x&~y:
                yield j,live&x&~y
            live &= x&y
            common = True


def run(out):
    data,summary = [],[]
    for src in ('zl','it'):
        recorded = set()
        raw,n,only,fail,both = np.zeros((5,len(ORDER)),dtype=np.int32)
        for loc,words in sample(src).items():
            if not outside(loc):
                continue
            for i in range(len(words)-3):
                outcomes = {}
                for j,good in candidates(words,i):
                    raw += unpack(good)
                    outcomes[j] = outcomes.get(j,0)|good
                if not i:
                    continue
                for j,good in outcomes.items():
                    ws = words[i:j+1]
                    selected = good & unique(ws)
                    if not selected:
                        continue
                    if (selected>>ACTUAL)&1:
                        recorded.add((loc,i,ws))
                    eligible = unpack(selected).astype(bool)
                    a = phase_count(ws)==1
                    b = phase_count(words[i-1:j+1])==0
                    n += eligible
                    only += eligible & a
                    fail += eligible & b
                    both += eligible & a & b
        assert recorded==targets(src)
        prev = [int(r['late_recorded']) for r in load(OLD/'placements.tsv') if r['src']==src]
        assert np.array_equal(raw,prev)
        for z,(p,q,r) in enumerate(ORDER):
            data.append(dict(src=src,P4=p,cw=q,ccw=r,selected=n[z],exclusive=only[z],failed=fail[z],
                             both=both[z],same_offsets=int(z in TRANSLATE[ACTUAL])))
        for title,indices in [('all',np.arange(len(ORDER))),('equal_size',np.where(n==n[ACTUAL])[0]),
                              ('rotations',TRANSLATE[ACTUAL])]:
            for key,vals in [('selected',n),('only_zero',only),('failed',fail),('both',both)]:
                subset = vals[indices]
                obs = int(vals[ACTUAL])
                rec = dict(src=src,group=title,metric=key,actual=obs,n=len(indices),
                           median=float(np.median(subset)),match_or_beat=int(sum(subset>=obs)),
                           tied=int(sum(subset==obs)))
                print(*rec.values())
                summary.append(rec)
        equal = n==n[ACTUAL]
        print('Joint thresholds',int(sum(equal & (only>=only[ACTUAL]) & (fail>=fail[ACTUAL]))),
              'of',int(sum(equal)))
    save(out/'reselected.tsv',data)
    save(out/'ranks.tsv',summary)


if __name__=='__main__':
    run(options())
