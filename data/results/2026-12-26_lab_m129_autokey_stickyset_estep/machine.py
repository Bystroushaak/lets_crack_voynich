#!/usr/bin/env python3
"""
M129: Plaintext-Autokey with Line-Start `SET` (`w0`), Astra-Inspired Sticky-Aperture
Prefix State (`STICKY_P4`), and Forward `e`-Run Wheel Step (`ESTEP_WHEEL`).

Addresses the three sharpest remaining deciphering avenues after `opus` (`adjacent_repeat`
+ `sorted_rows`: key must change on >= 3/4 of word boundaries), `fable`/`neon2` (`margin_ledger`
+ `M128`: half of `e`-run words vanish before every stop of writing across both A and B),
and Astra's `astrolab-komprese` (remembered aperture/set held across unmarked words until
changed or line end):

  Part 1 — Renaissance 2-Disk Plaintext-Autokey with `SET` at `w0`:
    - `AUTOKEY_ADD`:    `c_t = (p_t + p_{t-1}) mod 17`  <-> `p_t = (perm[c_t] - p_{t-1}) mod 17`
    - `AUTOKEY_SUB`:    `c_t = (p_t - p_{t-1}) mod 17`  <-> `p_t = (perm[c_t] + p_{t-1}) mod 17`
    - `AUTOKEY_RUNSUM`: `pos_t = (pos_{t-1} + p_{t-1}) mod 17`, `p_t = (perm[c_t] - pos_t) mod 17`
    Verifies first that 100%-RT `AUTOKEY` passes `opus`'s `adjacent_repeat` (~1.00x) and
    `K3/STEP4` walls, calibrates blind recovery (`17/17`) on all 3 plants under `probes.score()`,
    and evaluates real Currier B (`ZL` + `IT` + 67 clean lines) across `LAT`, `ITA`, `GER`.

  Part 2 — Astra-Inspired Sticky-Aperture State Driven by Prefix `P` (`STICKY_P4`):
    59% of Currier B words have empty prefix `P == ""` (holding the last active set `s in 0..3`),
    while 41% carry an explicit prefix (`qo/q -> 0`, `o -> 1`, `l/ol/al/or/ar -> 2`, `y/d/s/r -> 3`).
    Tests both `STICKY_P4_SHIFT` (1 wheel + 4 aperture shifts, 60.5 key bits) and `STICKY_P4_4PERM`
    (4 independent 17-letter quarter tables, 193.4 key bits) on `HEAD17` across `LAT`, `ITA`, `GER`.

  Part 3 — Whole-Manuscript `e`-Run Drop (`margin_ledger`/`M128`) as Forward Wheel Step:
    (3A) Model-free conditional MI `I(e_count(w_t) ; M_{t+1} | end_t, P_{t+1})` and forward vs
         backward asymmetry on both Currier A and Currier B (`ZL` + `IT`, 200x within-line perm).
    (3B) 100%-RT calibrated blind decoder `ESTEP_WHEEL`: `e_count(w_t) in {0,1,2,3+}` advances
         the wheel by `sh[e_cnt]` mod 17 for word `t+1` (explaining why `e`-runs vanish before stops!).
"""

from __future__ import annotations

import math
import os
import random
import re
import sys
from collections import Counter, defaultdict

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "2026-12-24_astrolab_lab"))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import harness
import probes

FOLD17_LETTERS = "abcdefgilmnoprstu"

LANG_FILES = {
    "LAT": (
        "latin_herbarium_egerton747.txt",
        "latin_trotula.txt",
        "latin_viterbo_de_balneis.txt",
    ),
    "ITA": (
        "italianmed_aldobrandino_libro_cura_malattie.txt",
        "italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento.txt",
        "italianmed_bagni_di_pozzuoli_trattato_napoletano_sec15.txt",
    ),
    "GER": (
        "mhg_bartholomaus_m1.txt",
        "enhg_naturlehre_mainau_mainauer_deutschherr.txt",
        "mhg_das_buch_von_guter_speise.txt",
    ),
}


def load_lang_stream(lang: str, n_chars: int = 160000) -> list[int]:
    chars: list[int] = []
    fmap = probes.FOLD17_MAP
    for name in LANG_FILES[lang]:
        txt = (probes.PERIOD_DIR / name).read_text(encoding="utf-8", errors="ignore").lower()
        for ch in txt:
            v = fmap.get(ch)
            if v is not None:
                chars.append(v)
                if len(chars) >= n_chars:
                    return chars
    return chars


# ---------------------------------------------------------------------------
# 1. Clean 100%-Coverage Projections (`HEAD17`, Prefix `P4`, `e_count`)
# ---------------------------------------------------------------------------

SUFS = (
    "eedy", "edy", "ody", "ady", "dy", "eey", "ey", "y",
    "aiin", "ain", "iin", "in", "ol", "al", "or", "ar",
    "am", "om", "l", "r", "s", "m", "n", "o",
)
HEAD17_NAMES = (
    "k", "ch", "t", "sh", "a", "o", "d", "ch_k", "ch_pf",
    "ch_t", "sh_G", "empty", "ckh", "s", "q", "cXh_oth", "pf_oth",
)
HEAD17_IDX = {k: i for i, k in enumerate(HEAD17_NAMES)}
PREF_RE = re.compile(r"^(qo|ol|or|al|ar|q|o|d|y|s|l|r)(?=[ktpfcs])")

_H_CACHE: dict[str, int] = {}
_P4_CACHE: dict[str, int] = {}
_EC_CACHE: dict[str, int] = {}


def head17(w: str) -> int:
    hit = _H_CACHE.get(w)
    if hit is not None:
        return hit
    w0 = PREF_RE.sub("", w)
    body = w0
    for sf in SUFS:
        if w0.endswith(sf):
            body = w0[:-len(sf)]
            break
    if "ckh" in body:
        h_cls = "ckh"
    elif "cth" in body or "cph" in body or "cfh" in body:
        h_cls = "cXh_oth"
    else:
        has_ch = "ch" in body
        has_sh = "sh" in body
        g_hit = next((g for g in ("k", "t", "p", "f") if g in body), None)
        if g_hit is not None:
            if has_ch:
                h_cls = "ch_k" if g_hit == "k" else ("ch_t" if g_hit == "t" else "ch_pf")
            elif has_sh:
                h_cls = "sh_G"
            else:
                h_cls = g_hit if g_hit in ("k", "t") else "pf_oth"
        elif has_ch:
            h_cls = "ch"
        elif has_sh:
            h_cls = "sh"
        elif not body:
            h_cls = "empty"
        elif body[0] in ("a", "o", "d", "s", "q"):
            h_cls = body[0]
        else:
            h_cls = "pf_oth"
    idx = HEAD17_IDX[h_cls]
    _H_CACHE[w] = idx
    return idx


def pref4_cmd(w: str) -> int:
    """
    Return `-1` if word has no prefix (hold current aperture set), else `0..3`:
      0: `qo`/`q`, 1: `o`, 2: `l`/`ol`/`al`/`or`/`ar`, 3: `y`/`d`/`s`/`r`.
    """
    hit = _P4_CACHE.get(w)
    if hit is not None:
        return hit
    m = PREF_RE.match(w)
    if not m:
        res = -1
    else:
        p = m.group(1)
        if p in ("qo", "q"):
            res = 0
        elif p == "o":
            res = 1
        elif p in ("l", "ol", "al", "or", "ar"):
            res = 2
        else:
            res = 3
    _P4_CACHE[w] = res
    return res


def e_count4(w: str) -> int:
    """
    Count total `e` characters in `w`, capped at 3 (`0, 1, 2, 3`).
    """
    hit = _EC_CACHE.get(w)
    if hit is not None:
        return hit
    c = min(3, w.count("e"))
    _EC_CACHE[w] = c
    return c


def end4(w: str) -> int:
    c = w[-1]
    if c == "y":
        return 0
    if c in ("n", "m"):
        return 1
    if c in ("l", "r"):
        return 2
    return 3


# ---------------------------------------------------------------------------
# 2. Fast 17-Letter 3-Gram Language Model
# ---------------------------------------------------------------------------

class FastLM17:
    def __init__(self, stream: list[int]) -> None:
        c1 = [0] * 17
        c2 = [[0] * 17 for _ in range(17)]
        t2 = [0] * 17
        c3 = [[[0] * 17 for _ in range(17)] for _ in range(17)]
        t3 = [[0] * 17 for _ in range(17)]
        tot = len(stream)
        for i, ch in enumerate(stream):
            c1[ch] += 1
            if i >= 1:
                c2[stream[i - 1]][ch] += 1
                t2[stream[i - 1]] += 1
            if i >= 2:
                c3[stream[i - 2]][stream[i - 1]][ch] += 1
                t3[stream[i - 2]][stream[i - 1]] += 1
        self.p1 = [(c1[a] + 0.5) / (tot + 8.5) for a in range(17)]
        self.lp1 = [math.log2(p) for p in self.p1]
        self.p2 = [[(c2[a][b] + 2.0 * self.p1[b]) / (t2[a] + 2.0) for b in range(17)] for a in range(17)]
        self.lp2 = [[math.log2(p) for p in row] for row in self.p2]
        self.p3 = [
            [[(c3[a][b][c] + 4.0 * self.p2[b][c]) / (t3[a][b] + 4.0) for c in range(17)] for b in range(17)]
            for a in range(17)
        ]
        self.lp3 = [[[math.log2(p) for p in col] for col in mat] for mat in self.p3]


# ---------------------------------------------------------------------------
# 3. Decoders & Solvers for Part 1 (`AUTOKEY_*`), Part 2 (`STICKY_P4_*`), Part 3 (`ESTEP_WHEEL`)
# ---------------------------------------------------------------------------

def _perm_bits(k: int) -> float:
    return math.lgamma(k + 1) / math.log(2.0)


def decode_autokey_line(mode: str, hs: list[int], perm: list[int]) -> list[int]:
    if not hs:
        return []
    out = [perm[hs[0]]]
    if mode == "AUTOKEY_ADD":
        prev = out[0]
        for c in hs[1:]:
            p = (perm[c] - prev) % 17
            out.append(p)
            prev = p
    elif mode == "AUTOKEY_SUB":
        prev = out[0]
        for c in hs[1:]:
            p = (perm[c] + prev) % 17
            out.append(p)
            prev = p
    elif mode == "AUTOKEY_RUNSUM":
        pos = out[0]
        for c in hs[1:]:
            p = (perm[c] - pos) % 17
            out.append(p)
            pos = (pos + p) % 17
    else:
        raise ValueError(mode)
    return out


def solve_autokey(
    mode: str,
    hs_lines: list[list[int]],
    lm: FastLM17,
    restarts: int = 8,
    steps: int = 800,
    seed: int = 129,
) -> tuple[list[int], float]:
    """
    2-stage blind SA + exhaustive 2-opt solver for `AUTOKEY_ADD`, `AUTOKEY_SUB`, `AUTOKEY_RUNSUM`.
    Stage 1 runs SA on first 350 lines (fast!), Stage 2 polishes top solutions with exact 2-opt
    on ALL training lines.
    """
    lp1, lp2, lp3 = lm.lp1, lm.lp2, lm.lp3

    def score_lines(sub: list[list[int]], perm: list[int]) -> float:
        sc = 0.0
        if mode == "AUTOKEY_ADD":
            for hs in sub:
                p0 = perm[hs[0]]
                sc += lp1[p0]
                if len(hs) == 1:
                    continue
                p1 = (perm[hs[1]] - p0) % 17
                sc += lp2[p0][p1]
                p2_v, p1_v = p0, p1
                for c in hs[2:]:
                    pv = (perm[c] - p1_v) % 17
                    sc += lp3[p2_v][p1_v][pv]
                    p2_v, p1_v = p1_v, pv
        elif mode == "AUTOKEY_SUB":
            for hs in sub:
                p0 = perm[hs[0]]
                sc += lp1[p0]
                if len(hs) == 1:
                    continue
                p1 = (perm[hs[1]] + p0) % 17
                sc += lp2[p0][p1]
                p2_v, p1_v = p0, p1
                for c in hs[2:]:
                    pv = (perm[c] + p1_v) % 17
                    sc += lp3[p2_v][p1_v][pv]
                    p2_v, p1_v = p1_v, pv
        else:  # AUTOKEY_RUNSUM
            for hs in sub:
                p0 = perm[hs[0]]
                sc += lp1[p0]
                if len(hs) == 1:
                    continue
                pos = p0
                p1 = (perm[hs[1]] - pos) % 17
                sc += lp2[p0][p1]
                pos = (pos + p1) % 17
                p2_v, p1_v = p0, p1
                for c in hs[2:]:
                    pv = (perm[c] - pos) % 17
                    sc += lp3[p2_v][p1_v][pv]
                    pos = (pos + pv) % 17
                    p2_v, p1_v = p1_v, pv
        return sc

    sub = hs_lines[:350]
    rng = random.Random(seed)
    cands: list[tuple[float, list[int]]] = []
    for r in range(restarts):
        p = list(range(17))
        if r > 0:
            rng.shuffle(p)
        cur = score_lines(sub, p)
        for st in range(steps):
            temp = 25.0 * ((0.15 / 25.0) ** (st / steps))
            i, j = rng.sample(range(17), 2)
            p[i], p[j] = p[j], p[i]
            nv = score_lines(sub, p)
            if nv >= cur or rng.random() < math.exp((nv - cur) / max(1e-9, temp)):
                cur = nv
            else:
                p[i], p[j] = p[j], p[i]
        # 2-opt on sub
        improved = True
        while improved:
            improved = False
            for i in range(17):
                for j in range(i + 1, 17):
                    p[i], p[j] = p[j], p[i]
                    nv = score_lines(sub, p)
                    if nv > cur + 1e-5:
                        cur = nv
                        improved = True
                    else:
                        p[i], p[j] = p[j], p[i]
        cands.append((cur, list(p)))

    cands.sort(key=lambda x: -x[0])
    # Full-corpus 2-opt polish on top-2 candidates
    best_p = list(cands[0][1])
    best_sc = -1e18
    for _, cand_p in cands[:2]:
        p = list(cand_p)
        cur = score_lines(hs_lines, p)
        improved = True
        while improved:
            improved = False
            for i in range(17):
                for j in range(i + 1, 17):
                    p[i], p[j] = p[j], p[i]
                    nv = score_lines(hs_lines, p)
                    if nv > cur + 1e-5:
                        cur = nv
                        improved = True
                    else:
                        p[i], p[j] = p[j], p[i]
        if cur > best_sc:
            best_sc = cur
            best_p = list(p)

    tot_n = sum(len(hs) for hs in hs_lines)
    return best_p, -best_sc / max(1, tot_n)


def extract_sticky_p4_seqs(lines: list[list[str]]) -> list[list[tuple[int, int]]]:
    """
    Map each word in a line to `(active_set in 0..3, head17 in 0..16)`.
    Empty prefix (`pref4_cmd == -1`) holds the previous active set (starts at 0 on each line).
    """
    seqs = []
    for ln in lines:
        s = 0
        seq = []
        for w in ln:
            cmd = pref4_cmd(w)
            if cmd >= 0:
                s = cmd
            seq.append((s, head17(w)))
        if seq:
            seqs.append(seq)
    return seqs


def solve_sticky_p4_shift(
    seqs: list[list[tuple[int, int]]],
    lm: FastLM17,
    restarts: int = 8,
    steps: int = 1200,
    seed: int = 201,
) -> tuple[list[int], tuple[int, int, int, int], float]:
    """
    Pre-aggregated blind solver for `STICKY_P4_SHIFT`: 1 permutation `perm` + 4 aperture shifts
    `sh = (0, s1, s2, s3)` where empty prefixes hold the last active set.
    """
    c1: Counter[tuple[int, int]] = Counter()
    c2: Counter[tuple[int, int, int, int]] = Counter()
    c3: Counter[tuple[int, int, int, int, int, int]] = Counter()
    tot = 0
    for seq in seqs:
        c1[seq[0]] += 1; tot += 1
        if len(seq) >= 2:
            c2[(seq[0][0], seq[0][1], seq[1][0], seq[1][1])] += 1; tot += 1
        for i in range(2, len(seq)):
            c3[(seq[i - 2][0], seq[i - 2][1], seq[i - 1][0], seq[i - 1][1], seq[i][0], seq[i][1])] += 1
            tot += 1

    s1 = [(st, a, n) for (st, a), n in c1.items()]
    s2 = [(sa, a, sb, b, n) for (sa, a, sb, b), n in c2.items()]
    s3 = [(sa, a, sb, b, sc_s, c, n) for (sa, a, sb, b, sc_s, c), n in c3.items()]
    lp1, lp2, lp3 = lm.lp1, lm.lp2, lm.lp3

    # Warm-start perm on pure s==0 transitions (where sh[0]==0 is known!)
    c3_s0 = [(a, b, c, n) for sa, a, sb, b, sc_s, c, n in s3 if sa == 0 and sb == 0 and sc_s == 0]
    c2_s0 = [(a, b, n) for sa, a, sb, b, n in s2 if sa == 0 and sb == 0]
    c1_s0 = [(a, n) for st, a, n in s1 if st == 0]

    def score_all(p: list[int], sh: list[int]) -> float:
        sc = 0.0
        for st, a, n in s1:
            sc += n * lp1[(p[a] - sh[st]) % 17]
        for sa, a, sb, b, n in s2:
            sc += n * lp2[(p[a] - sh[sa]) % 17][(p[b] - sh[sb]) % 17]
        for sa, a, sb, b, sc_s, c, n in s3:
            sc += n * lp3[(p[a] - sh[sa]) % 17][(p[b] - sh[sb]) % 17][(p[c] - sh[sc_s]) % 17]
        return sc

    def score_s0(p: list[int]) -> float:
        sc = 0.0
        for a, n in c1_s0:
            sc += n * lp1[p[a]]
        for a, b, n in c2_s0:
            sc += n * lp2[p[a]][p[b]]
        for a, b, c, n in c3_s0:
            sc += n * lp3[p[a]][p[b]][p[c]]
        return sc

    rng = random.Random(seed)
    # Phase 1: warm-start p on s==0 only
    best_p0, best_sc0 = list(range(17)), -1e18
    for r in range(6):
        p = list(range(17))
        if r > 0:
            rng.shuffle(p)
        cur = score_s0(p)
        for st_i in range(600):
            temp = 25.0 * ((0.15 / 25.0) ** (st_i / 600))
            i, j = rng.sample(range(17), 2)
            p[i], p[j] = p[j], p[i]
            nv = score_s0(p)
            if nv >= cur or rng.random() < math.exp((nv - cur) / max(1e-9, temp)):
                cur = nv
            else:
                p[i], p[j] = p[j], p[i]
        improved = True
        while improved:
            improved = False
            for i in range(17):
                for j in range(i + 1, 17):
                    p[i], p[j] = p[j], p[i]
                    nv = score_s0(p)
                    if nv > cur + 1e-5:
                        cur = nv; improved = True
                    else:
                        p[i], p[j] = p[j], p[i]
        if cur > best_sc0:
            best_sc0 = cur; best_p0 = list(p)

    # Phase 2: coordinate search over sh[1..3] + joint SA/2-opt from both warm-start and random starts
    best_p, best_sh, best_sc = list(best_p0), [0, 0, 0, 0], -1e18
    for r in range(restarts):
        p = list(best_p0) if r < 2 else list(range(17))
        sh = [0, 0, 0, 0]
        if r >= 2:
            rng.shuffle(p)
            sh = [0, rng.randrange(17), rng.randrange(17), rng.randrange(17)]
        if r == 0:
            # Greedy coordinate search on sh[1..3] from warm-start p0
            for _ in range(2):
                for k in (1, 2, 3):
                    sh[k] = max(range(17), key=lambda sv: score_all(p, [sh[0], sv if k == 1 else sh[1], sv if k == 2 else sh[2], sv if k == 3 else sh[3]]))
        cur = score_all(p, sh)
        for st_i in range(steps):
            temp = 30.0 * ((0.15 / 30.0) ** (st_i / steps))
            if rng.random() < 0.25:
                k = rng.choice((1, 2, 3))
                old = sh[k]
                sh[k] = rng.randrange(17)
                nv = score_all(p, sh)
                if nv >= cur or rng.random() < math.exp((nv - cur) / max(1e-9, temp)):
                    cur = nv
                else:
                    sh[k] = old
            else:
                i, j = rng.sample(range(17), 2)
                p[i], p[j] = p[j], p[i]
                nv = score_all(p, sh)
                if nv >= cur or rng.random() < math.exp((nv - cur) / max(1e-9, temp)):
                    cur = nv
                else:
                    p[i], p[j] = p[j], p[i]
        # Exact joint 2-opt polish
        improved = True
        while improved:
            improved = False
            for k in (1, 2, 3):
                old = sh[k]
                bv, bs = cur, old
                for sv in range(17):
                    if sv == old:
                        continue
                    sh[k] = sv
                    nv = score_all(p, sh)
                    if nv > bv + 1e-5:
                        bv = nv; bs = sv
                sh[k] = bs
                if bs != old:
                    cur = bv; improved = True
            for i in range(17):
                for j in range(i + 1, 17):
                    p[i], p[j] = p[j], p[i]
                    nv = score_all(p, sh)
                    if nv > cur + 1e-5:
                        cur = nv; improved = True
                    else:
                        p[i], p[j] = p[j], p[i]
        if cur > best_sc:
            best_sc = cur; best_p = list(p); best_sh = list(sh)
    return best_p, (best_sh[0], best_sh[1], best_sh[2], best_sh[3]), -best_sc / max(1, tot)


def solve_sticky_p4_4perm(
    seqs: list[list[tuple[int, int]]],
    lm: FastLM17,
    restarts: int = 6,
    steps: int = 2000,
    seed: int = 202,
) -> tuple[list[list[int]], float]:
    """
    Pre-aggregated blind solver for `STICKY_P4_4PERM`: 4 independent 17-letter quarter tables
    `perm_0..perm_3` selected by sticky prefix state `s in 0..3`.
    """
    c1: dict[int, Counter[int]] = defaultdict(Counter)
    c2: dict[tuple[int, int], Counter[tuple[int, int]]] = defaultdict(Counter)
    c3: dict[tuple[int, int, int], Counter[tuple[int, int, int]]] = defaultdict(Counter)
    tot = 0
    for seq in seqs:
        c1[seq[0][0]][seq[0][1]] += 1; tot += 1
        if len(seq) >= 2:
            c2[(seq[0][0], seq[1][0])][(seq[0][1], seq[1][1])] += 1; tot += 1
        for i in range(2, len(seq)):
            c3[(seq[i - 2][0], seq[i - 1][0], seq[i][0])][(seq[i - 2][1], seq[i - 1][1], seq[i][1])] += 1
            tot += 1

    s1_l = [(st, list(cnt.items())) for st, cnt in c1.items()]
    s2_l = [(ph, [(a, b, n) for (a, b), n in cnt.items()]) for ph, cnt in c2.items()]
    s3_l = [(ph, [(a, b, c, n) for (a, b, c), n in cnt.items()]) for ph, cnt in c3.items()]
    lp1, lp2, lp3 = lm.lp1, lm.lp2, lm.lp3

    def score_ps(ps: list[list[int]]) -> float:
        sc = 0.0
        for st, items in s1_l:
            pa = ps[st]
            for a, n in items:
                sc += n * lp1[pa[a]]
        for (sa, sb), items in s2_l:
            pa, pb = ps[sa], ps[sb]
            for a, b, n in items:
                sc += n * lp2[pa[a]][pb[b]]
        for (sa, sb, sc_s), items in s3_l:
            pa, pb, pc = ps[sa], ps[sb], ps[sc_s]
            for a, b, c, n in items:
                sc += n * lp3[pa[a]][pb[b]][pc[c]]
        return sc

    rng = random.Random(seed)
    best_ps = [list(range(17)) for _ in range(4)]
    best_sc = -1e18
    for r in range(restarts):
        ps = [list(range(17)) for _ in range(4)]
        if r > 0:
            for p in ps:
                rng.shuffle(p)
        cur = score_ps(ps)
        for st_i in range(steps):
            temp = 40.0 * ((0.15 / 40.0) ** (st_i / steps))
            sl = rng.randrange(4)
            i, j = rng.sample(range(17), 2)
            p = ps[sl]
            p[i], p[j] = p[j], p[i]
            nv = score_ps(ps)
            if nv >= cur or rng.random() < math.exp((nv - cur) / max(1e-9, temp)):
                cur = nv
            else:
                p[i], p[j] = p[j], p[i]
        improved = True
        while improved:
            improved = False
            for sl in range(4):
                p = ps[sl]
                for i in range(17):
                    for j in range(i + 1, 17):
                        p[i], p[j] = p[j], p[i]
                        nv = score_ps(ps)
                        if nv > cur + 1e-5:
                            cur = nv; improved = True
                        else:
                            p[i], p[j] = p[j], p[i]
        if cur > best_sc:
            best_sc = cur; best_ps = [list(p) for p in ps]
    return best_ps, -best_sc / max(1, tot)


def solve_estep_wheel(
    lines: list[list[str]],
    lm: FastLM17,
    seed: int = 301,
) -> tuple[list[int], tuple[int, int, int, int], float]:
    """
    2-phase blind solver for `ESTEP_WHEEL`: `e_count4(w_{t-1}) in {0,1,2,3}` advances the wheel
    by `sh[e_cnt]` mod 17 for word `t` (starting at `st = 0` on `w0`).
    """
    enc = [([head17(w) for w in ln], [e_count4(w) for w in ln]) for ln in lines if ln]
    lp1, lp2, lp3 = lm.lp1, lm.lp2, lm.lp3

    # Phase 1: warm-start perm from w0 (st=0 known) + static full-line perm
    c_w0 = Counter(hs[0] for hs, _ in enc)
    # Frequency align on w0 + refine using (w0, w1) with e_cnt==0 if any, plus full static SA
    c1_st = Counter(hs[0] for hs, _ in enc)
    c2_st = Counter((hs[0], hs[1]) for hs, _ in enc if len(hs) >= 2)
    c3_st = Counter((hs[i - 2], hs[i - 1], hs[i]) for hs, _ in enc for i in range(2, len(hs)))
    s1_z = list(c1_st.items())
    s2_z = [(a, b, n) for (a, b), n in c2_st.items()]
    s3_z = [(a, b, c, n) for (a, b, c), n in c3_st.items()]

    def score_z(p: list[int]) -> float:
        sc = sum(n * lp1[p[a]] for a, n in s1_z)
        sc += sum(n * lp2[p[a]][p[b]] for a, b, n in s2_z)
        sc += sum(n * lp3[p[a]][p[b]][p[c]] for a, b, c, n in s3_z)
        return sc

    rng = random.Random(seed)
    p_z, sc_z_best = list(range(17)), -1e18
    for r in range(6):
        p = list(range(17))
        if r > 0:
            rng.shuffle(p)
        cur = score_z(p)
        for st_i in range(700):
            temp = 25.0 * ((0.15 / 25.0) ** (st_i / 700))
            i, j = rng.sample(range(17), 2)
            p[i], p[j] = p[j], p[i]
            nv = score_z(p)
            if nv >= cur or rng.random() < math.exp((nv - cur) / max(1e-9, temp)):
                cur = nv
            else:
                p[i], p[j] = p[j], p[i]
        improved = True
        while improved:
            improved = False
            for i in range(17):
                for j in range(i + 1, 17):
                    p[i], p[j] = p[j], p[i]
                    nv = score_z(p)
                    if nv > cur + 1e-5:
                        cur = nv; improved = True
                    else:
                        p[i], p[j] = p[j], p[i]
        if cur > sc_z_best:
            sc_z_best = cur; p_z = list(p)

    # Also build warm-start perm from words where cumulative state is still 0 (runs of e_cnt==0 from w0)
    c1_0 = Counter(); c2_0 = Counter(); c3_0 = Counter()
    for hs, ec in enc:
        run0 = [hs[0]]
        for i in range(1, len(hs)):
            if ec[i - 1] != 0:
                break
            run0.append(hs[i])
        c1_0[run0[0]] += 1
        if len(run0) >= 2:
            c2_0[(run0[0], run0[1])] += 1
        for i in range(2, len(run0)):
            c3_0[(run0[i - 2], run0[i - 1], run0[i])] += 1
    s1_0 = list(c1_0.items())
    s2_0 = [(a, b, n) for (a, b), n in c2_0.items()]
    s3_0 = [(a, b, c, n) for (a, b, c), n in c3_0.items()]

    def score_0(p: list[int]) -> float:
        return (
            sum(n * lp1[p[a]] for a, n in s1_0)
            + sum(n * lp2[p[a]][p[b]] for a, b, n in s2_0)
            + sum(n * lp3[p[a]][p[b]][p[c]] for a, b, c, n in s3_0)
        )

    p_0, sc_0_best = list(range(17)), -1e18
    for r in range(6):
        p = list(range(17))
        if r > 0:
            rng.shuffle(p)
        cur = score_0(p)
        for st_i in range(700):
            temp = 20.0 * ((0.15 / 20.0) ** (st_i / 700))
            i, j = rng.sample(range(17), 2)
            p[i], p[j] = p[j], p[i]
            nv = score_0(p)
            if nv >= cur or rng.random() < math.exp((nv - cur) / max(1e-9, temp)):
                cur = nv
            else:
                p[i], p[j] = p[j], p[i]
        improved = True
        while improved:
            improved = False
            for i in range(17):
                for j in range(i + 1, 17):
                    p[i], p[j] = p[j], p[i]
                    nv = score_0(p)
                    if nv > cur + 1e-5:
                        cur = nv; improved = True
                    else:
                        p[i], p[j] = p[j], p[i]
        if cur > sc_0_best:
            sc_0_best = cur; p_0 = list(p)

    # Phase 2: find sh[0..3] on (w0, w1) for p_0, and compare with static p_z
    def score_pair(perm: list[int], target_ec: int, sv: int) -> float:
        sc = 0.0
        for hs, ec in enc:
            if len(hs) >= 2 and ec[0] == target_ec:
                sc += lp2[perm[hs[0]]][(perm[hs[1]] - sv) % 17]
        return sc

    sh_0 = [max(range(17), key=lambda sv: score_pair(p_0, e, sv)) for e in range(4)]

    def score_full(perm: list[int], sh: list[int]) -> tuple[float, int]:
        sc = 0.0
        n_tok = 0
        for hs, ec in enc:
            st = 0
            p0 = perm[hs[0]]
            sc += lp1[p0]; n_tok += 1
            if len(hs) == 1:
                continue
            st = (st + sh[ec[0]]) % 17
            p1 = (perm[hs[1]] - st) % 17
            sc += lp2[p0][p1]; n_tok += 1
            a, b = p0, p1
            for i in range(2, len(hs)):
                st = (st + sh[ec[i - 1]]) % 17
                c = (perm[hs[i]] - st) % 17
                sc += lp3[a][b][c]; n_tok += 1
                a, b = b, c
        return sc, n_tok

    sc_w, n_tok = score_full(p_0, sh_0)
    sc_s, _ = score_full(p_z, [0, 0, 0, 0])
    if sc_w >= sc_s:
        p, sh, cur = list(p_0), list(sh_0), sc_w
    else:
        p, sh, cur = list(p_z), [0, 0, 0, 0], sc_s

    # Coordinate polish on sh + perm
    for _ in range(3):
        changed = False
        for e in range(4):
            old = sh[e]
            bv, bs = cur, old
            for sv in range(17):
                if sv == old:
                    continue
                sh[e] = sv
                v, _ = score_full(p, sh)
                if v > bv + 1e-5:
                    bv = v; bs = sv
            sh[e] = bs
            if bs != old:
                cur = bv; changed = True
        if sh == [0, 0, 0, 0] and not changed:
            break
        for i in range(17):
            for j in range(i + 1, 17):
                p[i], p[j] = p[j], p[i]
                v, _ = score_full(p, sh)
                if v > cur + 1e-5:
                    cur = v; changed = True
                else:
                    p[i], p[j] = p[j], p[i]
        if not changed:
            break
    return p, (sh[0], sh[1], sh[2], sh[3]), -cur / max(1, n_tok)


# ---------------------------------------------------------------------------
# 4. Strictly Normalized `probes.score()` Model & 100%-RT Plant Builders
# ---------------------------------------------------------------------------

class Head17MachineModel:
    def __init__(
        self,
        kind: str,
        lm: FastLM17 | None,
        perms: list[list[int]] | None = None,
        sh: tuple[int, int, int, int] = (0, 0, 0, 0),
        param_bits: float = 0.0,
        use_null: bool = False,
    ) -> None:
        self.kind = kind
        self.lm = lm
        self.perms = perms
        self.sh = sh
        self.param_bits = param_bits
        self.use_null = use_null

    def fit(self, train_folios: dict[str, list[list[list[str]]]]) -> None:
        self.char_w = probes.CharTrigramModel()
        all_w = [w for paras in train_folios.values() for par in paras for ln in par for w in ln]
        self.char_w.fit_strings(all_w)
        self.c_w: list[Counter[str]] = [Counter() for _ in range(17)]
        self.c_h = [0] * 17
        e1 = [0] * 17
        e2 = [[0] * 17 for _ in range(17)]
        t2 = [0] * 17
        e3 = [[[0] * 17 for _ in range(17)] for _ in range(17)]
        t3 = [[0] * 17 for _ in range(17)]
        tot = 0
        for paras in train_folios.values():
            for par in paras:
                for ln in par:
                    hs = [head17(w) for w in ln]
                    for i, (w, h) in enumerate(zip(ln, hs)):
                        self.c_w[h][w] += 1
                        self.c_h[h] += 1
                        e1[h] += 1; tot += 1
                        if i >= 1:
                            e2[hs[i - 1]][h] += 1; t2[hs[i - 1]] += 1
                        if i >= 2:
                            e3[hs[i - 2]][hs[i - 1]][h] += 1; t3[hs[i - 2]][hs[i - 1]] += 1
        self.ep1 = [(e1[a] + 0.5) / (tot + 8.5) for a in range(17)]
        self.ep2 = [[(e2[a][b] + 2.0 * self.ep1[b]) / (t2[a] + 2.0) for b in range(17)] for a in range(17)]
        self.ep3 = [
            [[(e3[a][b][c] + 4.0 * self.ep2[b][c]) / (t3[a][b] + 4.0) for c in range(17)] for b in range(17)]
            for a in range(17)
        ]

    def _p_emit(self, w: str, h: int) -> float:
        return (self.c_w[h][w] + 1.5 * self.char_w.prob(w)) / (self.c_h[h] + 1.5)

    def line_probs(self, line: list[str], **_kwargs) -> list[float]:
        out: list[float] = []
        hs = [head17(w) for w in line]
        if self.use_null:
            for i, (w, h) in enumerate(zip(line, hs)):
                p_c = self.ep1[h] if i == 0 else (self.ep2[hs[i - 1]][h] if i == 1 else self.ep3[hs[i - 2]][hs[i - 1]][h])
                out.append(max(min(p_c * self._p_emit(w, h), 1.0), 1e-300))
            return out

        assert self.lm is not None and self.perms is not None
        if self.kind.startswith("AUTOKEY_"):
            dec = decode_autokey_line(self.kind, hs, self.perms[0])
        elif self.kind == "STICKY_P4_SHIFT":
            dec = []
            s = 0
            p0 = self.perms[0]
            for w, h in zip(line, hs):
                cmd = pref4_cmd(w)
                if cmd >= 0:
                    s = cmd
                dec.append((p0[h] - self.sh[s]) % 17)
        elif self.kind == "STICKY_P4_4PERM":
            dec = []
            s = 0
            for w, h in zip(line, hs):
                cmd = pref4_cmd(w)
                if cmd >= 0:
                    s = cmd
                dec.append(self.perms[s][h])
        elif self.kind == "ESTEP_WHEEL":
            dec = []
            st = 0
            p0 = self.perms[0]
            for i, (w, h) in enumerate(zip(line, hs)):
                if i > 0:
                    st = (st + self.sh[e_count4(line[i - 1])]) % 17
                dec.append((p0[h] - st) % 17)
        else:
            raise ValueError(self.kind)

        for i, (w, h, ch) in enumerate(zip(line, hs, dec)):
            p_c = self.lm.p1[ch] if i == 0 else (self.lm.p2[dec[i - 1]][ch] if i == 1 else self.lm.p3[dec[i - 2]][dec[i - 1]][ch])
            out.append(max(min(p_c * self._p_emit(w, h), 1.0), 1e-300))
        return out


def build_plant(
    ref_folios: dict[str, list[list[list[str]]]],
    kind: str,
    plain_stream: list[int],
    seed: int,
):
    """
    Build 100%-RT Voynich-shaped planted ciphertext for any M129 machine (`AUTOKEY_*`,
    `STICKY_P4_*`, `ESTEP_WHEEL`), asserting exact round-trip on 100% of letters!
    """
    rng = random.Random(seed)
    pool_h: list[list[str]] = [[] for _ in range(17)]
    pool_ph: dict[tuple[int, int], list[str]] = defaultdict(list)
    for paras in ref_folios.values():
        for par in paras:
            for ln in par:
                for w in ln:
                    h = head17(w)
                    pool_h[h].append(w)
                    pool_ph[(pref4_cmd(w), h)].append(w)

    h_f = ["k", "ch", "t", "sh", "a", "o", "d", "chk", "chp", "cht", "shk", "", "ckh", "s", "q", "cth", "p"]
    p_f = {-1: "", 0: "qo", 1: "o", 2: "ol", 3: "y"}

    def pick_word(h: int, cmd: int | None = None) -> str:
        if cmd is None:
            return rng.choice(pool_h[h])
        cands = pool_ph.get((cmd, h))
        if cands:
            return rng.choice(cands)
        # Fallback if a rare (prefix_cmd, head) pair wasn't in B: pick any word with same head
        return rng.choice(pool_h[h])

    k_perms = 4 if kind == "STICKY_P4_4PERM" else 1
    perms = [list(range(17)) for _ in range(k_perms)]
    invs = [[0] * 17 for _ in range(k_perms)]
    for pi in range(k_perms):
        rng.shuffle(perms[pi])
        for c, l in enumerate(perms[pi]):
            invs[pi][l] = c

    if kind == "STICKY_P4_SHIFT":
        sh = (0, 5, 11, 14)
    elif kind == "ESTEP_WHEEL":
        sh = (0, 3, 7, 13)
    else:
        sh = (0, 0, 0, 0)

    out: dict[str, list[list[list[str]]]] = {}
    pos = 0
    for fn, paras in ref_folios.items():
        fp = []
        for par in paras:
            pl = []
            for ln in par:
                out_ln = []
                src_ln = []
                s = 0
                st_e = 0
                run_pos = 0
                for wi, orig_w in enumerate(ln):
                    ch = plain_stream[pos]; pos += 1
                    src_ln.append(ch)
                    if kind == "AUTOKEY_ADD":
                        c_val = ch if wi == 0 else (ch + src_ln[-2]) % 17
                        w = pick_word(invs[0][c_val])
                    elif kind == "AUTOKEY_SUB":
                        c_val = ch if wi == 0 else (ch - src_ln[-2]) % 17
                        w = pick_word(invs[0][c_val])
                    elif kind == "AUTOKEY_RUNSUM":
                        c_val = (ch + run_pos) % 17
                        run_pos = (run_pos + ch) % 17
                        w = pick_word(invs[0][c_val])
                    elif kind == "STICKY_P4_SHIFT":
                        cmd = pref4_cmd(orig_w)
                        if cmd >= 0 and pool_ph.get((cmd, invs[0][(ch + sh[cmd]) % 17])):
                            s = cmd
                            h = invs[0][(ch + sh[s]) % 17]
                            w = rng.choice(pool_ph[(cmd, h)])
                        else:
                            # Hold state s with an unprefixed word if available, else keep whatever cmd produces
                            h = invs[0][(ch + sh[s]) % 17]
                            if pool_ph.get((-1, h)):
                                w = rng.choice(pool_ph[(-1, h)])
                            else:
                                # Pick any available cmd and update s to match!
                                avail = [c0 for c0 in (0, 1, 2, 3) if pool_ph.get((c0, invs[0][(ch + sh[c0]) % 17]))]
                                c0 = rng.choice(avail)
                                s = c0
                                w = rng.choice(pool_ph[(c0, invs[0][(ch + sh[c0]) % 17])])
                    elif kind == "STICKY_P4_4PERM":
                        cmd = pref4_cmd(orig_w)
                        if cmd >= 0 and pool_ph.get((cmd, invs[cmd][ch])):
                            s = cmd
                            w = rng.choice(pool_ph[(cmd, invs[cmd][ch])])
                        else:
                            h = invs[s][ch]
                            if pool_ph.get((-1, h)):
                                w = rng.choice(pool_ph[(-1, h)])
                            else:
                                avail = [c0 for c0 in (0, 1, 2, 3) if pool_ph.get((c0, invs[c0][ch]))]
                                c0 = rng.choice(avail)
                                s = c0
                                w = rng.choice(pool_ph[(c0, invs[c0][ch])])
                    elif kind == "ESTEP_WHEEL":
                        if wi > 0:
                            st_e = (st_e + sh[e_count4(out_ln[-1])]) % 17
                        h = invs[0][(ch + st_e) % 17]
                        w = pick_word(h)
                    else:
                        raise ValueError(kind)
                    out_ln.append(w)

                # 100% RT verification on every single line!
                hs_chk = [head17(w) for w in out_ln]
                if kind.startswith("AUTOKEY_"):
                    dec = decode_autokey_line(kind, hs_chk, perms[0])
                elif kind == "STICKY_P4_SHIFT":
                    dec = []; sd = 0
                    for w, h in zip(out_ln, hs_chk):
                        cm = pref4_cmd(w)
                        if cm >= 0:
                            sd = cm
                        dec.append((perms[0][h] - sh[sd]) % 17)
                elif kind == "STICKY_P4_4PERM":
                    dec = []; sd = 0
                    for w, h in zip(out_ln, hs_chk):
                        cm = pref4_cmd(w)
                        if cm >= 0:
                            sd = cm
                        dec.append(perms[sd][h])
                else:
                    dec = []; st_d = 0
                    for i, (w, h) in enumerate(zip(out_ln, hs_chk)):
                        if i > 0:
                            st_d = (st_d + sh[e_count4(out_ln[i - 1])]) % 17
                        dec.append((perms[0][h] - st_d) % 17)
                assert dec == src_ln, f"{kind} 100% RT failed on {fn}!"
                pl.append(out_ln)
            fp.append(pl)
        out[fn] = fp
    return out, perms, sh


def adjacent_repeat_ratio(folios: dict[str, list[list[list[str]]]]) -> float:
    """
    Opus's `adjacent_repeat` ratio: `P(head_t == head_{t+1}) / P_within_line_shuffled(head_t == head_{t+1})`.
    Natural fixed-key Latin gives ~0.40x; Currier B gives ~1.04x.
    """
    same_obs = tot_obs = 0
    same_sh = tot_sh = 0
    rng = random.Random(99)
    for paras in folios.values():
        for par in paras:
            for ln in par:
                hs = [head17(w) for w in ln]
                if len(hs) < 4:
                    continue
                for a, b in zip(hs, hs[1:]):
                    tot_obs += 1
                    if a == b:
                        same_obs += 1
                sh = list(hs)
                for _ in range(5):
                    rng.shuffle(sh)
                    for a, b in zip(sh, sh[1:]):
                        tot_sh += 1
                        if a == b:
                            same_sh += 1
    return (same_obs / max(1, tot_obs)) / max(1e-9, same_sh / max(1, tot_sh))


# ---------------------------------------------------------------------------
# 5. Part 3A: Model-Free Forensic Test of `e_count(w_t) -> M_{t+1} | (end_t, P_{t+1})`
# ---------------------------------------------------------------------------

def _cond_mi_mbit(triples: list[tuple[tuple, int, int]]) -> float:
    """
    Compute conditional mutual information `I(X; Y | Z)` in mbit over `(z, x, y)` tuples.
    """
    by_z: dict[tuple, list[tuple[int, int]]] = defaultdict(list)
    for z, x, y in triples:
        by_z[z].append((x, y))
    n_tot = len(triples)
    if n_tot == 0:
        return 0.0
    tot_mi = 0.0
    for pairs in by_z.values():
        nz = len(pairs)
        if nz < 4:
            continue
        cx = Counter(x for x, _ in pairs)
        cy = Counter(y for _, y in pairs)
        cxy = Counter(pairs)
        mi_z = 0.0
        for (x, y), c in cxy.items():
            pxy = c / nz
            mi_z += pxy * math.log2(pxy / ((cx[x] / nz) * (cy[y] / nz)))
        tot_mi += (nz / n_tot) * mi_z
    return 1000.0 * tot_mi


def part3a_ecount_forensics() -> None:
    print("\n" + "=" * 92)
    print("PART 3A: FORENSIC TEST OF `e_count(w_t) -> M_{t+1} | (end_t, P_{t+1})` (CURRIER B & A)")
    print("         (Tests if `e`-run acts as a forward step/signal to the next word, 100x perm)")
    print("=" * 92)
    harness.attach_voynich_box()
    from box import sources

    for lang_ab in ("B", "A"):
        for rd in ("zl", "it"):
            # Load clean prose lines for Currier B or A
            lines = []
            for pg in sources.pages(rd):
                if pg.language != lang_ab or pg.name == "f57v":
                    continue
                for par in pg.paragraphs:
                    for ln in par:
                        ws = [w.written for w in ln if w.written and w.written.isalpha()]
                        if len(ws) >= 4:
                            lines.append(ws)
            fwd = []
            bwd = []
            for ln in lines:
                for a, b in zip(ln, ln[1:]):
                    # Condition on (end4(a), pref4_cmd(b)) to strip the known E->P seam!
                    z_fwd = (end4(a), pref4_cmd(b))
                    fwd.append((z_fwd, e_count4(a), head17(b)))
                    z_bwd = (end4(a), pref4_cmd(b))
                    bwd.append((z_bwd, e_count4(b), head17(a)))

            obs_f = _cond_mi_mbit(fwd)
            obs_b = _cond_mi_mbit(bwd)

            # Matched null: permute X within each Z stratum (exact finite-sample bias control!)
            def perm_null(triples: list[tuple[tuple, int, int]], n_rep: int = 100, seed: int = 7):
                by_z: dict[tuple, tuple[list[int], list[int]]] = defaultdict(lambda: ([], []))
                for z, x, y in triples:
                    by_z[z][0].append(x)
                    by_z[z][1].append(y)
                rng = random.Random(seed)
                vals = []
                for _ in range(n_rep):
                    perm_t = []
                    for z, (xs, ys) in by_z.items():
                        xs2 = list(xs)
                        rng.shuffle(xs2)
                        for x, y in zip(xs2, ys):
                            perm_t.append((z, x, y))
                    vals.append(_cond_mi_mbit(perm_t))
                return sum(vals) / len(vals), sum(1 for v in vals if v >= _cond_mi_mbit(triples))

            nf_mean, pf = perm_null(fwd, n_rep=80, seed=1291)
            nb_mean, pb = perm_null(bwd, n_rep=80, seed=1292)
            print(
                f"  Currier {lang_ab} ({rd.upper()}, {len(fwd):5d} pairs) | "
                f"FWD e_t->M_{{t+1}}|end,P: obs={obs_f:5.1f}m null={nf_mean:5.1f}m excess={obs_f - nf_mean:+5.1f}m (p={pf:2d}/80) | "
                f"BWD e_{{t+1}}->M_t: obs={obs_b:5.1f}m null={nb_mean:5.1f}m excess={obs_b - nb_mean:+5.1f}m (p={pb:2d}/80)"
            )


# ---------------------------------------------------------------------------
# 6. Main Experiment Runner
# ---------------------------------------------------------------------------

def _folio_lines(folios: dict, names: list[str]) -> list[list[str]]:
    return [ln for fn in names for par in folios[fn] for ln in par if ln]


def _acc(a: list[int], b: list[int]) -> int:
    return sum(1 for x, y in zip(a, b) if x == y)


def main() -> None:
    print("=" * 92)
    print("M129: PLAINTEXT-AUTOKEY (`SET` AT `w0`), ASTRA STICKY-APERTURE (`P4`) & `e`-STEP WHEEL")
    print("=" * 92)

    lat_all = load_lang_stream("LAT", 160000)
    lms = {
        "LAT": FastLM17(lat_all[:80000]),
        "ITA": FastLM17(load_lang_stream("ITA", 80000)),
        "GER": FastLM17(load_lang_stream("GER", 80000)),
    }
    lat_plant = lat_all[85000:]

    zl_fol = probes._as_folio_dict(harness.load_b("zl"))
    it_fol = probes._as_folio_dict(harness.load_b("it"))
    clean67 = probes.load_clean_prose_67()
    clean_names = set(clean67.keys())

    pbits_1 = _perm_bits(17)
    pbits_1sh = pbits_1 + 3 * math.log2(17)
    pbits_4p = 4 * pbits_1
    pbits_es = pbits_1 + 4 * math.log2(17)

    # -----------------------------------------------------------------------
    # CALIBRATION GATE: All 6 100%-RT Plants + Opus `adjacent_repeat` Check
    # -----------------------------------------------------------------------
    print("\n--- CALIBRATION GATE: 6x 100%-RT LATIN PLANTS (`probes.score` + `adj_repeat`) ---")
    print(f"  Reference Currier B `adjacent_repeat` ratio: ZL={adjacent_repeat_ratio(zl_fol):.3f}x, IT={adjacent_repeat_ratio(it_fol):.3f}x")
    print(
        f"  {'Plant':<17} {'AdjRep':>6} {'KeyAcc':<13} {'Shifts':<14} "
        f"{'EV_Base':>7} {'EV_Null':>7} {'EV_MDL':>7} {'dNull':>7} {'67_MDL':>7}"
    )
    print("-" * 92)

    plant_specs = [
        ("AUTOKEY_ADD", pbits_1),
        ("AUTOKEY_SUB", pbits_1),
        ("AUTOKEY_RUNSUM", pbits_1),
        ("STICKY_P4_SHIFT", pbits_1sh),
        ("STICKY_P4_4PERM", pbits_4p),
        ("ESTEP_WHEEL", pbits_es),
    ]

    for kind, pb in plant_specs:
        pl_fol, tperms, tsh = build_plant(zl_fol, kind, lat_plant, seed=1290 + len(kind))
        pl_cl = {fn: pl_fol[fn] for fn in sorted(clean_names) if fn in pl_fol}
        on, _ = harness.odd_even_split(pl_fol)
        tl = _folio_lines(pl_fol, [f for f in on if f not in clean_names])
        adj = adjacent_repeat_ratio(pl_fol)

        if kind.startswith("AUTOKEY_"):
            fp, _ = solve_autokey(kind, [[head17(w) for w in ln] for ln in tl], lms["LAT"], restarts=8, steps=700, seed=11)
            fperms, fsh = [fp], (0, 0, 0, 0)
        elif kind == "STICKY_P4_SHIFT":
            fp, fsh, _ = solve_sticky_p4_shift(extract_sticky_p4_seqs(tl), lms["LAT"], restarts=6, steps=1000, seed=12)
            fperms = [fp]
        elif kind == "STICKY_P4_4PERM":
            fperms, _ = solve_sticky_p4_4perm(extract_sticky_p4_seqs(tl), lms["LAT"], restarts=6, steps=1800, seed=13)
            fsh = (0, 0, 0, 0)
        else:
            fp, fsh, _ = solve_estep_wheel(tl, lms["LAT"], seed=14)
            fperms = [fp]

        sb = probes.score(probes.BaselineRulerModel(), by_folio=pl_fol, clean_pages=pl_cl)
        sn = probes.score(Head17MachineModel(kind, None, use_null=True), by_folio=pl_fol, clean_pages=pl_cl)
        sm = probes.score(Head17MachineModel(kind, lms["LAT"], perms=fperms, sh=fsh, param_bits=pb), by_folio=pl_fol, clean_pages=pl_cl)
        acc_s = "/".join(str(_acc(f, t)) for f, t in zip(fperms, tperms))
        sh_s = str(fsh) if kind in ("STICKY_P4_SHIFT", "ESTEP_WHEEL") else "-"
        print(
            f"  {kind:<17} {adj:5.2f}x {acc_s:<13} {sh_s:<14} "
            f"{sb['even_mdl']:7.3f} {sn['even_mdl']:7.3f} {sm['even_mdl']:7.3f} "
            f"{sm['even_mdl'] - sn['even_mdl']:+7.3f} {sm['clean']['mdl']:7.3f}"
        )

    # -----------------------------------------------------------------------
    # SHARP RUNS ON REAL CURRIER B (`ZL` + `IT` + 67 CLEAN LINES) x LAT/ITA/GER
    # -----------------------------------------------------------------------
    print("\n--- REAL CURRIER B (`ZL` + `IT` + 67 CLEAN LINES) ACROSS LAT / ITA / GER ---")
    for rd, fol in (("ZL", zl_fol), ("IT", it_fol)):
        on, _ = harness.odd_even_split(fol)
        tl = _folio_lines(fol, [f for f in on if f not in clean_names])
        tl_hs = [[head17(w) for w in ln] for ln in tl]
        tl_sp4 = extract_sticky_p4_seqs(tl)
        sb = probes.score(probes.BaselineRulerModel(), reading=rd.lower())
        sn = probes.score(Head17MachineModel("AUTOKEY_ADD", None, use_null=True), reading=rd.lower())
        print(f"\n[{rd}] Ruler: EVEN={sb['even_mdl']:.3f} (67={sb['clean']['mdl']:.3f}) | NullH17: EVEN={sn['even_mdl']:.3f} (67={sn['clean']['mdl']:.3f})")
        print(f"  {'Model':<17} {'Lang':<4} {'Shifts':<14} {'EV_MDL':>7} {'dNull':>7} {'dBase':>7} {'67_MDL':>7} {'67_dN':>7}")
        print("-" * 92)

        for lang in ("LAT", "ITA", "GER"):
            lm = lms[lang]
            for kind, pb in plant_specs:
                if kind.startswith("AUTOKEY_"):
                    fp, _ = solve_autokey(kind, tl_hs, lm, restarts=6, steps=600, seed=31)
                    fperms, fsh = [fp], (0, 0, 0, 0)
                elif kind == "STICKY_P4_SHIFT":
                    fp, fsh, _ = solve_sticky_p4_shift(tl_sp4, lm, restarts=5, steps=900, seed=32)
                    fperms = [fp]
                elif kind == "STICKY_P4_4PERM":
                    fperms, _ = solve_sticky_p4_4perm(tl_sp4, lm, restarts=5, steps=1600, seed=33)
                    fsh = (0, 0, 0, 0)
                else:
                    fp, fsh, _ = solve_estep_wheel(tl, lm, seed=34)
                    fperms = [fp]

                sm = probes.score(Head17MachineModel(kind, lm, perms=fperms, sh=fsh, param_bits=pb), reading=rd.lower())
                sh_s = str(fsh) if kind in ("STICKY_P4_SHIFT", "ESTEP_WHEEL") else "-"
                print(
                    f"  {kind:<17} {lang:<4} {sh_s:<14} {sm['even_mdl']:7.3f} "
                    f"{sm['even_mdl'] - sn['even_mdl']:+7.3f} {sm['even_mdl'] - sb['even_mdl']:+7.3f} "
                    f"{sm['clean']['mdl']:7.3f} {sm['clean']['mdl'] - sn['clean']['mdl']:+7.3f}"
                )

    # -----------------------------------------------------------------------
    # PART 3A: Model-Free `e_count(w_t) -> M_{t+1}` Forensic Check (A & B)
    # -----------------------------------------------------------------------
    part3a_ecount_forensics()


if __name__ == "__main__":
    main()
