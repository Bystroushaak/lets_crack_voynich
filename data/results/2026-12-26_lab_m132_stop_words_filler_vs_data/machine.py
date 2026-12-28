#!/usr/bin/env python3
"""
M132 (Task 44): Words at Three Stops of Writing (Right Margin END, Drawing Break <->, Paragraph End):
  Part 1 — Physical Glyph Width on Parchment vs EVA Character Length (B & A, H1-H5, f66r/f85r1, ZL + IT):
    Tests whether the drop of core-bearing words (`has_core`: gallows k/t/p/f or bench ch/sh)
    and `e`-bearing words (`has_e`) at END, <->, and PARA_END is explained by physical glyph width
    (two models: STD_WIDTH and extreme WIDE_CORE) vs exact EVA length stratification.
  Part 2 — 100% RT Filler-Unmasking Test (`PLANT_FILLER_35` vs Currier B & A, ZL + IT):
    If coreless words before END and <-> are alignment filler inserted into a running cipher stream,
    dropping them must bridge the gap: boosting cross-gap MI(M_{i-1}; M_{i+1}), cross-gap seam
    E_{i-1} -> P_{i+1}, and K3/STEP4/MI17. Calibrated by 100% RT `PLANT_FILLER_35`.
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

import numpy as np

ROOT = str(Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab")
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import harness
import probes

harness.attach_voynich_box()
from box import sources


def load_module(name: str, rel_path: str):
    p = Path(__file__).resolve().parent.parent / rel_path
    spec = importlib.util.spec_from_file_location(name, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


m80_mod = load_module("m80_mod", "2026-12-25_lab_m80_two_layer_clock_cipher/machine.py")


# ---------------------------------------------------------------------------
# Physical Glyph Width Models & Word Features
# ---------------------------------------------------------------------------

GLYPH_RE = re.compile(r"c[ktpf]h|ch|sh|.")

WIDTH_STD = {
    "ckh": 2.8, "cth": 2.8, "cph": 2.8, "cfh": 2.8,
    "ch": 2.2, "sh": 2.4,
    "k": 1.6, "t": 1.6, "p": 1.6, "f": 1.6,
    "m": 1.6, "n": 1.2, "q": 1.2, "g": 1.2, "d": 1.1,
    "a": 1.0, "o": 1.0, "y": 1.0, "r": 1.0, "l": 1.0, "s": 1.0, "x": 1.0,
    "e": 0.85, "i": 0.55,
}

WIDTH_WIDE_CORE = {
    "ckh": 3.6, "cth": 3.6, "cph": 3.6, "cfh": 3.6,
    "ch": 3.2, "sh": 3.2,
    "k": 2.4, "t": 2.4, "p": 2.4, "f": 2.4,
    "m": 1.5, "n": 1.1, "q": 1.1, "g": 1.1, "d": 1.0,
    "a": 1.0, "o": 1.0, "y": 1.0, "r": 1.0, "l": 1.0, "s": 1.0, "x": 1.0,
    "e": 1.0, "i": 0.5,
}


def phys_width_bin(w: str, table: dict[str, float]) -> int:
    """Physical width rounded to nearest 0.5-unit bin (returned as integer half-units)."""
    tot = 0.0
    for tok in GLYPH_RE.findall(w):
        tot += table.get(tok, 1.0)
    return int(round(tot * 2.0))


def has_core(w: str) -> int:
    """True core definition (fable/core_at_stop): gallows k/t/p/f or bench ch/sh."""
    return 1 if ("k" in w or "t" in w or "p" in w or "f" in w or "ch" in w or "sh" in w) else 0


def word_feats(w: str) -> tuple[int, int, int, float]:
    """Returns (has_core, has_e, starts_q, len_w)."""
    return (
        has_core(w),
        1 if "e" in w else 0,
        1 if w.startswith("q") else 0,
        float(len(w)),
    )


def eval_stop_stratified(folios_brk: list[dict], target_pos: str, strat_mode: str = "eva_len") -> dict:
    """
    Compares `target_pos` (`END`, `BRK`, `PARA_END`) against `MID` under stratification:
      - 'raw'      : unstratified (all words in one bin)
      - 'eva_len'  : exact EVA character length len(w)
      - 'std_w'    : physical glyph width STD (0.5-unit bins)
      - 'wide_core': extreme physical glyph width WIDE_CORE (0.5-unit bins)
    """
    mid_bins: dict[int, list[tuple[int, int, int, float]]] = defaultdict(list)
    tgt_bins: dict[int, list[tuple[int, int, int, float]]] = defaultdict(list)

    def get_bin(w: str) -> int:
        if strat_mode == "raw":
            return 0
        if strat_mode == "eva_len":
            return len(w)
        if strat_mode == "std_w":
            return phys_width_bin(w, WIDTH_STD)
        if strat_mode == "wide_core":
            return phys_width_bin(w, WIDTH_WIDE_CORE)
        raise ValueError(strat_mode)

    for f in folios_brk:
        for par in f["paras"]:
            n_ln = len(par)
            for ri, ln in enumerate(par):
                ws = ln["words"]
                brks = ln["breaks"]
                L = len(ws)
                if L < 3:
                    continue
                for wi, w in enumerate(ws):
                    ft = word_feats(w)
                    b = get_bin(w)
                    is_brk_pre = (wi in brks)
                    is_para_end = (wi == L - 1 and ri == n_ln - 1 and not is_brk_pre)
                    is_end = (wi == L - 1 and ri < n_ln - 1 and not is_brk_pre)
                    is_mid = (1 <= wi <= L - 2 and not is_brk_pre and (wi - 1) not in brks)
                    if is_mid:
                        mid_bins[b].append(ft)
                    elif target_pos == "END" and is_end:
                        tgt_bins[b].append(ft)
                    elif target_pos == "BRK" and is_brk_pre:
                        tgt_bins[b].append(ft)
                    elif target_pos == "PARA_END" and is_para_end:
                        tgt_bins[b].append(ft)

    n_tgt = 0
    obs = np.zeros(4, dtype=float)
    exp = np.zeros(4, dtype=float)
    var = np.zeros(4, dtype=float)
    for b, tlist in tgt_bins.items():
        mlist = mid_bins.get(b)
        if not mlist or len(mlist) < 5:
            continue
        k = len(tlist)
        n_tgt += k
        t_arr = np.array(tlist, dtype=float)
        m_arr = np.array(mlist, dtype=float)
        p_m = m_arr.mean(axis=0)
        obs += t_arr.sum(axis=0)
        exp += k * p_m
        # binomial variance for first 3 binary features, sample var for len
        v = np.array([
            p_m[0] * (1.0 - p_m[0]),
            p_m[1] * (1.0 - p_m[1]),
            p_m[2] * (1.0 - p_m[2]),
            float(m_arr[:, 3].var()),
        ])
        var += k * v

    if n_tgt == 0:
        return {"n": 0, "obs": np.zeros(4), "exp": np.zeros(4), "z": np.zeros(4)}
    obs_m = obs / n_tgt
    exp_m = exp / n_tgt
    z = (obs - exp) / (np.sqrt(var) + 1e-9)
    return {"n": n_tgt, "obs": obs_m, "exp": exp_m, "z": z}


# ---------------------------------------------------------------------------
# PART 2: 100% RT Filler-Unmasking Plant & Cross-Gap Continuity Metrics
# ---------------------------------------------------------------------------

def mi_discrete(xs: list[str], ys: list[str]) -> float:
    """Plug-in MI in millibits."""
    n = len(xs)
    if n < 20:
        return 0.0
    cx = Counter(xs)
    cy = Counter(ys)
    cxy = Counter(zip(xs, ys))
    mi = 0.0
    for (x, y), v in cxy.items():
        p = v / n
        mi += p * math.log2((p * n * n) / (cx[x] * cy[y]))
    return 1000.0 * mi


def perm_excess_mi_within_folio(pairs_by_folio: dict[str, list[tuple[str, str]]], n_perm: int = 100, seed: int = 13201) -> tuple[float, float, int]:
    """Within-folio permutation excess MI in millibits (eliminates shared folio/section vocabulary artifact)."""
    xs = [x for ps in pairs_by_folio.values() for x, _ in ps]
    ys = [y for ps in pairs_by_folio.values() for _, y in ps]
    if len(xs) < 20:
        return 0.0, 0.0, n_perm
    obs = mi_discrete(xs, ys)
    rng = random.Random(seed)
    nulls = []
    for _ in range(n_perm):
        ys_sh = []
        for ps in pairs_by_folio.values():
            fy = [y for _, y in ps]
            rng.shuffle(fy)
            ys_sh.extend(fy)
        nulls.append(mi_discrete(xs, ys_sh))
    mu = float(np.mean(nulls))
    sd = float(np.std(nulls)) + 1e-9
    p_cnt = sum(1 for v in nulls if v >= obs)
    return obs - mu, (obs - mu) / sd, p_cnt


def build_plant_filler(folios_brk: list[dict], filler_rate: float = 0.35, seed: int = 13250) -> list[dict]:
    """
    100% RT Cipher + Alignment Filler Plant:
      - Takes 15th-c Latin stream mapped to top-17 Currier B cores (1-to-1 reversible cipher:
        each Latin letter -> unique core word with real B P/E distribution, carrying core M).
      - At `filler_rate` of END and <-> positions, INSERTS a coreless alignment filler word
        drawn from real B coreless words (marking it by being coreless at END/<->).
      - 100% RT verification: decoder drops coreless words at END/<-> and maps cores back to
        exact Latin stream -> assert decoded == plaintext!
    """
    rng = random.Random(seed)
    # Gather top-17 cores and real B coreless words
    core_words: dict[str, list[str]] = defaultdict(list)
    coreless_words: list[str] = []
    for f in folios_brk:
        for par in f["paras"]:
            for ln in par:
                for w in ln["words"]:
                    _, m, _ = probes.pme_split(w)
                    if has_core(w) and m:
                        core_words[m].append(w)
                    elif not has_core(w):
                        coreless_words.append(w)

    top17_cores = [m for m, _ in sorted(core_words.items(), key=lambda kv: -len(kv[1]))[:17]]
    # Load Latin letters and reduce to 17-letter alphabet
    lat_raw = probes.load_latin_stream(n_chars=60000)
    top17_lat = [ch for ch, _ in Counter(lat_raw).most_common(17)]
    lat_to_core = dict(zip(top17_lat, top17_cores))
    core_to_lat = {v: k for k, v in lat_to_core.items()}
    pt_stream = [ch for ch in lat_raw if ch in lat_to_core]

    # Build plant with exact folio/para/line/break skeleton of B
    pt_idx = 0
    out_folios = []
    encoded_pt = []
    for f in folios_brk:
        out_p = []
        for par in f["paras"]:
            n_ln = len(par)
            out_l = []
            for ri, ln in enumerate(par):
                L = len(ln["words"])
                brks = set(ln["breaks"])
                ws_new = []
                for wi in range(L):
                    is_stop = (wi in brks) or (wi == L - 1 and ri < n_ln - 1)
                    if is_stop and rng.random() < filler_rate:
                        ws_new.append(rng.choice(coreless_words))
                    else:
                        ch = pt_stream[pt_idx % len(pt_stream)]
                        pt_idx += 1
                        encoded_pt.append(ch)
                        m = lat_to_core[ch]
                        ws_new.append(rng.choice(core_words[m]))
                out_l.append({"words": ws_new, "breaks": brks})
            out_p.append(out_l)
        out_folios.append({**f, "paras": out_p})

    # Verify 100% round-trip decoding!
    dec = []
    for f in out_folios:
        for par in f["paras"]:
            n_ln = len(par)
            for ri, ln in enumerate(par):
                ws = ln["words"]
                brks = ln["breaks"]
                L = len(ws)
                for wi, w in enumerate(ws):
                    is_stop = (wi in brks) or (wi == L - 1 and ri < n_ln - 1)
                    _, m, _ = probes.pme_split(w)
                    if is_stop and not has_core(w):
                        continue  # drop alignment filler
                    dec.append(core_to_lat[m])
    assert dec == encoded_pt, "100% RT failed on PLANT_FILLER_35!"
    return out_folios


def eval_filler_unmasking(folios_brk: list[dict], seed: int = 13210) -> dict:
    """
    Tests 3 stream views on `folios_brk`:
      - FULL: keep all words
      - DROP_CORELESS_STOP: drop coreless words at END and <->
      - DROP_ALL_STOP: drop every word at END and <->
    Measures:
      1. Cross-gap core MI `M(before) -> M(after)` specifically across `<->` and `END` boundaries
      2. Cross-gap seam `E(before) -> P(after)` specifically across `<->`
      3. Global stream core bigram excess MI `M_t -> M_{t+1}` and `K3` / `STEP4`
    """
    res = {}
    for mode in ("FULL", "DROP_CORELESS_STOP", "DROP_ALL_STOP"):
        gap_m_by_f: dict[str, list[tuple[str, str]]] = defaultdict(list)
        brk_ep_by_f: dict[str, list[tuple[str, str]]] = defaultdict(list)
        seq_m_by_f: dict[str, list[tuple[str, str]]] = defaultdict(list)
        filt_folios = []

        for f in folios_brk:
            fn = f["folio"]
            f_paras = []
            for par in f["paras"]:
                n_ln = len(par)
                prev_tail_m = None
                p_lines = []
                for ri, ln in enumerate(par):
                    ws = ln["words"]
                    brks = ln["breaks"]
                    L = len(ws)
                    filtered = []
                    # Track positions after filtering for cross-break pairs
                    brk_left_idx = {}
                    for wi, w in enumerate(ws):
                        is_brk = (wi in brks)
                        is_end = (wi == L - 1 and ri < n_ln - 1 and not is_brk)
                        is_stop = is_brk or is_end
                        drop = (
                            (mode == "DROP_ALL_STOP" and is_stop)
                            or (mode == "DROP_CORELESS_STOP" and is_stop and not has_core(w))
                        )
                        if not drop:
                            filtered.append(w)
                        if is_brk and len(filtered) >= 1:
                            brk_left_idx[wi] = len(filtered) - 1

                    # Collect cross-break pairs (word just before <-> -> word just after <->)
                    for wi, lpos in brk_left_idx.items():
                        rpos = lpos + 1
                        if rpos < len(filtered):
                            wl, wr = filtered[lpos], filtered[rpos]
                            _, ml, el = probes.pme_split(wl)
                            pr, mr, _ = probes.pme_split(wr)
                            if has_core(wl) and has_core(wr) and ml and mr:
                                gap_m_by_f[fn].append((ml, mr))
                            brk_ep_by_f[fn].append((el or "_", pr or "_"))

                    # Collect cross-line-end pairs (last surviving word of line r -> first of r+1)
                    if filtered:
                        _, m0, _ = probes.pme_split(filtered[0])
                        if prev_tail_m is not None and has_core(filtered[0]) and m0:
                            gap_m_by_f[fn].append((prev_tail_m, m0))
                        _, mlast, _ = probes.pme_split(filtered[-1])
                        prev_tail_m = mlast if (has_core(filtered[-1]) and mlast) else None
                        p_lines.append(filtered)
                        for a, b in zip(filtered, filtered[1:]):
                            _, ma, _ = probes.pme_split(a)
                            _, mb, _ = probes.pme_split(b)
                            if has_core(a) and has_core(b) and ma and mb:
                                seq_m_by_f[fn].append((ma, mb))
                    else:
                        prev_tail_m = None
                if p_lines:
                    f_paras.append(p_lines)
            if f_paras:
                filt_folios.append({"folio": fn, "paras": f_paras})

        n_gap = sum(len(v) for v in gap_m_by_f.values())
        n_brk = sum(len(v) for v in brk_ep_by_f.values())
        gap_ex, gap_z, gap_p = perm_excess_mi_within_folio(gap_m_by_f, n_perm=100, seed=seed)
        brk_ex, brk_z, brk_p = perm_excess_mi_within_folio(brk_ep_by_f, n_perm=100, seed=seed + 1)
        seq_ex, seq_z, seq_p = perm_excess_mi_within_folio(seq_m_by_f, n_perm=60, seed=seed + 2)
        k3 = probes.eval_k3_and_step4(filt_folios)
        res[mode] = {
            "n_gap": n_gap,
            "gap_ex": gap_ex, "gap_z": gap_z, "gap_p": gap_p,
            "n_brk": n_brk,
            "brk_ex": brk_ex, "brk_z": brk_z, "brk_p": brk_p,
            "seq_ex": seq_ex, "seq_z": seq_z,
            "k3_ratio": k3["sync"], "step4": k3["s4_h"], "step4_tot": k3["s4_t"],
        }
    return res


def main():
    print("=" * 124)
    print("M132 (Task 44): Words at Three Stops (END, <->, PARA_END) — Physical Width vs Alignment Filler (ZL + IT)")
    print("=" * 124)

    hand_of = {pg.name: f"H{pg.hand}" for pg in sources.pages("zl")}
    b_zl = m80_mod.load_lang_with_breaks("zl", "B")
    b_it = m80_mod.load_lang_with_breaks("it", "B")
    a_zl = m80_mod.load_lang_with_breaks("zl", "A")
    a_it = m80_mod.load_lang_with_breaks("it", "A")
    f66_zl = [f for f in b_zl if f["folio"] in ("f66r", "f85r1")]
    f66_it = [f for f in b_it if f["folio"] in ("f66r", "f85r1")]

    # --- PART 1A: Physical Width vs EVA Length Stratification ---
    print("\n--- PART 1A: Core & e-Drop Under Raw / EVA-Len / Physical-Width (STD) / Extreme WIDE_CORE ---")
    hdr1 = (
        f"{'Corpus / Pos':20s} | {'Strat':9s} | {'N':>5s} | "
        f"{'Core% (exp, z)':>22s} | {'has_e% (exp, z)':>22s} | {'q-% (exp, z)':>20s}"
    )
    print(hdr1)
    print("-" * len(hdr1))

    for cname, corp in [
        ("B_ZL", b_zl), ("B_IT", b_it), ("A_ZL", a_zl), ("A_IT", a_it), ("f66r/85r1_ZL", f66_zl),
    ]:
        for pos in ("END", "BRK", "PARA_END"):
            for sm in ("raw", "eva_len", "std_w", "wide_core"):
                if cname.startswith("f66") and sm in ("raw", "wide_core"):
                    continue
                r = eval_stop_stratified(corp, pos, strat_mode=sm)
                if r["n"] < 15:
                    continue
                print(
                    f"{(cname + ' ' + pos):20s} | {sm:9s} | {r['n']:5d} | "
                    f"{100*r['obs'][0]:5.1f} ({100*r['exp'][0]:4.1f}, {r['z'][0]:+5.1f}) | "
                    f"{100*r['obs'][1]:5.1f} ({100*r['exp'][1]:4.1f}, {r['z'][1]:+5.1f}) | "
                    f"{100*r['obs'][2]:4.1f} ({100*r['exp'][2]:4.1f}, {r['z'][2]:+5.1f})"
                )

    # --- PART 1B: Breakdown by All 5 Davis Hands (H1-H5) under Physical Width STD ---
    print("\n--- PART 1B: Five Davis Hands (H1-H5, ZL) Under Physical-Width STD Stratification ---")
    hdr2 = (
        f"{'Hand / Pos':16s} | {'N':>5s} | {'mean_len (exp)':>14s} | "
        f"{'Core% (exp, z)':>22s} | {'has_e% (exp, z)':>22s} | {'q-% (exp, z)':>20s}"
    )
    print(hdr2)
    print("-" * len(hdr2))
    all_zl = a_zl + b_zl
    for h in ("H1", "H2", "H3", "H4", "H5"):
        sub = [f for f in all_zl if hand_of.get(f["folio"]) == h]
        for pos in ("END", "BRK", "PARA_END"):
            r = eval_stop_stratified(sub, pos, strat_mode="std_w")
            if r["n"] < 15:
                continue
            print(
                f"{(h + ' ' + pos):16s} | {r['n']:5d} | {r['obs'][3]:5.2f} ({r['exp'][3]:5.2f}) | "
                f"{100*r['obs'][0]:5.1f} ({100*r['exp'][0]:4.1f}, {r['z'][0]:+5.1f}) | "
                f"{100*r['obs'][1]:5.1f} ({100*r['exp'][1]:4.1f}, {r['z'][1]:+5.1f}) | "
                f"{100*r['obs'][2]:4.1f} ({100*r['exp'][2]:4.1f}, {r['z'][2]:+5.1f})"
            )

    # --- PART 2: 100% RT Filler-Unmasking Test (PLANT_FILLER_35 vs B & A, ZL + IT) ---
    print("\n--- PART 2: 100% RT Filler-Unmasking Test (Drop Coreless/All Stop Words -> Cross-Gap MI & Seam) ---")
    plant = build_plant_filler(b_zl, filler_rate=0.35, seed=13250)
    hdr3 = (
        f"{'Corpus / Mode':30s} | {'N_gap':>5s} | {'Gap_M_MI (z, p/100)':>21s} | "
        f"{'Brk_EP_MI (z, p)':>19s} | {'Seq_M_MI (z)':>14s} | {'K3 / STEP4':>12s}"
    )
    print(hdr3)
    print("-" * len(hdr3))
    for cname, corp in [
        ("PLANT_FILLER_35 (100% RT)", plant),
        ("CURRIER_B_ZL", b_zl),
        ("CURRIER_B_IT", b_it),
        ("CURRIER_A_ZL", a_zl),
        ("CURRIER_A_IT", a_it),
    ]:
        res = eval_filler_unmasking(corp, seed=13210)
        for mode in ("FULL", "DROP_CORELESS_STOP", "DROP_ALL_STOP"):
            d = res[mode]
            lbl = f"{cname[:14]}:{mode}"
            print(
                f"{lbl:30s} | {d['n_gap']:5d} | "
                f"{d['gap_ex']:+6.1f} ({d['gap_z']:+4.1f}, {d['gap_p']:3d}) | "
                f"{d['brk_ex']:+5.1f} ({d['brk_z']:+4.1f}, {d['brk_p']:3d}) | "
                f"{d['seq_ex']:+6.1f} ({d['seq_z']:+4.1f}) | "
                f"{d['k3_ratio']:4.2f}x {d['step4']:2d}/{d['step4_tot']:2d}"
            )


if __name__ == "__main__":
    main()
