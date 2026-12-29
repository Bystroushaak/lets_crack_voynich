"""
Core ring: if cores are homophones of wheel places and the place drifts slowly along the line, which cores
stand near each other in the text folds into a ring. Spectral seriation of the commonest cores.

From move_steps (26 Dec): B's core repeats fall below 1 at k = 5-8 (0.80), as a place drifting on 34-68
places with steps <= 8 gives; a 17-place move does not. Then the neighbourhood graph of cores must be a
ring (R2 has 68 items), with places recoverable up to rotation and mirror.

Affinity: for the T commonest cores, co-occurrence in a line at distance 1..L over the same under in-line
shuffle (20 shuffles), excess clipped at 0. Normalised affinity D^-1/2 W D^-1/2, eigenvectors v2, v3;
angle = atan2(v3, v2). A ring gives lambda2 ~ lambda3 well above lambda4.
Plant: the move wheel of move_steps (ring 68, Latin, s = 0, steps <= 8 by frequency), core slots and
core-type count of B (44 Zipf variants per place); recovery = |mean exp(i(angle -+ place angle))|, 1 = exact.
"""

from __future__ import annotations

import sys
import math
import random
import importlib.util
from pathlib import Path
from collections import Counter

import numpy as np

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
RESULTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB))


def load(name: str, rel: str):
    spec = importlib.util.spec_from_file_location(name, RESULTS / rel)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


ms = load("move_steps", "2026-12-26_lab_move_steps/machine.py")
ar = ms.ar
T, L = 40, 3


def folio_lines(reading: str) -> dict[str, list[list[str]]]:
    import harness

    return {f: [[ms.core(w) for w in l.words] for p in ps for l in p] for f, ps in harness.load_b(reading).items()}


def cooc(lines: list[list[str]], top: list[str]) -> np.ndarray:
    idx = {c: i for i, c in enumerate(top)}
    m = np.zeros((len(top), len(top)))
    for ln in lines:
        pos = [(i, idx[x]) for i, x in enumerate(ln) if x in idx]
        for a in range(len(pos)):
            for b in range(a + 1, len(pos)):
                if pos[b][0] - pos[a][0] > L:
                    break
                i, j = pos[a][1], pos[b][1]
                m[i, j] += 1
                m[j, i] += 1
    return m


def shuffled(lines, rng):
    out = []
    for ln in lines:
        ln = list(ln)
        rng.shuffle(ln)
        out.append(ln)
    return out


def spectrum(lines: list[list[str]], rng: random.Random, top: list[str] | None = None):
    if top is None:
        freq = Counter(x for ln in lines for x in ln if x[0] != "#")
        top = [c for c, _ in freq.most_common(T)]
    obs = cooc(lines, top)
    exp = sum(cooc(shuffled(lines, rng), top) for _ in range(20)) / 20
    w = np.clip((obs + 0.5) / (exp + 0.5) - 1, 0, None)
    np.fill_diagonal(w, 0)
    d = w.sum(1)
    d[d == 0] = 1
    a = w / np.sqrt(np.outer(d, d))
    vals, vecs = np.linalg.eigh(a)
    order = np.argsort(-vals)
    vals, vecs = vals[order], vecs[:, order]
    angle = np.arctan2(vecs[:, 2], vecs[:, 1])
    return top, vals, angle


def recovery(angle: np.ndarray, truth: np.ndarray) -> float:
    return max(abs(np.exp(1j * (angle - truth)).mean()), abs(np.exp(1j * (angle + truth)).mean()))


def ring_score(vals: np.ndarray) -> tuple[float, float]:
    return vals[2] / vals[1], (vals[2] - vals[3]) / vals[1]


def plant(fl: dict, v: int, n_ring: int, seed: int) -> tuple[list[list[str]], dict]:
    stream = ar.units()["LAT letters"][0]
    wr = ms.KeyMove(ms.small_freq_key(Counter(stream), 14), n_ring)
    hrng, at, out = random.Random(seed), 0, []
    w = [1 / (i + 1) for i in range(v)]
    place_of = {}
    for lines in fl.values():
        for ln in lines:
            if at + len(ln) > len(stream):
                return out, place_of
            letters = stream[at : at + len(ln)]
            at += len(ln)
            places = wr.write([letters])[0]
            assert wr.read([places]) == [letters]
            row = []
            for p, x in zip(places, ln):
                if x[0] == "#":
                    row.append(x)
                else:
                    t = f"p{p}v{hrng.choices(range(v), w)[0]}"
                    place_of[t] = p
                    row.append(t)
            out.append(row)
    return out, place_of


def main() -> None:
    rng = random.Random(1)
    print(f"== top {T} cores, co-occurrence at distance 1..{L} in a line over in-line shuffle; eigen of normalised"
          " affinity", flush=True)
    fl = folio_lines("zl")
    for n_ring in (68, 34):
        lines, place_of = plant(fl, round(2977 / n_ring), n_ring, 8)
        top, vals, angle = spectrum(lines, rng)
        truth = np.array([2 * math.pi * place_of[t] / n_ring for t in top])
        r3, gap = ring_score(vals)
        print(f"  plant ring {n_ring}: lambda2..6 " + " ".join(f"{x:.3f}" for x in vals[1:6])
              + f" | l3/l2 {r3:.2f} gap {gap:.2f} | recovery {recovery(angle, truth):.2f}", flush=True)
        sh = shuffled(lines, rng)
        _, nv, nang = spectrum(sh, rng, top)
        print(f"  plant ring {n_ring} shuffled: lambda2..6 " + " ".join(f"{x:.3f}" for x in nv[1:6])
              + f" | recovery {recovery(nang, truth):.2f}", flush=True)
    for reading in ("zl", "it"):
        lines = [l for ls in folio_lines(reading).values() for l in ls]
        top, vals, angle = spectrum(lines, rng)
        r3, gap = ring_score(vals)
        print(f"  B {reading}: lambda2..6 " + " ".join(f"{x:.3f}" for x in vals[1:6]) + f" | l3/l2 {r3:.2f} gap {gap:.2f}",
              flush=True)
        nulls = []
        for s in range(10):
            _, nv, _ = spectrum(shuffled(lines, rng), rng, top)
            nulls.append(nv)
        nl = np.array(nulls)
        print(f"  B {reading} shuffled x10: lambda2..6 " + " ".join(f"{x:.3f}" for x in nl.mean(0)[1:6])
              + f" | max lambda2 {nl[:, 1].max():.3f}", flush=True)
        if reading == "zl":
            ring = sorted(zip(angle, top))
            print("  B zl cores around the circle: " + " ".join(c for _, c in ring), flush=True)


if __name__ == "__main__":
    main()
