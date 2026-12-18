"""Align real spacing differences by the positions of shared signs."""
from delay import options, sample, prepare, split, safe, path, compatible, save, examine, Counter, MODES


def run(out):
    zl,it = sample('zl'),sample('it')
    common = sorted(zl.keys() & it.keys())
    data = []
    counts = Counter()
    for loc in common:
        t,g = prepare(zl[loc])
        u,h = prepare(it[loc])
        if t!=u:
            continue
        counts['same_signs'] += 1
        if g==h:
            continue
        counts['different_breaks'] += 1
        same = sorted({0,len(t)} | (set(g)&set(h)))
        for i,j in zip(same,same[1:]):
            a,b = [tuple(k-i for k in cuts if i<k<j) for cuts in (g,h)]
            if a==b:
                continue
            left,right = [tuple(split(t[i:j],c)) for c in (a,b)]
            typ = 'split_or_join' if min(len(a),len(b))==0 else 'complex'
            if len(a)==len(b)==1:
                typ = 'one_sign' if abs(a[0]-b[0])==1 else 'long_move'
            counts[typ]+=1
            r = dict(loc=loc,begin=i,end=j,zl=' '.join(left),it=' '.join(right),change=typ)
            tails = []
            for cuts in (g,h):
                tails.append(split(t[j:],tuple(x-j for x in cuts if x>j)) if j<len(t) else [])
            suffix = []
            for w,v in zip(*tails):
                if w!=v:
                    break
                suffix.append(w)
            r['common_tail']=' '.join(suffix) or '-'
            for k in MODES:
                x,y = path(left,k),path(right,k)
                decision = 'ineligible'
                if safe(left[-1]) and compatible(x,y):
                    counts[f'match_{k}']+=1
                    decision=examine(left,right,tuple(suffix),k)[0] if suffix else 'no_suffix'
                r[f'unique_{k}']=int(x is not None)+2*int(y is not None)
                r[f'result_{k}']=decision
            data.append(r)
    save(out/'natural.tsv',data)
    print('shared loci',len(common),dict(counts))
    for k in MODES:
        print(k,Counter(r[f'unique_{k}'] for r in data if r['change']=='one_sign'))


if __name__ == '__main__':
    run(options())
