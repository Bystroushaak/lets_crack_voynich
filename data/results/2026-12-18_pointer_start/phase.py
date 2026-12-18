"""Measure phase preference with no prior requirement of a reading at home."""
from baseline import (load, exact, sample, targets, outside, options, support, readings,
                      verify, save, Counter, defaultdict)


def run(out):
    data = []
    summary = []
    for src in ('zl','it'):
        rows = [r for r in load(out/'windows.tsv') if r['src']==src]
        for r in rows:
            for field in ('length','any_fail','zero_fail'):
                r[field] = int(r[field])
        balanced = exact(rows,'line',False,'any_fail',balanced=True)
        print(src,'balanced any fail',balanced['fraction'])
        skip = {loc for loc,i,ws in targets(src)}
        by = defaultdict(Counter)
        for loc,words in sample(src).items():
            if not outside(loc) or loc in skip:
                continue
            for n in (3,4,5):
                for i in range(len(words)-n+1):
                    ws = words[i:i+n]
                    group = 'line' if not i else 'after_unreadable' if not readings(words[i-1:i+1])[0] else 'other'
                    mask = support(ws)
                    if mask and mask.bit_count()==1:
                        verify(ws)
                    by[n,group][mask]+=1
                    by[n,'all'][mask]+=1
        for (n,group),hist in sorted(by.items()):
            values = [sum(v for m,v in hist.items() if m>>j&1) for j in range(17)]
            single = [hist[1<<j] for j in range(17)]
            shared = hist[(1<<17)-1]
            rec = dict(src=src,length=n,group=group,windows=hist.total(),
                       possible=hist.total()-hist[0],all_phases=shared,
                       home=values[0],best=max(values),at_least_home=sum(v>=values[0] for v in values),
                       only_home=single[0],only_best=max(single),any_single=sum(single))
            print(*rec.values())
            summary.append(rec)
            for phase,hits in enumerate(values):
                data.append(dict(src=src,length=n,group=group,phase=phase,readable=hits,exclusive=single[phase]))
    save(out/'phase.tsv',data)
    save(out/'phase_summary.tsv',summary)


if __name__=='__main__':
    run(options())
