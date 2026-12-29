"""
Reconstruct the wheel's 4 x 17 layout from the text: which word types are the four copies of one sign?

Hypothesis (canon 5 + RemoteFox 15 Dec + Mealy, 26 Dec): every word type sits in one cell
(sign, quarter). The sign is the plain letter, so the chain of signs is a letter chain; which of the
four copies is written is set by the hand's quarter, and the quarter of the next word is pointed to
by this word's ending. Factorised bigram model:

    P(b | a) = P(sign_b | sign_a) * P(quarter_b | ending_a) * P(b | cell_b)

The unit is the stem (prefix + middle); the ending is the pointer. Compared with plain classes of stems
(by the previous class) and with the seam alone (by the previous ending), all fitted by the exchange
algorithm on ODD folios and scored in bits per next stem on blind EVEN folios. Every model gets the
same start (`smart_start`) and one random start; the best on ODD is scored.

Plant: a hidden-quarter Mealy writer (one Latin letter per word, ring 4 turns one place per line,
the ending's class points to the next quarter); round trip on every line.
"""

from __future__ import annotations

import sys
import random
from pathlib import Path
from collections import Counter

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"))

import probes
import harness

SIGNS, QUARTERS = 17, 4
CELLS = SIGNS * QUARTERS
VOCAB = 600
TOP_ENDINGS = 15


class PlantWheel:
    """
    Each cell writes one of several stem variants (Zipf weights, about as many stems as B has in the
    vocabulary); the reader maps every variant back to its cell.
    """

    def __init__(self, rng: random.Random, variants: int) -> None:
        self.key = list(range(SIGNS))
        rng.shuffle(self.key)
        self.sign_of = {letter: s for s, letter in enumerate(self.key)}
        ends = [q for q in range(QUARTERS) for _ in range(SIGNS)]
        rng.shuffle(ends)
        self.end_class = ends
        self.rng = rng
        self.variants = variants
        self.weights = [1 / (i + 1) for i in range(variants)]

    def word(self, sign: int, q: int, r: int, v: int = 0) -> str:
        return f"w{sign}{'abcd'[q]}v{v}_{(q * SIGNS + sign + r) % CELLS}"

    def write(self, lines: list[list[int]]) -> list[list[str]]:
        out = []
        for r, line in enumerate(lines):
            q, words = 0, []
            for letter in line:
                v = self.rng.choices(range(self.variants), self.weights)[0]
                w = self.word(self.sign_of[letter], q, r, v)
                words.append(w)
                q = self.end_class[int(w.split("_")[1])]
            out.append(words)
        return out

    def read(self, written: list[list[str]]) -> list[list[int]]:
        out = []
        for r, line in enumerate(written):
            q, letters = 0, []
            for w in line:
                stem, end = w[1:].split("_")
                stem, v = stem.split("v")
                sign, wq = int(stem[:-1]), "abcd".index(stem[-1])
                assert wq == q and w == self.word(sign, q, r, int(v))
                letters.append(self.key[sign])
                q = self.end_class[int(end)]
            out.append(letters)
        return out


def plant_folios(variants: int) -> tuple[dict, dict]:
    stream = probes.load_latin_stream(40000)
    wheel = PlantWheel(random.Random(5), variants)
    by_folio, at = {}, 0
    for folio, paras in harness.load_b("zl").items():
        lines = []
        for para in paras:
            for line in para:
                n = len(line.words)
                if at + n > len(stream):
                    break
                lines.append(stream[at : at + n])
                at += n
        if not lines:
            break
        page_lines = [lines[i : i + 30] for i in range(0, len(lines), 30)]
        written = [w for chunk in page_lines for w in wheel.write(chunk)]
        assert [l for chunk in [written[i : i + 30] for i in range(0, len(written), 30)] for l in wheel.read(chunk)] == lines
        by_folio[folio] = written
    truth = {}
    for lines in by_folio.values():
        for line in lines:
            for w in line:
                stem = w[1:].split("_")[0].split("v")[0]
                truth[w] = (int(stem[:-1]), "abcd".index(stem[-1]))
    return by_folio, truth


def b_folios(reading: str) -> dict:
    return {f: [list(l.words) for p in paras for l in p] for f, paras in harness.load_b(reading).items()}


class Corpus:
    """
    Tokens as (stem, ending); the target is the next word's stem.
    """

    def __init__(self, train: dict, test: dict, split) -> None:
        self.split = split
        freq = Counter(split(w)[0] for lines in train.values() for ln in lines for w in ln)
        self.types = [w for w, _ in freq.most_common(VOCAB)]
        self.idx = {w: i for i, w in enumerate(self.types)}
        ends = Counter(split(w)[1] for lines in train.values() for ln in lines for w in ln)
        top = [e for e, _ in ends.most_common(TOP_ENDINGS)]
        self.eidx = {e: i for i, e in enumerate(top)}
        self.n_end = len(top) + 1
        self.unigram = np.array([freq[w] for w in self.types], dtype=float)
        self.train = self.bigrams(train)
        self.test = self.bigrams(test)
        t = self.train
        nb = Counter(zip(t[:, 0].tolist(), t[:, 2].tolist()))
        self.left = [[] for _ in self.types]
        self.right = [[] for _ in self.types]
        self.selfc = np.zeros(len(self.types))
        for (x, y), n in nb.items():
            if x == y:
                self.selfc[x] += n
            else:
                self.right[x].append((y, n))
                self.left[y].append((x, n))
        pack = lambda l: (np.array([x for x, _ in l], dtype=int), np.array([n for _, n in l], dtype=float))
        self.left = [pack(l) for l in self.left]
        self.right = [pack(l) for l in self.right]
        self.left_end = np.zeros((len(self.types), self.n_end))
        np.add.at(self.left_end, (t[:, 2], t[:, 1]), 1)

    def bigrams(self, folios: dict) -> np.ndarray:
        out = []
        for lines in folios.values():
            for ln in lines:
                for a, b in zip(ln, ln[1:]):
                    sa, ea = self.split(a)
                    sb, _ = self.split(b)
                    if sa in self.idx and sb in self.idx:
                        out.append((self.idx[sa], self.eidx.get(ea, self.n_end - 1), self.idx[sb]))
        return np.array(out, dtype=int).reshape(-1, 3)


def xlogx(x: np.ndarray) -> float:
    x = x[x > 0]
    return float((x * np.log(x)).sum())


def xlx(x: np.ndarray) -> np.ndarray:
    return np.where(x > 0, x * np.log(np.maximum(x, 1e-300)), 0.0)


class Model:
    """
    Cell = (sign, quarter) of a stem. P(stem_b | a) = P(s_b | s_a) * P(q_b | ending_a) * P(stem_b | cell_b).
    n_sign = 1 drops the sign chain, n_q = 1 drops the ending pointer. Exchange algorithm.
    """

    def __init__(self, corpus: Corpus, n_sign: int, n_q: int, rng: np.random.Generator, smart: bool) -> None:
        self.c, self.ns_, self.nq_ = corpus, n_sign, n_q
        if smart:
            self.quarter, self.sign = smart_start(corpus, n_sign, n_q, rng)
        else:
            self.sign = rng.integers(n_sign, size=len(corpus.types))
            self.quarter = rng.integers(n_q, size=len(corpus.types))
        t = corpus.train
        self.ns = np.zeros((n_sign, n_sign))
        np.add.at(self.ns, (self.sign[t[:, 0]], self.sign[t[:, 2]]), 1)
        self.nq = np.zeros((corpus.n_end, n_q))
        np.add.at(self.nq, (t[:, 1], self.quarter[t[:, 2]]), 1)
        self.nc = np.zeros((n_sign, n_q))
        np.add.at(self.nc, (self.sign, self.quarter), corpus.unigram)

    def sweep(self) -> int:
        moved = 0
        for w in range(len(self.c.types)):
            li, ln = self.c.left[w]
            ri, rn = self.c.right[w]
            vl = np.bincount(self.sign[li], weights=ln, minlength=self.ns_).astype(float)
            vr = np.bincount(self.sign[ri], weights=rn, minlength=self.ns_).astype(float)
            ve = self.c.left_end[w]
            sc, s0, q0, uw = self.c.selfc[w], self.sign[w], self.quarter[w], self.c.unigram[w]
            self.ns[:, s0] -= vl
            self.ns[s0, :] -= vr
            self.ns[s0, s0] -= sc
            self.nq[:, q0] -= ve
            self.nc[s0, q0] -= uw
            g = sign_gain(self.ns, vl, vr, sc)[:, None] + quarter_gain(self.nq, ve)[None, :]
            g = g - (xlx(self.nc + uw) - xlx(self.nc))
            s, q = np.unravel_index(int(np.argmax(g)), g.shape)
            self.ns[:, s] += vl
            self.ns[s, :] += vr
            self.ns[s, s] += sc
            self.nq[:, q] += ve
            self.nc[s, q] += uw
            moved += int((s, q) != (s0, q0))
            self.sign[w], self.quarter[w] = s, q
        return moved

    def bits(self, t: np.ndarray) -> float:
        sa, ea, b = self.sign[t[:, 0]], t[:, 1], t[:, 2]
        sb, qb = self.sign[b], self.quarter[b]
        p_s = (self.ns[sa, sb] + 0.5) / (self.ns.sum(1)[sa] + 0.5 * self.ns_)
        p_q = (self.nq[ea, qb] + 0.5) / (self.nq.sum(1)[ea] + 0.5 * self.nq_)
        p_e = (self.c.unigram[b] + 0.5) / (self.nc[sb, qb] + 0.5)
        return float(-np.log2(p_s * p_q * p_e).mean())


def kmeans(x: np.ndarray, k: int, rng: np.random.Generator, restarts: int = 4, iters: int = 40) -> np.ndarray:
    if k == 1:
        return np.zeros(len(x), dtype=int)
    best, x2 = None, (x**2).sum(1)
    for _ in range(restarts):
        cent = x[rng.choice(len(x), k, replace=False)]
        for _ in range(iters):
            d = x2[:, None] - 2 * x @ cent.T + (cent**2).sum(1)[None, :]
            lab = np.argmin(d, 1)
            cent = np.array([x[lab == j].mean(0) if (lab == j).any() else cent[j] for j in range(k)])
        inertia = float(d[np.arange(len(x)), lab].sum())
        if best is None or inertia < best[0]:
            best = (inertia, lab)
    return best[1]


def smart_start(corpus: Corpus, n_sign: int, n_q: int, rng: np.random.Generator) -> tuple:
    """
    Quarter: cluster stems by the endings they stand after. Sign: cluster stems by their successors,
    the profile normalised separately inside each quarter of the successor.
    """
    prof = corpus.left_end / np.maximum(corpus.left_end.sum(1, keepdims=True), 1)
    quarter = kmeans(prof, n_q, rng)
    t = corpus.train
    m = np.zeros((len(corpus.types), len(corpus.types)))
    np.add.at(m, (t[:, 0], t[:, 2]), 1)
    blocks = []
    for q in range(n_q):
        b = m[:, quarter == q]
        blocks.append(b / np.maximum(b.sum(1, keepdims=True), 1))
    sign = kmeans(np.hstack(blocks), n_sign, rng)
    return quarter, sign


def sign_gain(n: np.ndarray, vl: np.ndarray, vr: np.ndarray, sc: float) -> np.ndarray:
    r = n.sum(1)
    a = xlx(n + vl[:, None]) - xlx(n)
    b = xlx(n + vr[None, :]) - xlx(n)
    d = np.diag(n)
    col = a.sum(0) - np.diag(a)
    row = b.sum(1) - np.diag(b)
    diag = xlx(d + vl + vr + sc) - xlx(d)
    rows = -(xlx(r + vl + vr.sum() + sc) - xlx(r + vl))
    return col + row + diag + rows


def quarter_gain(n: np.ndarray, ve: np.ndarray) -> np.ndarray:
    return (xlx(n + ve[:, None]) - xlx(n)).sum(0)


def fit(model, sweeps: int = 15):
    for _ in range(sweeps):
        if model.sweep() == 0:
            break
    return model


def purity(assign: np.ndarray, truth: list[int], weights: np.ndarray) -> float:
    hit = 0.0
    truth = np.array(truth)
    for g in set(assign.tolist()):
        sel = assign == g
        c = Counter()
        for t, wt in zip(truth[sel], weights[sel]):
            c[t] += wt
        hit += max(c.values())
    return hit / weights.sum()


MODELS = (
    ("class 17", 17, 1),
    ("class 68", 68, 1),
    ("seam 4", 1, 4),
    ("seam 17", 1, 17),
    ("17x4", 17, 4),
)


def evaluate(name: str, by_folio: dict, split, truth: dict | None = None):
    odd, even = harness.odd_even_split(by_folio)
    corpus = Corpus({f: by_folio[f] for f in odd}, {f: by_folio[f] for f in even}, split)
    cover = len(corpus.test) / max(1, sum(len(l) - 1 for f in even for l in by_folio[f]))
    t = corpus.test
    uni = float(-np.log2((corpus.unigram[t[:, 2]] + 0.5) / (corpus.unigram.sum() + 0.5)).mean())
    row, fitted = [f"unigram {uni:.3f}"], {}
    for label, n_sign, n_q in MODELS:
        best = None
        for seed, smart in ((1, True), (2, True), (3, False)):
            m = fit(Model(corpus, n_sign, n_q, np.random.default_rng(seed), smart))
            train_bits = m.bits(corpus.train)
            if best is None or train_bits < best[0]:
                best = (train_bits, m)
        fitted[label] = best[1]
        row.append(f"{label} {best[1].bits(t):.3f}")
    print(f"  {name:8} EVEN bigrams {len(t)} ({cover:.0%}) | " + " | ".join(row))
    if truth:
        fm, w = fitted["17x4"], corpus.unigram
        ts = [truth[x][0] for x in corpus.types]
        tq = [truth[x][1] for x in corpus.types]
        print(f"  {'':8} 17x4 recovered: sign purity {purity(fm.sign, ts, w):.3f}, "
              f"quarter purity {purity(fm.quarter, tq, w):.3f}")
    return fitted["17x4"], corpus


def plant_split(w: str) -> tuple[str, str]:
    stem, end = w.split("_")
    return stem, end


def b_split(w: str) -> tuple[str, str]:
    p, m, e = probes.pme_split(w)
    return p + m, e


def main() -> None:
    print("== Bits per next stem on blind EVEN (lower is better), vocabulary top 600 stems of ODD")
    for variants in (1, 12):
        plant, truth = plant_folios(variants)
        n = sum(len(l) for ls in plant.values() for l in ls)
        stem_truth = {plant_split(w)[0]: v for w, v in truth.items()}
        print(f"  plant: hidden-quarter Mealy, {variants} stem variants per cell, {len(stem_truth)} stems, "
              f"{n} words, round trip OK")
        evaluate(f"plant v{variants}", plant, plant_split, stem_truth)
    for reading in ("zl", "it"):
        fm, corpus = evaluate(f"B {reading}", b_folios(reading), b_split)
        if reading == "zl":
            show(fm, corpus)


def show(fm: Model, corpus: Corpus) -> None:
    print("\n== B zl, the five most frequent signs and their four copies (top stems per cell)")
    w = corpus.unigram
    signs = np.bincount(fm.sign, weights=w, minlength=SIGNS)
    for s in np.argsort(-signs)[:5]:
        cells = []
        for q in range(QUARTERS):
            sel = np.where((fm.sign == s) & (fm.quarter == q))[0]
            top = [corpus.types[i] for i in sel[np.argsort(-w[sel])][:4]]
            cells.append(f"q{q}: {' '.join(top) or '-'}")
        print(f"  sign {s:2} ({signs[s] / w.sum():.1%}) " + " | ".join(cells))


if __name__ == "__main__":
    main()
