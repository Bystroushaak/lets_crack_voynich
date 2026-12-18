"""Find a one-sign shift that changes input but leaves both pointer endpoints intact."""
from space import HERE,OLD,Path,Counter,prepare,save,split,demo,csv,argparse
from box import sources


def trace(words):
    count,path=demo.read(words)
    assert count==1
    slots=tuple(x for i,p,x in path)
    seq=[[x for j,p,x in path if i==j] for i in range(len(words))]
    pieces=demo.write(path[0][1],seq)
    assert demo.text(pieces)==' '.join(words)
    return path[0][1],slots,path[-1][1],pieces


def moves(words):
    text,gaps=prepare(words)
    start,key,last,_=trace(words)
    for i,j in enumerate(gaps):
        for delta in (-1,1):
            k=j+delta
            if k<=0 or k>=len(text) or k in gaps:
                continue
            b=gaps[:i]+(k,)+gaps[i+1:]
            alt=split(text,b)
            count,_=demo.read(alt)
            if count!=1:
                continue
            p,other,q,_=trace(alt)
            if start==p and last==q and len(key)==len(other) and key!=other:
                yield dict(old=' '.join(words),new=' '.join(alt),before=j,after=k,start=p,last=q,
                           first_slots=' '.join(map(str,key)),second_slots=' '.join(map(str,other)))


def run(out):
    found=[]
    example=list(moves(demo.SAMPLE.split()))
    assert len(example)==1
    with (OLD/'triples.tsv').open() as f:
        for r in csv.DictReader(f,delimiter='\t'):
            if r['actual7']=='1':
                for change in moves(r['text'].split()):
                    found.append(dict(src=r['src'],loc=r['loc'],pos=r['pos'],**change))
    save(out/'collisions.tsv',found)
    for src in ('zl','it'):
        rows=[r for r in found if r['src']==src]
        freq=Counter()
        for line in sources.lines(src,kind='P'):
            if line[0].page in ('f40r','f66r','f57v'):
                continue
            words=[w.written for w in line]
            freq.update(words)
            freq.update(' '.join(t) for t in zip(words,words[1:]))
        print(src,'shifts',len(rows),'triples',len({(r['loc'],r['pos']) for r in rows}),
              'lines',len(set(r['loc'] for r in rows)))
        print('Other pages',[(w,freq[w]) for w in ('qokchd','qokch','ar','dar','qokchd ar','qokch dar')])
    for key in ('old','new'):
        words=example[0][key].split()
        p,slots,last,rows=trace(words)
        print(' '.join(words),p,last,len(slots))
        for w,row in zip(words,rows):
            print(w,' '.join(f'{a}.{x}={s}' for a,x,s in row))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=HERE)
    run(p.parse_args().out)
