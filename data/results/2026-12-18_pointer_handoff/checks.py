"""Cross-check a standalone decoder, code collisions and the project reading."""
from collections import Counter
import csv
import random
from handoff import corpus,pr,HERE,Path,argparse,save,readings,RULES
from replay import routes,picks,show
import hold_last as demo
from box import sources


def run(out):
    index=picks(out)[-1]
    rule=RULES[index]
    assert rule==(1,((10,0),(13,0))) and demo.TABLE==pr.UP.TABLE
    with (out/'triples.tsv').open() as f:
        rows=list(csv.DictReader(f,delimiter='\t'))
    for row in rows:
        words=row['text'].split()
        n,path=demo.read(words)
        assert bool(n)==int(row['actual6']) and (n==1)==int(row['actual7'])
        if n:
            blocks=[[x for j,p,x in path if j==i] for i in range(len(words))]
            assert demo.text(demo.write(path[0][1],blocks))==row['text']
    print(len(rows),'held triples verified')
    rng=random.Random(588)
    for _ in range(500):
        start=rng.randint(1,4)
        inputs=[[rng.randint(1,17) for _ in range(rng.randint(1,6))] for i in range(rng.randint(2,5))]
        words=demo.text(demo.write(start,inputs)).split()
        n,path=demo.read(words)
        possible=list(routes(words,rule))
        assert n and n==len(possible)
        assert any(route[0][0]+1==start and [list(xs) for p,xs,q in route]==inputs for route in possible)
    print('500 planted paths recovered')
    lines={src:{l:w for l,f,w in corpus(src)} for src in ('zl','it')}
    examples=[]
    for loc,i in [('f75v.14',3),('f75v.46',4),('f75v.60',2),
                  ('f13v.8',2),('f77r.41',1),('f26v.2',5),('f54r.5',1),
                  ('f8v.10',3),('f76v.22',9)]:
        ws=lines['zl'][loc][i-1:i+1]
        assert ws==lines['it'][loc][i-1:i+1]
        (left,),(right,)=readings(ws)
        assert not ws[0].endswith(('q','qo','qok'))
        examples.append(dict(loc=loc,first=i,text=' '.join(ws),route=show([left,right]),
                             expected=left[2]+1,needed=right[0]+1))
    save(out/'conflicts.tsv',examples)
    actual={l[0].locus:l for l in sources.lines('remotefox',kind='P') if l}
    records=[]
    totals=Counter()
    for loc,fold,ws in corpus('zl'):
        if fold or len(ws)<2:
            continue
        totals['original']+=1
        if loc not in actual:
            continue
        line=actual[loc]
        corrected=[w.canonical() for w in line]
        if len(corrected)<2 or any(not w or '?' in w for w in corrected):
            continue
        totals['included']+=1
        totals['changed']+=corrected!=ws
        count=demo.read(corrected)[0]
        if count:
            totals['success']+=1
            totals['unique']+=count==1
            records.append(dict(loc=loc,words=' '.join(corrected),original=' '.join(ws),
                                paths=count,uncertain=int(any(w.uncertain for w in line))))
    print('REVA',sorted(totals.items()))
    save(out/'reva.tsv',records)
    from gaps import SIGNS
    candidates=[]
    original=lines['zl']['f40r.5']
    assert original[-1]=='dag'
    for sign in sorted(set(SIGNS)|{'g'}):
        test=original[:-1]+['da'+sign]
        n,path=demo.read(test)
        candidates.append(dict(sign=sign,paths=n))
    save(out/'endings.tsv',candidates)
    print('Possible last signs',*(r['sign'] for r in candidates if r['paths']))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=HERE)
    run(parser.parse_args().out)
