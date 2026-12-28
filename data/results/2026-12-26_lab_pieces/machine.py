"""
Four copies with the stem cut into pieces: can the 4 x 17 layout be found from a text of B's size when the
stem's variety comes from two rings instead of free homophones?

Wall from four_copies (26 Dec): with 12 free stem variants per cell (812 stems, B's density) the
exchange algorithm finds the quarters but not the signs, and the 17x4 model ties with the seam.

Machine: the hand sets the beak on sign s in quarter q (q is pointed to by the previous ending, 0 at line
start). The front piece is read from ring F (24 items) at (s + 7q) mod 24: fronts are shared between
quarters, but inside one quarter all 17 differ, so a reader who knows q reads s from the front. The middle
piece is read from ring M (34 items) at (2s + j) mod 34, j the ring's turn for this word (Zipf over 0..11):
the variety of stems is ring turns, not free choice. Ending as in four_copies: e[(17q + s + r) mod 68].

Model: the same chain P(s_b | s_a) * P(q_b | ending_a), but the emission is factorised over pieces,
P(front | cell) * P(middle | cell), so a piece's counts pool across every stem it appears in.
On B the pieces are P and M of probes.pme_split.
"""

from __future__ import annotations

import sys
import random
import importlib.util
from pathlib import Path
from collections import Counter

import numpy as np

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
RESULTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB))

import probes
import harness

_spec = importlib.util.spec_from_file_location(
    "four_copies", RESULTS / "2026-12-26_lab_four_copies/machine.py"
)
fc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(fc)

SIGNS, QUARTERS, CELLS = fc.SIGNS, fc.QUARTERS, fc.CELLS
N_FRONT, N_MIDDLE, TURNS = 24, 34, 12


class PieceWheel:
    def __init__(self, rng: random.Random) -> None:
        self.key = list(range(SIGNS))
        rng.shuffle(self.key)
        self.sign_of = {letter: s for s, letter in enumerate(self.key)}
        ends = [q for q in range(QUARTERS) for _ in range(SIGNS)]
        rng.shuffle(ends)
        self.end_class = ends
        self.rng = rng
        self.weights = [1 / (i + 1) for i in range(TURNS)]

    @staticmethod
    def front(s: int, q: int) -> int:
        return (s + 7 * q) % N_FRONT

    def write(self, lines: list[list[int]]) -> list[list[str]]:
        out = []
        for r, line in enumerate(lines):
            q, words = 0, []
            for letter in line:
                s = self.sign_of[letter]
                j = self.rng.choices(range(TURNS), self.weights)[0]
                e = (q * SIGNS + s + r) % CELLS
                words.append(f"F{self.front(s, q)}|M{(2 * s + j) % N_MIDDLE}_{e}")
                q = self.end_class[e]
            out.append(words)
        return out

    def read(self, written: list[list[str]]) -> list[list[int]]:
        out = []
        for r, line in enumerate(written):
            q, letters = 0, []
            for w in line:
                stem, e = w.split("_")
                f, m = stem.split("|")
                s = (int(f[1:]) - 7 * q) % N_FRONT
                assert s < SIGNS and (int(m[1:]) - 2 * s) % N_MIDDLE < TURNS
                assert int(e) == (q * SIGNS + s + r) % CELLS
                letters.append(self.key[s])
                q = self.end_class[int(e)]
            out.append(letters)
        return out


def plant_folios() -> tuple[dict, dict]:
    stream = probes.load_latin_stream(40000)
    wheel = PieceWheel(random.Random(5))
    by_folio, at, truth = {}, 0, {}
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
        chunks = [lines[i : i + 30] for i in range(0, len(lines), 30)]
        written = []
        for chunk in chunks:
            w = wheel.write(chunk)
            assert wheel.read(w) == chunk
            written.extend(w)
        by_folio[folio] = written
    cells = {}
    for lines in by_folio.values():
        for line in lines:
            q = 0
            for w in line:
                stem, e = w.split("_")
                s = (int(stem.split("|")[0][1:]) - 7 * q) % N_FRONT
                cells.setdefault(stem, Counter())[(s, q)] += 1
                q = wheel.end_class[int(e)]
    truth = {stem: c.most_common(1)[0][0] for stem, c in cells.items()}
    return by_folio, truth


class PieceModel(fc.Model):
    """
    fc.Model with the emission P(stem | cell) replaced by P(front | cell) * P(middle | cell).
    """

    def __init__(self, corpus, n_sign, n_q, rng, smart) -> None:
        super().__init__(corpus, n_sign, n_q, rng, smart)
        fronts = sorted({t.split("|")[0] for t in corpus.types})
        mids = sorted({t.split("|")[1] for t in corpus.types})
        self.fid = np.array([fronts.index(t.split("|")[0]) for t in corpus.types])
        self.mid = np.array([mids.index(t.split("|")[1]) for t in corpus.types])
        self.n_front, self.n_mid = len(fronts), len(mids)
        cell = self.sign * n_q + self.quarter
        self.nf = np.zeros((n_sign * n_q, self.n_front))
        np.add.at(self.nf, (cell, self.fid), corpus.unigram)
        self.nm = np.zeros((n_sign * n_q, self.n_mid))
        np.add.at(self.nm, (cell, self.mid), corpus.unigram)

    def sweep(self) -> int:
        moved, shape = 0, (self.ns_, self.nq_)
        for w in range(len(self.c.types)):
            li, ln = self.c.left[w]
            ri, rn = self.c.right[w]
            vl = np.bincount(self.sign[li], weights=ln, minlength=self.ns_).astype(float)
            vr = np.bincount(self.sign[ri], weights=rn, minlength=self.ns_).astype(float)
            ve = self.c.left_end[w]
            sc, s0, q0, uw = self.c.selfc[w], self.sign[w], self.quarter[w], self.c.unigram[w]
            f, m, c0 = self.fid[w], self.mid[w], s0 * self.nq_ + q0
            self.ns[:, s0] -= vl
            self.ns[s0, :] -= vr
            self.ns[s0, s0] -= sc
            self.nq[:, q0] -= ve
            self.nc[s0, q0] -= uw
            self.nf[c0, f] -= uw
            self.nm[c0, m] -= uw
            g = fc.sign_gain(self.ns, vl, vr, sc)[:, None] + fc.quarter_gain(self.nq, ve)[None, :]
            emit = (fc.xlx(self.nf[:, f] + uw) - fc.xlx(self.nf[:, f])
                    + fc.xlx(self.nm[:, m] + uw) - fc.xlx(self.nm[:, m])).reshape(shape)
            g = g + emit - 2 * (fc.xlx(self.nc + uw) - fc.xlx(self.nc))
            s, q = np.unravel_index(int(np.argmax(g)), g.shape)
            c1 = s * self.nq_ + q
            self.ns[:, s] += vl
            self.ns[s, :] += vr
            self.ns[s, s] += sc
            self.nq[:, q] += ve
            self.nc[s, q] += uw
            self.nf[c1, f] += uw
            self.nm[c1, m] += uw
            moved += int((s, q) != (s0, q0))
            self.sign[w], self.quarter[w] = s, q
        return moved

    def bits(self, t: np.ndarray) -> float:
        sa, ea, b = self.sign[t[:, 0]], t[:, 1], t[:, 2]
        sb, qb = self.sign[b], self.quarter[b]
        cb = sb * self.nq_ + qb
        p_s = (self.ns[sa, sb] + 0.5) / (self.ns.sum(1)[sa] + 0.5 * self.ns_)
        p_q = (self.nq[ea, qb] + 0.5) / (self.nq.sum(1)[ea] + 0.5 * self.nq_)
        tot = self.nc[sb, qb]
        p_f = (self.nf[cb, self.fid[b]] + 0.5) / (tot + 0.5 * self.n_front)
        p_m = (self.nm[cb, self.mid[b]] + 0.5) / (tot + 0.5 * self.n_mid)
        return float(-np.log2(p_s * p_q * p_f * p_m).mean())


def carrier_fit(corpus, piece: int, rng: np.random.Generator, restarts: int = 8, sweeps: int = 30):
    """
    The machine's own claim: the sign is a function of one piece given the quarter. Quarters come from
    smart_start; then all stems sharing (quarter, piece) move between signs together.
    """
    best = None
    t = corpus.train
    trans = np.zeros((len(corpus.types), len(corpus.types)))
    np.add.at(trans, (t[:, 0], t[:, 2]), 1)
    for k in range(restarts):
        m = fc.Model(corpus, SIGNS, QUARTERS, np.random.default_rng(100 + k), True)
        keys = [(int(m.quarter[i]), ty.split("|")[piece]) for i, ty in enumerate(corpus.types)]
        groups = {}
        for i, key in enumerate(keys):
            groups.setdefault(key, []).append(i)
        groups = [np.array(g) for g in groups.values()]
        start = rng.integers(SIGNS, size=len(groups))
        for g, s in zip(groups, start):
            m.sign[g] = s
        set_counts(m)
        for _ in range(sweeps):
            moved = 0
            for g in groups:
                inside = np.zeros(len(corpus.types), dtype=bool)
                inside[g] = True
                col = trans[:, g].sum(1) * ~inside
                row = trans[g, :].sum(0) * ~inside
                vl = np.bincount(m.sign, weights=col, minlength=SIGNS)
                vr = np.bincount(m.sign, weights=row, minlength=SIGNS)
                sc = trans[np.ix_(g, g)].sum()
                s0, q, uw = m.sign[g[0]], m.quarter[g[0]], corpus.unigram[g].sum()
                m.ns[:, s0] -= vl
                m.ns[s0, :] -= vr
                m.ns[s0, s0] -= sc
                m.nc[s0, q] -= uw
                gain = fc.sign_gain(m.ns, vl, vr, sc) - (fc.xlx(m.nc[:, q] + uw) - fc.xlx(m.nc[:, q]))
                s = int(np.argmax(gain))
                m.ns[:, s] += vl
                m.ns[s, :] += vr
                m.ns[s, s] += sc
                m.nc[s, q] += uw
                m.sign[g] = s
                moved += int(s != s0)
            if not moved:
                break
        tb = m.bits(t)
        if best is None or tb < best[0]:
            best = (tb, m)
    return best[1]


def set_counts(m) -> None:
    t, c = m.c.train, m.c
    m.ns[:] = 0
    np.add.at(m.ns, (m.sign[t[:, 0]], m.sign[t[:, 2]]), 1)
    m.nq[:] = 0
    np.add.at(m.nq, (t[:, 1], m.quarter[t[:, 2]]), 1)
    m.nc[:] = 0
    np.add.at(m.nc, (m.sign, m.quarter), c.unigram)


MODELS = (
    ("seam 4 stem", 1, 4, fc.Model),
    ("17x4 stem", 17, 4, fc.Model),
    ("class 17 pcs", 17, 1, PieceModel),
    ("seam 4 pcs", 1, 4, PieceModel),
    ("17x4 pcs", 17, 4, PieceModel),
)


def evaluate(name: str, by_folio: dict, split, carriers: tuple, truth: dict | None = None) -> None:
    odd, even = harness.odd_even_split(by_folio)
    corpus = fc.Corpus({f: by_folio[f] for f in odd}, {f: by_folio[f] for f in even}, split)
    t = corpus.test
    row, fitted = [], {}
    for label, n_sign, n_q, cls in MODELS:
        best = None
        for seed, smart in ((1, True), (2, True), (3, False)):
            m = fc.fit(cls(corpus, n_sign, n_q, np.random.default_rng(seed), smart))
            tb = m.bits(corpus.train)
            if best is None or tb < best[0]:
                best = (tb, m)
        fitted[label] = best[1]
        row.append(f"{label} {best[1].bits(t):.3f}")
    for piece in carriers:
        cm = carrier_fit(corpus, piece, np.random.default_rng(7))
        fitted[f"carrier {'PM'[piece]}"] = cm
        row.append(f"carrier {'PM'[piece]} {cm.bits(t):.3f}")
    print(f"  {name:8} {len(corpus.types)} stems, EVEN bigrams {len(t)} | " + " | ".join(row), flush=True)
    if truth:
        tm = fc.Model(corpus, SIGNS, QUARTERS, np.random.default_rng(1), False)
        tm.sign = np.array([truth[x][0] for x in corpus.types])
        tm.quarter = np.array([truth[x][1] for x in corpus.types])
        set_counts(tm)
        print(f"  {'':8} true assignment (17x4 stem): EVEN {tm.bits(t):.3f}", flush=True)
        w = corpus.unigram
        ts = [truth[x][0] for x in corpus.types]
        tq = [truth[x][1] for x in corpus.types]
        for label in ("17x4 stem", "17x4 pcs") + tuple(f"carrier {'PM'[p]}" for p in carriers):
            fm = fitted[label]
            print(f"  {'':8} {label}: sign purity {fc.purity(fm.sign, ts, w):.3f}, "
                  f"quarter purity {fc.purity(fm.quarter, tq, w):.3f}", flush=True)


def plant_split(w: str) -> tuple[str, str]:
    stem, end = w.split("_")
    return stem, end


def b_split(w: str) -> tuple[str, str]:
    p, m, e = probes.pme_split(w)
    return f"{p}|{m}", e


def main() -> None:
    print("== Bits per next stem on blind EVEN (lower is better), vocabulary top 600 stems of ODD", flush=True)
    plant, truth = plant_folios()
    n = sum(len(l) for ls in plant.values() for l in ls)
    print(f"  plant: front ring {N_FRONT}, middle ring {N_MIDDLE}, {TURNS} turns, {len(truth)} stems, "
          f"{n} words, round trip OK", flush=True)
    evaluate("plant", plant, plant_split, (0, 1), truth)
    for reading in ("zl", "it"):
        b = fc.b_folios(reading)
        evaluate(f"B {reading}", b, b_split, (1,))
        evaluate(f"null {reading}", shuffled(b, random.Random(11)), b_split, (1,))


def shuffled(by_folio: dict, rng: random.Random) -> dict:
    out = {}
    for f, lines in by_folio.items():
        out[f] = []
        for ln in lines:
            ln = list(ln)
            rng.shuffle(ln)
            out[f].append(ln)
    return out


if __name__ == "__main__":
    main()
