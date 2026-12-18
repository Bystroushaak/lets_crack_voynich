"""Exploratory f80v.22 prefix check, with or without the initial d."""
from follower import options, save, demo
from direct_reader import decode, rule_name, RULES
from box import sources


def run(out):
    original = 'dchedy qokal ol chey dal or shedy lshedy'
    for src in ('zl','it','remotefox'):
        line = next(w for w in sources.lines(src,kind='P') if w and w[0].locus=='f80v.22')
        assert ' '.join(w.written for w in line)==original
    data = []
    for span in ('dchedy','chedy','shedy','lshedy'):
        print(span,decode((span,),0))
    for variant in (original,original[1:]):
        for s in (variant,variant.replace('ol chey','o lchey')):
            for n in range(2,9):
                words = tuple(s.split()[:n])
                counts = [decode(words,k) for k in range(len(RULES))]
                feasible = [k for k,v in enumerate(counts) if v]
                if n>=5 and feasible:
                    print(' '.join(words), [(rule_name(k),counts[k],decode(tuple(demo.SAMPLE.split()),k)) for k in feasible])
                data.append(dict(text=' '.join(words), rules=len(feasible), unique=counts.count(1),
                                 feasible=' '.join(rule_name(k) for k in feasible) or '-',
                                 also_f40r=' '.join(rule_name(k) for k in feasible
                                                   if decode(tuple(demo.SAMPLE.split()),k)) or '-'))
    save(out/'prefix.tsv',data)


if __name__ == '__main__':
    run(options())
