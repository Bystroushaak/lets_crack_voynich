#!/usr/bin/env python3
"""
M77 (Family F6): Enigma "In Depth" Cryptanalysis of 3-Ring & 4-Ring Rotating
Ciphers with Paragraph Reset or Partial Line Reset (100% RT, 100% Real B Words).

Hypothesis (RemoteFox 2026-12-24):
  1. 3 or 4 rotating rings (17^3 = 4,913 to 17^4 = 83,521 states) dilute random
     same-folio state collisions below K3/STEP4 Turing sync threshold.
  2. To prevent catastrophic avalanche errors under candlelight, the scribe
     resets ALL or PART of the ring setting at paragraph or line boundaries
     (while 1-2 slow rings may carry across paragraph/folio).
  3. Direct cryptanalytic trade-off ("Enigma in depth"):
     - Paragraph reset aligns paragraphs at para_pos = 1..15 (excl. t=0 p/f).
     - Partial line reset (fast rings reset per line, slow ring shared within
       paragraph/folio or adjacent lines r, r+1) aligns body lines in depth
       at col = 0..4 (both inside w1..w4 AND via DiD on col 0->1 vs 3->4).

Calibrated against:
  - 7 100%-RT 3/4-ring Latin plants (A1/A2/A3 para reset, B1/B2/B3 partial line
    reset, C full continuous 4-ring ceiling)
  - 2 matched 0-plaintext nulls (M77_NULL_SHUF_C, M77_NULL_SHUF_B1)
  - Live 0-plaintext codex baseline M66Unified21CodexWheel (real w0/FIRST/para)
  - Currier B on BOTH transcriptions (ZL + IT).
"""

from __future__ import annotations

import importlib.util
import os
import random
import re
import sys
from collections import Counter, defaultdict
from itertools import pairwise
from pathlib import Path

import numpy as np

ROOT = str(Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab")
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import harness

harness.attach_voynich_box()


def load_module(name: str, rel_path: str):
    p = Path(__file__).resolve().parent.parent / rel_path
    spec = importlib.util.spec_from_file_location(name, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


m68_mod = load_module("m68_mod", "2026-12-24_lab_m68_zipf_two_speed_detector/machine.py")
m70_mod = load_module("m70_mod", "2026-12-24_lab_m70_two_speed_cryptanalysis/machine.py")
m66_mod = load_module("m66_mod", "2026-12-24_lab_m66_unified_21_closure/machine.py")


# ---------------------------------------------------------------------------
# Strictly Reversible 100%-RT 3-Ring & 4-Ring Rotating Cipher (17^3..17^4 states)
# ---------------------------------------------------------------------------

class M77MultiRingDepthWheel:
    """
    Strictly reversible 100%-RT 3-ring or 4-ring rotor-style wheel producing
    100% real Currier B words with authentic Zipf tiers & E->P seam classes.

    State is (s0, s1, s2, s3) in Z_17^4 (17^3 = 4,913 for 3-ring when s3=0;
    17^4 = 83,521 for 4-ring).
    Composition of 4 non-commuting fixed permutations on Z_17 inside Zipf-safe
    tier bands guarantees exact 100% bijection for EVERY state (s0, s1, s2, s3):
      t1 = band_perm[(s2 + s3) % 17][tier]
      x  = P_C[s3][ P_B[(s2 + t1) % 17][ P_A[(s1 + t1) % 17][ (slot + s0) % 17 ] ] ]
      idx = t1 * 17 + x   (in 0..288)
    """

    def __init__(
        self,
        seam_ranked: dict[str, list[str]],
        e_cls_fn,
        latin_digram_ranks: dict[tuple[int, int], int],
        mode: str,
        seed: int = 7701,
    ):
        self.seam_ranked = seam_ranked
        self.e_cls = e_cls_fn
        self.mode = mode
        self.pair_to_rank = dict(latin_digram_ranks)
        self.rank_to_pair = {r: p for p, r in self.pair_to_rank.items()}

        rng = random.Random(seed)

        # Build 17 independent non-commuting permutations on Z_17 for each rotor A, B, C
        def make_perms(n_tables: int, size: int):
            fwd, inv = [], []
            for _ in range(n_tables):
                p = list(range(size))
                rng.shuffle(p)
                ip = [0] * size
                for i, v in enumerate(p):
                    ip[v] = i
                fwd.append(p)
                inv.append(ip)
            return fwd, inv

        self.pa, self.pa_inv = make_perms(17, 17)
        self.pb, self.pb_inv = make_perms(17, 17)
        self.pc, self.pc_inv = make_perms(17, 17)

        # Zipf-preserving local tier permutations inside bands {0..2}, {3..6}, {7..11}, {12..16}
        bands = [(0, 3), (3, 7), (7, 12), (12, 17)]
        self.bt, self.bt_inv = [], []
        for _ in range(17):
            p = list(range(17))
            for a, b in bands:
                sub = p[a:b]
                rng.shuffle(sub)
                p[a:b] = sub
            ip = [0] * 17
            for i, v in enumerate(p):
                ip[v] = i
            self.bt.append(p)
            self.bt_inv.append(ip)

        self.inv_seam: dict[str, dict[str, int]] = {}
        for ec, lst in seam_ranked.items():
            self.inv_seam[ec] = {w: i for i, w in enumerate(lst[:289])}

    def _encode_rank(self, r: int, st: tuple[int, int, int, int]) -> int:
        s0, s1, s2, s3 = st
        tier, slot = divmod(r, 17)
        t1 = self.bt[(s2 + s3) % 17][tier]
        x = (slot + s0) % 17
        x = self.pa[(s1 + t1) % 17][x]
        x = self.pb[(s2 + t1) % 17][x]
        if self.mode.startswith("B") or self.mode.startswith("C") or self.mode.startswith("NULL"):
            x = self.pc[s3][x]
        return t1 * 17 + x

    def _decode_idx(self, idx: int, st: tuple[int, int, int, int]) -> int:
        s0, s1, s2, s3 = st
        t1, x = divmod(idx, 17)
        if self.mode.startswith("B") or self.mode.startswith("C") or self.mode.startswith("NULL"):
            x = self.pc_inv[s3][x]
        x = self.pb_inv[(s2 + t1) % 17][x]
        x = self.pa_inv[(s1 + t1) % 17][x]
        slot = (x - s0) % 17
        tier = self.bt_inv[(s2 + s3) % 17][t1]
        return tier * 17 + slot

    def _step(
        self,
        st: tuple[int, int, int, int],
        unit: tuple[int, int],
        step_idx: int,
    ) -> tuple[int, int, int, int]:
        s0, s1, s2, s3 = st
        c1, c2 = unit
        if self.mode in ("A1_3RING_PARA_PROG", "A3_3RING_FOL_PARA_PROG", "B1_4RING_LINE_PROG", "B3_4RING_LINE_SLOWSTEP", "NULL_B1_PROG"):
            # Progressive mechanical rotor stepping (Enigma/Alberti): deterministic given reset!
            ns0 = (s0 + 1) % 17
            ns1 = (s1 + (1 if step_idx % 2 == 1 else 0)) % 17
            ns2 = (s2 + (1 if step_idx % 5 == 4 else 0)) % 17
            return (ns0, ns1, ns2, s3)
        if self.mode in ("A2_3RING_PARA_AUTO", "B2_4RING_LINE_AUTO"):
            # Plaintext-autokey stepping across 3 fast rings (s3 stays slow!)
            ns0 = (s0 + c1 + 1) % 17
            ns1 = (s1 + c2 + (1 if c1 in m68_mod.R2_UNWRITTEN_POS else 0)) % 17
            ns2 = (s2 + (1 if (c1 + c2) % 3 == 0 else 0) + (c2 % 5)) % 17
            return (ns0, ns1, ns2, s3)
        if self.mode in ("C_4RING_FULL_CONT", "NULL_C_CONT"):
            # Full 4-ring continuous autokey (no line/para reset)
            ns0 = (s0 + c1 + 1) % 17
            ns1 = (s1 + c2 + 1) % 17
            ns2 = (s2 + (c1 ^ c2) % 7 + (1 if step_idx % 3 == 0 else 0)) % 17
            ns3 = (s3 + (1 if c1 in m68_mod.R2_UNWRITTEN_POS else 0)) % 17
            return (ns0, ns1, ns2, ns3)
        raise ValueError(f"Unknown mode: {self.mode}")

    def _folio_init(self, folio_idx: int) -> tuple[int, int, int, int]:
        h0 = (folio_idx * 7 + 3) % 17
        h1 = (folio_idx * 11 + 5) % 17
        h2 = (folio_idx * 13 + 2) % 17
        h3 = (folio_idx * 5 + 1) % 17
        return (h0, h1, h2, h3)

    def encode_folio(self, folio_struct: dict, units: list[tuple[int, int]]) -> tuple[dict, int]:
        fidx = folio_struct["idx"]
        st = self._folio_init(fidx) if self.mode in ("C_4RING_FULL_CONT", "NULL_C_CONT") else (0, 0, 0, 0)
        ptr = 0
        out_paras = []
        folio_base = self._folio_init(fidx)

        for pi, par in enumerate(folio_struct["paras"]):
            # Paragraph-boundary reset rules
            if self.mode in ("A1_3RING_PARA_PROG", "A2_3RING_PARA_AUTO"):
                st = (0, 0, 0, 0)
            elif self.mode == "A3_3RING_FOL_PARA_PROG":
                st = (folio_base[0], folio_base[1], folio_base[2], 0)
            elif self.mode in ("B1_4RING_LINE_PROG", "B2_4RING_LINE_AUTO", "NULL_B1_PROG"):
                # Slow 4th ring s3 carries a paragraph-specific state (varies across paragraphs!)
                s3_para = (folio_base[3] + pi * 3) % 17
                st = (0, 0, 0, s3_para)
            elif self.mode == "B3_4RING_LINE_SLOWSTEP":
                s3_base = (folio_base[3] + pi * 5) % 17
                st = (0, 0, 0, s3_base)

            para_step = 0
            out_lines = []
            for ri, ln in enumerate(par):
                # Partial line-boundary reset rules
                if self.mode in ("B1_4RING_LINE_PROG", "B2_4RING_LINE_AUTO", "NULL_B1_PROG"):
                    # 3 fast rings reset to (0,0,0), 4th slow ring s3 stays constant across the paragraph!
                    st = (0, 0, 0, st[3])
                    line_step = 0
                elif self.mode == "B3_4RING_LINE_SLOWSTEP":
                    # 3 fast rings reset per line; 4th slow ring steps once every 3 lines!
                    s3_cur = (st[3] + (1 if (ri > 0 and ri % 3 == 0) else 0)) % 17
                    st = (0, 0, 0, s3_cur)
                    line_step = 0
                else:
                    line_step = para_step

                prev_ec = "START"
                out_w = []
                for _ in ln:
                    u = units[ptr]
                    ptr += 1
                    r = self.pair_to_rank[u]
                    idx = self._encode_rank(r, st)
                    w = self.seam_ranked[prev_ec][idx]
                    out_w.append(w)
                    prev_ec = self.e_cls(w)
                    st = self._step(st, u, line_step)
                    line_step += 1
                    para_step += 1
                out_lines.append(out_w)
            out_paras.append(out_lines)
        return {"folio": folio_struct["folio"], "idx": fidx, "paras": out_paras}, ptr

    def decode_folio(self, enc_folio: dict) -> list[tuple[int, int]]:
        fidx = enc_folio["idx"]
        st = self._folio_init(fidx) if self.mode in ("C_4RING_FULL_CONT", "NULL_C_CONT") else (0, 0, 0, 0)
        folio_base = self._folio_init(fidx)
        out_units = []

        for pi, par in enumerate(enc_folio["paras"]):
            if self.mode in ("A1_3RING_PARA_PROG", "A2_3RING_PARA_AUTO"):
                st = (0, 0, 0, 0)
            elif self.mode == "A3_3RING_FOL_PARA_PROG":
                st = (folio_base[0], folio_base[1], folio_base[2], 0)
            elif self.mode in ("B1_4RING_LINE_PROG", "B2_4RING_LINE_AUTO", "NULL_B1_PROG"):
                s3_para = (folio_base[3] + pi * 3) % 17
                st = (0, 0, 0, s3_para)
            elif self.mode == "B3_4RING_LINE_SLOWSTEP":
                s3_base = (folio_base[3] + pi * 5) % 17
                st = (0, 0, 0, s3_base)

            para_step = 0
            for ri, ln in enumerate(par):
                if self.mode in ("B1_4RING_LINE_PROG", "B2_4RING_LINE_AUTO", "NULL_B1_PROG"):
                    st = (0, 0, 0, st[3])
                    line_step = 0
                elif self.mode == "B3_4RING_LINE_SLOWSTEP":
                    s3_cur = (st[3] + (1 if (ri > 0 and ri % 3 == 0) else 0)) % 17
                    st = (0, 0, 0, s3_cur)
                    line_step = 0
                else:
                    line_step = para_step

                prev_ec = "START"
                for w in ln:
                    idx = self.inv_seam[prev_ec][w]
                    r = self._decode_idx(idx, st)
                    u = self.rank_to_pair[r]
                    out_units.append(u)
                    prev_ec = self.e_cls(w)
                    st = self._step(st, u, line_step)
                    line_step += 1
                    para_step += 1
        return out_units


# ---------------------------------------------------------------------------
# Fast Pair-Match Rate Helper (exact O(V) collision rate sum c*(c-1)/N*(N-1))
# ---------------------------------------------------------------------------

def pair_match_rate(items: list) -> tuple[int, int]:
    """Return (matching_pairs, total_pairs) among items."""
    n = len(items)
    if n < 2:
        return 0, 0
    c = Counter(items)
    h = sum(v * (v - 1) // 2 for v in c.values())
    return h, n * (n - 1) // 2


def cross_pair_match_rate(list_a: list, list_b: list) -> tuple[int, int]:
    """Return (matching_pairs, total_pairs) between items in list_a and list_b."""
    na, nb = len(list_a), len(list_b)
    if na == 0 or nb == 0:
        return 0, 0
    ca = Counter(list_a)
    cb = Counter(list_b)
    h = sum(v * cb[k] for k, v in ca.items() if k in cb)
    return h, na * nb


# ---------------------------------------------------------------------------
# Detector P1: Cross-Paragraph Enigma Depth (para_pos t = 1..15, excl. t=0 p/f)
# ---------------------------------------------------------------------------

def probe_para_depth(folios: list[dict], n_perm: int = 40, seed: int = 7711) -> dict:
    """
    Tests Enigma "in depth" across paragraphs at exact offset t = 1..15 from
    paragraph start (excluding t=0 to avoid p/f ornate paragraph initials):
      - glob_w_ex:  word match at same t (1..15) minus 40x circularly shifted null (pp)
      - glob_bg_ex: bigram (t,t+1) match at same t (1..14) minus 40x shift null (pp)
      - start_bg_ex: bigram match specifically at t=1..2 (catches autokey para reset!)
      - fol_bg_ex:  within-SAME-folio cross-paragraph bigram match at same t (1..14)
                    minus 40x shift null (catches per-folio para reset A3!)
      - col_w_ex:   [COL] core+ending match at same t (1..15) minus 40x shift null (pp)
    """
    # Collect paragraphs of length >= 16 (slice [1:16], length 15)
    fol_paras: list[list[list[str]]] = []
    all_paras: list[list[str]] = []
    all_paras_col: list[list[tuple[str, str]]] = []
    for fol in folios:
        fp = []
        for par in fol["paras"]:
            flat = [w for ln in par for w in ln]
            if len(flat) >= 16:
                seg = flat[1:16]
                fp.append(seg)
                all_paras.append(seg)
                all_paras_col.append([m68_mod.col_collapse(w) for w in seg])
        if len(fp) >= 2:
            fol_paras.append(fp)

    def eval_global(segs: list[list], pos_range: range, bigrams: bool) -> float:
        th = tt = 0
        for t in pos_range:
            if bigrams:
                items = [(s[t], s[t + 1]) for s in segs]
            else:
                items = [s[t] for s in segs]
            h, tot = pair_match_rate(items)
            th += h
            tt += tot
        return 100.0 * th / max(1, tt)

    def eval_within_folio(fplist: list[list[list[str]]], pos_range: range, bigrams: bool) -> float:
        th = tt = 0
        for fp in fplist:
            for t in pos_range:
                items = [(s[t], s[t + 1]) for s in fp] if bigrams else [s[t] for s in fp]
                h, tot = pair_match_rate(items)
                th += h
                tt += tot
        return 100.0 * th / max(1, tt)

    obs_w = eval_global(all_paras, range(0, 15), False)
    obs_bg = eval_global(all_paras, range(0, 14), True)
    obs_st_bg = eval_global(all_paras, range(0, 2), True)
    obs_fol_w = eval_within_folio(fol_paras, range(0, 15), False)
    obs_fol_bg = eval_within_folio(fol_paras, range(0, 14), True)
    obs_col = eval_global(all_paras_col, range(0, 15), False)

    # 40x circular shift inside [1:16] preserves exact paragraph vocab & FIRST_LINE words!
    rng = random.Random(seed)
    nw, nbg, nst, nfw, nfbg, ncol = [], [], [], [], [], []
    for _ in range(n_perm):
        sh_all, sh_col, sh_fol = [], [], []
        for seg, cseg in zip(all_paras, all_paras_col):
            k = rng.randrange(15)
            sh_all.append(seg[k:] + seg[:k])
            sh_col.append(cseg[k:] + cseg[:k])
        for fp in fol_paras:
            fp2 = []
            for seg in fp:
                k = rng.randrange(15)
                fp2.append(seg[k:] + seg[:k])
            sh_fol.append(fp2)
        nw.append(eval_global(sh_all, range(0, 15), False))
        nbg.append(eval_global(sh_all, range(0, 14), True))
        nst.append(eval_global(sh_all, range(0, 2), True))
        nfw.append(eval_within_folio(sh_fol, range(0, 15), False))
        nfbg.append(eval_within_folio(sh_fol, range(0, 14), True))
        ncol.append(eval_global(sh_col, range(0, 15), False))

    return {
        "n_para": len(all_paras),
        "w_obs": obs_w,
        "w_ex": obs_w - float(np.mean(nw)),
        "w_p": sum(1 for v in nw if v >= obs_w),
        "bg_obs": obs_bg,
        "bg_ex": obs_bg - float(np.mean(nbg)),
        "bg_p": sum(1 for v in nbg if v >= obs_bg),
        "st_bg_obs": obs_st_bg,
        "st_bg_ex": obs_st_bg - float(np.mean(nst)),
        "st_bg_p": sum(1 for v in nst if v >= obs_st_bg),
        "fol_w_ex": obs_fol_w - float(np.mean(nfw)),
        "fol_w_p": sum(1 for v in nfw if v >= obs_fol_w),
        "fol_bg_ex": obs_fol_bg - float(np.mean(nfbg)),
        "fol_bg_p": sum(1 for v in nfbg if v >= obs_fol_bg),
        "col_ex": obs_col - float(np.mean(ncol)),
        "col_p": sum(1 for v in ncol if v >= obs_col),
    }


# ---------------------------------------------------------------------------
# Detector L1 & L2: Within-Paragraph & Adjacent-Line Enigma Depth (BODY r>=1)
# ---------------------------------------------------------------------------

def probe_line_depth(folios: list[dict], n_perm: int = 40, seed: int = 7721) -> dict:
    """
    Tests partial line reset (fast rings reset at every line break, slow ring(s)
    shared across lines of the same paragraph or adjacent lines r, r+1).
    Restricted STRICTLY to BODY lines (r >= 1, excluding FIRST_LINE) of length >= 6!

    Metrics:
      L1a (int_w_same_para): on pure interior columns c in {1,2,3,4} (excluding w0 & w_{-1}!),
          P(W[r1,c]==W[r2,c]) - P(W[r1,c1]==W[r2,c2], c1!=c2) within SAME paragraph (pp),
          with 40x within-line interior-column permutation p-value.
      L1b (int_bg_same_para): same for interior bigrams (c, c+1) for c in {1, 2, 3} (pp).
      L1c (adj_int_w / adj_int_bg): restricted to IMMEDIATELY ADJACENT body lines (r, r+1)
          within the same paragraph (catches slow-stepping B3!).
      L1d (int_col_same_para): same for [COL] collapsed core+ending on c in {1,2,3,4}.
      L2  (DiD_01_bg & DiD_0_w): Difference-in-Differences specifically for autokey
          partial line reset (B2), cancelling BOTH global w0 edge effect AND uniform
          paragraph topic weather:
            DiD_01_bg = [IN_PARA_BG(0->1) - IN_PARA_BG(3->4)]
                      - [DIFF_PARA_BG(0->1) - DIFF_PARA_BG(3->4)]
            DiD_0_w   = [IN_PARA_W(0) - IN_PARA_W(3)]
                      - [DIFF_PARA_W(0) - DIFF_PARA_W(3)]
    """
    # Collect paragraphs with >= 2 body lines of length >= 6
    body_paras: list[list[list[str]]] = []
    body_paras_col: list[list[list[tuple[str, str]]]] = []
    all_body_lines: list[list[str]] = []

    for fol in folios:
        for par in fol["paras"]:
            # r >= 1 excludes FIRST_LINE
            bl = [ln for ln in par[1:] if len(ln) >= 6]
            if len(bl) >= 2:
                body_paras.append(bl)
                body_paras_col.append([[m68_mod.col_collapse(w) for w in ln] for ln in bl])
            all_body_lines.extend(bl)

    def eval_int_same_vs_diff(bplist: list[list[list]], adj_only: bool, bigrams: bool) -> float:
        cols = (1, 2, 3) if bigrams else (1, 2, 3, 4)
        sh = st = dh = dt = 0
        for bl in bplist:
            m = len(bl)
            if adj_only:
                for r in range(m - 1):
                    la, lb = bl[r], bl[r + 1]
                    for c1 in cols:
                        va = (la[c1], la[c1 + 1]) if bigrams else la[c1]
                        for c2 in cols:
                            vb = (lb[c2], lb[c2 + 1]) if bigrams else lb[c2]
                            if c1 == c2:
                                st += 1
                                if va == vb:
                                    sh += 1
                            else:
                                dt += 1
                                if va == vb:
                                    dh += 1
            else:
                # Same-col pairs across all distinct lines in paragraph
                for c in cols:
                    items = [(ln[c], ln[c + 1]) if bigrams else ln[c] for ln in bl]
                    h, tot = pair_match_rate(items)
                    sh += h
                    st += tot
                # Diff-col pairs across distinct lines in paragraph
                for ci in range(len(cols)):
                    c1 = cols[ci]
                    it1 = [(ln[c1], ln[c1 + 1]) if bigrams else ln[c1] for ln in bl]
                    for cj in range(ci + 1, len(cols)):
                        c2 = cols[cj]
                        it2 = [(ln[c2], ln[c2 + 1]) if bigrams else ln[c2] for ln in bl]
                        # Total cross pairs minus same-line pairs
                        h_all, t_all = cross_pair_match_rate(it1, it2)
                        h_same = sum(1 for a, b in zip(it1, it2) if a == b)
                        dh += h_all - h_same
                        dt += t_all - m
        return (100.0 * sh / max(1, st)) - (100.0 * dh / max(1, dt))

    obs_int_w = eval_int_same_vs_diff(body_paras, False, False)
    obs_int_bg = eval_int_same_vs_diff(body_paras, False, True)
    obs_adj_w = eval_int_same_vs_diff(body_paras, True, False)
    obs_adj_bg = eval_int_same_vs_diff(body_paras, True, True)
    obs_int_col = eval_int_same_vs_diff(body_paras_col, False, False)

    # Null for L1: circular shift of interior [1:5] inside each line preserves exact line vocab & order
    rng = random.Random(seed)
    niw, nibg, naw, nabg, nicol = [], [], [], [], []
    for _ in range(n_perm):
        sh_bp, sh_bpc = [], []
        for bl, blc in zip(body_paras, body_paras_col):
            sbl, sblc = [], []
            for ln, lnc in zip(bl, blc):
                # Circularly shift interior positions 1..4 (preserving w0 & tail >=5)
                k = rng.randrange(4)
                mid = ln[1:5]
                midc = lnc[1:5]
                sbl.append([ln[0]] + mid[k:] + mid[:k] + ln[5:])
                sblc.append([lnc[0]] + midc[k:] + midc[:k] + lnc[5:])
            sh_bp.append(sbl)
            sh_bpc.append(sblc)
        niw.append(eval_int_same_vs_diff(sh_bp, False, False))
        nibg.append(eval_int_same_vs_diff(sh_bp, False, True))
        naw.append(eval_int_same_vs_diff(sh_bp, True, False))
        nabg.append(eval_int_same_vs_diff(sh_bp, True, True))
        nicol.append(eval_int_same_vs_diff(sh_bpc, False, False))

    # Detector L2: DiD on col 0->1 vs 3->4 (IN_PARA vs DIFF_PARA) & col 0 vs col 3
    def col_in_vs_diff(bplist: list[list[list[str]]], col: int, bigrams: bool) -> tuple[float, float]:
        in_h = in_t = 0
        all_items = []
        for bl in bplist:
            items = [(ln[col], ln[col + 1]) if bigrams else ln[col] for ln in bl]
            h, tot = pair_match_rate(items)
            in_h += h
            in_t += tot
            all_items.extend(items)
        tot_h, tot_t = pair_match_rate(all_items)
        diff_h = max(0, tot_h - in_h)
        diff_t = max(1, tot_t - in_t)
        return 100.0 * in_h / max(1, in_t), 100.0 * diff_h / diff_t

    in_bg01, df_bg01 = col_in_vs_diff(body_paras, 0, True)
    in_bg12, df_bg12 = col_in_vs_diff(body_paras, 1, True)
    in_bg34, df_bg34 = col_in_vs_diff(body_paras, 3, True)
    did_01_bg = (in_bg01 - in_bg34) - (df_bg01 - df_bg34)
    did_12_bg = (in_bg12 - in_bg34) - (df_bg12 - df_bg34)

    in_w0, df_w0 = col_in_vs_diff(body_paras, 0, False)
    in_w3, df_w3 = col_in_vs_diff(body_paras, 3, False)
    did_0_w = (in_w0 - in_w3) - (df_w0 - df_w3)

    # Permutation p-value for DiD_01_bg & DiD_0_w: shuffle which paragraph each body line belongs to
    # (Wait: shuffling lines across paragraphs breaks ALL paragraph topic; instead test whether
    #  IN_PARA(0->1)-DIFF_PARA(0->1) > IN_PARA(3->4)-DIFF_PARA(3->4) by permuting col-pair labels
    #  {0->1, 3->4} independently per paragraph? Even cleaner: swap/assign random paragraph IDs
    #  gives null DiD == 0.00! Let's also compute bootstrap SE across paragraphs for crisp z-score!)
    para_idx = list(range(len(body_paras)))
    rng_b = random.Random(seed + 99)
    # Null DiD under random paragraph grouping (preserves global 0->1 and 3->4 edge rates exactly!)
    null_did01, null_did0w = [], []
    flat_lines = [ln for bl in body_paras for ln in bl]
    sizes = [len(bl) for bl in body_paras]
    for _ in range(n_perm):
        perm = list(flat_lines)
        rng_b.shuffle(perm)
        sh_p = []
        pos = 0
        for sz in sizes:
            sh_p.append(perm[pos : pos + sz])
            pos += sz
        a0, b0 = col_in_vs_diff(sh_p, 0, True)
        a3, b3 = col_in_vs_diff(sh_p, 3, True)
        null_did01.append((a0 - a3) - (b0 - b3))
        w0a, w0b = col_in_vs_diff(sh_p, 0, False)
        w3a, w3b = col_in_vs_diff(sh_p, 3, False)
        null_did0w.append((w0a - w3a) - (w0b - w3b))

    return {
        "n_bpara": len(body_paras),
        "int_w_obs": obs_int_w,
        "int_w_ex": obs_int_w - float(np.mean(niw)),
        "int_w_p": sum(1 for v in niw if v >= obs_int_w),
        "int_bg_obs": obs_int_bg,
        "int_bg_ex": obs_int_bg - float(np.mean(nibg)),
        "int_bg_p": sum(1 for v in nibg if v >= obs_int_bg),
        "adj_w_obs": obs_adj_w,
        "adj_w_ex": obs_adj_w - float(np.mean(naw)),
        "adj_w_p": sum(1 for v in naw if v >= obs_adj_w),
        "adj_bg_obs": obs_adj_bg,
        "adj_bg_ex": obs_adj_bg - float(np.mean(nabg)),
        "adj_bg_p": sum(1 for v in nabg if v >= obs_adj_bg),
        "int_col_ex": obs_int_col - float(np.mean(nicol)),
        "int_col_p": sum(1 for v in nicol if v >= obs_int_col),
        "in_bg01": in_bg01,
        "df_bg01": df_bg01,
        "in_bg34": in_bg34,
        "df_bg34": df_bg34,
        "did_01_bg": did_01_bg,
        "did_01_p": sum(1 for v in null_did01 if v >= did_01_bg),
        "did_12_bg": did_12_bg,
        "did_0_w": did_0_w,
        "did_0_p": sum(1 for v in null_did0w if v >= did_0_w),
    }


def eval_k3_and_step4(folios: list[dict]) -> dict:
    """Compute Turing 2-word sync ratio K3 and 4-word continuation STEP4."""
    k3 = m70_mod.probe_k3_autokey_sync(folios)
    k4_same, k4_diff, _ = m70_mod.probe_k4_same_vs_diff_folio_follow(folios)
    sync = k3["bg_fol_pct"] / max(0.05, k4_same)

    # STEP4: among all same-folio 3-word repeats (w_i, w_{i+1}, w_{i+2}) == (w_j, w_{j+1}, w_{j+2}),
    # how often does w_{i+3} == w_{j+3}?
    s4_h = s4_t = 0
    for fol in folios:
        st = [w for par in fol["paras"] for ln in par for w in ln]
        tg_next: dict[tuple[str, str, str], list[str]] = defaultdict(list)
        for i in range(len(st) - 3):
            tg = (st[i], st[i + 1], st[i + 2])
            nxt3 = st[i + 3]
            for prev in tg_next[tg]:
                s4_t += 1
                if prev == nxt3:
                    s4_h += 1
            tg_next[tg].append(nxt3)

    return {
        "k3_fol": k3["bg_fol_pct"],
        "k4_same": k4_same,
        "sync": sync,
        "s4_h": s4_h,
        "s4_t": s4_t,
    }


def build_m66_codex_as_folios(seed: int = 7766) -> list[dict]:
    """Generate live M66 0-plaintext codex baseline in exact Currier B folio/para/line structure."""
    codex_meta = m66_mod.m59_mod.load_codex_meta()
    pages_meta, _, paras_m59 = m66_mod.m59_mod.load_b_data("zl", codex_meta)
    w66 = m66_mod.M66Unified21CodexWheel(seed=6601)
    w66.fit_odd(pages_meta, paras_m59)
    _, par66, rt_pct = w66.generate_codex(pages_meta, paras_m59, seed=seed)
    assert rt_pct == 100.0, f"M66 RT failed: {rt_pct}"

    by_folio: dict[str, list[list[list[str]]]] = defaultdict(list)
    folio_order = []
    for par in par66:
        fn = par["folio"]
        if fn not in by_folio:
            folio_order.append(fn)
        by_folio[fn].append(par["lines"])

    return [{"folio": fn, "idx": idx, "paras": by_folio[fn]} for idx, fn in enumerate(folio_order)]


# ---------------------------------------------------------------------------
# Main Runner
# ---------------------------------------------------------------------------

def main():
    print("=" * 108)
    print("M77 (Family F6): Enigma 'In Depth' Cryptanalysis of 3-Ring & 4-Ring Rotating Ciphers")
    print("with Paragraph Reset or Partial Line Reset (100% RT, 100% Real B Words, ZL + IT)")
    print("=" * 108)

    b_zl = m68_mod.load_b_structure("zl")
    b_it = m68_mod.load_b_structure("it")
    odd_zl = [f for f in b_zl if f["idx"] % 2 == 1]
    seam_ranked, e_cls = m68_mod.build_zipf_odd_tables(odd_zl)

    # Load medieval Latin digram stream (Egerton747 + Trotula + De Balneis)
    lat_chars = m68_mod.load_latin_stream(90000)
    lat_units = [(lat_chars[2 * i], lat_chars[2 * i + 1]) for i in range(len(lat_chars) // 2)]
    uc = Counter(lat_units)
    all_pairs = [(a, b) for a in range(17) for b in range(17)]
    all_pairs.sort(key=lambda p: (-uc[p], p))
    digram_ranks = {p: i for i, p in enumerate(all_pairs)}

    # Shuffled-digram 0-plaintext stream (exact same unigram/digram freqs, zero sentence continuity)
    rng_null = random.Random(7799)
    shuf_units = list(lat_units)
    rng_null.shuffle(shuf_units)

    def gen_plant(mode: str, stream: list[tuple[int, int]], seed: int) -> list[dict]:
        w = M77MultiRingDepthWheel(seam_ranked, e_cls, digram_ranks, mode=mode, seed=seed)
        enc = []
        ptr = 0
        tot_u = 0
        for f in b_zl:
            n_u = sum(len(ln) for p in f["paras"] for ln in p)
            chunk = stream[ptr : ptr + n_u]
            ef, used = w.encode_folio(f, chunk)
            assert used == n_u
            dec = w.decode_folio(ef)
            assert dec == chunk, f"Round-trip FAILED for {mode} on {f['folio']}!"
            enc.append(ef)
            ptr += n_u
            tot_u += n_u
        print(f"  [RT OK] {mode:28s}: {tot_u:5d} decoded digrams across {len(enc)} folios (100.0% RT)")
        return enc

    print("\n--- 1. Round-Trip Verification (100% RT across all 83 Currier B folios) ---")
    corpora: list[tuple[str, list[dict]]] = [
        ("A1_3R_PARA_PROG", gen_plant("A1_3RING_PARA_PROG", lat_units, 7701)),
        ("A2_3R_PARA_AUTO", gen_plant("A2_3RING_PARA_AUTO", lat_units, 7702)),
        ("A3_3R_FOL_PARA",  gen_plant("A3_3RING_FOL_PARA_PROG", lat_units, 7703)),
        ("B1_4R_LINE_PROG", gen_plant("B1_4RING_LINE_PROG", lat_units, 7704)),
        ("B2_4R_LINE_AUTO", gen_plant("B2_4RING_LINE_AUTO", lat_units, 7705)),
        ("B3_4R_LINE_SLOW", gen_plant("B3_4RING_LINE_SLOWSTEP", lat_units, 7706)),
        ("C_4R_FULL_CONT",  gen_plant("C_4RING_FULL_CONT", lat_units, 7707)),
        ("NULL_0PT_B1PROG", gen_plant("NULL_B1_PROG", shuf_units, 7704)),
        ("NULL_0PT_CCONT",  gen_plant("NULL_C_CONT", shuf_units, 7707)),
        ("M66_0PT_CODEX",   build_m66_codex_as_folios(7766)),
        ("CURRIER_B_ZL",    b_zl),
        ("CURRIER_B_IT",    b_it),
    ]
    print("  [RT OK] M66_0PT_CODEX               : 100.0% RT (0-plaintext 21/21 codex baseline)")

    # Anchor sanity check on f66r (first 2 lines of prose)
    f66r_sample = [f for f in b_zl if f["folio"] == "f66r"][0]
    w_chk = M77MultiRingDepthWheel(seam_ranked, e_cls, digram_ranks, mode="B1_4RING_LINE_PROG", seed=7704)
    n66 = sum(len(ln) for p in f66r_sample["paras"] for ln in p)
    ef66, _ = w_chk.encode_folio(f66r_sample, lat_units[:n66])
    assert w_chk.decode_folio(ef66) == lat_units[:n66]
    print(f"  [ANCHOR f66r] Sample encoded line 1: {' '.join(ef66['paras'][0][0][:6])} ... (100% RT)")

    # --- 2. Evaluate K3/STEP4 + Cross-Paragraph Depth (P1) ---
    print("\n--- 2. Turing Sync (K3/STEP4) & Cross-Paragraph Enigma Depth (P1: para_pos = 1..15, excl. t=0) ---")
    hdr_p = (
        f"{'Corpus':16s} | {'K3_SYNC':>7s} {'STEP4':>7s} | "
        f"{'ParaW_ex':>8s} {'p':>4s} | {'ParaBG_ex':>9s} {'p':>4s} | "
        f"{'StBG_ex':>7s} {'p':>4s} | {'FolBG_ex':>8s} {'p':>4s} | {'ParaCOL':>7s} {'p':>4s}"
    )
    print(hdr_p)
    print("-" * len(hdr_p))

    res_k3, res_p, res_l = {}, {}, {}
    for name, corp in corpora:
        rk = eval_k3_and_step4(corp)
        rp = probe_para_depth(corp, n_perm=40, seed=7711)
        rl = probe_line_depth(corp, n_perm=40, seed=7721)
        res_k3[name], res_p[name], res_l[name] = rk, rp, rl
        s4_str = f"{rk['s4_h']}/{rk['s4_t']}"
        print(
            f"{name:16s} | {rk['sync']:6.2f}x {s4_str:>7s} | "
            f"{rp['w_ex']:+7.3f}  {rp['w_p']:2d}/40 | {rp['bg_ex']:+8.4f}  {rp['bg_p']:2d}/40 | "
            f"{rp['st_bg_ex']:+6.3f}  {rp['st_bg_p']:2d}/40 | {rp['fol_bg_ex']:+7.3f}  {rp['fol_bg_p']:2d}/40 | "
            f"{rp['col_ex']:+6.3f}  {rp['col_p']:2d}/40"
        )

    # --- 3. Evaluate Within-Paragraph & Adjacent-Line Depth (L1 + L2 DiD) ---
    print("\n--- 3. Within-Paragraph & Adjacent-Line Enigma Depth (L1 interior col=1..4 & L2 DiD col 0->1 vs 3->4, BODY r>=1) ---")
    hdr_l = (
        f"{'Corpus':16s} | {'IntW_ex':>7s} {'p':>4s} | {'IntBG_ex':>8s} {'p':>4s} | "
        f"{'AdjW_ex':>7s} {'p':>4s} | {'AdjBG_ex':>8s} {'p':>4s} | {'IntCOL':>7s} {'p':>4s} | "
        f"{'DiD_01BG':>8s} {'p':>4s} | {'DiD_0W':>7s} {'p':>4s}"
    )
    print(hdr_l)
    print("-" * len(hdr_l))
    for name, _ in corpora:
        rl = res_l[name]
        print(
            f"{name:16s} | {rl['int_w_ex']:+6.3f}  {rl['int_w_p']:2d}/40 | {rl['int_bg_ex']:+7.4f}  {rl['int_bg_p']:2d}/40 | "
            f"{rl['adj_w_ex']:+6.3f}  {rl['adj_w_p']:2d}/40 | {rl['adj_bg_ex']:+7.4f}  {rl['adj_bg_p']:2d}/40 | "
            f"{rl['int_col_ex']:+6.3f}  {rl['int_col_p']:2d}/40 | "
            f"{rl['did_01_bg']:+7.3f}  {rl['did_01_p']:2d}/40 | {rl['did_0_w']:+6.3f}  {rl['did_0_p']:2d}/40"
        )

    # --- 4. Raw breakdown of IN_PARA vs DIFF_PARA at col=0->1, 1->2, 3->4 (for transparency) ---
    print("\n--- 4. Raw Bigram Match Rates (%) on BODY lines: IN_PARA vs DIFF_PARA at col 0->1 vs 3->4 ---")
    for name in ("B1_4R_LINE_PROG", "B2_4R_LINE_AUTO", "B3_4R_LINE_SLOW", "NULL_0PT_B1PROG", "M66_0PT_CODEX", "CURRIER_B_ZL", "CURRIER_B_IT"):
        rl = res_l[name]
        print(
            f"  {name:16s}: IN(0->1)={rl['in_bg01']:.3f}% DF(0->1)={rl['df_bg01']:.3f}% | "
            f"IN(3->4)={rl['in_bg34']:.3f}% DF(3->4)={rl['df_bg34']:.3f}% | "
            f"DiD_01={rl['did_01_bg']:+.3f}pp  DiD_12={rl['did_12_bg']:+.3f}pp"
        )

    # --- 5. Forensics of the 2 subtle B signals: (a) pure FIRST_LINE t=1..5 without line-break, (b) dr=1 vs dr=2 vs dr>=3 ---
    print("\n--- 5. Forensics: (a) Pure FIRST_LINE interior (t=1..5, no wrap) & (b) Vertical Line Distance dr=1 vs dr=2 vs dr>=3 ---")
    for name, corp in corpora:
        if name not in ("A1_3R_PARA_PROG", "B1_4R_LINE_PROG", "B3_4R_LINE_SLOW", "C_4R_FULL_CONT", "M66_0PT_CODEX", "CURRIER_B_ZL", "CURRIER_B_IT"):
            continue
        # (a) Pure FIRST_LINE positions 1..5 (lines with len >= 7 so t=5 is strictly interior, NOT w_{-1}!)
        fl_segs = [par[0][1:6] for fol in corp for par in fol["paras"] if len(par[0]) >= 7]
        # Same-pos vs diff-pos match within [1..5]
        sh = st = dh = dt = 0
        for c in range(5):
            h, tot = pair_match_rate([s[c] for s in fl_segs])
            sh += h; st += tot
        for c1 in range(5):
            it1 = [s[c1] for s in fl_segs]
            for c2 in range(c1 + 1, 5):
                it2 = [s[c2] for s in fl_segs]
                ha, ta = cross_pair_match_rate(it1, it2)
                hs = sum(1 for a, b in zip(it1, it2) if a == b)
                dh += ha - hs; dt += ta - len(fl_segs)
        fl_ex = (100.0 * sh / max(1, st)) - (100.0 * dh / max(1, dt))

        # (b) Vertical line-lag breakdown dr=1, dr=2, dr>=3 on BODY lines interior col=1..4 (SAME_COL - DIFF_COL)
        dr_res = {}
        for dr_label, dr_cond in (("dr=1", lambda d: d == 1), ("dr=2", lambda d: d == 2), ("dr>=3", lambda d: d >= 3)):
            wsh = wst = wdh = wdt = 0
            bsh = bst = bdh = bdt = 0
            for fol in corp:
                for par in fol["paras"]:
                    bl = [ln for ln in par[1:] if len(ln) >= 6]
                    for i in range(len(bl)):
                        for j in range(i + 1, len(bl)):
                            if not dr_cond(j - i):
                                continue
                            la, lb = bl[i], bl[j]
                            for c1 in (1, 2, 3, 4):
                                for c2 in (1, 2, 3, 4):
                                    if c1 == c2:
                                        wst += 1
                                        if la[c1] == lb[c2]: wsh += 1
                                    else:
                                        wdt += 1
                                        if la[c1] == lb[c2]: wdh += 1
                            for c1 in (1, 2, 3):
                                for c2 in (1, 2, 3):
                                    if c1 == c2:
                                        bst += 1
                                        if (la[c1], la[c1 + 1]) == (lb[c2], lb[c2 + 1]): bsh += 1
                                    else:
                                        bdt += 1
                                        if (la[c1], la[c1 + 1]) == (lb[c2], lb[c2 + 1]): bdh += 1
            dr_res[dr_label] = (
                (100.0 * wsh / max(1, wst)) - (100.0 * wdh / max(1, wdt)),
                (100.0 * bsh / max(1, bst)) - (100.0 * bdh / max(1, bdt)),
                bsh,
            )
        print(
            f"  {name:16s} | FL_int(1..5)={fl_ex:+.3f}pp (n={len(fl_segs)}) | "
            f"dr=1 W={dr_res['dr=1'][0]:+.3f} BG={dr_res['dr=1'][1]:+.3f}(h={dr_res['dr=1'][2]}) | "
            f"dr=2 W={dr_res['dr=2'][0]:+.3f} BG={dr_res['dr=2'][1]:+.3f}(h={dr_res['dr=2'][2]}) | "
            f"dr>=3 W={dr_res['dr>=3'][0]:+.3f} BG={dr_res['dr>=3'][1]:+.3f}(h={dr_res['dr>=3'][2]})"
        )


if __name__ == "__main__":
    main()
