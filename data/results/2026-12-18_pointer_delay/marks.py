"""Count all assignments of the eight actions to 17 follower positions."""
from delay import options, save, demo, readings, Counter, lru_cache, decode
from itertools import product
from math import comb

CASES = (
    ('f40r.5',demo.SAMPLE,demo.SAMPLE.replace('qokchd ar','qokch dar')),
    ('f80v.22','ol chey dal','o lchey dal'),
    ('f58v.31','chor kar okal qokeey','chork ar okal qokeey'),
    ('f108r.33','okeol chdy okar okedy','okeo lchdy okar okedy'),
)
NAMES = ['hold','+1','+2','+3','P1','P2','P3','P4']


def next_pointer(last, action):
    return (last+action)%4 if action<4 else action-4


@lru_cache(None)
def terms(text):
    # Every route is a conjunction of allowed action sets by position.
    # Preserve duplicate terms, which correspond to different input routes.
    result = []
    for path in product(*readings(text.split())):
        allowed = {}
        phase = 0
        for (_,xs,q),(p,ys,_) in zip(path,path[1:]):
            phase = (phase+xs[-1]-xs[0])%17
            if ys[0] in (10,13):
                if p!=0:
                    break
                continue
            mask = sum(1<<j for j in range(8) if next_pointer((q+1)%4,j)==p)
            allowed[phase] = allowed.get(phase,255)&mask
            if not allowed[phase]:
                break
        else:
            result.append(tuple(sorted(allowed.items())))
    return tuple(result)


def accept(routes, program):
    return sum(all((mask>>program.get(i,0))&1 for i,mask in route) for route in routes)


def constraints(cases):
    return tuple((target,terms(w)) for loc,a,b in cases for target,w in ((1,a),(0,b)))


def condition(group,i,j):
    output = []
    for n,routes in group:
        left = []
        for term in routes:
            if any(k==i and not ((m>>j)&1) for k,m in term):
                continue
            new = tuple((k,m) for k,m in term if k!=i)
            if new:
                left.append(new)
            else:
                n-=1
        if n<0 or n>len(left):
            return None
        if left:
            output.append((n,tuple(left)))
    return tuple(output)


def solve(group, actions, report=False):
    @lru_cache(None)
    def visit(g, slots):
        if g is None or any(n>len(r) for n,r in g):
            return ()
        if not g:
            return tuple(comb(slots,k)*(len(actions)-1)**k for k in range(slots+1))
        i = Counter(k for n,r in g for t in r for k,m in t).most_common(1)[0][0]
        total = [0]*(slots+1)
        for j in actions:
            for k,v in enumerate(visit(condition(g,i,j),slots-1)):
                total[k+bool(j)] += v
        return tuple(total)
    poly = visit(group,17)
    paths = []
    if report and sum(poly):
        def walk(g,slots,budget,prog):
            if not g:
                assert budget==0
                paths.append(prog)
                return
            i = Counter(k for n,r in g for t in r for k,m in t).most_common(1)[0][0]
            for j in actions:
                h = condition(g,i,j)
                idx = budget-bool(j)
                if idx>=0 and visit(h,slots-1) and visit(h,slots-1)[idx]:
                    walk(h,slots-1,idx,prog|{i:j} if j else prog)
        k = next(i for i,v in enumerate(poly) if v)
        walk(group,17,k,{})
        assert len(paths)==poly[k]
    visit.cache_clear()
    return poly,paths


def show(prog):
    return ' '.join(f'{i}:{NAMES[j]}' for i,j in sorted(prog.items())) or '-'


def run(out):
    data = []
    for loc,a,b in CASES:
        for text in (a,b):
            for i,j in product(range(17),range(1,8)):
                assert accept(terms(text),{i:j}) == decode(tuple(text.split()),1+i*7+j-1)
    for subset,cases in [('original',CASES[:2]),('delayed',CASES[2:]),('all',CASES)]:
        group = constraints(cases)
        for j in range(1,9):
            actions = (0,j) if j!=8 else tuple(range(8))
            poly,paths = solve(group,actions,subset=='all' and j==8)
            name = NAMES[j] if j!=8 else 'mixed'
            print(subset,name,sum(poly),next(((k,n) for k,n in enumerate(poly) if n),'-'),flush=True)
            data.append(dict(subset=subset,action=name,count=sum(poly),
                             **{f'marks{k}':v for k,v in enumerate(poly)}))
    save(out/'marks.tsv',data)
    if paths:
        print('minimal programs',len(paths),[show(p) for p in paths[:10]])
        for p in paths:
            assert all(accept(r,p)==n for n,r in group)
        save(out/'programs.tsv',[dict(program=show(p)) for p in paths])


if __name__ == '__main__':
    run(options())
