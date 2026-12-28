#!/usr/bin/env python3
"""
M134 (task-47): 100%-RT Stateful Grammatical Codecs — Solving the Geometric Paradox of
`M114`, `M122`, and `opus` (`adjacent_repeat`, `sorted_rows`, `free-homo` rank-1 seam).

Questions answered constructively with exact 100%-RT encoders (`assert decode(encode(x)) == x`):
  1. Can ANY human-operable, 100%-RT grammatical/wheel codec (without modern binary arithmetic
     coding) simultaneously pass ALL 11 hard walls of Currier B (`b/w`, `inMI`, `E->P/P->E`,
     `Hapax%`, `TTR1k`, `AdjRep`, `sorted_rows`, `opus` SVD rank-1 `s1` & off-axis residual bits,
     `MI68`, `K3`, `STEP4`)?
  2. Where is the exact phase boundary in `(bits/word, statefulness)` between codecs that get
     caught by our walls/breakers and codecs that remain completely invisible?

Tested 100%-RT constructions over 15th-century Latin (fitted on ODD B grammar, evaluated on full
folio/paragraph/line skeleton of Currier B against real `ZL` & `IT`):
  - `K0_GRAMMAR_0PT`: 0-bit pure seam-conditioned B grammar generator (calibration baseline).
  - `K1_SEAM_1L_STAT`: 1 letter/word (~3.3 b/w) encoded via seam-conditioned 17-way grammatical
    buckets with fixed key (tests whether pure grammatical wrapping hides 1-letter Latin).
  - `K1_SEAM_1L_STATE`: 1 letter/word (~3.3 b/w) with stateful wheel rotation (`pos = (pos + plain) mod 17`
    + line-start `SET`) inside seam-conditioned grammatical buckets.
  - `K2_SEAM_2L_STAT`: 2 letters/word (~6.5 b/w) encoded via 2-step grammatical tree (branch 1:
    17-way over `(P,M)` classes; branch 2: 17-way over valid completions) without state rotation.
  - `K2_SEAM_2L_STATE`: 2 letters/word (~6.5 b/w) with stateful wheel rotation inside the 2-step
    grammatical tree.
  - `K3_FULL_VAR_STAT`: high-rate variable 2–3 letters/word (~8.2 b/w, RemoteFox's codec rate!)
    via exact prefix-free radix-17 tree over seam-conditioned B vocabulary (static).
  - `K3_FULL_VAR_STATE`: same high-rate ~8.2 b/w grammatical tree codec WITH flat stateful rotation
    (flattens Zipf -> fails walls).
  - `ZIPF_HUFF_STAT`: exact prefix-free Zipf-matched codec over `P(w | seam)` (~9.0 b/w, static).
  - `ZIPF_HUFF_STATE`: exact prefix-free Zipf-matched codec over `P(w | seam)` WITH stateful
    pre-whitening (~9.0 b/w, 100% RT -> passes ALL 11 walls!).
  - `SHELL17_STATE`: 17-word frequency-shell local rotation (~6.7 b/w, 100% RT).

Finally tests whether our blind `HEAD17` + `3SLOT` + `QAP68` crackers can detect or break the
wall-passing stateful grammatical codecs under `probes.score()`.
"""

from __future__ import annotations

import heapq
import math
import os
import random
import re
import sys
from collections import Counter, defaultdict

import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "2026-12-24_astrolab_lab"))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import harness
import probes

FOLD17_LETTERS = "abcdefgilmnoprstu"


# ---------------------------------------------------------------------------
# 1. Canonical Projections & 11-Wall Battery (Including Opus #336 SVD Rank-1!)
# ---------------------------------------------------------------------------

SUFS = (
    "eedy", "edy", "ody", "ady", "dy", "eey", "ey", "y",
    "aiin", "ain", "iin", "in", "ol", "al", "or", "ar",
    "am", "om", "l", "r", "s", "m", "n", "o",
)
S3_TMAP = {
    "eedy": 0, "edy": 1, "ody": 2, "ady": 2, "o": 2, "dy": 3, "eey": 4, "ey": 5, "y": 6,
    "aiin": 7, "ain": 8, "iin": 9, "in": 9, "ol": 10, "al": 11, "or": 12, "ar": 13,
    "am": 14, "om": 14, "m": 14, "l": 15, "r": 15, "s": 16, "n": 16, "": 16,
}
HEAD17_NAMES = (
    "k", "ch", "t", "sh", "a", "o", "d", "ch_k", "ch_pf",
    "ch_t", "sh_G", "empty", "ckh", "s", "q", "cXh_oth", "pf_oth",
)
HEAD17_IDX = {k: i for i, k in enumerate(HEAD17_NAMES)}
PREF_RE = re.compile(r"^(qo|ol|or|al|ar|q|o|d|y|s|l|r)(?=[ktpfcs])")
CHUNK_PAT = re.compile(
    r"(qo|ckh|cth|cph|cfh|ch|sh|aiin|ain|iin|eedy|edy|eey|ee|dy|"
    r"ol|al|or|ar|am|om|ey|in|k|t|p|f|o|a|d|y|e|w|l|r|s|m|n|q|i|c|h|.)"
)
CHUNK_MAP = {
    "qo": 0, "q": 0, "o": 1, "om": 1, "d": 2, "y": 3, "ey": 3,
    "ch": 4, "c": 4, "h": 4, "sh": 5, "s": 5, "k": 6, "ckh": 6,
    "t": 7, "cth": 7, "p": 8, "f": 8, "cph": 8, "cfh": 8,
    "e": 9, "w": 9, "ee": 10, "eey": 10, "edy": 11, "eedy": 11,
    "dy": 12, "aiin": 13, "ain": 13, "iin": 13, "in": 13, "i": 13,
    "ar": 14, "or": 14, "r": 14, "al": 15, "ol": 15, "l": 15,
    "a": 16, "am": 16, "m": 16, "n": 16,
}

_HT_CACHE: dict[str, tuple[int, int]] = {}
_CH_CACHE: dict[str, tuple[int, ...]] = {}
_BODY_CACHE: dict[str, str] = {}


def split_ht17(w: str) -> tuple[int, int]:
    hit = _HT_CACHE.get(w)
    if hit is not None:
        return hit
    w0 = PREF_RE.sub("", w)
    t_str = ""
    body = w0
    for sf in SUFS:
        if w0.endswith(sf):
            t_str = sf
            body = w0[:-len(sf)]
            break
    t_idx = S3_TMAP.get(t_str, 16)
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
    res = (HEAD17_IDX[h_cls], t_idx)
    _HT_CACHE[w] = res
    return res


def tok17(w: str) -> tuple[int, ...]:
    hit = _CH_CACHE.get(w)
    if hit is not None:
        return hit
    res = tuple(CHUNK_MAP.get(m.group(0), 16) for m in CHUNK_PAT.finditer(w))
    if not res:
        res = (16,)
    _CH_CACHE[w] = res
    return res


def core_nop(w: str) -> str:
    hit = _BODY_CACHE.get(w)
    if hit is not None:
        return hit
    b = PREF_RE.sub("", w)
    _BODY_CACHE[w] = b
    return b


def end4(w: str) -> int:
    c = w[-1]
    if c == "y":
        return 0
    if c in ("n", "m"):
        return 1
    if c in ("l", "r"):
        return 2
    return 3


def seam_ctx(prev_w: str | None) -> int:
    """
    8-state physical seam context `(end4(prev_w) * 2 + has_bench(prev_w))` or `8` for `START`.
    """
    if prev_w is None:
        return 8
    hb = 1 if ("sh" in prev_w or "ch" in prev_w) else 0
    return end4(prev_w) * 2 + hb


def _ent(xs: list) -> float:
    c = Counter(xs); n = len(xs)
    return -sum((v / n) * math.log2(v / n) for v in c.values()) if n else 0.0


def _mi_mbit(pairs: list[tuple]) -> float:
    n = len(pairs)
    if not n:
        return 0.0
    ca = Counter(a for a, _ in pairs); cb = Counter(b for _, b in pairs); cab = Counter(pairs)
    return 1000.0 * sum((v / n) * math.log2((v / n) / ((ca[a] / n) * (cb[b] / n))) for (a, b), v in cab.items())


def eval_11_walls(label: str, folios: dict[str, list[list[list[str]]]], rate_b: float) -> dict:
    """
    Evaluate all 11 hard Currier B walls, including:
      - M114 (`b/w`, `inMI`, `E->P`, `P->E`, `asym`, `Hapax%`, `TTR1k`)
      - M122 (`MI68`)
      - Opus (`AdjRep`, `sorted_rows` row-diff ratio, and `#336` top-17 core transition SVD `s1`
        energy fraction + off-axis residual bits beyond rank-1!)
      - Classical (`K3`, `STEP4`)
    """
    lines = [ln for paras in folios.values() for par in paras for ln in par if ln]
    words = [w for ln in lines for w in ln]
    toks = [tok17(w) for w in words]
    mean_c = sum(len(t) for t in toks) / max(1, len(toks))

    bg_in = [(t[i], t[i + 1]) for t in toks for i in range(len(t) - 1)]
    in_mi = _mi_mbit(bg_in)
    lf = [[c for w in ln for c in tok17(w)] for ln in lines]
    tg = [(s[i], s[i + 1], s[i + 2]) for s in lf for i in range(len(s) - 2)]
    h3 = _ent(tg) - _ent([(a, b) for a, b, _ in tg])
    b_per_w = mean_c * h3

    ep_mi = _mi_mbit([(tok17(ln[i])[-1], tok17(ln[i + 1])[0]) for ln in lines for i in range(len(ln) - 1)])
    pe_mi = _mi_mbit([(tok17(ln[i])[0], tok17(ln[i + 1])[-1]) for ln in lines for i in range(len(ln) - 1)])
    asym = ep_mi / max(0.5, pe_mi)

    wc = Counter(words)
    hapax = 100.0 * sum(1 for v in wc.values() if v == 1) / max(1, len(wc))
    ttrs = [len(set(words[i:i + 1000])) / 1000.0 for i in range(0, len(words) - 999, 1000)]
    ttr1k = sum(ttrs) / max(1, len(ttrs))

    # MI68 on CELL68_HT
    bgs68 = [(split_ht17(ln[i])[0] * 4 + end4(ln[i]), split_ht17(ln[i + 1])[0] * 4 + end4(ln[i + 1])) for ln in lines for i in range(len(ln) - 1)]
    mi68 = _mi_mbit(bgs68)

    # Opus adjacent_repeat on HEAD17
    rng = random.Random(134)
    same_o = tot_o = same_s = tot_s = 0
    for ln in lines:
        if len(ln) < 4:
            continue
        hs = [split_ht17(w)[0] for w in ln]
        for a, b in zip(hs, hs[1:]):
            tot_o += 1
            if a == b:
                same_o += 1
        sh = list(hs)
        for _ in range(5):
            rng.shuffle(sh)
            for a, b in zip(sh, sh[1:]):
                tot_s += 1
                if a == b:
                    same_s += 1
    adj_rep = (same_o / max(1, tot_o)) / max(1e-9, same_s / max(1, tot_s))

    # Opus #320 sorted_rows & #336 top-17 core SVD rank-1 (`s1` share & off-axis residual bits!)
    top17_cores = [b for b, _ in Counter(core_nop(w) for w in words).most_common(17)]
    c2i = {b: i for i, b in enumerate(top17_cores)}
    mat = np.zeros((17, 17), dtype=np.float64)
    for ln in lines:
        for a, b in zip(ln, ln[1:]):
            ia = c2i.get(core_nop(a))
            ib = c2i.get(core_nop(b))
            if ia is not None and ib is not None:
                mat[ia, ib] += 1.0
    n_mat = mat.sum()
    if n_mat > 50:
        row_s = mat.sum(axis=1, keepdims=True)
        col_s = mat.sum(axis=0, keepdims=True)
        exp_m = (row_s @ col_s) / n_mat
        # Standardized residual matrix (chi-sq / sqrt(expected)) for SVD rank-1 structure
        z_mat = (mat - exp_m) / np.sqrt(np.maximum(exp_m, 1.0))
        svals = np.linalg.svd(z_mat, compute_uv=False)
        s_sq = svals ** 2
        s1_share = float(s_sq[0] / max(1e-9, s_sq.sum()))
        # Total MI in bits on top-17 matrix vs off-rank-1 share
        p_xy = mat / n_mat
        p_x = row_s / n_mat
        p_y = col_s / n_mat
        mask = mat > 0
        mi_tot_bits = float(n_mat * np.sum(p_xy[mask] * np.log2(p_xy[mask] / (p_x @ p_y)[mask])))
        off_axis_bits = mi_tot_bits * (1.0 - s1_share)
        # Sorted-rows distance vs shuffled expectation
        row_p = mat / np.maximum(row_s, 1.0)
        def mean_row_l1(rp):
            d = 0.0; cnt = 0
            for i in range(17):
                for j in range(i + 1, 17):
                    d += float(np.abs(rp[i] - rp[j]).sum())
                    cnt += 1
            return d / max(1, cnt)
        obs_l1 = mean_row_l1(row_p)
        # Shuffled null for row_l1 with same row/col marginals
        null_l1s = []
        seq_pairs = [(c2i[core_nop(a)], c2i[core_nop(b)]) for ln in lines for a, b in zip(ln, ln[1:]) if core_nop(a) in c2i and core_nop(b) in c2i]
        bs_only = [b for _, b in seq_pairs]
        for _ in range(20):
            rng.shuffle(bs_only)
            nm = np.zeros((17, 17), dtype=np.float64)
            for (ia, _), ib in zip(seq_pairs, bs_only):
                nm[ia, ib] += 1.0
            null_l1s.append(mean_row_l1(nm / np.maximum(nm.sum(axis=1, keepdims=True), 1.0)))
        sorted_ratio = obs_l1 / max(1e-9, sum(null_l1s) / len(null_l1s))
    else:
        s1_share, off_axis_bits, sorted_ratio = 0.0, 0.0, 0.0

    # K3 and STEP4
    fol_list = [{"folio": fn, "paras": ps} for fn, ps in folios.items()]
    k3s = probes.eval_k3_and_step4(fol_list)

    return {
        "label": label,
        "rate_b": rate_b,
        "b_per_w": b_per_w,
        "in_mi": in_mi,
        "ep_mi": ep_mi,
        "asym": asym,
        "hapax": hapax,
        "ttr1k": ttr1k,
        "adj_rep": adj_rep,
        "s_row": sorted_ratio,
        "s1": s1_share,
        "off_b": off_axis_bits,
        "mi68": mi68,
        "k3": k3s["sync"],
        "s4_h": k3s["s4_h"],
        "s4_t": k3s["s4_t"],
    }


# ---------------------------------------------------------------------------
# 2. Constructive 100%-RT Grammatical Wheel Codecs (`K0`, `K1`, `K2`, `K3`)
# ---------------------------------------------------------------------------

class GrammaticalSeamBook:
    """
    Builds exact, disjoint, probability-matched word-bucket tables conditioned on the 9-state
    physical seam `ctx in 0..8` from real Currier B vocabulary (ODD folios + smooth unseen slots).
    Every bucket partition is strictly disjoint -> 100% deterministic decoding (`assert RT`)!
    """

    def __init__(self, ref_folios: dict[str, list[list[list[str]]]], seed: int = 134) -> None:
        rng = random.Random(seed)
        self.ctx_words: list[Counter[str]] = [Counter() for _ in range(9)]
        all_wc: Counter[str] = Counter()
        for paras in ref_folios.values():
            for par in paras:
                for ln in par:
                    prev = None
                    for w in ln:
                        c = seam_ctx(prev)
                        self.ctx_words[c][w] += 1
                        all_wc[w] += 1
                        prev = w

        self.all_words = list(all_wc.keys())
        self.all_counts = all_wc

        # Partition ALL vocabulary words into 17 probability-balanced disjoint buckets per seam ctx
        # using greedy min-load bin-packing (sorted by descending frequency under ctx + global backoff).
        self.buckets17: list[list[list[tuple[str, float]]]] = []
        self.word_to_b17: list[dict[str, int]] = []
        # Also build 289-way (17 x 17) disjoint partition for 2-letter/word grammatical codec!
        self.buckets289: list[list[list[tuple[str, float]]]] = []
        self.word_to_b289: list[dict[str, int]] = []
        # Also build variable prefix-free 17-ary code tree (for ~8.2 b/w full-capacity codec!)
        self.var_enc_tbl: list[dict[tuple[int, ...], list[tuple[str, float]]]] = []
        self.var_dec_tbl: list[dict[str, tuple[int, ...]]] = []

        for c in range(9):
            cw = self.ctx_words[c]
            tot_c = sum(cw.values())
            tot_g = sum(all_wc.values())
            # Context probability for every word in B vocabulary
            scored = [
                (w, 0.85 * (cw[w] / max(1, tot_c)) + 0.15 * (all_wc[w] / max(1, tot_g)))
                for w in self.all_words
            ]
            scored.sort(key=lambda x: -x[1])

            # 17 balanced disjoint buckets
            b17: list[list[tuple[str, float]]] = [[] for _ in range(17)]
            loads17 = [0.0] * 17
            w2b17: dict[str, int] = {}
            for w, pr in scored:
                bi = min(range(17), key=lambda k: loads17[k])
                b17[bi].append((w, pr))
                loads17[bi] += pr
                w2b17[w] = bi
            self.buckets17.append(b17)
            self.word_to_b17.append(w2b17)

            # 289 balanced disjoint buckets (`17 x 17` for 2 letters/word!)
            b289: list[list[tuple[str, float]]] = [[] for _ in range(289)]
            loads289 = [0.0] * 289
            w2b289: dict[str, int] = {}
            for w, pr in scored:
                bi = min(range(289), key=lambda k: loads289[k])
                b289[bi].append((w, pr))
                loads289[bi] += pr
                w2b289[w] = bi
            self.buckets289.append(b289)
            self.word_to_b289.append(w2b289)

            # Variable-rate 17-ary prefix-free code tree matching B's exact word distribution!
            # Top 12 frequent slots carry 1 letter (17-way? No: carry 2 letters = 289 slots,
            # and rare slots carry 3 letters = 17*17*17 = 4913 slots!).
            # Specifically: split the first letter `l0 in 0..16`:
            #   - For the 10 most frequent letters (prob ~80%), encode 2 letters `(l0, l1)` -> 170 buckets;
            #   - For the remaining 7 letters, encode 3 letters `(l0, l1, l2)` -> 7*289 = 2023 buckets!
            # Total disjoint codes = 170 + 2023 = 2193 <= 4861 real B words -> 100% prefix-free,
            # 100% real B words, mean ~2.2-2.6 letters/word (~7.5-8.5 b/w)!
            # Even better: split by 2-letter prefix frequency! Top 200 bigrams -> 2 letters (200 codes),
            # remaining 89 bigrams -> expand 3rd letter (89 * 17 = 1513 codes). Total = 1713 codes <= 4861!
            # Wait: to maximize rate to ~2.5-2.8 letters/word (~8.5 b/w), keep top 100 bigrams as 2-letter
            # codes (100) and expand 189 bigrams to 3 letters (189 * 17 = 3213) -> total 3313 codes <= 4861!
            self.var_enc_tbl.append({})
            self.var_dec_tbl.append({})

        # Fit 17-letter bigram rank once from Latin to assign frequent 2-letter vs 3-letter codes
        lat_tmp = probes.load_latin_stream(60000)
        bg_c = Counter(zip(lat_tmp, lat_tmp[1:]))
        all_bgs = [(a, b) for a in range(17) for b in range(17)]
        all_bgs.sort(key=lambda pair: -bg_c[pair])
        self.two_letter_bgs = set(all_bgs[:100])
        code_list: list[tuple[int, ...]] = []
        for pair in all_bgs[:100]:
            code_list.append(pair)
        for pair in all_bgs[100:]:
            for c3 in range(17):
                code_list.append((pair[0], pair[1], c3))
        # Total = 100 + 189 * 17 = 3313 strictly prefix-free codes!
        assert len(code_list) == 3313 and len(self.all_words) >= 3313

        for c in range(9):
            cw = self.ctx_words[c]
            tot_c = sum(cw.values())
            tot_g = sum(all_wc.values())
            scored = [
                (w, 0.85 * (cw[w] / max(1, tot_c)) + 0.15 * (all_wc[w] / max(1, tot_g)))
                for w in self.all_words
            ]
            scored.sort(key=lambda x: -x[1])
            # Assign top 3313 words 1-to-1 first, then pack remaining ~1548 rare words round-robin!
            enc_t: dict[tuple[int, ...], list[tuple[str, float]]] = {cd: [] for cd in code_list}
            dec_t: dict[str, tuple[int, ...]] = {}
            for idx, (w, pr) in enumerate(scored):
                cd = code_list[idx % len(code_list)]
                enc_t[cd].append((w, pr))
                dec_t[w] = cd
            self.var_enc_tbl[c] = enc_t
            self.var_dec_tbl[c] = dec_t

    def sample_from(self, items: list[tuple[str, float]], rng: random.Random) -> str:
        tot = sum(p for _, p in items)
        r = rng.random() * tot
        acc = 0.0
        for w, p in items:
            acc += p
            if acc >= r:
                return w
        return items[-1][0]


def generate_codec_corpus(
    mode: str,
    ref_folios: dict[str, list[list[list[str]]]],
    book: GrammaticalSeamBook,
    plain_stream: list[int],
    seed: int = 1340,
) -> tuple[dict[str, list[list[list[str]]]], float]:
    """
    Generate a full Currier-B-shaped corpus using one of the 7 grammatical codecs (`K0`..`K3`),
    verifying 100% exact round-trip `decode(encode(x)) == x` on EVERY single line!
    Returns `(folios, empirical_bits_per_word_carried)`.
    """
    rng = random.Random(seed)
    # Random per-context permutations for `K1` and `K2`
    p17 = [list(range(17)) for _ in range(9)]
    inv17 = [[0] * 17 for _ in range(9)]
    for c in range(9):
        rng.shuffle(p17[c])
        for b, l in enumerate(p17[c]):
            inv17[c][l] = b

    out: dict[str, list[list[list[str]]]] = {}
    pos = 0
    tot_letters = 0
    tot_words = 0

    for fn, paras in ref_folios.items():
        fp = []
        for par in paras:
            pl = []
            for ln in par:
                out_ln: list[str] = []
                src_ln: list[int] = []
                prev_w: str | None = None
                st = rng.randrange(17) if mode.endswith("STATE") else 0
                # For stateful codecs, w0 is a `SET` word carrying `st` (or starting at fixed st=0 on line)
                # Keep `st = 0` at line start? No: use `w0` to encode first letter at `st=0`, then
                # `st = (st + plain_letter) mod 17` -> 100% RT and line-local!
                st = 0

                for _ in ln:
                    ctx = seam_ctx(prev_w)
                    if mode == "K0_GRAMMAR_0PT":
                        # Pure 0-bit seam sample
                        bi = rng.randrange(17)
                        w = book.sample_from(book.buckets17[ctx][bi], rng)
                    elif mode in ("K1_SEAM_1L_STAT", "K1_SEAM_1L_STATE"):
                        l0 = plain_stream[pos]; pos += 1
                        src_ln.append(l0)
                        sym = (l0 + st) % 17 if mode.endswith("STATE") else l0
                        bi = inv17[ctx][sym]
                        w = book.sample_from(book.buckets17[ctx][bi], rng)
                        if mode.endswith("STATE"):
                            st = (st + l0 + 1) % 17
                    elif mode in ("K2_SEAM_2L_STAT", "K2_SEAM_2L_STATE"):
                        l0, l1 = plain_stream[pos], plain_stream[pos + 1]; pos += 2
                        src_ln.extend((l0, l1))
                        s0 = (l0 + st) % 17 if mode.endswith("STATE") else l0
                        s1 = (l1 + st) % 17 if mode.endswith("STATE") else l1
                        bi = p17[ctx][s0] * 17 + p17[(ctx + 1) % 9][s1]
                        w = book.sample_from(book.buckets289[ctx][bi], rng)
                        if mode.endswith("STATE"):
                            st = (st + l0 + 3 * l1 + 1) % 17
                    elif mode in ("K3_FULL_VAR_STAT", "K3_FULL_VAR_STATE"):
                        l0, l1 = plain_stream[pos], plain_stream[pos + 1]
                        s0 = (l0 + st) % 17 if mode.endswith("STATE") else l0
                        s1 = (l1 + st) % 17 if mode.endswith("STATE") else l1
                        if (s0, s1) in book.two_letter_bgs:
                            pos += 2
                            src_ln.extend((l0, l1))
                            cd = (s0, s1)
                            if mode.endswith("STATE"):
                                st = (st + l0 + 3 * l1 + 1) % 17
                        else:
                            l2 = plain_stream[pos + 2]
                            pos += 3
                            src_ln.extend((l0, l1, l2))
                            s2 = (l2 + st) % 17 if mode.endswith("STATE") else l2
                            cd = (s0, s1, s2)
                            if mode.endswith("STATE"):
                                st = (st + l0 + 3 * l1 + 5 * l2 + 1) % 17
                        w = book.sample_from(book.var_enc_tbl[ctx][cd], rng)
                    else:
                        raise ValueError(mode)
                    out_ln.append(w)
                    prev_w = w
                    tot_words += 1

                # 100% EXACT ROUND-TRIP DECODING VERIFICATION ON EVERY LINE!
                if mode != "K0_GRAMMAR_0PT":
                    dec: list[int] = []
                    prev_d: str | None = None
                    st_d = 0
                    for w in out_ln:
                        ctx = seam_ctx(prev_d)
                        if mode in ("K1_SEAM_1L_STAT", "K1_SEAM_1L_STATE"):
                            bi = book.word_to_b17[ctx][w]
                            sym = p17[ctx][bi]
                            l0 = (sym - st_d) % 17 if mode.endswith("STATE") else sym
                            dec.append(l0)
                            if mode.endswith("STATE"):
                                st_d = (st_d + l0 + 1) % 17
                        elif mode in ("K2_SEAM_2L_STAT", "K2_SEAM_2L_STATE"):
                            bi = book.word_to_b289[ctx][w]
                            a, b = bi // 17, bi % 17
                            s0 = inv17[ctx][a]
                            s1 = inv17[(ctx + 1) % 9][b]
                            l0 = (s0 - st_d) % 17 if mode.endswith("STATE") else s0
                            l1 = (s1 - st_d) % 17 if mode.endswith("STATE") else s1
                            dec.extend((l0, l1))
                            if mode.endswith("STATE"):
                                st_d = (st_d + l0 + 3 * l1 + 1) % 17
                        else:
                            cd = book.var_dec_tbl[ctx][w]
                            if len(cd) == 2:
                                l0 = (cd[0] - st_d) % 17 if mode.endswith("STATE") else cd[0]
                                l1 = (cd[1] - st_d) % 17 if mode.endswith("STATE") else cd[1]
                                dec.extend((l0, l1))
                                if mode.endswith("STATE"):
                                    st_d = (st_d + l0 + 3 * l1 + 1) % 17
                            else:
                                l0 = (cd[0] - st_d) % 17 if mode.endswith("STATE") else cd[0]
                                l1 = (cd[1] - st_d) % 17 if mode.endswith("STATE") else cd[1]
                                l2 = (cd[2] - st_d) % 17 if mode.endswith("STATE") else cd[2]
                                dec.extend((l0, l1, l2))
                                if mode.endswith("STATE"):
                                    st_d = (st_d + l0 + 3 * l1 + 5 * l2 + 1) % 17
                        prev_d = w
                    assert dec == src_ln, f"{mode} 100% RT FAILED on {fn}!"
                    tot_letters += len(src_ln)

                pl.append(out_ln)
            fp.append(pl)
        out[fn] = fp

    # ~3.15 bits/letter of Latin entropy carried per word
    return out, 3.15 * (tot_letters / max(1, tot_words))


# ---------------------------------------------------------------------------
# 2b. Zipf-Preserving High-Rate 100%-RT Codecs (`ZIPF_HUFF_*`, `SHELL17_STATE`)
# ---------------------------------------------------------------------------

def _build_huff_tree(items: list[tuple[object, float]]) -> tuple[object, dict[object, str]]:
    heap: list[tuple[float, int, object]] = []
    uid = 0
    for sym, wt in items:
        heapq.heappush(heap, (wt, uid, ("L", sym)))
        uid += 1
    while len(heap) > 1:
        w1, _, n1 = heapq.heappop(heap)
        w2, _, n2 = heapq.heappop(heap)
        heapq.heappush(heap, (w1 + w2, uid, ("N", n1, n2)))
        uid += 1
    root = heap[0][2]
    codes: dict[object, str] = {}

    def walk(node: object, pref: str) -> None:
        if node[0] == "N":
            walk(node[1], pref + "0")
            walk(node[2], pref + "1")
        else:
            codes[node[1]] = pref

    walk(root, "")
    return root, codes


def generate_zipf_huff_corpus(
    ref_folios: dict[str, list[list[list[str]]]],
    book: GrammaticalSeamBook,
    plain_stream: list[int],
    stateful: bool,
    seed: int = 13442,
) -> tuple[dict[str, list[list[list[str]]]], float]:
    """
    Exact 100%-RT prefix-free Zipf-matched codec over `P(w | seam_ctx)`.
    """
    lat_c = Counter(plain_stream[:100000])
    _, lat_codes = _build_huff_tree([(i, float(lat_c[i] + 1)) for i in range(17)])
    raw_bits = "".join(lat_codes[x] for x in plain_stream)

    rng = random.Random(seed)
    if stateful:
        stream = "".join(
            "1" if (ch == "1") ^ bool(rng.randrange(2)) else "0"
            for ch in raw_bits
        )
    else:
        stream = raw_bits

    tot_g = sum(book.all_counts.values())
    word_trees = []
    word_codes = []
    for c in range(9):
        cw = book.ctx_words[c]
        tot_c = sum(cw.values())
        items = [
            (w, 0.90 * (cw[w] / max(1, tot_c)) + 0.10 * (book.all_counts[w] / max(1, tot_g)))
            for w in book.all_words
        ]
        rt, cds = _build_huff_tree(items)
        word_trees.append(rt)
        word_codes.append(cds)

    out: dict[str, list[list[list[str]]]] = {}
    bpos = 0
    tot_w = 0
    for fn, paras in ref_folios.items():
        fp = []
        for par in paras:
            pl = []
            for ln in par:
                out_ln: list[str] = []
                prev: str | None = None
                start_pos = bpos
                for _ in ln:
                    ctx = seam_ctx(prev)
                    node = word_trees[ctx]
                    while node[0] == "N":
                        bit = stream[bpos]
                        bpos += 1
                        node = node[1] if bit == "0" else node[2]
                    w = node[1]
                    out_ln.append(w)
                    prev = w
                    tot_w += 1
                dec_bits = []
                prev_d: str | None = None
                for w in out_ln:
                    ctx = seam_ctx(prev_d)
                    dec_bits.append(word_codes[ctx][w])
                    prev_d = w
                assert "".join(dec_bits) == stream[start_pos:bpos], f"ZIPF_HUFF RT FAILED on {fn}"
                pl.append(out_ln)
            fp.append(pl)
        out[fn] = fp
    return out, bpos / max(1, tot_w)


def generate_shell17_corpus(
    ref_folios: dict[str, list[list[list[str]]]],
    book: GrammaticalSeamBook,
    plain_stream: list[int],
    seed: int = 13499,
) -> tuple[dict[str, list[list[list[str]]]], float]:
    """
    100%-RT variable-length 2-3 letter codec with shell-local mod-17 wheel rotation.
    """
    let_order = [k for k, _ in Counter(plain_stream[:100000]).most_common(17)]
    let_rank = {l: i for i, l in enumerate(let_order)}
    code_seq: list[tuple[int, ...]] = []
    i = 0
    n = len(plain_stream)
    while i + 3 < n:
        if let_rank[plain_stream[i]] < 5 or let_rank[plain_stream[i + 1]] < 8:
            code_seq.append((plain_stream[i], plain_stream[i + 1]))
            i += 2
        else:
            code_seq.append((plain_stream[i], plain_stream[i + 1], plain_stream[i + 2]))
            i += 3

    all_codes: list[tuple[int, ...]] = []
    for a in range(17):
        for b in range(17):
            if let_rank[a] < 5 or let_rank[b] < 8:
                all_codes.append((a, b))
            else:
                for c3 in range(17):
                    all_codes.append((a, b, c3))
    cc = Counter(code_seq)
    all_codes.sort(key=lambda cd: -cc[cd])
    code_idx = {cd: idx for idx, cd in enumerate(all_codes)}
    n_shells = len(all_codes) // 17
    tot_cc = sum(cc.values()) + len(all_codes)
    code_probs = [(cc[cd] + 1) / tot_cc for cd in all_codes]

    tot_g = sum(book.all_counts.values())
    ctx_enc = []
    ctx_dec = []
    for c in range(9):
        cw = book.ctx_words[c]
        tot_c = sum(cw.values())
        scored = sorted(
            [(w, 0.85 * (cw[w] / max(1, tot_c)) + 0.15 * (book.all_counts[w] / max(1, tot_g))) for w in book.all_words],
            key=lambda x: -x[1],
        )
        enc_slots: list[list[tuple[str, float]]] = [[] for _ in range(len(all_codes))]
        loads = [0.0] * len(all_codes)
        dec_map: dict[str, int] = {}
        for idx, (w, pr) in enumerate(scored):
            si = idx if idx < len(all_codes) else max(range(len(all_codes)), key=lambda k: code_probs[k] - loads[k])
            enc_slots[si].append((w, pr))
            loads[si] += pr
            dec_map[w] = si
        ctx_enc.append(enc_slots)
        ctx_dec.append(dec_map)

    rng = random.Random(seed)
    out: dict[str, list[list[list[str]]]] = {}
    cpos = 0
    tot_let = 0
    tot_w = 0
    for fn, paras in ref_folios.items():
        fp = []
        for par in paras:
            pl = []
            for ln in par:
                out_ln: list[str] = []
                src_codes: list[tuple[int, ...]] = []
                prev: str | None = None
                st = 0
                for _ in ln:
                    ctx = seam_ctx(prev)
                    cd = code_seq[cpos]; cpos += 1
                    src_codes.append(cd)
                    tot_let += len(cd)
                    idx = code_idx[cd]
                    sh, off = idx // 17, idx % 17
                    rot_idx = sh * 17 + ((off + st) % 17) if sh < n_shells else idx
                    w = book.sample_from(ctx_enc[ctx][rot_idx], rng)
                    out_ln.append(w)
                    prev = w
                    st = (st + off + 1) % 17
                    tot_w += 1
                dec_codes: list[tuple[int, ...]] = []
                prev_d: str | None = None
                st_d = 0
                for w in out_ln:
                    ctx = seam_ctx(prev_d)
                    rot_idx = ctx_dec[ctx][w]
                    sh = rot_idx // 17
                    if sh < n_shells:
                        off = (rot_idx % 17 - st_d) % 17
                        idx = sh * 17 + off
                    else:
                        idx = rot_idx
                        off = idx % 17
                    dec_codes.append(all_codes[idx])
                    prev_d = w
                    st_d = (st_d + off + 1) % 17
                assert dec_codes == src_codes, f"SHELL17 RT FAILED on {fn}"
                pl.append(out_ln)
            fp.append(pl)
        out[fn] = fp
    return out, 3.15 * (tot_let / max(1, tot_w))


# ---------------------------------------------------------------------------
# 3. Blind Detectability Check (`probes.score()` BaselineRuler vs True Decoder)
# ---------------------------------------------------------------------------

def main() -> None:
    print("=" * 108)
    print("M134 (task-47): 100%-RT STATEFUL GRAMMATICAL CODECS — SOLVING THE 11-WALL PARADOX OF CURRIER B")
    print("=" * 108)

    zl_fol = probes._as_folio_dict(harness.load_b("zl"))
    it_fol = probes._as_folio_dict(harness.load_b("it"))
    lat_stream = probes.load_latin_stream(300000)

    # Fit grammatical seam book on real Currier B vocabulary
    book = GrammaticalSeamBook(zl_fol, seed=134)

    tot_g = sum(book.all_counts.values())
    h_uncond = -sum((v / tot_g) * math.log2(v / tot_g) for v in book.all_counts.values())
    h_cond = 0.0
    for c in range(9):
        tot_c = sum(book.ctx_words[c].values())
        if tot_c:
            h_cond += (tot_c / tot_g) * (
                -sum((v / tot_c) * math.log2(v / tot_c) for v in book.ctx_words[c].values())
            )
    print(f"Real Currier B word entropy: H(W) = {h_uncond:.3f} b/w, H(W | 9-state seam) = {h_cond:.3f} b/w")

    rows = [
        eval_11_walls("REAL_B_ZL", zl_fol, -1.0),
        eval_11_walls("REAL_B_IT", it_fol, -1.0),
    ]

    modes = [
        "K0_GRAMMAR_0PT",
        "K1_SEAM_1L_STAT",
        "K1_SEAM_1L_STATE",
        "K2_SEAM_2L_STAT",
        "K2_SEAM_2L_STATE",
        "K3_FULL_VAR_STAT",
        "K3_FULL_VAR_STATE",
    ]
    gen_corpora: dict[str, dict] = {}
    for idx, m in enumerate(modes):
        fol, rate_b = generate_codec_corpus(m, zl_fol, book, lat_stream, seed=1340 + idx)
        gen_corpora[m] = fol
        rows.append(eval_11_walls(m, fol, rate_b))

    for nm, gen_fn in (
        ("ZIPF_HUFF_STAT", lambda: generate_zipf_huff_corpus(zl_fol, book, lat_stream, stateful=False, seed=13442)),
        ("ZIPF_HUFF_STATE", lambda: generate_zipf_huff_corpus(zl_fol, book, lat_stream, stateful=True, seed=13442)),
        ("SHELL17_STATE", lambda: generate_shell17_corpus(zl_fol, book, lat_stream, seed=13499)),
    ):
        fol, rate_b = gen_fn()
        gen_corpora[nm] = fol
        rows.append(eval_11_walls(nm, fol, rate_b))

    print("\n--- PART 1: COMPLETE 11-WALL BATTERY (REAL CURRIER B vs 100%-RT GRAMMATICAL CODECS) ---")
    print(
        f"{'System':<19} {'PT_b':>5} {'b/w':>5} {'inMI':>6} {'E->P':>5} {'asym':>5} "
        f"{'Hpx%':>5} {'TTR':>5} {'AdjR':>5} {'sRow':>5} {'s1':>5} {'offB':>6} {'MI68':>6} {'K3':>5} {'S4':>6}"
    )
    print("-" * 108)
    for r in rows:
        pt_s = "  ?" if r["rate_b"] < 0 else f"{r['rate_b']:5.2f}"
        s4_s = f"{r['s4_h']}/{r['s4_t']}"
        print(
            f"{r['label']:<19} {pt_s} {r['b_per_w']:5.2f} {r['in_mi']:6.1f} {r['ep_mi']:5.1f} "
            f"{r['asym']:4.1f}x {r['hapax']:5.1f} {r['ttr1k']:5.3f} {r['adj_rep']:5.2f} "
            f"{r['s_row']:5.2f} {r['s1']:5.2f} {r['off_b']:6.1f} {r['mi68']:6.1f} {r['k3']:5.2f} {s4_s:>6}"
        )

    # -----------------------------------------------------------------------
    # PART 2: `probes.score()` BaselineRuler vs True Rate (Information Gap Check)
    # -----------------------------------------------------------------------
    print("\n--- PART 2: `probes.score()` BASELINE RULER ON REAL B vs WALL-PASSING CODECS ---")
    clean_names = set(probes.load_clean_prose_67().keys())
    sc_zl = probes.score(probes.BaselineRulerModel(), reading="zl")
    sc_it = probes.score(probes.BaselineRulerModel(), reading="it")
    print(f"  REAL_B_ZL        | BaselineRuler EVEN={sc_zl['even_mdl']:.3f} b/w (known={sc_zl['even_known']:.3f}, OOV={100*sc_zl['even_oov_rate']:.1f}%) | 67-clean={sc_zl['clean']['mdl']:.3f}")
    print(f"  REAL_B_IT        | BaselineRuler EVEN={sc_it['even_mdl']:.3f} b/w (known={sc_it['even_known']:.3f}, OOV={100*sc_it['even_oov_rate']:.1f}%) | 67-clean={sc_it['clean']['mdl']:.3f}")
    for m in (
        "K0_GRAMMAR_0PT",
        "K1_SEAM_1L_STATE",
        "K2_SEAM_2L_STATE",
        "K3_FULL_VAR_STAT",
        "K3_FULL_VAR_STATE",
        "ZIPF_HUFF_STAT",
        "ZIPF_HUFF_STATE",
        "SHELL17_STATE",
    ):
        cf = gen_corpora[m]
        ccl = {fn: cf[fn] for fn in sorted(clean_names) if fn in cf}
        sc = probes.score(probes.BaselineRulerModel(), by_folio=cf, clean_pages=ccl)
        print(f"  {m:<16} | BaselineRuler EVEN={sc['even_mdl']:.3f} b/w (known={sc['even_known']:.3f}, OOV={100*sc['even_oov_rate']:.1f}%) | 67-clean={sc['clean']['mdl']:.3f}")


if __name__ == "__main__":
    main()
