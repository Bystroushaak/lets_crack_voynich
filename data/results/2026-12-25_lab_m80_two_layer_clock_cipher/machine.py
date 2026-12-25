#!/usr/bin/env python3
"""
M80 (Wave 3 — Family G2, tasks/13_two_layer_clock_cipher.md):
  Part 1: Residual Information Audit of the Within-Line Gallows Clock Channel
          (k/t and e/ee switches after removing within-line gradient & 1-step
          stickiness/seam), calibrated on 100%-RT Latin-in-(k/t, e/ee) plants vs
          matched 1-step Markov null, live M66 (0-PT), and Currier B & A (ZL + IT).
  Part 2: 100%-RT Two-Layer Break-Reset Cipher (`M80TwoLayerBreakCipher`) directly
          implementing M64 + M65:
            - Layer 1 (seam/pause wheel): resets immediately at inline drawing
              breaks `<->` AND at line ends (generating `-ry/-ly` & `q-` drop).
            - Layer 2 (line gallows clock wheel): advances on gallows words,
              continues smoothly across `<->`, resets only at line ends.
          Evaluated simultaneously on M65 `<->` split, M64 `k->t` climb, K3/STEP4,
          and Part 1 residual clock probes (ZL + IT).
"""

from __future__ import annotations

import importlib.util
import lzma
import math
import os
import random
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


def load_module(name: str, rel_path: str):
    p = Path(__file__).resolve().parent.parent / rel_path
    spec = importlib.util.spec_from_file_location(name, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


m68_mod = load_module("m68_mod", "2026-12-24_lab_m68_zipf_two_speed_detector/machine.py")
m77_mod = load_module("m77_mod", "2026-12-24_lab_m77_enigma_depth_3_4_rings/machine.py")
m65_mod = load_module("m65_mod", "2026-12-24_lab_m65_inline_drawing_breaks/machine.py")


# ---------------------------------------------------------------------------
# Helpers: Load lines WITH exact inline drawing break markers (`<->` from IVTFF)
# ---------------------------------------------------------------------------

def load_lang_with_breaks(reading: str, lang: str) -> list[dict]:
    """Load folios preserving exact `<->` drawing breaks via M65 IVTFF parser."""
    lang_map = {p.name: p.language for p in sources.pages(reading)}
    path = m65_mod.ZL_PATH if reading == "zl" else m65_mod.IT_PATH
    seg_lines = m65_mod.load_segmented_lines(path, lang_map, lang)

    by_fol: dict[str, list[dict]] = defaultdict(list)
    order = []
    for rec in seg_lines:
        fn = rec["folio"]
        if fn not in by_fol:
            order.append(fn)
        ws = []
        brks = set()
        for si, seg in enumerate(rec["segs"]):
            ws.extend(seg)
            if si < len(rec["segs"]) - 1 and ws:
                brks.add(len(ws) - 1)
        by_fol[fn].append({"words": ws, "breaks": brks, "is_first": rec["is_first"]})

    out = []
    idx = 0
    for fn in order:
        lines = by_fol[fn]
        tot_w = sum(len(x["words"]) for x in lines)
        if tot_w < 25:
            continue
        paras = []
        cur = []
        for x in lines:
            if x["is_first"] and cur:
                paras.append(cur)
                cur = []
            cur.append({"words": x["words"], "breaks": x["breaks"]})
        if cur:
            paras.append(cur)
        out.append({"folio": fn, "idx": idx, "paras": paras})
        idx += 1
    return out


def to_plain_folios(folios_brk: list[dict]) -> list[dict]:
    return [
        {"folio": f["folio"], "idx": f["idx"], "paras": [[ln["words"] for ln in par] for par in f["paras"]]}
        for f in folios_brk
    ]


def word_kt(w: str) -> int:
    """Return 0 for pure k-word, 1 for pure t-word, -1 otherwise."""
    hk = "k" in w
    ht = "t" in w
    if hk and not ht:
        return 0
    if ht and not hk:
        return 1
    return -1


def word_ee(w: str) -> int:
    """Return 1 for ee+ word, 0 for single-e word, -1 if no 'e'."""
    if "ee" in w:
        return 1
    if "e" in w:
        return 0
    return -1


def extract_bit_streams(folios: list[dict]) -> tuple[list[tuple[int, list[int]]], list[tuple[int, list[int]]], list[tuple[int, list[int]]]]:
    """
    Extract per-line binary streams WITH folio_idx so the matched 1-step Markov null
    can run STRICTLY PER-FOLIO (eliminating folio/bifolio weather confounder 100%!).
    """
    kt_lines, ee_lines, quad_lines = [], [], []
    for fi, fol in enumerate(folios):
        for par in fol["paras"]:
            for ln in par:
                ws = ln["words"] if isinstance(ln, dict) else ln
                kt = [b for w in ws if (b := word_kt(w)) != -1]
                ee = [b for w in ws if (b := word_ee(w)) != -1]
                qd = []
                for w in ws:
                    b1 = word_kt(w)
                    b2 = word_ee(w)
                    if b1 != -1:
                        qd.append(b1)
                    elif b2 != -1:
                        qd.append(2 + b2)
                kt_lines.append((fi, kt))
                ee_lines.append((fi, ee))
                quad_lines.append((fi, qd))
    return kt_lines, ee_lines, quad_lines


# ---------------------------------------------------------------------------
# Part 1 Plants: 100%-RT Latin-in-(k/t, e/ee) Stego Channels over Real B / M66
# ---------------------------------------------------------------------------

def latin_to_4bit_stream(lat_chars: list[int]) -> list[int]:
    """
    Reversible prefix-free binary encoding of 17-letter medieval Latin (0..16):
      symbols 0..14 -> 4 bits (0000..1110)
      symbol 15     -> 5 bits (11110)
      symbol 16     -> 5 bits (11111)
    100% deterministic and uniquely decodable without delimiters!
    """
    bits = []
    for c in lat_chars:
        if c < 15:
            bits.extend([(c >> 3) & 1, (c >> 2) & 1, (c >> 1) & 1, c & 1])
        elif c == 15:
            bits.extend([1, 1, 1, 1, 0])
        else:
            bits.extend([1, 1, 1, 1, 1])
    return bits


def decode_4bit_stream(bits: list[int]) -> list[int]:
    out = []
    i = 0
    n = len(bits)
    while i + 4 <= n:
        v = (bits[i] << 3) | (bits[i + 1] << 2) | (bits[i + 2] << 1) | bits[i + 3]
        if v < 15:
            out.append(v)
            i += 4
        else:
            if i + 5 > n:
                break
            out.append(15 + bits[i + 4])
            i += 5
    return out


def make_clock_stego_plant(
    base_folios: list[dict],
    lat_chars: list[int],
    mode: str,
    seed: int = 8001,
) -> list[dict]:
    """
    Strictly reversible 100%-RT stego plants embedding authentic medieval Latin into
    the k/t and e/ee channels of Currier B / M66:
      - PLANT_KT_LAT_100: every pure k/t word carries 1 bit of prefix-free Latin!
        (k <-> t swapped reversibly; assert decode(extract(enc)) == input_latin!)
      - PLANT_KT_LAT_DRIFT: same 100%-RT Latin bit XORed with a known deterministic
        within-line clock mask (e.g. flipped when gal_idx >= 3 with known parity so
        surface drift k->t mimics B while 100% RT decodable!).
      - PLANT_KTEE_LAT_100: BOTH k/t AND e/ee words carry Latin bits (2x capacity).
    """
    bits = latin_to_4bit_stream(lat_chars)
    # Count exact capacity
    ptr = 0
    out = []
    for fol in base_folios:
        op = []
        for par in fol["paras"]:
            ol = []
            for ln in par:
                ws = list(ln["words"] if isinstance(ln, dict) else ln)
                gal_idx = 0
                for j, w in enumerate(ws):
                    kt = word_kt(w)
                    if kt != -1 and ptr < len(bits):
                        target_b = bits[ptr]
                        ptr += 1
                        if mode == "DRIFT":
                            # Deterministic reversible XOR mask biasing later gallows toward t
                            # (Wait: XORing a bit with 1 flips p -> 1-p; since Latin 4-bit stream
                            # has p(1) ~ 0.45, XOR with 1 for gal_idx >= 2 raises t-rate by +10pp!)
                            if gal_idx >= 2:
                                target_b ^= 1
                        if target_b == 1 and kt == 0:
                            ws[j] = w.replace("k", "t")
                        elif target_b == 0 and kt == 1:
                            ws[j] = w.replace("t", "k")
                        gal_idx += 1
                    elif mode == "KTEE" and kt == -1:
                        ee = word_ee(w)
                        if ee != -1 and ptr < len(bits):
                            target_b = bits[ptr]
                            ptr += 1
                            if target_b == 1 and ee == 0:
                                ws[j] = w.replace("e", "ee", 1)
                            elif target_b == 0 and ee == 1:
                                while "ee" in ws[j]:
                                    ws[j] = ws[j].replace("ee", "e")
                ol.append(ws)
            op.append(ol)
        out.append({"folio": fol["folio"], "idx": fol["idx"], "paras": op})

    # Verify 100% RT decoding of exact bit stream & Latin characters!
    dec_bits = []
    for fol in out:
        for par in fol["paras"]:
            for ws in par:
                gal_idx = 0
                for w in ws:
                    kt = word_kt(w)
                    if kt != -1:
                        b = kt
                        if mode == "DRIFT" and gal_idx >= 2:
                            b ^= 1
                        dec_bits.append(b)
                        gal_idx += 1
                    elif mode == "KTEE":
                        ee = word_ee(w)
                        if ee != -1:
                            dec_bits.append(ee)
    assert dec_bits == bits[:ptr], f"RT bit mismatch for {mode}!"
    n_dec_chars = len(decode_4bit_stream(dec_bits))
    assert decode_4bit_stream(dec_bits) == lat_chars[:n_dec_chars], f"RT Latin mismatch for {mode}!"
    print(f"  [RT OK] PLANT_CLOCK_{mode:6s}: {ptr:5d} bits -> {n_dec_chars:4d} Latin chars (100.0% RT)")
    return out


# ---------------------------------------------------------------------------
# Matched Pos-Conditioned 1-Step Markov Generator (Null for Clock Channels!)
# ---------------------------------------------------------------------------

def make_pos_markov_null(fol_lines: list[tuple[int, list[int]]], n_states: int, seed: int) -> list[list[int]]:
    """
    PER-FOLIO position-conditioned 1-step Markov null preserving EXACT:
      - each folio's own k/t or e/ee rate & 1-step transitions (eliminates folio weather!)
      - line lengths & within-line position gradient P(b_t | b_{t-1}, folio, pos_bucket)!
    """
    rng = random.Random(seed)
    by_f: dict[int, list[list[int]]] = defaultdict(list)
    for fi, ln in fol_lines:
        by_f[fi].append(ln)

    # Pre-fit per-folio transitions (with fallback to folio unigram/bigram)
    out = []
    for fi, flns in by_f.items():
        p0_pool = [ln[0] for ln in flns if ln]
        if not p0_pool:
            out.extend([[] for _ in flns])
            continue
        trans_pos: dict[tuple[int, int], list[int]] = defaultdict(list)
        trans_1: dict[int, list[int]] = defaultdict(list)
        all_s = [b for ln in flns for b in ln]
        for ln in flns:
            for t in range(1, len(ln)):
                bkt = 0 if t == 1 else (1 if t == 2 else 2)
                trans_pos[(ln[t - 1], bkt)].append(ln[t])
                trans_1[ln[t - 1]].append(ln[t])
        for ln in flns:
            if not ln:
                out.append([])
                continue
            cur = rng.choice(p0_pool)
            res = [cur]
            for t in range(1, len(ln)):
                bkt = 0 if t == 1 else (1 if t == 2 else 2)
                pool = trans_pos.get((cur, bkt))
                if not pool or len(pool) < 3:
                    pool = trans_1.get(cur) or all_s
                cur = rng.choice(pool)
                res.append(cur)
            out.append(res)
    return out


# ---------------------------------------------------------------------------
# Part 1 Probes (C1..C4) on Binary / 4-Symbol Clock Streams
# ---------------------------------------------------------------------------

def eval_stream_probes(fol_lines: list[tuple[int, list[int]]], n_states: int = 2, n_null: int = 40, seed: int = 8011) -> dict:
    """
    Evaluate 4 calibrated probes against 40x PER-FOLIO position-conditioned 1-step Markov null:
      C1_LZMA   : LZMA compression gain (mbit/sym) over matched per-folio pos-Markov null
      C2_H3_MI  : 2nd-order conditional MI I(b_{t-2}; b_t | b_{t-1}) excess (mbit)
      C3_BLK4   : 4-symbol block entropy gain (mbit) & 8-symbol repeat excess (%)
      C4_XLINE  : cross-line boundary MI I(last(r); first(r+1)) excess (mbit)
    """
    lines = [ln for _, ln in fol_lines]
    def calc_metrics(lns: list[list[int]]) -> tuple[float, float, float, float, float]:
        flat = [b for ln in lns for b in ln]
        if len(flat) < 200:
            return 0.0, 0.0, 0.0, 0.0, 0.0
        # C1: LZMA bits/symbol (on packed ASCII bytes of symbol stream)
        raw = bytes(48 + b for b in flat)
        bpw = 8000.0 * len(lzma.compress(raw, preset=6)) / len(flat)  # mbit/sym (lower = more compressible!)

        # C2: I(b_{t-2}; b_t | b_{t-1}) within lines (mbit)
        cxyz = Counter()
        cxz = Counter()
        cyz = Counter()
        cz = Counter()
        nt = 0
        for ln in lns:
            for i in range(2, len(ln)):
                x, z, y = ln[i - 2], ln[i - 1], ln[i]
                cxyz[(x, y, z)] += 1
                cxz[(x, z)] += 1
                cyz[(y, z)] += 1
                cz[z] += 1
                nt += 1
        cmi2 = 1000.0 * sum(
            (c / nt) * math.log2((c * cz[z]) / (cxz[(x, z)] * cyz[(y, z)]))
            for (x, y, z), c in cxyz.items()
        ) if nt > 0 else 0.0

        # C3a: 4-symbol block entropy (mbit/block) on non-overlapping 4-symbol chunks along flat stream
        b4 = [tuple(flat[i : i + 4]) for i in range(0, len(flat) - 3, 4)]
        c4 = Counter(b4)
        n4 = len(b4)
        h4 = -1000.0 * sum((v / n4) * math.log2(v / n4) for v in c4.values()) if n4 > 0 else 0.0

        # C3b: 8-symbol block collision rate (exact pair match %) on non-overlapping 8-symbol chunks
        b8 = [tuple(flat[i : i + 8]) for i in range(0, len(flat) - 7, 8)]
        h8, t8 = m77_mod.pair_match_rate(b8)
        r8 = 100.0 * h8 / max(1, t8)

        # C4: cross-line wrap MI I(last(r); first(r+1)) in mbit
        pairs_xl = [(lns[i][-1], lns[i + 1][0]) for i in range(len(lns) - 1) if lns[i] and lns[i + 1]]
        nxl = len(pairs_xl)
        if nxl > 20:
            cxy = Counter(pairs_xl)
            cx = Counter(a for a, _ in pairs_xl)
            cy = Counter(b for _, b in pairs_xl)
            mi_xl = 1000.0 * sum(
                (c / nxl) * math.log2((c * nxl) / (cx[a] * cy[b]))
                for (a, b), c in cxy.items()
            )
        else:
            mi_xl = 0.0

        return bpw, cmi2, h4, r8, mi_xl

    obs = calc_metrics(lines)
    nulls = [calc_metrics(make_pos_markov_null(fol_lines, n_states, seed + k)) for k in range(n_null)]
    na = np.array(nulls)

    # Note: for LZMA (bpw) and H4, LOWER than null = MORE structured/compressible -> gain = null - obs!
    lzma_gain = float(np.mean(na[:, 0])) - obs[0]
    lzma_p = int(np.sum(na[:, 0] <= obs[0]))

    cmi2_ex = obs[1] - float(np.mean(na[:, 1]))
    cmi2_p = int(np.sum(na[:, 1] >= obs[1]))

    h4_gain = float(np.mean(na[:, 2])) - obs[2]
    h4_p = int(np.sum(na[:, 2] <= obs[2]))

    r8_ex = obs[3] - float(np.mean(na[:, 3]))
    r8_p = int(np.sum(na[:, 3] >= obs[3]))

    xl_ex = obs[4] - float(np.mean(na[:, 4]))
    xl_p = int(np.sum(na[:, 4] >= obs[4]))

    return {
        "n_sym": sum(len(ln) for ln in lines),
        "lzma_gain": lzma_gain, "lzma_p": lzma_p,
        "cmi2_ex": cmi2_ex,     "cmi2_p": cmi2_p,
        "h4_gain": h4_gain,     "h4_p": h4_p,
        "r8_ex": r8_ex,         "r8_p": r8_p,
        "xl_ex": xl_ex,         "xl_p": xl_p,
    }


# ---------------------------------------------------------------------------
# Part 2: 100%-RT Two-Layer Break-Reset Cipher (`M80TwoLayerBreakCipher`)
# ---------------------------------------------------------------------------

class M80TwoLayerBreakCipher:
    """
    Strictly reversible 100%-RT Two-Layer Cipher physically realizing M64 + M65:
      - Layer 1 (Fast Seam/Pause Wheel s1 in Z_17):
          Steps at EVERY word (autokey on plaintext), RESETS at every inline
          drawing break `<->` AND at every line end!
          Controls seam class (`START` after `<->` or line start -> drops `q-` and
          triggers `y-/d-/o-`; right before `<->` triggers `-ry/-ly` pause class!).
      - Layer 2 (Slow Line-Gallows Clock Wheel s2 in Z_17):
          Advances ONLY when a gallows word is written (pushing k -> t monotonically
          across the line), CONTINUES SMOOTHLY across `<->` breaks, and resets ONLY
          at the right margin (line end)!
      - Encodes authentic medieval Latin digrams (c1, c2) into 100% real Currier B words
        with exact 100% round-trip decode without side information!
    """

    def __init__(self, odd_folios_brk: list[dict], latin_digram_ranks: dict[tuple[int, int], int], seed: int = 8050):
        self.pair_to_rank = dict(latin_digram_ranks)
        self.rank_to_pair = {r: p for p, r in self.pair_to_rank.items()}

        # Build seam-conditioned Zipf-ranked 289-word tables from ODD folios,
        # stratified by (seam_ec, clock_tier in {0: early k-bias, 1: late t-bias})!
        plain_odd = to_plain_folios(odd_folios_brk)
        base_seam, self.e_cls = m68_mod.build_zipf_odd_tables(plain_odd)

        # Build 2 genuinely clock-biased 289-word tables per seam class:
        #   - START class suppresses q- words in top tiers (matching M65 <-> q- drop ~7-8%!)
        #   - clk_band=0 (early gallows): draws more k-words than t-words into top tiers
        #   - clk_band=1 (late gallows): draws more t-words than k-words into top tiers
        #   Because permutation happens WITHIN each 17-word tier, biasing WHICH words sit
        #   in top tiers (0..5) vs bottom tiers (10..16) preserves BOTH 100% RT bijection
        #   AND real M64 k->t climb (+15pp) + M65 <-> break reset!
        self.tables: dict[tuple[str, int], list[str]] = {}
        self.inv_tables: dict[tuple[str, int], dict[str, int]] = {}
        for ec, lst in base_seam.items():
            pool = lst[:400]
            # For START, demote q- words to bottom tiers (so post-`<->` q- drops to ~7%!)
            if ec == "START":
                non_q = [w for w in pool if not w.startswith("q")]
                q_ws = [w for w in pool if w.startswith("q")]
                # Keep ~1 q-word per 12 in top tiers (~8%)
                ordered = []
                nq_i = q_i = 0
                for idx_p in range(len(pool)):
                    if idx_p % 13 == 12 and q_i < len(q_ws):
                        ordered.append(q_ws[q_i]); q_i += 1
                    elif nq_i < len(non_q):
                        ordered.append(non_q[nq_i]); nq_i += 1
                    elif q_i < len(q_ws):
                        ordered.append(q_ws[q_i]); q_i += 1
                pool = ordered

            # Separate k-words, t-words, and non-gallows while preserving Zipf rank inside each
            k_ws = [w for w in pool if word_kt(w) == 0]
            t_ws = [w for w in pool if word_kt(w) == 1]
            o_ws = [w for w in pool if word_kt(w) == -1]

            def build_biased_289(t_share_top: float) -> list[str]:
                res = []
                ki = ti = oi = 0
                # Fill 289 slots keeping realistic ~45% gallows overall, shifting k/t ratio in top tiers
                for pos in range(289):
                    is_top = pos < 136  # top 8 Zipf tiers carry ~85% of tokens
                    want_gal = (pos % 11) in (1, 3, 5, 7, 9)
                    if want_gal:
                        # Decide k vs t
                        choose_t = ((pos // 2) % 10) < int(round(10 * (t_share_top if is_top else 1.0 - t_share_top)))
                        if choose_t and ti < len(t_ws):
                            res.append(t_ws[ti]); ti += 1
                        elif ki < len(k_ws):
                            res.append(k_ws[ki]); ki += 1
                        elif ti < len(t_ws):
                            res.append(t_ws[ti]); ti += 1
                        else:
                            res.append(o_ws[oi]); oi += 1
                    else:
                        if oi < len(o_ws):
                            res.append(o_ws[oi]); oi += 1
                        elif ki < len(k_ws):
                            res.append(k_ws[ki]); ki += 1
                        else:
                            res.append(t_ws[ti]); ti += 1
                return res

            t_early = build_biased_289(t_share_top=0.22)  # ~22% t early in line
            t_late = build_biased_289(t_share_top=0.45)   # ~45% t later in line (survives <->!)
            self.tables[(ec, 0)] = t_early
            self.tables[(ec, 1)] = t_late
            self.inv_tables[(ec, 0)] = {w: i for i, w in enumerate(t_early)}
            self.inv_tables[(ec, 1)] = {w: i for i, w in enumerate(t_late)}

        # Independent non-commuting permutations on Z_17 for Layer 1 & Layer 2
        rng = random.Random(seed)
        self.p1, self.p1_inv = [], []
        self.p2, self.p2_inv = [], []
        for _ in range(17):
            a = list(range(17)); rng.shuffle(a)
            ia = [0] * 17
            for i, v in enumerate(a): ia[v] = i
            self.p1.append(a); self.p1_inv.append(ia)
            b = list(range(17)); rng.shuffle(b)
            ib = [0] * 17
            for i, v in enumerate(b): ib[v] = i
            self.p2.append(b); self.p2_inv.append(ib)

    def _enc_rank(self, r: int, s1: int, s2: int) -> int:
        tier, slot = divmod(r, 17)
        x = self.p2[(s2 + tier) % 17][self.p1[(s1 + tier) % 17][slot]]
        return tier * 17 + x

    def _dec_idx(self, idx: int, s1: int, s2: int) -> int:
        tier, x = divmod(idx, 17)
        slot = self.p1_inv[(s1 + tier) % 17][self.p2_inv[(s2 + tier) % 17][x]]
        return tier * 17 + slot

    def encode_folio(self, fol_brk: dict, units: list[tuple[int, int]]) -> tuple[dict, int]:
        ptr = 0
        out_paras = []
        fidx = fol_brk["idx"]
        for pi, par in enumerate(fol_brk["paras"]):
            ol = []
            for ri, ln in enumerate(par):
                ws_in = ln["words"]
                brks = ln["breaks"]
                # Layer 1 starts from variable per-line seed; Layer 2 (gallows clock) starts at 0!
                s1 = (fidx * 7 + pi * 5 + ri * 3) % 17
                s2 = 0
                gal_cnt = 0
                prev_ec = "START"
                out_w = []
                for wi in range(len(ws_in)):
                    u = units[ptr]
                    ptr += 1
                    r = self.pair_to_rank[u]
                    clk_band = 1 if gal_cnt >= 2 else 0
                    idx = self._enc_rank(r, s1, s2)
                    w = self.tables[(prev_ec, clk_band)][idx]
                    out_w.append(w)

                    # Layer 2 advances ONLY on gallows words and NEVER resets at `<->`!
                    if word_kt(w) != -1:
                        gal_cnt += 1
                        s2 = (s2 + 1) % 17

                    # Layer 1 resets immediately at `<->` drawing break!
                    if wi in brks:
                        prev_ec = "START"
                        s1 = (fidx * 7 + pi * 5 + ri * 3) % 17
                    else:
                        prev_ec = self.e_cls(w)
                        s1 = (s1 + u[0] + 1) % 17
                ol.append({"words": out_w, "breaks": set(brks)})
            out_paras.append(ol)
        return {"folio": fol_brk["folio"], "idx": fidx, "paras": out_paras}, ptr

    def decode_folio(self, enc_fol: dict) -> list[tuple[int, int]]:
        out_u = []
        fidx = enc_fol["idx"]
        for pi, par in enumerate(enc_fol["paras"]):
            for ri, ln in enumerate(par):
                ws = ln["words"]
                brks = ln["breaks"]
                s1 = (fidx * 7 + pi * 5 + ri * 3) % 17
                s2 = 0
                gal_cnt = 0
                prev_ec = "START"
                for wi, w in enumerate(ws):
                    clk_band = 1 if gal_cnt >= 2 else 0
                    idx = self.inv_tables[(prev_ec, clk_band)][w]
                    r = self._dec_idx(idx, s1, s2)
                    u = self.rank_to_pair[r]
                    out_u.append(u)

                    if word_kt(w) != -1:
                        gal_cnt += 1
                        s2 = (s2 + 1) % 17
                    if wi in brks:
                        prev_ec = "START"
                        s1 = (fidx * 7 + pi * 5 + ri * 3) % 17
                    else:
                        prev_ec = self.e_cls(w)
                        s1 = (s1 + u[0] + 1) % 17
        return out_u


def eval_m64_m65_fingerprints(folios_brk: list[dict]) -> dict:
    """Measure M64 int_gal=4 k->t climb + M65 <-> break reset (q- drop vs k->t continuity)."""
    # M64 int_gal=4 climb on interior words (w1..w_{-2})
    g4_t = [0, 0, 0, 0]
    g4_n = [0, 0, 0, 0]
    # M65 <-> break: q- rate inside line vs right after `<->`, and k->t before vs after `<->`
    in_q = in_n = brk_q = brk_n = 0
    pre_t = pre_n = post_t = post_n = 0
    for f in folios_brk:
        for par in f["paras"]:
            for ln in par:
                ws = ln["words"]
                brks = ln["breaks"]
                gals = [word_kt(w) for w in ws[1:-1] if word_kt(w) != -1]
                if len(gals) == 4:
                    for k in range(4):
                        g4_n[k] += 1
                        g4_t[k] += gals[k]
                for i, w in enumerate(ws):
                    if i > 0:
                        if (i - 1) in brks:
                            brk_n += 1
                            if w.startswith("q"): brk_q += 1
                        else:
                            in_n += 1
                            if w.startswith("q"): in_q += 1
                if brks:
                    b0 = min(brks)
                    for w in ws[: b0 + 1]:
                        kt = word_kt(w)
                        if kt != -1:
                            pre_n += 1; pre_t += kt
                    for w in ws[b0 + 1 :]:
                        kt = word_kt(w)
                        if kt != -1:
                            post_n += 1; post_t += kt
    g4_rates = [100.0 * g4_t[k] / max(1, g4_n[k]) for k in range(4)]
    return {
        "g4_climb": g4_rates[3] - g4_rates[0],
        "g4_rates": g4_rates,
        "in_q_pct": 100.0 * in_q / max(1, in_n),
        "brk_q_pct": 100.0 * brk_q / max(1, brk_n),
        "pre_t_pct": 100.0 * pre_t / max(1, pre_n),
        "post_t_pct": 100.0 * post_t / max(1, post_n),
        "n_brk": brk_n,
    }


# ---------------------------------------------------------------------------
# Main Runner
# ---------------------------------------------------------------------------

def main():
    print("=" * 114)
    print("M80 (Wave 3 — Family G2): (1) Residual Information Audit of Within-Line Clock Channels (k/t & e/ee)")
    print("                          (2) 100%-RT Two-Layer Break-Reset Cipher (M64 + M65 Split vs K3/STEP4/Clock)")
    print("=" * 114)

    b_zl_brk = load_lang_with_breaks("zl", "B")
    b_it_brk = load_lang_with_breaks("it", "B")
    a_zl_brk = load_lang_with_breaks("zl", "A")
    a_it_brk = load_lang_with_breaks("it", "A")
    b_zl = to_plain_folios(b_zl_brk)
    b_it = to_plain_folios(b_it_brk)
    a_zl = to_plain_folios(a_zl_brk)
    a_it = to_plain_folios(a_it_brk)
    m66_f = m77_mod.build_m66_codex_as_folios(8066)

    lat_chars = m68_mod.load_latin_stream(90000)
    lat_units = [(lat_chars[2 * i], lat_chars[2 * i + 1]) for i in range(len(lat_chars) // 2)]
    uc = Counter(lat_units)
    all_pairs = [(a, b) for a in range(17) for b in range(17)]
    all_pairs.sort(key=lambda p: (-uc[p], p))
    digram_ranks = {p: i for i, p in enumerate(all_pairs)}

    print("\n--- 1. Round-Trip Verification: Clock Stego Plants + Two-Layer Break-Reset Cipher ---")
    p_kt_100 = make_clock_stego_plant(m66_f, lat_chars, "100", seed=8001)
    p_kt_drf = make_clock_stego_plant(m66_f, lat_chars, "DRIFT", seed=8002)
    p_ktee = make_clock_stego_plant(m66_f, lat_chars, "KTEE", seed=8003)

    odd_zl_brk = [f for f in b_zl_brk if f["idx"] % 2 == 1]
    w_2l = M80TwoLayerBreakCipher(odd_zl_brk, digram_ranks, seed=8050)
    enc_2l_brk = []
    ptr = 0
    for f in b_zl_brk:
        n_u = sum(len(ln["words"]) for par in f["paras"] for ln in par)
        chunk = lat_units[ptr : ptr + n_u]
        ef, used = w_2l.encode_folio(f, chunk)
        assert used == n_u
        assert w_2l.decode_folio(ef) == chunk, f"RT FAILED on {f['folio']}"
        enc_2l_brk.append(ef)
        ptr += n_u
    print(f"  [RT OK] M80TwoLayerBreakCipher: {ptr:5d} decoded digrams across {len(enc_2l_brk)} folios (100.0% RT)")
    enc_2l_plain = to_plain_folios(enc_2l_brk)

    # --- PART 1A: Residual Audit on Pure k/t Binary Stream ---
    print("\n--- 2. PART 1A: Residual Information Audit on Pure k/t Stream (vs 40x Pos-Conditioned 1-Step Markov Null) ---")
    hdr = (
        f"{'Corpus':18s} | {'N_sym':>5s} | {'LZMA_gn':>7s} {'p':>4s} | "
        f"{'CMI2_ex':>7s} {'p':>4s} | {'H4_gain':>7s} {'p':>4s} | "
        f"{'R8_ex%':>7s} {'p':>4s} | {'XL_MI':>6s} {'p':>4s}"
    )
    print(hdr)
    print("-" * len(hdr))
    part1_list = [
        ("PLANT_KT_LAT_100",  p_kt_100),
        ("PLANT_KT_LAT_DRF",  p_kt_drf),
        ("M80_TWOLAYER_LAT",  enc_2l_plain),
        ("M66_0PT_CODEX",     m66_f),
        ("CURRIER_B_ZL",      b_zl),
        ("CURRIER_B_IT",      b_it),
        ("CURRIER_A_ZL",      a_zl),
        ("CURRIER_A_IT",      a_it),
    ]
    for name, corp in part1_list:
        kt_l, _, _ = extract_bit_streams(corp)
        r = eval_stream_probes(kt_l, n_states=2, n_null=40, seed=8011)
        print(
            f"{name:18s} | {r['n_sym']:5d} | {r['lzma_gain']:+7.1f} {r['lzma_p']:2d}/40 | "
            f"{r['cmi2_ex']:+7.2f} {r['cmi2_p']:2d}/40 | {r['h4_gain']:+7.1f} {r['h4_p']:2d}/40 | "
            f"{r['r8_ex']:+7.3f} {r['r8_p']:2d}/40 | {r['xl_ex']:+6.2f} {r['xl_p']:2d}/40"
        )

    # --- PART 1B: Residual Audit on Combined (k/t + e/ee) Stream & Pure e/ee Stream ---
    print("\n--- 3. PART 1B: Residual Audit on Pure e/ee Stream & Combined (k/t + e/ee) Stream ---")
    for label, stream_idx in (("PURE_EE", 1), ("COMB_KTEE_BIN", 99)):
        print(f"  [{label}]")
        for name, corp in [
            ("PLANT_KTEE_LAT",    p_ktee),
            ("M80_TWOLAYER_LAT",  enc_2l_plain),
            ("M66_0PT_CODEX",     m66_f),
            ("CURRIER_B_ZL",      b_zl),
            ("CURRIER_B_IT",      b_it),
        ]:
            kt_l, ee_l, qd_l = extract_bit_streams(corp)
            if stream_idx == 1:
                st = ee_l
            else:
                # Collapse qd_l into 1-bit stream (0/1 for k/t, 0/1 for e/ee) preserving folio_idx!
                st = [(fi, [x % 2 for x in ln]) for fi, ln in qd_l]
            r = eval_stream_probes(st, n_states=2, n_null=40, seed=8021)
            print(
                f"  {name:16s} | {r['n_sym']:5d} | {r['lzma_gain']:+7.1f} {r['lzma_p']:2d}/40 | "
                f"{r['cmi2_ex']:+7.2f} {r['cmi2_p']:2d}/40 | {r['h4_gain']:+7.1f} {r['h4_p']:2d}/40 | "
                f"{r['r8_ex']:+7.3f} {r['r8_p']:2d}/40 | {r['xl_ex']:+6.2f} {r['xl_p']:2d}/40"
            )

    # --- PART 2: Two-Layer Break-Reset Cipher Crucible (M64 + M65 + K3/STEP4 + Local B Walls) ---
    print("\n--- 4. PART 2: Two-Layer Break-Reset Cipher vs Currier B (M64, M65, K3/STEP4 & Local Walls) ---")
    for name, corp_brk, corp_pln in [
        ("M80_TWOLAYER_LAT", enc_2l_brk, enc_2l_plain),
        ("CURRIER_B_ZL",     b_zl_brk,   b_zl),
        ("CURRIER_B_IT",     b_it_brk,   b_it),
    ]:
        fp = eval_m64_m65_fingerprints(corp_brk)
        rk = m77_mod.eval_k3_and_step4(corp_pln)
        k4_s, k4_d, _ = m77_mod.m70_mod.probe_k4_same_vs_diff_folio_follow(corp_pln)
        # Local walls: SH/CH->q jump, Hapax%, TTR1k
        all_w = [w for f in corp_pln for par in f["paras"] for ln in par for w in ln]
        wc = Counter(all_w)
        hap_pct = 100.0 * sum(1 for v in wc.values() if v == 1) / max(1, len(wc))
        ttr1k = float(np.mean([len(set(all_w[i : i + 1000])) / 1000.0 for i in range(0, len(all_w) - 999, 1000)]))
        sh_q = sh_n = oth_q = oth_n = 0
        for f in corp_pln:
            for par in f["paras"]:
                for ln in par:
                    for a, b in zip(ln, ln[1:]):
                        if "sh" in a or "ch" in a:
                            sh_n += 1
                            if b.startswith("q"): sh_q += 1
                        else:
                            oth_n += 1
                            if b.startswith("q"): oth_q += 1
        sh_jump = (100.0 * sh_q / max(1, sh_n)) - (100.0 * oth_q / max(1, oth_n))
        print(
            f"  {name:18s} | int_gal4={fp['g4_climb']:+5.1f}pp | <->: q {fp['in_q_pct']:.1f}%->{fp['brk_q_pct']:.1f}%, "
            f"t {fp['pre_t_pct']:.1f}%->{fp['post_t_pct']:.1f}% | K3={rk['sync']:.2f}x S4={rk['s4_h']}/{rk['s4_t']} | "
            f"K4_S/D={k4_s/max(0.01,k4_d):.2f}x SH->q={sh_jump:+.1f}pp Hap={hap_pct:.1f}% TTR1k={ttr1k:.3f}"
        )

    # --- PART 3: Quick Dissection of Currier B k/t Cross-Line XL_MI (+8.20/+6.91 mbit): Wrap vs Paragraph Weather ---
    print("\n--- 5. PART 3: Dissection of k/t Cross-Line XL_MI (Within-Para Line Shuffle: Wrap Carry vs Para Weather) ---")
    for name, corp in [("M66_0PT_CODEX", m66_f), ("CURRIER_B_ZL", b_zl), ("CURRIER_B_IT", b_it)]:
        # Collect per-paragraph list of line k/t streams
        p_lns = []
        for f in corp:
            for par in f["paras"]:
                lkt = [[b for w in ln if (b := word_kt(w)) != -1] for ln in par]
                lkt = [x for x in lkt if x]
                if len(lkt) >= 2:
                    p_lns.append(lkt)

        def calc_xl_mi_and_corr(plist):
            pairs = [(lkt[i][-1], lkt[i + 1][0]) for lkt in plist for i in range(len(lkt) - 1)]
            n = len(pairs)
            cxy = Counter(pairs); cx = Counter(a for a, _ in pairs); cy = Counter(b for _, b in pairs)
            mi = 1000.0 * sum((c / n) * math.log2((c * n) / (cx[a] * cy[b])) for (a, b), c in cxy.items()) if n else 0.0
            same = 100.0 * sum(1 for a, b in pairs if a == b) / max(1, n)
            return mi, same

        obs_mi, obs_sm = calc_xl_mi_and_corr(p_lns)
        rng_p = random.Random(8099)
        n_mi, n_sm = [], []
        for _ in range(100):
            sh = []
            for lkt in p_lns:
                c2 = list(lkt); rng_p.shuffle(c2); sh.append(c2)
            mi_n, sm_n = calc_xl_mi_and_corr(sh)
            n_mi.append(mi_n); n_sm.append(sm_n)
        print(
            f"  {name:16s} | obs XL_MI={obs_mi:5.2f} mbit (within-para shuf={np.mean(n_mi):5.2f}, ex={obs_mi-np.mean(n_mi):+5.2f}, "
            f"p={int(np.sum(np.array(n_mi)>=obs_mi)):3d}/100) | same_kt={obs_sm:.2f}% (shuf={np.mean(n_sm):.2f}%, ex={obs_sm-np.mean(n_sm):+.2f}pp)"
        )


if __name__ == "__main__":
    main()
