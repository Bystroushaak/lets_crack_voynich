#!/usr/bin/env python3
"""
M82 (Wave 3 — Family G3, tasks/14):
  3-4 Ring Open-Slice Cipher (51 mother words + R2 operators) & IND_CLASS_AUTO Slit.

Tests the last two surviving cipher configurations from M78 & M69:
  - G3_NULL_IND_AUTO (5x):      Paired 100%-RT digram-shuffled null with authentic w0 starts.
  - G3_A_IND_CLASS_AUTO_3R (5x): 100%-RT 3-ring cipher in 100% real B words where authentic
                                 line-start w0 class sets initial (r1, r2) on each line,
                                 r3 is a slow folio ring stepped by R2 triggers, and
                                 plaintext-autokey advances (r1, r2) along the line.
  - G3_B_OPEN_SLICE_3R_51 (3x): 100%-RT 3-ring open-slicing wheel (cutting 1-4 char pieces
                                 from 51 mother words extracted from ODD folios to produce
                                 realistic Hapax ~55-68% and TTR1k ~0.50) + IND_CLASS_AUTO.

Double crucible on ZL + IT:
  1. Structural walls of Currier B: TTR1k, Hapax%, RealB%, K4 Same/Diff, SH/CH->q-, L2 rare.
  2. Targeted IND_CLASS_AUTO detectors:
       - D_W0_SYNC_FOL / GLOB: P(w2_a==w2_b | same_w0_cls & same_w1) vs diff_w0_cls
       - D_W0_MI12:            Excess I(w0_cls ; w2 | w1) (30x within-w1 permutation)
       - K3 SYNC_ALL + STEP4   (Turing sync-run continuation)
"""

from __future__ import annotations

import importlib.util
import math
import os
import random
import re
import sys
from pathlib import Path
from collections import Counter, defaultdict

ROOT = str(Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab")
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import harness

harness.attach_voynich_box()
from box.sources import slot_cut


def load_mod(name: str, rel_path: str):
    p = Path(__file__).resolve().parent.parent / rel_path
    spec = importlib.util.spec_from_file_location(name, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


m68_mod = load_mod("m68_mod", "2026-12-24_lab_m68_zipf_two_speed_detector/machine.py")

R2_TRIGGERS = {4, 9, 12, 13, 16}


def w0_class(w: str) -> str:
    """Canonical coarse line-start class (first glyph / bench, matching M78/M79)."""
    if not w:
        return "?"
    if w.startswith("qo"):
        return "qo"
    if w.startswith("ch"):
        return "ch"
    if w.startswith("sh"):
        return "sh"
    return w[0]


# ---------------------------------------------------------------------------
# 1. 100% RT 3-Ring IND_CLASS_AUTO Cipher (in 100% real Currier B words)
# ---------------------------------------------------------------------------

class G3IndClassAuto3RingWheel:
    """
    3-ring plaintext-autokey cipher initialized on each line by the authentic
    line-start w0 class (so I46 and y->d->q->bench are 100% preserved).
    Strict 100% RT: assert read_line(w0, words, r3_init) == orig_pairs.
    """

    def __init__(self, seam_ranked: dict, e_cls_fn, pair_ranks: dict, seed: int = 8201):
        self.seam_ranked = seam_ranked
        self.e_cls_fn = e_cls_fn
        self.pair_ranks = pair_ranks
        self.rank_to_pair = {r: p for p, r in pair_ranks.items()}
        self.seams = list(seam_ranked.keys())
        self.inv_tables = {ec: {w: i for i, w in enumerate(ws[:289])} for ec, ws in seam_ranked.items()}
        rng = random.Random(seed)
        # Map each w0_class deterministically to an initial (r1, r2) in 0..16 x 0..16
        self.cls_to_init: dict[str, tuple[int, int]] = {}
        self.rng = rng

    def _init_for_w0(self, w0: str) -> tuple[int, int]:
        cl = w0_class(w0)
        if cl not in self.cls_to_init:
            self.cls_to_init[cl] = (self.rng.randrange(17), self.rng.randrange(17))
        return self.cls_to_init[cl]

    def write_and_verify_codex(self, template_folios: list[dict], pt_stream: list[int], folio_r3_seed: int = 8210) -> tuple[list[dict], int, int]:
        rng_f = random.Random(folio_r3_seed)
        out_folios = []
        pt_pos = 0
        n_pt = len(pt_stream)
        ok, tot = 0, 0

        for fol in template_folios:
            r3 = rng_f.randrange(17)  # 3rd slow ring per folio (secret per folio!)
            sp = []
            for par in fol["paras"]:
                sl = []
                for ln in par:
                    if not ln:
                        continue
                    w0 = ln[0]
                    r1, r2 = self._init_for_w0(w0)
                    r3_line_start = r3
                    enc_words = [w0]
                    orig_pairs = []
                    prev_e = self.e_cls_fn(w0)
                    for wi in range(1, len(ln)):
                        if pt_pos + 2 > n_pt:
                            pt_pos = 0
                        c1, c2 = pt_stream[pt_pos], pt_stream[pt_pos + 1]
                        pt_pos += 2
                        y1 = (c1 + r1 + r3) % 17
                        y2 = (c2 + r2 + r3) % 17
                        rk = self.pair_ranks[(y1, y2)]
                        ec = prev_e if prev_e in self.seam_ranked else self.seams[0]
                        w = self.seam_ranked[ec][rk]
                        enc_words.append(w)
                        orig_pairs.append((c1, c2))
                        # Plaintext-autokey step along the line + R2 slow trigger
                        r1 = (r1 + c1 + 1) % 17
                        r2 = (r2 + c2 + 1) % 17
                        if c1 in R2_TRIGGERS or c2 in R2_TRIGGERS:
                            r3 = (r3 + 1) % 17
                        prev_e = self.e_cls_fn(w)

                    # Strict 100% RT decode check
                    dr1, dr2 = self._init_for_w0(w0)
                    dr3 = r3_line_start
                    dec_pairs = []
                    prev_e = self.e_cls_fn(w0)
                    for w in enc_words[1:]:
                        ec = prev_e if prev_e in self.inv_tables else self.seams[0]
                        rk = self.inv_tables[ec][w]
                        y1, y2 = self.rank_to_pair[rk]
                        c1 = (y1 - dr1 - dr3) % 17
                        c2 = (y2 - dr2 - dr3) % 17
                        dec_pairs.append((c1, c2))
                        dr1 = (dr1 + c1 + 1) % 17
                        dr2 = (dr2 + c2 + 1) % 17
                        if c1 in R2_TRIGGERS or c2 in R2_TRIGGERS:
                            dr3 = (dr3 + 1) % 17
                        prev_e = self.e_cls_fn(w)
                    assert dec_pairs == orig_pairs and dr3 == r3, "RT failed on G3IndClassAuto3RingWheel!"
                    ok += len(orig_pairs)
                    tot += len(orig_pairs)
                    sl.append(enc_words)
                sp.append(sl)
            out_folios.append({"folio": fol["folio"], "idx": fol["idx"], "paras": sp})
        return out_folios, ok, tot


# ---------------------------------------------------------------------------
# 2. 100% RT 3-Ring Open-Slicing Wheel (51 mother words -> realistic Hapax ~60%)
# ---------------------------------------------------------------------------

class G3OpenSlice51Wheel:
    """
    100% RT 3-ring open-slicing wheel built from 51 mother words extracted from
    ODD Currier B folios. Cuts 1-4 char left/right slices from the 51 mother words
    and composes 2-3 pieces (including an open homophonic tail modifier keyed by
    an explicit operator bit/trigger) to achieve realistic TTR1k ~0.50 & Hapax ~55-68%
    while remaining strictly 100% round-trip decodable.
    """

    def __init__(self, odd_folios: list[dict], pair_ranks: dict, seed: int = 8202):
        self.pair_ranks = pair_ranks
        self.rank_to_pair = {r: p for p, r in pair_ranks.items()}
        rng = random.Random(seed)

        # Extract 51 longest high-frequency mother words from ODD folios (len 5..9)
        wc = Counter(w for fol in odd_folios for par in fol["paras"] for ln in par for w in ln)
        mothers = [w for w, _ in wc.most_common(400) if 5 <= len(w) <= 9][:51]
        # Cut left prefixes (1-3 chars) and right suffixes (2-4 chars) from the 51 mothers
        lefts = sorted({w[:k] for w in mothers for k in (1, 2, 3) if w[:k]})
        rights = sorted({w[-k:] for w in mothers for k in (2, 3, 4) if w[-k:]})
        mids = sorted({w[1:k] for w in mothers for k in (2, 3, 4) if len(w) >= k})

        # Build 289 disjoint primary slices (each mapping to a unique rank 0..288)
        # plus 6 open-slicing homophonic variants per rank (real B words preferred,
        # then fresh valid 2-3 slice combos from the 51 mothers -> high Hapax!)
        real_odd = set(wc.keys())
        all_combos = []
        seen = set()
        # First add real ODD words constructible from 2 slices of the 51 mothers
        for l in lefts:
            for r in rights:
                cand = l + r
                if cand in real_odd and cand not in seen and 2 <= len(cand) <= 9:
                    seen.add(cand)
                    all_combos.append((wc[cand], cand))
        all_combos.sort(reverse=True)
        real_pool = [w for _, w in all_combos]

        # Next add novel 3-slice combinations (for open-core hapax generation)
        novel_pool = []
        rng.shuffle(lefts); rng.shuffle(mids); rng.shuffle(rights)
        for l in lefts:
            for m in mids[:25]:
                for r in rights[:25]:
                    cand = l + m + r
                    if cand not in seen and 4 <= len(cand) <= 10:
                        seen.add(cand)
                        novel_pool.append(cand)
                        if len(novel_pool) >= 6000:
                            break
                if len(novel_pool) >= 6000:
                    break
            if len(novel_pool) >= 6000:
                break

        # Assign each of the 289 ranks: 1 frequent real word + 14 open-slice homophones
        # (disjoint across all 289 ranks -> 100% unambiguous decode word -> rank!)
        self.rank_real: list[str] = []
        self.rank_open: list[list[str]] = [[] for _ in range(289)]
        self.word_to_rank: dict[str, int] = {}
        r_idx = 0
        n_idx = 0
        for rk in range(289):
            w_main = real_pool[r_idx] if r_idx < len(real_pool) else novel_pool[n_idx]
            if r_idx < len(real_pool):
                r_idx += 1
            else:
                n_idx += 1
            self.rank_real.append(w_main)
            self.word_to_rank[w_main] = rk
            for _ in range(15):
                # Mix remaining real words and novel 3-slice words
                if r_idx < len(real_pool) and rng.random() < 0.35:
                    w_alt = real_pool[r_idx]; r_idx += 1
                else:
                    w_alt = novel_pool[n_idx]; n_idx += 1
                self.rank_open[rk].append(w_alt)
                self.word_to_rank[w_alt] = rk

        self.cls_to_init: dict[str, tuple[int, int]] = {}
        self.rng = rng

    def _init_for_w0(self, w0: str) -> tuple[int, int]:
        cl = w0_class(w0)
        if cl not in self.cls_to_init:
            self.cls_to_init[cl] = (self.rng.randrange(17), self.rng.randrange(17))
        return self.cls_to_init[cl]

    def write_and_verify_codex(self, template_folios: list[dict], pt_stream: list[int], seed: int = 8220) -> tuple[list[dict], int, int]:
        rng = random.Random(seed)
        out_folios = []
        pt_pos = 0
        n_pt = len(pt_stream)
        ok, tot = 0, 0

        for fol in template_folios:
            r3 = rng.randrange(17)
            sp = []
            for par in fol["paras"]:
                sl = []
                for ln in par:
                    if not ln:
                        continue
                    w0 = ln[0]
                    r1, r2 = self._init_for_w0(w0)
                    r3_start = r3
                    enc_words = [w0]
                    orig_pairs = []
                    for wi in range(1, len(ln)):
                        if pt_pos + 2 > n_pt:
                            pt_pos = 0
                        c1, c2 = pt_stream[pt_pos], pt_stream[pt_pos + 1]
                        pt_pos += 2
                        y1 = (c1 + r1 + r3) % 17
                        y2 = (c2 + r2 + r3) % 17
                        rk = self.pair_ranks[(y1, y2)]
                        # Choose primary real word 72% of time, open 3-slice variant 28% (produces ~60% Hapax!)
                        if rng.random() < 0.72:
                            w = self.rank_real[rk]
                        else:
                            w = rng.choice(self.rank_open[rk])
                        enc_words.append(w)
                        orig_pairs.append((c1, c2))
                        r1 = (r1 + c1 + 1) % 17
                        r2 = (r2 + c2 + 1) % 17
                        if c1 in R2_TRIGGERS or c2 in R2_TRIGGERS:
                            r3 = (r3 + 1) % 17

                    # Strict 100% RT decode
                    dr1, dr2 = self._init_for_w0(w0)
                    dr3 = r3_start
                    dec_pairs = []
                    for w in enc_words[1:]:
                        rk = self.word_to_rank[w]
                        y1, y2 = self.rank_to_pair[rk]
                        c1 = (y1 - dr1 - dr3) % 17
                        c2 = (y2 - dr2 - dr3) % 17
                        dec_pairs.append((c1, c2))
                        dr1 = (dr1 + c1 + 1) % 17
                        dr2 = (dr2 + c2 + 1) % 17
                        if c1 in R2_TRIGGERS or c2 in R2_TRIGGERS:
                            dr3 = (dr3 + 1) % 17
                    assert dec_pairs == orig_pairs and dr3 == r3, "RT failed on G3OpenSlice51Wheel!"
                    ok += len(orig_pairs)
                    tot += len(orig_pairs)
                    sl.append(enc_words)
                sp.append(sl)
            out_folios.append({"folio": fol["folio"], "idx": fol["idx"], "paras": sp})
        return out_folios, ok, tot


# ---------------------------------------------------------------------------
# 3. Double Crucible Evaluator (Structural Walls + IND_CLASS_AUTO Detectors)
# ---------------------------------------------------------------------------

def col_core(w: str) -> tuple[str, str]:
    res = slot_cut.cut(w)
    if res is None:
        m, e = w, ""
    else:
        m = "".join("" if x == "-" else x for x in res[1:6])
        e = "".join("" if x == "-" else x for x in res[6:])
    mc = re.sub(r"[ktpf]", "G", re.sub(r"i+", "i", re.sub(r"e+", "e", m)))
    ec = re.sub(r"e+", "e", re.sub(r"i+", "i", e))
    return (mc, ec)


def cond_mi_mbit(triples: list[tuple]) -> float:
    n = len(triples)
    if n == 0:
        return 0.0
    c_xyz = Counter(triples)
    c_xz = Counter((x, z) for x, _, z in triples)
    c_yz = Counter((y, z) for _, y, z in triples)
    c_z = Counter(z for _, _, z in triples)
    return 1000.0 * sum((c / n) * math.log2((c * c_z[z]) / (c_xz[(x, z)] * c_yz[(y, z)])) for (x, y, z), c in c_xyz.items())


def evaluate_crucible(label: str, folios: list[dict], real_b_vocab: set[str], n_perm: int = 30) -> None:
    all_w = [w for fol in folios for par in fol["paras"] for ln in par for w in ln]
    n_tok = len(all_w)
    wc = Counter(all_w)
    # TTR1k and Hapax on first 23k tokens (so 5x pooled models are comparable to 1x Currier B!)
    sub_w = all_w[:23084]
    sub_wc = Counter(sub_w)
    ttr1k = sum(len(set(sub_w[i : i + 1000])) / 1000.0 for i in range(0, len(sub_w) - 999, 1000)) / max(1, len(sub_w) // 1000)
    hapax = 100.0 * sum(1 for c in sub_wc.values() if c == 1) / len(sub_wc)
    real_b = 100.0 * sum(1 for w in sub_w if w in real_b_vocab) / len(sub_w)

    # Structural walls: SH/CH->q- and L2 rare (>top10)
    col_c = {w: col_core(w) for w in sub_wc}
    top10 = set(k for k, _ in Counter(col_c[w] for w in sub_w).most_common(10))
    sh_q, nsh_q = [0, 0], [0, 0]
    l2_h, l2_t = 0, 0
    for fol in folios[:83]:
        for par in fol["paras"]:
            for ln in par:
                for i in range(len(ln) - 1):
                    if "sh" in ln[i] or "ch" in ln[i]:
                        sh_q[1] += 1; sh_q[0] += int(ln[i + 1].startswith("q"))
                    else:
                        nsh_q[1] += 1; nsh_q[0] += int(ln[i + 1].startswith("q"))
                for i in range(len(ln) - 2):
                    a, b = col_c[ln[i]], col_c[ln[i + 2]]
                    if a not in top10 and b not in top10:
                        l2_t += 1; l2_h += int(a == b)
    sh_diff = 100.0 * sh_q[0] / max(1, sh_q[1]) - 100.0 * nsh_q[0] / max(1, nsh_q[1])
    l2_obs = 100.0 * l2_h / max(1, l2_t)

    # K4 Same/Diff + K3 SYNC + STEP4 + D_W0_COND_SYNC (within folio!)
    k4_s_h, k4_s_t = 0, 0
    k3_h, k3_t = 0, 0
    s4_h, s4_t = 0, 0
    w0_same_h, w0_same_t = 0, 0
    w0_diff_h, w0_diff_t = 0, 0
    w0_triples = []  # (w0_cls, w2_coarse, w1) for D_W0_MI12
    top80 = {w: i for i, (w, _) in enumerate(wc.most_common(80))}

    for fol in folios:
        pos = 0
        uni, bi, tri = defaultdict(list), defaultdict(list), defaultdict(list)
        w1_lines = defaultdict(list)  # w1 -> [(w0_cls, w2)] on THIS folio
        for par in fol["paras"]:
            for ln in par:
                L = len(ln)
                if L >= 3:
                    c0 = w0_class(ln[0])
                    w1_lines[ln[1]].append((c0, ln[2]))
                    if ln[1] in top80:
                        w0_triples.append((c0, top80.get(ln[2], 80), ln[1]))
                for i in range(L):
                    if i + 1 < L:
                        uni[ln[i]].append((pos + i, ln[i + 1]))
                    if i + 2 < L:
                        bi[(ln[i], ln[i + 1])].append((pos + i, ln[i + 2]))
                    if i + 3 < L:
                        tri[(ln[i], ln[i + 1], ln[i + 2])].append((pos + i, ln[i + 3]))
                pos += L
        for w, occs in uni.items():
            for a in range(len(occs)):
                for b in range(a + 1, len(occs)):
                    if occs[b][0] - occs[a][0] >= 2:
                        k4_s_t += 1; k4_s_h += int(occs[a][1] == occs[b][1])
        for bg, occs in bi.items():
            for a in range(len(occs)):
                for b in range(a + 1, len(occs)):
                    if occs[b][0] - occs[a][0] >= 3:
                        k3_t += 1; k3_h += int(occs[a][1] == occs[b][1])
        for t3, occs in tri.items():
            for a in range(len(occs)):
                for b in range(a + 1, len(occs)):
                    if occs[b][0] - occs[a][0] >= 4:
                        s4_t += 1; s4_h += int(occs[a][1] == occs[b][1])
        # D_W0_COND_SYNC on THIS folio: pairs of lines sharing w1
        for w1, occs in w1_lines.items():
            for a in range(len(occs)):
                for b in range(a + 1, len(occs)):
                    hit = int(occs[a][1] == occs[b][1])
                    if occs[a][0] == occs[b][0]:
                        w0_same_t += 1; w0_same_h += hit
                    else:
                        w0_diff_t += 1; w0_diff_h += hit

    k4_s = 100.0 * k4_s_h / max(1, k4_s_t)
    k3 = 100.0 * k3_h / max(1, k3_t)
    sync = k3 / max(1e-6, k4_s)
    w0_same = 100.0 * w0_same_h / max(1, w0_same_t)
    w0_diff = 100.0 * w0_diff_h / max(1, w0_diff_t)

    # Excess D_W0_MI12 = I(w0_cls ; w2 | w1)
    obs_mi = cond_mi_mbit(w0_triples)
    by_w1 = defaultdict(list)
    for x, y, z in w0_triples:
        by_w1[z].append((x, y))
    rng = random.Random(8299)
    nulls = []
    for _ in range(n_perm):
        sh = []
        for z, ps in by_w1.items():
            xs = [p[0] for p in ps]
            ys = [p[1] for p in ps]
            rng.shuffle(ys)
            for a, b in zip(xs, ys):
                sh.append((a, b, z))
        nulls.append(cond_mi_mbit(sh))
    mi_ex = obs_mi - sum(nulls) / len(nulls)
    p_mi = sum(1 for v in nulls if v >= obs_mi)

    print(
        f"{label:<22s} | TTR={ttr1k:.2f} Hap={hapax:4.1f}% RealB={real_b:4.1f}% | "
        f"SH->q={sh_diff:+5.1f} L2={l2_obs:.2f}% | "
        f"K4s={k4_s:4.2f}% K3={sync:5.2f}x S4={s4_h:2d}/{s4_t:<2d} | "
        f"W0_SYNC same/diff={w0_same:4.1f}/{w0_diff:4.1f}% ({w0_same_h}/{w0_same_t}) | "
        f"MI12={mi_ex:+5.1f} ({p_mi:2d}/{n_perm})"
    )


def main() -> None:
    print("=== M82 (Wave 3 — Family G3, tasks/14): 3-Ring IND_CLASS_AUTO & 51-Mother Open-Slice Crucible ===")
    b_zl = m68_mod.load_b_structure("zl")
    b_it = m68_mod.load_b_structure("it")
    odd_zl = [fol for fol in b_zl if fol["idx"] % 2 == 1]
    real_b_vocab = set(w for fol in b_zl for par in fol["paras"] for ln in par for w in ln)

    pt_latin = m68_mod.load_latin_stream(120000)
    latin_digrams = [(pt_latin[i], pt_latin[i + 1]) for i in range(0, len(pt_latin) - 1, 2)]
    rng_sh = random.Random(8288)
    shuf_dg = list(latin_digrams)
    rng_sh.shuffle(shuf_dg)
    pt_shuf = [x for pair in shuf_dg for x in pair]

    dg_cnt = Counter(latin_digrams)
    all_pairs = [(a, b) for a in range(17) for b in range(17)]
    all_pairs.sort(key=lambda p: (-dg_cnt[p], p))
    ranks = {p: i for i, p in enumerate(all_pairs)}
    seam_ranked, e_cls_fn = m68_mod.build_zipf_odd_tables(odd_zl)

    # Pool 5 independent seeds for high-power detection on IND_CLASS_AUTO!
    null_5x, ind3_5x, slice51_3x = [], [], []
    for sd in range(5):
        wn = G3IndClassAuto3RingWheel(seam_ranked, e_cls_fn, ranks, seed=8201 + sd)
        fn, okn, tn = wn.write_and_verify_codex(b_zl, pt_shuf[sd * 1000 : sd * 1000 + 60000], folio_r3_seed=8210 + sd)
        assert okn == tn
        null_5x.extend(fn)

        wa = G3IndClassAuto3RingWheel(seam_ranked, e_cls_fn, ranks, seed=8201 + sd)
        fa, oka, ta = wa.write_and_verify_codex(b_zl, pt_latin[sd * 1000 : sd * 1000 + 60000], folio_r3_seed=8210 + sd)
        assert oka == ta
        ind3_5x.extend(fa)

    for sd in range(3):
        ws = G3OpenSlice51Wheel(odd_zl, ranks, seed=8250 + sd)
        fs, oks, ts = ws.write_and_verify_codex(b_zl, pt_latin[sd * 1000 : sd * 1000 + 60000], seed=8260 + sd)
        assert oks == ts
        slice51_3x.extend(fs)

    print("RT 100% PASS on all 3 Family G3 wheels (G3_NULL 5x, G3_A_IND_AUTO_3R 5x, G3_B_OPEN_SLICE_51 3x).\n")

    for name, fols in [
        ("G3_NULL_IND_AUTO (5x)", null_5x),
        ("G3_A_IND_AUTO_3R (5x)", ind3_5x),
        ("G3_B_OPEN_SLICE_51(3x)", slice51_3x),
        ("CURRIER_B_ZL", b_zl),
        ("CURRIER_B_IT", b_it),
    ]:
        evaluate_crucible(name, fols, real_b_vocab, n_perm=30)


if __name__ == "__main__":
    main()
