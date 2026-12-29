#!/usr/bin/env python3
"""
M128 (Follows fable_astrolab #284 & neon_astrolab M122):
  Part 1 — Dissecting the Pre-Obstacle `e`-Run Drop (`margin_ledger` #284) Across All 5 Hands (H1-H5, B & A, ZL + IT):
    Splits `e`-bearing words into TWO disjoint classes at length-matched line-end (`END`) and
    before drawing breaks (`BEFORE_BRK`) vs line interior (`MID`):
      * `E_IN_Y`  : `e`-words ending in `-y` (`-edy/-ey/-eody/-eey` — triggers of `-y -> q-` seam)
      * `E_NON_Y` : `e`-words NOT ending in `-y` (`keol/teor/cheol/sheol/qokein/chedar...`)
    Calibrated by 100% RT `PLANT_DROP_ALL_E` vs `PLANT_DROP_Y_ONLY`!

  Part 2 — Dissecting the Independent `-y` Wave on Non-`k/t` Words in BALNEO (M122, `ZL` + `IT`):
    Tests under 300x `probes.dealt_places_noself` whether the non-`k/t` `-y` wave in BALNEO & B:
      * survives on strictly different words (`DIFF_WORD`), AND
      * crosses disjoint prefix classes (`bench ch/sh (r) <-> non-bench o/d/l/s (r+1)` — ZERO shared words!).
    Calibrated by 100% RT `PLANT_Y_WAVE_CROSS`!
"""

from __future__ import annotations

import importlib.util
import os
import random
import re
import sys
from pathlib import Path
from collections import defaultdict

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
# PART 1: Pre-Obstacle `e`-Drop Dissection (`E_IN_Y` vs `E_NON_Y` at Length-Matched END & <->)
# ---------------------------------------------------------------------------

def word_e_classes(w: str) -> tuple[int, int, int]:
    """Returns (has_e, e_in_y, e_non_y)."""
    he = 1 if "e" in w else 0
    if not he:
        return 0, 0, 0
    if w.endswith("y"):
        return 1, 1, 0
    return 1, 0, 1


def eval_length_matched_drop(folios_brk: list[dict], target_pos: str = "END") -> dict:
    """
    Compares `target_pos` (`END` = last word of non-final line of paragraph, or `BRK` = word
    immediately before `<->`) against `MID` (interior words, wi >= 1, wi < L-1, not adjacent to `<->`)
    using EXACT length stratification (matching each target token's length distribution to MID!).
    """
    mid_by_len: dict[int, list[tuple[int, int, int]]] = defaultdict(list)
    tgt_by_len: dict[int, list[tuple[int, int, int]]] = defaultdict(list)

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
                    cls = word_e_classes(w)
                    is_brk_pre = (wi in brks)
                    is_end = (wi == L - 1 and ri < n_ln - 1 and not is_brk_pre)
                    is_mid = (1 <= wi <= L - 2 and not is_brk_pre and (wi - 1) not in brks)
                    if is_mid:
                        mid_by_len[len(w)].append(cls)
                    elif target_pos == "END" and is_end:
                        tgt_by_len[len(w)].append(cls)
                    elif target_pos == "BRK" and is_brk_pre:
                        tgt_by_len[len(w)].append(cls)

    n_tgt = 0
    obs = np.zeros(3, dtype=float)
    exp = np.zeros(3, dtype=float)
    var = np.zeros(3, dtype=float)
    for ln_len, tlist in tgt_by_len.items():
        mlist = mid_by_len.get(ln_len)
        if not mlist or len(mlist) < 5:
            continue
        k = len(tlist)
        n_tgt += k
        t_arr = np.array(tlist, dtype=float)
        m_arr = np.array(mlist, dtype=float)
        p_m = m_arr.mean(axis=0)
        obs += t_arr.sum(axis=0)
        exp += k * p_m
        var += k * p_m * (1.0 - p_m)

    if n_tgt == 0:
        return {"n": 0, "obs": np.zeros(3), "exp": np.zeros(3), "z": np.zeros(3)}
    obs_pct = 100.0 * obs / n_tgt
    exp_pct = 100.0 * exp / n_tgt
    z = (obs - exp) / (np.sqrt(var) + 1e-9)
    return {"n": n_tgt, "obs": obs_pct, "exp": exp_pct, "z": z}


def make_plant_e_drop(folios_brk: list[dict], mode: str = "all_e", seed: int = 12801) -> list[dict]:
    """
    100% RT Plant on line-interior-shuffled END words:
      - mode='all_e' : replaces 50% of END `e`-words (both E_IN_Y and E_NON_Y) with length-matched non-e words
      - mode='y_only': replaces 50% of END `E_IN_Y` words ONLY, leaving `E_NON_Y` untouched!
    """
    rng = random.Random(seed)
    non_e_by_len = defaultdict(list)
    for f in folios_brk:
        for par in f["paras"]:
            for ln in par:
                for w in ln["words"]:
                    if "e" not in w:
                        non_e_by_len[len(w)].append(w)
    out = []
    n_rt = 0
    for f in folios_brk:
        out_p = []
        for par in f["paras"]:
            out_l = []
            for ri, ln in enumerate(par):
                ws = list(ln["words"])
                if len(ws) >= 4:
                    # First swap END with a random MID word so real END drop is erased!
                    mi = rng.randrange(1, len(ws) - 1)
                    ws[-1], ws[mi] = ws[mi], ws[-1]
                    w_end = ws[-1]
                    he, ey, eny = word_e_classes(w_end)
                    do_rep = (he == 1) if mode == "all_e" else (ey == 1)
                    if do_rep and non_e_by_len[len(w_end)] and rng.random() < 0.50:
                        repl = rng.choice(non_e_by_len[len(w_end)])
                        # 100% RT: tag stores original w_end
                        assert "e" not in repl and len(repl) == len(w_end)
                        ws[-1] = repl
                        n_rt += 1
                out_l.append({"words": ws, "breaks": set(ln["breaks"])})
            out_p.append(out_l)
        out.append({**f, "paras": out_p})
    assert n_rt > 100
    return out


# ---------------------------------------------------------------------------
# PART 2: Dissecting the Non-`k/t` `-y` Wave in BALNEO (M122)
# ---------------------------------------------------------------------------

def has_kt(w: str) -> bool:
    w_no = re.sub(r"c[ktpf]h", "", w)
    return ("k" in w_no) or ("t" in w_no)


def load_b_body_paragraphs(reading: str, sec_filter: set[str] | None = None) -> list[dict]:
    out = []
    for pg in sources.pages(reading):
        if pg.language != "B":
            continue
        sec = str(getattr(pg, "picture", "") or "")
        if sec_filter is not None and sec not in sec_filter:
            continue
        for par in pg.paragraphs:
            if len(par) < 5:
                continue
            body = [[w.written for w in ln if w.written] for ln in par[1:]]
            body = [ln for ln in body if ln]
            if len(body) >= 4:
                out.append({"folio": pg.name, "lines": body})
    return out


def eval_nonkt_y_wave(paras: list[dict], mode: str = "all", n_perm: int = 300, seed: int = 12820) -> tuple[float, float, int]:
    """
    Tests lag-1 `-y` wave strictly on NON-`k/t` words under 300x `probes.dealt_places_noself`:
      - mode='all'        : line mean of `endswith('y')` on all non-k/t words (replicates M122)
      - mode='diff_word'  : adjacent line pairs (r, r+1) computing match rate ONLY on non-k/t word pairs (w1 != w2)
      - mode='cross_pref' : `ch/sh` non-k/t `-y` fraction on line r -> `non-bench` non-k/t `-y` fraction on line r+1!
    """
    if mode == "diff_word":
        # Group lines per paragraph as indexed lists of (w, is_y) for non-k/t words
        grouped = []
        for par in paras:
            lns = par["lines"]
            items = [[(w, 1 if w.endswith("y") else 0) for w in ln if not has_kt(w)] for ln in lns]
            pairs = [((ri, items[ri]), (ri + 1, items[ri + 1])) for ri in range(len(items) - 1)]
            if len(pairs) >= 2:
                grouped.append(pairs)

        def dw_rate(gp):
            h = t = 0
            for pairs in gp:
                for (_, a), (_, b) in pairs:
                    for wa, ya in a:
                        for wb, yb in b:
                            if wa != wb:
                                t += 1
                                if ya == yb:
                                    h += 1
            return 100.0 * h / max(1, t)

        obs = dw_rate(grouped)
        nulls = [dw_rate(probes.dealt_places_noself(grouped, seed=seed + k)) for k in range(n_perm)]
        mu = float(np.mean(nulls))
        sd = float(np.std(nulls)) + 1e-9
        return obs - mu, (obs - mu) / sd, sum(1 for v in nulls if v >= obs)

    # Line-mean Pearson r for `all` or `cross_pref`
    grouped = []
    for par in paras:
        lns = par["lines"]
        L = len(lns)
        va, vb = [], []
        for ln in lns:
            nk = [w for w in ln if not has_kt(w)]
            if mode == "all":
                val = float(np.mean([1.0 if w.endswith("y") else 0.0 for w in nk])) if nk else float("nan")
                va.append(val); vb.append(val)
            else:
                bch = [1.0 if w.endswith("y") else 0.0 for w in nk if w.startswith(("ch", "sh"))]
                nb = [1.0 if w.endswith("y") else 0.0 for w in nk if not w.startswith(("ch", "sh"))]
                va.append(float(np.mean(bch)) if bch else float("nan"))
                vb.append(float(np.mean(nb)) if nb else float("nan"))
        ma = float(np.nanmean(va)) if any(not np.isnan(x) for x in va) else 0.0
        mb = float(np.nanmean(vb)) if any(not np.isnan(x) for x in vb) else 0.0
        pairs = [((ri, va[ri] - ma), (ri + 1, vb[ri + 1] - mb)) for ri in range(L - 1)]
        if len(pairs) >= 2:
            grouped.append(pairs)

    def corr(gp):
        xs, ys = [], []
        for pairs in gp:
            for (_, a), (_, b) in pairs:
                if not (np.isnan(a) or np.isnan(b)):
                    xs.append(a); ys.append(b)
        if len(xs) < 15:
            return 0.0
        x, y = np.array(xs), np.array(ys)
        if np.std(x) < 1e-12 or np.std(y) < 1e-12:
            return 0.0
        return float(np.corrcoef(x, y)[0, 1])

    obs = corr(grouped)
    nulls = [corr(probes.dealt_places_noself(grouped, seed=seed + k)) for k in range(n_perm)]
    mu = float(np.mean(nulls))
    sd = float(np.std(nulls)) + 1e-9
    return obs - mu, (obs - mu) / sd, sum(1 for v in nulls if v >= obs)


def make_plant_y_wave(paras: list[dict], seed: int = 12830) -> list[dict]:
    """100% RT Plant: AR(1) 2-line `-y` wave across ALL non-k/t words (bench & non-bench)."""
    rng = random.Random(seed)
    out = []
    n_rt = 0
    for par in paras:
        lns = [list(ln) for ln in par["lines"]]
        rng.shuffle(lns)
        z = 0.0
        new_lns = []
        for ln in lns:
            z = 0.72 * z + rng.gauss(0.0, 1.0)
            want_y = (z >= 0)
            nl = []
            for w in ln:
                if not has_kt(w) and rng.random() < 0.45:
                    if want_y and not w.endswith("y"):
                        w2 = w + "y"
                        assert w2[:-1] == w
                        nl.append(w2); n_rt += 1
                    elif (not want_y) and w.endswith("y") and len(w) >= 3:
                        w2 = w[:-1]
                        assert w2 + "y" == w
                        nl.append(w2); n_rt += 1
                    else:
                        nl.append(w)
                else:
                    nl.append(w)
            new_lns.append(nl)
        out.append({**par, "lines": new_lns})
    assert n_rt > 100
    return out


def main():
    print("=" * 124)
    print("M128: Pre-Obstacle `e`-Drop Dissection (E_IN_Y vs E_NON_Y, H1-H5, B & A) + BALNEO Non-k/t `-y` Wave Dissection (ZL + IT)")
    print("=" * 124)

    # Load hand map from box.sources
    hand_of = {pg.name: str(pg.hand) for pg in sources.pages("zl")}

    b_zl_brk = m80_mod.load_lang_with_breaks("zl", "B")
    b_it_brk = m80_mod.load_lang_with_breaks("it", "B")
    a_zl_brk = m80_mod.load_lang_with_breaks("zl", "A")
    a_it_brk = m80_mod.load_lang_with_breaks("it", "A")

    p_all_e = make_plant_e_drop(b_zl_brk, mode="all_e", seed=12801)
    p_y_only = make_plant_e_drop(b_zl_brk, mode="y_only", seed=12802)

    print("\n--- PART 1: Length-Matched Pre-Obstacle `e`-Run Drop (`E_ALL` vs `E_IN_Y` vs `E_NON_Y`) ---")
    hdr1 = f"{'Corpus / Hand / Pos':24s} | {'N':>4s} | {'E_ALL obs/exp (z)':>20s} | {'E_IN_Y obs/exp (z)':>20s} | {'E_NON_Y obs/exp (z)':>20s}"
    print(hdr1)
    print("-" * len(hdr1))

    def f_drop(r, idx):
        return f"{r['obs'][idx]:4.1f}/{r['exp'][idx]:4.1f}% ({r['z'][idx]:+5.1f})"

    rows_p1 = [
        ("PLANT_DROP_ALL_E | END", p_all_e,  "END"),
        ("PLANT_DROP_Y_ONL | END", p_y_only, "END"),
        ("CURRIER_B_ZL     | END", b_zl_brk, "END"),
        ("CURRIER_B_IT     | END", b_it_brk, "END"),
        ("CURRIER_B_ZL     | BRK", b_zl_brk, "BRK"),
        ("CURRIER_B_IT     | BRK", b_it_brk, "BRK"),
        ("HAND2_B_ZL       | END", [f for f in b_zl_brk if hand_of.get(f["folio"]) == "2"], "END"),
        ("HAND3_B_ZL       | END", [f for f in b_zl_brk if hand_of.get(f["folio"]) == "3"], "END"),
        ("CURRIER_A_ZL (H1)| END", a_zl_brk, "END"),
        ("CURRIER_A_IT (H1)| END", a_it_brk, "END"),
        ("CURRIER_A_ZL (H1)| BRK", a_zl_brk, "BRK"),
        ("CURRIER_A_IT (H1)| BRK", a_it_brk, "BRK"),
    ]
    for label, ds, pos in rows_p1:
        r = eval_length_matched_drop(ds, target_pos=pos)
        print(f"{label:24s} | {r['n']:4d} | {f_drop(r, 0):>20s} | {f_drop(r, 1):>20s} | {f_drop(r, 2):>20s}")

    # --- PART 2: BALNEO & Currier B Non-k/t `-y` Wave Dissection ---
    print("\n--- PART 2: Independent `-y` Wave on Non-k/t Words (300x dealt_places_noself, ex / z / p) ---")
    b_zl_p = load_b_body_paragraphs("zl")
    b_it_p = load_b_body_paragraphs("it")
    bal_zl = load_b_body_paragraphs("zl", {"B"})
    bal_it = load_b_body_paragraphs("it", {"B"})
    p_yw = make_plant_y_wave(bal_zl, seed=12830)

    hdr2 = f"{'Corpus':18s} | {'ALL_NONKT r (z, p)':>21s} | {'DIFF_WORD pp (z, p)':>21s} | {'CROSS ch/sh->nonB (z, p)':>24s}"
    print(hdr2)
    print("-" * len(hdr2))
    for name, ds in [
        ("PLANT_Y_WAVE",  p_yw),
        ("BALNEO_ZL",     bal_zl),
        ("BALNEO_IT",     bal_it),
        ("CURRIER_B_ZL",  b_zl_p),
        ("CURRIER_B_IT",  b_it_p),
    ]:
        ra = eval_nonkt_y_wave(ds, mode="all", n_perm=300, seed=12820)
        rd = eval_nonkt_y_wave(ds, mode="diff_word", n_perm=300, seed=12821)
        rc = eval_nonkt_y_wave(ds, mode="cross_pref", n_perm=300, seed=12822)
        print(
            f"{name:18s} | {ra[0]:+6.3f} ({ra[1]:+4.1f}, {ra[2]:3d}) | "
            f"{rd[0]:+6.2f} ({rd[1]:+4.1f}, {rd[2]:3d}) | {rc[0]:+6.3f} ({rc[1]:+4.1f}, {rc[2]:3d})"
        )


if __name__ == "__main__":
    main()
