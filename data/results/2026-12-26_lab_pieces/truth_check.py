"""
Is the plant's failure search or power? Score the true assignment, then fit from it.
"""

import numpy as np

import machine as mc
import harness

fc = mc.fc


def set_assignment(m, sign, quarter):
    c, t = m.c, m.c.train
    m.sign, m.quarter = np.array(sign), np.array(quarter)
    m.ns[:] = 0
    np.add.at(m.ns, (m.sign[t[:, 0]], m.sign[t[:, 2]]), 1)
    m.nq[:] = 0
    np.add.at(m.nq, (t[:, 1], m.quarter[t[:, 2]]), 1)
    m.nc[:] = 0
    np.add.at(m.nc, (m.sign, m.quarter), c.unigram)
    if isinstance(m, mc.PieceModel):
        cell = m.sign * m.nq_ + m.quarter
        m.nf[:] = 0
        np.add.at(m.nf, (cell, m.fid), c.unigram)
        m.nm[:] = 0
        np.add.at(m.nm, (cell, m.mid), c.unigram)
    return m


plant, truth = mc.plant_folios()
odd, even = harness.odd_even_split(plant)
corpus = fc.Corpus({f: plant[f] for f in odd}, {f: plant[f] for f in even}, mc.plant_split)
ts = [truth[x][0] for x in corpus.types]
tq = [truth[x][1] for x in corpus.types]
w = corpus.unigram
for label, cls in (("17x4 stem", fc.Model), ("17x4 pcs", mc.PieceModel)):
    m = set_assignment(cls(corpus, 17, 4, np.random.default_rng(1), False), ts, tq)
    print(f"{label}: truth train {m.bits(corpus.train):.3f} EVEN {m.bits(corpus.test):.3f}", flush=True)
    fc.fit(m)
    print(f"{label}: fit from truth train {m.bits(corpus.train):.3f} EVEN {m.bits(corpus.test):.3f} "
          f"sign {fc.purity(m.sign, ts, w):.3f} quarter {fc.purity(m.quarter, tq, w):.3f}", flush=True)
    best = fc.fit(cls(corpus, 17, 4, np.random.default_rng(1), True))
    print(f"{label}: smart start train {best.bits(corpus.train):.3f} EVEN {best.bits(corpus.test):.3f}", flush=True)
