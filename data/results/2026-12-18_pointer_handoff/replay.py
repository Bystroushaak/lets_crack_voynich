"""Enumerate actual paths without rule bitsets and write every match back."""
from collections import Counter
import csv
from trial import picks,readings,corpus,pr,HERE,Path,argparse,save,RULES,name,next_arm


def routes(ws,rule):
    choices=readings(ws)
    def visit(i,route):
        if i==len(ws):
            yield route
            return
        for p,xs,q in choices[i]:
            if i and p!=next_arm(rule,route[-1][2],xs[0]):
                continue
            yield from visit(i+1,route+((p,xs,q),))
    return visit(0,())


def replay(route,rule):
    # Start choices are determined by the initial pointer and the inputs.
    p=route[0][0]
    pieces=[]
    for i,(start,xs,end) in enumerate(route):
        if i:
            p=next_arm(rule,p,xs[0])
        assert p==start
        parts=pr.UP.write(p+1,list(xs))
        assert not (p==2 and xs[0]==1 and parts[0] not in ('q','qo','qok'))
        pieces.append(parts)
        p=(p-len(xs))%4
        assert p==end
    # The standalone writer treats a final q contact as qok. If it is
    # followed by another word here it sees that word's first piece.
    for i,(p,xs,q) in enumerate(route[:-1]):
        if q==1 and xs[-1]==1:
            pieces[i][-1]={'o':'q','k':'qo'}.get(pieces[i+1][0][0],'qok')
    return tuple(map(''.join,pieces))


def show(route):
    return ' / '.join(str(p+1)+' ['+' '.join(map(str,xs))+']' for p,xs,q in route)


def run(out):
    ids=picks(out)
    with (out/'triples.tsv').open() as f:
        truth={(r['src'],r['loc'],int(r['pos'])):r for r in csv.DictReader(f,delimiter='\t')}
    samples=[]
    records=[]
    for src in ('zl','it'):
        for index,j in enumerate(ids):
            rule=RULES[j]
            c=Counter()
            for loc,fold,words in corpus(src):
                if fold or len(words)<2:
                    continue
                c['multi']+=1
                for i in range(len(words)-1):
                    for k in range(2,len(words)-i+1):
                        ws=tuple(words[i:i+k])
                        paths=list(routes(ws,rule))
                        if k==3:
                            r=truth[src,loc,i+1]
                            assert int(r['actual'+str(2*index)])==bool(paths)
                            assert int(r['actual'+str(2*index+1)])==(len(paths)==1)
                        for route in paths:
                            assert replay(route,rule)==ws
                        if not paths:
                            # A q contact on the right edge can change only
                            # when a word is appended. Do not prune that case.
                            if k>=3 and not ws[-1].endswith(('q','qo')):
                                break
                            continue
                        c['max']=max(c['max'],k)
                        if len(paths)==1:
                            c['unique_max']=max(c['unique_max'],k)
                        if len(ws)==len(words):
                            c['complete']+=1
                            c['unique_complete']+=len(paths)==1
                        if k>=5 or len(ws)==len(words):
                            samples.append(dict(src=src,index=j,loc=loc,first=i+1,n=k,full=int(len(ws)==len(words)),
                                                words=' '.join(ws),paths=len(paths),example=show(paths[0])))
            record=dict(src=src,index=j,rule=name(rule),**{field:c[field] for field in
                       ('multi','complete','unique_complete','max','unique_max')})
            records.append(record)
            print(*record.values(),flush=True)
    save(out/'passages.tsv',samples)
    save(out/'replay.tsv',records)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=HERE)
    run(parser.parse_args().out)
