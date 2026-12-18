"""Replay all decisive continuations and compare other continuations on the line."""
from delay import (options, load, sample, decode, examine, Counter, save, routes, MODES,
                   safe, prepare, demo)
from gate import RULES,rule_name
from collections import defaultdict


def side(a,b):
    if a and b:
        return 'both'
    return 'recorded' if a else 'shifted' if b else 'neither'


def replay(row):
    a,b,s = [tuple(row[k].split()) for k in ('old','new','suffix')]
    k = int(row['rule'])
    for prefix in (a,b):
        for j in range(len(s)+1):
            t = prefix+s[:j]
            n = sum(1 for _ in routes(t,MODES[k]))
            assert n == decode(t,k)
            if j==0:
                assert n==1
    return a,b,s


def compare(r,words):
    a,b = [tuple(r[k].split()) for k in ('old','new')]
    i,start = int(r['pair'])-1,int(r['start'])-1
    j = int(r['seen'])
    candidates = [ws for h in range(len(words)-j+1) if h+j<=start or h>=i+2
                  for ws in [words[h:h+j]] if all(map(safe,ws))]
    assert tuple(r['suffix'].split()) in candidates
    totals = Counter()
    for tail in candidates:
        result,seen,common,_,_ = examine(a,b,tail,int(r['rule']))
        if result in ('recorded','shifted') and seen==j:
            totals[result] += 1
    return len(candidates),totals['recorded'],totals['shifted']


def run(out):
    docs = {src:sample(src) for src in ('zl','it')}
    signs = sorted({s for arm in demo.TABLE for w in arm for s in prepare((w,))[0]})
    choices,control,trace = [],[],[]
    for r in load(out/'sites.tsv'):
        if r['result'] not in ('recorded','shifted'):
            continue
        a,b,s = replay(r)
        k = int(r['rule'])
        attrs = {key:r[key] for key in ('src','rule','loc','pair','delta','start','reserved','result','shared')}
        if all(map(safe,s)):
            total,original,shift = compare(r,docs[r['src']][r['loc']])
            control.append(dict(**attrs,blocks=total,recorded=original,shifted=shift))
        phases = defaultdict(list)
        for initial in range(17):
            counts = [decode(z+s,k,initial) for z in (a,b)]
            phases[side(*counts)].append(initial)
        stem = ''.join(prepare(s[-1:])[0][:-1])
        letters = []
        for t in (a,b):
            allowed = [x for x in signs if decode(t+s[:-1]+(stem+x,),k)]
            letters.append(' '.join(allowed) or '-')
        choices.append(dict(**attrs,old=' '.join(a),new=' '.join(b),suffix=' '.join(s),
                          **{v:' '.join(map(str,phases[v])) or '-' for v in ('recorded','shifted','both','neither')},
                          old_letters=letters[0],new_letters=letters[1]))
        if int(r['shared']):
            for label,t in [('recorded',a),('shifted',b)]:
                for j in range(len(s)+1):
                    ws = t+s[:j]
                    paths = list(routes(ws,MODES[k]))
                    for route in paths or [()]:
                        trace.append(dict(**attrs,spacing=label,step=j,text=' '.join(ws),
                            path=' / '.join(f'{p} [{",".join(map(str,xs))}] {v}' for p,xs,v in route) or '-'))
    save(out/'phases.tsv',choices)
    save(out/'controls.tsv',control)
    save(out/'traces.tsv',trace)
    print('All',len(choices),'decisions replayed,',len(control),'safe for same-line comparison')
    for src in docs:
        for rule in ('5','3'):
            group = [r for r in control if r['src']==src and r['rule']==rule and r['reserved']=='0']
            print(src,rule,'cases',len(group),'delayed',sum(bool(int(r['shared'])) for r in group),
                  'recorded vs shifted blocks',sum(r['recorded'] for r in group),sum(r['shifted'] for r in group))
    scenarios = [('f58v.31','chor kar okal qokeey','chork ar okal qokeey'),
                 ('f108r.33','okeol chdy okar okedy','okeo lchdy okar okedy'),
                 ('f40r.5',demo.SAMPLE,demo.SAMPLE.replace('qokchd ar','qokch dar')),
                 ('f80v.22','ol chey dal','o lchey dal')]
    rules = [dict(index=i,rule=rule_name(i)) for i in range(len(RULES))]
    joint = set(range(len(rules)))
    for loc,old,new in scenarios:
        for r in rules:
            r[loc]=side(*[decode(tuple(w.split()),r['index']) for w in (old,new)])
        keep = {r['index'] for r in rules if r[loc]=='recorded'}
        joint &= keep
        print(loc,len(keep),sorted(rule_name(j) for j in keep)[:14],'joint',len(joint))
    save(out/'rules.tsv',rules)


if __name__ == '__main__':
    run(options())
