"""Find the first difference between the two prefixes and mask the last sign."""
from follower import options, save, demo
from home import routes
from direct_reader import decode, RULES, rule_name
from constrain import test


def run(out):
    original = demo.SAMPLE
    shifted = original.replace('qokchd ar','qokch dar')
    short = 'ol chey dal','o lchey dal'
    data = []
    for n in (8,9,10,11):
        a,b = (' '.join(s.split()[:n]) for s in (original,shifted))
        for s in (a,b):
            ws = tuple(s.split())
            paths = list(routes(ws,'second'))
            assert len(paths) == decode(ws,5)
            print(' '.join(ws[6:]),[path[6:] for path in paths])
        if n>=10:
            print(n,'joint rules', [rule_name(i) for i in range(len(RULES))
                                   if test(a,b,i)==test(*short,i)==(1,0,True)])
    signs = sorted(set(''.join(''.join(r) for r in demo.TABLE))|{'g'})
    for x in signs:
        old,new = [decode(tuple((s[:-1]+x).split()),5) for s in (original,shifted)]
        data.append(dict(last_word='da'+x, recorded=old, shifted=new))
    for k in ('recorded','shifted'):
        print(k,[r['last_word'] for r in data if r[k]])
    save(out/'ending.tsv',data)


if __name__ == '__main__':
    run(options())
