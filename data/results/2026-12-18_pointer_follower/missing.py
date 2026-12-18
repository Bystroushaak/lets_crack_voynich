"""Read with a live follower at home and no supplied ending, including hidden spaces."""
from follower import options, save, demo, prepare, graph, split, read, Counter
from direct_reader import decode
from functools import lru_cache


def enumerate_paths(text, n, rule):
    edges = graph(text)

    @lru_cache(None)
    def steps(i, p, phase):
        # The I590 graph indexes space arcs by the previous pointer.
        # At home, replace it by the pointer selected before the override.
        if not i:
            return tuple(edges[0,0])
        target = p
        if not phase:
            target = {0:p, 3:(p-2)%4+1, 5:2}[rule]
        return tuple(a for a in edges[i,p] if not a[-1])+tuple(a for a in edges[i,target] if a[-1])

    @lru_cache(None)
    def possible(i, p, prev, phase, r):
        if i==len(text):
            return r==0
        return any(g<=r and possible(j,q,x,phase if g else (phase+x-prev)%17,r-g)
                   for j,q,x,g in steps(i,p,phase))

    def visit(i,p,prev,phase,start,xs,gaps):
        if i==len(text):
            yield start,xs,gaps
            return
        for j,q,x,g in steps(i,p,phase):
            r = n-1-len(gaps)-g
            new = phase if g or not i else (phase+x-prev)%17
            if r>=0 and possible(j,q,x,new,r):
                yield from visit(j,q,x,new,start or q,xs+(x,),gaps+(i,) if g else gaps)
    yield from visit(0,0,0,0,0,(),())


def run(out):
    data = []
    for line in (demo.SAMPLE,'ol chey dal'):
        words = line.split()
        ref = read(words)
        text, gaps = prepare(words)
        for k in (0,3,5):
            opts = list(enumerate_paths(text,len(words),k))
            layouts = Counter(g for p,xs,g in opts)
            assert layouts[gaps] == decode(tuple(words),k)
            for cuts,number in layouts.items():
                assert number == decode(tuple(split(text,cuts)),k)
            for mode in ('words','words_start_slots'):
                if mode != 'words':
                    opts = [(p,xs,g) for p,xs,g in opts if p==ref.start and len(xs)==len(ref.slots)]
                rec = dict(line=line,index=k,mode=mode,paths=len(opts),
                           inputs=len({x for p,x,g in opts}),layouts=len({g for p,x,g in opts}),
                           exact=int((ref.start,ref.slots,ref.gaps) in opts))
                data.append(rec)
                print(*rec.values())
                if line=='ol chey dal' and mode=='words':
                    print(sorted(set(' '.join(split(text,g)) for p,x,g in opts)))
    save(out/'missing.tsv',data)
    for prefix in ('','qokal ','dchedy qokal '):
        for phrase in ('ol chey dal','o lchey dal'):
            ws = tuple((prefix+phrase).split())
            print(' '.join(ws),'paths for hold, step and return',*[decode(ws,k) for k in (0,3,5)],
                  'starts allowing return',*[j for j in range(17) if decode(ws,5,j)])


if __name__ == '__main__':
    run(options())
