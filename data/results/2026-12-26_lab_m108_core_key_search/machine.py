#!/usr/bin/env python3
"""
M108: Blind Deciphering Key Search Under `probes.score` Over Natural 17-Class Core Taxonomy
(`CORE17`, 100% Currier B Coverage) — Direct, Differential Ring, Seam-Switched, and
Within-Line Accumulating FSM (`M_AUTOSHIFT`, repairing M93 `SC2B_10FSM_17` to line-reset!).

Four 100%-RT small-key (48.3 - 60.6 bits) deciphering machines:
  1. `M_DIRECT`      : `letter_t = perm[core17(w_t)]`
  2. `M_DIFF_RING`   : `letter_t = (perm[core17(w_t)] - perm[core17(w_{t-1})]) mod 17` (line reset)
  3. `M_SEAM_SWITCH` : `letter_t = (perm[core17(w_t)] - shift[end4(w_{t-1})]) mod 17` (4-quarter seam)
  4. `M_AUTOSHIFT`   : `s_t = (s_{t-1} + step[end4(w_{t-1})]) mod 17` (line reset),
                       `letter_t = (perm[core17(w_t)] - s_t) mod 17` (within-line FSM!)

Protocol:
  - Train a 17-letter 15th-century Latin 3-gram LM on the first 45,000 chars of `data/period/`.
  - First, plant 4 real 100%-RT open-vocabulary Currier-B-shaped Latin ciphertexts using the
    disjoint second 45,000 Latin chars, and verify that our BLIND solver (given ONLY `ODD`
    ciphertext, NO secret key!) recovers a key that decisively beats `BaselineRulerModel` on
    `probes.score` (`EVEN` AND 67 clean lines).
  - Second, run the EXACT SAME blind solver on real Currier B (`ZL` and `IT`, training keys
    strictly on `ODD` minus `f66r/f85r1`) and score blindly via `probes.score` on `EVEN` and
    the 67 clean prose lines `f66r` + `f85r1`. Also try Italian-like / shuffled-Latin control!
"""

from __future__ import annotations

import math
import os
import random
import sys
from collections import Counter, defaultdict

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "2026-12-24_astrolab_lab"))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import harness
import probes

LATIN_ALPHA = "abcdefghilmnoprst"  # 17 folded labels for readable inspection (0..16)
# Mapping matches probes.FOLD17_MAP:
# 0:a 1:b 2:c 3:d 4:e 5:f 6:g 7:i 8:l 9:m 10:n 11:o 12:p 13:r 14:s 15:t 16:u
FOLD17_LETTERS = "abcdefgilmnoprstu"


# ---------------------------------------------------------------------------
# 1. Fixed Physical 17-Class Core Taxonomy (`CORE17`, 100% B Coverage)
# ---------------------------------------------------------------------------

CORE17_NAMES = (
    "bare_a", "ch", "k_a", "bare_oth", "k_ee", "sh", "k", "t_a", "ch_k",
    "t", "ch_t", "bare_oe", "ch_pf", "t_ee", "cXh", "ch_ee", "sh_G_ee",
)
CORE17_IDX = {name: i for i, name in enumerate(CORE17_NAMES)}
_CORE_CACHE: dict[str, int] = {}


def core17(w: str) -> int:
    hit = _CORE_CACHE.get(w)
    if hit is not None:
        return hit
    _, m, _ = probes.pme_split(w)
    if "cth" in m or "ckh" in m or "cph" in m or "cfh" in m:
        cls = "cXh"
    else:
        has_ch = "ch" in m
        has_sh = "sh" in m
        found = None
        for g in ("k", "t", "p", "f"):
            if g in m:
                found = g
                break
        if found is not None:
            if has_ch:
                cls = "ch_k" if found == "k" else ("ch_t" if found == "t" else "ch_pf")
            elif has_sh:
                cls = "sh_G_ee"
            elif found in ("p", "f"):
                cls = "sh_G_ee"
            else:
                cls = found + ("_ee" if "ee" in m else ("_a" if "a" in m else ""))
        elif has_ch:
            cls = "ch_ee" if "ee" in m else "ch"
        elif has_sh:
            cls = "sh_G_ee" if "ee" in m else "sh"
        elif "a" in m:
            cls = "bare_a"
        elif "o" in m or "e" in m:
            cls = "bare_oe"
        else:
            cls = "bare_oth"
    idx = CORE17_IDX[cls]
    _CORE_CACHE[w] = idx
    return idx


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
# 2. Fast 17-Letter Latin 3-Gram Language Model
# ---------------------------------------------------------------------------

class FastLatinLM:
    """Precomputed dense 17x17x17 log2-probability table for ultra-fast key search."""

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
                p1 = stream[i - 1]
                c2[p1][ch] += 1
                t2[p1] += 1
            if i >= 2:
                p2, p1 = stream[i - 2], stream[i - 1]
                c3[p2][p1][ch] += 1
                t3[p2][p1] += 1

        self.p1 = [(c1[a] + 0.5) / (tot + 8.5) for a in range(17)]
        self.lp1 = [math.log2(p) for p in self.p1]
        self.p2 = [[(c2[a][b] + 2.0 * self.p1[b]) / (t2[a] + 2.0) for b in range(17)] for a in range(17)]
        self.lp2 = [[math.log2(p) for p in row] for row in self.p2]
        self.p3 = [
            [
                [(c3[a][b][c] + 4.0 * self.p2[b][c]) / (t3[a][b] + 4.0) for c in range(17)]
                for b in range(17)
            ]
            for a in range(17)
        ]
        self.lp3 = [[[math.log2(p) for p in col] for col in mat] for mat in self.p3]


# ---------------------------------------------------------------------------
# 3. Four 100%-RT Deciphering Machines (Encode, Decode, Score, Blind Solver)
# ---------------------------------------------------------------------------

def decode_seq(
    mode: str,
    cores: list[int],
    ends: list[int],
    perm: list[int],
    shifts: tuple[int, int, int, int],
) -> list[int]:
    """Decode one line of `(core17, end4)` tokens into 17-letter plaintext indices."""
    out: list[int] = []
    if mode == "M_DIRECT":
        for c in cores:
            out.append(perm[c])
    elif mode == "M_DIFF_RING":
        prev = 0
        for i, c in enumerate(cores):
            v = perm[c]
            out.append(v if i == 0 else (v - prev) % 17)
            prev = v
    elif mode == "M_SEAM_SWITCH":
        for i, c in enumerate(cores):
            sh = 0 if i == 0 else shifts[ends[i - 1]]
            out.append((perm[c] - sh) % 17)
    elif mode == "M_AUTOSHIFT":
        st = 0
        for i, c in enumerate(cores):
            if i > 0:
                st = (st + shifts[ends[i - 1]]) % 17
            out.append((perm[c] - st) % 17)
    else:
        raise ValueError(mode)
    return out


def encode_cores(
    mode: str,
    letters: list[int],
    inv_perm: list[int],
    shifts: tuple[int, int, int, int],
    pick_word,
) -> list[str]:
    """Encode one line of 17-letter plaintext into real Currier B words with 100% RT."""
    words: list[str] = []
    prev_val = 0
    st = 0
    for i, lt in enumerate(letters):
        if mode == "M_DIRECT":
            val = lt
        elif mode == "M_DIFF_RING":
            val = lt if i == 0 else (prev_val + lt) % 17
            prev_val = val
        elif mode == "M_SEAM_SWITCH":
            sh = 0 if i == 0 else shifts[end4(words[-1])]
            val = (lt + sh) % 17
        elif mode == "M_AUTOSHIFT":
            if i > 0:
                st = (st + shifts[end4(words[-1])]) % 17
            val = (lt + st) % 17
        else:
            raise ValueError(mode)
        c_idx = inv_perm[val]
        prev_w = words[-1] if words else None
        words.append(pick_word(c_idx, prev_w))
    return words


def build_planted_corpus(
    mode: str,
    real_folios: dict[str, list[list[list[str]]]],
    clean_67: dict[str, list[list[list[str]]]],
    latin_stream: list[int],
    seed: int,
) -> tuple[dict, dict, list[int], tuple[int, int, int, int]]:
    """
    Build a 100%-RT open-vocabulary B-shaped ciphertext carrying real 15th-c Latin!
    Words for each required `core17` class are sampled with real Currier B Zipf + seam
    prefix preferences (`E_{t-1} -> P_t`) so the ciphertext looks maximally B-like!
    """
    rng = random.Random(seed)
    by_core_e: dict[tuple[int, int], Counter] = defaultdict(Counter)
    by_core: dict[int, Counter] = defaultdict(Counter)
    for paras in real_folios.values():
        for par in paras:
            for ln in par:
                for i, w in enumerate(ln):
                    c = core17(w)
                    by_core[c][w] += 1
                    if i > 0:
                        by_core_e[(c, end4(ln[i - 1]))][w] += 1

    core_pool = {c: (list(cnt.keys()), list(cnt.values())) for c, cnt in by_core.items()}
    core_e_pool = {k: (list(cnt.keys()), list(cnt.values())) for k, cnt in by_core_e.items()}

    def pick_word(c_idx: int, prev_w: str | None) -> str:
        if prev_w is not None:
            pool = core_e_pool.get((c_idx, end4(prev_w)))
            if pool is not None:
                return rng.choices(pool[0], weights=pool[1], k=1)[0]
        ws, wts = core_pool[c_idx]
        return rng.choices(ws, weights=wts, k=1)[0]

    perm = list(range(17))
    rng.shuffle(perm)
    inv_perm = [0] * 17
    for c_idx, val in enumerate(perm):
        inv_perm[val] = c_idx

    if mode in ("M_SEAM_SWITCH", "M_AUTOSHIFT"):
        shifts = (0, rng.randrange(1, 17), rng.randrange(1, 17), rng.randrange(1, 17))
    else:
        shifts = (0, 0, 0, 0)

    ptr = 0

    def fill(struct: dict[str, list[list[list[str]]]]) -> dict[str, list[list[list[str]]]]:
        nonlocal ptr
        res = {}
        for fn in sorted(struct.keys()):
            fp = []
            for par in struct[fn]:
                pl = []
                for ln in par:
                    n = len(ln)
                    lts = latin_stream[ptr : ptr + n]
                    ptr += n
                    enc = encode_cores(mode, lts, inv_perm, shifts, pick_word)
                    dec = decode_seq(mode, [core17(w) for w in enc], [end4(w) for w in enc], perm, shifts)
                    assert dec == lts, f"100% RT FAILED on {mode}"
                    pl.append(enc)
                fp.append(pl)
            res[fn] = fp
        return res

    return fill(real_folios), fill(clean_67), perm, shifts


def fast_score_lines(
    mode: str,
    encoded_lines: list[tuple[list[int], list[int]]],
    perm: list[int],
    shifts: tuple[int, int, int, int],
    lm: FastLatinLM,
) -> float:
    """Total Latin 3-gram log2-likelihood (higher = better) over pre-extracted lines."""
    lp1, lp2, lp3 = lm.lp1, lm.lp2, lm.lp3
    tot = 0.0
    if mode == "M_DIRECT":
        for cores, _ in encoded_lines:
            n = len(cores)
            if n == 0:
                continue
            l0 = perm[cores[0]]
            tot += lp1[l0]
            if n >= 2:
                l1 = perm[cores[1]]
                tot += lp2[l0][l1]
                p2, p1 = l0, l1
                for i in range(2, n):
                    li = perm[cores[i]]
                    tot += lp3[p2][p1][li]
                    p2, p1 = p1, li
    elif mode == "M_DIFF_RING":
        for cores, _ in encoded_lines:
            n = len(cores)
            if n == 0:
                continue
            v0 = perm[cores[0]]
            tot += lp1[v0]
            if n >= 2:
                v1 = perm[cores[1]]
                l1 = (v1 - v0) % 17
                tot += lp2[v0][l1]
                p2, p1, pv = v0, l1, v1
                for i in range(2, n):
                    vi = perm[cores[i]]
                    li = (vi - pv) % 17
                    tot += lp3[p2][p1][li]
                    p2, p1, pv = p1, li, vi
    elif mode == "M_SEAM_SWITCH":
        for cores, ends in encoded_lines:
            n = len(cores)
            if n == 0:
                continue
            l0 = perm[cores[0]]
            tot += lp1[l0]
            if n >= 2:
                l1 = (perm[cores[1]] - shifts[ends[0]]) % 17
                tot += lp2[l0][l1]
                p2, p1 = l0, l1
                for i in range(2, n):
                    li = (perm[cores[i]] - shifts[ends[i - 1]]) % 17
                    tot += lp3[p2][p1][li]
                    p2, p1 = p1, li
    elif mode == "M_AUTOSHIFT":
        for cores, ends in encoded_lines:
            n = len(cores)
            if n == 0:
                continue
            l0 = perm[cores[0]]
            tot += lp1[l0]
            if n >= 2:
                st = shifts[ends[0]]
                l1 = (perm[cores[1]] - st) % 17
                tot += lp2[l0][l1]
                p2, p1 = l0, l1
                for i in range(2, n):
                    st = (st + shifts[ends[i - 1]]) % 17
                    li = (perm[cores[i]] - st) % 17
                    tot += lp3[p2][p1][li]
                    p2, p1 = p1, li
    return tot


def blind_solve_key(
    mode: str,
    train_folios: dict[str, list[list[list[str]]]],
    lm: FastLatinLM,
    restarts: int = 8,
    steps: int = 600,
    seed: int = 10800,
) -> tuple[list[int], tuple[int, int, int, int], float]:
    """
    Blindly search for `(perm, shifts)` maximizing Latin 3-gram likelihood on `train_folios`
    using multi-start simulated annealing + greedy 2-opt polish.
    """
    all_lines = [
        ([core17(w) for w in ln], [end4(w) for w in ln])
        for paras in train_folios.values()
        for par in paras
        for ln in par
    ]
    # Use a deterministic subsample of up to 350 lines (~3,200 tokens) for fast SA, then polish on all
    rng = random.Random(seed)
    sub = all_lines if len(all_lines) <= 350 else rng.sample(all_lines, 350)
    has_shifts = mode in ("M_SEAM_SWITCH", "M_AUTOSHIFT")

    # Frequency-matched smart start for M_DIRECT
    core_freq = Counter(c for cs, _ in sub for c in cs)
    cores_by_freq = [c for c, _ in sorted(((i, core_freq[i]) for i in range(17)), key=lambda x: -x[1])]
    lat_by_freq = sorted(range(17), key=lambda a: -lm.p1[a])
    freq_perm = [0] * 17
    for c_idx, lt in zip(cores_by_freq, lat_by_freq):
        freq_perm[c_idx] = lt

    best_perm = list(freq_perm)
    best_shifts = (0, 0, 0, 0)
    best_sc = -1e18

    for r in range(restarts):
        if r == 0 and mode == "M_DIRECT":
            perm = list(freq_perm)
        else:
            perm = list(range(17))
            rng.shuffle(perm)
        shifts = (0, rng.randrange(17), rng.randrange(17), rng.randrange(17)) if has_shifts else (0, 0, 0, 0)
        cur = fast_score_lines(mode, sub, perm, shifts, lm)

        for st in range(steps):
            temp = max(0.3, 40.0 * (1.0 - st / steps))
            if has_shifts and rng.random() < 0.25:
                k = rng.randrange(1, 4)
                old_v = shifts[k]
                nv = rng.randrange(17)
                if nv == old_v:
                    continue
                cand_s = list(shifts)
                cand_s[k] = nv
                cand_t = (cand_s[0], cand_s[1], cand_s[2], cand_s[3])
                sc = fast_score_lines(mode, sub, perm, cand_t, lm)
                if sc >= cur or rng.random() < math.exp((sc - cur) / temp):
                    shifts, cur = cand_t, sc
            else:
                i, j = rng.sample(range(17), 2)
                perm[i], perm[j] = perm[j], perm[i]
                sc = fast_score_lines(mode, sub, perm, shifts, lm)
                if sc >= cur or rng.random() < math.exp((sc - cur) / temp):
                    cur = sc
                else:
                    perm[i], perm[j] = perm[j], perm[i]

        # Deterministic greedy polish (2-opt swaps + shift sweeps)
        for _ in range(3):
            improved = False
            if has_shifts:
                for k in range(1, 4):
                    b_v, b_s = shifts[k], cur
                    for nv in range(17):
                        if nv == shifts[k]:
                            continue
                        cs = list(shifts)
                        cs[k] = nv
                        ct = (cs[0], cs[1], cs[2], cs[3])
                        sc = fast_score_lines(mode, sub, perm, ct, lm)
                        if sc > b_s + 1e-6:
                            b_v, b_s = nv, sc
                    if b_v != shifts[k]:
                        cs = list(shifts)
                        cs[k] = b_v
                        shifts = (cs[0], cs[1], cs[2], cs[3])
                        cur = b_s
                        improved = True
            for i in range(17):
                for j in range(i + 1, 17):
                    perm[i], perm[j] = perm[j], perm[i]
                    sc = fast_score_lines(mode, sub, perm, shifts, lm)
                    if sc > cur + 1e-6:
                        cur = sc
                        improved = True
                    else:
                        perm[i], perm[j] = perm[j], perm[i]
            if not improved:
                break

        full_sc = fast_score_lines(mode, all_lines, perm, shifts, lm)
        if full_sc > best_sc:
            best_sc = full_sc
            best_perm = list(perm)
            best_shifts = shifts

    n_tok = sum(len(cs) for cs, _ in all_lines)
    return best_perm, best_shifts, -best_sc / max(1, n_tok)


class Core17DecipherRuler:
    """
    Strictly normalized deciphering scorer for `probes.score()`:
      P(w_t | line[:t]) = P_latin(letter_t | prev_letters) * P(w_t | core17(w_t), seam_prev)
    Every `core17` class is an exact disjoint partition of `Sigma*`, so summing over all `w`
    gives `sum_{c=0..16} P_latin(letter(c)) * sum_{w in class c} P(w | c, seam) <= 1.0` strictly!
    """

    def __init__(
        self,
        mode: str,
        lm: FastLatinLM,
        perm: list[int],
        shifts: tuple[int, int, int, int],
    ) -> None:
        self.mode = mode
        self.lm = lm
        base_bits = math.lgamma(18) / math.log(2.0)  # 48.34 bits
        self.param_bits = base_bits + (3.0 * math.log2(17.0) if mode in ("M_SEAM_SWITCH", "M_AUTOSHIFT") else 0.0)
        self.perm: list[int] = list(perm)
        self.shifts: tuple[int, int, int, int] = shifts
        self.char_m = probes.CharTrigramModel()
        self.c_ce: dict[tuple[int, int], Counter] = defaultdict(Counter)
        self.t_ce: Counter = Counter()
        self.c_c: dict[int, Counter] = defaultdict(Counter)
        self.t_c: Counter = Counter()
        self._folio_cache: dict[int, Counter] = defaultdict(Counter)
        self._folio_tot: Counter = Counter()

    def fit(self, train_folios: dict[str, list[list[list[str]]]]) -> None:
        ws = []
        self.c_ce.clear()
        self.t_ce.clear()
        self.c_c.clear()
        self.t_c.clear()
        for paras in train_folios.values():
            for par in paras:
                for ln in par:
                    for i, w in enumerate(ln):
                        ws.append(w)
                        c = core17(w)
                        self.c_c[c][w] += 1
                        self.t_c[c] += 1
                        if i > 0:
                            e = end4(ln[i - 1])
                            self.c_ce[(c, e)][w] += 1
                            self.t_ce[(c, e)] += 1
        self.char_m.fit_strings(ws)

    def begin_folio(self, _folio: str) -> None:
        self._folio_cache.clear()
        self._folio_tot.clear()

    def line_probs(self, line: list[str], **_kwargs) -> list[float]:
        cores = [core17(w) for w in line]
        ends = [end4(w) for w in line]
        letters = decode_seq(self.mode, cores, ends, self.perm, self.shifts)
        out: list[float] = []
        p1: int | None = None
        p2: int | None = None
        for i, (w, c, lt) in enumerate(zip(line, cores, letters)):
            if p1 is None:
                p_lt = self.lm.p1[lt]
            elif p2 is None:
                p_lt = self.lm.p2[p1][lt]
            else:
                p_lt = self.lm.p3[p2][p1][lt]

            # P(w | core17=c, seam) strictly normalized inside class c
            p_cw = self.char_m.prob(w)
            ac = max(6.0, 0.06 * len(self.c_c[c]))
            p_w_c = (self.c_c[c][w] + ac * p_cw) / (self.t_c[c] + ac)
            if i > 0:
                e = ends[i - 1]
                p_w_ce = (self.c_ce[(c, e)][w] + 10.0 * p_w_c) / (self.t_ce[(c, e)] + 10.0)
            else:
                p_w_ce = p_w_c

            ft = self._folio_tot[c]
            if ft > 0:
                lam = min(0.14, ft / (ft + 40.0) * 0.14)
                p_fc = (self._folio_cache[c][w] + 1.0 * p_w_ce) / (ft + 1.0)
                p_w_given_c = (1.0 - lam) * p_w_ce + lam * p_fc
            else:
                p_w_given_c = p_w_ce

            out.append(max(min(p_lt * p_w_given_c, 1.0), 1e-300))
            self._folio_cache[c][w] += 1
            self._folio_tot[c] += 1
            p2, p1 = p1, lt
        return out


class Core17NullRuler(Core17DecipherRuler):
    """Same exact `P(w | core17, seam)` emission model, but with UNIFORM / empirical core17 unigram (0 cipher key!)."""

    def __init__(self, lm: FastLatinLM) -> None:
        super().__init__("M_DIRECT", lm, list(range(17)), (0, 0, 0, 0))
        self.param_bits = 0.0
        self.p_core = [1.0 / 17.0] * 17

    def fit(self, train_folios: dict[str, list[list[list[str]]]]) -> None:
        ws = []
        self.c_ce.clear()
        self.t_ce.clear()
        self.c_c.clear()
        self.t_c.clear()
        for paras in train_folios.values():
            for par in paras:
                for ln in par:
                    for i, w in enumerate(ln):
                        ws.append(w)
                        c = core17(w)
                        self.c_c[c][w] += 1
                        self.t_c[c] += 1
                        if i > 0:
                            e = end4(ln[i - 1])
                            self.c_ce[(c, e)][w] += 1
                            self.t_ce[(c, e)] += 1
        self.char_m.fit_strings(ws)
        tot = sum(self.t_c.values())
        self.p_core = [(self.t_c[c] + 1.0) / (tot + 17.0) for c in range(17)]

    def line_probs(self, line: list[str], **_kwargs) -> list[float]:
        cores = [core17(w) for w in line]
        ends = [end4(w) for w in line]
        out: list[float] = []
        for i, (w, c) in enumerate(zip(line, cores)):
            p_cw = self.char_m.prob(w)
            ac = max(6.0, 0.06 * len(self.c_c[c]))
            p_w_c = (self.c_c[c][w] + ac * p_cw) / (self.t_c[c] + ac)
            if i > 0:
                e = ends[i - 1]
                p_w_ce = (self.c_ce[(c, e)][w] + 10.0 * p_w_c) / (self.t_ce[(c, e)] + 10.0)
            else:
                p_w_ce = p_w_c
            ft = self._folio_tot[c]
            if ft > 0:
                lam = min(0.14, ft / (ft + 40.0) * 0.14)
                p_fc = (self._folio_cache[c][w] + 1.0 * p_w_ce) / (ft + 1.0)
                p_w_given_c = (1.0 - lam) * p_w_ce + lam * p_fc
            else:
                p_w_given_c = p_w_ce
            out.append(max(min(self.p_core[c] * p_w_given_c, 1.0), 1e-300))
            self._folio_cache[c][w] += 1
            self._folio_tot[c] += 1
        return out


def latin_ce_eval(mode: str, folios: dict, perm: list[int], shifts: tuple, lm: FastLatinLM) -> float:
    lines = [([core17(w) for w in ln], [end4(w) for w in ln]) for ps in folios.values() for par in ps for ln in par]
    n = sum(len(cs) for cs, _ in lines)
    return -fast_score_lines(mode, lines, perm, shifts, lm) / max(1, n)


def main() -> None:
    print("=" * 124)
    print("M108: BLIND 17-LETTER KEY SEARCH UNDER `probes.score` (CORE17: DIRECT, DIFF_RING, SEAM_SWITCH, AUTOSHIFT FSM)")
    print("=" * 124)

    lat_full = probes.load_latin_stream(90000)
    lm = FastLatinLM(lat_full[:45000])
    lat_test = lat_full[45000:]
    # True Latin 3-gram entropy on disjoint test stream for reference
    lat_ref_lines = [(lat_test[i : i + 9], [0] * 9) for i in range(0, 9000, 9)]
    true_lat_h = -fast_score_lines("M_DIRECT", lat_ref_lines, list(range(17)), (0, 0, 0, 0), lm) / 9000.0
    print(f"  Disjoint 15th-c Latin 17-letter 3-gram entropy reference: {true_lat_h:.3f} bits/letter (uniform = {math.log2(17):.3f})")

    real_b = probes._as_folio_dict(harness.load_b("zl"))
    clean_67 = probes.load_clean_prose_67()
    modes = ("M_DIRECT", "M_DIFF_RING", "M_SEAM_SWITCH", "M_AUTOSHIFT")

    print("\n--- 1. Blind Solver Calibration on 4x 100%-RT Planted B-Shaped Latin Ciphers (Solver NEVER sees secret key!) ---")
    for mi, mode in enumerate(modes):
        fol_p, cl_p, true_perm, true_sh = build_planted_corpus(mode, real_b, clean_67, lat_test, seed=10810 + mi)
        odd_n, even_n = harness.odd_even_split(fol_p)
        odd_f = {f: fol_p[f] for f in odd_n if f not in ("f66r", "f85r1")}
        even_f = {f: fol_p[f] for f in even_n}
        rec_p, rec_s, tr_h = blind_solve_key(mode, odd_f, lm, restarts=10, steps=900, seed=10850 + mi)
        ev_h = latin_ce_eval(mode, even_f, rec_p, rec_s, lm)
        r_bl = probes.score(probes.BaselineRulerModel(), by_folio=fol_p, clean_pages=cl_p)
        r_nu = probes.score(Core17NullRuler(lm), by_folio=fol_p, clean_pages=cl_p)
        r_dc = probes.score(Core17DecipherRuler(mode, lm, rec_p, rec_s), by_folio=fol_p, clean_pages=cl_p)
        best_match = max(sum((rec_p[i] - true_perm[i]) % 17 == off for i in range(17)) for off in range(17))
        print(
            f"  PLANT {mode:13s} | key_match={best_match:2d}/17 | latH tr={tr_h:.3f} ev={ev_h:.3f} | "
            f"EVEN: Base={r_bl['even_mdl']:6.3f} NullC17={r_nu['even_mdl']:6.3f} Solv={r_dc['even_mdl']:6.3f} "
            f"(dBase={r_dc['even_mdl']-r_bl['even_mdl']:+.3f}, dNull={r_dc['even_mdl']-r_nu['even_mdl']:+.3f}) | "
            f"67-CLN dNull={r_dc['clean']['mdl']-r_nu['clean']['mdl']:+.3f}"
        )

    print("\n--- 2. Real Currier B (`ZL` & `IT`) Blind Key Search (`ODD -> EVEN` & Strictly Blind 67 Clean Lines `f66r`+`f85r1`) ---")
    for rd in ("zl", "it"):
        folios = probes._as_folio_dict(harness.load_b(rd))
        odd_n, even_n = harness.odd_even_split(folios)
        odd_f = {f: folios[f] for f in odd_n if f not in ("f66r", "f85r1")}
        even_f = {f: folios[f] for f in even_n}
        r_bl = probes.score(probes.BaselineRulerModel(), reading=rd)
        r_nu = probes.score(Core17NullRuler(lm), reading=rd)
        print(
            f"  [{rd.upper()} BASELINE]      BaselineRuler: EVEN={r_bl['even_mdl']:6.3f} 67-CLN={r_bl['clean']['mdl']:6.3f} | "
            f"Core17Null (0 key): EVEN={r_nu['even_mdl']:6.3f} 67-CLN={r_nu['clean']['mdl']:6.3f}"
        )
        for mi, mode in enumerate(modes):
            rec_p, rec_s, tr_h = blind_solve_key(mode, odd_f, lm, restarts=12, steps=1000, seed=10900 + mi)
            r_dc = probes.score(Core17DecipherRuler(mode, lm, rec_p, rec_s), reading=rd)
            ev_h = latin_ce_eval(mode, even_f, rec_p, rec_s, lm)
            cl_h = latin_ce_eval(mode, clean_67, rec_p, rec_s, lm)
            print(
                f"  {rd.upper()} {mode:13s} | latH tr={tr_h:.3f} ev={ev_h:.3f} cln={cl_h:.3f} | "
                f"EVEN={r_dc['even_mdl']:6.3f} (dBase={r_dc['even_mdl']-r_bl['even_mdl']:+.3f}, dNull={r_dc['even_mdl']-r_nu['even_mdl']:+.3f}) | "
                f"67-CLN={r_dc['clean']['mdl']:6.3f} (dNull={r_dc['clean']['mdl']-r_nu['clean']['mdl']:+.3f}) | sh={rec_s}"
            )
            if rd == "zl":
                sample_ln = clean_67["f66r"][0][0]
                lts = decode_seq(mode, [core17(w) for w in sample_ln], [end4(w) for w in sample_ln], rec_p, rec_s)
                print(f"      f66r.50 decoded -> {''.join(FOLD17_LETTERS[x] for x in lts)}  (raw: {' '.join(sample_ln)})")

    print("\n--- 3. Direct Small-Sample Key Transfer: Train Key ONLY on `f85r1` (35 lines) -> Blind Test on `f66r` (32 lines) ---")
    f85 = {"f85r1": clean_67["f85r1"]}
    f66 = {"f66r": clean_67["f66r"]}
    for mi, mode in enumerate(modes):
        rec_p, rec_s, tr_h = blind_solve_key(mode, f85, lm, restarts=10, steps=800, seed=10950 + mi)
        te_h = latin_ce_eval(mode, f66, rec_p, rec_s, lm)
        # Also compare against random key baseline on f66r
        rnd_hs = []
        for s in range(30):
            rp = list(range(17))
            random.Random(s).shuffle(rp)
            rs = (0, random.Random(s + 100).randrange(17), random.Random(s + 200).randrange(17), random.Random(s + 300).randrange(17)) if mode in ("M_SEAM_SWITCH", "M_AUTOSHIFT") else (0, 0, 0, 0)
            rnd_hs.append(latin_ce_eval(mode, f66, rp, rs, lm))
        print(f"  f85r1->f66r {mode:13s} | train(f85r1)={tr_h:.3f} -> blind(f66r)={te_h:.3f} vs random_key mean={sum(rnd_hs)/len(rnd_hs):.3f} (min={min(rnd_hs):.3f})")


if __name__ == "__main__":
    main()
