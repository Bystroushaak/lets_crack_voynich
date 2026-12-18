"""Frozen I586 lookahead over word-aligned and free-space spans."""
from __future__ import annotations
from collections import Counter, defaultdict
from functools import lru_cache
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import accumulate, product
from pathlib import Path
import argparse
import csv
import re
import random
import time

PIN = {
    'corpus/tokens.tsv': '1dc178227db77ef21521a3d0036718d6514cefe1c0439a2aa05cc7507799817f',
    'corpus/tokens_it.tsv': '96a9bd0426ad0a767c43dbc3767b37538dcd259089bace67131e431d0db8ae84',
    'results/2026-12-17_pointer_cost/lookahead.py': 'fcd7b8fe210cf707b0a831f2e5a702021f51d358ec2934789e11723579ef3742',
    'results/2026-12-17_pointer_cost/contacts.tsv': '432192a631a7c5139652e68aa538b351dac8575aa2f67992635abd903090dbdf',
}
SPLIT = re.compile(r'ch|sh|.')
ZERO = (0,) * 16
IDENT = tuple(int(i//4 == i%4) for i in range(16))
HEADS = {'o': ('q',), 'k': ('q', 'o'), '$': ('q', 'o', 'k')}
TABLE: tuple
OPT: tuple
UP: object

@lru_cache(None)
def split(w):
    return tuple(SPLIT.findall(w))

def bucket(sign):
    return sign if sign in ('o', 'k') else '$'

def load(data):
    global TABLE, OPT, UP
    for name, expect in PIN.items():
        assert sha256((data/name).read_bytes()).hexdigest() == expect, name
    path = data/'results/2026-12-17_pointer_cost'
    spec = spec_from_file_location('i586_lookahead', path/'lookahead.py')
    UP = module_from_spec(spec)
    spec.loader.exec_module(UP)
    TABLE = tuple(tuple(split(s) for s in row) for row in UP.TABLE)
    db = defaultdict(dict)
    with (path/'contacts.tsv').open() as f:
        for r in csv.DictReader(f, delimiter='\t'):
            p, slot = (int(x)-1 for x in r['contact'].split('.'))
            if r['model'] == 'one':
                db[p][slot] = r['copy'], int(r['exception'])
    for p, row in enumerate(UP.TABLE):
        for slot, piece in enumerate(row):
            pinned, exc = db[p][slot]
            assert (p, slot) == (2, 0) if exc else piece == pinned
    opt = []
    for p, row in enumerate(TABLE):
        heads = defaultdict(list)
        for slot, piece in enumerate(row):
            if (p, slot) == (2, 0):
                for need, choice in HEADS.items():
                    heads['q'].append((choice, need, slot))
            else:
                heads[piece[0]].append((piece, None, slot))
        opt.append(dict(heads))
    OPT = tuple(opt)

def rows(path):
    by_line = defaultdict(list)
    raw = 0
    with path.open() as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['kind'] != 'P':
                continue
            raw += 1
            p = r['page']
            if p in ('f57v','f66r','f108v','fRos'):
                continue
            if int(re.match(r'f(\d+)', p)[1]) % 2:
                continue
            assert ('?' in r['written']) == (r['noise'] == 'unreadable')
            by_line[p,r['locus']].append((int(r['place']),r['written']))
    for (p, loc), group in by_line.items():
        assert [x for x,w in group] == list(range(1, len(group)+1))
        ws = tuple(w for _,w in group)
        if all('?' not in w for w in ws):
            yield p, p+'.'+loc, ws
    assert raw == (35075 if path.name=='tokens.tsv' else 34491)

@lru_cache(None)
def wordrelation(w, end='$'):
    return relation(split(w), end)

@lru_cache(200000)
def relation(signs, end='$'):
    # Four initial rows; current column is pointer for the next slot.
    n = len(signs)
    mat = [0]*16
    for a in range(4):
        dp = [[0]*4 for _ in range(n+1)]
        dp[0][a] = 1
        for i, now in enumerate(signs):
            for p,v in enumerate(dp[i]):
                if v:
                    for piece,need,slot in OPT[p].get(now,()):
                        j = i + len(piece)
                        if signs[i:j] != piece:
                            continue
                        if need is not None and need != (bucket(signs[j]) if j < n else end):
                            continue
                        dp[j][(p-1)%4] += v
        mat[4*a:4*a+4] = dp[n]
    return tuple(mat)

@lru_cache(150000)
def times(a,b):
    if not (any(a) and any(b)):
        return ZERO
    return tuple(sum(a[4*i+k]*b[4*k+j] for k in range(4)) for i,j in product(range(4), repeat=2))

@lru_cache(None)
def masks(mat):
    return tuple(sum(1<<j for j in range(4) if mat[i*4+j]) for i in range(4))

@lru_cache(None)
def advance(state, m):
    return (m[0] if state&1 else 0) | (m[1] if state&2 else 0) | (m[2] if state&4 else 0) | (m[3] if state&8 else 0)

def compose(rs):
    res = IDENT
    for r in rs:
        res = times(res,r)
        if res == ZERO:
            break
    return res

def independent_read(signs, cuts, end='$'):
    # Enumerate slot candidates ignoring lookahead, then run the standalone
    # writer to score outputs. The only extra input is a sentinel when testing
    # an endpoint with a physically observed next o/k.
    n = len(signs)
    def visit(i,p,slots,ls):
        if i == n:
            yield slots,ls
            return
        cut = next((z for z in cuts if z>i), n)
        for slot,piece in enumerate(TABLE[p],1):
            choices = tuple(HEADS.values()) if (p,slot)==(2,1) else (piece,)
            for s in choices:
                j = i+len(s)
                if j<=cut and signs[i:j]==s:
                    yield from visit(j,(p-1)%4,slots+[slot],ls+[len(s)])
    r = [0]*16
    for p in range(4):
        for slots,lengths in visit(0,p,[],[]):
            nxt = (p-len(slots))%4
            trailing = [] if end=='$' or nxt!=1 else [
                next(j for j,piece in enumerate(UP.TABLE[1],1) if piece[0]==end)
            ]
            if not trailing and end=='o' and nxt==1:
                raise AssertionError
            replay = UP.write(p+1, slots + trailing)[:len(slots)]
            if tuple(x for piece in replay for x in split(piece)) != signs:
                continue
            if tuple(map(lambda s:len(split(s)), replay)) != tuple(lengths):
                continue
            r[p*4+nxt] += 1
    return tuple(r)

def count_pairwise(relations):
    return all(times(a,b)!=ZERO for a,b in zip(relations,relations[1:]))

def exact_null(ws, iso, a, b, mode='strict'):
    """Prefix fixed; uniform labelled choices, no position reused."""
    profiles = [(split(w)[0], m!=ZERO) for w,m in zip(ws,iso)]
    pools = defaultdict(list)
    for ix, profile in enumerate(profiles):
        if ix != a:
            pools[profile].append(ix)
    targets = profiles[a+1:b]
    factors = Counter(targets)
    denom = 1
    for target,k in factors.items():
        # Distinct match classes do not share positions.
        m = len(pools[target])
        for j in range(k):
            denom *= m-j
    assert denom >= 1
    if mode == 'cross':
        def rec(seq, used):
            i = len(seq)-1
            if i == len(targets):
                return int(relation(tuple(x for j in seq for x in split(ws[j])))!=ZERO)
            return sum(rec(seq+(j,),used|1<<j) for j in pools[targets[i]] if not used>>j&1)
        return rec((a,),1<<a),denom

    def rec(i, prev, state, used):
        if not state:
            return 0
        if i == len(targets):
            return int(bool(advance(state,masks(iso[prev]))))
        profile = targets[i]
        state = advance(state,masks(wordrelation(ws[prev],bucket(profile[0]))))
        return sum(rec(i+1,j,state,used|1<<j) for j in pools[profile] if not used>>j&1)
    return rec(0,a,15,1<<a),denom

def save(path, data):
    if not data:
        return
    with path.open('w') as f:
        out=csv.DictWriter(f,fieldnames=data[0].keys(),delimiter='\t',lineterminator='\n')
        out.writeheader()
        out.writerows(data)

def encode_path(signs, cuts, end='$'):
    # Optional trace of first observed reading, using the lookup and an explicit
    # slot path, then independently verifying emitted signs via the writer.
    n=len(signs)
    def walk(i,p):
        if i==n:
            yield ()
            return
        ceiling=next((z for z in cuts if z>i), n)
        for piece,need,slot in OPT[p].get(signs[i],()):
            j=i+len(piece)
            if j>ceiling or signs[i:j]!=piece:
                continue
            if need is not None and need != (bucket(signs[j]) if j<n else end):
                continue
            for rest in walk(j,(p-1)%4):
                yield ((p+1,slot+1,''.join(piece)),)+rest
    for p in range(4):
        paths=list(walk(0,p))
        if paths:
            return ' '.join(f'{a}.{j}:{w}' for a,j,w in paths[0])
    return ''

def panel(data,src,ledger,pages,strict_long):
    stats=defaultdict(Counter)
    folds=Counter()
    for p,loc,ws in rows(data):
        n=len(ws)
        iso=[wordrelation(w) for w in ws]
        ext=[wordrelation(w,bucket(split(ws[i+1])[0])) if i+1<n else iso[i]
             for i,w in enumerate(ws)]
        folds['lines']+=1
        folds['words']+=n
        folds['isolated']+=sum(x!=ZERO for x in iso)
        folds['pairs_at_risk']+=sum(x!=ZERO for x in iso[:-1])
        folds['pairs_both_readable']+=sum(x!=ZERO and y!=ZERO for x,y in zip(iso,iso[1:]))
        folds['upstream_pairs']+=sum(times(x,y)!=ZERO for x,y in zip(iso,iso[1:]))
        folds['old_fullword_reset']+=all(x!=ZERO for x in iso)
        text=tuple(z for w in ws for z in split(w))
        edges=(0,*accumulate(len(split(w)) for w in ws))
        complete_strict=compose(ext[:-1]+iso[-1:])
        complete_cross=relation(text)
        folds['full_strict']+=complete_strict!=ZERO
        folds['full_strict_unique']+=sum(complete_strict)==1
        folds['full_cross']+=complete_cross!=ZERO
        folds['full_cross_unique']+=sum(complete_cross)==1
        folds['multi_lines']+=n>1
        folds['multi_full_strict']+=n>1 and complete_strict!=ZERO
        folds['multi_full_cross']+=n>1 and complete_cross!=ZERO
        if complete_strict!=ZERO:
            folds['max_complete_strict']=max(n,folds['max_complete_strict'])
        if complete_cross!=ZERO:
            folds['max_complete_cross']=max(n,folds['max_complete_cross'])
        if complete_cross!=ZERO or complete_strict!=ZERO:
            folds['full_path_mass_strict']+=sum(complete_strict)
            folds['full_path_mass_cross']+=sum(complete_cross)
        for a in range(n):
            carry=IDENT
            for q in range(a,n):
                b=q+1
                k=b-a
                fixed=times(carry,iso[q])
                exposed=times(carry,ext[q])
                carry=exposed
                glyphs=text[edges[a]:edges[b]]
                cross=relation(glyphs)
                assert sum(fixed)<=sum(cross)
                cuts=tuple(x-edges[a] for x in edges[a+1:b])
                if fixed!=ZERO:
                    folds['max_strict']=max(folds['max_strict'],k)
                    if k>=5:
                        strict_long[src,loc,a+1,k]=ws[a:b]
                if cross!=ZERO:
                    folds['max_cross']=max(folds['max_cross'],k)
                if k>=5 and cross!=ZERO:
                    ledger.append(dict(src=src,loc=loc,first=a+1,last=b,k=k,
                                       distinct_spelling=' '.join(ws[a:b]),strict_paths=sum(fixed),
                                       cross_paths=sum(cross),kind='long_span',
                                       trace=encode_path(glyphs,cuts if fixed!=ZERO else ())))
                if k<2 or k>5:
                    continue
                # Exercise an independent, slower candidate search and the
                # standalone forward writer at every actual held 2–5-window.
                assert independent_read(glyphs,cuts)==fixed, (src,loc,a,b,'aligned')
                assert independent_read(glyphs,())==cross, (src,loc,a,b,'cross')
                if exposed!=fixed:
                    assert independent_read(glyphs,cuts,bucket(split(ws[b])[0]))==exposed
                rs=ext[a:q]+[iso[q]]
                pw=count_pairwise(rs)
                s=stats[k]
                s['windows']+=1
                s['all_isolated']+=all(x!=ZERO for x in iso[a:b])
                s['pairwise']+=pw
                s['strict']+=fixed!=ZERO
                s['strict_unique']+=sum(fixed)==1
                s['end_head_changes']+=exposed!=fixed
                s['end_head_changes_pass']+=(exposed!=ZERO)!=(fixed!=ZERO)
                s['cross']+=cross!=ZERO
                s['cross_unique']+=sum(cross)==1
                assert not fixed!=ZERO or pw
                if pw and fixed==ZERO:
                    ledger.append(dict(src=src,loc=loc,first=a+1,last=b,k=k,
                                       distinct_spelling=' '.join(ws[a:b]),strict_paths=0,
                                       cross_paths=sum(cross),kind='incoherent_local_joins',
                                       trace=' / '.join(str(masks(x)) for x in rs)))
                nh, nd=exact_null(ws,iso,a,b)
                probability=nh/nd
                ch, cd=exact_null(ws,iso,a,b,mode='cross')
                assert nd==cd
                s['expected_cross']+=ch/cd
                s['expected']+=probability
                s['control_nontrivial_denoms']+=nd>1
                s['control_variable_sites']+=0<nh<nd
                s['strict_given_alt']+=nd>1 and fixed!=ZERO
                s['expected_given_alt']+=probability*(nd>1)
                s['null_valid_assignments']+=nh
                s['null_all_assignments']+=nd
                pg=pages[src,k,p]
                pg['windows']+=1
                pg['real']+=fixed!=ZERO
                pg['expected']+=probability
                pg['real_cross']+=cross!=ZERO
                pg['expected_cross']+=ch/cd
    return stats,folds

def bootstrap(pages,src,k,mode='',seed=586,n_boot=5000):
    # Descriptive page block resampling; adjacent windows stay together.
    # Test folios need not be statistically exchangeable with the manuscript.
    data=list(x for (s,kk,p),x in sorted(pages.items()) if (s,kk)==(src,k))
    rng=random.Random(seed)
    sims=[]
    for _ in range(n_boot):
        draw=rng.choices(data,k=len(data))
        sims.append(sum(z['real'+mode]-z['expected'+mode] for z in draw)/sum(z['windows'] for z in draw))
    sims.sort()
    return sims[int(n_boot*.025)],sims[int(n_boot*.975)]

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('upstream',type=Path, help='pinned upstream checkout')
    ap.add_argument('--out',type=Path,required=True,help='output directory for replay tables')
    ap.add_argument('--details',action='store_true',help='also write example paths and page counts')
    a=ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    start=time.perf_counter(),time.process_time()
    data=a.upstream/'data'
    load(data)
    ledger=[]; results=[]; summaries=[]; pages=defaultdict(Counter); long={}
    for src,fn in [('zl','tokens.tsv'),('it','tokens_it.tsv')]:
        stats,folds=panel(data/f'corpus/{fn}',src,ledger,pages,long)
        for k,s in sorted(stats.items()):
            lo,hi=bootstrap(pages,src,k)
            c_lo,c_hi=bootstrap(pages,src,k,'_cross')
            results.append(dict(src=src,k=k,**s,delta_per_1000=1000*(s['strict']-s['expected'])/s['windows'],
                                page_boot_lo_per_1000=1000*lo,page_boot_hi_per_1000=1000*hi,
                                cross_delta_per_1000=1000*(s['cross']-s['expected_cross'])/s['windows'],
                                cross_boot_lo_per_1000=1000*c_lo,cross_boot_hi_per_1000=1000*c_hi))
        print(src,*folds.items(),flush=True)
        print(src,[(k,s['windows'],s['all_isolated'],s['pairwise'],s['strict'],round(s['expected'],3),s['cross']) for k,s in sorted(stats.items())],flush=True)
        expect=(1915,16145,8326,7436,4138,1583) if src=='zl' else (1993,16576,8310,7395,4009,1480)
        fields=['lines','words','isolated','pairs_at_risk','pairs_both_readable','upstream_pairs']
        assert tuple(folds[k] for k in fields)==expect, (src,folds,expect)
        summaries.append(dict(src=src,**folds))
    overlap=[]
    for (src,loc,i,k),ws in sorted(long.items()):
        if src=='zl' and long.get(('it',loc,i,k))==ws:
            overlap.append(dict(locus=loc,first=i,last=i+k-1,k=k,words=' '.join(ws)))
    print(f'exact overlap (strict, same locus and same word offsets at least 5 words): {len(overlap)}')
    save(a.out/'summary.tsv',summaries)
    save(a.out/'spans.tsv',results)
    if a.details:
        save(a.out/'examples.tsv', ledger)
        save(a.out/'agreeing_long.tsv', overlap)
        save(a.out/'pages.tsv', [dict(src=s,k=k,page=p,**vals)
                                 for (s,k,p),vals in sorted(pages.items())])
    print('elapsed wall / self CPU: %.3f / %.3f s' % (time.perf_counter()-start[0],time.process_time()-start[1]))

if __name__=='__main__':
    main()
