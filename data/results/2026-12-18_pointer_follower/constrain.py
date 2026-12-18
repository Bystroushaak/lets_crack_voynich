"""Filter the 120 handoffs by two example pairs and compare their consequences."""
from follower import options, read, demo, save, rows, Counter
from gate import RULES, rule_name, corpus, triples
from direct_reader import decode, alternatives, pr


def keeps(path, index, initial=0):
    mark, mode = RULES[index]
    for phase,p,x in zip(path.trace,path.ends,path.first[1:]):
        if (phase + initial)%17 != mark or x in (10,13):
            continue
        if 0 < mode < 4 or (mode >= 4 and p != mode-3):
            return False
    return True


def test(old,new,index,initial=0):
    a,b = tuple(old.split()),tuple(new.split())
    n,m = decode(a,index,initial),decode(b,index,initial)
    same = keeps(read(a),index,initial)
    if same:
        assert n
    return n,m,same


def run(out):
    examples = [(demo.SAMPLE,demo.SAMPLE.replace('qokchd ar','qokch dar')),
                ('ol chey dal','o lchey dal')]
    records = []
    matches = []
    for i in range(len(RULES)):
        rec = dict(index=i,rule=rule_name(i))
        ok = True
        for name,(a,b) in zip(('long','short'),examples):
            n,m,same = test(a,b,i)
            ok &= (n,m,same)==(1,0,True)
            rec.update({name+'_old':n,name+'_new':m,name+'_same':int(same)})
        rec['passes'] = int(ok)
        if ok:
            matches.append(rule_name(i))
        records.append(rec)
    save(out/'constraints.tsv',records)
    print('match',matches)
    for a,b in examples:
        print(a)
        for k in (3,5):
            print(rule_name(k), 'start 0',test(a,b,k),'all starts',
                  Counter(test(a,b,k,j) for j in range(17)))
    print('f80v.22 from line start through dal',
          decode(tuple('dchedy qokal ol chey dal'.split()),5))
    changes = []
    for src in ('zl','it'):
        info = Counter()
        for row in rows('collisions.tsv'):
            if row['src']!=src or row['loc'].startswith(('f40r.','f40v.','f80r.','f80v.')):
                continue
            n,m,same = test(row['old'],row['new'],5)
            if n==1 and same:
                status = 'solved' if not m else 'both'
            elif n==0:
                status = 'reversed' if m==1 else ('neither' if not m else 'alternate_multiple')
            else:
                status = 'changed' if n==1 else 'multiple'
            info[status] += 1
            changes.append(dict(src=src,loc=row['loc'],pos=row['pos'],old=row['old'],new=row['new'],
                                original=n,other=m,kept=int(same),status=status))
        print(src,info.total(),dict(info))
        expected = 0
        for loc, f, words in corpus(src):
            if f:
                continue
            iso = [pr.wordrelation(w) for w in words]
            for i,ws in triples(words):
                sample = list(alternatives(words,iso,i))
                expected += sum(decode(alt,5)==1 for alt in sample)/len(sample)
        print(src,'0:P2 matched unique expectation',round(expected,3))
    save(out/'other_pairs.tsv',changes)


if __name__ == '__main__':
    run(options())
