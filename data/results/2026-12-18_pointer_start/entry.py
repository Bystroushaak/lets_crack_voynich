"""Measure word-entry restrictions and separate pointer and phase resets."""
from baseline import (load, options, sample, targets, outside, readings, save, Counter,
                      support, target, FIXED)
from delay import prepare, demo
from three_marks import start_word


def legal(paths):
    return any(xs[0] not in (10,13) or p==0 for p,xs,q in paths)


def boundaries(out):
    data = []
    for r in load(out/'windows.tsv'):
        if r['kind']=='excluded' or r['blocked']!='1':
            continue
        ws = (r['before'],)+tuple(r['text'].split())
        first,*following = readings(ws)
        rec = {k:r[k] for k in ('src','kind','loc','position','before','text')}
        for mode in ('ordinary','before_mark','after_mark','free_pointer','free_start','zero_free',
                     'no_priority'):
            possible = []
            for v in range(17):
                states = {((q+1)%4+1,(v+xs[-1]-xs[0])%17) for p,xs,q in first}
                for j,paths in enumerate(following):
                    new = set()
                    for last,u in states:
                        for p,xs,q in paths:
                            phase = 0 if not j and mode in ('before_mark','after_mark','zero_free') else u
                            wanted = start_word(last,phase,xs[0])
                            if not j:
                                if mode=='after_mark':
                                    wanted = start_word(last,u,xs[0])
                                if mode=='free_pointer':
                                    wanted = demo.advance(p+1,xs[0])
                                if mode in ('free_start','zero_free'):
                                    wanted = p+1
                                if mode=='no_priority':
                                    wanted = target(last,u,FIXED)
                            if p+1==wanted:
                                new.add(((q+1)%4+1,(phase+xs[-1]-xs[0])%17))
                    states = new
                if states:
                    possible.append(v)
            rec[mode]=' '.join(map(str,possible)) or '-'
        assert rec['ordinary']=='-' and rec['zero_free']!='-'
        data.append(rec)
    save(out/'interventions.tsv',data)
    for src in ('zl','it'):
        for kind in ('target','control'):
            group = [r for r in data if r['src']==src and r['kind']==kind]
            print(src,kind,'blocked',len(group),
                  {k:sum(r[k]!='-' for r in group) for k in list(group[0])[6:]})


def run(out):
    detail,summary,forms = [],[],[]
    for src in ('zl','it'):
        marked = {l for l,i,ws in targets(src)}
        lines = sample(src)
        for omit in (0,1):
            c = Counter()
            freq = Counter()
            for loc,words in lines.items():
                if not outside(loc) or (omit and loc in marked):
                    continue
                shapes = readings(words)
                first = [prepare((w,))[0][0] for w in words]
                kinds = ['ordinary' if legal(p) else 'free_only' if p else 'absent' for p in shapes]
                for i,(w,paths,kind) in enumerate(zip(words,shapes,kinds)):
                    pos = 'internal' if i else 'line'
                    c[pos+'_'+kind]+=1
                    if kind=='free_only':
                        needed = ' '.join(sorted({f'{p+1}.{xs[0]}' for p,xs,q in paths}))
                        freq[w,needed,pos]+=1
                        if not omit:
                            detail.append(dict(src=src,loc=loc,position=i+1,text=w,required=needed))
                if kinds[0]!='absent':
                    options = [kind=='free_only' for ch,kind in zip(first,kinds)
                               if ch==first[0] and kind!='absent']
                    c['matched_lines']+=1
                    c['expected']+=sum(options)/len(options)
                    c['variable']+=min(options)!=max(options)
            rec = dict(src=src,omit=omit,**{k:round(c[k],4) for k in sorted(c)})
            print(rec)
            summary.append(rec)
            if not omit:
                for w,needed in sorted({(w,h) for w,h,pos in freq}):
                    forms.append(dict(src=src,text=w,required=needed,initial=freq[w,needed,'line'],
                                      internal=freq[w,needed,'internal']))
    save(out/'entry.tsv',summary)
    save(out/'forms.tsv',forms)
    save(out/'free_only.tsv',detail)
    boundaries(out)


if __name__=='__main__':
    run(options())
