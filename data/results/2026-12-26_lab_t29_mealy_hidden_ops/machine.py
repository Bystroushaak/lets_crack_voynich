"""
Task 29, step 2: a Mealy machine with hidden operations, and can it be reconstructed backwards?

Writer (RemoteFox 26 Dec: "moje teorie byla na neco jako mealyho automat"; "mas rotace disku,
znaky co se nepisou do textu, takze musi neco delat a jeste mozna navic stavovy automat"):

- state: the quarter q the hand is in, a mode bit, and the turn r of ring 4;
- a letter sits on one sign of the row; the hand takes that sign's copy in quarter q;
- the word is the prefix of that place plus the ending ring 4 shows beside it (place + r);
- the ending's class sends the hand to the next quarter, mode 1 sends it one quarter further
  (a shift by two would keep the parity of the quarter, and a blind fit hides the mode in it);
- ring 4 turns one place at every new line;
- one place in each quarter carries an unwritten mark: landing there writes nothing, the hand
  steps one quarter on and the mode flips.

The reader sees the quarter in the prefix, so a word in an unexpected quarter tells it how many
marks were hit in between. Four marks in a row would be invisible: the writer refuses them.
A mark hit at the end of a line shows only in the next line's first word, so the reader cannot
tell on which side of the break that letter stood. The letters come back in order; the round trip
is checked on the whole stream, since a line break of the plain text carries nothing.

Detector, blind and the same for the plant and for B: give every prefix a state and every ending
a target state so that the next word's prefix state is predicted (Cohen's kappa); then allow two
tables and a mode that switches along the page (Viterbi with a cost per switch).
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

K = 4
SIGNS = 17
PLACES = K * SIGNS
SWITCH_COST = 3.0


class Wheel:
    def __init__(self, rng: random.Random, marked_letters: list[int] | None) -> None:
        self.key = list(range(SIGNS))
        rng.shuffle(self.key)
        self.sign_of_letter = {letter: s for s, letter in enumerate(self.key)}
        ends = [c for c in range(K) for _ in range(SIGNS)]
        rng.shuffle(ends)
        self.end_class = ends
        self.mark = {q: -1 if marked_letters is None else self.sign_of_letter[marked_letters[q]] for q in range(K)}

    def prefix(self, q: int, sign: int) -> str:
        return f"p{q * SIGNS + sign}"

    def ending(self, q: int, sign: int, r: int) -> str:
        return f"e{(q * SIGNS + sign + r) % PLACES}"

    def next_quarter(self, ending: str, mode: int) -> int:
        return (self.end_class[int(ending[1:])] + mode) % K


def write(wheel: Wheel, pages: list[list[list[int]]]) -> tuple[list, list]:
    out, modes = [], []
    q, mode, pending = 0, 0, 0
    for page in pages:
        out_page, mode_page = [], []
        for r, line in enumerate(page):
            words, wmodes = [], []
            for letter in line:
                sign = wheel.sign_of_letter[letter]
                if sign == wheel.mark[q]:
                    pending += 1
                    assert pending < K, "four marks in a row cannot be read"
                    q, mode = (q + 1) % K, mode ^ 1
                    continue
                pending = 0
                ending = wheel.ending(q, sign, r)
                words.append((wheel.prefix(q, sign), ending))
                wmodes.append(mode)
                q = wheel.next_quarter(ending, mode)
            out_page.append(words)
            mode_page.append(wmodes)
        out.append(out_page)
        modes.append(mode_page)
    assert pending == 0, "text may not end on a mark"
    return out, modes


def read(wheel: Wheel, written: list) -> list[list[list[int]]]:
    pages = []
    q, mode = 0, 0
    for page in written:
        out_page = []
        for r, line in enumerate(page):
            letters = []
            for prefix, ending in line:
                place = int(prefix[1:])
                q_word, sign = divmod(place, SIGNS)
                while q != q_word:
                    letters.append(wheel.key[wheel.mark[q]])
                    q, mode = (q + 1) % K, mode ^ 1
                assert ending == wheel.ending(q, sign, r)
                letters.append(wheel.key[sign])
                q = wheel.next_quarter(ending, mode)
            out_page.append(letters)
        pages.append(out_page)
    return pages


def flat(pages: list) -> list:
    return [x for pg in pages for ln in pg for x in ln]


def latin_pages() -> list[list[list[int]]]:
    stream = probes.load_latin_stream(40000)
    pages, at = [], 0
    for folio in harness.load_b("zl").values():
        page = []
        for para in folio:
            for line in para:
                size = len(line.words)
                if at + size > len(stream):
                    return pages
                page.append(stream[at : at + size])
                at += size
        pages.append(page)
    return pages


def b_pages(reading: str) -> list[list[list[tuple[str, str]]]]:
    pages = []
    for folio in harness.load_b(reading).values():
        page = []
        for para in folio:
            for line in para:
                page.append([pe(w) for w in line.words])
        pages.append(page)
    return pages


def pe(word: str) -> tuple[str, str]:
    p, _, e = probes.pme_split(word)
    return ("P:" + p, "E:" + e)


class Fit:
    """
    Prefix -> state, ending -> target state, over within-line bigrams (end of a, prefix of b).
    """

    def __init__(self, pages: list, min_count: int = 5) -> None:
        pre = Counter(w[0] for pg in pages for ln in pg for w in ln)
        end = Counter(w[1] for pg in pages for ln in pg for w in ln)
        keep_p = sorted(p for p, n in pre.items() if n >= min_count)
        keep_e = sorted(e for e, n in end.items() if n >= min_count)
        self.pi = {p: i for i, p in enumerate(keep_p)}
        self.ei = {e: i for i, e in enumerate(keep_e)}
        self.np_, self.ne = len(keep_p) + 1, len(keep_e) + 1
        self.seqs = []
        for pg in pages:
            seq = []
            for ln in pg:
                for a, b in zip(ln, ln[1:]):
                    seq.append((self.ei.get(a[1], self.ne - 1), self.pi.get(b[0], self.np_ - 1)))
            self.seqs.append(np.array(seq, dtype=int).reshape(-1, 2))

    def counts(self, masks: list | None, mode: int) -> np.ndarray:
        c = np.zeros((self.ne, self.np_))
        for i, seq in enumerate(self.seqs):
            if len(seq) == 0:
                continue
            sel = seq if masks is None else seq[masks[i] == mode]
            np.add.at(c, (sel[:, 0], sel[:, 1]), 1)
        return c


def kappa(cs: list[np.ndarray], tables: list[np.ndarray], s: np.ndarray) -> float:
    n = sum(c.sum() for c in cs)
    agree, pred, obs = 0.0, np.zeros(K), np.zeros(K)
    for c, t in zip(cs, tables):
        agree += c[t[:, None] == s[None, :]].sum()
        np.add.at(pred, t, c.sum(1))
        np.add.at(obs, s, c.sum(0))
    agree, pred, obs = agree / n, pred / n, obs / n
    chance = float(pred @ obs)
    return (agree - chance) / (1 - chance)


def coordinate_fit(cs: list[np.ndarray], rng: np.random.Generator, s: np.ndarray | None = None,
                   tables: list | None = None, sweeps: int = 30) -> tuple[float, list, np.ndarray]:
    ne, np_ = cs[0].shape
    s = rng.integers(K, size=np_) if s is None else s.copy()
    tables = [rng.integers(K, size=ne) for _ in cs] if tables is None else [t.copy() for t in tables]
    best = kappa(cs, tables, s)
    for _ in range(sweeps):
        improved = False
        for ti in range(len(tables)):
            for e in range(ne):
                for k in range(K):
                    if k == tables[ti][e]:
                        continue
                    old = tables[ti][e]
                    tables[ti][e] = k
                    val = kappa(cs, tables, s)
                    if val > best + 1e-12:
                        best, improved = val, True
                    else:
                        tables[ti][e] = old
        for p in range(np_):
            for k in range(K):
                if k == s[p]:
                    continue
                old = s[p]
                s[p] = k
                val = kappa(cs, tables, s)
                if val > best + 1e-12:
                    best, improved = val, True
                else:
                    s[p] = old
        if not improved:
            break
    return best, tables, s


def fit_one(fit: Fit, seed: int, restarts: int = 4) -> tuple[float, list, np.ndarray]:
    rng = np.random.default_rng(seed)
    c = [fit.counts(None, 0)]
    return max((coordinate_fit(c, rng) for _ in range(restarts)), key=lambda x: x[0])


def viterbi_modes(fit: Fit, tables: list, s: np.ndarray) -> list[np.ndarray]:
    masks = []
    for seq in fit.seqs:
        if len(seq) == 0:
            masks.append(np.zeros(0, dtype=int))
            continue
        hit = np.stack([(t[seq[:, 0]] == s[seq[:, 1]]).astype(float) for t in tables], axis=1)
        score = hit[0].copy()
        back = np.zeros((len(seq), 2), dtype=int)
        for i in range(1, len(seq)):
            stay, switch = score, score[::-1] - SWITCH_COST
            back[i] = np.where(stay >= switch, [0, 1], [1, 0])
            score = np.maximum(stay, switch) + hit[i]
        m = np.zeros(len(seq), dtype=int)
        m[-1] = int(np.argmax(score))
        for i in range(len(seq) - 1, 0, -1):
            m[i - 1] = back[i][m[i]]
        masks.append(m)
    return masks


def fit_two(fit: Fit, seed: int, rounds: int = 6) -> tuple[float, list, list]:
    rng = np.random.default_rng(seed)
    _, (t0,), s0 = fit_one(fit, seed)
    starts = [[t0, (t0 + j) % K] for j in range(1, K)]
    starts += [None] * 3
    best = None
    for start in starts:
        s = s0.copy()
        if start is None:
            masks = [np.repeat(rng.integers(2, size=len(q) // 15 + 1), 15)[: len(q)] for q in fit.seqs]
            cs = [fit.counts(masks, 0), fit.counts(masks, 1)]
            _, tables, s = coordinate_fit(cs, rng, s, [t0, rng.integers(K, size=len(t0))], sweeps=10)
        else:
            tables = [t.copy() for t in start]
        for _ in range(rounds):
            masks = viterbi_modes(fit, tables, s)
            cs = [fit.counts(masks, 0), fit.counts(masks, 1)]
            val, tables, s = coordinate_fit(cs, rng, s, tables, sweeps=10)
        if best is None or val > best[0]:
            best = (val, masks)
    val, masks = best
    switches = sum(int(np.abs(np.diff(m)).sum()) for m in masks)
    return val, masks, [switches]


def shuffled(pages: list, seed: int) -> list:
    rng = random.Random(seed)
    out = []
    for pg in pages:
        npg = []
        for ln in pg:
            ln = list(ln)
            rng.shuffle(ln)
            npg.append(ln)
        out.append(npg)
    return out


def mode_agreement(masks: list, true_modes: list) -> float:
    agree = total = 0
    for m, tpage in zip(masks, true_modes):
        bigram_modes = [ln[i + 1] for ln in tpage for i in range(len(ln) - 1)]
        if not bigram_modes:
            continue
        t = np.array(bigram_modes)
        agree += max(int((m == t).sum()), int((m != t).sum()))
        total += len(t)
    return agree / total


def report(name: str, pages: list, seed: int, true_modes: list | None = None) -> None:
    fit = Fit(pages)
    k1, _, _ = fit_one(fit, seed)
    k2, masks, (sw,) = fit_two(fit, seed)
    n = sum(len(s) for s in fit.seqs)
    extra = f" | mode found {mode_agreement(masks, true_modes):.3f}" if true_modes else ""
    print(f"  {name:28} bigrams {n:6} | one table kappa {k1:.3f} | two tables {k2:.3f}, "
          f"{sw} switches ({sw / max(n, 1) * 100:.1f} per 100){extra}")


def main() -> None:
    letters = Counter(x for pg in latin_pages() for ln in pg for x in ln)
    ranked = [x for x, _ in letters.most_common()]
    marked = ranked[8:12]
    wheel = Wheel(random.Random(11), marked)
    plain = latin_pages()
    written, modes = write(wheel, plain)
    assert flat(read(wheel, written)) == flat(plain)
    n_letters = sum(len(ln) for pg in plain for ln in pg)
    n_words = sum(len(ln) for pg in written for ln in pg)
    flips = sum(abs(a - b) for pg in modes for ln in pg for a, b in zip(ln, ln[1:]))
    print(f"== Writer: {n_letters} Latin letters on {len(plain)} pages -> {n_words} words, "
          f"round trip OK; marked letters {marked}, {n_letters - n_words} marks hit, "
          f"{flips} mode flips inside lines")
    no_marks = Wheel(random.Random(11), None)
    plain_written, _ = write(no_marks, plain)
    assert read(no_marks, plain_written) == plain

    print("\n== Detector (blind), plant")
    report("plant without marks", plain_written, 1)
    report("plant with marks", written, 1, modes)
    report("plant with marks, shuffled", shuffled(written, 3), 1)
    print("\n== Detector (blind), Currier B prose, prefix and ending from pme_split")
    for reading in ("zl", "it"):
        pages = b_pages(reading)
        report(f"B {reading}", pages, 1)
        for seed in (3, 4):
            report(f"B {reading}, shuffled in line s{seed}", shuffled(pages, seed), 1)


if __name__ == "__main__":
    main()
