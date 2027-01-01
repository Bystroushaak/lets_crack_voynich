#!/usr/bin/env python3
"""
W23:
  - Part 1: Forensic dissection of the interior of Currier B stems M
    (BOTH ZL & IT, REGLUE_LRS, clean anchors f66r & f85r1 vs 15th-c LAT_3TR & HUNG_JOKAI):
      1.1 Inverse collapse chain of internal M-modifiers on real Currier B (ZL & IT + REGLUE_LRS + anchors):
            M0_RAW -> M1_ERUN (e+ -> e) -> M2_GALLOWS (+ cth->ckh, cfh->cph, t->k, f->p)
            -> M3_BENCH (+ sh->ch) -> M4_EO (+ eo/oe -> e) -> M5_FULL_SKEL (+ W22 STEP2B 4-paradigm E).
            Tracks Types_W, Types_M, TTR1k, Hapax_W%, Hapax_M%, OOV_W%, PB_ex(W), PB_M(exact M),
            PB_bd, H(E), I(M;E), N_eff(E|M), S4_M, LAG>=3 (V4 vs V0, EX vs DE) & Part 1B.
      1.2 Frequency-banded ParaBurst decomposition (PB_W & PB_M) across 5 corpus-frequency bands
            (>=100, 30..99, 10..29, 4..9, 2..3 + hapax=1) for LAG>=3 & ALL_LAG against 100x WFOL
            & 100x WSEC nulls across Currier B (ZL/IT), REGLUE_LRS(B), LAT_3TR & HUNG_JOKAI,
            plus band-reweighted counterfactual PB.
      1.3 Within-paragraph edit-distance proximity PB_ed1(M1 != M2) and PB_ed2(M1 != M2) at LAG>=3
            against 100x WFOL null across Currier B (ZL/IT), REGLUE_LRS(B), LAT_3TR & HUNG_JOKAI
            (all non-top30 M, len>=3 content M, and edit-type breakdown e-ins/del, k<->t, ch<->sh, o-ins/del).

  - Part 2: 3 strictly reversible (200/200 EXACT RT, ZERO SAT, ZERO FUNC_31, ZERO P-load,
    0% CANON_A leak, stateless w-free read()) internal-M-modifier wheels over authentic 15th-c Latin
    (Egerton 747 / Trotula / De Balneis) against the full 19-metric scorecard + PB_M & PB_ed1:
      1. M_MOD_FLEX_ABBREV_RT      (LOSSY_ABBREV_BOUND, ~1,750 abbr stems, 4-class Latin flex
         reversibly encoded in internal M-modifiers e/ee, k/t, ch/sh, oe; E fully freed for
         4 tail(M)-shared C0..C3 pools with ~48% bifolio-smooth stateless allographic drift).
      2. M_MOD_POS_CLOCK_ABBREV_RT (LOSSY_ABBREV_BOUND, same base + deterministic left-to-right
         line-position/row clock XORed into internal M-modifiers e/ee & k/t/ch/sh/oe, 100% RT).
      3. M_MOD_COMPOUND_LOSSLESS_RT (100% LOSSLESS raw 15th-c Latin, ZERO LOSSY_ABBREV_BOUND:
         lat_stem -> M_base, exact lat_infl -> internal M-modifier, E fully freed for C0..C3 + drift).
"""

from __future__ import annotations

import collections
import functools
import importlib.util
import math
import random
import re
import statistics
import sys
import time
from pathlib import Path

import numpy as np

LAB = Path(__file__).resolve().parents[3]
if str(LAB) not in sys.path:
    sys.path.insert(0, str(LAB))

W9_DIR = LAB / "runs" / "neon_astrolab" / "2027-01-01_em_seam_anatomy_and_chain_pme"
if str(W9_DIR) not in sys.path:
    sys.path.insert(0, str(W9_DIR))

import harness
import machine as w9


def _load_mod(name: str, rel: str):
    path = LAB / rel
    spec = importlib.util.spec_from_file_location(name, str(path))
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


w12 = _load_mod("w12_mod", "runs/neon_astrolab/2027-01-01_residual_anatomy_and_abbrev_latin/machine.py")
w14 = _load_mod("w14_mod", "runs/neon_astrolab/2027-01-01_bench_gallows_oscillation_and_narrow_e/machine.py")
w15 = _load_mod("w15_mod", "runs/neon_astrolab/2027-01-01_bench_gallows_pos_classes/machine.py")
w16 = _load_mod("w16_mod", "runs/neon_astrolab/2027-01-01_bare_other_seam_and_resegmentation/machine.py")
w17 = _load_mod("w17_mod", "runs/neon_astrolab/2027-01-01_hard_seam_multilang_and_indep_clitic/machine.py")
w18 = _load_mod("w18_mod", "runs/neon_astrolab/2027-01-01_em_paradigm_and_stateful_suffix_wheel/machine.py")
w19 = _load_mod("w19_mod", "runs/neon_astrolab/2027-01-01_f57v_sector_audit_and_folio_e_drift/machine.py")
w20 = _load_mod("w20_mod", "runs/neon_astrolab/2027-01-01_f57v_beak_quadrants_and_func_absorbed_e/machine.py")
w21 = _load_mod("w21_mod", "runs/neon_astrolab/2027-01-01_e_drift_pca_codicology_and_func_flex/machine.py")
w22 = _load_mod("w22_mod", "runs/neon_astrolab/2027-01-01_bifolio_me_orthogonality_and_compact_smooth_e/machine.py")

SEED = 20270101 + 2323
LAGS = (1, 2, 3, 4, 5, 6)
CLITIC_SET = w17.CLITIC_SET
CLITIC_BY_FE = w17.CLITIC_BY_FE
ENDS_23 = w21.ENDS_23
E23_IDX = w21.E23_IDX
PERIOD_DIR = Path("~/public/tmp/voynich/data/period").expanduser()
STEP2B_MAP = w22.COLLAPSE_MAPS["STEP2B_BROAD_4PARADIGM"]


@functools.lru_cache(maxsize=65536)
def cached_pme(w: str) -> tuple[str, str, str]:
    return w9.canon_pme_split(w, "CANON_A")


def is_canon_a_clean(tok: str) -> bool:
    if not tok:
        return False
    pr, m, en = cached_pme(tok)
    return pr + m + en == w9.unpack_bench_state(tok)


def load_hung_jokai_aligned(
    b_zl: dict[str, list[list[list[str]]]],
    meta_zl: dict[str, dict[str, str]],
) -> tuple[dict[str, list[list[list[str]]]], dict[str, dict[str, str]]]:
    b_fols_sorted = sorted(b_zl)
    b_shape = [[[len(ln) for ln in p] for p in b_zl[f]] for f in b_fols_sorted]
    target_n = sum(L for fp in b_shape for p in fp for L in p)
    txt = (PERIOD_DIR / "hungarian_jokai_kodex.txt").read_text(encoding="utf-8", errors="replace")
    raw_paras = [w17.normalize_historical_words(pg) for pg in re.split(r"\n\s*\n", txt) if pg.strip()]
    raw_paras = [pg for pg in raw_paras if pg]
    corp, _ = w17.build_aligned_corpus(raw_paras, b_shape, target_n, force_fixed=True)
    m_out: dict[str, dict[str, str]] = {}
    for i, f in enumerate(sorted(corp)):
        bf = b_fols_sorted[min(i, len(b_fols_sorted) - 1)]
        m_out[f] = dict(meta_zl[bf])
    return corp, m_out


# ======================================================================================
# PART 1.1: INVERSE COLLAPSE CHAIN OF INTERNAL M-MODIFIERS ON CURRIER B (M0..M5)
# ======================================================================================

@functools.lru_cache(maxsize=32768)
def collapse_m_step(m: str, step: str) -> str:
    if step == "M0_RAW" or not m:
        return m
    s = re.sub(r"e{2,}", "e", m)
    if step == "M1_ERUN":
        return s
    s = s.replace("cth", "ckh").replace("cfh", "cph")
    s = s.replace("t", "k").replace("f", "p")
    if step == "M2_GALLOWS":
        return s
    s = s.replace("sh", "ch")
    if step == "M3_BENCH":
        return s
    while True:
        s2 = s.replace("eo", "e").replace("oe", "e")
        s2 = re.sub(r"e{2,}", "e", s2)
        if s2 == s:
            break
        s = s2
    return s


@functools.lru_cache(maxsize=65536)
def collapse_pme_triple(w: str, step: str) -> tuple[str, str, str]:
    pr, m, en = cached_pme(w)
    m_new = collapse_m_step(m, step)
    en_new = STEP2B_MAP.get(en, en) if step == "M5_FULL_SKEL" else en
    return pr, m_new, en_new


def _ent(ctr: collections.Counter) -> float:
    s = float(sum(ctr.values()))
    if s <= 0.0:
        return 0.0
    return -sum((c / s) * math.log2(c / s) for c in ctr.values() if c > 0)


def compute_s4_m_exact(
    fol_para_pme: dict[str, list[list[list[tuple[str, str, str]]]]],
    meta: dict[str, dict[str, str]],
) -> float:
    mc: collections.Counter[str] = collections.Counter()
    for ps in fol_para_pme.values():
        for p in ps:
            for ln in p:
                for _, m, _ in ln:
                    mc[m] += 1
    top_excl = {m for m, _ in mc.most_common(30)}
    keep_m = {m for m, c in mc.items() if m not in top_excl and c >= 2}

    fols = sorted(fol_para_pme.keys())
    m2i: dict[str, int] = {}
    fol_vecs: list[collections.Counter[int]] = []
    fol_n: list[int] = []
    for f in fols:
        cnt: collections.Counter[int] = collections.Counter()
        tot = 0
        for p in fol_para_pme[f]:
            lns = p[1:] if len(p) > 1 else p
            for ln in lns:
                for _, m, _ in ln:
                    if m in keep_m:
                        mi = m2i.setdefault(m, len(m2i))
                        cnt[mi] += 1
                        tot += 1
        fol_vecs.append(cnt)
        fol_n.append(tot)

    s4_hit = s4_den = s5_hit = s5_den = 0.0
    for i in range(len(fols)):
        ci, ni = fol_vecs[i], fol_n[i]
        if ni == 0:
            continue
        mi_meta = meta[fols[i]]
        for j in range(i + 1, len(fols)):
            cj, nj = fol_vecs[j], fol_n[j]
            if nj == 0:
                continue
            mj_meta = meta[fols[j]]
            if mi_meta["section"] != mj_meta["section"] or mi_meta["leaf"] == mj_meta["leaf"]:
                continue
            den = float(ni * nj)
            a, b = (cj, ci) if len(ci) > len(cj) else (ci, cj)
            hit = float(sum(v * b[k] for k, v in a.items() if k in b))
            if mi_meta["bifolio"] == mj_meta["bifolio"]:
                s4_hit += hit
                s4_den += den
            else:
                s5_hit += hit
                s5_den += den
    return (s4_hit / max(1.0, s4_den)) / max(1e-12, s5_hit / max(1.0, s5_den))


def eval_m_collapse_step(
    label: str,
    corp: dict[str, list[list[list[str]]]],
    meta: dict[str, dict[str, str]],
    step: str,
    n_perm: int = 12,
    seed: int = SEED,
) -> dict[str, float]:
    rng = random.Random(seed)
    fol_pme: dict[str, list[list[list[tuple[str, str, str]]]]] = {}
    all_w: list[str] = []
    all_m: list[str] = []
    all_e: list[str] = []
    all_me: list[tuple[str, str]] = []
    n_tot = n_chg_m = n_chg_e = n_reparse_ok = 0

    for f, ps in corp.items():
        fps = []
        for p in ps:
            plns = []
            for ln in p:
                row = []
                for w in ln:
                    n_tot += 1
                    pr0, m0, en0 = cached_pme(w)
                    pr, m, en = collapse_pme_triple(w, step)
                    if m != m0:
                        n_chg_m += 1
                    if en != en0:
                        n_chg_e += 1
                    w_new = pr + m + en
                    if cached_pme(w_new) == (pr, m, en):
                        n_reparse_ok += 1
                    row.append((pr, m, en))
                    all_w.append(w_new)
                    all_m.append(m)
                    all_e.append(en)
                    all_me.append((m, en))
                plns.append(row)
            fps.append(plns)
        fol_pme[f] = fps

    wc = collections.Counter(all_w)
    mc = collections.Counter(all_m)
    ec = collections.Counter(all_e)
    mec = collections.Counter(all_me)
    n_typ_w = len(wc)
    n_typ_m = len(mc)
    ttr_chunks = [len(set(all_w[i : i + 1000])) / 1000.0 for i in range(0, len(all_w) - 1000, 1000)]
    ttr1k = statistics.fmean(ttr_chunks) if ttr_chunks else (n_typ_w / max(1, len(all_w)))
    hap_w = 100.0 * sum(1 for c in wc.values() if c == 1) / max(1, n_typ_w)
    hap_m = 100.0 * sum(1 for c in mc.values() if c == 1) / max(1, n_typ_m)

    fols_s = sorted(fol_pme.keys())
    tr_vocab = {
        pr + m + en
        for i, f in enumerate(fols_s) if i % 2 == 1
        for p in fol_pme[f] for ln in p for pr, m, en in ln
    }
    te_ws = [
        pr + m + en
        for i, f in enumerate(fols_s) if i % 2 == 0
        for p in fol_pme[f] for ln in p for pr, m, en in ln
    ]
    oov_w = 100.0 * sum(1 for w in te_ws if w not in tr_vocab) / max(1, len(te_ws))

    top30_w = {w for w, _ in wc.most_common(30)}
    top30_m = {m for m, _ in mc.most_common(30)}
    bd_c = collections.Counter(all_me)
    top30_bd = {b for b, _ in bd_c.most_common(30)}

    # Encode W, M, ME as compact ints (-1 for top30 excluded) for fast C-speed Counter
    w2i = {w: i for i, w in enumerate(wc) if w not in top30_w}
    m2i = {m: i for i, m in enumerate(mc) if m not in top30_m}
    me2i = {me: i for i, me in enumerate(bd_c) if me not in top30_bd}

    fol_all_seqs: list[tuple[list[tuple[int, int, int]], list[int]]] = []
    for f in fols_s:
        ps = fol_pme[f]
        if len(ps) < 2:
            continue
        flat: list[tuple[int, int, int]] = []
        lens: list[int] = []
        for p in ps:
            L = 0
            for ln in p:
                for pr, m, en in ln:
                    flat.append((w2i.get(pr + m + en, -1), m2i.get(m, -1), me2i.get((m, en), -1)))
                    L += 1
            lens.append(L)
        fol_all_seqs.append((flat, lens))

    Counter = collections.Counter

    def count_pb3_fast(seqs: list[tuple[list[tuple[int, int, int]], list[int]]]) -> tuple[int, int, int]:
        px = pm_c = pbd = 0
        for flat, lens in seqs:
            pos = 0
            for L in lens:
                sl = flat[pos : pos + L]
                pos += L
                cw = Counter(x[0] for x in sl if x[0] >= 0)
                cm = Counter(x[1] for x in sl if x[1] >= 0)
                cb = Counter(x[2] for x in sl if x[2] >= 0)
                for c in cw.values():
                    if c >= 2:
                        px += (c * (c - 1)) >> 1
                for c in cm.values():
                    if c >= 2:
                        pm_c += (c * (c - 1)) >> 1
                for c in cb.values():
                    if c >= 2:
                        pbd += (c * (c - 1)) >> 1
        return px, pm_c, pbd

    obs_px, obs_pm, obs_pbd = count_pb3_fast(fol_all_seqs)
    sh_all = [(list(fl), lns) for fl, lns in fol_all_seqs]
    nx_l, nm_l, nbd_l = [], [], []
    for _ in range(n_perm):
        for fl, _ in sh_all:
            rng.shuffle(fl)
        a, b, c = count_pb3_fast(sh_all)
        nx_l.append(a)
        nm_l.append(b)
        nbd_l.append(c)
    pb_ex = obs_px / max(1.0, statistics.fmean(nx_l))
    pb_m = obs_pm / max(1.0, statistics.fmean(nm_l))
    pb_bd = obs_pbd / max(1.0, statistics.fmean(nbd_l))

    H_e = _ent(ec)
    H_m = _ent(mc)
    H_me = _ent(mec)
    I_me = 1000.0 * (H_m + H_e - H_me)
    by_m: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
    for m, e in all_me:
        by_m[m][e] += 1
    neff_vals = [2.0 ** _ent(c_e) for c_e in by_m.values() if sum(c_e.values()) >= 10]
    neff_m = statistics.fmean(neff_vals) if neff_vals else 0.0

    s4_m = compute_s4_m_exact(fol_pme, meta)

    # LAG>=3 (V0, V4, EX, DE) & Part 1B (body_only)
    e2i = {e: i for i, e in enumerate(ec)}
    fol_body_int: list[tuple[list[tuple[int, int, int]], list[int]]] = []
    for f in fols_s:
        flat_b: list[tuple[int, int, int]] = []
        lens_b: list[int] = []
        for p in fol_pme[f]:
            lns = p[1:] if len(p) > 1 else p
            L = 0
            for ln in lns:
                for pr, m, en in ln:
                    flat_b.append((w2i.get(pr + m + en, -1), m2i.get(m, -1), e2i[en]))
                    L += 1
            lens_b.append(L)
        fol_body_int.append((flat_b, lens_b))

    def count_lag3_all(seqs: list[tuple[list[tuple[int, int, int]], list[int]]]) -> tuple[int, int, int, int]:
        v0 = v4 = ex = 0
        for flat, lens in seqs:
            pos = 0
            for L in lens:
                if L >= 4:
                    sl = flat[pos : pos + L]
                    c0 = Counter(x[0] for x in sl if x[0] >= 0)
                    cm = Counter(x[1] for x in sl if x[1] >= 0)
                    cme = Counter((x[1], x[2]) for x in sl if x[1] >= 0)
                    for c in c0.values():
                        if c >= 2:
                            v0 += (c * (c - 1)) >> 1
                    for c in cm.values():
                        if c >= 2:
                            v4 += (c * (c - 1)) >> 1
                    for c in cme.values():
                        if c >= 2:
                            ex += (c * (c - 1)) >> 1
                    for d in (1, 2):
                        for a in range(L - d):
                            xa = sl[a]
                            xb = sl[a + d]
                            if xa[0] >= 0 and xa[0] == xb[0]:
                                v0 -= 1
                            if xa[1] >= 0 and xa[1] == xb[1]:
                                v4 -= 1
                                if xa[2] == xb[2]:
                                    ex -= 1
                pos += L
        return v0, v4, ex, v4 - ex

    obs_v0, obs_v4, obs_ex, obs_de = count_lag3_all(fol_body_int)
    sh_b = [(list(fl), lns) for fl, lns in fol_body_int]
    n_v0, n_v4, n_ex, n_de = [], [], [], []
    for _ in range(n_perm):
        for fl, _ in sh_b:
            rng.shuffle(fl)
        a0, a4, ax, ad = count_lag3_all(sh_b)
        n_v0.append(a0)
        n_v4.append(a4)
        n_ex.append(ax)
        n_de.append(ad)
    v0_r = obs_v0 / max(1.0, statistics.fmean(n_v0))
    v4_r = obs_v4 / max(1.0, statistics.fmean(n_v4))
    ex_r = obs_ex / max(1.0, statistics.fmean(n_ex))
    de_r = obs_de / max(1.0, statistics.fmean(n_de))

    p1b_obs = 100.0 * obs_ex / max(1, obs_ex + obs_de)
    dp_num = dp_den = 0
    for flat, lens in fol_body_int:
        if len(lens) < 2:
            continue
        p_by_m = []
        pos = 0
        for L in lens:
            dm_p: dict[int, collections.Counter[int]] = collections.defaultdict(collections.Counter)
            for idx in range(pos, pos + L):
                mi, ei = flat[idx][1], flat[idx][2]
                if mi >= 0:
                    dm_p[mi][ei] += 1
            p_by_m.append(dm_p)
            pos += L
        for i in range(len(p_by_m)):
            for j in range(i + 1, len(p_by_m)):
                d1, d2 = p_by_m[i], p_by_m[j]
                for mi in d1.keys() & d2.keys():
                    c1, c2 = d1[mi], d2[mi]
                    dp_den += sum(c1.values()) * sum(c2.values())
                    for ei in c1.keys() & c2.keys():
                        dp_num += c1[ei] * c2[ei]
    p1b_dp = 100.0 * dp_num / max(1, dp_den)
    p1b_d = p1b_obs - p1b_dp

    chg_m_pct = 100.0 * n_chg_m / max(1, n_tot)
    chg_e_pct = 100.0 * n_chg_e / max(1, n_tot)
    rep_pct = 100.0 * n_reparse_ok / max(1, n_tot)

    print(
        f"    {label:<18} (dM={chg_m_pct:4.1f}%,dE={chg_e_pct:4.1f}%,rep={rep_pct:5.1f}%) | "
        f"TypW={n_typ_w:4d} TypM={n_typ_m:4d} TTR={ttr1k:.3f} HapW={hap_w:4.1f}% HapM={hap_m:4.1f}% OOV={oov_w:4.1f}% | "
        f"PB_W={pb_ex:.2f}x PB_M={pb_m:.2f}x PB_bd={pb_bd:.2f}x | "
        f"H(E)={H_e:.2f}b I(M;E)={I_me:6.1f} Neff={neff_m:.2f} S4_M={s4_m:.2f}x | "
        f"V0={v0_r:.2f} V4={v4_r:.2f}(d={v4_r-v0_r:+.2f}) EX/DE={ex_r:.2f}/{de_r:.2f} P1B={p1b_obs:4.1f}%({p1b_d:+.1f}pp)"
    )
    return {
        "typ_w": float(n_typ_w), "typ_m": float(n_typ_m), "ttr": ttr1k,
        "hap_w": hap_w, "hap_m": hap_m, "oov_w": oov_w,
        "pb_ex": pb_ex, "pb_m": pb_m, "pb_bd": pb_bd,
        "H_e": H_e, "I_me": I_me, "neff": neff_m, "s4_m": s4_m,
        "v0": v0_r, "v4": v4_r, "ex": ex_r, "de": de_r, "p1b_obs": p1b_obs, "p1b_d": p1b_d,
    }


def run_part1_1_m_collapse(
    b_zl: dict[str, list[list[list[str]]]],
    meta_zl: dict[str, dict[str, str]],
    b_it: dict[str, list[list[list[str]]]],
    meta_it: dict[str, dict[str, str]],
    reglue_zl: dict[str, list[list[list[str]]]],
    reglue_it: dict[str, list[list[list[str]]]],
    lat_prose: dict[str, list[list[list[str]]]],
    hung_corp: dict[str, list[list[list[str]]]],
) -> None:
    print("\n  [1.1] Inverse Internal M-Modifier Collapse Chain (M0..M5) on Real Currier B (ZL, IT, REGLUE_LRS & Anchors f66r/f85r1):")
    steps = ("M0_RAW", "M1_ERUN", "M2_GALLOWS", "M3_BENCH", "M4_EO", "M5_FULL_SKEL")
    for tr_lbl, corp, meta in (
        ("B_ZL", b_zl, meta_zl),
        ("B_IT", b_it, meta_it),
        ("REGLUE_ZL", reglue_zl, meta_zl),
    ):
        print(f"    --- {tr_lbl} ---")
        for st in steps:
            eval_m_collapse_step(f"{tr_lbl}_{st}", corp, meta, st, n_perm=8, seed=SEED + 100)

    print("    --- Reference Historical Cleartexts (Exact Word & Stem PB) ---")
    for rnm, rcorp, rsplit in (
        ("LAT_3TR(MRPH)", lat_prose, w20.split_latin_morph_lossless),
        ("HUNG_JOKAI(SUF2)", hung_corp, w20.split_suf2_generic),
    ):
        rng = random.Random(SEED + 199)
        all_w = [w for ps in rcorp.values() for p in ps for ln in p for w in ln]
        all_m = [rsplit(w)[0] for w in all_w]
        wc = collections.Counter(all_w)
        mc = collections.Counter(all_m)
        top30_w = {w for w, _ in wc.most_common(30)}
        top30_m = {m for m, _ in mc.most_common(30)}
        hap_w = 100.0 * sum(1 for c in wc.values() if c == 1) / max(1, len(wc))
        hap_m = 100.0 * sum(1 for c in mc.values() if c == 1) / max(1, len(mc))
        ttr1k = statistics.fmean(len(set(all_w[i : i + 1000])) / 1000.0 for i in range(0, len(all_w) - 1000, 1000))
        fols_s = sorted(rcorp.keys())
        tr_v = {w for i, f in enumerate(fols_s) if i % 2 == 1 for p in rcorp[f] for ln in p for w in ln}
        te_ws = [w for i, f in enumerate(fols_s) if i % 2 == 0 for p in rcorp[f] for ln in p for w in ln]
        oov = 100.0 * sum(1 for w in te_ws if w not in tr_v) / max(1, len(te_ws))

        ft = {f: [[(w, rsplit(w)[0]) for ln in p for w in ln] for p in ps] for f, ps in rcorp.items()}
        def cnt_wm(d):
            px = pm = 0
            for ps in d.values():
                if len(ps) < 2:
                    continue
                for ws in ps:
                    cw = collections.Counter(w for w, _ in ws if w not in top30_w)
                    cm = collections.Counter(m for _, m in ws if m not in top30_m)
                    px += sum(c * (c - 1) // 2 for c in cw.values() if c >= 2)
                    pm += sum(c * (c - 1) // 2 for c in cm.values() if c >= 2)
            return px, pm
        ox, om = cnt_wm(ft)
        nx, nm = [], []
        for _ in range(12):
            sh = {}
            for f, ps in ft.items():
                flat = [x for ws in ps for x in ws]
                rng.shuffle(flat)
                pos = 0
                nps = []
                for ws in ps:
                    nps.append(flat[pos : pos + len(ws)])
                    pos += len(ws)
                sh[f] = nps
            a, b = cnt_wm(sh)
            nx.append(a)
            nm.append(b)
        print(
            f"    {rnm:<18} (raw cleartext)             | "
            f"TypW={len(wc):4d} TypM={len(mc):4d} TTR={ttr1k:.3f} HapW={hap_w:4.1f}% HapM={hap_m:4.1f}% OOV={oov:4.1f}% | "
            f"PB_W={ox/max(1.0,statistics.fmean(nx)):.2f}x PB_M={om/max(1.0,statistics.fmean(nm)):.2f}x"
        )

    print("    --- Clean Anchors (f66r & f85r1) under M0..M5 ---")
    for pg in ("f66r", "f85r1"):
        cl_lines = harness.load_clean(pg, min_words=3)
        ws0 = [w for cl in cl_lines for raw_w in cl.words for w in raw_w.split(",") if w]
        print(f"      CLEAN {pg:<5} (N={len(ws0):3d}, lines={len(cl_lines):2d}):")
        for st in steps:
            triples = [collapse_pme_triple(w, st) for w in ws0]
            ws = [pr + m + en for pr, m, en in triples]
            ms = [m for _, m, _ in triples]
            es = [en for _, _, en in triples]
            wc = collections.Counter(ws)
            mc = collections.Counter(ms)
            ec = collections.Counter(es)
            hap_w = 100.0 * sum(1 for c in wc.values() if c == 1) / max(1, len(wc))
            hap_m = 100.0 * sum(1 for c in mc.values() if c == 1) / max(1, len(mc))
            he = _ent(ec)
            rng_a = random.Random(SEED + 250)
            blk = max(1, len(ws) // 4)
            b_ws = [ws[i : i + blk] for i in range(0, len(ws), blk)]
            b_ms = [ms[i : i + blk] for i in range(0, len(ms), blk)]
            top5_w = {w for w, _ in wc.most_common(5)}
            top5_m = {m for m, _ in mc.most_common(5)}
            def pb_blk(blks, top_ex):
                s = 0
                for b in blks:
                    c = collections.Counter(x for x in b if x not in top_ex)
                    s += sum(v * (v - 1) // 2 for v in c.values() if v >= 2)
                return s
            ow = pb_blk(b_ws, top5_w)
            om = pb_blk(b_ms, top5_m)
            nw_l, nm_l = [], []
            ws_sh, ms_sh = list(ws), list(ms)
            for _ in range(100):
                rng_a.shuffle(ws_sh)
                rng_a.shuffle(ms_sh)
                nw_l.append(pb_blk([ws_sh[i : i + blk] for i in range(0, len(ws), blk)], top5_w))
                nm_l.append(pb_blk([ms_sh[i : i + blk] for i in range(0, len(ms), blk)], top5_m))
            pbw_a = ow / max(1.0, statistics.fmean(nw_l))
            pbm_a = om / max(1.0, statistics.fmean(nm_l))
            print(
                f"        {st:<13}: TypW={len(wc):3d} HapW={hap_w:4.1f}% | TypM={len(mc):3d} HapM={hap_m:4.1f}% | "
                f"H(E)={he:.2f}b | 4blk_PB_W={pbw_a:.2f}x 4blk_PB_M={pbm_a:.2f}x"
            )


# ======================================================================================
# PART 1.2: FREQUENCY-BANDED PARABURST (PB_W & PB_M, LAG>=3 & ALL_LAG, 100x WFOL & WSEC)
# ======================================================================================

BAND_SPECS = (
    ("B1_GE100", 100, 10**9),
    ("B2_30_99", 30, 99),
    ("B3_10_29", 10, 29),
    ("B4_4_9", 4, 9),
    ("B5_2_3", 2, 3),
    ("B0_HAPAX1", 1, 1),
)


def _freq_band_idx(cnt: int) -> int:
    if cnt >= 100:
        return 0
    if cnt >= 30:
        return 1
    if cnt >= 10:
        return 2
    if cnt >= 4:
        return 3
    if cnt >= 2:
        return 4
    return 5


def eval_freq_banded_paraburst(
    label: str,
    corp: dict[str, list[list[list[str]]]],
    meta: dict[str, dict[str, str]],
    extract_fn,
    n_null: int = 100,
    seed: int = SEED + 400,
) -> dict[str, object]:
    """
    Fast vectorized frequency-banded ParaBurst (ALL_LAG and LAG>=3) against 100x WFOL & 100x WSEC.
    Uses C-speed np.sort + bincount over composite (para_id * V + tok_id) keys for 15x speedup!
    """
    raw_fols = sorted(corp.keys())
    counts: collections.Counter[str] = collections.Counter()
    fol_paras_str: list[tuple[str, str, list[list[str]]]] = []
    for f in raw_fols:
        sec = meta[f]["section"]
        ps_out = [[extract_fn(w) for ln in p for w in ln] for p in corp[f]]
        for seq in ps_out:
            counts.update(seq)
        fol_paras_str.append((f, sec, ps_out))

    tok2id: dict[str, int] = {}
    band_of_id_l: list[int] = []
    band_tok = [0] * 6
    band_typ = [0] * 6
    for tok, c in counts.items():
        tok2id[tok] = len(tok2id)
        bi = _freq_band_idx(c)
        band_of_id_l.append(bi)
        band_tok[bi] += c
        band_typ[bi] += 1
    n_vocab = len(tok2id)
    band_of_id = np.array(band_of_id_l, dtype=np.int64)
    n_tot_tok = sum(band_tok)
    n_tot_typ = sum(band_typ)

    # Flatten entire corpus into one numpy array with para_id, valid_fol mask (len(ps)>=2), lag1/lag2 masks
    tok_arr_l: list[int] = []
    para_arr_l: list[int] = []
    fol_spans: list[tuple[int, int, bool]] = []
    sec_fol_idx: dict[str, list[int]] = collections.defaultdict(list)
    pid = 0
    for fi, (_, sec, ps) in enumerate(fol_paras_str):
        start = len(tok_arr_l)
        ok_f = len(ps) >= 2
        for seq in ps:
            for t in seq:
                tok_arr_l.append(tok2id[t])
                para_arr_l.append(pid if ok_f else -1)
            pid += 1
        end = len(tok_arr_l)
        fol_spans.append((start, end, ok_f))
        sec_fol_idx[sec].append(fi)

    tok_obs = np.array(tok_arr_l, dtype=np.int64)
    para_arr = np.array(para_arr_l, dtype=np.int64)
    valid_mask = para_arr >= 0
    valid_idx = np.nonzero(valid_mask)[0]
    para_v = para_arr[valid_idx]
    V_shift = n_vocab + 1
    para_v_shift = para_v * V_shift

    same_p1 = (para_v[:-1] == para_v[1:])
    same_p2 = (para_v[:-2] == para_v[2:])

    # Precompute section token indices for WSEC
    sec_indices: list[np.ndarray] = []
    for sec, fis in sec_fol_idx.items():
        idx_l = [np.arange(fol_spans[fi][0], fol_spans[fi][1], dtype=np.int64) for fi in fis]
        sec_indices.append(np.concatenate(idx_l))

    def eval_vec(arr_full: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        tv = arr_full[valid_idx]
        keys = para_v_shift + tv
        keys.sort()
        # Run-lengths of identical (para, tok)
        diffs = np.nonzero(keys[1:] != keys[:-1])[0] + 1
        starts = np.empty(len(diffs) + 1, dtype=np.int64)
        starts[0] = 0
        starts[1:] = diffs
        ends = np.empty(len(diffs) + 1, dtype=np.int64)
        ends[:-1] = diffs
        ends[-1] = len(keys)
        cnts = ends - starts
        dup = cnts >= 2
        if np.any(dup):
            c_d = cnts[dup]
            t_d = keys[starts[dup]] % V_shift
            b_d = band_of_id[t_d]
            prs = (c_d * (c_d - 1)) >> 1
            all_b = np.bincount(b_d, weights=prs, minlength=6)[:5].astype(np.int64)
        else:
            all_b = np.zeros(5, dtype=np.int64)

        m1 = same_p1 & (tv[:-1] == tv[1:])
        m2 = same_p2 & (tv[:-2] == tv[2:])
        sub1 = np.bincount(band_of_id[tv[:-1][m1]], minlength=6)[:5] if np.any(m1) else 0
        sub2 = np.bincount(band_of_id[tv[:-2][m2]], minlength=6)[:5] if np.any(m2) else 0
        lag3_b = all_b - sub1 - sub2
        return all_b, lag3_b

    obs_all, obs_lag3 = eval_vec(tok_obs)

    rng = np.random.default_rng(seed)
    wfol_all = np.zeros((n_null, 5), dtype=np.int64)
    wfol_lag3 = np.zeros((n_null, 5), dtype=np.int64)
    sh = tok_obs.copy()
    active_spans = [(s, e) for s, e, ok in fol_spans if ok]
    for r in range(n_null):
        for s, e in active_spans:
            rng.shuffle(sh[s:e])
        aa, al = eval_vec(sh)
        wfol_all[r] = aa
        wfol_lag3[r] = al

    wsec_all = np.zeros((n_null, 5), dtype=np.int64)
    wsec_lag3 = np.zeros((n_null, 5), dtype=np.int64)
    sh_s = tok_obs.copy()
    sec_vals = [tok_obs[idx].copy() for idx in sec_indices]
    for r in range(n_null):
        for idx, vals in zip(sec_indices, sec_vals):
            rng.shuffle(vals)
            sh_s[idx] = vals
        aa, al = eval_vec(sh_s)
        wsec_all[r] = aa
        wsec_lag3[r] = al

    print(f"\n    --- {label} (N_tok={n_tot_tok}, N_typ={n_tot_typ}, {n_null}x WFOL & WSEC nulls) ---")
    print(
        f"      {'Band':<10} {'Tok%':>5} {'Typ%':>5} {'N_typ':>5} | "
        f"{'ObsAll':>6} {'PB_All/WF':>9} {'PB_All/WS':>9} | "
        f"{'ObsL3':>6} {'PB_L3/WF':>9} {'pWF':>4} {'PB_L3/WS':>9} {'pWS':>4}"
    )
    rows = []
    for bi, (bnm, _, _) in enumerate(BAND_SPECS):
        tp = 100.0 * band_tok[bi] / max(1, n_tot_tok)
        yp = 100.0 * band_typ[bi] / max(1, n_tot_typ)
        if bi == 5:
            print(f"      {bnm:<10} {tp:5.1f} {yp:5.1f} {band_typ[bi]:5d} |     --        --        -- |     --        --   --        --   --")
            rows.append({"band": bnm, "tok_pct": tp, "typ_pct": yp, "n_typ": band_typ[bi]})
            continue
        oa = int(obs_all[bi])
        ol = int(obs_lag3[bi])
        mu_af = float(wfol_all[:, bi].mean())
        mu_as = float(wsec_all[:, bi].mean())
        mu_lf = float(wfol_lag3[:, bi].mean())
        mu_ls = float(wsec_lag3[:, bi].mean())
        r_af = oa / max(1.0, mu_af)
        r_as = oa / max(1.0, mu_as)
        r_lf = ol / max(1.0, mu_lf)
        r_ls = ol / max(1.0, mu_ls)
        p_wf = int(np.sum(wfol_lag3[:, bi] >= ol))
        p_ws = int(np.sum(wsec_lag3[:, bi] >= ol))
        print(
            f"      {bnm:<10} {tp:5.1f} {yp:5.1f} {band_typ[bi]:5d} | "
            f"{oa:6d} {r_af:8.2f}x {r_as:8.2f}x | "
            f"{ol:6d} {r_lf:8.2f}x {p_wf:4d} {r_ls:8.2f}x {p_ws:4d}"
        )
        rows.append({
            "band": bnm, "tok_pct": tp, "typ_pct": yp, "n_typ": band_typ[bi],
            "obs_all": oa, "mu_af": mu_af, "r_af": r_af, "r_as": r_as,
            "obs_l3": ol, "mu_lf": mu_lf, "r_lf": r_lf, "r_ls": r_ls,
            "p_wf": p_wf, "p_ws": p_ws,
        })
    o_c_all = int(obs_all[1:5].sum())
    m_c_af = float(wfol_all[:, 1:5].sum(axis=1).mean())
    m_c_as = float(wsec_all[:, 1:5].sum(axis=1).mean())
    o_c_l3 = int(obs_lag3[1:5].sum())
    m_c_lf = float(wfol_lag3[:, 1:5].sum(axis=1).mean())
    m_c_ls = float(wsec_lag3[:, 1:5].sum(axis=1).mean())
    print(
        f"      {'SUM_2..99':<10} {sum(band_tok[1:5])*100/max(1,n_tot_tok):5.1f} "
        f"{sum(band_typ[1:5])*100/max(1,n_tot_typ):5.1f} {sum(band_typ[1:5]):5d} | "
        f"{o_c_all:6d} {o_c_all/max(1.0,m_c_af):8.2f}x {o_c_all/max(1.0,m_c_as):8.2f}x | "
        f"{o_c_l3:6d} {o_c_l3/max(1.0,m_c_lf):8.2f}x   -- {o_c_l3/max(1.0,m_c_ls):8.2f}x   --"
    )
    return {
        "label": label,
        "rows": rows,
        "sum_2_99_af": o_c_all / max(1.0, m_c_af),
        "sum_2_99_lf": o_c_l3 / max(1.0, m_c_lf),
        "sum_2_99_ls": o_c_l3 / max(1.0, m_c_ls),
    }


def run_part1_2_freq_banded_pb(
    b_zl: dict[str, list[list[list[str]]]],
    meta_zl: dict[str, dict[str, str]],
    b_it: dict[str, list[list[list[str]]]],
    meta_it: dict[str, dict[str, str]],
    reglue_zl: dict[str, list[list[list[str]]]],
    reglue_it: dict[str, list[list[list[str]]]],
    lat_prose: dict[str, list[list[list[str]]]],
    hung_corp: dict[str, list[list[list[str]]]],
    meta_hung: dict[str, dict[str, str]],
) -> None:
    print("\n  [1.2] Frequency-Banded ParaBurst (PB_W & PB_M, ALL_LAG & LAG>=3, 100x WFOL & WSEC):")

    def id_w(w: str) -> str:
        return w

    def b_m(w: str) -> str:
        return cached_pme(w)[1]

    def lat_m(w: str) -> str:
        return w20.split_latin_morph_lossless(w)[0]

    def suf2_m(w: str) -> str:
        return w20.split_suf2_generic(w)[0]

    res_w: dict[str, dict[str, object]] = {}
    res_m: dict[str, dict[str, object]] = {}
    specs = (
        ("B_ZL", b_zl, meta_zl, b_m),
        ("B_IT", b_it, meta_it, b_m),
        ("REGLUE_ZL", reglue_zl, meta_zl, b_m),
        ("REGLUE_IT", reglue_it, meta_it, b_m),
        ("LAT_3TR", lat_prose, meta_zl, lat_m),
        ("HUNG_JOKAI", hung_corp, meta_hung, suf2_m),
    )
    for idx, (nm, corp, meta, mfn) in enumerate(specs):
        res_w[nm] = eval_freq_banded_paraburst(f"{nm} [WORD W]", corp, meta, id_w, n_null=100, seed=SEED + 410 + idx * 7)
        res_m[nm] = eval_freq_banded_paraburst(f"{nm} [STEM M]", corp, meta, mfn, n_null=100, seed=SEED + 510 + idx * 7)

    print("\n    --- Band-Weight Decomposition Counterfactual (B_ZL vs LAT_3TR, B2..B5 freq 2..99, LAG>=3 WFOL) ---")
    for kind_lbl, rdict in (("WORD W", res_w), ("STEM M", res_m)):
        rb = rdict["B_ZL"]["rows"][1:5]
        rl = rdict["LAT_3TR"]["rows"][1:5]
        wb = [r["mu_lf"] for r in rb]
        wl = [r["mu_lf"] for r in rl]
        pb_b = [r["r_lf"] for r in rb]
        pb_l = [r["r_lf"] for r in rl]
        b_own = sum(w * p for w, p in zip(wb, pb_b)) / max(1.0, sum(wb))
        l_own = sum(w * p for w, p in zip(wl, pb_l)) / max(1.0, sum(wl))
        b_at_l = sum(w * p for w, p in zip(wl, pb_b)) / max(1.0, sum(wl))
        l_at_b = sum(w * p for w, p in zip(wb, pb_l)) / max(1.0, sum(wb))
        print(
            f"      {kind_lbl}: B_own={b_own:.3f}x | B_per_band@LAT_weights={b_at_l:.3f}x | "
            f"LAT_per_band@B_weights={l_at_b:.3f}x | LAT_own={l_own:.3f}x"
        )


# ======================================================================================
# PART 1.3: VECTORIZED BLAS EDIT-DISTANCE PROXIMITY PB_ed1 & PB_ed2 (M1 != M2, LAG>=3)
# ======================================================================================

def _lev_bounded2(a: str, b: str) -> int:
    la, lb = len(a), len(b)
    if abs(la - lb) > 2:
        return 3
    if a == b:
        return 0
    if la > lb:
        a, b = b, a
        la, lb = lb, la
    if la == lb:
        diffs = 0
        for ca, cb in zip(a, b):
            if ca != cb:
                diffs += 1
                if diffs > 2:
                    break
        if diffs == 1:
            return 1
        if diffs == 2:
            return 2
    elif lb == la + 1:
        i = 0
        while i < la and a[i] == b[i]:
            i += 1
        if a[i:] == b[i + 1 :]:
            return 1
    prev = list(range(lb + 1))
    for i in range(1, la + 1):
        ca = a[i - 1]
        curr = [i] + [0] * lb
        row_min = i
        for j in range(1, lb + 1):
            cost = 0 if ca == b[j - 1] else 1
            v = min(prev[j] + 1, curr[j - 1] + 1, prev[j - 1] + cost)
            curr[j] = v
            if v < row_min:
                row_min = v
        if row_min > 2:
            return 3
        prev = curr
    return prev[lb] if prev[lb] <= 2 else 3


def classify_ed1_type_voynich(a: str, b: str) -> str:
    if len(a) == len(b):
        for ca, cb in zip(a, b):
            if ca != cb:
                p = frozenset((ca, cb))
                if p == frozenset(("k", "t")) or p == frozenset(("p", "f")):
                    return "SUB_KT_PF"
                if p == frozenset(("c", "s")):
                    return "SUB_CH_SH"
                if p == frozenset(("e", "o")):
                    return "SUB_E_O"
                return "SUB_OTHER"
    else:
        if len(a) > len(b):
            a, b = b, a
        i = 0
        while i < len(a) and a[i] == b[i]:
            i += 1
        ins = b[i]
        if ins == "e":
            return "INS_DEL_E"
        if ins == "o":
            return "INS_DEL_O"
        return "INS_DEL_OTHER"
    return "OTHER"


def eval_pb_edit_distance_fast(
    label: str,
    corp: dict[str, list[list[list[str]]]],
    extract_m_fn,
    min_lens: tuple[int, ...] = (1,),
    n_null: int = 100,
    seed: int = SEED + 700,
    do_type_breakdown: bool = False,
) -> dict[int, dict[str, float]]:
    """
    BLAS-vectorized exact within-paragraph LAG>=3 ParaBurst for EXACT (M1==M2),
    ED1 (M1!=M2, Levenshtein==1), and ED2 (M1!=M2, Levenshtein==2) against n_null WFOL shuffles.
    Evaluates all requested min_lens in ONE pass (~0.2s for 100x WFOL!).
    """
    mc: collections.Counter[str] = collections.Counter()
    fol_paras_m: list[list[list[str]]] = []
    for f in sorted(corp.keys()):
        ps_m = [[extract_m_fn(w) for ln in p for w in ln] for p in corp[f]]
        for seq in ps_m:
            mc.update(seq)
        fol_paras_m.append(ps_m)

    top30_m = {m for m, _ in mc.most_common(30)}
    min_lo = min(min_lens)
    valid_m = [m for m in mc.keys() if m not in top30_m and len(m) >= min_lo]
    m2i = {m: i for i, m in enumerate(valid_m)}
    mlens = np.array([len(m) for m in valid_m], dtype=np.int32)

    # Exact SymSpell <=2-deletion candidate generation (0 false negatives for Levenshtein <= 2!)
    # Only consider stems that appear in at least one multi-para folio.
    fol_raw_ids: list[tuple[np.ndarray, list[int]]] = []
    active_ids: set[int] = set()
    fol_id_sets: list[set[int]] = []
    for ps in fol_paras_m:
        if len(ps) < 2:
            continue
        flat: list[int] = []
        lens: list[int] = []
        uniq_f: set[int] = set()
        for seq in ps:
            ids = [m2i.get(m, -1) for m in seq]
            flat.extend(ids)
            lens.append(len(ids))
            for x in ids:
                if x >= 0:
                    uniq_f.add(x)
        fol_raw_ids.append((np.array(flat, dtype=np.int32), lens))
        fol_id_sets.append(uniq_f)
        active_ids.update(uniq_f)

    # Index active stems by <=2-deletion keys
    key_to_ids: dict[str, list[int]] = collections.defaultdict(list)
    short_ids: list[int] = []
    for idx in sorted(active_ids):
        s = valid_m[idx]
        L = len(s)
        if L <= 3:
            short_ids.append(idx)
            # Also add s and its 1-dels so short stems pair with len 4-5 stems
            key_to_ids[s].append(idx)
            if L >= 2:
                seen_k: set[str] = {s}
                for i in range(L):
                    k1 = s[:i] + s[i + 1 :]
                    if k1 not in seen_k:
                        seen_k.add(k1)
                        key_to_ids[k1].append(idx)
            continue
        seen_k = {s}
        key_to_ids[s].append(idx)
        for i in range(L):
            s1 = s[:i] + s[i + 1 :]
            if s1 not in seen_k:
                seen_k.add(s1)
                key_to_ids[s1].append(idx)
            for j in range(i + 1, L):
                s2 = s[:i] + s[i + 1 : j] + s[j + 1 :]
                if s2 not in seen_k:
                    seen_k.add(s2)
                    key_to_ids[s2].append(idx)

    # Map each active stem to set of folios it appears on (to prune non-co-occurring pairs immediately)
    id_fols: dict[int, set[int]] = collections.defaultdict(set)
    for fi, fset in enumerate(fol_id_sets):
        for idx in fset:
            id_fols[idx].add(fi)

    cand_pairs: set[tuple[int, int]] = set()
    # All pairs among short stems (len <= 3) that share a folio
    for a_p in range(len(short_ids)):
        u = short_ids[a_p]
        fu = id_fols[u]
        for b_p in range(a_p + 1, len(short_ids)):
            v = short_ids[b_p]
            if not fu.isdisjoint(id_fols[v]):
                cand_pairs.add((u, v) if u < v else (v, u))
    for bucket in key_to_ids.values():
        nb = len(bucket)
        if nb < 2:
            continue
        for a_p in range(nb):
            u = bucket[a_p]
            fu = id_fols[u]
            lu = int(mlens[u])
            for b_p in range(a_p + 1, nb):
                v = bucket[b_p]
                if abs(lu - int(mlens[v])) <= 2 and not fu.isdisjoint(id_fols[v]):
                    cand_pairs.add((u, v) if u < v else (v, u))

    ed1_edges: list[tuple[int, int]] = []
    ed2_edges: list[tuple[int, int]] = []
    ed1_t_names = ("SUB_KT_PF", "SUB_CH_SH", "SUB_E_O", "INS_DEL_E", "INS_DEL_O", "SUB_OTHER", "INS_DEL_OTHER")
    ed1_t_idx = {k: i for i, k in enumerate(ed1_t_names)}
    ed1_edge_type: dict[tuple[int, int], int] = {}

    for u, v in cand_pairs:
        d = _lev_bounded2(valid_m[u], valid_m[v])
        if d == 1:
            ed1_edges.append((u, v))
            if do_type_breakdown:
                ed1_edge_type[(u, v)] = ed1_t_idx[classify_ed1_type_voynich(valid_m[u], valid_m[v])]
        elif d == 2:
            ed2_edges.append((u, v))

    # Build adjacency lists per global id for O(deg) folio matrix construction (instead of O(U^2) loop!)
    ed1_adj_g: dict[int, list[int]] = collections.defaultdict(list)
    ed2_adj_g: dict[int, list[int]] = collections.defaultdict(list)
    for u, v in ed1_edges:
        ed1_adj_g[u].append(v)
        ed1_adj_g[v].append(u)
    for u, v in ed2_edges:
        ed2_adj_g[u].append(v)
        ed2_adj_g[v].append(u)

    results_by_ml: dict[int, dict[str, float]] = {}
    for ml in min_lens:
        do_tb = do_type_breakdown and (ml == min_lo)
        fol_blocks = []
        for arr_g, lens in fol_raw_ids:
            ok_g = np.where((arr_g >= 0) & (mlens[np.maximum(arr_g, 0)] >= ml), arr_g, -1)
            uniq = np.unique(ok_g[ok_g >= 0])
            U = len(uniq)
            if U == 0:
                continue
            g2l = {int(g): li for li, g in enumerate(uniq)}
            loc_arr = np.array([g2l[int(x)] if x >= 0 else -1 for x in ok_g], dtype=np.int32)
            A1 = np.zeros((U, U), dtype=np.float32)
            A2 = np.zeros((U, U), dtype=np.float32)
            tb_edges: list[tuple[int, int, int]] | None = [] if do_tb else None
            tb_map: dict[tuple[int, int], int] | None = {} if do_tb else None
            for i_l in range(U):
                gi = int(uniq[i_l])
                for gj in ed1_adj_g.get(gi, ()):
                    j_l = g2l.get(gj)
                    if j_l is not None and j_l > i_l:
                        A1[i_l, j_l] = 1.0
                        A1[j_l, i_l] = 1.0
                        if tb_edges is not None and tb_map is not None:
                            pr = (gi, gj) if gi < gj else (gj, gi)
                            ti = ed1_edge_type[pr]
                            tb_edges.append((i_l, j_l, ti))
                            tb_map[(i_l, j_l)] = ti
                            tb_map[(j_l, i_l)] = ti
                for gj in ed2_adj_g.get(gi, ()):
                    j_l = g2l.get(gj)
                    if j_l is not None and j_l > i_l:
                        A2[i_l, j_l] = 1.0
                        A2[j_l, i_l] = 1.0
            if tb_edges is not None and tb_edges:
                tb_u = np.array([e[0] for e in tb_edges], dtype=np.int32)
                tb_v = np.array([e[1] for e in tb_edges], dtype=np.int32)
                tb_t = np.array([e[2] for e in tb_edges], dtype=np.int32)
                tb_pack = (tb_u, tb_v, tb_t, tb_map)
            else:
                tb_pack = None
            # Precompute para_id per token & lag1/lag2 masks inside paragraphs with L>=4
            p_ids = np.empty(len(loc_arr), dtype=np.int32)
            pos = 0
            valid_p_mask = np.zeros(len(loc_arr), dtype=bool)
            for pi, L in enumerate(lens):
                p_ids[pos : pos + L] = pi
                if L >= 4:
                    valid_p_mask[pos : pos + L] = True
                pos += L
            m_l1 = valid_p_mask[:-1] & (p_ids[:-1] == p_ids[1:])
            m_l2 = valid_p_mask[:-2] & (p_ids[:-2] == p_ids[2:])
            fol_blocks.append((loc_arr, len(lens), p_ids, valid_p_mask, m_l1, m_l2, U, A1, A2, tb_pack))

        def eval_all_fols(arr_override: list[np.ndarray] | None = None):
            ex_s = e1_s = e2_s = 0.0
            tc_s = np.zeros(len(ed1_t_names), dtype=np.float64) if do_tb else None
            for fi, (loc_arr0, n_p, p_ids, vpm, m_l1, m_l2, U, A1, A2, tb_pack) in enumerate(fol_blocks):
                la = arr_override[fi] if arr_override is not None else loc_arr0
                ok = vpm & (la >= 0)
                if not np.any(ok):
                    continue
                C = np.bincount(p_ids[ok] * U + la[ok], minlength=n_p * U).reshape(n_p, U).astype(np.float32)
                ex_s += float(np.sum(C * (C - 1.0))) * 0.5
                e1_s += float(np.sum((C @ A1) * C)) * 0.5
                e2_s += float(np.sum((C @ A2) * C)) * 0.5
                if tc_s is not None and tb_pack is not None:
                    tb_u, tb_v, tb_t, tb_map = tb_pack
                    wts = np.sum(C[:, tb_u] * C[:, tb_v], axis=0)
                    tc_s += np.bincount(tb_t, weights=wts, minlength=len(ed1_t_names))
                for lag, mlk in ((1, m_l1), (2, m_l2)):
                    a = la[:-lag][mlk]
                    b = la[lag:][mlk]
                    both_ok = (a >= 0) & (b >= 0)
                    if np.any(both_ok):
                        ao = a[both_ok]
                        bo = b[both_ok]
                        ex_s -= float(np.sum(ao == bo))
                        e1_s -= float(np.sum(A1[ao, bo]))
                        e2_s -= float(np.sum(A2[ao, bo]))
                        if tc_s is not None and tb_pack is not None:
                            tb_map = tb_pack[3]
                            for x_a, x_b in zip(ao.tolist(), bo.tolist()):
                                ti = tb_map.get((x_a, x_b))
                                if ti is not None:
                                    tc_s[ti] -= 1.0
            return int(round(ex_s)), int(round(e1_s)), int(round(e2_s)), (np.rint(tc_s).astype(np.int64) if tc_s is not None else None)

        obs_ex, obs_e1, obs_e2, obs_tc = eval_all_fols(None)
        rng = np.random.default_rng(seed + ml * 17)
        sh_arrs = [blk[0].copy() for blk in fol_blocks]
        n_ex = np.zeros(n_null, dtype=np.int64)
        n_e1 = np.zeros(n_null, dtype=np.int64)
        n_e2 = np.zeros(n_null, dtype=np.int64)
        n_tc = np.zeros((n_null, len(ed1_t_names)), dtype=np.int64) if do_tb else None
        for r in range(n_null):
            for arr in sh_arrs:
                rng.shuffle(arr)
            ax, a1, a2, atc = eval_all_fols(sh_arrs)
            n_ex[r] = ax
            n_e1[r] = a1
            n_e2[r] = a2
            if n_tc is not None and atc is not None:
                n_tc[r] = atc

        def _st(ov: int, arr: np.ndarray) -> tuple[float, float, int]:
            mu = float(arr.mean())
            sd = float(arr.std(ddof=1)) if len(arr) > 1 else 1e-9
            return ov / max(1.0, mu), (ov - mu) / max(1e-9, sd), int(np.sum(arr >= ov))

        r_ex, z_ex, p_ex = _st(obs_ex, n_ex)
        r_e1, z_e1, p_e1 = _st(obs_e1, n_e1)
        r_e2, z_e2, p_e2 = _st(obs_e2, n_e2)
        print(
            f"    {label:<24} (len>={ml}) | "
            f"EXACT: {obs_ex:5d} {r_ex:5.2f}x (z={z_ex:+5.1f},p={p_ex:3d}) | "
            f"ED1(M1!=M2): {obs_e1:5d} {r_e1:5.2f}x (z={z_e1:+5.1f},p={p_e1:3d}) | "
            f"ED2(M1!=M2): {obs_e2:5d} {r_e2:5.2f}x (z={z_e2:+5.1f},p={p_e2:3d})"
        )
        if do_tb and obs_tc is not None and n_tc is not None:
            parts = []
            for ti, tnm in enumerate(ed1_t_names):
                if obs_tc[ti] >= 10:
                    rt, zt, pt = _st(int(obs_tc[ti]), n_tc[:, ti])
                    parts.append(f"{tnm}:{int(obs_tc[ti])}({rt:.2f}x,z={zt:+.1f},p={pt})")
            print("      ED1 breakdown: " + " | ".join(parts))

        results_by_ml[ml] = {
            "r_ex": r_ex, "z_ex": z_ex, "p_ex": float(p_ex),
            "r_ed1": r_e1, "z_ed1": z_e1, "p_ed1": float(p_e1),
            "r_ed2": r_e2, "z_ed2": z_e2, "p_ed2": float(p_e2),
        }
    return results_by_ml


def run_part1_3_pb_edit_distance(
    b_zl: dict[str, list[list[list[str]]]],
    b_it: dict[str, list[list[list[str]]]],
    reglue_zl: dict[str, list[list[list[str]]]],
    reglue_it: dict[str, list[list[list[str]]]],
    lat_prose: dict[str, list[list[list[str]]]],
    hung_corp: dict[str, list[list[list[str]]]],
) -> None:
    print("\n  [1.3] Within-Paragraph Edit-Distance Proximity PB_ed1 & PB_ed2 (M1 != M2, LAG>=3, 100x WFOL null):")

    def b_m(w: str) -> str:
        return cached_pme(w)[1]

    def lat_m(w: str) -> str:
        return w20.split_latin_morph_lossless(w)[0]

    def suf2_m(w: str) -> str:
        return w20.split_suf2_generic(w)[0]

    def id_w(w: str) -> str:
        return w

    eval_pb_edit_distance_fast("CURRIER_B_ZL (M)", b_zl, b_m, min_lens=(1, 3), n_null=100, seed=SEED + 710, do_type_breakdown=True)
    eval_pb_edit_distance_fast("CURRIER_B_IT (M)", b_it, b_m, min_lens=(1, 3), n_null=100, seed=SEED + 720, do_type_breakdown=True)
    eval_pb_edit_distance_fast("REGLUE_LRS_ZL (M)", reglue_zl, b_m, min_lens=(1, 3), n_null=100, seed=SEED + 730)
    eval_pb_edit_distance_fast("LAT_3TR (MRPH stem)", lat_prose, lat_m, min_lens=(1, 3), n_null=100, seed=SEED + 750)
    eval_pb_edit_distance_fast("LAT_3TR (raw WORD)", lat_prose, id_w, min_lens=(1, 3), n_null=100, seed=SEED + 770)
    eval_pb_edit_distance_fast("HUNG_JOKAI (SUF2 stem)", hung_corp, suf2_m, min_lens=(1, 3), n_null=100, seed=SEED + 780)


# ======================================================================================
# PART 2: 3 REVERSIBLE (200/200 RT, ZERO SAT, ZERO P-LOAD) INTERNAL-M-MODIFIER WHEELS
# ======================================================================================

def lat_flex_cls4(w: str) -> int:
    _, suf = w20.split_latin_morph_lossless(w)
    if suf in ("", "a", "am", "us"):
        return 0
    if suf in ("e", "es", "i", "is"):
        return 1
    if suf in ("o", "os", "as", "um", "em"):
        return 2
    return 3


FREE_C_POOLS: dict[int, tuple[tuple[tuple[str, float], ...], tuple[tuple[str, float], ...], tuple[tuple[str, float], ...]]] = {
    0: (
        (("aiin", 0.24), ("ar", 0.14), ("al", 0.08), ("ain", 0.06)),
        (("edy", 0.28), ("eedy", 0.12), ("ey", 0.08)),
        (("aiin", 0.22), ("ain", 0.14), ("ar", 0.12)),
    ),
    1: (
        (("edy", 0.22), ("ey", 0.14), ("dy", 0.10), ("eey", 0.06)),
        (("edy", 0.24), ("eedy", 0.14), ("y", 0.10)),
        (("aiin", 0.18), ("ain", 0.14), ("ar", 0.10), ("al", 0.06)),
    ),
    2: (
        (("y", 0.20), ("or", 0.12), ("in", 0.10), ("iin", 0.06), ("r", 0.04)),
        (("y", 0.20), ("edy", 0.16), ("ey", 0.12)),
        (("or", 0.18), ("in", 0.14), ("aiin", 0.10), ("air", 0.06)),
    ),
    3: (
        (("ol", 0.20), ("ody", 0.12), ("s", 0.10), ("am", 0.06), ("om", 0.04)),
        (("y", 0.20), ("edy", 0.16), ("ey", 0.12)),
        (("al", 0.18), ("ar", 0.14), ("am", 0.10), ("aiin", 0.06)),
    ),
}

FREE_C_ALLOWED: dict[int, frozenset[str]] = {}
for _c, (_b, _f, _p) in FREE_C_POOLS.items():
    _s = {e for e, _ in _b} | {e for e, _ in _f} | {e for e, _ in _p}
    assert _s <= set(w9.CANON_ENDS_STR)
    FREE_C_ALLOWED[_c] = frozenset(_s)


def sample_free_c_ending(c: int, w_para: float, rng: random.Random) -> str:
    base_l, f_l, p_l = FREE_C_POOLS[c]
    u = rng.random()
    acc = 0.0
    for en, wt in base_l:
        acc += wt
        if u < acc:
            return en
    if rng.random() < w_para:
        u2 = rng.random() * sum(wt for _, wt in f_l)
        a2 = 0.0
        for en, wt in f_l:
            a2 += wt
            if u2 < a2:
                return en
        return f_l[-1][0]
    u2 = rng.random() * sum(wt for _, wt in p_l)
    a2 = 0.0
    for en, wt in p_l:
        a2 += wt
        if u2 < a2:
            return en
    return p_l[-1][0]


_BENCH_STATE_RE = re.compile(r"(ch|sh)c([ktpf])h")


def _safe_m_fast(m: str, c: int, probe_e: tuple[str, ...]) -> bool:
    if not m or m in CLITIC_SET or _BENCH_STATE_RE.search(m):
        return False
    if m[0] in ("q", "o", "y", "d", "l", "r", "s") or m[-1] in "eodai":
        return False
    if w19.TAIL_TO_C_BANK.get(w18.m_tail_canon(m), -1) != c:
        return False
    for en in probe_e:
        w0 = m + en
        if w0 in CLITIC_SET or w9.canon_pme_split(w0, "CANON_A") != ("", m, en):
            return False
    for pr in ("qo", "o", "d"):
        tok = pr + m + probe_e[0]
        if tok in CLITIC_SET or w9.canon_pme_split(tok, "CANON_A") != (pr, m, probe_e[0]):
            return False
    return True


def build_internal_m_modifier_families(
    need_c: dict[int, int],
    n_vars: int = 4,
) -> dict[int, list[tuple[str, ...]]]:
    assert n_vars in (4, 8)
    fams: dict[int, list[tuple[str, ...]]] = {0: [], 1: [], 2: [], 3: []}
    used: set[str] = set()
    probe_by_c = {c: tuple(sorted(FREE_C_ALLOWED[c]))[:3] for c in range(4)}

    mids_1 = ("", "o", "a", "ol", "al", "or", "ar", "l", "r", "d", "k", "t", "ch", "sh", "s", "ok", "ot", "ek", "et", "od", "ed", "och", "osh")
    mids_2 = ("o", "a", "l", "r", "d", "k", "t", "ch", "sh", "s", "e", "n", "m", "p", "f")

    def gen_mids():
        for m1 in mids_1:
            yield m1
        for a in mids_2:
            for b in mids_2:
                yield a + b
        for a in mids_2[:10]:
            for b in mids_2[:10]:
                for d in mids_2[:8]:
                    yield a + b + d

    def try_add(c: int, variants: tuple[str, ...], req_bgo: str | None) -> bool:
        if len(set(variants)) != n_vars or any(v in used for v in variants):
            return False
        b0 = w18.m_bgo_class(variants[0])
        if req_bgo is not None and b0 != req_bgo:
            return False
        pe = probe_by_c[c]
        for v in variants:
            if w18.m_bgo_class(v) != b0 or not _safe_m_fast(v, c, pe):
                return False
        for v in variants:
            used.add(v)
        fams[c].append(variants)
        return True

    if need_c[0] > 0:
        heads0 = ("k", "t", "ckh", "cth", "p", "f", "cph", "cfh")
        for mid in gen_mids():
            if len(fams[0]) >= need_c[0]:
                break
            for h in heads0:
                if len(fams[0]) >= need_c[0]:
                    break
                if n_vars == 4:
                    vs = (h + mid + "ek", h + mid + "eek", h + mid + "et", h + mid + "eet")
                else:
                    vs = (
                        h + mid + "ek", h + mid + "eek", h + mid + "et", h + mid + "eet",
                        h + mid + "eok", h + mid + "eeok", h + mid + "eot", h + mid + "eeot",
                    )
                try_add(0, vs, "G")

    if need_c[1] > 0:
        heads1 = ("ch", "sh")
        for mid in gen_mids():
            if len(fams[1]) >= need_c[1]:
                break
            for h in heads1:
                if len(fams[1]) >= need_c[1]:
                    break
                if n_vars == 4:
                    vs = (h + mid + "ech", h + mid + "eech", h + mid + "esh", h + mid + "eesh")
                else:
                    vs = (
                        h + mid + "ech", h + mid + "eech", h + mid + "esh", h + mid + "eesh",
                        h + mid + "eoch", h + mid + "eeoch", h + mid + "eosh", h + mid + "eeosh",
                    )
                try_add(1, vs, "B")

    if need_c[2] > 0:
        heads2 = ("a", "e", "c", "m", "n", "i")
        tails2 = ("l", "r", "n")
        for mid in gen_mids():
            if len(fams[2]) >= need_c[2]:
                break
            for h in heads2:
                for t in tails2:
                    if len(fams[2]) >= need_c[2]:
                        break
                    if n_vars == 4:
                        vs = (h + mid + "e" + t, h + mid + "ee" + t, h + mid + "oe" + t, h + mid + "oee" + t)
                    else:
                        vs = (
                            h + mid + "e" + t, h + mid + "ee" + t, h + mid + "oe" + t, h + mid + "oee" + t,
                            h + mid + "ae" + t, h + mid + "aee" + t, h + mid + "eoe" + t, h + mid + "eoee" + t,
                        )
                    try_add(2, vs, "O")

    if need_c[3] > 0:
        heads3 = ("k", "t", "p", "f", "ckh", "cth", "a", "e", "c", "m", "n")
        for mid in gen_mids():
            if len(fams[3]) >= need_c[3]:
                break
            for h in heads3:
                if len(fams[3]) >= need_c[3]:
                    break
                if n_vars == 4:
                    vs = (h + mid + "ep", h + mid + "eep", h + mid + "ef", h + mid + "eef")
                else:
                    vs = (
                        h + mid + "ep", h + mid + "eep", h + mid + "ef", h + mid + "eef",
                        h + mid + "oep", h + mid + "oeep", h + mid + "oef", h + mid + "oeef",
                    )
                try_add(3, vs, None)

    for c in range(4):
        assert len(fams[c]) >= need_c[c], f"M-mod bank C{c} short: {len(fams[c])} < {need_c[c]}"
        fams[c] = fams[c][: need_c[c]]
    return fams


class W23InternalMModifierLab:
    def __init__(
        self,
        b_by_fol: dict[str, list[list[list[str]]]],
        meta_b: dict[str, dict[str, str]],
        lat_by_tr: dict[str, list[str]],
        lat_prose_corp: dict[str, list[list[list[str]]]],
    ) -> None:
        self.base = w15.W15PosSplitZeroHomLab(b_by_fol, meta_b, lat_by_tr, lat_prose_corp)
        self.b_by_fol = b_by_fol
        self.meta_b = meta_b
        self.lat_prose_corp = lat_prose_corp
        self.w_para_map = w22.build_bifolio_smooth_para_weights(b_by_fol, meta_b, seed=SEED + 5555)
        self.default_m_cls = {
            "B": self.base.bench_cores[0],
            "G": self.base.gallows_cores[0],
            "O": self.base.other_cores[0],
        }
        self._build_enc12_abbrev_m_mod()
        self._build_enc3_lossless_m_mod()

    def _assign_c_for_bgo(self, bgo: str, idx: int) -> int:
        if bgo == "B":
            return 1
        if bgo == "O":
            return 2 if (idx % 3 != 0) else 3
        return 0 if (idx % 4 != 0) else 3

    def _choose_clean_p_free(
        self,
        m: str,
        en: str,
        l1_prev: str,
        rng: random.Random,
        allow_qo: bool,
        bgo: str,
    ) -> str:
        m_ref = m if m in self.base.p_logp_by_m else self.default_m_cls[bgo]
        pr = self.base._choose_p_l1_seam(m_ref, en, l1_prev, rng, allow_qo=allow_qo)
        tok = pr + m + en
        if tok in CLITIC_SET or not is_canon_a_clean(tok):
            return ""
        if cached_pme(tok) != (pr, m, en):
            return ""
        return pr

    def _make_cbits(self, seed: int, n: int, p_one: float = 0.14) -> list[int]:
        rng = random.Random(seed)
        return [1 if rng.random() < p_one else 0 for _ in range(n)]

    def _shrink_para(self, para_lines: list[list[str]], keep_frac: float = 0.90) -> list[list[str]]:
        out: list[list[str]] = []
        for ln in para_lines:
            k = max(2, int(round(len(ln) * keep_frac))) if len(ln) >= 3 else len(ln)
            out.append(ln[:k])
        return out

    def _reorder_pairs_para(self, lines: list[list[object]], cls_fn, seed: int) -> list[list[object]]:
        cls_map = {item: cls_fn(item) for ln in lines for item in ln}
        out, _ = w18.W18StatefulSuffixLab.reorder_para_calibrated_bg(
            self, lines, cls_map, seed, 0.36, 0.45, None
        )
        return out

    def _build_enc12_abbrev_m_mod(self) -> None:
        by_c: dict[int, list[str]] = {0: [], 1: [], 2: [], 3: []}
        for idx, (st, _) in enumerate(self.base.abbr_counts_105k.most_common()):
            bgo = self.base.abbr_stem_cls[st]
            by_c[self._assign_c_for_bgo(bgo, idx)].append(st)
        fams = build_internal_m_modifier_families({c: len(by_c[c]) for c in range(4)}, n_vars=4)
        self.e12_s2vars: dict[str, tuple[str, ...]] = {}
        self.e12_s2c: dict[str, int] = {}
        self.e12_s2bgo: dict[str, str] = {}
        self.e12_m2sf: dict[str, tuple[str, int]] = {}
        for c in range(4):
            for st, vs in zip(by_c[c], fams[c]):
                self.e12_s2vars[st] = vs
                self.e12_s2c[st] = c
                self.e12_s2bgo[st] = w18.m_bgo_class(vs[0])
                for fi, m_v in enumerate(vs):
                    self.e12_m2sf[m_v] = (st, fi)
        assert len(self.e12_s2vars) == len(self.base.abbr_counts_105k)

    @staticmethod
    def _pos_clock_2bit(line_idx: int, content_idx: int) -> int:
        b0 = (1 if content_idx < 3 else 0) ^ (line_idx & 1)
        b1 = ((content_idx // 2) + (line_idx >> 1)) & 1
        return b0 | (b1 << 1)

    def enc12_para(
        self,
        pair_lines: list[list[tuple[str, int]]],
        c_bits: list[int],
        w_para: float,
        seed: int,
        use_pos_clock: bool,
    ) -> tuple[list[list[str]], int]:
        rng = random.Random(seed)
        out: list[list[str]] = []
        ci = 0
        nc = len(c_bits)
        for li, ln in enumerate(pair_lines):
            row: list[str] = []
            l1_prev = "START"
            for wi, (st, fcls) in enumerate(ln):
                mod_idx = (fcls ^ self._pos_clock_2bit(li, wi)) if use_pos_clock else fcls
                m = self.e12_s2vars[st][mod_idx]
                c = self.e12_s2c[st]
                en = sample_free_c_ending(c, w_para, rng)
                bgo = self.e12_s2bgo[st]
                pr = self._choose_clean_p_free(m, en, l1_prev, rng, allow_qo=(bgo == "G"), bgo=bgo)
                tok = pr + m + en
                assert tok not in CLITIC_SET and cached_pme(tok) == (pr, m, en)
                row.append(tok)
                fe = w9.fine_end(tok)
                if fe in CLITIC_BY_FE:
                    cb = c_bits[ci % nc]
                    ci += 1
                    if cb == 1:
                        clit = CLITIC_BY_FE[fe]
                        row.append(clit)
                        l1_prev = f"{w9.fine_end(clit)}|{w12.bench_class(clit)}"
                    else:
                        l1_prev = f"{fe}|{w12.bench_class(tok)}"
                else:
                    l1_prev = f"{fe}|{w12.bench_class(tok)}"
            out.append(row)
        return out, ci

    def dec12_para(
        self,
        para_lines: list[list[str]],
        use_pos_clock: bool,
    ) -> tuple[list[list[tuple[str, int]]], list[int]]:
        out: list[list[tuple[str, int]]] = []
        cbits: list[int] = []
        for li, ln in enumerate(para_lines):
            row: list[tuple[str, int]] = []
            i = 0
            wi = 0
            L = len(ln)
            while i < L:
                tok = ln[i]
                assert tok not in CLITIC_SET
                _, m, en = cached_pme(tok)
                st, mod_idx = self.e12_m2sf[m]
                c = w19.TAIL_TO_C_BANK[w18.m_tail_canon(m)]
                assert en in FREE_C_ALLOWED[c]
                fcls = (mod_idx ^ self._pos_clock_2bit(li, wi)) if use_pos_clock else mod_idx
                row.append((st, fcls))
                wi += 1
                fe = w9.fine_end(tok)
                if fe in CLITIC_BY_FE:
                    if i + 1 < L and ln[i + 1] in CLITIC_SET:
                        assert ln[i + 1] == CLITIC_BY_FE[fe]
                        cbits.append(1)
                        i += 2
                    else:
                        cbits.append(0)
                        i += 1
                else:
                    i += 1
            out.append(row)
        return out, cbits

    def _build_enc3_lossless_m_mod(self) -> None:
        by_st: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        for w, cnt in self.base.lat_counts_105k.items():
            st, suf = w20.split_latin_morph_lossless(w)
            by_st[st][suf] += cnt

        sk_sufs: dict[str, list[str]] = {}
        sk_tok: dict[str, int] = {}
        for st in sorted(by_st.keys()):
            sufs = [s for s, _ in sorted(by_st[st].items(), key=lambda kv: (-kv[1], kv[0]))]
            for bi in range(0, len(sufs), 8):
                grp = sufs[bi : bi + 8]
                sk = st if bi == 0 else f"{st}#{bi // 8}"
                sk_sufs[sk] = grp
                sk_tok[sk] = sum(by_st[st][s] for s in grp)

        sk_sorted = sorted(sk_sufs.keys(), key=lambda k: (-sk_tok[k], k))
        by_c: dict[int, list[str]] = {0: [], 1: [], 2: [], 3: []}
        for idx, sk in enumerate(sk_sorted):
            raw_st = sk.split("#", 1)[0]
            bgo = w15.lat_class_matched(raw_st)
            by_c[self._assign_c_for_bgo(bgo, idx)].append(sk)

        fams8 = build_internal_m_modifier_families({c: len(by_c[c]) for c in range(4)}, n_vars=8)
        self.e3_w2m: dict[str, str] = {}
        self.e3_m2w: dict[str, str] = {}
        self.e3_m2c: dict[str, int] = {}
        self.e3_m2bgo: dict[str, str] = {}
        for c in range(4):
            for sk, vs in zip(by_c[c], fams8[c]):
                raw_st = sk.split("#", 1)[0]
                bgo = w18.m_bgo_class(vs[0])
                for si, suf in enumerate(sk_sufs[sk]):
                    raw_w = raw_st + suf
                    m_v = vs[si]
                    self.e3_w2m[raw_w] = m_v
                    self.e3_m2w[m_v] = raw_w
                    self.e3_m2c[m_v] = c
                    self.e3_m2bgo[m_v] = bgo
        assert len(self.e3_w2m) == len(self.base.lat_counts_105k)

    def enc3_para(
        self,
        raw_lines: list[list[str]],
        c_bits: list[int],
        w_para: float,
        seed: int,
    ) -> tuple[list[list[str]], int]:
        rng = random.Random(seed)
        out: list[list[str]] = []
        ci = 0
        nc = len(c_bits)
        for ln in raw_lines:
            row: list[str] = []
            l1_prev = "START"
            for w in ln:
                m = self.e3_w2m[w]
                c = self.e3_m2c[m]
                en = sample_free_c_ending(c, w_para, rng)
                bgo = self.e3_m2bgo[m]
                pr = self._choose_clean_p_free(m, en, l1_prev, rng, allow_qo=(bgo == "G"), bgo=bgo)
                tok = pr + m + en
                assert tok not in CLITIC_SET and cached_pme(tok) == (pr, m, en)
                row.append(tok)
                fe = w9.fine_end(tok)
                if fe in CLITIC_BY_FE:
                    cb = c_bits[ci % nc]
                    ci += 1
                    if cb == 1:
                        clit = CLITIC_BY_FE[fe]
                        row.append(clit)
                        l1_prev = f"{w9.fine_end(clit)}|{w12.bench_class(clit)}"
                    else:
                        l1_prev = f"{fe}|{w12.bench_class(tok)}"
                else:
                    l1_prev = f"{fe}|{w12.bench_class(tok)}"
            out.append(row)
        return out, ci

    def dec3_para(self, para_lines: list[list[str]]) -> tuple[list[list[str]], list[int]]:
        out: list[list[str]] = []
        cbits: list[int] = []
        for ln in para_lines:
            row: list[str] = []
            i = 0
            L = len(ln)
            while i < L:
                tok = ln[i]
                assert tok not in CLITIC_SET
                _, m, en = cached_pme(tok)
                c = w19.TAIL_TO_C_BANK[w18.m_tail_canon(m)]
                assert en in FREE_C_ALLOWED[c]
                row.append(self.e3_m2w[m])
                fe = w9.fine_end(tok)
                if fe in CLITIC_BY_FE:
                    if i + 1 < L and ln[i + 1] in CLITIC_SET:
                        assert ln[i + 1] == CLITIC_BY_FE[fe]
                        cbits.append(1)
                        i += 2
                    else:
                        cbits.append(0)
                        i += 1
                else:
                    i += 1
            out.append(row)
        return out, cbits

    def verify_rt(self, n_msg: int = 200) -> None:
        print("\n=== PART 2 ROUND-TRIP VERIFICATION (200/200 SAMPLES EACH, ZERO SAT, ZERO P-LOAD, 0% CANON_A LEAK) ===")
        line_shape = [8, 9, 7, 8, 6]
        n_tok = sum(line_shape)

        def make_para(stream: list[str], w0: int) -> list[list[str]]:
            chunk = stream[w0 : w0 + n_tok]
            para, pos = [], 0
            for L in line_shape:
                para.append(chunk[pos : pos + L])
                pos += L
            return para

        for tag, use_clk, s_off in (
            ("M_MOD_FLEX_ABBREV_RT", False, 100),
            ("M_MOD_POS_CLOCK_ABBREV_RT", True, 400),
        ):
            ok, samp = 0, []
            for i in range(n_msg):
                w0 = (i * 53) % (len(self.base.all_lat_words) - n_tok - 1)
                rp = make_para(self.base.all_lat_words, w0)
                in_p = [[(self.base.abbr_tok(w), lat_flex_cls4(w)) for w in ln] for ln in rp]
                bg_p = self._reorder_pairs_para(in_p, lambda it: self.e12_s2bgo[it[0]], SEED + s_off + i)
                cbs = self._make_cbits(SEED + s_off + 1000 + i, n_tok + 10, p_one=0.14)
                wp = 0.05 + 0.90 * ((i % 20) / 19.0)
                ct, used_c = self.enc12_para(bg_p, cbs, wp, SEED + s_off + 2000 + i, use_pos_clock=use_clk)
                if i == 0:
                    samp = [tok for ln in ct for tok in ln]
                for ln in ct:
                    for tok in ln:
                        assert is_canon_a_clean(tok), f"CANON_A leak {tag}: {tok}"
                dp, dcb = self.dec12_para(ct, use_pos_clock=use_clk)
                if dp == bg_p and dcb == cbs[:used_c]:
                    ok += 1
            assert ok == n_msg
            print(
                f"  {tag:<30}: {ok}/{n_msg} EXACT RT | 0% CANON_A leak | "
                f"[LOSSY_ABBREV_BOUND; 48% free-E drift, read() w-free] | sample={samp[:6]}"
            )

        ok3, samp3 = 0, []
        for i in range(n_msg):
            w0 = (i * 53) % (len(self.base.all_lat_words) - n_tok - 1)
            rp = make_para(self.base.all_lat_words, w0)
            bg_p = self._reorder_pairs_para(rp, lambda w: self.e3_m2bgo[self.e3_w2m[w]], SEED + 700 + i)
            cbs = self._make_cbits(SEED + 1700 + i, n_tok + 10, p_one=0.14)
            wp = 0.05 + 0.90 * ((i % 20) / 19.0)
            ct, used_c = self.enc3_para(bg_p, cbs, wp, SEED + 2700 + i)
            if i == 0:
                samp3 = [tok for ln in ct for tok in ln]
            for ln in ct:
                for tok in ln:
                    assert is_canon_a_clean(tok), f"CANON_A leak E3: {tok}"
            dp, dcb = self.dec3_para(ct)
            if dp == bg_p and dcb == cbs[:used_c]:
                ok3 += 1
        assert ok3 == n_msg
        print(
            f"  {'M_MOD_COMPOUND_LOSSLESS_RT':<30}: {ok3}/{n_msg} EXACT RT | 0% CANON_A leak | "
            f"[100% LOSSLESS raw Latin; 48% free-E drift, read() w-free] | sample={samp3[:6]}"
        )

    def generate_corpora(self) -> tuple[dict[str, dict[str, list[list[list[str]]]]], dict[str, dict[str, object]]]:
        corps: dict[str, dict[str, list[list[list[str]]]]] = {
            "M_MOD_FLEX_ABBREV_RT": {},
            "M_MOD_POS_CLOCK_ABBREV_RT": {},
            "M_MOD_COMPOUND_LOSSLESS_RT": {},
        }
        sc1, sc2, sc3 = SEED + 10000, SEED + 20000, SEED + 30000
        for fol in sorted(self.b_by_fol.keys(), key=w21.fol_codic_key):
            f1, f2, f3 = [], [], []
            for pi in range(len(self.b_by_fol[fol])):
                rp = self._shrink_para(self.lat_prose_corp[fol][pi], keep_frac=0.90)
                wp = self.w_para_map[(fol, pi)]

                in12 = [[(self.base.abbr_tok(w), lat_flex_cls4(w)) for w in ln] for ln in rp]
                bg1 = self._reorder_pairs_para(in12, lambda it: self.e12_s2bgo[it[0]], sc1 + 50000)
                cb1 = self._make_cbits(sc1 + 70000, sum(len(ln) for ln in bg1) + 10, p_one=0.14)
                c1, _ = self.enc12_para(bg1, cb1, wp, sc1, use_pos_clock=False)
                f1.append(c1)

                bg2 = self._reorder_pairs_para(in12, lambda it: self.e12_s2bgo[it[0]], sc2 + 50000)
                cb2 = self._make_cbits(sc2 + 70000, sum(len(ln) for ln in bg2) + 10, p_one=0.14)
                c2, _ = self.enc12_para(bg2, cb2, wp, sc2, use_pos_clock=True)
                f2.append(c2)

                bg3 = self._reorder_pairs_para(rp, lambda w: self.e3_m2bgo[self.e3_w2m[w]], sc3 + 50000)
                cb3 = self._make_cbits(sc3 + 70000, sum(len(ln) for ln in bg3) + 10, p_one=0.14)
                c3, _ = self.enc3_para(bg3, cb3, wp, sc3)
                f3.append(c3)

                sc1 += 1
                sc2 += 1
                sc3 += 1

            corps["M_MOD_FLEX_ABBREV_RT"][fol] = f1
            corps["M_MOD_POS_CLOCK_ABBREV_RT"][fol] = f2
            corps["M_MOD_COMPOUND_LOSSLESS_RT"][fol] = f3

        stats: dict[str, dict[str, object]] = {}
        for nm, corp in corps.items():
            all_ws = [w for ps in corp.values() for p in ps for ln in p for w in ln]
            all_ms = {cached_pme(w)[1] for w in all_ws}
            clit_pct = 100.0 * sum(1 for w in all_ws if w in CLITIC_SET) / max(1, len(all_ws))
            bare_pct = 100.0 * sum(1 for w in all_ws if cached_pme(w)[0] == "") / max(1, len(all_ws))
            aa_p, aba_p = w12.aa_aba_rates(corp)
            w2bg = w14.build_bg_map(corp, "broad")
            cnt_b = collections.Counter(w2bg[w] for w in all_ws)
            tot = max(1, len(all_ws))
            stats[nm] = {
                "tokens": len(all_ws),
                "vocab_types": len(set(all_ws)),
                "M_cores": len(all_ms),
                "bare_P_pct": round(bare_pct, 1),
                "clitic_pct": round(clit_pct, 1),
                "B/G/O": f"{100.0*cnt_b['B']/tot:.1f}/{100.0*cnt_b['G']/tot:.1f}/{100.0*cnt_b['O']/tot:.1f}",
                "AA_pct": round(aa_p, 2),
                "ABA_pct": round(aba_p, 2),
            }
        return corps, stats


def main() -> None:
    t0 = time.time()
    print("=== ASTROLAB LAB W23: INTERNAL M-MODIFIER COLLAPSE (M1..M5), BANDED PB, PB_ed1 & 3 INTERNAL-M-MODIFIER WHEELS ===")
    w9.run_canonical_unit_tests()

    b_zl, meta_zl = w9.load_b_paras_and_meta("zl")
    b_it, meta_it = w9.load_b_paras_and_meta("it")
    lat_by_tr = w9.load_authentic_latin_by_treatise()
    lat_prose = w15.build_authentic_latin_prose_corpus(b_zl, meta_zl, lat_by_tr)
    reglue_zl, _ = w16.apply_reglue_counterfactual(b_zl, "REGLUE_LRS")
    reglue_it, _ = w16.apply_reglue_counterfactual(b_it, "REGLUE_LRS")
    hung_corp, meta_hung = load_hung_jokai_aligned(b_zl, meta_zl)

    # ==================================================================================
    # PART 1: INTERNAL M COLLAPSE (M0..M5), FREQUENCY-BANDED PB, & PB_ed1/PB_ed2
    # ==================================================================================
    print("\n=== PART 1: FORENSIC DISSECTION OF CURRIER B STEMS M (ZL & IT, REGLUE_LRS, ANCHORS vs LAT_3TR & HUNG_JOKAI) ===", flush=True)
    run_part1_1_m_collapse(b_zl, meta_zl, b_it, meta_it, reglue_zl, reglue_it, lat_prose, hung_corp)
    print(f"  [Part 1.1 finished at {time.time() - t0:.1f}s]", flush=True)

    run_part1_2_freq_banded_pb(b_zl, meta_zl, b_it, meta_it, reglue_zl, reglue_it, lat_prose, hung_corp, meta_hung)
    print(f"  [Part 1.2 finished at {time.time() - t0:.1f}s]", flush=True)

    run_part1_3_pb_edit_distance(b_zl, b_it, reglue_zl, reglue_it, lat_prose, hung_corp)
    print(f"  [Part 1.3 finished at {time.time() - t0:.1f}s]", flush=True)

    # ==================================================================================
    # PART 2: 3 REVERSIBLE (200/200 RT, ZERO SAT) INTERNAL-M-MODIFIER WHEELS
    # ==================================================================================
    lab = W23InternalMModifierLab(b_zl, meta_zl, lat_by_tr, lat_prose)
    print(
        f"\nPart 2 Internal-M-Modifier Banks (0 SAT, 0 FUNC_31, 0 P-load, 0 CLITIC overlap):\n"
        f"  Enc1/2 abbr stems={len(lab.e12_s2vars)} ({len(lab.e12_m2sf)} M variants = 4/stem) | "
        f"Enc3 lossless raw Latin={len(lab.e3_w2m)} raw words -> {len(lab.e3_m2w)} M variants",
        flush=True,
    )
    lab.verify_rt(n_msg=200)
    syn_models, syn_stats = lab.generate_corpora()
    for nm in (
        "M_MOD_FLEX_ABBREV_RT",
        "M_MOD_POS_CLOCK_ABBREV_RT",
        "M_MOD_COMPOUND_LOSSLESS_RT",
    ):
        print(f"  Generated {nm:<30}: {syn_stats[nm]}", flush=True)

    eval_corpora = (
        ("REAL_CURRIER_B_ZL", b_zl, meta_zl),
        ("REAL_CURRIER_B_IT", b_it, meta_it),
        ("M_MOD_FLEX_ABBREV_RT", syn_models["M_MOD_FLEX_ABBREV_RT"], meta_zl),
        ("M_MOD_POS_CLOCK_ABBREV_RT", syn_models["M_MOD_POS_CLOCK_ABBREV_RT"], meta_zl),
        ("M_MOD_COMPOUND_LOSSLESS_RT", syn_models["M_MOD_COMPOUND_LOSSLESS_RT"], meta_zl),
    )

    def canon_b_split(w: str) -> tuple[str, str]:
        _, m, e = cached_pme(w)
        return m, e

    def canon_b_m(w: str) -> str:
        return cached_pme(w)[1]

    pmaps_zl = w19.build_paradigm_maps(b_zl, min_freq=20)
    pmaps_it = w19.build_paradigm_maps(b_it, min_freq=20)

    print("\n=== SCORECARD 0: I(M;E), I(tail;E), N_eff(E|M), S1..S6 E|SAME_M & E|DIFF_M (+ S4_NONADJ vs ADJ_DIFF_BIF) ===", flush=True)
    for ci, (cname, corp, meta) in enumerate(eval_corpora):
        w18.analyze_em_decomposition(corp, cname)
        w18.analyze_per_stem_distribution(w18.extract_stem_end_pairs_voynich(corp, False), cname)
        pm_c = pmaps_zl if cname == "REAL_CURRIER_B_ZL" else (pmaps_it if cname == "REAL_CURRIER_B_IT" else w19.build_paradigm_maps(corp, min_freq=20))
        elad = w20.compute_generic_e_ladder(
            corp, meta, canon_b_split, pm_c["stem_to_c"][4], pm_c["end_to_c"][4],
            body_only=True, n_null=10, seed=SEED + 2000 + ci * 13,
        )
        obs = elad["obs"]
        sm_s = "->".join(f"{obs['SAME_M'][i]:4.1f}" for i in range(6))
        dm_s = "->".join(f"{obs['DIFF_M_ANY'][i]:4.1f}" for i in range(6))
        dc_s = "->".join(f"{obs['DIFF_M_SAME_C'][i]:4.1f}" for i in range(6))
        bif_s = w22.quick_bifolio_s4_vs_adj_check(corp, meta)
        print(
            f"    -> {cname:<30} E|SAME_M={sm_s}% | E|DIFF_M={dm_s}% (S1-S6={obs['DIFF_M_ANY'][0]-obs['DIFF_M_ANY'][5]:+.2f}pp) "
            f"| S1>WFOL={elad['g_s1_wfol_dm']:+.2f}pp(z={elad['z_wfol_s1_dm']:+.1f},p={elad['p_wfol_s1_dm']}/10) "
            f"| S1/S2/S4>WSEC z={elad['z_wsec_s1_dm']:+.1f}/{elad['z_wsec_s2_dm']:+.1f}/{elad['z_wsec_s4_dm']:+.1f}",
            flush=True,
        )
        print(f"       E|DIFF_M_SC={dc_s}% | {bif_s}", flush=True)
    print(f"  [Scorecard 0 finished at {time.time() - t0:.1f}s]", flush=True)

    print("\n=== SCORECARD 1: 13 SCALAR WALLS, PB_M & PB_ed1(M1!=M2), CRYPTANALYTIC & RAW/CENTERED BG_r(L1..L6) ===", flush=True)
    for ci, (cname, corp, _) in enumerate(eval_corpora):
        res_s = w12.compute_part1a_quick_metrics(corp, cname, n_perm_9w=2)
        eval_pb_edit_distance_fast(f"{cname[:20]} [M]", corp, canon_b_m, min_lens=(1,), n_null=40, seed=SEED + 3100 + ci)
        for mode in ("strict", "broad"):
            w2c = w14.build_bg_map(corp, mode)
            bg = w15.eval_lag16_with_shuffle_null(corp, w2c, body_only=True, compressed_bg=False, n_rep=6, seed=SEED + 800)
            raw_s = ",".join(f"{bg[k]['r_raw']:+.3f}" for k in LAGS)
            cen_s = ",".join(f"{bg[k]['net_cen']:+.3f}" for k in LAGS)
            print(f"    -> {cname:<30} [{mode.upper():6s}] BG_raw(1..6)={raw_s} | BG_netCen(1..6)={cen_s}")
        grad_b = w15.positional_bg_gradient(corp, w14.build_bg_map(corp, "broad"))
        grad_s = "/".join(f"{x:.1f}%" for x in grad_b)
        print(
            f"    -> {cname:<30} | dH(P|M-1)={res_s['dh_pm']:+5.1f}mb | AA={res_s['aa']:.2f}% ABA={res_s['aba']:.2f}% | "
            f"P(B|BG) L->R={grad_s}",
            flush=True,
        )
    print(f"  [Scorecard 1 finished at {time.time() - t0:.1f}s]", flush=True)

    print("\n=== SCORECARD 2: em-seam-strict-first-glyph-wall & FWD/BWD ANATOMY ===", flush=True)
    for cname, corp, _ in eval_corpora:
        w9.dissect_em_seam_anatomy(corp, cname, print_drivers=False)

    print("\n=== SCORECARD 3: PER-CORE P <-> E | M COUPLING & ENDING ENTROPY ===", flush=True)
    for cname, corp, _ in eval_corpora:
        w9.eval_pem_coupling(corp, cname)

    print("\n=== SCORECARD 4: CANONICAL (CANON_A) BODY_ONLY LAG>=3 V0 -> V4 & 4-WAY PROFILE ===", flush=True)
    pme_cache: dict[str, tuple] = {}
    for cname, corp, _ in eval_corpora:
        pm, vm, ks = w9.build_pme_and_keep_sets(corp)
        pme_cache[cname] = (pm, vm, ks)
        w9.eval_canon_v0_v4_lag3(corp, pm, vm, ks, cname, n_perm=15)

    print("\n=== SCORECARD 5: PART 1B P(E_a==E_b) vs DIFF_PARA_SAME_FOL (CROSS-PARA NULL) ===", flush=True)
    for ci, (cname, corp, meta) in enumerate(eval_corpora):
        w12.dissect_v4_keep_lag3_active_avoidance(corp, meta, cname, n_perm=40, seed=SEED + 900 + ci)

    print("\n=== SCORECARD 6: CANONICAL (CANON_A) 6-LEVEL SPATIAL SCALE LADDER (S1..S6, BODY_ONLY) ===", flush=True)
    for cname, corp, meta in eval_corpora:
        pm, vm, ks = pme_cache[cname]
        w9.print_spatial_ladder(f"{cname} CANON_A", w9.compute_spatial_scale_ladder(corp, meta, pm, vm, ks, True))

    print("\n=== SCORECARD 7: SPLIT PPMI-SVD (BOTH / LEFT / RIGHT, RANK 16 vs CHAIN_WORDS) ===", flush=True)
    for cname, corp, _ in eval_corpora:
        w9.eval_stress_a_split_ppmi_svd(corp, cname, n_chain=2)

    print(f"\nDone in {time.time() - t0:.1f}s.", flush=True)


if __name__ == "__main__":
    main()
