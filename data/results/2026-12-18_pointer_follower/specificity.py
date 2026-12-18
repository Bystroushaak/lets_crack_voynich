"""Refit the two demonstrations after shuffling the positions of all 17 labels."""
from gate import RULES, readings, product, np
from follower import options, read, demo, save, csv


def count(words, orders):
    # A bit represents a rule. Intersect the permitted rules across boundaries.
    all_rules = (1 << len(RULES))-1
    allowed = {}
    for p,q in product(range(4),repeat=2):
        for mark in range(17):
            mask = 0
            for i,(m,a) in enumerate(RULES):
                target = p if m!=mark else ((p+a)%4 if a<4 else a-4)
                if q==target:
                    mask |= 1<<i
            allowed[p,q,mark] = mask
    truth = read(words)
    routes = []
    for path in product(*readings(words)):
        if any(xs[0] in (10,13) and p!=0 for p,xs,_ in path[1:]):
            continue
        same = path[0][0]+1 == truth.start and sum((xs for p,xs,q in path),()) == truth.slots
        borders = []
        for (_,xs,q),(p,ys,_) in zip(path,path[1:]):
            borders.append((xs[0]-1,xs[-1]-1,(q+1)%4,p,ys[0] in (10,13)))
        routes.append((same,borders))
    assert sum(same for same,b in routes)==1
    for order in orders:
        any_path = original = repeated = 0
        for same,borders in routes:
            phase = 0
            mask = all_rules
            for u,x,p,q,forced in borders:
                phase = (phase+order[x]-order[u])%17
                if not forced:
                    mask &= allowed[p,q,phase]
                if not mask:
                    break
            if same:
                original = mask
            repeated |= any_path & mask
            any_path |= mask
        yield original & ~repeated, any_path


def run(out):
    rng = np.random.default_rng(591)
    orders = [list(range(17))]+[rng.permutation(17).tolist() for _ in range(1000)]
    samples = [demo.SAMPLE,demo.SAMPLE.replace('qokchd ar','qokch dar'),'ol chey dal','o lchey dal']
    data = []
    for i,group in enumerate(zip(*(count(s.split(),orders) for s in samples))):
        (a,_),(_,b),(c,_),(_,d) = group
        mask = a & ~b & c & ~d
        data.append(dict(draw=i,passing=mask.bit_count(),second=(mask>>5)&1,
                         rules=' '.join(str(j) for j in range(len(RULES)) if (mask>>j)&1) or '-'))
    with (out/'constraints.tsv').open() as f:
        assert data[0]['rules'] == ' '.join(r['index'] for r in csv.DictReader(f,delimiter='\t') if int(r['passes']))
    print('Scrambles with a rule',sum(r['passing']>0 for r in data[1:]),'exactly one',
          sum(r['passing']==1 for r in data[1:]),'return to 2',sum(r['second'] for r in data[1:]))
    save(out/'specificity.tsv',data)


if __name__ == '__main__':
    run(options())
