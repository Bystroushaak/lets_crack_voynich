"""Generate continuous writing and writing with a known fresh start on word two."""
from random import Random
from baseline import verify, save, options, support, read, Counter
from three_marks import write


def render(trace):
    # Reapply q lookahead across the join even after a planted reset.
    flat = sum(trace,[])
    for cell,nxt in zip(flat,flat[1:]):
        if cell[:2]==[3,1]:
            cell[3] = {'o':'q','k':'qo'}.get(nxt[3][0],'qok')
    return tuple(''.join(c[3] for c in row) for row in trace)


def run(out):
    rng = Random(593)
    data = []
    for n in (4,5):
        counts = Counter()
        for i in range(500):
            groups = [[rng.randint(1,17) for _ in range(rng.randint(1,5))] for _ in range(n+1)]
            arm,phase = rng.randint(1,4),rng.randrange(17)
            continuous = render(write(arm,groups,phase))
            mask = verify(continuous)
            assert mask>>phase&1
            counts['continuous_pass']+=1
            counts['continuous_zero']+=mask&1
            restart = rng.randint(1,4)
            cut = render(write(arm,groups[:1],phase)+write(restart,groups[1:],0))
            assert read(cut[1:],0)[0]>0
            mark = verify(cut)
            counts['same_text']+=cut==continuous
            counts['reset_compatible']+=bool(mark)
            counts['reset_detected']+=not mark
            if cut!=continuous:
                counts['changed']+=1
                counts['changed_detected']+=not mark
        print(n,dict(counts))
        data.append(dict(length=n,**counts))
    save(out/'plants.tsv',data)


if __name__=='__main__':
    run(options())
