"""Count distinct input strings compatible with different observations of the writer."""
from follower import options, samples, read, save, alternatives, prepare, split, Counter
import numpy as np


def coefficients(p):
    a = [0]*17
    for u,x in zip(p.first,p.last):
        a[x-1] += 1
        a[u-1] -= 1
    return a


def run(out):
    rng = np.random.default_rng(591)
    orders = np.array([np.arange(17)] + [rng.permutation(17) for _ in range(1000)], dtype=np.int16).T
    records, failures, summary, scores = [], [], [], []
    totals = {}
    for src, loc, pos, s in samples():
        words = s.split()
        t, g = prepare(words)
        true = read(words)
        opts = alternatives(words)
        assert [p for p in opts if p.gaps == g] == [true]
        for mode in ('words','words_start_slots'):
            if mode != 'words':
                opts = [p for p in opts if p.start == true.start and len(p.slots) == len(true.slots)]
            ref = true.features()
            labels = [p.features() for p in opts]
            rec = dict(src=src,loc=loc,pos=pos,text=s,given=mode,paths=len(opts))
            for k, value in ref.items():
                rec[k] = len({p.slots for p, f in zip(opts, labels) if f[k] == value})
            records.append(rec)
            for k in ('both', 'trace_ends'):
                if rec[k] > 1:
                    b = next(p for p, f in zip(opts, labels) if p.slots != true.slots and f[k] == ref[k])
                    failures.append(dict(src=src, loc=loc, pos=pos, given=mode, cue=k, old=s,
                        new=' '.join(split(t, b.gaps)), old_start=true.start, new_start=b.start,
                        old_slots=' '.join(map(str,true.slots)), new_slots=' '.join(map(str,b.slots)),
                        old_ends=' '.join(map(str,true.ends)), new_ends=' '.join(map(str,b.ends)),
                        old_turns=' '.join(map(str,true.trace)), new_turns=' '.join(map(str,b.trace))))
            # Collapse paths by input string AFTER checking which paths match the final position.
            paths = [p for p in opts if p.slots != true.slots]
            ids = {x:i for i,x in enumerate(sorted(set(p.slots for p in paths)))}
            residual = np.ones(1001, dtype=np.int32)
            if paths:
                indexes = np.array([ids[p.slots] for p in paths])
                diff = np.array([coefficients(p) for p in paths], dtype=np.int16) - np.array(coefficients(true), dtype=np.int16)
                for start in range(0,1001,100):
                    block = orders[:,start:start+100]
                    viable = np.zeros((len(ids),block.shape[1]), dtype=bool)
                    np.logical_or.at(viable, indexes, (diff @ block) % 17 == 0)
                    residual[start:start+100] += viable.sum(axis=0).astype(np.int32)
            assert residual[0] == rec['within']
            totals.setdefault((src,mode),np.zeros((2,1001),dtype=np.int32))
            totals[src,mode][0] += residual
            totals[src,mode][1] += residual == 1
    save(out/'readings.tsv',records)
    save(out/'failures.tsv',failures)
    for (src,mode),(remaining,unique) in totals.items():
        subset = [r for r in records if r['src']==src and r['given']==mode]
        print(src, mode, len(subset))
        for metric in ('sum_inputs', 'unique'):
            values = {k:sum(r[k] if metric=='sum_inputs' else int(r[k]==1) for r in subset) for k in ref}
            summary.append(dict(src=src,given=mode,sites=len(subset),metric=metric,**values))
            print(metric, values)
        for k, (a,b) in enumerate(zip(remaining,unique)):
            scores.append(dict(src=src,given=mode,draw=k,sum_inputs=a,unique=b))
        print('permuted median, better or equal, tied, for sum then unique',
              np.median(remaining[1:]),sum(remaining[1:]<=remaining[0]),sum(remaining[1:]==remaining[0]),
              np.median(unique[1:]),sum(unique[1:]>=unique[0]),sum(unique[1:]==unique[0]))
    save(out/'summary.tsv',summary)
    save(out/'permutations.tsv',scores)


if __name__ == '__main__':
    run(options())
