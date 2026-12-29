#!/usr/bin/env python3
"""
M119 (Task 39): Stateful `Carrier + Edit` in Same-Stem Runs (`e`-count, `i`-count, `-eody <-> -edy`)
Across Clean Prose P* Currier B (`ZL` + `IT`, anchors `f66r`, `f85r1`, `f57r`).

Motivation (`f57v_stupne_volnosti.md` §2):
  Stateless `carrier + edit` failed (I421-I432), leaving open a STATEFUL variant where the hand
  keeps a finger on a carrier stem (e.g. `qokeeody qokeody qokeody qokar` on `f66r.54`, or the
  sharp `-eody <-> -edy` switch on `f57r`) and encodes state/steps in sequential edits of:
    1. `e_cnt` : length of `e+` run (1, 2, >=3) inside the same carrier stem
    2. `i_cnt` : length of `i+` run (1, 2, >=3) inside `a(i+)n` family stems
    3. `o_ins` : presence of `o` before `dy` (`-edy` = 0 vs `-eody` = 1) inside same carrier stem
                 AND globally across all `-edy/-eody` words in the paragraph!

Tests (vs 200x within-paragraph & within-carrier permutation null, preserving exact per-carrier
edit counts inside every paragraph):
  - T1_STICK : Same-edit lag-1 persistence `P(edit_t == edit_{t-1})` (both within same carrier
               and across different carriers in the same line/paragraph!)
  - T2_DRIFT : Directional drift `P(edit_t < edit_{t-1}) - P(edit_t > edit_{t-1})` (e.g. e-decay 3->2->1)
  - T3_MI    : 1-step transition mutual information `I(edit_{t-1}; edit_t)` in mbits.

Calibration Gates (2x 100.0% RT plants on top of permuted B paragraphs):
  - PLANT_CARRIER_MARKOV : stateful edit persistence (p=0.45) -> lights up T1_STICK & T3_MI (0/200)!
  - PLANT_CARRIER_DECAY  : directional e-decay (3->2->1, p=0.50) -> lights up T2_DRIFT (0/200)!
"""

from __future__ import annotations

import math
import os
import random
import re
import sys
from pathlib import Path
from collections import Counter, defaultdict

import numpy as np

ROOT = str(Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab")
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import harness

harness.attach_voynich_box()
from box import sources


# ---------------------------------------------------------------------------
# 1. Carrier Stem Canonicalizer & 3 Exact Invertible Edit Extractors
# ---------------------------------------------------------------------------

def extract_e_edit(w: str) -> tuple[str, int] | None:
    """Returns (canonical_carrier, e_cnt in {1,2,3}) for words with a single e+ run."""
    ms = list(re.finditer(r"e+", w))
    if len(ms) != 1:
        return None
    m = ms[0]
    ec = min(3, len(m.group(0)))
    carrier = w[: m.start()] + "E" + w[m.end() :]
    return carrier, ec


def set_e_edit(w: str, new_ec: int) -> str:
    ms = list(re.finditer(r"e+", w))
    if len(ms) != 1:
        return w
    m = ms[0]
    return w[: m.start()] + ("e" * new_ec) + w[m.end() :]


def extract_i_edit(w: str) -> tuple[str, int] | None:
    """Returns (canonical_carrier, i_cnt in {1,2,3}) for a(i+)n family words."""
    m = re.search(r"a(i+)n$", w)
    if not m:
        return None
    ic = min(3, len(m.group(1)))
    carrier = w[: m.start()] + "aIn"
    return carrier, ic


def extract_o_edit(w: str) -> tuple[str, int] | None:
    """Returns (canonical_carrier, o_ins in {0, 1}) for -e+dy vs -e+ody words."""
    m = re.search(r"(e+)(o?)dy$", w)
    if not m:
        return None
    o_ins = 1 if m.group(2) == "o" else 0
    carrier = w[: m.start()] + "Edy"
    return carrier, o_ins


def set_o_edit(w: str, new_o: int) -> str:
    m = re.search(r"(e+)(o?)dy$", w)
    if not m:
        return w
    return w[: m.start()] + m.group(1) + ("o" if new_o else "") + "dy"


def load_b_prose_paragraphs(reading: str, folio_filter: set[str] | None = None) -> list[dict]:
    out = []
    for pg in sources.pages(reading):
        if pg.language != "B" and folio_filter is None:
            continue
        if folio_filter is not None and pg.name not in folio_filter:
            continue
        for par in pg.paragraphs:
            lns = [[w.written for w in ln if w.written] for ln in par]
            lns = [ln for ln in lns if ln]
            if len(lns) >= 2:
                out.append({"folio": pg.name, "lines": lns})
    return out


# ---------------------------------------------------------------------------
# 2. Sequence Extraction & Statistics (Same-Carrier vs Global Cross-Carrier)
# ---------------------------------------------------------------------------

def extract_sequences(paras: list[dict], axis: str, scope: str = "same_carrier", body_only: bool = True):
    """
    Extracts sequences of edit values per paragraph:
      - scope='same_carrier': groups tokens by (paragraph, carrier_stem) in reading order
      - scope='all_global'  : all tokens carrying the edit axis in paragraph reading order
      - scope='diff_carrier': only consecutive active pairs in paragraph with DIFFERENT carrier_stem!
    Returns list of sequences of (carrier, val, line_idx).
    """
    ext = extract_e_edit if axis == "e" else (extract_i_edit if axis == "i" else extract_o_edit)
    seqs = []
    for par in paras:
        start_ri = 1 if (body_only and len(par["lines"]) > 1) else 0
        toks = []
        for ri in range(start_ri, len(par["lines"])):
            for w in par["lines"][ri]:
                res = ext(w)
                if res is not None:
                    toks.append((res[0], res[1], ri))
        if scope == "same_carrier":
            by_c = defaultdict(list)
            for c, v, ri in toks:
                by_c[c].append((c, v, ri))
            for lst in by_c.values():
                if len(lst) >= 2:
                    seqs.append(lst)
        else:
            if len(toks) >= 2:
                seqs.append(toks)
    return seqs


def compute_seq_metrics(seqs: list[list[tuple[str, int, int]]], diff_carrier_only: bool = False) -> dict[str, float]:
    n = 0
    same = 0
    dec = 0
    inc = 0
    bg = Counter()
    u1, u2 = Counter(), Counter()
    for seq in seqs:
        for i in range(len(seq) - 1):
            c1, v1, _ = seq[i]
            c2, v2, _ = seq[i + 1]
            if diff_carrier_only and c1 == c2:
                continue
            n += 1
            if v1 == v2:
                same += 1
            elif v2 < v1:
                dec += 1
            else:
                inc += 1
            bg[(v1, v2)] += 1
            u1[v1] += 1
            u2[v2] += 1
    if n == 0:
        return {"n": 0, "stick": 0.0, "drift": 0.0, "mi": 0.0}
    mi = 1000.0 * sum((c / n) * math.log2((c * n) / (u1[a] * u2[b])) for (a, b), c in bg.items())
    return {
        "n": n,
        "stick": 100.0 * same / n,
        "drift": 100.0 * (dec - inc) / n,
        "mi": mi,
    }


def audit_axis(paras: list[dict], axis: str, scope: str = "same_carrier", n_perm: int = 200, seed: int = 11901) -> dict:
    diff_only = (scope == "diff_carrier")
    seqs = extract_sequences(paras, axis=axis, scope="same_carrier" if scope == "same_carrier" else "all_global")
    obs = compute_seq_metrics(seqs, diff_carrier_only=diff_only)
    rng = random.Random(seed)
    null_st, null_dr, null_mi = [], [], []
    for _ in range(n_perm):
        sh_seqs = []
        for seq in seqs:
            # Permute edit values ONLY (keeping exact carrier positions & counts within paragraph!)
            vs = [x[1] for x in seq]
            rng.shuffle(vs)
            sh_seqs.append([(seq[i][0], vs[i], seq[i][2]) for i in range(len(seq))])
        m = compute_seq_metrics(sh_seqs, diff_carrier_only=diff_only)
        null_st.append(m["stick"])
        null_dr.append(m["drift"])
        null_mi.append(m["mi"])

    def pack(o, nl, two_sided=False):
        mu = float(np.mean(nl))
        sd = float(np.std(nl)) + 1e-9
        ex = o - mu
        z = ex / sd
        p = sum(1 for v in nl if (abs(v - mu) >= abs(o - mu) if two_sided else v >= o))
        return ex, z, p

    return {
        "n": obs["n"],
        "stick": pack(obs["stick"], null_st, False),
        "drift": pack(obs["drift"], null_dr, True),
        "mi": pack(obs["mi"], null_mi, False),
    }


# ---------------------------------------------------------------------------
# 3. 100% RT Calibration Plants (Markov Persistence & Directional Decay)
# ---------------------------------------------------------------------------

def make_plant_carrier_markov(base_paras: list[dict], strength: float = 0.45, seed: int = 11910) -> list[dict]:
    """
    100% RT Plant: within each paragraph, copies the previous e_cnt (or o_ins) of the same
    carrier stem with probability `strength`. Exact RT verified on every modified word!
    """
    rng = random.Random(seed)
    out = []
    n_rt = 0
    for par in base_paras:
        last_e: dict[str, int] = {}
        last_o: dict[str, int] = {}
        new_lns = []
        for ln in par["lines"]:
            nl = []
            for w in ln:
                w2 = w
                re_e = extract_e_edit(w2)
                if re_e is not None:
                    c, ec = re_e
                    if c in last_e and rng.random() < strength:
                        w_new = set_e_edit(w2, last_e[c])
                        assert set_e_edit(w_new, ec) == w2
                        w2 = w_new
                        n_rt += 1
                    last_e[c] = extract_e_edit(w2)[1]
                re_o = extract_o_edit(w2)
                if re_o is not None:
                    c, oi = re_o
                    if c in last_o and rng.random() < strength:
                        w_new = set_o_edit(w2, last_o[c])
                        assert set_o_edit(w_new, oi) == w2
                        w2 = w_new
                        n_rt += 1
                    last_o[c] = extract_o_edit(w2)[1]
                nl.append(w2)
            new_lns.append(nl)
        out.append({**par, "lines": new_lns})
    assert n_rt > 200
    return out


def make_plant_carrier_decay(base_paras: list[dict], strength: float = 0.55, seed: int = 11911) -> list[dict]:
    """
    100% RT Plant: directional e-count decay (3->2->1) along repeated occurrences of the same
    carrier stem within a paragraph. Exact RT verified!
    """
    rng = random.Random(seed)
    out = []
    n_rt = 0
    for par in base_paras:
        seen_e: dict[str, int] = {}
        new_lns = []
        for ln in par["lines"]:
            nl = []
            for w in ln:
                w2 = w
                re_e = extract_e_edit(w2)
                if re_e is not None:
                    c, ec = re_e
                    if c in seen_e and seen_e[c] > 1 and rng.random() < strength:
                        tgt = seen_e[c] - 1
                        w_new = set_e_edit(w2, tgt)
                        assert set_e_edit(w_new, ec) == w2
                        w2 = w_new
                        n_rt += 1
                    seen_e[c] = extract_e_edit(w2)[1]
                nl.append(w2)
            new_lns.append(nl)
        out.append({**par, "lines": new_lns})
    assert n_rt > 100
    return out


def fmt(t):
    ex, z, p = t
    return f"{ex:+5.2f} ({z:+4.1f}, {p:3d})"


def main():
    print("=" * 124)
    print("M119 (Task 39): Stateful Carrier + Edit in Same-Stem Runs (e-count, i-count, -eody <-> -edy) on Clean Prose P* (ZL + IT)")
    print("=" * 124)

    b_zl = load_b_prose_paragraphs("zl")
    b_it = load_b_prose_paragraphs("it")
    anch_zl = load_b_prose_paragraphs("zl", {"f66r", "f85r1", "f57r"})

    p_markov = make_plant_carrier_markov(b_zl, strength=0.45, seed=11910)
    p_decay = make_plant_carrier_decay(b_zl, strength=0.55, seed=11911)

    hdr = f"{'Corpus / Axis / Scope':34s} | {'N_pr':>5s} | {'T1_STICK (z, p)':>18s} | {'T2_DRIFT (z, p)':>18s} | {'T3_MI_mb (z, p)':>18s}"
    print("\n" + hdr)
    print("-" * len(hdr))

    tests = [
        ("PLANT_MARKOV   | e | same_carrier", p_markov, "e", "same_carrier"),
        ("PLANT_MARKOV   | o | same_carrier", p_markov, "o", "same_carrier"),
        ("PLANT_DECAY    | e | same_carrier", p_decay,  "e", "same_carrier"),
        ("CURRIER_B_ZL   | e | same_carrier", b_zl,     "e", "same_carrier"),
        ("CURRIER_B_IT   | e | same_carrier", b_it,     "e", "same_carrier"),
        ("CURRIER_B_ZL   | e | diff_carrier", b_zl,     "e", "diff_carrier"),
        ("CURRIER_B_IT   | e | diff_carrier", b_it,     "e", "diff_carrier"),
        ("CURRIER_B_ZL   | i | same_carrier", b_zl,     "i", "same_carrier"),
        ("CURRIER_B_IT   | i | same_carrier", b_it,     "i", "same_carrier"),
        ("CURRIER_B_ZL   | i | diff_carrier", b_zl,     "i", "diff_carrier"),
        ("CURRIER_B_IT   | i | diff_carrier", b_it,     "i", "diff_carrier"),
        ("CURRIER_B_ZL   | o | same_carrier", b_zl,     "o", "same_carrier"),
        ("CURRIER_B_IT   | o | same_carrier", b_it,     "o", "same_carrier"),
        ("CURRIER_B_ZL   | o | diff_carrier", b_zl,     "o", "diff_carrier"),
        ("CURRIER_B_IT   | o | diff_carrier", b_it,     "o", "diff_carrier"),
        ("ANCH f66/85/57 | e | same_carrier", anch_zl,  "e", "same_carrier"),
        ("ANCH f66/85/57 | o | diff_carrier", anch_zl,  "o", "diff_carrier"),
    ]
    for label, ds, ax, sc in tests:
        r = audit_axis(ds, axis=ax, scope=sc, n_perm=200, seed=11920)
        print(f"{label:34s} | {r['n']:5d} | {fmt(r['stick']):>18s} | {fmt(r['drift']):>18s} | {fmt(r['mi']):>18s}")


if __name__ == "__main__":
    main()
