"""Direct sequential reader, same-line alternatives and concrete examples."""
from follower import options, save, demo, csv, Counter
from gate import RULES, rule_name, corpus, triples
from trial import alternatives, pr
from functools import lru_cache


@lru_cache(maxsize=60000)
def decode(words, index, initial=0):
    mark, mode = RULES[index]

    def visit(i, j, last, phase, previous):
        if i == len(words):
            return 1
        word = words[i]
        total = 0
        if not i and not j:
            pointers = range(1,5)
        elif j:
            pointers = [(last-2)%4+1]
        else:
            p = last
            if phase == mark:
                p = (p+mode-1)%4+1 if mode < 4 else mode-3
            pointers = [p] if p == 1 else [p,1]
        for p in pointers:
            for x,default in enumerate(demo.TABLE[p-1],1):
                if not j and i and p != demo.advance(pointers[0],x):
                    continue
                new = (phase + x - previous)%17 if j else phase
                for piece in (('q','qo','qok') if (p,x)==(3,1) else (default,)):
                    if not word.startswith(piece,j):
                        continue
                    a,b = i,j+len(piece)
                    if b==len(word):
                        a,b = i+1,0
                    if (p,x)==(3,1):
                        nxt = words[a][b] if a<len(words) else None
                        if piece != {'o':'q','k':'qo'}.get(nxt,'qok'):
                            continue
                    total += visit(a,b,p,new,x)
        return total
    return visit(0,0,0,initial,0)


def run(out):
    with (out/'gates.tsv').open() as f:
        rules = list(csv.DictReader(f,delimiter='\t'))
    best = int(max(rules,key=lambda r:int(r['odd_zl']))['index'])
    print('Selected',best,rule_name(best))
    data = []
    for src,fold,label in [('zl',1,'odd_zl'),('zl',0,'even_zl'),('it',0,'even_it')]:
        observed = Counter()
        null = Counter()
        for loc, f, words in corpus(src):
            if f != fold:
                continue
            iso = [pr.wordrelation(w) for w in words]
            for i,ws in triples(words):
                n,b = (decode(ws,j) for j in (0,best))
                observed['base'] += n==1
                observed['gate'] += b==1
                observed['gained'] += n!=1 and b==1
                observed['lost'] += n==1 and b!=1
                if b!=n:
                    data.append(dict(src=src,fold=fold,loc=loc,pos=i+1,text=' '.join(ws),base=n,gate=b))
                if not fold:
                    population = list(alternatives(words,iso,i))
                    for key,j in [('base',0),('gate',best)]:
                        null[key] += sum(decode(alt,j)==1 for alt in population)/len(population)
        assert observed['base'] == int(rules[0][label])
        assert observed['gate'] == int(rules[best][label])
        print(label,dict(observed),'expected unique', {k:round(v,3) for k,v in null.items()})
    save(out/'changed.tsv',data)
    for s in (demo.SAMPLE,demo.SAMPLE.replace('qokchd ar','qokch dar'),
              'ol chey dal','o lchey dal'):
        print(s,'base and gate',*[decode(tuple(s.split()),k) for k in (0,best)])


if __name__ == '__main__':
    run(options())
