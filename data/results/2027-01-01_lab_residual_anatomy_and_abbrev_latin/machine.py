#!/usr/bin/env python3
"""
W12: Cumulative Residual Anatomy Above 1G_SEAM_NO_AA (L0 -> L1 -> L2 -> L3, ZL & IT),
Forensic Dissection of V4_KEEP LAG>=3 (DE > EX) Active Ending Avoidance & Predictors,
and Breaking the 5,374-Type Pigeonhole Floor via Compact Medieval-Abbreviated (<= 2,000 Concepts)
& Low-TTR Recipe Latin Encoders (ZERO SAT, 0% CANON_A Leak, 200/200 Exact RT).
"""

from __future__ import annotations

import collections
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
import probes

SEED = 20270101 + 1212

LATIN_MORPH_SUFS: tuple[str, ...] = (
    "ationibus", "ationem", "ationis", "ationes", "atione", "atio",
    "issimus", "issima", "issimum", "issime",
    "entibus", "antibus", "erunt", "arent", "erent", "irent",
    "atur", "itur", "etur", "ntur", "mini",
    "ibus", "orum", "arum", "erum", "ium",
    "tate", "tatis", "tatem", "tates", "tas",
    "mentum", "menta", "menti", "mento",
    "abilis", "ibile", "alis", "ales", "alem", "ali",
    "osus", "osa", "osum", "osi", "ose",
    "ant", "ent", "unt", "int",
    "are", "ere", "ire", "ari", "eri", "iri",
    "tur", "mur", "tis", "mus", "ris",
    "um", "us", "am", "as", "os", "is", "es", "em", "ae", "at", "et", "it", "ut", "or", "er", "ar",
    "a", "e", "i", "o", "u", "s", "t", "m", "n", "r",
)
LATIN_DERIV_SUFS: tuple[str, ...] = ("ic", "id", "il", "in", "it", "iv", "ul", "ur", "at", "et", "ot")
CXH_RE = re.compile(r"c[ktpf]h")


def strip_latin_root(w: str, k: int = 4) -> str:
    s = w
    for sf in LATIN_MORPH_SUFS:
        if s.endswith(sf) and len(s) - len(sf) >= 3:
            s = s[: -len(sf)]
            break
    for sf in LATIN_DERIV_SUFS:
        if s.endswith(sf) and len(s) - len(sf) >= 3:
            s = s[: -len(sf)]
            break
    return s[:k] if len(s) > k else s


def first_atomic_glyph(w: str) -> str:
    pr, m, _ = w9.canon_pme_split(w, "CANON_A")
    return pr if pr != "" else w9.core_head_canon(m)


def bench_class(w: str) -> str:
    if CXH_RE.search(w):
        return "cXh"
    if "sh" in w:
        return "sh"
    if "ch" in w:
        return "ch"
    return "none"


def line_zone(wi: int, L: int) -> str:
    if wi == 0:
        return "w0"
    if L > 1 and wi == L - 1:
        return "w_last"
    frac = wi / max(1, L - 1)
    if frac < 0.35:
        return "early"
    if frac < 0.70:
        return "mid"
    return "late"


def row_bin_3(li: int, n_lines: int) -> str:
    if n_lines <= 1:
        return "mid"
    r = li / (n_lines - 1)
    if r < 1.0 / 3.0:
        return "top"
    if r < 2.0 / 3.0:
        return "mid"
    return "bot"


def aa_aba_rates(by_fol: dict[str, list[list[list[str]]]]) -> tuple[float, float]:
    aa = aba = tot = 0
    for ps in by_fol.values():
        for p in ps:
            for ln in p:
                L = len(ln)
                for i in range(L - 1):
                    tot += 1
                    if ln[i] == ln[i + 1]:
                        aa += 1
                    if i + 2 < L and ln[i] == ln[i + 2] and ln[i] != ln[i + 1]:
                        aba += 1
    return 100.0 * aa / max(1, tot), 100.0 * aba / max(1, tot)


def eval_dh_p_given_prev_m(by_fol: dict[str, list[list[list[str]]]]) -> float:
    all_raw = {w for ps in by_fol.values() for p in ps for ln in p for w in ln}
    w2c = {w: w9.core_canon(w) for w in all_raw}
    w2p = {w: w9.canon_pme_split(w, "CANON_A")[0] for w in all_raw}
    fol_pairs = []
    for f in sorted(by_fol):
        pl = []
        for p in by_fol[f]:
            for ln in p:
                for i in range(len(ln) - 1):
                    pl.append((w2c[ln[i]], w2p[ln[i + 1]]))
        fol_pairs.append((f, pl))
    res = w9.eval_odd_even_gain_1stage(fol_pairs)
    return float(res["dH"])


# ======================================================================================
# PART 1A: CUMULATIVE MATCHED-MULTISET SURROGATE STACK (L0 -> L1 -> L2 -> L3)
# ZERO M_{t-1} -> M_t BIGRAM TABLE; EXACT FOLIO MULTISET PRESERVED AT EVERY LEVEL!
# ======================================================================================

def _fit_seam_lr_tables(b_by_fol: dict[str, list[list[list[str]]]]):
    all_raw = {w for ps in b_by_fol.values() for p in ps for ln in p for w in ln}
    w2fg = {w: first_atomic_glyph(w) for w in all_raw}
    w2s8 = {w: w9.seam_state_8(w) for w in all_raw}
    w2fe = {w: w9.fine_end(w) for w in all_raw}
    w2bc = {w: bench_class(w) for w in all_raw}
    w2l1 = {w: f"{w2fe[w]}|{w2bc[w]}" for w in all_raw}

    fg_c: collections.Counter[str] = collections.Counter()
    s8_fg: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
    fe_fg: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
    l1_fg: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
    s8_tot: collections.Counter[str] = collections.Counter()
    fe_tot: collections.Counter[str] = collections.Counter()
    l1_tot: collections.Counter[str] = collections.Counter()
    tot = 0

    for ps in b_by_fol.values():
        for p in ps:
            for ln in p:
                s8 = fe = l1 = "START"
                for w in ln:
                    fg = w2fg[w]
                    fg_c[fg] += 1
                    s8_fg[s8][fg] += 1
                    fe_fg[fe][fg] += 1
                    l1_fg[l1][fg] += 1
                    s8_tot[s8] += 1
                    fe_tot[fe] += 1
                    l1_tot[l1] += 1
                    tot += 1
                    s8 = w2s8[w]
                    fe = w2fe[w]
                    l1 = w2l1[w]

    all_fgs = tuple(sorted(fg_c.keys()))
    n_fg = max(1, len(all_fgs))
    p_fg = {fg: (fg_c[fg] + 0.5) / (tot + 0.5 * n_fg) for fg in all_fgs}

    # L0 likelihood ratios: E8 -> fg
    lr_l0: dict[str, dict[str, float]] = {}
    p_s8: dict[str, dict[str, float]] = {}
    for st in set(s8_tot.keys()) | {"START"}:
        nt = float(s8_tot[st])
        p_s8[st] = {fg: (s8_fg[st][fg] + 1.0 * p_fg[fg]) / (nt + 1.0) for fg in all_fgs}
        lr_l0[st] = {fg: p_s8[st][fg] / max(1e-12, p_fg[fg]) for fg in all_fgs}

    # Empirical Bayes smoothed L1 likelihood ratios: (fineE22, bench_class) -> fineE22 -> E8 -> fg
    fe_to_s8 = {"START": "START"}
    for w in all_raw:
        fe_to_s8[w2fe[w]] = w2s8[w]

    p_fe: dict[str, dict[str, float]] = {}
    for fe in set(fe_tot.keys()) | {"START"}:
        nt = float(fe_tot[fe])
        parent = p_s8.get(fe_to_s8.get(fe, "START"), p_fg)
        p_fe[fe] = {fg: (fe_fg[fe][fg] + 4.0 * parent[fg]) / (nt + 4.0) for fg in all_fgs}

    lr_l1: dict[str, dict[str, float]] = {}
    for l1 in set(l1_tot.keys()) | {"START"}:
        nt = float(l1_tot[l1])
        fe_part = l1.split("|", 1)[0] if "|" in l1 else "START"
        parent = p_fe.get(fe_part, p_fg)
        lr_l1[l1] = {
            fg: ((l1_fg[l1][fg] + 6.0 * parent[fg]) / (nt + 6.0)) / max(1e-12, p_fg[fg])
            for fg in all_fgs
        }

    return w2fg, w2s8, w2l1, lr_l0, lr_l1


def generate_surrogate_level(
    b_by_fol: dict[str, list[list[list[str]]]],
    level: str,
    tables: tuple,
    seed: int,
) -> dict[str, list[list[list[str]]]]:
    """
    Strictly cumulative matched-multiset surrogate generator (ZERO M_{t-1} -> M_t table!):
      - L0: E8 -> first_atomic_glyph, anti-AA (folio multiset)
      - L1: (fineE22, bench_class) -> first_atomic_glyph, anti-AA (folio multiset)
      - L2: L1 + exact horizontal line_zone stratification (w0, early, mid, late, w_last)
      - L3: L2 + frozen len<=3 split-particle adjacent pairs (greedy left-to-right 2-word units)
    """
    assert level in ("L0", "L1", "L2", "L3")
    w2fg, w2s8, w2l1, lr_l0, lr_l1 = tables
    rng = random.Random(seed)
    use_l1 = level in ("L1", "L2", "L3")
    use_zone = level in ("L2", "L3")
    use_particles = level == "L3"
    lr_map = lr_l1 if use_l1 else lr_l0
    w2st = w2l1 if use_l1 else w2s8

    def pick_from_pool(
        buckets: dict[str, list[tuple[str, ...]]],
        active_fgs: list[str],
        st_prev: str,
        prev_w: str,
    ) -> tuple[str, ...]:
        lr_st = lr_map.get(st_prev, lr_map["START"])
        cand_fgs: list[str] = []
        cand_w: list[float] = []
        for fg in active_fgs:
            lst = buckets[fg]
            if not lst:
                continue
            if prev_w and lst[-1][0] == prev_w and all(u[0] == prev_w for u in lst):
                continue
            cand_fgs.append(fg)
            cand_w.append(len(lst) * lr_st.get(fg, 1.0))

        if not cand_fgs:
            for fg in active_fgs:
                lst = buckets[fg]
                if lst:
                    cand_fgs.append(fg)
                    cand_w.append(len(lst) * lr_st.get(fg, 1.0))

        tot_w = sum(cand_w)
        r = rng.random() * tot_w
        acc = 0.0
        chosen_fg = cand_fgs[-1]
        for fg, wt in zip(cand_fgs, cand_w):
            acc += wt
            if r <= acc:
                chosen_fg = fg
                break

        lst = buckets[chosen_fg]
        if prev_w and lst[-1][0] == prev_w and len(lst) > 1:
            for idx in range(len(lst) - 2, -1, -1):
                if lst[idx][0] != prev_w:
                    lst[idx], lst[-1] = lst[-1], lst[idx]
                    break
        unit = lst.pop()
        if not lst:
            active_fgs.remove(chosen_fg)
        return unit

    out: dict[str, list[list[list[str]]]] = {}
    for fol in sorted(b_by_fol):
        ps = b_by_fol[fol]
        # Build unit-slot blueprint for every line in the folio
        # Each slot is (pool_key, unit_len) where pool_key = (zone_tag, unit_len)
        slot_blueprint: list[list[list[tuple[str, int]]]] = []
        pools: dict[tuple[str, int], dict[str, list[tuple[str, ...]]]] = collections.defaultdict(
            lambda: collections.defaultdict(list)
        )

        for p in ps:
            p_bp = []
            for ln in p:
                L = len(ln)
                ln_bp = []
                i = 0
                while i < L:
                    if use_particles and i + 1 < L and len(ln[i]) <= 3:
                        unit = (ln[i], ln[i + 1])
                        z = line_zone(i, L) if use_zone else "ALL"
                        pk = (z, 2)
                        pools[pk][w2fg[unit[0]]].append(unit)
                        ln_bp.append(pk)
                        i += 2
                    else:
                        unit = (ln[i],)
                        z = line_zone(i, L) if use_zone else "ALL"
                        pk = (z, 1)
                        pools[pk][w2fg[unit[0]]].append(unit)
                        ln_bp.append(pk)
                        i += 1
                p_bp.append(ln_bp)
            slot_blueprint.append(p_bp)

        active_map: dict[tuple[str, int], list[str]] = {}
        for pk, bkts in pools.items():
            for lst in bkts.values():
                rng.shuffle(lst)
            active_map[pk] = [fg for fg, lst in bkts.items() if lst]

        new_ps = []
        for p_bp in slot_blueprint:
            new_p = []
            for ln_bp in p_bp:
                row: list[str] = []
                st_prev = "START"
                prev_w = ""
                for pk in ln_bp:
                    unit = pick_from_pool(pools[pk], active_map[pk], st_prev, prev_w)
                    row.extend(unit)
                    prev_w = unit[-1]
                    st_prev = w2st[prev_w]
                new_p.append(row)
            new_ps.append(new_p)
        out[fol] = new_ps

        orig_c = collections.Counter(w for p in ps for ln in p for w in ln)
        new_c = collections.Counter(w for p in out[fol] for ln in p for w in ln)
        assert orig_c == new_c, f"Multiset mismatch on {fol} at {level}"
    return out


def compute_part1a_quick_metrics(
    by_fol: dict[str, list[list[list[str]]]],
    label: str,
    n_perm_9w: int = 8,
) -> dict[str, float]:
    w9_res = w9.eval_9_walls(by_fol, label, n_perm=n_perm_9w)
    cd_res = w9.eval_cryptanalytic_distinguishability(by_fol, label)
    oe_res = w9.eval_odd_even_w7_and_oov(by_fol, label)
    dh_pm = eval_dh_p_given_prev_m(by_fol)
    aa_p, aba_p = aa_aba_rates(by_fol)
    return {
        "r3": w9_res["r3"],
        "ep": w9_res["ep"],
        "pe": w9_res["pe"],
        "mi1_ln": cd_res["mi_lag1_ln"],
        "mi1_fol": cd_res["mi_lag1_fol"],
        "mi2": cd_res["mi_lag2_ex"],
        "k3": cd_res["k3"],
        "step4_h": cd_res["step4_h"],
        "step4_t": cd_res["step4_t"],
        "core_dir": oe_res["dh_core_dir_opt"],
        "dh_sm": oe_res["dh_seam"],
        "dh_pm": dh_pm,
        "aa": aa_p,
        "aba": aba_p,
    }


def print_top20_residual_pairs_above_l3(
    b_by_fol: dict[str, list[list[list[str]]]],
    tables: tuple,
    label: str,
    n_rep: int = 5,
    seed: int = SEED + 300,
) -> None:
    all_raw = {w for ps in b_by_fol.values() for p in ps for ln in p for w in ln}
    w2m = {w: w9.core_canon(w) for w in all_raw}

    def count_bigrams(corp):
        wb: collections.Counter[tuple[str, str]] = collections.Counter()
        mb: collections.Counter[tuple[str, str]] = collections.Counter()
        wu: collections.Counter[str] = collections.Counter()
        mu: collections.Counter[str] = collections.Counter()
        tot = 0
        for ps in corp.values():
            for p in ps:
                for ln in p:
                    for i in range(len(ln) - 1):
                        w1, w2 = ln[i], ln[i + 1]
                        m1, m2 = w2m[w1], w2m[w2]
                        wb[(w1, w2)] += 1
                        mb[(m1, m2)] += 1
                        wu[w1] += 1
                        mu[m1] += 1
                        tot += 1
        return wb, mb, wu, mu, tot

    obs_wb, obs_mb, _, _, tot = count_bigrams(b_by_fol)
    l3_wb_sum: collections.Counter[tuple[str, str]] = collections.Counter()
    l3_mb_sum: collections.Counter[tuple[str, str]] = collections.Counter()
    for r in range(n_rep):
        s_l3 = generate_surrogate_level(b_by_fol, "L3", tables, seed + r)
        wb_r, mb_r, _, _, _ = count_bigrams(s_l3)
        l3_wb_sum.update(wb_r)
        l3_mb_sum.update(mb_r)

    m_rows = []
    for pair, obs in obs_mb.items():
        exp = l3_mb_sum[pair] / n_rep
        ex = obs - exp
        if obs >= 5 and ex > 0:
            m_rows.append((ex, obs, exp, obs / max(0.2, exp), pair))
    m_rows.sort(reverse=True)

    w_rows = []
    for pair, obs in obs_wb.items():
        exp = l3_wb_sum[pair] / n_rep
        ex = obs - exp
        if obs >= 4 and ex > 0:
            w_rows.append((ex, obs, exp, obs / max(0.2, exp), pair))
    w_rows.sort(reverse=True)

    print(f"\n  [TOP-20 SURVIVING RESIDUAL PAIRS ABOVE L3 ({n_rep}x L3 mean): {label}] (total adj={tot})")
    print("    --- Top-20 (M_{t-1}, M_t) core bigrams above L3 ---")
    for rank, (ex, obs, exp, rat, (m1, m2)) in enumerate(m_rows[:20], 1):
        print(f"    {rank:2d}. ({m1:<10}, {m2:<10}) | obs={obs:4d}  L3={exp:5.1f}  excess={ex:+6.1f}  ratio={rat:5.2f}x")
    print("    --- Top-20 (w_{t-1}, w_t) word bigrams above L3 ---")
    for rank, (ex, obs, exp, rat, (w1, w2)) in enumerate(w_rows[:20], 1):
        print(f"    {rank:2d}. ({w1:<12}, {w2:<12}) | obs={obs:4d}  L3={exp:5.1f}  excess={ex:+6.1f}  ratio={rat:5.2f}x")


# ======================================================================================
# PART 1B: DIRECT FORENSIC DISSECTION OF V4_KEEP LAG>=3 (DE > EX) IN CURRIER B
# ======================================================================================

def dissect_v4_keep_lag3_active_avoidance(
    by_fol: dict[str, list[list[list[str]]]],
    meta: dict[str, dict[str, str]],
    label: str,
    n_perm: int = 200,
    seed: int = SEED + 600,
) -> dict[str, float]:
    """
    Tests on all BODY_ONLY LAG>=3 same-core pairs in V4_KEEP:
      1. Whether P(E_a == E_b) (all pairs AND P_a == P_b subset) is actively suppressed BELOW
         core-specific E|M expectation across 3 matched 200x cross-paragraph nulls:
           (a) DIFF_PARA_SAME_FOL (same folio, different paragraph)
           (b) DIFF_PARA_MATCHED_ROW (matched (row_bin_a, row_bin_b), same folio preferred)
           (c) DIFF_PARA_MATCHED_ZONE (matched (line_zone_a, line_zone_b), same folio preferred)
      2. What predicts E_a == E_b vs E_a != E_b: lag curve (0, 1, 2, 3..4, 5..7, 8+),
         horizontal line-slot match, same_P vs diff_P, section, hand, and top-10 V4_KEEP cores.
    """
    rng = random.Random(seed)
    pme_map, _, keep_sets = w9.build_pme_and_keep_sets(by_fol)
    k4 = keep_sets["V4_CORE_ONLY"]

    # Index every BODY_ONLY V4_KEEP token with full coordinates
    # Record: (fol, pi, li, n_lines, wi, L, mc, pr, en, rbin, zone, sec, hand)
    toks_by_fol_c: dict[tuple[str, str], list[tuple[int, str, str, str, str]]] = collections.defaultdict(list)
    toks_by_sec_c: dict[tuple[str, str], list[tuple[str, int, str, str, str, str]]] = collections.defaultdict(list)
    toks_by_c: dict[str, list[tuple[str, int, str, str, str, str]]] = collections.defaultdict(list)

    # Also store all same-core pairs at all lags (0, 1, 2, >=3) for lag curve
    all_lag_pairs: list[tuple[int, bool, bool]] = []  # (lag, eq_e, eq_p)
    lag3_pairs: list[dict] = []

    for fol in sorted(by_fol):
        sec = meta.get(fol, {}).get("section", "OTHER")
        hand = meta.get(fol, {}).get("hand", "?")
        ps = by_fol[fol]
        for pi, p in enumerate(ps):
            if len(p) <= 1:
                continue
            body = p[1:]
            n_lines = len(body)
            by_c: dict[str, list[tuple[int, int, int, str, str, str, str]]] = collections.defaultdict(list)
            for li, ln in enumerate(body):
                L = len(ln)
                rbin = row_bin_3(li, n_lines)
                for wi, w in enumerate(ln):
                    pr, m, en = pme_map[w]
                    mc = re.sub(r"e+", "e", m)
                    if mc not in k4:
                        continue
                    z = line_zone(wi, L)
                    toks_by_fol_c[(fol, mc)].append((pi, pr, en, rbin, z))
                    toks_by_sec_c[(sec, mc)].append((fol, pi, pr, en, rbin, z))
                    toks_by_c[mc].append((fol, pi, pr, en, rbin, z))
                    by_c[mc].append((li, wi, L, pr, en, rbin, z))

            for mc, lst in by_c.items():
                k = len(lst)
                if k < 2:
                    continue
                for i in range(k):
                    li1, wi1, L1, p1, e1, rb1, z1 = lst[i]
                    for j in range(i + 1, k):
                        li2, wi2, L2, p2, e2, rb2, z2 = lst[j]
                        lag = li2 - li1
                        eq_e = (e1 == e2)
                        eq_p = (p1 == p2)
                        all_lag_pairs.append((lag, eq_e, eq_p))
                        if lag >= 3:
                            lag3_pairs.append(
                                {
                                    "fol": fol, "pi": pi, "sec": sec, "hand": hand,
                                    "mc": mc, "lag": lag, "n_lines": n_lines,
                                    "p1": p1, "p2": p2, "e1": e1, "e2": e2,
                                    "eq_e": eq_e, "eq_p": eq_p,
                                    "rb1": rb1, "rb2": rb2, "z1": z1, "z2": z2,
                                    "wi1": wi1, "wi2": wi2,
                                }
                            )

    n_all = len(lag3_pairs)
    sp_pairs = [d for d in lag3_pairs if d["eq_p"]]
    n_sp = len(sp_pairs)
    obs_all = 100.0 * sum(1 for d in lag3_pairs if d["eq_e"]) / max(1, n_all)
    obs_sp = 100.0 * sum(1 for d in sp_pairs if d["eq_e"]) / max(1, n_sp)

    # Theoretical E|M expectation (folio-level and corpus-level)
    theo_fol_vals = []
    theo_corp_vals = []
    for d in lag3_pairs:
        fol, mc = d["fol"], d["mc"]
        fc = collections.Counter(en for _, _, en, _, _ in toks_by_fol_c[(fol, mc)])
        nf = sum(fc.values())
        theo_fol_vals.append(sum((c / nf) ** 2 for c in fc.values()) if nf > 0 else 0.0)
        cc = collections.Counter(en for _, _, _, en, _, _ in toks_by_c[mc])
        nc = sum(cc.values())
        theo_corp_vals.append(sum((c / nc) ** 2 for c in cc.values()) if nc > 0 else 0.0)
    theo_fol = 100.0 * statistics.fmean(theo_fol_vals) if theo_fol_vals else 0.0
    theo_corp = 100.0 * statistics.fmean(theo_corp_vals) if theo_corp_vals else 0.0

    # Pre-build exact cross-paragraph candidate pools for each observed pair under all 3 nulls:
    # For pair (a, b) in (fol, pi), we draw a' and b' from DIFFERENT paragraphs (pi_a != pi_b)
    # matching core mc (and for Null 2 matching (rb1, rb2), for Null 3 matching (z1, z2)).
    # Also test anchor-a vs cross-para b' (fixing e1 and drawing b' from diff para of same folio).
    pools_same_fol: list[tuple[list[str], list[str], bool]] = []
    pools_row: list[tuple[list[str], list[str], bool]] = []
    pools_zone: list[tuple[list[str], list[str], bool]] = []

    sf_hits = row_sf_hits = zone_sf_hits = 0
    for d in lag3_pairs:
        fol, pi, sec, mc = d["fol"], d["pi"], d["sec"], d["mc"]
        rb1, rb2, z1, z2 = d["rb1"], d["rb2"], d["z1"], d["z2"]

        # Null 1: DIFF_PARA_SAME_FOL — draw b' from different paragraph in same folio (fallback: same sec diff fol)
        cand_b_sf = [en for p_i, _, en, _, _ in toks_by_fol_c[(fol, mc)] if p_i != pi]
        if cand_b_sf:
            sf_hits += 1
            pools_same_fol.append(([d["e1"]], cand_b_sf, d["eq_p"]))
        else:
            cand_b_sec = [en for f_i, _, _, en, _, _ in toks_by_sec_c[(sec, mc)] if f_i != fol]
            if not cand_b_sec:
                cand_b_sec = [en for _, _, _, en, _, _ in toks_by_c[mc]]
            pools_same_fol.append(([d["e1"]], cand_b_sec, d["eq_p"]))

        # Null 2: DIFF_PARA_MATCHED_ROW — match (rb1, rb2) from different paragraphs (same folio first, else same sec, else corpus)
        ca_sf = [en for p_i, _, en, rb, _ in toks_by_fol_c[(fol, mc)] if p_i != pi and rb == rb1]
        cb_sf = [en for p_i, _, en, rb, _ in toks_by_fol_c[(fol, mc)] if p_i != pi and rb == rb2]
        if ca_sf and cb_sf:
            row_sf_hits += 1
            pools_row.append((ca_sf, cb_sf, d["eq_p"]))
        else:
            ca_s = [en for f_i, p_i, _, en, rb, _ in toks_by_sec_c[(sec, mc)] if not (f_i == fol and p_i == pi) and rb == rb1]
            cb_s = [en for f_i, p_i, _, en, rb, _ in toks_by_sec_c[(sec, mc)] if not (f_i == fol and p_i == pi) and rb == rb2]
            if not ca_s:
                ca_s = [en for _, _, _, en, rb, _ in toks_by_c[mc] if rb == rb1] or [d["e1"]]
            if not cb_s:
                cb_s = [en for _, _, _, en, rb, _ in toks_by_c[mc] if rb == rb2] or [d["e2"]]
            pools_row.append((ca_s, cb_s, d["eq_p"]))

        # Null 3: DIFF_PARA_MATCHED_ZONE — match (z1, z2) from different paragraphs (same folio first, else same sec, else corpus)
        za_sf = [en for p_i, _, en, _, z in toks_by_fol_c[(fol, mc)] if p_i != pi and z == z1]
        zb_sf = [en for p_i, _, en, _, z in toks_by_fol_c[(fol, mc)] if p_i != pi and z == z2]
        if za_sf and zb_sf:
            zone_sf_hits += 1
            pools_zone.append((za_sf, zb_sf, d["eq_p"]))
        else:
            za_s = [en for f_i, p_i, _, en, _, z in toks_by_sec_c[(sec, mc)] if not (f_i == fol and p_i == pi) and z == z1]
            zb_s = [en for f_i, p_i, _, en, _, z in toks_by_sec_c[(sec, mc)] if not (f_i == fol and p_i == pi) and z == z2]
            if not za_s:
                za_s = [en for _, _, _, en, _, z in toks_by_c[mc] if z == z1] or [d["e1"]]
            if not zb_s:
                zb_s = [en for _, _, _, en, _, z in toks_by_c[mc] if z == z2] or [d["e2"]]
            pools_zone.append((za_s, zb_s, d["eq_p"]))

    # Also build P-matched DIFF_PARA_SAME_FOL null specifically for P_a == P_b pairs!
    pools_sp_pmatched: list[tuple[str, list[str]]] = []
    sp_pm_sf_hits = 0
    for d in sp_pairs:
        fol, pi, sec, mc, pr = d["fol"], d["pi"], d["sec"], d["mc"], d["p1"]
        cb = [en for p_i, p_x, en, _, _ in toks_by_fol_c[(fol, mc)] if p_i != pi and p_x == pr]
        if cb:
            sp_pm_sf_hits += 1
        else:
            cb = [en for f_i, p_i, p_x, en, _, _ in toks_by_sec_c[(sec, mc)] if not (f_i == fol and p_i == pi) and p_x == pr]
            if not cb:
                cb = [en for _, _, p_x, en, _, _ in toks_by_c[mc] if p_x == pr] or [d["e2"]]
        pools_sp_pmatched.append((d["e1"], cb))

    def run_null(pools):
        arr_all, arr_sp = [], []
        for _ in range(n_perm):
            h_all = h_sp = 0
            for pa, pb, is_sp in pools:
                ea = pa[0] if len(pa) == 1 else rng.choice(pa)
                eb = pb[0] if len(pb) == 1 else rng.choice(pb)
                if ea == eb:
                    h_all += 1
                    if is_sp:
                        h_sp += 1
            arr_all.append(100.0 * h_all / max(1, n_all))
            arr_sp.append(100.0 * h_sp / max(1, n_sp))
        return arr_all, arr_sp

    sf_all, sf_sp = run_null(pools_same_fol)
    rw_all, rw_sp = run_null(pools_row)
    zn_all, zn_sp = run_null(pools_zone)

    pm_sp = []
    for _ in range(n_perm):
        h = sum(1 for e1, cb in pools_sp_pmatched if e1 == rng.choice(cb))
        pm_sp.append(100.0 * h / max(1, n_sp))

    def stat_lo(obs_v: float, arr: list[float]) -> tuple[float, float, float, int]:
        mu = statistics.fmean(arr)
        sd = statistics.stdev(arr) if len(arr) > 1 else 1e-9
        return mu, obs_v - mu, (obs_v - mu) / max(1e-9, sd), sum(1 for x in arr if x <= obs_v)

    print(f"\n  [PART 1B FORENSIC DISSECTION OF V4_KEEP LAG>=3: {label}] (n_pairs={n_all}, P=P subset={n_sp}, n_perm={n_perm})")
    print(
        f"    Observed P(E_a==E_b): ALL={obs_all:5.1f}% | P=P={obs_sp:5.1f}% | "
        f"Core E|M theory: fol={theo_fol:5.1f}%, corp={theo_corp:5.1f}%"
    )
    for name, arr_a, arr_s, hit_pct in (
        ("DIFF_PARA_SAME_FOL   ", sf_all, sf_sp, 100.0 * sf_hits / max(1, n_all)),
        ("DIFF_PARA_MATCHED_ROW", rw_all, rw_sp, 100.0 * row_sf_hits / max(1, n_all)),
        ("DIFF_PARA_MATCHED_ZON", zn_all, zn_sp, 100.0 * zone_sf_hits / max(1, n_all)),
    ):
        ma, da, za, pla = stat_lo(obs_all, arr_a)
        ms, ds, zs, pls = stat_lo(obs_sp, arr_s)
        print(
            f"    {name} (sameFol={hit_pct:4.1f}%): "
            f"ALL null={ma:5.1f}% (d={da:+5.1f}pp, z={za:+5.2f}, p_lo={pla:3d}/{n_perm}) | "
            f"P=P null={ms:5.1f}% (d={ds:+5.1f}pp, z={zs:+5.2f}, p_lo={pls:3d}/{n_perm})"
        )
    mpm, dpm, zpm, plpm = stat_lo(obs_sp, pm_sp)
    print(
        f"    DIFF_PARA_P_MATCHED   (sameFol={100.0 * sp_pm_sf_hits / max(1, n_sp):4.1f}%): "
        f"P=P obs={obs_sp:5.1f}% vs null={mpm:5.1f}% (d={dpm:+5.1f}pp, z={zpm:+5.2f}, p_lo={plpm:3d}/{n_perm})"
    )

    # Lag curve across ALL lags (0, 1, 2, 3..4, 5..7, 8+)
    lag_bins = (
        ("lag=0(sameLn)", lambda lg: lg == 0),
        ("lag=1        ", lambda lg: lg == 1),
        ("lag=2        ", lambda lg: lg == 2),
        ("lag=3..4     ", lambda lg: 3 <= lg <= 4),
        ("lag=5..7     ", lambda lg: 5 <= lg <= 7),
        ("lag>=8       ", lambda lg: lg >= 8),
    )
    parts = []
    for bname, pred in lag_bins:
        sub = [x for x in all_lag_pairs if pred(x[0])]
        n_b = len(sub)
        pe = 100.0 * sum(1 for _, eqe, _ in sub if eqe) / max(1, n_b)
        sub_sp = [x for x in sub if x[2]]
        pesp = 100.0 * sum(1 for _, eqe, _ in sub_sp if eqe) / max(1, len(sub_sp))
        parts.append(f"{bname.strip()}:{pe:4.1f}%({n_b},P=P:{pesp:4.1f}%)")
    print("    Lag curve P(E=E): " + " | ".join(parts))

    # Predictors of E_a == E_b vs E_a != E_b inside LAG>=3
    eq_lags = [d["lag"] for d in lag3_pairs if d["eq_e"]]
    ne_lags = [d["lag"] for d in lag3_pairs if not d["eq_e"]]
    mean_eq_lag = statistics.fmean(eq_lags) if eq_lags else 0.0
    mean_ne_lag = statistics.fmean(ne_lags) if ne_lags else 0.0

    def rate_str(sub: list[dict]) -> str:
        n = len(sub)
        if n == 0:
            return "n=0"
        return f"{100.0 * sum(1 for d in sub if d['eq_e']) / n:4.1f}% (n={n})"

    same_z = [d for d in lag3_pairs if d["z1"] == d["z2"]]
    diff_z = [d for d in lag3_pairs if d["z1"] != d["z2"]]
    same_p = [d for d in lag3_pairs if d["eq_p"]]
    diff_p = [d for d in lag3_pairs if not d["eq_p"]]
    int_same_z = [d for d in lag3_pairs if d["z1"] == d["z2"] and d["z1"] not in ("w0", "w_last")]
    int_diff_z = [d for d in lag3_pairs if d["z1"] != d["z2"] and d["z1"] not in ("w0", "w_last") and d["z2"] not in ("w0", "w_last")]

    print(
        f"    Predictors (LAG>=3): mean_lag(E=E)={mean_eq_lag:.2f} vs (E!=E)={mean_ne_lag:.2f} | "
        f"same_P={rate_str(same_p)} vs diff_P={rate_str(diff_p)}"
    )
    print(
        f"                         same_zone={rate_str(same_z)} vs diff_zone={rate_str(diff_z)} | "
        f"interior_sameZ={rate_str(int_same_z)} vs interior_diffZ={rate_str(int_diff_z)}"
    )
    sec_s = " | ".join(
        f"{sc}={rate_str([d for d in lag3_pairs if d['sec'] == sc])}"
        for sc in ("BALNEO", "STARS", "HERBAL_B", "PHARMA_COSMO")
    )
    hnd_s = " | ".join(
        f"{h}={rate_str([d for d in lag3_pairs if d['hand'] == h])}"
        for h in ("H2", "H3", "H5")
    )
    print(f"                         Section: {sec_s}")
    print(f"                         Hand:    {hnd_s}")

    # Top-10 V4_KEEP cores driving LAG>=3
    by_mc: dict[str, list[dict]] = collections.defaultdict(list)
    for d in lag3_pairs:
        by_mc[d["mc"]].append(d)
    top_mcs = sorted(by_mc.items(), key=lambda kv: (-len(kv[1]), kv[0]))[:10]
    mc_strs = []
    for mc, lst in top_mcs:
        obs_c = 100.0 * sum(1 for d in lst if d["eq_e"]) / len(lst)
        cc = collections.Counter(en for _, _, _, en, _, _ in toks_by_c[mc])
        nc = sum(cc.values())
        exp_c = 100.0 * sum((c / nc) ** 2 for c in cc.values()) if nc > 0 else 0.0
        mc_strs.append(f"{mc}({len(lst)}):{obs_c:.0f}%/{exp_c:.0f}%")
    print("    Top-10 V4_KEEP cores (obs%/exp%): " + ", ".join(mc_strs))

    m_sf, d_sf, z_sf, p_sf = stat_lo(obs_all, sf_all)
    m_sp_sf, d_sp_sf, z_sp_sf, p_sp_sf = stat_lo(obs_sp, pm_sp)
    return {
        "n_all": float(n_all),
        "n_sp": float(n_sp),
        "obs_all": obs_all,
        "obs_sp": obs_sp,
        "theo_fol": theo_fol,
        "sf_null_all": m_sf,
        "sf_d_all": d_sf,
        "sf_z_all": z_sf,
        "sf_plo_all": float(p_sf),
        "pm_null_sp": m_sp_sf,
        "pm_d_sp": d_sp_sf,
        "pm_z_sp": z_sp_sf,
        "pm_plo_sp": float(p_sp_sf),
    }


# ======================================================================================
# PART 2: BREAKING THE 5,374-TYPE PIGEONHOLE FLOOR — 3 AUTHENTIC 15th-c LATIN ENCODERS
# ZERO SAT, 0% CANON_A LEAK, 200/200 EXACT RT ON EACH ENCODER'S INPUT STREAM!
# ======================================================================================

class W12AbbrevAndRecipeLab:
    """
    3 encoders over authentic 15th-century Latin (`Egerton 747`, `Trotula`, `De Balneis`,
    `folded17`, bifolio-ordered, ZERO SAT, 0% CANON_A boundary leak):
      1. `ABBREV_2K_FULLSEAM_LOSSY_BOUND`: explicitly `LOSSY_ABBREV_BOUND` on raw Latin,
         200/200 EXACT RT on the <=2,000-concept medieval abbreviated stem stream; L1
         `(fineE22, bench) -> first_glyph` seam + empirical `P(P|M,E)` + anti-AA.
      2. `ABBREV_2K_ANTI_EX_E_REV`: explicitly `LOSSY_ABBREV_BOUND` on raw Latin,
         200/200 EXACT RT on the <=2,000-concept stream; adds reversible within-paragraph
         non-repeating `E_t` rotation on returning cores (zero hidden state, zero cyclic phase!)
         + L1 `(fineE22, bench)` seam + empirical `P(P|M,E)` + anti-AA.
      3. `LOW_TTR_RECIPE_LATIN_RT`: 200/200 EXACT RT on UN-FOLDED raw authentic 15th-c Latin
         medical recipes (lowest-TTR authentic passages from Egerton/Trotula/Balneis) +
         L1 `(fineE22, bench)` seam + empirical `P(P|M,E)` + reversible non-repeating `E_t` + anti-AA.
    """

    def __init__(
        self,
        b_by_fol: dict[str, list[list[list[str]]]],
        meta_b: dict[str, dict[str, str]],
        lat_by_tr: dict[str, list[str]],
    ) -> None:
        self.b_by_fol = b_by_fol
        self.meta_b = meta_b
        self.lat_by_tr = lat_by_tr
        self.all_lat_words = lat_by_tr["egerton"] + lat_by_tr["trotula"] + lat_by_tr["balneis"]

        self._fit_b_tables(b_by_fol)
        self._build_abbrev_2k_stream_and_codebook()
        self._build_low_ttr_recipe_stream_and_codebook()

    def _fit_b_tables(self, b_by_fol: dict[str, list[list[list[str]]]]) -> None:
        p_glob: collections.Counter[str] = collections.Counter()
        e_glob: collections.Counter[str] = collections.Counter()
        p_by_m: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        p_by_me: dict[tuple[str, str], collections.Counter[str]] = collections.defaultdict(collections.Counter)
        e_by_m: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        m_counts: collections.Counter[str] = collections.Counter()

        # Fit L1 (fineE22, bench_class) -> first_atomic_glyph PMI table (ZERO M->M!)
        fg_c: collections.Counter[str] = collections.Counter()
        s8_fg: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        fe_fg: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        l1_fg: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        s8_tot: collections.Counter[str] = collections.Counter()
        fe_tot: collections.Counter[str] = collections.Counter()
        l1_tot: collections.Counter[str] = collections.Counter()
        fe_to_s8: dict[str, str] = {"START": "START"}
        tot_tr = 0

        for ps in b_by_fol.values():
            for p in ps:
                for ln in p:
                    s8 = fe = l1 = "START"
                    for w in ln:
                        pr, m, en = w9.canon_pme_split(w, "CANON_A")
                        if m:
                            m_counts[m] += 1
                        if pr in w9.P_POOL_A:
                            p_glob[pr] += 1
                            p_by_m[m][pr] += 1
                            if en in w9.CANON_ENDS_STR:
                                p_by_me[(m, en)][pr] += 1
                        if en in w9.CANON_ENDS_STR:
                            e_glob[en] += 1
                            e_by_m[m][en] += 1
                        fg = pr if pr != "" else w9.core_head_canon(m)
                        fg_c[fg] += 1
                        s8_fg[s8][fg] += 1
                        fe_fg[fe][fg] += 1
                        l1_fg[l1][fg] += 1
                        s8_tot[s8] += 1
                        fe_tot[fe] += 1
                        l1_tot[l1] += 1
                        tot_tr += 1
                        s8 = w9.seam_state_8(w)
                        fe = w9.fine_end(w)
                        fe_to_s8[fe] = s8
                        l1 = f"{fe}|{bench_class(w)}"

        p_tot = float(sum(p_glob.values()))
        e_tot = float(sum(e_glob.values()))
        self.p_glob_prob = {pr: (p_glob[pr] + 1.0) / (p_tot + len(w9.P_POOL_A)) for pr in w9.P_POOL_A}
        self.e_glob_prob = {en: (e_glob[en] + 1.0) / (e_tot + len(w9.CANON_ENDS_STR)) for en in w9.CANON_ENDS_STR}

        self.p_logp_by_m: dict[str, dict[str, float]] = {}
        self.p_logp_by_me: dict[tuple[str, str], dict[str, float]] = {}
        self.e_prob_by_m: dict[str, dict[str, float]] = {}
        self.e_ord_by_m: dict[str, tuple[str, ...]] = {}
        self.valid_e_by_m: dict[str, tuple[str, ...]] = {}
        self.m_head: dict[str, str] = {}

        for m in m_counts:
            self.m_head[m] = w9.core_head_canon(m)
            mc_p = p_by_m[m]
            nt_p = float(sum(mc_p.values()))
            pm_prob = {
                pr: (mc_p[pr] + 0.35 * self.p_glob_prob[pr]) / (nt_p + 0.35)
                for pr in w9.P_POOL_A
            }
            self.p_logp_by_m[m] = {pr: math.log(pm_prob[pr]) for pr in w9.P_POOL_A}

            mc_e = e_by_m[m]
            nt_e = float(sum(mc_e.values()))
            ep = {
                en: (mc_e[en] + 0.25 * self.e_glob_prob[en]) / (nt_e + 0.25)
                for en in w9.CANON_ENDS_STR
            }
            self.e_prob_by_m[m] = ep
            ord_e = tuple(sorted(w9.CANON_ENDS_STR, key=lambda en: (-ep[en], w9.CANON_ENDS_STR.index(en))))
            self.e_ord_by_m[m] = ord_e
            # Empirically attested endings for core m (at least top-4 so returning cores always have >=4 valid choices)
            attested = [en for en in ord_e if mc_e[en] > 0]
            if len(attested) < 4:
                for en in ord_e:
                    if en not in attested:
                        attested.append(en)
                    if len(attested) >= 4:
                        break
            self.valid_e_by_m[m] = tuple(attested)

            for en in w9.CANON_ENDS_STR:
                mc_pe = p_by_me.get((m, en))
                if mc_pe:
                    nt_pe = float(sum(mc_pe.values()))
                    self.p_logp_by_me[(m, en)] = {
                        pr: math.log((mc_pe[pr] + 1.0 * pm_prob[pr]) / (nt_pe + 1.0))
                        for pr in w9.P_POOL_A
                    }

        all_fgs = tuple(fg_c.keys())
        n_fg = max(1, len(all_fgs))
        p_fg = {fg: (fg_c[fg] + 0.5) / (tot_tr + 0.5 * n_fg) for fg in all_fgs}
        p_s8 = {
            st: {fg: (s8_fg[st][fg] + 1.0 * p_fg[fg]) / (float(s8_tot[st]) + 1.0) for fg in all_fgs}
            for st in set(s8_tot.keys()) | {"START"}
        }
        p_fe = {}
        for fe in set(fe_tot.keys()) | {"START"}:
            par = p_s8.get(fe_to_s8.get(fe, "START"), p_fg)
            nt = float(fe_tot[fe])
            p_fe[fe] = {fg: (fe_fg[fe][fg] + 4.0 * par[fg]) / (nt + 4.0) for fg in all_fgs}

        self.pmi_l1: dict[tuple[str, str], float] = {}
        for l1 in set(l1_tot.keys()) | {"START"}:
            fe_p = l1.split("|", 1)[0] if "|" in l1 else "START"
            par = p_fe.get(fe_p, p_fg)
            nt = float(l1_tot[l1])
            for fg in all_fgs:
                p_cond = (l1_fg[l1][fg] + 6.0 * par[fg]) / (nt + 6.0)
                self.pmi_l1[(l1, fg)] = max(-2.8, min(2.8, math.log(p_cond / max(1e-12, p_fg[fg]))))

        self.real_b_cores_set = set(m_counts.keys())
        clean_pool = w9.build_clean_canon_m_pool(b_by_fol, 950)
        self.real_clean_pool = [m for m in clean_pool if m in self.real_b_cores_set]

    def _abbreviate_latin_word(self, w: str, top_k4: set[str]) -> str:
        s4 = strip_latin_root(w, k=4)
        if s4 in top_k4:
            return s4
        return "3_" + strip_latin_root(w, k=3)

    def _build_abbrev_2k_stream_and_codebook(self) -> None:
        # Fold 105k authentic Latin into <= 1,950 medieval abbreviated stems (top 1,350 k=4 stems + k=3 fallback)
        k4_counts = collections.Counter(strip_latin_root(w, k=4) for w in self.all_lat_words)
        self.top_k4_set = {s for s, _ in k4_counts.most_common(1350)}
        abbrev_all = [self._abbreviate_latin_word(w, self.top_k4_set) for w in self.all_lat_words]
        self.abbrev_all_stream = abbrev_all

        # Build bifolio-ordered paragraph-bag passages (matching W11's exact section/bifolio order)
        sec_words = {
            "BALNEO": self.lat_by_tr["balneis"] + self.lat_by_tr["trotula"],
            "HERBAL_B": self.lat_by_tr["egerton"][:42000],
            "PHARMA_COSMO": self.lat_by_tr["egerton"][25000:45000],
            "STARS": self.lat_by_tr["egerton"][42000:] + self.lat_by_tr["trotula"],
            "OTHER": self.lat_by_tr["trotula"] + self.lat_by_tr["egerton"],
        }
        fols_by_sec_bif = sorted(
            self.b_by_fol.keys(),
            key=lambda f: (self.meta_b[f]["section"], self.meta_b[f]["bifolio"], self.meta_b[f]["leaf"], f),
        )
        self.abbrev_paras_by_fol: dict[str, list[list[list[str]]]] = {}
        sec_pos = {k: 0 for k in sec_words}
        rng_bag = random.Random(SEED + 55555)
        raw_23k_words: list[str] = []
        abbr_23k_words: list[str] = []
        for fol in fols_by_sec_bif:
            sec = self.meta_b[fol]["section"]
            ws = sec_words[sec]
            nw = len(ws)
            f_ps = []
            for p in self.b_by_fol[fol]:
                lens = [len(ln) for ln in p]
                nt = sum(lens)
                pos = sec_pos[sec]
                if pos + nt > nw:
                    pos = 0
                raw_p = list(ws[pos : pos + nt])
                sec_pos[sec] = pos + nt
                raw_23k_words.extend(raw_p)
                abbr_p = [self._abbreviate_latin_word(w, self.top_k4_set) for w in raw_p]
                abbr_23k_words.extend(abbr_p)
                rng_bag.shuffle(abbr_p)
                p_lines = []
                idx = 0
                for L in lens:
                    p_lines.append(abbr_p[idx : idx + L])
                    idx += L
                f_ps.append(p_lines)
            self.abbrev_paras_by_fol[fol] = f_ps

        self.abbrev_raw_types_23k = len(set(raw_23k_words))
        self.abbrev_concepts_23k = len(set(abbr_23k_words))
        self.abbrev_concepts_105k = len(set(abbrev_all))

        # Pack ALL <= 1,950 abbreviated concepts onto ~700 100%-real B cores:
        # Top 240 concepts get 1-to-1 dedicated cores (k_slots=1 -> full valid_E[m] free for non-repeating rotation!),
        # next 220 cores get 2 concepts each (440 concepts), remaining concepts pack 4 per core!
        c_freq = collections.Counter(abbrev_all)
        ranked = [c for c, _ in c_freq.most_common()]
        blocks: list[list[str]] = []
        idx = 0
        for _ in range(240):
            if idx < len(ranked):
                blocks.append([ranked[idx]])
                idx += 1
        for _ in range(220):
            if idx < len(ranked):
                blocks.append(ranked[idx : idx + 2])
                idx += 2
        while idx < len(ranked):
            blocks.append(ranked[idx : idx + 4])
            idx += 4

        assert len(blocks) <= len(self.real_clean_pool), f"Need {len(blocks)} cores, have {len(self.real_clean_pool)}"
        self.abbr_n_cores = len(blocks)
        self.abbr_c2ms: dict[str, tuple[str, int]] = {}
        self.abbr_ms2c: dict[tuple[str, int], str] = {}
        self.abbr_kslots: dict[str, int] = {}
        for bi, chunk in enumerate(blocks):
            m = self.real_clean_pool[bi]
            self.abbr_kslots[m] = len(chunk)
            for si, c in enumerate(chunk):
                self.abbr_c2ms[c] = (m, si)
                self.abbr_ms2c[(m, si)] = c

    def _build_low_ttr_recipe_stream_and_codebook(self) -> None:
        """
        Selects the lowest-TTR / highest-repetition authentic 15th-c Latin medical recipe
        passages from Egerton 747, Trotula, and De Balneis (preserving original contiguous
        blocks mapped cleanly to Currier B sections/bifolios) — NO lossy abbreviation!
        """
        # Partition each treatise into contiguous 500-word recipe blocks and rank by TTR
        blocks_by_tr: dict[str, list[tuple[float, int, list[str]]]] = {}
        for tr_name, ws in self.lat_by_tr.items():
            blks = []
            for i in range(0, len(ws) - 499, 500):
                seg = ws[i : i + 500]
                blks.append((len(set(seg)) / 500.0, i, seg))
            blks.sort(key=lambda x: x[0])
            blocks_by_tr[tr_name] = blks

        # Keep lowest-TTR blocks per section, then re-sort selected blocks by original manuscript offset
        # so contiguous recipe structure and bifolio drift are authentic!
        def select_low_ttr_pool(sources: list[tuple[str, int]]) -> list[str]:
            picked = []
            for tr_name, n_blk in sources:
                top_b = blocks_by_tr[tr_name][:n_blk]
                top_b.sort(key=lambda x: x[1])
                for _, _, seg in top_b:
                    picked.extend(seg)
            return picked

        # Exact token demand per B section
        sec_need: collections.Counter[str] = collections.Counter()
        for fol, ps in self.b_by_fol.items():
            sec_need[self.meta_b[fol]["section"]] += sum(len(ln) for p in ps for ln in p)

        # Build disjoint low-TTR authentic recipe pools per section (Balneis+Trotula for BALNEO,
        # lowest-TTR Egerton 747 recipe passages split cleanly across HERBAL_B, PHARMA_COSMO, STARS)
        eg_sorted = blocks_by_tr["egerton"][:48]  # top 48 lowest-TTR 500-word Egerton recipe blocks (24,000 words)
        eg_sorted.sort(key=lambda x: x[1])
        eg_flat = [w for _, _, seg in eg_sorted for w in seg]

        tr_sorted = blocks_by_tr["trotula"][:14]  # lowest-TTR 7,000 words of Trotula
        tr_sorted.sort(key=lambda x: x[1])
        tr_flat = [w for _, _, seg in tr_sorted for w in seg]

        ba_sorted = blocks_by_tr["balneis"][:8]   # lowest-TTR 4,000 words of De Balneis
        ba_sorted.sort(key=lambda x: x[1])
        ba_flat = [w for _, _, seg in ba_sorted for w in seg]

        sec_pools = {
            "BALNEO": ba_flat + tr_flat,
            "HERBAL_B": eg_flat[:8500],
            "PHARMA_COSMO": eg_flat[8500:13000],
            "STARS": eg_flat[13000:] + tr_flat,
            "OTHER": tr_flat + eg_flat[:2000],
        }

        fols_by_sec_bif = sorted(
            self.b_by_fol.keys(),
            key=lambda f: (self.meta_b[f]["section"], self.meta_b[f]["bifolio"], self.meta_b[f]["leaf"], f),
        )
        self.recipe_paras_by_fol: dict[str, list[list[list[str]]]] = {}
        sec_pos = {k: 0 for k in sec_pools}
        rng_bag = random.Random(SEED + 77777)
        recipe_raw_all: list[str] = []
        for fol in fols_by_sec_bif:
            sec = self.meta_b[fol]["section"]
            ws = sec_pools[sec]
            nw = len(ws)
            f_ps = []
            for p in self.b_by_fol[fol]:
                lens = [len(ln) for ln in p]
                nt = sum(lens)
                pos = sec_pos[sec]
                if pos + nt > nw:
                    pos = 0
                raw_p = list(ws[pos : pos + nt])
                sec_pos[sec] = pos + nt
                recipe_raw_all.extend(raw_p)
                rng_bag.shuffle(raw_p)
                p_lines = []
                idx = 0
                for L in lens:
                    p_lines.append(raw_p[idx : idx + L])
                    idx += L
                f_ps.append(p_lines)
            self.recipe_paras_by_fol[fol] = f_ps

        self.recipe_raw_stream = recipe_raw_all
        self.recipe_raw_types = len(set(recipe_raw_all))
        ttrs = [len(set(recipe_raw_all[i : i + 1000])) / 1000.0 for i in range(0, len(recipe_raw_all) - 999, 1000)]
        self.recipe_raw_ttr1k = statistics.fmean(ttrs) if ttrs else 0.0

        # Lossless 1-to-1 codebook for ALL raw un-folded recipe words into ~700 100%-real B cores
        # Pack top 150 words 1-to-1 (or 2/core), medium words 4/core, rare tail words up to 16/core!
        rc = collections.Counter(recipe_raw_all)
        ranked_r = [w for w, _ in rc.most_common()]
        r_blocks: list[list[str]] = []
        idx = 0
        for _ in range(150):
            if idx < len(ranked_r):
                r_blocks.append([ranked_r[idx]])
                idx += 1
        for _ in range(180):
            if idx < len(ranked_r):
                r_blocks.append(ranked_r[idx : idx + 3])
                idx += 3
        for _ in range(200):
            if idx < len(ranked_r):
                r_blocks.append(ranked_r[idx : idx + 8])
                idx += 8
        while idx < len(ranked_r):
            r_blocks.append(ranked_r[idx : idx + 16])
            idx += 16

        assert len(r_blocks) <= len(self.real_clean_pool), f"Need {len(r_blocks)} cores, have {len(self.real_clean_pool)}"
        self.rec_n_cores = len(r_blocks)
        self.rec_w2ms: dict[str, tuple[str, int]] = {}
        self.rec_ms2w: dict[tuple[str, int], str] = {}
        self.rec_kslots: dict[str, int] = {}
        for bi, chunk in enumerate(r_blocks):
            m = self.real_clean_pool[bi]
            self.rec_kslots[m] = len(chunk)
            for si, w in enumerate(chunk):
                self.rec_w2ms[w] = (m, si)
                self.rec_ms2w[(m, si)] = w

    def _unused_first_perm(self, m: str, used_order: list[str], min_pool: int) -> tuple[str, ...]:
        """
        Deterministic bijection over all 22 canonical endings of core `m` depending ONLY
        on `m` and `used_order` (endings emitted on earlier occurrences of `m` in the same paragraph).
        Zero hidden state; 100% reproducible by the decoder reading left-to-right!
        """
        valid = list(self.valid_e_by_m[m])
        ord_e = self.e_ord_by_m[m]
        if len(valid) < min_pool:
            for en in ord_e:
                if en not in valid:
                    valid.append(en)
                if len(valid) >= min_pool:
                    break
        valid_set = set(valid)
        # Most-recently-used timestamp for LRU ordering among already-used endings
        last_pos: dict[str, int] = {}
        for idx, en in enumerate(used_order):
            last_pos[en] = idx
        unused_valid = [en for en in valid if en not in last_pos]
        used_valid_lru = sorted([en for en in valid if en in last_pos], key=lambda en: last_pos[en])
        tail = [en for en in ord_e if en not in valid_set]
        return tuple(unused_valid + used_valid_lru + tail)

    def _sample_valid_e(self, m: str, used_order: list[str], anti_ex: bool, rng: random.Random) -> str:
        valid = self.valid_e_by_m[m]
        ep = self.e_prob_by_m[m]
        if anti_ex and used_order:
            used_set = set(used_order)
            cands = [en for en in valid if en not in used_set]
            if not cands:
                # All valid endings used: pick least-recently-used valid ending
                last_pos = {en: idx for idx, en in enumerate(used_order)}
                return min(valid, key=lambda en: last_pos.get(en, -1))
        else:
            cands = list(valid)
        wts = [ep[en] for en in cands]
        tot = sum(wts)
        r = rng.random() * tot
        acc = 0.0
        for en, wt in zip(cands, wts):
            acc += wt
            if r <= acc:
                return en
        return cands[-1]

    def _choose_p_l1_seam(
        self,
        m: str,
        en: str,
        l1_prev: str,
        prev_w: str,
        rng: random.Random,
        alpha_seam: float = 2.0,
        temp: float = 0.72,
    ) -> str:
        pl = self.p_logp_by_me.get((m, en), self.p_logp_by_m[m])
        hd = self.m_head[m]
        scored: list[tuple[float, str]] = []
        for pr in w9.P_POOL_A:
            fg = pr if pr != "" else hd
            sc = pl[pr] + alpha_seam * self.pmi_l1.get((l1_prev, fg), 0.0)
            scored.append((sc, pr))
        if prev_w:
            non_aa = [(sc, pr) for sc, pr in scored if (pr + m + en) != prev_w]
            if non_aa:
                scored = non_aa
        max_sc = max(sc for sc, _ in scored)
        wts = [math.exp(max(-20.0, (sc - max_sc) / temp)) for sc, _ in scored]
        tot = sum(wts)
        r = rng.random() * tot
        acc = 0.0
        for (_, pr), wt in zip(scored, wts):
            acc += wt
            if r <= acc:
                return pr
        return scored[-1][1]

    # ------------------------------------------------------------------
    # MODEL 1: ABBREV_2K_FULLSEAM_LOSSY_BOUND (200/200 RT on abbrev stream)
    # ------------------------------------------------------------------
    def enc_abbrev_fullseam(self, para_lines: list[list[str]], seed: int) -> list[list[str]]:
        rng = random.Random(seed)
        out: list[list[str]] = []
        for ln in para_lines:
            row: list[str] = []
            l1_prev = "START"
            prev_w = ""
            for c in ln:
                m, slot = self.abbr_c2ms[c]
                if self.abbr_kslots[m] == 1:
                    en = self._sample_valid_e(m, [], anti_ex=False, rng=rng)
                else:
                    en = self.e_ord_by_m[m][slot]
                pr = self._choose_p_l1_seam(m, en, l1_prev, prev_w, rng)
                tok = pr + m + en
                row.append(tok)
                prev_w = tok
                l1_prev = f"{w9.fine_end(tok)}|{bench_class(tok)}"
            out.append(row)
        return out

    def dec_abbrev_fullseam(self, para_lines: list[list[str]]) -> list[list[str]]:
        out: list[list[str]] = []
        for ln in para_lines:
            row: list[str] = []
            for tok in ln:
                _, m, en = w9.canon_pme_split(tok, "CANON_A")
                if self.abbr_kslots[m] == 1:
                    row.append(self.abbr_ms2c[(m, 0)])
                else:
                    slot = self.e_ord_by_m[m].index(en)
                    row.append(self.abbr_ms2c[(m, slot)])
            out.append(row)
        return out

    # ------------------------------------------------------------------
    # MODEL 2: ABBREV_2K_ANTI_EX_E_REV (200/200 RT on abbrev stream, ZERO HIDDEN STATE)
    # ------------------------------------------------------------------
    def enc_abbrev_anti_ex(self, para_lines: list[list[str]], seed: int) -> list[list[str]]:
        rng = random.Random(seed)
        used_e: dict[str, list[str]] = collections.defaultdict(list)
        out: list[list[str]] = []
        for ln in para_lines:
            row: list[str] = []
            l1_prev = "START"
            prev_w = ""
            for c in ln:
                m, slot = self.abbr_c2ms[c]
                ks = self.abbr_kslots[m]
                if ks == 1:
                    en = self._sample_valid_e(m, used_e[m], anti_ex=True, rng=rng)
                else:
                    perm = self._unused_first_perm(m, used_e[m], min_pool=max(4, ks))
                    en = perm[slot]
                used_e[m].append(en)
                pr = self._choose_p_l1_seam(m, en, l1_prev, prev_w, rng)
                tok = pr + m + en
                row.append(tok)
                prev_w = tok
                l1_prev = f"{w9.fine_end(tok)}|{bench_class(tok)}"
            out.append(row)
        return out

    def dec_abbrev_anti_ex(self, para_lines: list[list[str]]) -> list[list[str]]:
        used_e: dict[str, list[str]] = collections.defaultdict(list)
        out: list[list[str]] = []
        for ln in para_lines:
            row: list[str] = []
            for tok in ln:
                _, m, en = w9.canon_pme_split(tok, "CANON_A")
                ks = self.abbr_kslots[m]
                if ks == 1:
                    row.append(self.abbr_ms2c[(m, 0)])
                else:
                    perm = self._unused_first_perm(m, used_e[m], min_pool=max(4, ks))
                    slot = perm.index(en)
                    row.append(self.abbr_ms2c[(m, slot)])
                used_e[m].append(en)
            out.append(row)
        return out

    # ------------------------------------------------------------------
    # MODEL 3: LOW_TTR_RECIPE_LATIN_RT (200/200 EXACT RT ON UN-FOLDED RAW LATIN RECIPES)
    # ------------------------------------------------------------------
    def enc_recipe_rt(self, para_lines: list[list[str]], seed: int) -> list[list[str]]:
        rng = random.Random(seed)
        used_e: dict[str, list[str]] = collections.defaultdict(list)
        out: list[list[str]] = []
        for ln in para_lines:
            row: list[str] = []
            l1_prev = "START"
            prev_w = ""
            for w in ln:
                m, slot = self.rec_w2ms[w]
                ks = self.rec_kslots[m]
                if ks == 1:
                    en = self._sample_valid_e(m, used_e[m], anti_ex=True, rng=rng)
                else:
                    perm = self._unused_first_perm(m, used_e[m], min_pool=max(4, ks))
                    en = perm[slot]
                used_e[m].append(en)
                pr = self._choose_p_l1_seam(m, en, l1_prev, prev_w, rng)
                tok = pr + m + en
                row.append(tok)
                prev_w = tok
                l1_prev = f"{w9.fine_end(tok)}|{bench_class(tok)}"
            out.append(row)
        return out

    def dec_recipe_rt(self, para_lines: list[list[str]]) -> list[list[str]]:
        used_e: dict[str, list[str]] = collections.defaultdict(list)
        out: list[list[str]] = []
        for ln in para_lines:
            row: list[str] = []
            for tok in ln:
                _, m, en = w9.canon_pme_split(tok, "CANON_A")
                ks = self.rec_kslots[m]
                if ks == 1:
                    row.append(self.rec_ms2w[(m, 0)])
                else:
                    perm = self._unused_first_perm(m, used_e[m], min_pool=max(4, ks))
                    slot = perm.index(en)
                    row.append(self.rec_ms2w[(m, slot)])
                used_e[m].append(en)
            out.append(row)
        return out

    def verify_rt(self, n_msg: int = 200) -> None:
        print("\n=== PART 2 ROUND-TRIP VERIFICATION (200/200 SAMPLES EACH, 0% CANON_A LEAK) ===")
        line_shape = [8, 9, 7, 8, 6]
        n_tok = sum(line_shape)

        def make_msgs(stream: list[str]) -> list[list[list[str]]]:
            msgs = []
            for i in range(n_msg):
                w0 = (i * 43) % (len(stream) - n_tok - 1)
                chunk = stream[w0 : w0 + n_tok]
                para = []
                pos = 0
                for L in line_shape:
                    para.append(chunk[pos : pos + L])
                    pos += L
                msgs.append(para)
            return msgs

        abbr_msgs = make_msgs(self.abbrev_all_stream)
        rec_msgs = make_msgs(self.recipe_raw_stream)

        specs = (
            ("ABBREV_2K_FULLSEAM_LOSSY_BOUND", "LOSSY_ABBREV_BOUND on raw; RT on <=2k stems", abbr_msgs,
             lambda p: self.enc_abbrev_fullseam(p, SEED + 11), self.dec_abbrev_fullseam),
            ("ABBREV_2K_ANTI_EX_E_REV", "LOSSY_ABBREV_BOUND on raw; RT on <=2k stems", abbr_msgs,
             lambda p: self.enc_abbrev_anti_ex(p, SEED + 22), self.dec_abbrev_anti_ex),
            ("LOW_TTR_RECIPE_LATIN_RT", "LOSSLESS RT on UN-FOLDED raw 15th-c Latin recipes", rec_msgs,
             lambda p: self.enc_recipe_rt(p, SEED + 33), self.dec_recipe_rt),
        )
        for name, tag, msgs, enc_fn, dec_fn in specs:
            ok, tot = harness.verify_round_trip(enc_fn, dec_fn, msgs)
            assert ok == tot, f"RT FAILED for {name}: {ok}/{tot}"
            samp = enc_fn(msgs[0])
            flat = [tok for ln in samp for tok in ln]
            for tok in flat:
                pr, m, en = w9.canon_pme_split(tok, "CANON_A")
                assert pr + m + en == w9.unpack_bench_state(tok), f"CANON_A leak on {tok}"
            print(f"  {name:<31}: {ok}/{tot} EXACT RT | 0% CANON_A leak | [{tag}] | sample={flat[:5]}")

    def generate_corpora(self) -> tuple[dict[str, dict[str, list[list[list[str]]]]], dict[str, dict[str, float]]]:
        corps: dict[str, dict[str, list[list[list[str]]]]] = {}
        stats: dict[str, dict[str, float]] = {}
        specs = (
            ("ABBREV_2K_FULLSEAM_LOSSY_BOUND", self.abbrev_paras_by_fol, self.enc_abbrev_fullseam, SEED + 10000),
            ("ABBREV_2K_ANTI_EX_E_REV", self.abbrev_paras_by_fol, self.enc_abbrev_anti_ex, SEED + 20000),
            ("LOW_TTR_RECIPE_LATIN_RT", self.recipe_paras_by_fol, self.enc_recipe_rt, SEED + 30000),
        )
        for name, src_paras, enc_fn, base_seed in specs:
            corp: dict[str, list[list[list[str]]]] = {}
            sc = base_seed
            for fol in sorted(self.b_by_fol):
                f_ps = []
                for p in src_paras[fol]:
                    f_ps.append(enc_fn(p, sc))
                    sc += 1
                corp[fol] = f_ps
            corps[name] = corp
            all_ws = [w for ps in corp.values() for p in ps for ln in p for w in ln]
            all_ms = {w9.core_canon(w) for w in all_ws}
            bare_pct = 100.0 * sum(1 for w in all_ws if w9.canon_pme_split(w, "CANON_A")[0] == "") / max(1, len(all_ws))
            aa_p, aba_p = aa_aba_rates(corp)
            stats[name] = {
                "tokens": len(all_ws),
                "vocab_types": len(set(all_ws)),
                "M_cores": len(all_ms),
                "bare_P_pct": round(bare_pct, 1),
                "AA_pct": round(aa_p, 2),
                "ABA_pct": round(aba_p, 2),
            }
        return corps, stats


def main() -> None:
    t0 = time.time()
    print("=== ASTROLAB LAB W12: CUMULATIVE RESIDUAL ANATOMY (L0..L3), V4_KEEP LAG>=3 DISSECTION & ABBREV/RECIPE LATIN ENCODERS ===")
    w9.run_canonical_unit_tests()

    b_zl, meta_zl = w9.load_b_paras_and_meta("zl")
    b_it, meta_it = w9.load_b_paras_and_meta("it")
    lat_by_tr = w9.load_authentic_latin_by_treatise()
    lat_all = lat_by_tr["egerton"] + lat_by_tr["trotula"] + lat_by_tr["balneis"]
    print(f"Loaded B_ZL={len(b_zl)} fols, B_IT={len(b_it)} fols, authentic 15th-c Latin={len(lat_all)} words")

    # ==================================================================================
    # PART 1A: EXACT CUMULATIVE ATTRIBUTION L0 -> L1 -> L2 -> L3 -> REAL B (ZL & IT)
    # ==================================================================================
    print("\n=== PART 1A: CUMULATIVE MATCHED-MULTISET SURROGATE STACK (L0 -> L1 -> L2 -> L3 -> REAL B, ZERO M->M TABLE) ===")
    tabs_zl = _fit_seam_lr_tables(b_zl)
    tabs_it = _fit_seam_lr_tables(b_it)

    surr_zl: dict[str, dict[str, list[list[list[str]]]]] = {}
    surr_it: dict[str, dict[str, list[list[list[str]]]]] = {}
    for li, lv in enumerate(("L0", "L1", "L2", "L3")):
        surr_zl[lv] = generate_surrogate_level(b_zl, lv, tabs_zl, SEED + 100 + li)
        surr_it[lv] = generate_surrogate_level(b_it, lv, tabs_it, SEED + 200 + li)

    for reading_lbl, b_real, surrs in (("ZL", b_zl, surr_zl), ("IT", b_it, surr_it)):
        print(f"\n  --- Cumulative Attribution Ladder on Currier B ({reading_lbl}) ---", flush=True)
        res_map: dict[str, dict[str, float]] = {}
        for lv in ("L0", "L1", "L2", "L3"):
            res_map[lv] = compute_part1a_quick_metrics(surrs[lv], f"{lv}_{reading_lbl}", n_perm_9w=4)
        res_map["REAL"] = compute_part1a_quick_metrics(b_real, f"REAL_{reading_lbl}", n_perm_9w=10)

        rb = res_map["REAL"]
        print(f"\n  [SUMMARY TABLE — {reading_lbl} CUMULATIVE ATTRIBUTION (% of REAL B)]")
        print("    Level   |    R3 (%B)        | TOP60_MI1_ln (%B) | core_Dir (%B)  | dH(P|M-1) (%B) | coreMI2 (%B)  | dH_w7(sm) | AA%  | EP/PE")
        for lv in ("L0", "L1", "L2", "L3", "REAL"):
            r = res_map[lv]
            p_r3 = 100.0 * r["r3"] / max(1e-6, rb["r3"])
            p_m1 = 100.0 * r["mi1_ln"] / max(1e-6, rb["mi1_ln"])
            p_cd = 100.0 * r["core_dir"] / max(1e-6, rb["core_dir"])
            p_pm = 100.0 * r["dh_pm"] / max(1e-6, rb["dh_pm"])
            p_m2 = 100.0 * r["mi2"] / max(1e-6, rb["mi2"])
            print(
                f"    {lv:<7} | {100.0 * r['r3']:+5.2f}pp ({p_r3:5.1f}%) | "
                f"{r['mi1_ln']:+6.1f}mb ({p_m1:5.1f}%) | "
                f"{r['core_dir']:+5.1f}mb ({p_cd:4.0f}%) | "
                f"{r['dh_pm']:+5.1f}mb ({p_pm:4.0f}%) | "
                f"{r['mi2']:+5.1f}mb ({p_m2:4.0f}%) | "
                f"{r['dh_sm']:+6.1f}mb | {r['aa']:4.2f} | {r['ep']:3.0f}/{r['pe']:2.0f}",
                flush=True,
            )

    print_top20_residual_pairs_above_l3(b_zl, tabs_zl, "ZL", n_rep=4, seed=SEED + 310)
    print_top20_residual_pairs_above_l3(b_it, tabs_it, "IT", n_rep=4, seed=SEED + 320)
    print(f"  [Part 1A finished at {time.time() - t0:.1f}s]", flush=True)

    # ==================================================================================
    # BUILD & VERIFY PART 2 ENCODERS (200/200 EXACT RT, ZERO SAT)
    # ==================================================================================
    lab = W12AbbrevAndRecipeLab(b_zl, meta_zl, lat_by_tr)
    print(
        f"\nPart 2 Latin Input Inventories:\n"
        f"  ABBREV_2K stream: raw 23k types={lab.abbrev_raw_types_23k} -> abbreviated 23k concepts={lab.abbrev_concepts_23k} "
        f"(105k={lab.abbrev_concepts_105k}) mapped onto {lab.abbr_n_cores} 100%-real B cores\n"
        f"  LOW_TTR_RECIPE raw un-folded 23k stream: raw types={lab.recipe_raw_types}, raw TTR1k={lab.recipe_raw_ttr1k:.3f}, "
        f"mapped losslessly onto {lab.rec_n_cores} 100%-real B cores",
        flush=True,
    )
    lab.verify_rt(n_msg=200)
    syn_models, syn_stats = lab.generate_corpora()
    for nm in ("ABBREV_2K_FULLSEAM_LOSSY_BOUND", "ABBREV_2K_ANTI_EX_E_REV", "LOW_TTR_RECIPE_LATIN_RT"):
        print(f"  Generated {nm:<31}: {syn_stats[nm]}", flush=True)

    # ==================================================================================
    # PART 1B: DIRECT FORENSIC DISSECTION OF V4_KEEP LAG>=3 (ZL, IT + CALIBRATED PLANT)
    # ==================================================================================
    print("\n=== PART 1B: FORENSIC DISSECTION OF V4_KEEP LAG>=3 ACTIVE ENDING AVOIDANCE & PREDICTORS (200x NULL) ===", flush=True)
    dissect_v4_keep_lag3_active_avoidance(b_zl, meta_zl, "REAL_CURRIER_B_ZL", n_perm=200, seed=SEED + 601)
    dissect_v4_keep_lag3_active_avoidance(b_it, meta_it, "REAL_CURRIER_B_IT", n_perm=200, seed=SEED + 602)
    dissect_v4_keep_lag3_active_avoidance(
        syn_models["ABBREV_2K_FULLSEAM_LOSSY_BOUND"], meta_zl, "CTRL_ABBREV_FULLSEAM", n_perm=200, seed=SEED + 603
    )
    dissect_v4_keep_lag3_active_avoidance(
        syn_models["ABBREV_2K_ANTI_EX_E_REV"], meta_zl, "PLANT_ABBREV_ANTI_EX_E", n_perm=200, seed=SEED + 604
    )
    print(f"  [Part 1B finished at {time.time() - t0:.1f}s]", flush=True)

    # ==================================================================================
    # PART 2: COMPLETE 18-METRIC SCORECARD ON REAL B (ZL/IT) + L0..L3 (ZL) + 3 ENCODERS
    # (REAL B & L0..L3 9-wall / cryptanalytic / ODD->EVEN already computed in Part 1A!)
    # ==================================================================================
    syn_eval = (
        ("ABBREV_2K_FULLSEAM_LOSSY", syn_models["ABBREV_2K_FULLSEAM_LOSSY_BOUND"], meta_zl),
        ("ABBREV_2K_ANTI_EX_E_REV", syn_models["ABBREV_2K_ANTI_EX_E_REV"], meta_zl),
        ("LOW_TTR_RECIPE_LATIN_RT", syn_models["LOW_TTR_RECIPE_LATIN_RT"], meta_zl),
    )
    eval_corpora = (
        ("REAL_CURRIER_B_ZL", b_zl, meta_zl),
        ("REAL_CURRIER_B_IT", b_it, meta_it),
        ("L0_1G_SEAM_NO_AA", surr_zl["L0"], meta_zl),
        ("L1_FINE_BENCH", surr_zl["L1"], meta_zl),
        ("L2_LINE_ZONE", surr_zl["L2"], meta_zl),
        ("L3_SOFT_PARTICLES", surr_zl["L3"], meta_zl),
    ) + syn_eval

    print("\n=== PART 2.1: 9-WALL ENVELOPE, CRYPTANALYTIC & ODD->EVEN FOR THE 3 PART-2 ENCODERS ===", flush=True)
    for cname, corp, _ in syn_eval:
        res_s = compute_part1a_quick_metrics(corp, cname, n_perm_9w=10)
        print(
            f"    -> {cname:<26} | dH(P_t | M_{{t-1}})={res_s['dh_pm']:+5.1f}mb | "
            f"AA={res_s['aa']:.2f}% ABA={res_s['aba']:.2f}%",
            flush=True,
        )
    print(f"  [Part 2.1 finished at {time.time() - t0:.1f}s]", flush=True)

    print("\n=== PART 2.2: em-seam-strict-first-glyph-wall & FWD/BWD ANATOMY ===", flush=True)
    for cname, corp, _ in eval_corpora:
        w9.dissect_em_seam_anatomy(corp, cname, print_drivers=False)
    print(f"  [Part 2.2 finished at {time.time() - t0:.1f}s]", flush=True)

    print("\n=== PART 2.3: PER-CORE P <-> E | M COUPLING & ENDING ENTROPY ===", flush=True)
    for cname, corp, _ in eval_corpora:
        w9.eval_pem_coupling(corp, cname)

    print("\n=== PART 2.4: CANONICAL (CANON_A) BODY_ONLY LAG>=3 V0 -> V4 & 4-WAY PROFILE ===", flush=True)
    pme_cache: dict[str, tuple] = {}
    for cname, corp, _ in eval_corpora:
        pm, vm, ks = w9.build_pme_and_keep_sets(corp)
        pme_cache[cname] = (pm, vm, ks)
        np_lag = 15 if cname.startswith("L") and cname[1].isdigit() else 25
        w9.eval_canon_v0_v4_lag3(corp, pm, vm, ks, cname, n_perm=np_lag)
    print(f"  [Part 2.4 finished at {time.time() - t0:.1f}s]", flush=True)

    print("\n=== PART 2.5: CANONICAL (CANON_A) 6-LEVEL SPATIAL SCALE LADDER (S1..S6, BODY_ONLY) ===", flush=True)
    for cname, corp, meta in eval_corpora:
        pm, vm, ks = pme_cache[cname]
        w9.print_spatial_ladder(f"{cname} CANON_A", w9.compute_spatial_scale_ladder(corp, meta, pm, vm, ks, True))
    print(f"  [Part 2.5 finished at {time.time() - t0:.1f}s]", flush=True)

    print("\n=== PART 2.6: SPLIT PPMI-SVD (BOTH / LEFT / RIGHT, RANK 16 vs CHAIN_WORDS) ===", flush=True)
    for cname, corp, _ in eval_corpora:
        nc = 2 if cname.startswith("L") and cname[1].isdigit() else 3
        w9.eval_stress_a_split_ppmi_svd(corp, cname, n_chain=nc)
    print(f"  [Part 2.6 finished at {time.time() - t0:.1f}s]", flush=True)

    print(f"\nDone in {time.time() - t0:.1f}s.", flush=True)


if __name__ == "__main__":
    main()
