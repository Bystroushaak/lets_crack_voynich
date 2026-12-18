"""Measure entry and pair changes, intact lines and matched triple counts."""
from bench_search import (options, load, save, sample, outside, folio, readings, first, count, number,
                    FIXED, target, Counter, BENCH, pr, alternatives, CASES)
from priority import LOCAL, paths
from opposite import read


def entry(group,m):
    return any(first(p+1,xs,m)==p+1 for p,xs,q in group)


def run(out):
    examples,changes,totals,tests,lines = [],[],[],[],[]
    for loc,old,new in CASES:
        for s in (old,new):
            ws = tuple(s.split())
            n = count(ws)
            assert n==read(ws)[0]
            examples.append(dict(loc=loc,text=s,base=number(ws),bench=n))
    save(out/'examples.tsv',examples)
    print(examples)
    for src in ('zl','it'):
        docs = sample(src)
        for loc,i,n in [('f107r.19',6,6),('f29r.2',2,6)]:
            if src=='zl':
                ws = docs[loc][i:i+n]
                print(loc,ws,[v for v in range(17) if read(ws,v)[0]])
        for odd in ((1,0) if src=='zl' else (0,1)):
            pairs = Counter()
            table = Counter()
            for loc,words in docs.items():
                if not outside(loc) or folio(loc)%2!=odd or len(words)<2:
                    continue
                shapes = readings(words)
                base_line,bench_line = number(words),count(words)
                assert read(words)[0]==bench_line
                table['lines']+=1
                table['base_lines']+=bool(base_line)
                table['bench_lines']+=bool(bench_line)
                table['unique_lines']+=bench_line==1
                if base_line or bench_line:
                    lines.append(dict(src=src,loc=loc,text=' '.join(words),base=base_line,bench=bench_line))
                iso = [pr.wordrelation(w) for w in words]
                for i,w in enumerate(words[1:],1):
                    ws = words[i-1:i+1]
                    a,b = number(ws),count(ws)
                    assert read(ws)[0]==b
                    old,new = [entry(shapes[i],m) for m in (0,BENCH)]
                    possible = bool(readings(ws)[0])
                    kind = w if w in ('daiin','dy') else 'och/osh' if w.startswith(('och','osh')) else 'other'
                    for key in ('all',kind):
                        for label,value in dict(sites=1,predecessor=possible,old_entry=old,new_entry=new,
                              entry_gain=new and not old,entry_loss=old and not new,base=bool(a),bench=bool(b),
                              pair_gain=b>0 and not a,pair_loss=a>0 and not b,old_unique=a==1,new_unique=b==1,
                              unique_to_multiple=a==1 and b>1,multiple_to_unique=a>1 and b==1).items():
                            pairs[key,label]+=value
                    if a!=b or old!=new:
                        changes.append(dict(src=src,loc=loc,position=i+1,word=w,before=ws[0],entry_before=int(old),
                                            entry_after=int(new),pair_before=a,pair_after=b))
                for i in range(len(words)-2):
                    t = words[i:i+3]
                    a,b = number(t),count(t)
                    assert read(t)[0]==b
                    table['triples']+=1
                    table['base']+=a==1
                    table['bench']+=b==1
                    table['lost']+=a==1 and b!=1
                    table['gained']+=a!=1 and b==1
                    table['admitted']+=bool(b)
                    table['starts']+=paths(t,LOCAL)==1
                    if not odd:
                        alts=list(alternatives(words,iso,i))
                        old_mean=sum(number(t2)==1 for t2 in alts)/len(alts)
                        new_mean=sum(count(t2)==1 for t2 in alts)/len(alts)
                        table['base_matched']+=old_mean
                        table['bench_matched']+=new_mean
                        if not {'daiin','dy'}.intersection(t):
                            clean=[t2 for t2 in alts if not {'daiin','dy'}.intersection(t2)]
                            table['other']+=b==1
                            table['other_matched']+=sum(count(t2)==1 for t2 in clean)/len(clean)
            for key in ('all','daiin','dy','och/osh','other'):
                totals.append(dict(src=src,odd=odd,group=key,**{k:v for (g,k),v in pairs.items() if g==key}))
            rec = dict(src=src,odd=odd,**{k:round(v,4) for k,v in table.items()})
            print(rec,flush=True)
            tests.append(rec)
    save(out/'pairs_by_word.tsv',totals)
    save(out/'changes.tsv',changes)
    save(out/'lines.tsv',lines)
    save(out/'test.tsv',[{k:r.get(k,'-') for k in tests[1]} for r in tests])


if __name__=='__main__':
    run(options())
