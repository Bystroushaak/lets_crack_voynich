"""Audit signed changes, the q seam, and the reach of the two repaired words."""
from bench_search import (load, options, save, sample, outside, readings, count, number,
                          Counter, BENCH, name, first)
from opposite import read


def run(out):
    data,seams,losses = [],[],[]
    for src in ('zl','it'):
        docs = sample(src)
        moved = Counter()
        for loc,ws in docs.items():
            if not outside(loc):
                continue
            for i,w in enumerate(ws[1:],1):
                prev = ws[i-1]
                if w not in ('daiin','dy') and not w.startswith(('och','osh','dai','dy')):
                    continue
                choices = readings((prev,w))[0]
                cue = any((q+1)%4==2 and xs[-1]==1 for _,xs,q in choices)
                if prev.endswith(('q','qo','qok')) or cue:
                    seams.append(dict(src=src,loc=loc,position=i+1,before=prev,word=w,paths=len(choices),
                                     special=int(cue),base=number((prev,w)),bench=count((prev,w))))
                if w in ('daiin','dy'):
                    a = count((prev,w))
                    assert bool(a)==bool(choices)
                    k = max((i-j for j in range(i) if count(ws[j:i+1])),default=0)
                    data.append(dict(src=src,loc=loc,position=i+1,before=prev,word=w,
                                     pair_paths=a,max_left=k,whole_prefix=count(ws[:i+1])))
        for r in load(out/'changes.tsv'):
            if r['src']!=src:
                continue
            a,b = int(r['pair_before']),int(r['pair_after'])
            if a and not b:
                losses.append(r)
            if int(r['entry_before'])!=int(r['entry_after']):
                moved[r['word']] += int(r['entry_after'])-int(r['entry_before'])
        for w in ('daiin','dy'):
            subset = [r for r in data if r['src']==src and r['word']==w]
            print(src,w,len(subset),'pairs',sum(bool(r['pair_paths']) for r in subset),
                  'unique',sum(r['pair_paths']==1 for r in subset),'prefix',sum(bool(r['whole_prefix']) for r in subset),
                  'max left',dict(sorted(Counter(r['max_left'] for r in subset).items())))
        print(src,'losses',sum(r['src']==src for r in losses),'removed entries',
              sorted((w,n) for w,n in moved.items() if n<0))
        print(src,'q edges',sum(r['src']==src for r in seams),'special contacts',
              sum(r['special'] for r in seams if r['src']==src))
    save(out/'reach.tsv',data)
    if losses:
        save(out/'losses.tsv',losses)
    if seams:
        save(out/'seams.tsv',seams)


if __name__=='__main__':
    run(options())
