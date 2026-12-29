"""
Rank of the neighbour dependence among the 17 commonest cores (adjacent pairs): singular values of the
standardised residuals (obs - E) / sqrt(E), E = mean of in-line slot shuffles. A move wheel gives shifted rows
(a circulant: many comparable singular values); a few alternating classes of cores give one or two.
Reported: squared singular values 1..4 minus the same of a shuffled text (noise floor), as shares of the
excess total.
"""

import random
from collections import Counter

import numpy as np

import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("free_homo", Path(__file__).with_name("machine.py"))
fh = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fh)
sr, cm, N = fh.sr, fh.cm, fh.N


def matrix(lines, top):
    idx = {c: i for i, c in enumerate(top)}
    m = np.zeros((N, N))
    for ln in lines:
        for a, b in zip(ln, ln[1:]):
            if a in idx and b in idx:
                m[idx[a], idx[b]] += 1
    return m


def spectrum(lines, top, exp):
    r = (matrix(lines, top) - exp) / np.sqrt(exp)
    return np.linalg.svd(r, compute_uv=False) ** 2


def rank(name, by_folio, rng):
    lines = [l for ls in by_folio.values() for l in ls]
    top = [c for c, _ in Counter(x for ln in lines for x in ln if x[0] != "#").most_common(N)]
    exp = sum(matrix(sr.slot_shuffle(lines, rng), top) for _ in range(30)) / 30
    real = spectrum(lines, top, exp)
    noise = sum(spectrum(sr.slot_shuffle(lines, rng), top, exp) for _ in range(10)) / 10
    ex = np.clip(real - noise, 0, None)
    tot = ex.sum()
    print(f"  {name:22} excess {tot:6.1f} | shares s1..s4 " + " ".join(f"{x / tot:.2f}" for x in ex[:4])
          + f" | s1+s2 {ex[:2].sum() / tot:.2f}", flush=True)


def main():
    rng = random.Random(5)
    print("== adjacent pairs, 17 commonest cores: squared singular values of the residual, over the noise floor", flush=True)
    for r in ("zl", "it"):
        rank(f"B {r}", cm.b_core_folios(r), rng)
    for kind, packed in (("MOVE_FIT", False), ("MOVE_RAND", False), ("MOVE_RAND", True), ("FIXED", False)):
        for seed in (1, 2):
            rank(f"{kind}{' packed' if packed else ''} s{seed}", fh.plant(kind, seed, packed=packed), rng)




def axis(reading: str, rng) -> None:
    lines = [l for ls in cm.b_core_folios(reading).values() for l in ls]
    top = [c for c, _ in Counter(x for ln in lines for x in ln if x[0] != "#").most_common(N)]
    exp = sum(matrix(sr.slot_shuffle(lines, rng), top) for _ in range(30)) / 30
    u, s, vt = np.linalg.svd((matrix(lines, top) - exp) / np.sqrt(exp))
    rows = sorted(zip(top, u[:, 0], vt[0]), key=lambda t: t[1])
    idx = {c: i for i, c in enumerate(top)}
    check = {f"{a}>{b}": s[0] * u[idx[a], 0] * vt[0, idx[b]] for a, b in (("she", "ka"), ("ka", "che"), ("kee", "kee"), ("ta", "ta"))}
    print(f"  B {reading} first mode, core: as previous (u) / as next (v); residual of a>b ~ s1 u_a v_b", flush=True)
    print("    " + ", ".join(f"{c} {a:+.2f}/{b:+.2f}" for c, a, b in rows), flush=True)
    print("    check " + ", ".join(f"{k} {v:+.1f}" for k, v in check.items()), flush=True)


if __name__ == "__main__":
    main()
    for r in ("zl", "it"):
        axis(r, random.Random(6))
