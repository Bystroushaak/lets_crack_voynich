"""
Is the hand's state shown in the middle of the next word rather than in its prefix?

Lead: the previous word's ending governs the bench inside the next word (fakta, 2026-11-24 bench
seam). Plant: the same Mealy writer as machine.py, but the quarter is written in the middle and
the prefix carries only the sign. The blind detector predicts the next word's state token from the
word's ending; the state token is the prefix, the middle class (`col_collapse`), or both.
"""

from __future__ import annotations

import random

import numpy as np

import machine as m
import probes


def write_mid(wheel: m.Wheel, pages: list) -> list:
    out, q = [], 0
    for page in pages:
        out_page = []
        for r, line in enumerate(page):
            words = []
            for letter in line:
                sign = wheel.sign_of_letter[letter]
                ending = wheel.ending(q, sign, r)
                words.append({"P": f"p{sign}", "M": f"m{q}", "E": ending})
                q = wheel.next_quarter(ending, 0)
            out_page.append(words)
        out.append(out_page)
    return out


def read_mid(wheel: m.Wheel, written: list) -> list:
    pages, q = [], 0
    for page in written:
        out_page = []
        for r, line in enumerate(page):
            letters = []
            for w in line:
                sign = int(w["P"][1:])
                assert w["M"] == f"m{q}" and w["E"] == wheel.ending(q, sign, r)
                letters.append(wheel.key[sign])
                q = wheel.next_quarter(w["E"], 0)
            out_page.append(letters)
        pages.append(out_page)
    return pages


def b_words(reading: str) -> list:
    pages = []
    for folio in m.harness.load_b(reading).values():
        page = []
        for para in folio:
            for line in para:
                ws = []
                for w in line.words:
                    p, _, e = probes.pme_split(w)
                    mc, _ = probes.col_collapse(w)
                    ws.append({"P": p or "-", "M": mc or "-", "E": e or "-"})
                page.append(ws)
        pages.append(page)
    return pages


VIEWS = {
    "prefix": lambda w: "P:" + w["P"],
    "middle": lambda w: "M:" + w["M"],
    "prefix+middle": lambda w: "P:" + w["P"] + "|M:" + w["M"],
}


def as_pairs(pages: list, view: str) -> list:
    f = VIEWS[view]
    return [[[(f(w), "E:" + w["E"]) for w in ln] for ln in pg] for pg in pages]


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


def kappa_of(pages: list, view: str) -> tuple[float, int]:
    fit = m.Fit(as_pairs(pages, view))
    k, _, _ = m.fit_one(fit, 1, restarts=3)
    return k, fit.np_ - 1


def main() -> None:
    plain = m.latin_pages()
    wheel = m.Wheel(random.Random(11), None)
    written = write_mid(wheel, plain)
    assert read_mid(wheel, written) == plain
    print(f"== Plant: state in the middle, {sum(len(l) for p in written for l in p)} words, round trip OK")
    for view in VIEWS:
        k, n = kappa_of(written, view)
        print(f"  {view:14} state tokens {n:4} | kappa {k:.3f}")

    for reading in ("zl", "it"):
        pages = b_words(reading)
        print(f"\n== B {reading}: state token of the next word predicted from the word's ending")
        for view in VIEWS:
            k, n = kappa_of(pages, view)
            nulls = [kappa_of(shuffled(pages, s), view)[0] for s in (3, 4)]
            print(f"  {view:14} state tokens {n:4} | kappa {k:.3f} | shuffled in line "
                  f"{np.mean(nulls):.3f} ({min(nulls):.3f}-{max(nulls):.3f}) | gain {k - np.mean(nulls):+.3f}")


if __name__ == "__main__":
    main()
