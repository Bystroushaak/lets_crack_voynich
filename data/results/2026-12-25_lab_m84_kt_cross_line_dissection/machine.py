#!/usr/bin/env python3
"""
M84: Surgical Dissection of the M80 Cross-Line k/t Discovery
(`XL_MI ex = +10.15 / +8.22 mbit, 0/100` on `last_gal(r) -> first_gal(r+1)`).

Resolves cleanly between 3 physical hypotheses on Currier B & A (ZL + IT):
  H1 (FIRST_LINE / Para-Slope Artifact): signal disappears on pure BODY->BODY
     (r >= 1 -> r+1) or after controlling exact line rank inside the paragraph.
  H2 (True Line-Wrap Carry across E1!): `last_gal(r) -> first_gal(r+1)` is
     STRICTLY stronger than the time-reversed pair `first_gal(r) -> last_gal(r+1)`
     and stronger when the gallows are close to the line break (dist_to_break <= 2)
     than when far from the break, and drops to zero at dr = 2.
  H3 (Slow Within-Paragraph k/t Wave / Local Drift): adjacent lines r and r+1
     share a slowly wandering k/t bias across the paragraph, so `last(r)->first(r+1)`,
     `first(r)->last(r+1)` and whole-line `mean(r)<->mean(r+1)` are ALL elevated
     equally (and may decay gradually over dr = 1, 2, 3)!

Calibrated on 2 100%-RT synthetic plants built over shuffled Currier B paragraphs:
  - PLANT_TRUE_WRAP : 100% RT reversible copy across line break (last(r) -> first(r+1))
  - PLANT_SLOW_WAVE : 100% RT slowly drifting line-level k/t bias along paragraph
  - M66_0PT_CODEX   : live 0-plaintext baseline (no cross-line wrap, no para k/t wave).
"""

from __future__ import annotations

import importlib.util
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


m77_mod = load_module("m77_mod", "2026-12-24_lab_m77_enigma_depth_3_4_rings/machine.py")


def word_kt(w: str) -> int:
    hk = "k" in w
    ht = "t" in w
    if hk and not ht:
        return 0
    if ht and not hk:
        return 1
    return -1


def word_ee(w: str) -> int:
    if "ee" in w:
        return 1
    if "e" in w:
        return 0
    return -1


def load_lang(reading: str, lang: str) -> list[dict]:
    out = []
    idx = 0
    for p in sources.pages(reading):
        if p.language != lang:
            continue
        paras = []
        tot_w = 0
        for par in p.paragraphs:
            plines = []
            for ln in par:
                ws = [w.written for w in ln if w.written and w.written.isalpha()]
                if ws:
                    plines.append(ws)
                    tot_w += len(ws)
            if plines:
                paras.append(plines)
        if tot_w >= 25:
            out.append({"folio": p.name, "idx": idx, "paras": paras})
            idx += 1
    return out


# ---------------------------------------------------------------------------
# 100%-RT Calibrated Plants: PLANT_TRUE_WRAP vs PLANT_SLOW_WAVE
# ---------------------------------------------------------------------------

def make_calibrated_plant(base_folios: list[dict], mode: str, seed: int = 8401) -> list[dict]:
    """
    Shuffle body lines inside each paragraph to erase native cross-line order, then
    apply a 100%-RT reversible edit stream:
      - TRUE_WRAP: with p=0.22, set first_gal(r+1) = last_gal(r) across line break
      - SLOW_WAVE: assign each paragraph a slow +/-1 random walk across lines r=1..L-1
                   that gently tilts all k/t words on line r (p=0.18 flip toward wave)
    Every single edit is logged and reverse-replayed to assert 100.0% round-trip!
    """
    rng = random.Random(seed)
    out = []
    n_edits = 0
    for f in base_folios:
        op = []
        for par in f["paras"]:
            body = [list(ln) for ln in par[1:]]
            rng.shuffle(body)
            orig_body = [list(ln) for ln in body]
            ops = []

            if mode == "TRUE_WRAP":
                for r in range(len(body) - 1):
                    la, lb = body[r], body[r + 1]
                    g_a = [(i, word_kt(w)) for i, w in enumerate(la) if word_kt(w) != -1]
                    g_b = [(i, word_kt(w)) for i, w in enumerate(lb) if word_kt(w) != -1]
                    if not g_a or not g_b:
                        continue
                    target = g_a[-1][1]
                    j, cur = g_b[0]
                    if cur != target and rng.random() < 0.22:
                        old_w = lb[j]
                        lb[j] = old_w.replace("k", "t") if target == 1 else old_w.replace("t", "k")
                        ops.append((r + 1, j, old_w))
            elif mode == "SLOW_WAVE":
                state = rng.choice([0, 1])
                for r, ln in enumerate(body):
                    if r > 0 and rng.random() < 0.25:
                        state ^= 1
                    for j, w in enumerate(ln):
                        cur = word_kt(w)
                        if cur != -1 and cur != state and rng.random() < 0.18:
                            old_w = w
                            ln[j] = old_w.replace("k", "t") if state == 1 else old_w.replace("t", "k")
                            ops.append((r, j, old_w))
            else:
                raise ValueError(mode)

            # Assert 100% round-trip exact restoration!
            chk = [list(ln) for ln in body]
            for r_i, j_i, old_w in reversed(ops):
                chk[r_i][j_i] = old_w
            assert chk == orig_body, f"100% RT FAILED in {mode}"
            n_edits += len(ops)
            op.append([list(par[0])] + body)
        out.append({"folio": f["folio"], "idx": f["idx"], "paras": op})
    print(f"  [RT OK] PLANT_{mode:10s}: {n_edits:4d} reversible edits verified 100.0% RT")
    return out


# ---------------------------------------------------------------------------
# Surgical Cross-Line k/t & e/ee Dissection
# ---------------------------------------------------------------------------

def pair_mi_and_same(pairs: list[tuple[int, int]]) -> tuple[float, float]:
    n = len(pairs)
    if n < 20:
        return 0.0, 0.0
    cxy = Counter(pairs)
    cx = Counter(a for a, _ in pairs)
    cy = Counter(b for _, b in pairs)
    mi = 1000.0 * sum((c / n) * math.log2((c * n) / (cx[a] * cy[b])) for (a, b), c in cxy.items())
    same = 100.0 * sum(1 for a, b in pairs if a == b) / n
    return mi, same


def dissect_corpus(folios: list[dict], feat_fn, body_only: bool = True, n_perm: int = 200, seed: int = 8411) -> dict:
    """
    Extract per-line feature sequences inside paragraphs (strictly BODY r>=1 if body_only=True)
    and evaluate against 200x within-paragraph body-line shuffle:
      1) FWD_WRAP (last(r) -> first(r+1))     : MI (mbit) & same% excess
      2) REV_DIAG (first(r) -> last(r+1))     : MI (mbit) & same% excess (time-reversed control!)
      3) WRAP_ADV = same(FWD) - same(REV)     : positive ONLY for true wrap carry, ~0 for slow wave!
      4) MEAN_CORR (r vs r+1)                 : within-para lag-1 line-mean correlation (r_lag1 vs shuf)
      5) DR2_WRAP (last(r) -> first(r+2))     : lag dr=2 excess
      6) CLOSE_VS_FAR                         : FWD_WRAP when dist_to_break <= 2 words vs >= 3 words!
      7) PARA_SLOPE                           : mean feature value on early vs late body lines
    """
    # Build per-paragraph list of line tuples: (first_val, last_val, line_mean, dist_last_from_end, dist_first_from_start)
    paras_data = []
    for f in folios:
        for par in f["paras"]:
            sub = par[1:] if body_only else par
            lrec = []
            for ln in sub:
                vals = [(i, feat_fn(w)) for i, w in enumerate(ln) if feat_fn(w) != -1]
                if not vals:
                    continue
                first_i, first_v = vals[0]
                last_i, last_v = vals[-1]
                dist_end = (len(ln) - 1) - last_i
                dist_start = first_i
                mean_v = sum(v for _, v in vals) / len(vals)
                lrec.append((first_v, last_v, mean_v, dist_end, dist_start))
            if len(lrec) >= 2:
                paras_data.append(lrec)

    def eval_stats(pdata):
        fwd_p, rev_p, dr2_p, close_p, far_p = [], [], [], [], []
        m_pairs_x, m_pairs_y = [], []
        for lrec in pdata:
            L = len(lrec)
            # Center line means within paragraph so correlation measures ONLY adjacent-line wave!
            pm = sum(x[2] for x in lrec) / L
            for i in range(L - 1):
                f1, l1, m1, de1, _ = lrec[i]
                f2, l2, m2, _, ds2 = lrec[i + 1]
                fwd_p.append((l1, f2))
                rev_p.append((f1, l2))
                m_pairs_x.append(m1 - pm)
                m_pairs_y.append(m2 - pm)
                if (de1 + ds2) <= 2:
                    close_p.append((l1, f2))
                else:
                    far_p.append((l1, f2))
            for i in range(L - 2):
                dr2_p.append((lrec[i][1], lrec[i + 2][0]))

        fwd_mi, fwd_sm = pair_mi_and_same(fwd_p)
        rev_mi, rev_sm = pair_mi_and_same(rev_p)
        dr2_mi, dr2_sm = pair_mi_and_same(dr2_p)
        cl_mi, cl_sm = pair_mi_and_same(close_p)
        fa_mi, fa_sm = pair_mi_and_same(far_p)
        if len(m_pairs_x) > 10:
            x = np.array(m_pairs_x); y = np.array(m_pairs_y)
            denom = math.sqrt(float(np.sum(x * x) * np.sum(y * y)))
            r_mean = float(np.sum(x * y) / denom) if denom > 1e-9 else 0.0
        else:
            r_mean = 0.0
        return (fwd_mi, fwd_sm, rev_mi, rev_sm, fwd_sm - rev_sm, r_mean, dr2_sm, cl_sm, fa_sm)

    obs = eval_stats(paras_data)

    # 200x within-paragraph body-line shuffle
    rng = random.Random(seed)
    nulls = []
    for _ in range(n_perm):
        sh = []
        for lrec in paras_data:
            c2 = list(lrec); rng.shuffle(c2); sh.append(c2)
        nulls.append(eval_stats(sh))
    na = np.array(nulls)

    # Also measure simple monotonic slope across paragraph (early half vs late half of body lines)
    early_v, late_v = [], []
    for lrec in paras_data:
        if len(lrec) >= 4:
            mid = len(lrec) // 2
            early_v.extend(x[2] for x in lrec[:mid])
            late_v.extend(x[2] for x in lrec[mid:])
    slope_pp = 100.0 * (float(np.mean(late_v)) - float(np.mean(early_v))) if early_v and late_v else 0.0

    def res_item(idx: int):
        ex = obs[idx] - float(np.mean(na[:, idx]))
        p = int(np.sum(na[:, idx] >= obs[idx]))
        return obs[idx], ex, p

    return {
        "n_pairs": sum(len(x) - 1 for x in paras_data),
        "fwd_mi": res_item(0),
        "fwd_sm": res_item(1),
        "rev_mi": res_item(2),
        "rev_sm": res_item(3),
        "wrap_adv": res_item(4),
        "r_mean": res_item(5),
        "dr2_sm": res_item(6),
        "close_sm": res_item(7),
        "far_sm": res_item(8),
        "slope_pp": slope_pp,
    }


def main():
    print("=" * 116)
    print("M84: Surgical Dissection of Cross-Line k/t Signal (True Line-Wrap Carry vs Slow Paragraph Wave vs FIRST_LINE)")
    print("=" * 116)

    b_zl = load_lang("zl", "B")
    b_it = load_lang("it", "B")
    a_zl = load_lang("zl", "A")
    a_it = load_lang("it", "A")
    m66_f = m77_mod.build_m66_codex_as_folios(8466)

    print("\n--- 1. Round-Trip Verification of Calibrated Plants ---")
    p_wrap = make_calibrated_plant(b_zl, "TRUE_WRAP", seed=8401)
    p_wave = make_calibrated_plant(b_zl, "SLOW_WAVE", seed=8402)

    hdr = (
        f"{'Corpus':18s} | {'N':>4s} | {'FWD_MI(ex,p)':>15s} | {'FWD_sm':>7s} | "
        f"{'REV_sm':>7s} | {'ADV(F-R,p)':>13s} | {'r_mean(ex,p)':>14s} | "
        f"{'dr2_sm':>7s} | {'Cls/Far':>11s} | {'Slope':>6s}"
    )

    print("\n--- 2. PURE BODY -> BODY (r >= 1, excluding FIRST_LINE) on k/t (200x within-para shuffle) ---")
    print(hdr)
    print("-" * len(hdr))
    for name, corp in [
        ("PLANT_TRUE_WRAP", p_wrap),
        ("PLANT_SLOW_WAVE", p_wave),
        ("M66_0PT_CODEX",   m66_f),
        ("CURRIER_B_ZL",    b_zl),
        ("CURRIER_B_IT",    b_it),
        ("CURRIER_A_ZL",    a_zl),
        ("CURRIER_A_IT",    a_it),
    ]:
        r = dissect_corpus(corp, word_kt, body_only=True, n_perm=200, seed=8411)
        print(
            f"{name:18s} | {r['n_pairs']:4d} | {r['fwd_mi'][1]:+7.2f} {r['fwd_mi'][2]:3d}/200 | "
            f"{r['fwd_sm'][1]:+6.2f}p | {r['rev_sm'][1]:+6.2f}p | "
            f"{r['wrap_adv'][1]:+5.2f} {r['wrap_adv'][2]:3d}/200 | "
            f"{r['r_mean'][1]:+6.3f} {r['r_mean'][2]:3d}/200 | "
            f"{r['dr2_sm'][1]:+6.2f}p | {r['close_sm'][1]:+4.1f}/{r['far_sm'][1]:+4.1f} | {r['slope_pp']:+5.1f}"
        )

    print("\n--- 3. ALL LINES (incl. FIRST -> SECOND) on k/t & PURE BODY on e/ee ---")
    for label, fn, bo in [("ALL_LINES_KT", word_kt, False), ("BODY_ONLY_EE", word_ee, True)]:
        print(f"  [{label}]")
        for name, corp in [("M66_0PT_CODEX", m66_f), ("CURRIER_B_ZL", b_zl), ("CURRIER_B_IT", b_it)]:
            r = dissect_corpus(corp, fn, body_only=bo, n_perm=200, seed=8421)
            print(
                f"  {name:16s} | {r['n_pairs']:4d} | {r['fwd_mi'][1]:+7.2f} {r['fwd_mi'][2]:3d}/200 | "
                f"{r['fwd_sm'][1]:+6.2f}p | {r['rev_sm'][1]:+6.2f}p | "
                f"{r['wrap_adv'][1]:+5.2f} {r['wrap_adv'][2]:3d}/200 | "
                f"{r['r_mean'][1]:+6.3f} {r['r_mean'][2]:3d}/200 | "
                f"{r['dr2_sm'][1]:+6.2f}p | {r['close_sm'][1]:+4.1f}/{r['far_sm'][1]:+4.1f} | {r['slope_pp']:+5.1f}"
            )


if __name__ == "__main__":
    main()
