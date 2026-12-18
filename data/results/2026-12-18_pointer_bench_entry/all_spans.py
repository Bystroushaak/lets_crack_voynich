"""Enumerate every contiguous multiword excerpt and compare all old unique paths."""
from bench_search import sample, options, outside, save, number, count, Counter
from guarded import guarded
from opposite import read
from three_marks import read as old_read


def run(out):
    data = []
    detail = []
    for src in ('zl','it'):
        stats = {g:Counter() for g in ('outside','examples')}
        for loc,words in sample(src).items():
            group = 'outside' if outside(loc) else 'examples'
            c = stats[group]
            for i in range(len(words)-1):
                for j in range(i+2,len(words)+1):
                    ws = words[i:j]
                    a,b,g = number(ws),count(ws),guarded(ws)
                    c['spans']+=1
                    c['old_ok']+=a>0
                    c['new_ok']+=g>0
                    c['old_unique']+=a==1
                    c['new_unique']+=g==1
                    c['lost']+=a>0 and not g
                    c['lost_unique']+=a==1 and g!=1
                    c['lost_simple']+=a>0 and not b
                    c['gain']+=not a and g>0
                    if a or b or g:
                        before = old_read(ws)
                        after = read(ws,guard=True)
                        assert before[0]==a and after[0]==g
                        if a==1 and g==1:
                            c['changed']+=before[1]!=after[1]
                    if (a and a!=g) or (j-i>=5 and a!=g):
                        detail.append(dict(src=src,group=group,loc=loc,pos=i+1,text=' '.join(ws),
                                           old=a,simple=b,guard=g))
        for group,c in stats.items():
            print(src,group,dict(c),flush=True)
            data.append(dict(src=src,group=group,**c))
    save(out/'spans.tsv',data)
    save(out/'long.tsv',detail)


if __name__=='__main__':
    run(options())
