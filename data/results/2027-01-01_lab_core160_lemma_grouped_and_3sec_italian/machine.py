#!/usr/bin/env python3
"""
W25:
  - Part 1: Banded LAG>=3 (V0, V4, EX, DP, DE, DPE) & Part 1B P(E=E) [obs vs DIFF_PARA_SAME_FOL]
    dissection in Currier B (B_ZL, B_IT, REGLUE_ZL + clean anchors f66r & f85r1) across stem
    frequency bands B1 (top-30, freq>=100), B2..B3 (10..99), B4..B5 (2..9), and V4_KEEP
    (all, len>=4, compositional 2xTOP30|BR vs non-compositional); plus construction and raw
    profiling of a balanced 3-section 14th-15th c. Italian corpus ITAMED_3SEC (~23k tok,
    NAT_PARA aligned to Currier B's 83-folio/bifolio/section geometry) vs LAT_3TR & Currier B.

  - Part 2: 3 strictly 100% LOSSLESS (200/200 EXACT RT, ZERO SAT, ZERO LOSSY_ABBREV_BOUND,
    ZERO P-load, 0% CANON_A leak, 0 sh-split, stateless w-free read()) core-160 wheels
    targeting W24's last 3 cracks (N_eff=10.66 & flipped LAG>=3, over-driven EP/dH_w7(bg),
    single-section S6=1.25x) against the complete 19-metric Currier B scorecard:
      1. CORE160_LEMMA_GROUPED_ITAMED3SEC_LOSSLESS_RT (ITAMED_3SEC, ~160 core M: 29 B1 +
         131 B2..B3 pure 1-lemma-per-M + compositional M_a+M_b tail, calibrated seam).
      2. CORE160_LEMMA_GROUPED_LAT3TR_LOSSLESS_RT (exact same core-160 architecture #1 over
         3-section 15th-c Latin LAT_3TR for direct Italian vs Latin control).
      3. CORE160_SEAM_ALLO_E_ITAMED3SEC_LOSSLESS_RT (architecture #1 + 2 statelessly
         reversible E-allographs per word-slot in C0..C3 chosen locally by E_{t-1} seam
         phonotactics + smooth bifolio drift: decisive test of Part 1B, DE>EX, N_eff, and
         BOTH/LEFT/RIGHT PPMI-SVD).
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
w24 = _load_mod("w24_mod", "runs/neon_astrolab/2027-01-01_small_core_m_anatomy_and_compositional_wheel/machine.py")

SEED = 20270101 + 2525
LAGS = (1, 2, 3, 4, 5, 6)
CLITIC_SET = w17.CLITIC_SET
CLITIC_BY_FE = w17.CLITIC_BY_FE
ENDS_23 = w21.ENDS_23
PERIOD_DIR = Path("~/public/tmp/voynich/data/period").expanduser()


@functools.lru_cache(maxsize=65536)
def cached_pme(w: str) -> tuple[str, str, str]:
    return w9.canon_pme_split(w, "CANON_A")


def is_canon_a_clean(tok: str) -> bool:
    if not tok:
        return False
    pr, m, en = cached_pme(tok)
    return pr + m + en == w9.unpack_bench_state(tok)


def check_zero_h_artifacts(corp: dict[str, list[list[list[str]]]], label: str) -> int:
    return w24.check_zero_h_artifacts(corp, label)


# ======================================================================================
# PART 1.1: BANDED LAG>=3 (V0, V4, EX, DP, DE, DPE) & PART 1B P(E=E) IN CURRIER B
# ======================================================================================

def _eval_part1b_for_mask(
    corp: dict[str, list[list[list[str]]]],
    meta: dict[str, dict[str, str]],
    pm: dict[str, tuple[str, str, str]],
    vm: dict[str, dict[str, str]],
    wset: set[str],
    n_perm: int = 40,
    seed: int = SEED + 111,
) -> dict[str, float]:
    """
    Exact W12 DIFF_PARA_SAME_FOL cross-paragraph null for P(E_a==E_b) inside LAG>=3 (body_only):
    fixes e1 of each observed pair and draws e2' from a different paragraph of the same folio
    (fallback: same section different folio, else corpus), restricted to word set `wset`.
    """
    rng = random.Random(seed)
    lag3_pairs: list[tuple[str, int, str, str, str, bool, bool]] = []  # (fol, pid, sec, mc, e1, eq_e, eq_p)
    pool_fol: dict[tuple[str, str], list[tuple[int, str]]] = collections.defaultdict(list)
    pool_sec: dict[tuple[str, str], list[tuple[str, str]]] = collections.defaultdict(list)
    pool_corp: dict[str, list[str]] = collections.defaultdict(list)

    for fol in sorted(corp):
        sec = meta.get(fol, {}).get("section", "OTHER")
        for pid, p in enumerate(corp[fol]):
            if len(p) <= 1:
                continue
            body = p[1:]
            by_mc: dict[str, list[tuple[int, str, str]]] = collections.defaultdict(list)
            for li, ln in enumerate(body):
                for w in ln:
                    if w not in wset:
                        continue
                    pr, _, en = pm[w]
                    mc = vm["V4_CORE_ONLY"][w]
                    if not mc:
                        continue
                    by_mc[mc].append((li, pr, en))
                    pool_fol[(fol, mc)].append((pid, en))
                    pool_sec[(sec, mc)].append((fol, en))
                    pool_corp[mc].append(en)
            for mc, lst in by_mc.items():
                k = len(lst)
                for i in range(k):
                    li1, p1, e1 = lst[i]
                    for j in range(i + 1, k):
                        li2, p2, e2 = lst[j]
                        if li2 - li1 >= 3:
                            lag3_pairs.append((fol, pid, sec, mc, e1, e1 == e2, p1 == p2))

    n_all = len(lag3_pairs)
    if n_all == 0:
        return {"n": 0.0, "obs": float("nan"), "null": float("nan"), "d": float("nan"), "z": 0.0, "plo": 0.0}

    obs_all = 100.0 * sum(1 for x in lag3_pairs if x[5]) / n_all
    cands_b: list[list[str]] = []
    for fol, pid, sec, mc, _, _, _ in lag3_pairs:
        cb = [en for pid2, en in pool_fol[(fol, mc)] if pid2 != pid]
        if not cb:
            cb = [en for f2, en in pool_sec[(sec, mc)] if f2 != fol]
        if not cb:
            cb = pool_corp[mc]
        cands_b.append(cb)

    sf_all: list[float] = []
    for _ in range(n_perm):
        eq_a = 0
        for idx, (_, _, _, _, e1, _, _) in enumerate(lag3_pairs):
            cb = cands_b[idx]
            if cb and rng.choice(cb) == e1:
                eq_a += 1
        sf_all.append(100.0 * eq_a / n_all)

    mu = statistics.fmean(sf_all)
    sd = statistics.stdev(sf_all) if len(sf_all) > 1 else 1e-9
    d = obs_all - mu
    z = d / max(1e-9, sd)
    plo = sum(1 for x in sf_all if x <= obs_all)
    return {"n": float(n_all), "obs": obs_all, "null": mu, "d": d, "z": z, "plo": float(plo)}


def run_part1_1_banded_lag3(
    b_zl: dict[str, list[list[list[str]]]],
    meta_zl: dict[str, dict[str, str]],
    b_it: dict[str, list[list[list[str]]]],
    meta_it: dict[str, dict[str, str]],
    reglue_zl: dict[str, list[list[list[str]]]],
    n_perm: int = 30,
) -> None:
    print("\n  [1.1] Banded LAG>=3 (V0, V4, EX, DP, DE, DPE) & Part 1B P(E=E) [DIFF_PARA_SAME_FOL] in Currier B:")
    check_zero_h_artifacts(b_zl, "B_ZL")
    check_zero_h_artifacts(b_it, "B_IT")

    for t_idx, (label, corp, meta) in enumerate((("B_ZL", b_zl, meta_zl), ("B_IT", b_it, meta_it), ("REGLUE_ZL", reglue_zl, meta_zl))):
        pm, vm, ks = w9.build_pme_and_keep_sets(corp)
        mc_raw = collections.Counter(pm[w][1] for ps in corp.values() for p in ps for ln in p for w in ln)
        top30_m = {m for m, _ in mc_raw.most_common(30)}
        top30_ne = {m for m in top30_m if m}
        atoms_set = {a for m in mc_raw if m for a in w24.split_m_atoms(m)}
        chars_set = {ch for m in mc_raw for ch in m}
        v4_keep = ks["V4_CORE_ONLY"]

        def is_comp_m(m: str) -> bool:
            if len(m) < 3:
                return False
            f2, _, _, fb, _ = w24._decompose_m_flags(m, top30_ne, atoms_set, chars_set)
            return f2 or fb

        bands: tuple[tuple[str, set[str]], ...] = (
            ("B1_TOP30", {w for w in pm if pm[w][1] in top30_m}),
            ("B2..B3(10-99)", {w for w in pm if pm[w][1] not in top30_m and 10 <= mc_raw[pm[w][1]] <= 99}),
            ("B4..B5(2-9)", {w for w in pm if pm[w][1] not in top30_m and 2 <= mc_raw[pm[w][1]] <= 9}),
            ("V4_KEEP_ALL", {w for w in pm if vm["V4_CORE_ONLY"][w] in v4_keep}),
            ("V4K_LEN>=4", {w for w in pm if vm["V4_CORE_ONLY"][w] in v4_keep and len(pm[w][1]) >= 4}),
            ("V4K_L4_COMP", {w for w in pm if vm["V4_CORE_ONLY"][w] in v4_keep and len(pm[w][1]) >= 4 and is_comp_m(pm[w][1])}),
            ("V4K_L4_NONC", {w for w in pm if vm["V4_CORE_ONLY"][w] in v4_keep and len(pm[w][1]) >= 4 and not is_comp_m(pm[w][1])}),
        )

        # Pre-pack body_only folios with integer IDs for speed
        rng = random.Random(SEED + 100 + t_idx)
        fol_data: list[tuple[list[list[int]], list[str]]] = []
        for fol in sorted(corp):
            ps = [p[1:] for p in corp[fol] if len(p) > 1]
            ps = [p for p in ps if p]
            if len(ps) < 2:
                continue
            shapes = [[len(ln) for ln in p] for p in ps]
            flat = [w for p in ps for ln in p for w in ln]
            fol_data.append((shapes, flat))

        # Generate shared within-folio shuffles once per corpus (paired across all bands!)
        shuf_runs: list[list[tuple[list[list[int]], list[str]]]] = []
        for _ in range(n_perm):
            shuf_runs.append([(shapes, rng.sample(flat, len(flat))) for shapes, flat in fol_data])

        print(f"\n    --- {label} (body_only, {n_perm}x within-folio shuffles + {n_perm}x DIFF_PARA_SAME_FOL) ---")
        print(
            f"      {'Band':<14} {'N_v4':>5} | {'V0':>6} {'V4':>6} {'d(V4-0)':>8} | "
            f"{'EX':>5} {'DP':>5} {'DE':>5} {'DPE':>5} | {'P1B_obs':>7} {'P1B_nul':>7} {'d(pp)':>7} {'z':>6} {'p_lo':>6}"
        )
        print("      " + "-" * 108)

        for b_idx, (bnm, wset) in enumerate(bands):
            def meas(items: list[tuple[list[list[int]], list[str]]]) -> tuple[int, int, int, int, int, int]:
                v0 = v4 = ex = dp = de = dpe = 0
                for shapes, flat in items:
                    pos = 0
                    for l_lens in shapes:
                        g0: dict[str, list[int]] = {}
                        g4: dict[str, list[tuple[int, str, str, str]]] = {}
                        for li, L in enumerate(l_lens):
                            for _ in range(L):
                                w = flat[pos]
                                pos += 1
                                if w not in wset:
                                    continue
                                pr, _, en = pm[w]
                                mc = vm["V4_CORE_ONLY"][w]
                                g0.setdefault(w, []).append(li)
                                if mc:
                                    g4.setdefault(mc, []).append((li, w, pr, en))
                        for lst in g0.values():
                            k = len(lst)
                            for i in range(k):
                                for j in range(i + 1, k):
                                    if lst[j] - lst[i] >= 3:
                                        v0 += 1
                        for lst4 in g4.values():
                            k = len(lst4)
                            for i in range(k):
                                li1, w1, p1, e1 = lst4[i]
                                for j in range(i + 1, k):
                                    li2, w2, p2, e2 = lst4[j]
                                    if li2 - li1 >= 3:
                                        v4 += 1
                                        if w1 == w2:
                                            ex += 1
                                        elif p1 != p2 and e1 == e2:
                                            dp += 1
                                        elif p1 == p2 and e1 != e2:
                                            de += 1
                                        else:
                                            dpe += 1
                return v0, v4, ex, dp, de, dpe

            obs = meas(fol_data)
            ns = [[], [], [], [], [], []]
            for sh in shuf_runs:
                r = meas(sh)
                for k in range(6):
                    ns[k].append(r[k])
            rats = [obs[k] / max(1e-9, statistics.fmean(ns[k])) for k in range(6)]
            p1b = _eval_part1b_for_mask(corp, meta, pm, vm, wset, n_perm=n_perm, seed=SEED + 200 + t_idx * 20 + b_idx)
            p1b_s = (
                f"{p1b['obs']:6.1f}% {p1b['null']:6.1f}% {p1b['d']:+6.1f} {p1b['z']:+6.2f} {int(p1b['plo']):2d}/{n_perm:2d}"
                if p1b["n"] > 0
                else "   --      --     --     --    --  "
            )
            print(
                f"      {bnm:<14} {obs[1]:5d} | {rats[0]:5.3f}x {rats[1]:5.3f}x {rats[1]-rats[0]:+7.3f}x | "
                f"{rats[2]:5.2f} {rats[3]:5.2f} {rats[4]:5.2f} {rats[5]:5.2f} | {p1b_s}"
            )

    # Concrete LAG>=3 examples on clean anchors f66r & f85r1 (using B_ZL band definitions)
    pm_zl, vm_zl, ks_zl = w9.build_pme_and_keep_sets(b_zl)
    mc_zl = collections.Counter(pm_zl[w][1] for ps in b_zl.values() for p in ps for ln in p for w in ln)
    top30_m = {m for m, _ in mc_zl.most_common(30)}
    top30_ne = {m for m in top30_m if m}
    atoms_set = {a for m in mc_zl if m for a in w24.split_m_atoms(m)}
    chars_set = {ch for m in mc_zl for ch in m}
    v4_keep_zl = ks_zl["V4_CORE_ONLY"]

    print("\n    --- Clean Anchors f66r & f85r1: Concrete Non-B1 (B2..B5 / V4_KEEP) LAG>=3 Pairs ---")
    for pg in ("f66r", "f85r1"):
        cl_lines = harness.load_clean(pg, min_words=3)
        by_mc: dict[str, list[tuple[int, int, str, str, str, str]]] = collections.defaultdict(list)
        for li, cl in enumerate(cl_lines):
            ws = [w for raw_w in cl.words for w in raw_w.split(",") if w]
            for w in ws:
                pr, m, en = cached_pme(w)
                mc = re.sub(r"e+", "e", m)
                if not mc or m in top30_m:
                    continue
                by_mc[mc].append((li, cl.locus, w, pr, m, en))
        exs: list[str] = []
        counts_q: collections.Counter[str] = collections.Counter()
        for mc, lst in sorted(by_mc.items()):
            for i in range(len(lst)):
                li1, loc1, w1, p1, m1, e1 = lst[i]
                for j in range(i + 1, len(lst)):
                    li2, loc2, w2, p2, m2, e2 = lst[j]
                    if li2 - li1 < 3:
                        continue
                    q = "EX" if w1 == w2 else ("DP" if (p1 != p2 and e1 == e2) else ("DE" if (p1 == p2 and e1 != e2) else "DPE"))
                    cnt_g = mc_zl.get(m1, 0)
                    bnd = "B2..B3" if 10 <= cnt_g <= 99 else ("B4..B5" if 2 <= cnt_g <= 9 else "HAP/NEW")
                    f2, _, _, fb, ex_dec = w24._decompose_m_flags(m1, top30_ne, atoms_set, chars_set) if len(m1) >= 3 else (False, False, False, False, "")
                    comp_s = f"COMP({ex_dec})" if (f2 or fb) else "NONC"
                    counts_q[q] += 1
                    if len(exs) < 10:
                        exs.append(f"{loc1}:{w1} <-> {loc2}:{w2} [mc={mc}, {q}, {bnd}, {comp_s}]")
        tot_q = sum(counts_q.values())
        print(f"      {pg:<5}: non-B1 LAG>=3 pairs={tot_q} | EX={counts_q['EX']} DP={counts_q['DP']} DE={counts_q['DE']} DPE={counts_q['DPE']} | P(E=E)={100*(counts_q['EX']+counts_q['DP'])/max(1,tot_q):.1f}%")
        for ex in exs[:6]:
            print(f"        {ex}")


# ======================================================================================
# PART 1.2: 3-SECTION 14th-15th C. ITALIAN CORPUS ITAMED_3SEC (~23k TOK, NAT_PARA)
# ======================================================================================

def _load_italian_nat_paras(filename: str, min_w: int = 10, max_w: int = 120, split_chunk: int = 70) -> list[list[str]]:
    txt = (PERIOD_DIR / filename).read_text(encoding="utf-8", errors="replace")
    out: list[list[str]] = []
    for pg in re.split(r"\n\s*\n", txt):
        ws = w17.normalize_historical_words(pg)
        if len(ws) < min_w:
            continue
        if len(ws) <= max_w:
            out.append(ws)
        else:
            for k in range(0, len(ws), split_chunk):
                ch = ws[k : k + split_chunk]
                if len(ch) >= min_w:
                    out.append(ch)
    return out


def build_itamed_3sec_corpus(
    b_zl: dict[str, list[list[list[str]]]],
    meta_zl: dict[str, dict[str, str]],
) -> tuple[dict[str, list[list[list[str]]]], dict[str, dict[str, str]]]:
    """
    Constructs a balanced ~23k-word 3-section authentic 14th-15th c. Italian corpus (ITAMED_3SEC)
    from 3 disjoint historical Italian treatises in data/period/ with NAT_PARA paragraphs mapped
    onto Currier B's exact 83-folio / bifolio / section geometry:
      - BALNEO (20 fols, 95 paras, ~7.0k tok): Aldobrandino da Siena, Libro della cura delle malattie
      - HERBAL_B + PHARMA_COSMO + OTHER (40 fols, 105 paras, ~7.2k tok): Pier de' Crescenzi, Libro sesto (orti & erbe)
      - STARS (23 fols, 285 paras, ~8.8k tok): Il libro dei colori, segreti del secolo XV (Bologna ms.)
    """
    p_aldo = _load_italian_nat_paras("italianmed_aldobrandino_libro_cura_malattie.txt", min_w=12, max_w=135, split_chunk=80)
    p_cresc = _load_italian_nat_paras("italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento.txt", min_w=12, max_w=125, split_chunk=75)
    p_color = _load_italian_nat_paras("italianmed_libro_dei_colori_sec15.txt", min_w=10, max_w=58, split_chunk=36)

    pool_map = {"BALNEO": "BAL", "HERBAL_B": "HRB", "PHARMA_COSMO": "HRB", "OTHER": "HRB", "STARS": "STR"}
    pools = {"BAL": p_aldo, "HRB": p_cresc, "STR": p_color}
    pos = {"BAL": 0, "HRB": 0, "STR": 0}
    fols_ord = sorted(b_zl.keys(), key=lambda f: (meta_zl[f]["section"], meta_zl[f]["bifolio"], meta_zl[f]["leaf"], f))

    corp: dict[str, list[list[list[str]]]] = {}
    for f in fols_ord:
        pk = pool_map[meta_zl[f]["section"]]
        pl = pools[pk]
        f_ps: list[list[list[str]]] = []
        for p in b_zl[f]:
            tlen = sum(len(ln) for ln in p)
            if pos[pk] >= len(pl):
                pos[pk] = 0
            pw = pl[pos[pk]]
            pos[pk] += 1
            # Keep natural paragraph structure while keeping total ~23k balanced (~6.8k / ~7.2k / ~9.0k)
            cap = 100 if pk != "STR" else 39
            if len(pw) > cap and len(pw) > int(tlen * 1.15):
                pw = pw[: max(min(tlen, cap + 16), cap)]
            avg_l = max(5, round(tlen / max(1, len(p))))
            lns = [pw[k : k + avg_l] for k in range(0, len(pw), avg_l)]
            f_ps.append(lns)
        corp[f] = f_ps
    return corp, meta_zl


# ======================================================================================
# DETERMINISTIC ITALIAN & LATIN MORPHOLOGICAL LEMMA GROUPERS (100% LOSSLESS KEYING)
# ======================================================================================

_ITA_FUNC_GROUPS: dict[str, str] = {}
for _gk, _ws in (
    ("_PREP_DI", ("di", "de", "del", "della", "dello", "delle", "degli", "dell", "d", "dei", "degl")),
    ("_PREP_A", ("a", "ad", "al", "alla", "allo", "alle", "agli", "all", "ai")),
    ("_PREP_IN", ("in", "nel", "nella", "nello", "nelle", "negli", "nell", "ne", "nei", "en")),
    ("_PREP_CON", ("con", "cum", "col", "colla", "collo", "colle", "cogli", "co", "coi")),
    ("_PREP_DA", ("da", "dal", "dalla", "dallo", "dalle", "dagli", "dall")),
    ("_PREP_PER", ("per", "pro", "pel", "pello", "pella")),
    ("_CONJ_ET", ("e", "et", "ed", "o", "ovvero", "od", "ma", "che", "chi", "se", "si")),
    ("_ART_DEF", ("il", "lo", "la", "li", "le", "el", "l", "gli", "i")),
    ("_ART_IND", ("un", "uno", "una", "alcun", "alcuno", "alcuna", "alcuni", "alcune")),
    ("_NEG", ("non", "no", "ne", "niuno", "niuna", "nessuno", "nessuna", "nulla")),
    ("_DEM_QU", ("questo", "questa", "questi", "queste", "quello", "quella", "quelli", "quelle", "quel", "cio", "cotal", "cotale")),
    ("_V_ESSERE", ("essere", "e", "sono", "son", "sia", "siano", "sieno", "stato", "stata", "stati", "state", "era", "erano", "fia", "fiano", "fu", "furono", "saranno", "sara")),
    ("_V_AVERE", ("avere", "ha", "hanno", "abbia", "abbiano", "avuto", "avuta", "avea", "aveva", "hai", "avrai", "habbia", "habbi", "havere")),
    ("_V_FARE", ("fare", "fa", "fai", "fanno", "fatto", "fatta", "fatti", "fatte", "faccia", "facciano", "farai", "fara", "far", "faci", "facendo")),
    ("_V_METTERE", ("mettere", "metti", "mette", "mettono", "messo", "messa", "messi", "messe", "metta", "metterai", "metter", "poni", "pone", "posto", "posta")),
    ("_V_PREND", ("prendere", "prendi", "prende", "preso", "presa", "togli", "tolli", "tolto", "piglia", "pigli", "pigliare", "torre", "tuoi")),
    ("_V_DARE", ("dare", "da", "dai", "danno", "dato", "data", "dati", "date", "dia", "darai")),
    ("_V_POTERE", ("potere", "puo", "puote", "possono", "possa", "possano", "potrai", "puoi", "potuto")),
    ("_V_VOLERE", ("volere", "vuole", "vuoi", "voglia", "vogliano", "voluto", "vorrai", "vuol")),
    ("_V_BOLL", ("bollire", "bolla", "bolle", "bollito", "bollita", "bollire", "bolli", "bullire", "bulla", "bollando")),
    ("_ADV_BEN", ("bene", "ben", "buono", "buona", "buoni", "buone", "buon", "meglio", "migliore", "miglior")),
    ("_ADV_MOLT", ("molto", "molta", "molti", "molte", "piu", "poco", "poca", "pochi", "poche", "tanto", "tanta", "tanti", "tante", "tutto", "tutta", "tutti", "tutte", "quanto", "quanta", "quanti", "quante")),
    ("_ADV_POI", ("poi", "poscia", "dopo", "appresso", "ancora", "anco", "cosi", "come", "quando", "dove", "ove", "onde", "pero", "percio", "accioche", "impercio")),
    ("_ADJ_CALD", ("caldo", "calda", "caldi", "calde", "calore", "caldo", "freddo", "fredda", "freddi", "fredde", "freddura")),
    ("_ADJ_SECC", ("secco", "secca", "secchi", "secche", "umido", "umida", "umidi", "umide", "humido", "humida")),
):
    for _w in _ws:
        _ITA_FUNC_GROUPS.setdefault(_w, _gk)

_ITA_SUFS = (
    "amenti", "imento", "azione", "izione", "issime", "issimi", "issima", "issimo",
    "eranno", "irebbero", "erebbero", "assero", "essero", "issero",
    "avano", "evano", "ivano", "arono", "erono", "irono", "anno", "endo", "ando",
    "iamo", "iate", "ate", "ete", "ite", "ava", "eva", "iva", "ato", "eto", "ito",
    "ata", "eta", "ita", "ati", "eti", "iti", "oso", "osa", "osi", "ose",
    "ale", "ali", "ile", "ili", "ore", "ori", "ura", "ure", "ina", "ine", "ino", "ini",
    "one", "oni", "ello", "ella", "elli", "elle", "etto", "etta", "etti", "ette",
    "are", "ere", "ire", "arsi", "ersi", "irsi", "mente", "zione", "aggio",
    "gli", "che", "chi", "ghe", "ghi", "no", "ne", "ni", "na",
    "a", "e", "i", "o", "u", "s",
)


@functools.lru_cache(maxsize=65536)
def italian_lemma_key(w: str) -> str:
    if w in _ITA_FUNC_GROUPS:
        return _ITA_FUNC_GROUPS[w]
    if len(w) <= 3:
        return w
    for sf in _ITA_SUFS:
        if w.endswith(sf) and len(w) - len(sf) >= 3:
            return w[: -len(sf)]
    return w


_LAT_FUNC_GROUPS: dict[str, str] = {}
for _gk, _ws in (
    ("_L_ET", ("et", "ac", "atque", "vel", "aut", "sed", "nam", "enim", "autem", "vero", "ergo", "igitur")),
    ("_L_IN", ("in", "ad", "de", "ex", "e", "ab", "a", "per", "cum", "pro", "sub", "super", "inter", "contra", "post", "ante", "sine")),
    ("_L_EST", ("est", "sunt", "sit", "sint", "esse", "erat", "erant", "fuit", "fuerit", "erit", "erunt", "esset")),
    ("_L_QUI", ("qui", "quae", "que", "quod", "quam", "quem", "quibus", "quorum", "quarum", "cui", "cuius", "quo", "qua", "quas", "quos")),
    ("_L_HIC", ("hic", "haec", "hec", "hoc", "huius", "huic", "hunc", "hanc", "his", "hos", "has", "horum")),
    ("_L_ILLE", ("ille", "illa", "illud", "illius", "illi", "illum", "illam", "illos", "illas", "illis", "ipse", "ipsa", "ipsum", "idem", "eadem")),
    ("_L_NON", ("non", "nec", "neque", "ne", "nihil", "nullus", "nulla", "nullum")),
    ("_L_SI", ("si", "ut", "uti", "cum", "quod", "quia", "quoniam", "dum", "donec", "nisi", "quam", "tamen", "etiam", "velut", "sicut")),
    ("_L_HAB", ("habet", "habent", "habere", "habeat", "habens", "habuit", "habebit", "habita")),
    ("_L_FAC", ("facit", "faciunt", "facere", "faciat", "factum", "facta", "factus", "fiat", "fiunt", "fieri", "fit")),
    ("_L_POT", ("potest", "possunt", "posse", "possit", "poterit", "debet", "debent", "debeat", "oportet")),
    ("_L_VAL", ("valet", "valent", "valere", "prodest", "prosunt", "curat", "sanat", "iuvat", "juvat")),
):
    for _w in _ws:
        _LAT_FUNC_GROUPS.setdefault(_w, _gk)


@functools.lru_cache(maxsize=65536)
def latin_lemma_key(w: str) -> str:
    if w in _LAT_FUNC_GROUPS:
        return _LAT_FUNC_GROUPS[w]
    st, _ = w20.split_latin_morph_lossless(w)
    return st if len(st) >= 3 else w


def run_part1_2_itamed_3sec_summary(
    b_zl: dict[str, list[list[list[str]]]],
    meta_zl: dict[str, dict[str, str]],
    b_it: dict[str, list[list[list[str]]]],
    meta_it: dict[str, dict[str, str]],
    lat_prose: dict[str, list[list[list[str]]]],
    it3_corp: dict[str, list[list[list[str]]]],
    it3_meta: dict[str, dict[str, str]],
) -> None:
    print("\n  [1.2] 3-Section 14th-15th c. Italian Corpus ITAMED_3SEC (~23k tok, NAT_PARA) vs LAT_3TR & Currier B:")
    sec_tok: collections.Counter[str] = collections.Counter()
    sec_par: collections.Counter[str] = collections.Counter()
    for f, ps in it3_corp.items():
        s = it3_meta[f]["section"]
        sec_tok[s] += sum(len(ln) for p in ps for ln in p)
        sec_par[s] += len(ps)
    n_bal = sec_tok["BALNEO"]
    n_hrb = sec_tok["HERBAL_B"] + sec_tok["PHARMA_COSMO"] + sec_tok["OTHER"]
    n_str = sec_tok["STARS"]
    print(
        f"    ITAMED_3SEC section balance (83 B-folios, NAT_PARA): "
        f"BALNEO(Aldobrandino)={n_bal} tok ({sec_par['BALNEO']}p) | "
        f"HERBAL+PHARMA(Crescenzi)={n_hrb} tok ({sec_par['HERBAL_B']+sec_par['PHARMA_COSMO']+sec_par['OTHER']}p) | "
        f"STARS(Colori)={n_str} tok ({sec_par['STARS']}p) | TOTAL={n_bal+n_hrb+n_str}"
    )

    def id_w(w: str) -> str:
        return w

    def b_m(w: str) -> str:
        return cached_pme(w)[1]

    specs = (
        ("B_ZL", b_zl, meta_zl, b_m),
        ("B_IT", b_it, meta_it, b_m),
        ("LAT_3TR (lem)", lat_prose, meta_zl, latin_lemma_key),
        ("ITAMED_3SEC (suf2)", it3_corp, it3_meta, lambda w: w20.split_suf2_generic(w)[0]),
        ("ITAMED_3SEC (lem)", it3_corp, it3_meta, italian_lemma_key),
    )
    print(
        f"    {'Corpus':<20} {'N_tok':>5} {'TypW':>5} {'TypM':>5} {'Top30M%':>7} {'HapW%':>5} {'HapM%':>5} | "
        f"{'PB_W(WF/WS)':>13} {'PB_M(WF/WS)':>13}"
    )
    print("    " + "-" * 96)
    for idx, (nm, corp, meta, mfn) in enumerate(specs):
        rw = w24.quick_banded_pb_summary(corp, meta, id_w, n_null=30, seed=SEED + 310 + idx)
        rm = w24.quick_banded_pb_summary(corp, meta, mfn, n_null=30, seed=SEED + 350 + idx)
        print(
            f"    {nm:<20} {int(rw['n_tok']):5d} {int(rw['n_typ']):5d} {int(rm['n_typ']):5d} "
            f"{rm['top30_pct']:6.2f}% {rw['hap_pct']:5.1f} {rm['hap_pct']:5.1f} | "
            f"{rw['pb_wf']:5.2f}x/{rw['pb_ws']:5.2f}x {rm['pb_wf']:5.2f}x/{rm['pb_ws']:5.2f}x"
        )

    # 6-level spatial ladder S1..S6 on raw ITAMED_3SEC (italian_lemma_key) & raw LAT_3TR (latin_lemma_key)
    for nm, corp, meta, mfn in (
        ("ITAMED_3SEC_RAW (lem)", it3_corp, it3_meta, italian_lemma_key),
        ("LAT_3TR_RAW (lem)", lat_prose, meta_zl, latin_lemma_key),
    ):
        all_w = {w for ps in corp.values() for p in ps for ln in p for w in ln}
        pm_r = {w: ("", mfn(w), w[len(mfn(w)):] if w.startswith(mfn(w)) else w[-2:]) for w in all_w}
        vm_r = {"V0_EXACT": {w: w for w in all_w}, "V4_CORE_ONLY": {w: mfn(w) for w in all_w}}
        c0 = collections.Counter(w for ps in corp.values() for p in ps for ln in p for w in ln)
        c4 = collections.Counter(mfn(w) for ps in corp.values() for p in ps for ln in p for w in ln)
        t30_0 = {k for k, _ in c0.most_common(30)}
        t30_4 = {k for k, _ in c4.most_common(30)}
        ks_r = {
            "V0_EXACT": {k for k, v in c0.items() if k not in t30_0 and v >= 2},
            "V4_CORE_ONLY": {k for k, v in c4.items() if k not in t30_4 and v >= 2},
        }
        w9.print_spatial_ladder(nm, w9.compute_spatial_scale_ladder(corp, meta, pm_r, vm_r, ks_r, True))


# ======================================================================================
# PART 2: 3 STRICTLY 100% LOSSLESS (200/200 RT, ZERO SAT) CORE-160 LEMMA-GROUPED WHEELS
# ======================================================================================

# Paradigm A (for Enc1 & Enc2): w24.PARADIGM_18_SLOTS (5 2-allograph pairs + 13 singletons = 18 slots).
# Paradigm B (for Enc3 CORE160_SEAM_ALLO_E): 11 disjoint 2-allograph pairs + 1 singleton = 12 slots,
# partitioning ALL 23 ENDS_23 per C0..C3 bank! Every slot 0..10 (all core & tail words!) has TWO
# statelessly reversible allographs (e_0, e_1) chosen locally by E_{t-1} seam + smooth bifolio drift.
PARADIGM_12_ALLO2_SLOTS: dict[int, tuple[tuple[str, ...], ...]] = {
    0: (
        ("ain", "aiin"), ("air", "ar"), ("ol", "al"), ("edy", "or"), ("ey", "eey"),
        ("y", "dy"), ("in", "iin"), ("am", "om"), ("eedy", "ody"), ("s", "r"), ("l", "m"), ("",),
    ),
    1: (
        ("edy", "eedy"), ("ey", "eey"), ("dy", "y"), ("ain", "aiin"), ("air", "ar"),
        ("ol", "al"), ("or", "ody"), ("in", "iin"), ("am", "om"), ("s", "r"), ("l", "m"), ("",),
    ),
    2: (
        ("y", "ody"), ("or", "ar"), ("in", "iin"), ("edy", "eedy"), ("ain", "aiin"),
        ("ey", "eey"), ("ol", "al"), ("dy", "air"), ("am", "om"), ("s", "r"), ("l", "m"), ("",),
    ),
    3: (
        ("ol", "al"), ("s", "r"), ("om", "am"), ("edy", "ey"), ("ain", "aiin"),
        ("eedy", "eey"), ("dy", "y"), ("ar", "air"), ("or", "ody"), ("in", "iin"), ("l", "m"), ("",),
    ),
}

REV_ALLO2_E_MAP: dict[int, dict[str, int]] = {}
for _c, _slots in PARADIGM_12_ALLO2_SLOTS.items():
    assert len(_slots) == 12
    _rev: dict[str, int] = {}
    for _si, _grp in enumerate(_slots):
        for _e in _grp:
            assert _e not in _rev, f"Duplicate ending {_e} in ALLO2 C{_c}"
            _rev[_e] = _si
    assert set(_rev.keys()) == set(ENDS_23), f"ALLO2 C{_c} does not partition ENDS_23!"
    REV_ALLO2_E_MAP[_c] = _rev

# Local seam polarity of previous word's ending E_{t-1} (used ONLY by Enc3 writer; reader is 100% stateless!)
# Pole +1 vs Pole -1 splits Currier B endings roughly 50/50 by phonotactic family (vowel/y-final vs consonant/n-final).
SEAM_POLE_POS = frozenset({"edy", "eedy", "ey", "eey", "y", "dy", "ody", "ol", "or", "in"})
SEAM_POLE_NEG = frozenset({"aiin", "ain", "ar", "air", "al", "", "iin", "am", "om", "s", "r", "l", "m"})


def _is_safe_m_ext(m: str) -> bool:
    """
    CANON_A-safe stem validator extending W24 to include authentic `sh`-initial Bench stems
    (e.g. `sh`, `shch`, `shech`) while keeping 0 sh-split artifacts and 0 CLITIC collisions.
    """
    if not m or m in CLITIC_SET or w24._BENCH_STATE_RE.search(m):
        return False
    if m[0] in ("q", "o", "y", "d", "l", "r") or m[-1] in "eodai":
        return False
    if m[0] == "s" and not m.startswith("sh"):
        return False
    if w19.TAIL_TO_C_BANK.get(w18.m_tail_canon(m), -1) < 0:
        return False
    for en in ("", "edy", "aiin", "y", "ol", "ar", "s", "m", "r", "l"):
        w0 = m + en
        if w0 in CLITIC_SET or cached_pme(w0) != ("", m, en):
            return False
    for pr in ("qo", "o", "d", "l", "r", "y"):
        tok = pr + m + "edy"
        if tok in CLITIC_SET or cached_pme(tok) != (pr, m, "edy"):
            return False
    return True


def build_core160_and_compound_m_banks(
    b_by_fol: dict[str, list[list[list[str]]]],
    n_b1: int = 29,
    n_b23: int = 131,
    need_tail_by_c: dict[int, int] | None = None,
) -> tuple[list[str], list[str], dict[int, list[str]]]:
    """
    Selects `n_b1` (29) super-frequent safe B cores (balanced across real w14 B/G/O classes,
    including `ch` and `sh`) + `n_b23` (131) medium safe B cores = 160 core M stems, plus
    disjoint compositional M_a + M_b long-tail stems per C0..C3 bank.
    """
    mc = collections.Counter(
        cached_pme(w)[1] for ps in b_by_fol.values() for p in ps for ln in p for w in ln
    )
    safe_all = [m for m, _ in mc.most_common() if _is_safe_m_ext(m)]
    assert len(safe_all) >= n_b1 + n_b23

    by_bgo: dict[str, list[str]] = {"B": [], "G": [], "O": []}
    for m in safe_all:
        by_bgo[w14.bg_class_broad(m + "edy")].append(m)

    # Interleave B/G/O across the 29 B1 cores (~10 B, ~13 G, ~6 O) so top lemmas span real B/G/O ratios
    b1_ms: list[str] = []
    used: set[str] = set()
    pattern = ("G", "B", "G", "B", "O", "G", "B", "G", "O")
    quotas = {"G": 13, "B": 10, "O": 6}
    taken = {"G": 0, "B": 0, "O": 0}
    ptrs = {"G": 0, "B": 0, "O": 0}
    pi = 0
    while len(b1_ms) < n_b1:
        cls = pattern[pi % len(pattern)]
        pi += 1
        if taken[cls] >= quotas[cls]:
            # pick any class still below quota
            rem = [k for k in ("G", "B", "O") if taken[k] < quotas[k]]
            if not rem:
                break
            cls = rem[0]
        while ptrs[cls] < len(by_bgo[cls]) and by_bgo[cls][ptrs[cls]] in used:
            ptrs[cls] += 1
        if ptrs[cls] >= len(by_bgo[cls]):
            quotas[cls] = taken[cls]
            continue
        m = by_bgo[cls][ptrs[cls]]
        ptrs[cls] += 1
        b1_ms.append(m)
        used.add(m)
        taken[cls] += 1
    assert len(b1_ms) == n_b1

    # B2..B3 (131 cores): balanced real B2..B3 stems (remaining ~21 B + ~70 G + ~40 O)
    b23_ms: list[str] = []
    q23 = {"B": min(21, len(by_bgo["B"]) - taken["B"]), "G": 70, "O": 40}
    t23 = {"B": 0, "G": 0, "O": 0}
    pi = 0
    while len(b23_ms) < n_b23:
        cls = pattern[pi % len(pattern)]
        pi += 1
        if t23[cls] >= q23[cls]:
            rem = [k for k in ("G", "B", "O") if t23[k] < q23[k]]
            if not rem:
                break
            cls = rem[0]
        while ptrs[cls] < len(by_bgo[cls]) and by_bgo[cls][ptrs[cls]] in used:
            ptrs[cls] += 1
        if ptrs[cls] >= len(by_bgo[cls]):
            q23[cls] = t23[cls]
            continue
        m = by_bgo[cls][ptrs[cls]]
        ptrs[cls] += 1
        b23_ms.append(m)
        used.add(m)
        t23[cls] += 1
    for m in safe_all:
        if len(b23_ms) >= n_b23:
            break
        if m not in used:
            b23_ms.append(m)
            used.add(m)
    assert len(b23_ms) == n_b23

    # Compositional long-tail M = M_a + M_b (disjoint from all 160 cores!)
    need = need_tail_by_c or {0: 1500, 1: 1500, 2: 1500, 3: 1500}
    tail_by_c: dict[int, list[str]] = {0: [], 1: [], 2: [], 3: []}
    left_blocks = [m for m in b1_ms if len(m) <= 3] + [
        "ek", "et", "ech", "esh", "ep", "ef", "ak", "at", "ach", "ash",
        "eek", "eet", "eech", "eesh", "eok", "eot", "eoch", "eosh",
    ]
    left_blocks = list(dict.fromkeys(left_blocks))
    right_blocks_by_c: dict[int, list[str]] = {
        0: ["k", "t", "ek", "et", "eek", "eet", "ok", "ot", "ak", "at", "ckh", "cth"],
        1: ["ch", "sh", "ech", "esh", "eech", "eesh", "och", "osh", "ach", "ash"],
        2: ["el", "er", "en", "eel", "eer", "een", "ol", "or", "on", "al", "ar", "an", "eil", "eir"],
        3: ["p", "f", "ep", "ef", "eep", "eef", "op", "of", "ap", "af", "cph", "cfh"],
    }
    for c in range(4):
        rbs = right_blocks_by_c[c]
        for a in left_blocks:
            if len(tail_by_c[c]) >= need[c]:
                break
            for b in rbs:
                if len(tail_by_c[c]) >= need[c]:
                    break
                cand = a + b
                if cand in used:
                    continue
                if w19.TAIL_TO_C_BANK.get(w18.m_tail_canon(cand), -1) != c:
                    continue
                if w24._is_fully_safe_core_m(cand):
                    used.add(cand)
                    tail_by_c[c].append(cand)
        if len(tail_by_c[c]) < need[c]:
            mids = ("e", "o", "a", "k", "t", "ch", "sh", "l", "r", "eo", "ee")
            for a in left_blocks:
                if len(tail_by_c[c]) >= need[c]:
                    break
                for md in mids:
                    if len(tail_by_c[c]) >= need[c]:
                        break
                    for b in rbs:
                        if len(tail_by_c[c]) >= need[c]:
                            break
                        cand = a + md + b
                        if cand in used:
                            continue
                        if w19.TAIL_TO_C_BANK.get(w18.m_tail_canon(cand), -1) != c:
                            continue
                        if _is_safe_m_ext(cand):
                            used.add(cand)
                            tail_by_c[c].append(cand)
        assert len(tail_by_c[c]) >= need[c], f"Tail bank C{c} short: {len(tail_by_c[c])} < {need[c]}"
    return b1_ms, b23_ms, tail_by_c


class Core160LemmaGroupedWheel:
    """
    100% LOSSLESS (200/200 EXACT RT, ZERO SAT, ZERO P-load, stateless w-free read()) core-160 wheel:
      - Layer 1 (B1, 29 cores): top frequent lemmas packed WHOLE-LEMMA into 29 B1 cores (<= 11 forms/core,
        so top-30 M carry ~60-70% tokens while keeping every lemma intact under ONE M and N_eff ~ 3.5-6).
      - Layer 2 (B2..B3, 131 cores): next 131 content lemmas mapped strictly 1 LEMMA = 1 CORE M
        (all inflected forms of a content lemma share ONE M and C0..C3 paradigm E!).
      - Layer 3 (B4..B5 + Hapax): all remaining rare lemmas mapped 1 LEMMA = 1 compositional M_a + M_b.
      - Modes:
          * seam_allo_e=False (Enc1 & Enc2): standard PARADIGM_18_SLOTS (~35% bifolio-smooth E-drift on slots 0..4).
          * seam_allo_e=True  (Enc3): PARADIGM_12_ALLO2_SLOTS (every slot 0..10 has TWO statelessly reversible
            allographs (e_0, e_1) chosen locally by E_{t-1} seam phonotactics + mild bifolio-smooth slope).
      - Calibrated seam (alpha_seam=1.15, temp=1.08) targeting Currier B EP ~ 220-290 & dH_w7(bg) <= 0.
    """

    def __init__(
        self,
        name: str,
        b_by_fol: dict[str, list[list[list[str]]]],
        base_lab: w15.W15PosSplitZeroHomLab,
        source_corp: dict[str, list[list[list[str]]]],
        w_para_map: dict[tuple[str, int], float],
        lemma_fn,
        seam_allo_e: bool = False,
        alpha_seam: float = 1.55,
        seam_temp: float = 0.88,
        lam_bif_allo: float = 0.44,
        lam_seam_allo: float = 0.28,
        n_b1: int = 29,
        n_b23: int = 131,
        b1_max_forms: int = 11,
    ) -> None:
        self.name = name
        self.base = base_lab
        self.source_corp = source_corp
        self.w_para_map = w_para_map
        self.lemma_fn = lemma_fn
        self.seam_allo_e = seam_allo_e
        self.alpha_seam = alpha_seam
        self.seam_temp = seam_temp
        self.lam_bif_allo = lam_bif_allo
        self.lam_seam_allo = lam_seam_allo
        self.max_slots = 11 if seam_allo_e else 11  # Shared 11-slot cap ensures identical core-160 M map between Enc1 & Enc3!
        self.default_m_cls = {
            "B": base_lab.bench_cores[0],
            "G": base_lab.gallows_cores[0],
            "O": base_lab.other_cores[0],
        }

        all_words = [w for ps in source_corp.values() for p in ps for ln in p for w in ln]
        wc = collections.Counter(all_words)

        # Group ALL corpus words by morphological lemma (split >11-form mega-lemmas into <=11 chunks)
        by_lem: dict[str, list[tuple[str, int]]] = collections.defaultdict(list)
        for w, cnt in wc.items():
            by_lem[lemma_fn(w)].append((w, cnt))

        lem_blocks: list[tuple[int, str, list[str]]] = []
        for lem in sorted(by_lem.keys()):
            ws_s = [w for w, _ in sorted(by_lem[lem], key=lambda kv: (-kv[1], kv[0]))]
            for bi in range(0, len(ws_s), self.max_slots):
                grp = ws_s[bi : bi + self.max_slots]
                lem_blocks.append((sum(wc[w] for w in grp), lem, grp))
        lem_blocks.sort(key=lambda x: (-x[0], x[1]))

        # Partition lemma blocks into:
        #   - B1 (29 bins, packing top whole-lemma blocks greedily up to b1_max_forms (11) forms/core,
        #     targeting ~68-71% token share in B1 while keeping every lemma intact under ONE M!)
        #   - B2..B3 (exact next 131 content lemma blocks: strictly 1 lemma = 1 core M!)
        #   - Tail (all remaining rare lemmas -> 1 lemma = 1 compositional M_a + M_b)
        b1_bins: list[list[str]] = [[] for _ in range(n_b1)]
        b1_toks = [0] * n_b1
        b1_used_idx: set[int] = set()
        for idx, (ftot, lem, grp) in enumerate(lem_blocks):
            best_bi = -1
            best_load = 10**12
            for bi in range(n_b1):
                if len(b1_bins[bi]) + len(grp) <= b1_max_forms and b1_toks[bi] < best_load:
                    best_load = b1_toks[bi]
                    best_bi = bi
            if best_bi < 0:
                continue
            b1_bins[best_bi].extend(grp)
            b1_toks[best_bi] += ftot
            b1_used_idx.add(idx)
            if sum(b1_toks) >= int(0.68 * len(all_words)) and min(len(b) for b in b1_bins) >= 4:
                break
            if all(len(b) >= b1_max_forms - 1 for b in b1_bins):
                break

        for bi in range(n_b1):
            b1_bins[bi].sort(key=lambda w: (-wc[w], w))

        rem_blocks = [blk for idx, blk in enumerate(lem_blocks) if idx not in b1_used_idx]
        b23_blocks = rem_blocks[:n_b23]
        tail_blocks = rem_blocks[n_b23:]

        # Assign tail blocks to C0..C3 banks matching B/G/O class
        rare_by_c: dict[int, list[list[str]]] = {0: [], 1: [], 2: [], 3: []}
        for idx, (_, lem, grp) in enumerate(tail_blocks):
            bgo = w15.lat_class_matched(lem)
            if bgo == "B":
                c = 1
            elif bgo == "O":
                c = 2 if (idx % 3 != 0) else 3
            else:
                c = 0 if (idx % 4 != 0) else 3
            rare_by_c[c].append(grp)

        need_c = {c: len(rare_by_c[c]) for c in range(4)}
        b1_ms, b23_ms, tail_by_c = build_core160_and_compound_m_banks(
            b_by_fol, n_b1=n_b1, n_b23=n_b23, need_tail_by_c=need_c
        )

        self.w2me_slot: dict[str, tuple[str, int, int, str]] = {}
        self.me_slot2w: dict[tuple[str, int], str] = {}

        # Bind B1 (29 cores) using true w14.bg_class_broad(m + "edy") for B/G/O pairing
        for m, grp in zip(b1_ms, b1_bins):
            c = w19.TAIL_TO_C_BANK[w18.m_tail_canon(m)]
            bgo = w14.bg_class_broad(m + "edy")
            for si, w in enumerate(grp):
                self.w2me_slot[w] = (m, c, si, bgo)
                self.me_slot2w[(m, si)] = w

        # Bind B2..B3 (131 pure 1-lemma-per-M cores)
        for m, (_, _, grp) in zip(b23_ms, b23_blocks):
            c = w19.TAIL_TO_C_BANK[w18.m_tail_canon(m)]
            bgo = w14.bg_class_broad(m + "edy")
            for si, w in enumerate(grp):
                self.w2me_slot[w] = (m, c, si, bgo)
                self.me_slot2w[(m, si)] = w

        # Bind compositional tail (M_a + M_b)
        for c in range(4):
            for grp, m_comp in zip(rare_by_c[c], tail_by_c[c]):
                bgo = w14.bg_class_broad(m_comp + "edy")
                for si, w in enumerate(grp):
                    self.w2me_slot[w] = (m_comp, c, si, bgo)
                    self.me_slot2w[(m_comp, si)] = w

        assert len(self.w2me_slot) == len(wc), f"{name}: missing words ({len(self.w2me_slot)} != {len(wc)})"
        assert len(self.me_slot2w) == len(wc), f"{name}: collision in lossless map"
        self.all_words = all_words
        self.n_b1_words = sum(len(b) for b in b1_bins)
        self.n_b23_words = sum(len(x[2]) for x in b23_blocks)
        self.n_rare_m = sum(len(rare_by_c[c]) for c in range(4))

    def _emit_ending(self, c: int, slot_id: int, w_para: float, prev_e: str | None, rng: random.Random) -> str:
        if not self.seam_allo_e:
            return w24.emit_paradigm_ending(c, slot_id, w_para, rng)
        grp = PARADIGM_12_ALLO2_SLOTS[c][slot_id]
        if len(grp) == 1:
            return grp[0]
        # Purely local E_{t-1} seam polarity + smooth bifolio slope (stateless w-free read()!)
        if prev_e is None:
            seam_pol = 0.0
        elif prev_e in SEAM_POLE_POS:
            seam_pol = +1.0
        else:
            seam_pol = -1.0
        p0 = 0.50 + self.lam_bif_allo * (w_para - 0.50) + self.lam_seam_allo * seam_pol
        p0 = max(0.05, min(0.95, p0))
        return grp[0] if rng.random() < p0 else grp[1]

    def _choose_clean_p_free(self, m: str, en: str, l1_prev: str, rng: random.Random, allow_qo: bool, bgo: str) -> str:
        m_ref = m if m in self.base.p_logp_by_m else self.default_m_cls[bgo]
        pr = self.base._choose_p_l1_seam(
            m_ref, en, l1_prev, rng, allow_qo=allow_qo,
            alpha_seam=self.alpha_seam, temp=self.seam_temp,
        )
        tok = pr + m + en
        if tok in CLITIC_SET or not is_canon_a_clean(tok) or cached_pme(tok) != (pr, m, en):
            return ""
        return pr

    def enc_para(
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
            prev_e: str | None = None
            for w in ln:
                m, c, si, bgo = self.w2me_slot[w]
                en = self._emit_ending(c, si, w_para, prev_e, rng)
                pr = self._choose_clean_p_free(m, en, l1_prev, rng, allow_qo=(bgo == "G"), bgo=bgo)
                tok = pr + m + en
                assert tok not in CLITIC_SET and cached_pme(tok) == (pr, m, en)
                row.append(tok)
                prev_e = en
                fe = w9.fine_end(tok)
                if fe in CLITIC_BY_FE:
                    cb = c_bits[ci % nc]
                    ci += 1
                    if cb == 1:
                        clit = CLITIC_BY_FE[fe]
                        row.append(clit)
                        prev_e = cached_pme(clit)[2]
                        l1_prev = f"{w9.fine_end(clit)}|{w12.bench_class(clit)}"
                    else:
                        l1_prev = f"{fe}|{w12.bench_class(tok)}"
                else:
                    l1_prev = f"{fe}|{w12.bench_class(tok)}"
            out.append(row)
        return out, ci

    def dec_para(self, para_lines: list[list[str]]) -> tuple[list[list[str]], list[int]]:
        """100% stateless, w-free, E_{t-1}-free exact decoder."""
        rev_tbl = REV_ALLO2_E_MAP if self.seam_allo_e else w24.REV_SLOT_E_MAP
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
                si = rev_tbl[c][en]
                row.append(self.me_slot2w[(m, si)])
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


class W25Core160Lab:
    def __init__(
        self,
        b_by_fol: dict[str, list[list[list[str]]]],
        meta_b: dict[str, dict[str, str]],
        lat_by_tr: dict[str, list[str]],
        lat_prose_corp: dict[str, list[list[list[str]]]],
        it3_corp: dict[str, list[list[list[str]]]],
        it3_meta: dict[str, dict[str, str]],
    ) -> None:
        self.base = w15.W15PosSplitZeroHomLab(b_by_fol, meta_b, lat_by_tr, lat_prose_corp)
        self.b_by_fol = b_by_fol
        self.meta_b = meta_b
        self.lat_prose_corp = lat_prose_corp
        self.it3_corp = it3_corp
        self.it3_meta = it3_meta
        self.w_para_b = w22.build_bifolio_smooth_para_weights(b_by_fol, meta_b, seed=SEED + 5555)
        self.w_para_it3 = w22.build_bifolio_smooth_para_weights(it3_corp, it3_meta, seed=SEED + 6666)

        self.enc1 = Core160LemmaGroupedWheel(
            "CORE160_LEMMA_GROUPED_ITAMED3SEC_LOSSLESS_RT",
            b_by_fol, self.base, it3_corp, self.w_para_it3,
            italian_lemma_key, seam_allo_e=False, alpha_seam=1.55, seam_temp=0.88,
        )
        self.enc2 = Core160LemmaGroupedWheel(
            "CORE160_LEMMA_GROUPED_LAT3TR_LOSSLESS_RT",
            b_by_fol, self.base, lat_prose_corp, self.w_para_b,
            latin_lemma_key, seam_allo_e=False, alpha_seam=1.55, seam_temp=0.88,
        )
        self.enc3 = Core160LemmaGroupedWheel(
            "CORE160_SEAM_ALLO_E_ITAMED3SEC_LOSSLESS_RT",
            b_by_fol, self.base, it3_corp, self.w_para_it3,
            italian_lemma_key, seam_allo_e=True, alpha_seam=1.55, seam_temp=0.88,
            lam_bif_allo=0.44, lam_seam_allo=0.28,
        )

    def _make_cbits(self, seed: int, n: int, p_one: float = 0.11) -> list[int]:
        rng = random.Random(seed)
        return [1 if rng.random() < p_one else 0 for _ in range(n)]

    def _shrink_para(self, para_lines: list[list[str]], keep_frac: float = 0.94) -> list[list[str]]:
        out: list[list[str]] = []
        for ln in para_lines:
            k = max(2, int(round(len(ln) * keep_frac))) if len(ln) >= 3 else len(ln)
            out.append(ln[:k])
        return out

    def _reorder_bg(self, lines: list[list[str]], cls_fn, seed: int, pair_frac: float = 0.34) -> list[list[str]]:
        cls_map = {w: cls_fn(w) for ln in lines for w in ln}
        out, _ = w18.W18StatefulSuffixLab.reorder_para_calibrated_bg(
            self, lines, cls_map, seed, pair_frac, 0.42, None
        )
        return out

    def verify_rt(self, n_msg: int = 200) -> None:
        print("\n=== PART 2 ROUND-TRIP VERIFICATION (200/200 EXACT RT EACH, 100% LOSSLESS, ZERO SAT, ZERO P-LOAD) ===")
        line_shape = [8, 9, 7, 8, 6]
        n_tok = sum(line_shape)

        def make_para(stream: list[str], w0: int) -> list[list[str]]:
            chunk = stream[w0 : w0 + n_tok]
            para, pos = [], 0
            for L in line_shape:
                para.append(chunk[pos : pos + L])
                pos += L
            return para

        specs = (
            ("CORE160_LEMMA_GROUPED_ITAMED3SEC_LOSSLESS_RT", self.enc1, 100, "100% LOSSLESS ITAMED_3SEC; 29 B1 + 131 B2..B3 lemmas + M_a+M_b"),
            ("CORE160_LEMMA_GROUPED_LAT3TR_LOSSLESS_RT", self.enc2, 400, "100% LOSSLESS LAT_3TR; 29 B1 + 131 B2..B3 lemmas + M_a+M_b"),
            ("CORE160_SEAM_ALLO_E_ITAMED3SEC_LOSSLESS_RT", self.enc3, 700, "100% LOSSLESS ITAMED_3SEC; core-160 + 2-allo E (E_{t-1} seam + bifolio)"),
        )
        for tag, enc, s_off, note in specs:
            ok, samp = 0, []
            stream = enc.all_words
            cfn = lambda w, e=enc: e.w2me_slot[w][3]
            for i in range(n_msg):
                w0 = (i * 53) % (len(stream) - n_tok - 1)
                rp = make_para(stream, w0)
                bg_p = self._reorder_bg(rp, cfn, SEED + s_off + i)
                cbs = self._make_cbits(SEED + s_off + 1000 + i, n_tok + 10, p_one=0.11)
                wp = 0.05 + 0.90 * ((i % 20) / 19.0)
                ct, used_c = enc.enc_para(bg_p, cbs, wp, SEED + s_off + 2000 + i)
                if i == 0:
                    samp = [tok for ln in ct for tok in ln]
                for ln in ct:
                    for tok in ln:
                        assert is_canon_a_clean(tok), f"CANON_A leak {tag}: {tok}"
                dp, dcb = enc.dec_para(ct)
                if dp == bg_p and dcb == cbs[:used_c]:
                    ok += 1
            assert ok == n_msg, f"RT failed for {tag}: {ok}/{n_msg}"
            print(f"  {tag:<44}: {ok}/{n_msg} EXACT RT | 0% CANON_A leak | [{note}] | sample={samp[:5]}")

    def generate_corpora(self):
        corps = {
            "CORE160_LEMMA_GROUPED_ITAMED3SEC_LOSSLESS_RT": {},
            "CORE160_LEMMA_GROUPED_LAT3TR_LOSSLESS_RT": {},
            "CORE160_SEAM_ALLO_E_ITAMED3SEC_LOSSLESS_RT": {},
        }
        metas = {
            "CORE160_LEMMA_GROUPED_ITAMED3SEC_LOSSLESS_RT": self.it3_meta,
            "CORE160_LEMMA_GROUPED_LAT3TR_LOSSLESS_RT": self.meta_b,
            "CORE160_SEAM_ALLO_E_ITAMED3SEC_LOSSLESS_RT": self.it3_meta,
        }

        sc1, sc2, sc3 = SEED + 10000, SEED + 20000, SEED + 30000
        for fol in sorted(self.it3_corp.keys(), key=w21.fol_codic_key):
            f1, f3 = [], []
            for pi, raw_p in enumerate(self.it3_corp[fol]):
                rp = self._shrink_para(raw_p, keep_frac=0.94)
                wp = self.w_para_it3[(fol, pi)]

                bg1 = self._reorder_bg(rp, lambda w: self.enc1.w2me_slot[w][3], sc1 + 50000)
                cb1 = self._make_cbits(sc1 + 70000, sum(len(ln) for ln in bg1) + 10, p_one=0.11)
                c1, _ = self.enc1.enc_para(bg1, cb1, wp, sc1)
                f1.append(c1)

                bg3 = self._reorder_bg(rp, lambda w: self.enc3.w2me_slot[w][3], sc3 + 50000)
                cb3 = self._make_cbits(sc3 + 70000, sum(len(ln) for ln in bg3) + 10, p_one=0.11)
                c3, _ = self.enc3.enc_para(bg3, cb3, wp, sc3)
                f3.append(c3)

                sc1 += 1
                sc3 += 1
            corps["CORE160_LEMMA_GROUPED_ITAMED3SEC_LOSSLESS_RT"][fol] = f1
            corps["CORE160_SEAM_ALLO_E_ITAMED3SEC_LOSSLESS_RT"][fol] = f3

        for fol in sorted(self.b_by_fol.keys(), key=w21.fol_codic_key):
            f2 = []
            for pi in range(len(self.b_by_fol[fol])):
                rp = self._shrink_para(self.lat_prose_corp[fol][pi], keep_frac=0.94)
                wp = self.w_para_b[(fol, pi)]
                bg2 = self._reorder_bg(rp, lambda w: self.enc2.w2me_slot[w][3], sc2 + 50000)
                cb2 = self._make_cbits(sc2 + 70000, sum(len(ln) for ln in bg2) + 10, p_one=0.11)
                c2, _ = self.enc2.enc_para(bg2, cb2, wp, sc2)
                f2.append(c2)
                sc2 += 1
            corps["CORE160_LEMMA_GROUPED_LAT3TR_LOSSLESS_RT"][fol] = f2

        stats: dict[str, dict[str, object]] = {}
        for nm, corp in corps.items():
            all_ws = [w for ps in corp.values() for p in ps for ln in p for w in ln]
            mc = collections.Counter(cached_pme(w)[1] for w in all_ws)
            wc = collections.Counter(all_ws)
            top30_m = 100.0 * sum(v for _, v in mc.most_common(30)) / max(1, len(all_ws))
            hap_m = 100.0 * sum(1 for v in mc.values() if v == 1) / max(1, len(mc))
            clit_pct = 100.0 * sum(1 for w in all_ws if w in CLITIC_SET) / max(1, len(all_ws))
            bare_pct = 100.0 * sum(1 for w in all_ws if cached_pme(w)[0] == "") / max(1, len(all_ws))
            aa_p, aba_p = w12.aa_aba_rates(corp)
            w2bg = w14.build_bg_map(corp, "broad")
            cnt_b = collections.Counter(w2bg[w] for w in all_ws)
            tot = max(1, len(all_ws))
            stats[nm] = {
                "tokens": len(all_ws),
                "vocab_types": len(wc),
                "M_cores": len(mc),
                "top30_M_pct": round(top30_m, 2),
                "HapM_pct": round(hap_m, 1),
                "bare_P_pct": round(bare_pct, 1),
                "clitic_pct": round(clit_pct, 1),
                "B/G/O": f"{100.0*cnt_b['B']/tot:.1f}/{100.0*cnt_b['G']/tot:.1f}/{100.0*cnt_b['O']/tot:.1f}",
                "AA_pct": round(aa_p, 2),
                "ABA_pct": round(aba_p, 2),
            }
        return corps, metas, stats


def main() -> None:
    t0 = time.time()
    print("=== ASTROLAB LAB W25: BANDED LAG>=3 DISSECTION, 3-SECTION ITAMED_3SEC & 3 CORE-160 LOSSLESS WHEELS ===")
    w9.run_canonical_unit_tests()

    b_zl, meta_zl = w9.load_b_paras_and_meta("zl")
    b_it, meta_it = w9.load_b_paras_and_meta("it")
    lat_by_tr = w9.load_authentic_latin_by_treatise()
    lat_prose = w15.build_authentic_latin_prose_corpus(b_zl, meta_zl, lat_by_tr)
    reglue_zl, _ = w16.apply_reglue_counterfactual(b_zl, "REGLUE_LRS")

    # ==================================================================================
    # PART 1: BANDED LAG>=3 & PART 1B IN CURRIER B + ITAMED_3SEC CONSTRUCTION
    # ==================================================================================
    print("\n=== PART 1: BANDED LAG>=3 (DE vs EX, PART 1B) IN CURRIER B & 3-SECTION ITAMED_3SEC ===", flush=True)
    run_part1_1_banded_lag3(b_zl, meta_zl, b_it, meta_it, reglue_zl, n_perm=30)
    print(f"  [Part 1.1 finished at {time.time() - t0:.1f}s]", flush=True)

    it3_corp, it3_meta = build_itamed_3sec_corpus(b_zl, meta_zl)
    run_part1_2_itamed_3sec_summary(b_zl, meta_zl, b_it, meta_it, lat_prose, it3_corp, it3_meta)
    print(f"  [Part 1.2 finished at {time.time() - t0:.1f}s]", flush=True)

    # ==================================================================================
    # PART 2: 3 STRICTLY 100% LOSSLESS (200/200 RT, ZERO SAT) CORE-160 WHEELS
    # ==================================================================================
    lab = W25Core160Lab(b_zl, meta_zl, lat_by_tr, lat_prose, it3_corp, it3_meta)
    print(
        f"\nPart 2 100% Lossless Core-160 Banks (0 SAT, 0 LOSSY_ABBREV, 0 P-load, 0 CLITIC overlap):\n"
        f"  Enc1 (ITAMED_3SEC): 29 B1 ({lab.enc1.n_b1_words} w) + 131 B2..B3 lemmas ({lab.enc1.n_b23_words} w) + {lab.enc1.n_rare_m} compositional M_a+M_b\n"
        f"  Enc2 (LAT_3TR):     29 B1 ({lab.enc2.n_b1_words} w) + 131 B2..B3 lemmas ({lab.enc2.n_b23_words} w) + {lab.enc2.n_rare_m} compositional M_a+M_b\n"
        f"  Enc3 (ITAMED_3SEC): identical core-160 M map + 11x2-allograph C0..C3 E (local E_{{t-1}} seam + smooth bifolio)",
        flush=True,
    )
    lab.verify_rt(n_msg=200)
    syn_models, syn_metas, syn_stats = lab.generate_corpora()
    for nm in (
        "CORE160_LEMMA_GROUPED_ITAMED3SEC_LOSSLESS_RT",
        "CORE160_LEMMA_GROUPED_LAT3TR_LOSSLESS_RT",
        "CORE160_SEAM_ALLO_E_ITAMED3SEC_LOSSLESS_RT",
    ):
        check_zero_h_artifacts(syn_models[nm], nm)
        print(f"  Generated {nm:<44}: {syn_stats[nm]}", flush=True)

    eval_corpora = (
        ("REAL_CURRIER_B_ZL", b_zl, meta_zl),
        ("REAL_CURRIER_B_IT", b_it, meta_it),
        ("CORE160_LEMMA_GROUPED_ITAMED3SEC_LOSSLESS_RT", syn_models["CORE160_LEMMA_GROUPED_ITAMED3SEC_LOSSLESS_RT"], syn_metas["CORE160_LEMMA_GROUPED_ITAMED3SEC_LOSSLESS_RT"]),
        ("CORE160_LEMMA_GROUPED_LAT3TR_LOSSLESS_RT", syn_models["CORE160_LEMMA_GROUPED_LAT3TR_LOSSLESS_RT"], syn_metas["CORE160_LEMMA_GROUPED_LAT3TR_LOSSLESS_RT"]),
        ("CORE160_SEAM_ALLO_E_ITAMED3SEC_LOSSLESS_RT", syn_models["CORE160_SEAM_ALLO_E_ITAMED3SEC_LOSSLESS_RT"], syn_metas["CORE160_SEAM_ALLO_E_ITAMED3SEC_LOSSLESS_RT"]),
    )

    def canon_b_split(w: str) -> tuple[str, str]:
        _, m, e = cached_pme(w)
        return m, e

    def canon_b_m(w: str) -> str:
        return cached_pme(w)[1]

    def id_w(w: str) -> str:
        return w

    pmaps_zl = w19.build_paradigm_maps(b_zl, min_freq=20)
    pmaps_it = w19.build_paradigm_maps(b_it, min_freq=20)

    print("\n=== SCORECARD 0: TOP-30 M, BANDED PB(B2..B5), BANDED S4_M, I(M;E), I(tail;E), N_eff(E|M), S1..S6 E|SAME_M & E|DIFF_M ===", flush=True)
    for ci, (cname, corp, meta) in enumerate(eval_corpora):
        rw = w24.quick_banded_pb_summary(corp, meta, id_w, n_null=30, seed=SEED + 1500 + ci)
        rm = w24.quick_banded_pb_summary(corp, meta, canon_b_m, n_null=30, seed=SEED + 1600 + ci)
        bsets = w24.build_m_band_sets(corp)
        s4_b1, _, _ = w24.compute_banded_s4_m_ratio(corp, meta, bsets["B1_TOP30"])
        s4_b23, _, _ = w24.compute_banded_s4_m_ratio(corp, meta, bsets["B2..B3(10-99)"])
        s4_b45, _, _ = w24.compute_banded_s4_m_ratio(corp, meta, bsets["B4..B5(2-9)"])
        s4_all, _, _ = w24.compute_banded_s4_m_ratio(corp, meta, bsets["B2..B5(2-99)"])
        print(
            f"  [BANDED] {cname:<44} | Top30M={rm['top30_pct']:5.2f}% TypW={int(rw['n_typ']):5d} TypM={int(rm['n_typ']):4d} "
            f"HapW={rw['hap_pct']:4.1f}% HapM={rm['hap_pct']:4.1f}% | "
            f"PB_W(B2..B5 WF/WS)={rw['pb_wf']:.2f}x/{rw['pb_ws']:.2f}x PB_M={rm['pb_wf']:.2f}x/{rm['pb_ws']:.2f}x | "
            f"S4_M(B1/B23/B45/B25)={s4_b1:.2f}/{s4_b23:.2f}/{s4_b45:.2f}/{s4_all:.2f}x",
            flush=True,
        )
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
        bif_s = w22.quick_bifolio_s4_vs_adj_check(corp, meta)
        print(
            f"    -> {cname:<44} E|SAME_M={sm_s}% | E|DIFF_M={dm_s}% (S1-S6={obs['DIFF_M_ANY'][0]-obs['DIFF_M_ANY'][5]:+.2f}pp) "
            f"| S1>WFOL={elad['g_s1_wfol_dm']:+.2f}pp(z={elad['z_wfol_s1_dm']:+.1f},p={elad['p_wfol_s1_dm']}/10) | {bif_s}",
            flush=True,
        )
    print(f"  [Scorecard 0 finished at {time.time() - t0:.1f}s]", flush=True)

    print("\n=== SCORECARD 1: 13 SCALAR WALLS, CRYPTANALYTIC & RAW/CENTERED BG_r(L1..L6) ===", flush=True)
    for cname, corp, _ in eval_corpora:
        res_s = w12.compute_part1a_quick_metrics(corp, cname, n_perm_9w=2)
        for mode in ("strict", "broad"):
            w2c = w14.build_bg_map(corp, mode)
            bg = w15.eval_lag16_with_shuffle_null(corp, w2c, body_only=True, compressed_bg=False, n_rep=6, seed=SEED + 800)
            raw_s = ",".join(f"{bg[k]['r_raw']:+.3f}" for k in LAGS)
            cen_s = ",".join(f"{bg[k]['net_cen']:+.3f}" for k in LAGS)
            print(f"    -> {cname:<44} [{mode.upper():6s}] BG_raw(1..6)={raw_s} | BG_netCen(1..6)={cen_s}")
        grad_b = w15.positional_bg_gradient(corp, w14.build_bg_map(corp, "broad"))
        grad_s = "/".join(f"{x:.1f}%" for x in grad_b)
        print(
            f"    -> {cname:<44} | dH(P|M-1)={res_s['dh_pm']:+5.1f}mb | AA={res_s['aa']:.2f}% ABA={res_s['aba']:.2f}% | "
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
