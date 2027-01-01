#!/usr/bin/env python3
"""
W14: Forensic Lag-1..4 Bench (ch/sh) <-> Gallows (k/t/qo) Oscillation & L4b -> L5a -> L5b
Surrogates (ZL & IT, CANON_A, ZERO Full M->M Table), plus 3 Reversible (200/200 RT, ZERO SAT)
Narrow ~1-Bit (N_eff ~ 2.0-2.3) Independent E|M + Active Top-40 Bench <-> Gallows Oscillation
15th-Century Latin Encoders on the Complete 19-Metric Currier B Scorecard.
"""

from __future__ import annotations

import collections
import importlib.util
import math
import random
import sys
import time
from pathlib import Path

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
if str(LAB) not in sys.path:
    sys.path.insert(0, str(LAB))

W9_DIR = LAB / "runs" / "neon_astrolab" / "2027-01-01_em_seam_anatomy_and_chain_pme"
if str(W9_DIR) not in sys.path:
    sys.path.insert(0, str(W9_DIR))

import machine as w9

_W12_PATH = LAB / "runs" / "neon_astrolab" / "2027-01-01_residual_anatomy_and_abbrev_latin" / "machine.py"
_w12_spec = importlib.util.spec_from_file_location("w12_mod", str(_W12_PATH))
assert _w12_spec is not None and _w12_spec.loader is not None
w12 = importlib.util.module_from_spec(_w12_spec)
_w12_spec.loader.exec_module(w12)

_W13_PATH = LAB / "runs" / "neon_astrolab" / "2027-01-01_l4_para_null_and_dual_channel_me" / "machine.py"
_w13_spec = importlib.util.spec_from_file_location("w13_mod", str(_W13_PATH))
assert _w13_spec is not None and _w13_spec.loader is not None
w13 = importlib.util.module_from_spec(_w13_spec)
_w13_spec.loader.exec_module(w13)

SEED = 20270101 + 1414


# ======================================================================================
# PART 1A: FORENSIC BENCH (ch/sh) <-> GALLOWS (k/t / qo+k/t) LAG-1..4 AUTOCORRELATION
# ======================================================================================

def bg_class_strict(w: str) -> str:
    """
    Canonical CANON_A binary Bench vs Gallows classifier:
      - 'B': core M in {'ch', 'sh'}
      - 'G': core M in {'k', 't'} or prefix P == 'qo'
      - 'O': all other words
    """
    pr, m, _ = w9.canon_pme_split(w, "CANON_A")
    if m in ("ch", "sh"):
        return "B"
    if m in ("k", "t") or pr == "qo":
        return "G"
    return "O"


def bg_class_broad(w: str) -> str:
    """
    Broad CANON_A Bench vs Gallows classifier:
      - 'B': bench-headed core M starting with 'ch'/'sh' and free of gallows k/t/p/f
      - 'G': any core M containing 'k'/'t' or prefix P == 'qo'
      - 'O': all other words
    """
    pr, m, _ = w9.canon_pme_split(w, "CANON_A")
    if m.startswith(("ch", "sh")) and not any(g in m for g in "ktpf"):
        return "B"
    if any(g in m for g in "kt") or pr == "qo":
        return "G"
    return "O"


def build_bg_map(corp: dict[str, list[list[list[str]]]], mode: str = "strict") -> dict[str, str]:
    fn = bg_class_strict if mode == "strict" else bg_class_broad
    vocab = {w for ps in corp.values() for p in ps for ln in p for w in ln}
    return {w: fn(w) for w in vocab}


def compute_bg_lag_profile(
    corp: dict[str, list[list[list[str]]]],
    w2bg: dict[str, str],
    body_only: bool = True,
    compressed_bg: bool = False,
    fol_subset: set[str] | None = None,
) -> dict[int, dict[str, float]]:
    """
    Exact lag-1..4 binary (Bench vs Gallows) signed autocorrelation r(lag),
    log-odds ratio LOR(lag), and P(same) strictly inside lines.
    If compressed_bg=True, drops 'O' tokens inside each line first to test
    word-step parity vs next-BG-token alternation.
    """
    counts = {lag: [0, 0, 0, 0] for lag in (1, 2, 3, 4)}
    for fol, ps in corp.items():
        if fol_subset is not None and fol not in fol_subset:
            continue
        for p in ps:
            for ln in p:
                seq = ln[1:-1] if (body_only and len(ln) > 2) else ([] if body_only else ln)
                if not seq:
                    continue
                cs = [w2bg[w] for w in seq]
                if compressed_bg:
                    cs = [c for c in cs if c != "O"]
                L = len(cs)
                for lag in (1, 2, 3, 4):
                    if L <= lag:
                        continue
                    c_arr = counts[lag]
                    for i in range(L - lag):
                        a, b = cs[i], cs[i + lag]
                        if a == "O" or b == "O":
                            continue
                        if a == "B":
                            if b == "B":
                                c_arr[0] += 1
                            else:
                                c_arr[1] += 1
                        else:
                            if b == "B":
                                c_arr[2] += 1
                            else:
                                c_arr[3] += 1

    out: dict[int, dict[str, float]] = {}
    for lag, (bb, bg, gb, gg) in counts.items():
        n = bb + bg + gb + gg
        if n < 10:
            out[lag] = {"r": 0.0, "lor": 0.0, "psame": 0.0, "n": float(n)}
            continue
        p1 = (bb + bg) / n
        p2 = (bb + gb) / n
        cov = (bb / n) - p1 * p2
        den = math.sqrt(max(1e-12, p1 * (1.0 - p1) * p2 * (1.0 - p2)))
        r = cov / den
        lor = math.log(((bb + 0.5) * (gg + 0.5)) / ((bg + 0.5) * (gb + 0.5)))
        psame = (bb + gg) / n
        out[lag] = {"r": r, "lor": lor, "psame": psame, "n": float(n)}
    return out


def compute_3state_markov_bg_prediction(
    corp: dict[str, list[list[list[str]]]],
    w2bg: dict[str, str],
    body_only: bool = True,
) -> dict[int, float]:
    """
    Exact 3-state {B, G, O} 1st-order Markov chain prediction for lag-1..4 binary
    r(k) conditioned on both endpoints in {B, G}, ruling out 'O' interleaving as an
    artifact explaining lag-2/lag-4 rebounds.
    """
    idx = {"B": 0, "G": 1, "O": 2}
    mat = [[0.0, 0.0, 0.0] for _ in range(3)]
    pi = [0.0, 0.0, 0.0]
    for ps in corp.values():
        for p in ps:
            for ln in p:
                seq = ln[1:-1] if (body_only and len(ln) > 2) else ([] if body_only else ln)
                cs = [idx[w2bg[w]] for w in seq]
                for c in cs:
                    pi[c] += 1.0
                for i in range(len(cs) - 1):
                    mat[cs[i]][cs[i + 1]] += 1.0
    tot_pi = max(1.0, sum(pi))
    pi = [x / tot_pi for x in pi]
    T = []
    for row in mat:
        s = max(1.0, sum(row))
        T.append([x / s for x in row])

    def mmul(A: list[list[float]], B: list[list[float]]) -> list[list[float]]:
        return [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]

    Tk = T
    out: dict[int, float] = {}
    for lag in (1, 2, 3, 4):
        if lag > 1:
            Tk = mmul(Tk, T)
        bb = pi[0] * Tk[0][0]
        bg = pi[0] * Tk[0][1]
        gb = pi[1] * Tk[1][0]
        gg = pi[1] * Tk[1][1]
        n = max(1e-12, bb + bg + gb + gg)
        p1 = (bb + bg) / n
        p2 = (bb + gb) / n
        cov = (bb / n) - p1 * p2
        den = math.sqrt(max(1e-12, p1 * (1.0 - p1) * p2 * (1.0 - p2)))
        out[lag] = cov / den
    return out


def compute_shuf_line_bg_null(
    corp: dict[str, list[list[list[str]]]],
    w2bg: dict[str, str],
    body_only: bool = True,
    compressed_bg: bool = False,
    fol_subset: set[str] | None = None,
    n_rep: int = 30,
    seed: int = SEED + 11,
) -> dict[int, dict[str, float]]:
    rng = random.Random(seed)
    lines: list[list[str]] = []
    for fol in sorted(corp):
        if fol_subset is not None and fol not in fol_subset:
            continue
        for p in corp[fol]:
            for ln in p:
                seq = ln[1:-1] if (body_only and len(ln) > 2) else ([] if body_only else ln)
                if seq:
                    cs = [w2bg[w] for w in seq]
                    if compressed_bg:
                        cs = [c for c in cs if c != "O"]
                    if len(cs) >= 2:
                        lines.append(cs)

    acc_r = {lag: 0.0 for lag in (1, 2, 3, 4)}
    acc_lor = {lag: 0.0 for lag in (1, 2, 3, 4)}
    for _ in range(n_rep):
        counts = {lag: [0, 0, 0, 0] for lag in (1, 2, 3, 4)}
        for cs in lines:
            c2 = list(cs)
            rng.shuffle(c2)
            L = len(c2)
            for lag in (1, 2, 3, 4):
                if L <= lag:
                    continue
                c_arr = counts[lag]
                for i in range(L - lag):
                    a, b = c2[i], c2[i + lag]
                    if a == "O" or b == "O":
                        continue
                    if a == "B":
                        if b == "B":
                            c_arr[0] += 1
                        else:
                            c_arr[1] += 1
                    else:
                        if b == "B":
                            c_arr[2] += 1
                        else:
                            c_arr[3] += 1
        for lag, (bb, bg, gb, gg) in counts.items():
            n = bb + bg + gb + gg
            if n < 10:
                continue
            p1 = (bb + bg) / n
            p2 = (bb + gb) / n
            cov = (bb / n) - p1 * p2
            den = math.sqrt(max(1e-12, p1 * (1.0 - p1) * p2 * (1.0 - p2)))
            acc_r[lag] += (cov / den) / n_rep
            acc_lor[lag] += math.log(((bb + 0.5) * (gg + 0.5)) / ((bg + 0.5) * (gb + 0.5))) / n_rep

    return {lag: {"r": acc_r[lag], "lor": acc_lor[lag]} for lag in (1, 2, 3, 4)}


def report_part1a_autocorr(
    b_real: dict[str, list[list[list[str]]]],
    meta: dict[str, dict[str, str]],
    l4b_list: list[dict[str, list[list[list[str]]]]],
    rlbl: str,
) -> None:
    print(f"\n  === PART 1A: BENCH (ch/sh) <-> GALLOWS (k/t/qo) LAG-1..4 AUTOCORRELATION ({rlbl}) ===", flush=True)
    for mode in ("strict", "broad"):
        w2bg = build_bg_map(b_real, mode)
        for scope_lbl, body_only, comp in (
            ("BODY_ONLY", True, False),
            ("ALL_LINE ", False, False),
            ("BODY_BG_COMP", True, True),
        ):
            if mode == "broad" and comp:
                continue
            obs = compute_bg_lag_profile(b_real, w2bg, body_only=body_only, compressed_bg=comp)
            sh = compute_shuf_line_bg_null(b_real, w2bg, body_only=body_only, compressed_bg=comp, n_rep=30)
            l4_r = {lag: 0.0 for lag in (1, 2, 3, 4)}
            l4_lor = {lag: 0.0 for lag in (1, 2, 3, 4)}
            for sc in l4b_list:
                st = compute_bg_lag_profile(sc, w2bg, body_only=body_only, compressed_bg=comp)
                for lag in (1, 2, 3, 4):
                    l4_r[lag] += st[lag]["r"] / len(l4b_list)
                    l4_lor[lag] += st[lag]["lor"] / len(l4b_list)

            r1_net_sh = obs[1]["r"] - sh[1]["r"]
            r1_net_l4 = obs[1]["r"] - l4_r[1]
            m3 = compute_3state_markov_bg_prediction(b_real, w2bg, body_only=body_only) if not comp else None
            print(f"    [{mode.upper():6s} | {scope_lbl}] (n_L1={int(obs[1]['n'])}, n_L2={int(obs[2]['n'])}, n_L4={int(obs[4]['n'])})")
            for lag in (1, 2, 3, 4):
                ro = obs[lag]["r"]
                lo = obs[lag]["lor"]
                ns = ro - sh[lag]["r"]
                nl = ro - l4_r[lag]
                mk_sh = r1_net_sh ** lag
                mk_l4 = r1_net_l4 ** lag
                m3_str = f" | 3stMk={m3[lag]:+.4f}" if m3 is not None else ""
                print(
                    f"      lag={lag}: r={ro:+.4f} (LOR={lo:+.3f}) | shuf={sh[lag]['r']:+.4f} netSh={ns:+.4f} "
                    f"(r1^k={mk_sh:+.4f}) | L4b={l4_r[lag]:+.4f} netL4={nl:+.4f} (r1^k={mk_l4:+.4f}){m3_str}"
                )

    # Stratification by Section and Davis Hand (STRICT, BODY_ONLY)
    w2bg_s = build_bg_map(b_real, "strict")
    print(f"    --- Stratification by Section & Davis Hand ({rlbl}, STRICT BODY_ONLY, net vs 20x line-shuf & 5x L4b) ---")
    strata: list[tuple[str, set[str]]] = []
    for sec in ("BALNEO", "STARS", "HERBAL_B", "PHARMA_COSMO"):
        fs = {f for f, m in meta.items() if m.get("section") == sec}
        if fs:
            strata.append((f"SEC:{sec}", fs))
    for hd in ("H1", "H2", "H3", "H4", "H5"):
        fs = {f for f, m in meta.items() if m.get("hand") == hd}
        if len(fs) >= 2:
            strata.append((f"HAND:{hd}", fs))

    for slbl, fs in strata:
        obs = compute_bg_lag_profile(b_real, w2bg_s, body_only=True, fol_subset=fs)
        sh = compute_shuf_line_bg_null(b_real, w2bg_s, body_only=True, fol_subset=fs, n_rep=20)
        l4_r = {lag: 0.0 for lag in (1, 2, 3, 4)}
        for sc in l4b_list:
            st = compute_bg_lag_profile(sc, w2bg_s, body_only=True, fol_subset=fs)
            for lag in (1, 2, 3, 4):
                l4_r[lag] += st[lag]["r"] / len(l4b_list)
        parts = []
        for lag in (1, 2, 3, 4):
            parts.append(
                f"L{lag}:{obs[lag]['r']:+.3f}(nSh{obs[lag]['r']-sh[lag]['r']:+.3f}/nL4{obs[lag]['r']-l4_r[lag]:+.3f})"
            )
        print(f"      {slbl:<16} (n1={int(obs[1]['n']):4d}) | " + " | ".join(parts), flush=True)


# ======================================================================================
# PART 1B: CUMULATIVE SURROGATE LAYERS L4b -> L5a -> L5b (ZERO FULL M->M TABLE!)
# ======================================================================================

def generate_para_l5(
    b_by_fol: dict[str, list[list[list[str]]]],
    tables: tuple,
    aa_mult: float,
    w2bg: dict[str, str],
    w2m: dict[str, str],
    osc_w: float = 1.0,
    line_local_tpch: bool = False,
    tpch_w: float = 1.0,
    seed: int = SEED + 200,
) -> dict[str, list[list[list[str]]]]:
    """
    Cumulative paragraph-multiset surrogate with ZERO full M_{t-1} -> M_t bigram table:
      - L4b: osc_w=1.0, line_local_tpch=False, tpch_w=1.0
      - L5a: L4b + 1-scalar 2-state Bench<->Gallows oscillation weight (osc_w > 1 boosts B<->G, damps B->B/G->G)
      - L5b: L5a + line-local t/pch clustering (preserving each line's own t/pch units + 1-scalar t->t/pch->pch stickiness tpch_w)
    Preserves exact paragraph multiset, exact line lengths, L1 (fineE22, bench) seam,
    LINE_ZONE, and frozen len<=3 particles.
    """
    w2fg, _, w2l1, _, lr_l1 = tables
    rng = random.Random(seed)
    out: dict[str, list[list[list[str]]]] = {}

    for fol in sorted(b_by_fol):
        new_ps: list[list[list[str]]] = []
        for p in b_by_fol[fol]:
            pools: dict[tuple, dict[str, list[tuple[str, ...]]]] = collections.defaultdict(
                lambda: collections.defaultdict(list)
            )
            p_bp: list[list[tuple]] = []
            for li, ln in enumerate(p):
                L = len(ln)
                ln_bp: list[tuple] = []
                i = 0
                while i < L:
                    if i + 1 < L and len(ln[i]) <= 3:
                        unit: tuple[str, ...] = (ln[i], ln[i + 1])
                        ulen = 2
                        z = w12.line_zone(i, L)
                        i += 2
                    else:
                        unit = (ln[i],)
                        ulen = 1
                        z = w12.line_zone(i, L)
                        i += 1
                    is_tpch = line_local_tpch and (w2m[unit[0]] in ("t", "pch") or (ulen == 2 and w2m[unit[1]] in ("t", "pch")))
                    pk = (z, ulen, li if is_tpch else -1)
                    pools[pk][w2fg[unit[0]]].append(unit)
                    ln_bp.append(pk)
                p_bp.append(ln_bp)

            act: dict[tuple, list[str]] = {}
            for pk, bkts in pools.items():
                for lst in bkts.values():
                    rng.shuffle(lst)
                act[pk] = [fg for fg, lst in bkts.items() if lst]

            new_p: list[list[str]] = []
            for ln_bp in p_bp:
                row: list[str] = []
                st_prev = "START"
                prev_w = ""
                prev_bg = "O"
                prev_m = ""
                for pk in ln_bp:
                    bkts = pools[pk]
                    af = act[pk]
                    lr_st = lr_l1.get(st_prev, lr_l1["START"])

                    # Evaluate candidate units grouped by fg using ONLY 1-scalar osc_w, 1-scalar tpch_w, aa_mult, and L1 seam
                    fg_items: list[tuple[str, list[float], float]] = []
                    for fg in af:
                        lst = bkts[fg]
                        if not lst:
                            continue
                        base_lr = lr_st.get(fg, 1.0)
                        u_wts: list[float] = []
                        tot_u = 0.0
                        for u in lst:
                            u0 = u[0]
                            w_mult = 1.0
                            if prev_w and u0 == prev_w:
                                if aa_mult == 0.0:
                                    w_mult = 0.0
                                else:
                                    w_mult *= aa_mult
                            if w_mult > 0.0:
                                if osc_w != 1.0 and prev_bg in ("B", "G"):
                                    cbg = w2bg[u0]
                                    if cbg == "B" or cbg == "G":
                                        w_mult *= osc_w if cbg != prev_bg else (1.0 / osc_w)
                                if tpch_w != 1.0 and prev_m in ("t", "pch"):
                                    if w2m[u0] == prev_m:
                                        w_mult *= tpch_w
                            wt = base_lr * w_mult
                            u_wts.append(wt)
                            tot_u += wt
                        if tot_u > 0.0:
                            fg_items.append((fg, u_wts, tot_u))

                    if not fg_items:
                        for fg in af:
                            lst = bkts[fg]
                            if lst:
                                base_lr = lr_st.get(fg, 1.0)
                                u_wts = [base_lr] * len(lst)
                                fg_items.append((fg, u_wts, base_lr * len(lst)))

                    r = rng.random() * sum(x[2] for x in fg_items)
                    acc = 0.0
                    chosen_fg, chosen_wts, chosen_tot = fg_items[-1]
                    for item in fg_items:
                        acc += item[2]
                        if r <= acc:
                            chosen_fg, chosen_wts, chosen_tot = item
                            break

                    lst = bkts[chosen_fg]
                    r2 = rng.random() * chosen_tot
                    acc2 = 0.0
                    pick_i = len(lst) - 1
                    for idx_u, wt in enumerate(chosen_wts):
                        acc2 += wt
                        if r2 <= acc2:
                            pick_i = idx_u
                            break
                    lst[pick_i], lst[-1] = lst[-1], lst[pick_i]
                    unit = lst.pop()
                    if not lst:
                        af.remove(chosen_fg)
                    row.extend(unit)
                    prev_w = unit[-1]
                    st_prev = w2l1[prev_w]
                    prev_bg = w2bg[prev_w]
                    prev_m = w2m[prev_w]
                new_p.append(row)

            orig_pc = collections.Counter(w for ln in p for w in ln)
            new_pc = collections.Counter(w for ln in new_p for w in ln)
            assert orig_pc == new_pc, f"Paragraph multiset mismatch in L5 on {fol}"
            new_ps.append(new_p)
        out[fol] = new_ps
    return out


def calibrate_l5_scalars(
    b_by_fol: dict[str, list[list[list[str]]]],
    tables: tuple,
    aa_mult: float,
    w2bg: dict[str, str],
    w2m: dict[str, str],
    seed: int,
) -> tuple[float, float]:
    """
    Calibrates the 1-scalar osc_w (matching real B's lag-1 binary LOR(1) on BODY_ONLY)
    and 1-scalar tpch_w (matching real B's adjacent (t,t) count) with ZERO full M->M table.
    """
    obs_lor1 = compute_bg_lag_profile(b_by_fol, w2bg, body_only=True)[1]["lor"]
    best_osc = 1.45
    best_err = 1e9
    for cand in (1.20, 1.30, 1.45):
        sc = generate_para_l5(b_by_fol, tables, aa_mult, w2bg, w2m, osc_w=cand, seed=seed + int(cand * 100))
        lor1 = compute_bg_lag_profile(sc, w2bg, body_only=True)[1]["lor"]
        err = abs(lor1 - obs_lor1)
        if err < best_err:
            best_err = err
            best_osc = cand

    def count_tt(corp: dict[str, list[list[list[str]]]]) -> int:
        return sum(
            1
            for ps in corp.values()
            for p in ps
            for ln in p
            for i in range(len(ln) - 1)
            if w2m[ln[i]] == "t" and w2m[ln[i + 1]] == "t"
        )

    obs_tt = count_tt(b_by_fol)
    best_tpch = 2.0
    best_terr = 1e9
    for cand_t in (1.5, 2.0, 2.5):
        sc = generate_para_l5(
            b_by_fol, tables, aa_mult, w2bg, w2m,
            osc_w=best_osc, line_local_tpch=True, tpch_w=cand_t,
            seed=seed + 500 + int(cand_t * 100),
        )
        tt = count_tt(sc)
        err = abs(tt - obs_tt)
        if err < best_terr:
            best_terr = err
            best_tpch = cand_t
    return best_osc, best_tpch


def print_top10_residual_above_l5b(
    b_by_fol: dict[str, list[list[list[str]]]],
    tables: tuple,
    aa_mult: float,
    w2bg: dict[str, str],
    w2m: dict[str, str],
    osc_w: float,
    tpch_w: float,
    label: str,
    n_rep: int = 5,
    seed: int = SEED + 400,
) -> None:
    def count_bg(corp: dict[str, list[list[list[str]]]]) -> tuple[collections.Counter, collections.Counter, int]:
        wb: collections.Counter[tuple[str, str]] = collections.Counter()
        mb: collections.Counter[tuple[str, str]] = collections.Counter()
        tot = 0
        for ps in corp.values():
            for p in ps:
                for ln in p:
                    for i in range(len(ln) - 1):
                        w1, w2 = ln[i], ln[i + 1]
                        wb[(w1, w2)] += 1
                        mb[(w2m[w1], w2m[w2])] += 1
                        tot += 1
        return wb, mb, tot

    obs_wb, obs_mb, tot = count_bg(b_by_fol)
    l5_wb: collections.Counter[tuple[str, str]] = collections.Counter()
    l5_mb: collections.Counter[tuple[str, str]] = collections.Counter()
    for r in range(n_rep):
        s5 = generate_para_l5(
            b_by_fol, tables, aa_mult, w2bg, w2m,
            osc_w=osc_w, line_local_tpch=True, tpch_w=tpch_w, seed=seed + r,
        )
        wb_r, mb_r, _ = count_bg(s5)
        l5_wb.update(wb_r)
        l5_mb.update(mb_r)

    m_rows = []
    for pair, obs in obs_mb.items():
        exp = l5_mb[pair] / n_rep
        ex = obs - exp
        if obs >= 5 and ex > 0:
            m_rows.append((ex, obs, exp, obs / max(0.2, exp), pair))
    m_rows.sort(reverse=True)

    w_rows = []
    for pair, obs in obs_wb.items():
        exp = l5_wb[pair] / n_rep
        ex = obs - exp
        if obs >= 4 and ex > 0:
            w_rows.append((ex, obs, exp, obs / max(0.2, exp), pair))
    w_rows.sort(reverse=True)

    print(
        f"\n  [TOP-10 REMAINING RESIDUAL PAIRS ABOVE L5b ({n_rep}x L5b mean, osc_w={osc_w:.2f}, tpch_w={tpch_w:.2f}): {label}] (adj={tot})"
    )
    print("    --- Top-10 (M_{t-1}, M_t) core bigrams above L5b ---")
    for rank, (ex, obs, exp, rat, (m1, m2)) in enumerate(m_rows[:10], 1):
        print(f"    {rank:2d}. ({m1:<10}, {m2:<10}) | obs={obs:4d}  L5b={exp:5.1f}  excess={ex:+6.1f}  ratio={rat:5.2f}x")
    print("    --- Top-10 (w_{t-1}, w_t) word bigrams above L5b ---")
    for rank, (ex, obs, exp, rat, (w1, w2)) in enumerate(w_rows[:10], 1):
        print(f"    {rank:2d}. ({w1:<12}, {w2:<12}) | obs={obs:4d}  L5b={exp:5.1f}  excess={ex:+6.1f}  ratio={rat:5.2f}x")


# ======================================================================================
# PART 2: 3 REVERSIBLE (200/200 RT, ZERO SAT) NARROW ~1-BIT E|M + ACTIVE TOP-40
#         BENCH <-> GALLOWS OSCILLATION AUTHENTIC 15th-CENTURY LATIN ENCODERS
# ======================================================================================

LATIN_SUFS: tuple[str, ...] = tuple(sorted([
    "ionibus", "ationis", "ationem", "atione", "ibus", "orum", "arum", "erunt", "antur", "entur",
    "untur", "tur", "tis", "mus", "nt", "ns", "is", "us", "um", "am", "em", "ae", "as", "es", "os",
    "it", "at", "et", "ut", "re", "ri", "te", "to", "ta", "ti", "do", "da", "de", "di", "ia", "io",
    "a", "e", "i", "o", "u", "s", "t", "m", "n", "r",
], key=lambda x: (-len(x), x)))

LATIN_PREFS: tuple[str, ...] = tuple(sorted([
    "contra", "super", "inter", "con", "per", "pro", "sub", "pre", "dis", "in", "de", "re", "ex", "ad", "ab",
], key=lambda x: (-len(x), x)))


class W14NarrowEOscLab:
    """
    3 reversible (200/200 EXACT RT, ZERO SAT, 0% CANON_A leak, 100%-real B cores) encoders
    over authentic bifolio-ordered 15th-century Latin (Egerton 747, Trotula, De Balneis),
    directly repairing W13's failures (NO static top-40 lock; NO 22-way E_t; active L1 seam
    + Bench<->Gallows oscillation across ALL words including top-40; narrow K_E=2..3 E|M):
      1. NARROW_1BIT_E_ABBREV_OSC (explicitly LOSSY_ABBREV_BOUND on raw Latin; 200/200 RT
         on ~1,750 abbreviated stems + 1-bit independent 2nd-stream E):
         Top-64 abbreviated stems (including all top-40) carry paired (Bench, Gallows)
         cores driven by active 2-state B<->G oscillation; K_E=2 (exact 1-bit, N_eff~2.0)
         independent 2nd-half-folio E|M; active L1 fineE22 x bench seam across ALL words.
      2. NARROW_1BIT_E_ALT_2DISC_RT (LOSSLESS 200/200 RT on RAW authentic 15th-c Latin):
         Physical 2-alternating-disc wheel (Disc B = Bench-core bank <-> Disc G = Gallows-core
         bank) alternating strictly on every non-particle step (top-16 Latin particles on
         clean Other cores); top-72 words write 1-token on active disc with K_E=2 (1-bit)
         independent E|M; rarer raw words write 2 alternating tokens (B->G or G->B) with
         K_E<=3 everywhere; active L1 seam across ALL words.
      3. NARROW_1BIT_E_MORPHEME_OSC_RT (LOSSLESS 200/200 RT on RAW authentic 15th-c Latin):
         Lossless compact Latin morpheme/root stream (855 productive units, 100% exact RT on
         all 105,353 raw Latin words), bypassing the 5,374-word-type floor WITHOUT lossy
         abbreviation; top-64 morphemes carry paired (Bench, Gallows) oscillation doublets;
         narrow ~1.1-bit (K_E=3, N_eff~2.3) independent E|M; active L1 seam across ALL words.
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
        self.lat_counts_105k = collections.Counter(self.all_lat_words)

        self._fit_b_tables(b_by_fol)
        self._build_morpheme_tokenizer()
        self._build_authentic_latin_streams()
        self._build_enc1_codebook()
        self._build_enc2_codebook()
        self._build_enc3_codebook()

    def _fit_b_tables(self, b_by_fol: dict[str, list[list[list[str]]]]) -> None:
        p_glob: collections.Counter[str] = collections.Counter()
        e_glob: collections.Counter[str] = collections.Counter()
        p_by_m: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        p_by_me: dict[tuple[str, str], collections.Counter[str]] = collections.defaultdict(collections.Counter)
        e_by_m: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        m_counts: collections.Counter[str] = collections.Counter()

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
                        l1 = f"{fe}|{w12.bench_class(w)}"

        self.b_m_counts = m_counts
        p_tot = float(sum(p_glob.values()))
        e_tot = float(sum(e_glob.values()))
        self.p_glob_prob = {pr: (p_glob[pr] + 1.0) / (p_tot + len(w9.P_POOL_A)) for pr in w9.P_POOL_A}
        self.e_glob_prob = {en: (e_glob[en] + 1.0) / (e_tot + len(w9.CANON_ENDS_STR)) for en in w9.CANON_ENDS_STR}

        self.p_logp_by_m: dict[str, dict[str, float]] = {}
        self.p_logp_by_me: dict[tuple[str, str], dict[str, float]] = {}
        self.e_ord_by_m: dict[str, tuple[str, ...]] = {}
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
            self.e_ord_by_m[m] = tuple(
                sorted(w9.CANON_ENDS_STR, key=lambda en: (-ep[en], w9.CANON_ENDS_STR.index(en)))
            )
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

        # 100%-real Currier B cores with 0% CANON_A boundary leak across ALL 8x22 combos
        clean_all = w9.build_clean_canon_m_pool(b_by_fol, 2000)
        self.real_clean_pool: list[str] = [m for m in clean_all if m in m_counts]
        self.bench_cores: list[str] = [
            m for m in self.real_clean_pool if m.startswith(("ch", "sh")) and not any(g in m for g in "ktpf")
        ]
        self.gallows_cores: list[str] = [
            m for m in self.real_clean_pool if any(g in m for g in "kt")
        ]
        b_set = set(self.bench_cores)
        g_set = set(self.gallows_cores)
        self.other_cores: list[str] = [
            m for m in self.real_clean_pool if m not in b_set and m not in g_set
        ]
        assert len(self.bench_cores) >= 96 and len(self.gallows_cores) >= 568

    def _build_morpheme_tokenizer(self) -> None:
        """
        Builds a 100% LOSSLESS authentic 15th-century Latin morpheme/root tokenizer
        (~855 productive units, < 961 real B cores) verified on all 105,353 Latin words.
        """
        self.m_whole_words: set[str] = {w for w, _ in self.lat_counts_105k.most_common(450)}

        def split_prelim(w: str) -> tuple[str, str, str]:
            pre = ""
            rem = w
            for p in LATIN_PREFS:
                if rem.startswith(p) and len(rem) - len(p) >= 3:
                    pre = p
                    rem = rem[len(p):]
                    break
            suf = ""
            for s in LATIN_SUFS:
                if rem.endswith(s) and len(rem) - len(s) >= 2:
                    suf = s
                    rem = rem[:-len(s)]
                    break
            return pre, rem, suf

        root_c: collections.Counter[str] = collections.Counter()
        for w, cnt in self.lat_counts_105k.items():
            if w not in self.m_whole_words:
                _, rem, _ = split_prelim(w)
                root_c[rem] += cnt
        self.m_top_roots: set[str] = {r for r, _ in root_c.most_common(260)}

        bg_c: collections.Counter[str] = collections.Counter()
        for w, cnt in self.lat_counts_105k.items():
            if w not in self.m_whole_words:
                _, rem, _ = split_prelim(w)
                if rem not in self.m_top_roots:
                    for i in range(0, len(rem) - 1, 2):
                        bg_c[rem[i : i + 2]] += cnt
        self.m_top_bgs: set[str] = {b for b, _ in bg_c.most_common(80)}
        self._split_prelim = split_prelim

        self.morph_counts_105k: collections.Counter[str] = collections.Counter()
        for w, cnt in self.lat_counts_105k.items():
            for u in self.tok_morphemes_word(w):
                self.morph_counts_105k[u] += cnt
        self.morph_vocab: list[str] = [u for u, _ in self.morph_counts_105k.most_common()]
        assert len(self.morph_vocab) <= 890, f"Too many morphemes: {len(self.morph_vocab)}"

    def tok_morphemes_word(self, w: str) -> list[str]:
        if w in self.m_whole_words:
            return ["W:" + w]
        pre, rem, suf = self._split_prelim(w)
        units: list[str] = []
        if pre:
            units.append("I:" + pre)
        if rem in self.m_top_roots:
            units.append("I:" + rem)
        else:
            i = 0
            while i < len(rem):
                if i + 2 <= len(rem) and rem[i : i + 2] in self.m_top_bgs:
                    units.append("I:" + rem[i : i + 2])
                    i += 2
                else:
                    units.append("I:" + rem[i])
                    i += 1
        units.append("F:" + suf)
        return units

    def detok_morphemes_words(self, units: list[str]) -> list[str]:
        words: list[str] = []
        cur: list[str] = []
        for u in units:
            if u.startswith("W:"):
                assert not cur, f"Dangling morpheme before {u}"
                words.append(u[2:])
            elif u.startswith("I:"):
                cur.append(u[2:])
            elif u.startswith("F:"):
                cur.append(u[2:])
                words.append("".join(cur))
                cur = []
            else:
                raise ValueError(f"Unknown morpheme unit: {u}")
        assert not cur, f"Unclosed morpheme buffer: {cur}"
        return words

    @staticmethod
    def _bit1_from_lat(w: str) -> int:
        """Authentic 1-bit feature from 2nd-half-folio Latin word (p1=0.437, N_eff=1.97)."""
        return len(w) % 2

    @staticmethod
    def _sym3_from_lat(w: str) -> int:
        """Authentic narrow 3-state ~1.1-bit feature (<=5 / 6..8 / >=9, N_eff~2.30, P(same)~43.5%)."""
        L = len(w)
        if L <= 5:
            return 0
        if L <= 8:
            return 1
        return 2

    def _build_authentic_latin_streams(self) -> None:
        sec_words = {
            "BALNEO": self.lat_by_tr["balneis"] + self.lat_by_tr["trotula"],
            "HERBAL_B": self.lat_by_tr["egerton"][:42000],
            "PHARMA_COSMO": self.lat_by_tr["egerton"][25000:45000],
            "STARS": self.lat_by_tr["egerton"][42000:] + self.lat_by_tr["trotula"],
            "OTHER": self.lat_by_tr["trotula"] + self.lat_by_tr["egerton"],
        }

        # Abbreviated vocabulary (~1,750 stems across 105k, keeping top-40 function words intact)
        top40 = {w for w, _ in self.lat_counts_105k.most_common(40)}
        k4_counts = collections.Counter(
            w12.strip_latin_root(w, k=4) for w in self.all_lat_words if w not in top40
        )
        top_k4 = {s for s, _ in k4_counts.most_common(1350)}

        def abbr_tok(w: str) -> str:
            if w in top40:
                return w
            s4 = w12.strip_latin_root(w, k=4)
            return s4 if s4 in top_k4 else ("3_" + w12.strip_latin_root(w, k=3))

        self.abbr_tok = abbr_tok
        self.abbrev_all_stream = [abbr_tok(w) for w in self.all_lat_words]
        self.abbr_types_105k = len(set(self.abbrev_all_stream))

        fols_by_sec_bif = sorted(
            self.b_by_fol.keys(),
            key=lambda f: (self.meta_b[f]["section"], self.meta_b[f]["bifolio"], self.meta_b[f]["leaf"], f),
        )
        self.raw_paras_by_fol: dict[str, list[list[list[str]]]] = {}
        self.abbr_paras_by_fol: dict[str, list[list[list[str]]]] = {}
        self.bit2_paras_by_fol: dict[str, list[list[int]]] = {}
        self.sym3_paras_by_fol: dict[str, list[list[int]]] = {}

        sec_pos = {k: 0 for k in sec_words}
        rng_bag = random.Random(SEED + 55555)
        raw_23k: list[str] = []
        abbr_23k: list[str] = []

        for fol in fols_by_sec_bif:
            sec = self.meta_b[fol]["section"]
            ws = sec_words[sec]
            nw = len(ws)
            f_raw_ps, f_abbr_ps, f_b2_ps, f_s3_ps = [], [], [], []
            for p in self.b_by_fol[fol]:
                lens = [len(ln) for ln in p]
                nt = sum(lens)
                pos = sec_pos[sec]
                if pos + nt > nw:
                    pos = 0
                raw_p = list(ws[pos : pos + nt])
                sec_pos[sec] = pos + nt
                raw_23k.extend(raw_p)

                # Independent 2nd stream drawn strictly from the opposite half of the same section
                m_start = (pos + nw // 2) % nw
                s2_words = [ws[(m_start + k) % nw] for k in range(nt + 64)]
                f_b2_ps.append([self._bit1_from_lat(w) for w in s2_words])
                f_s3_ps.append([self._sym3_from_lat(w) for w in s2_words])

                rng_bag.shuffle(raw_p)
                abbr_p = [abbr_tok(w) for w in raw_p]
                abbr_23k.extend(abbr_p)

                p_raw_lines, p_abbr_lines = [], []
                idx = 0
                for L in lens:
                    p_raw_lines.append(raw_p[idx : idx + L])
                    p_abbr_lines.append(abbr_p[idx : idx + L])
                    idx += L
                f_raw_ps.append(p_raw_lines)
                f_abbr_ps.append(p_abbr_lines)

            self.raw_paras_by_fol[fol] = f_raw_ps
            self.abbr_paras_by_fol[fol] = f_abbr_ps
            self.bit2_paras_by_fol[fol] = f_b2_ps
            self.sym3_paras_by_fol[fol] = f_s3_ps

        self.raw_types_23k = len(set(raw_23k))
        self.abbr_types_23k = len(set(abbr_23k))

    def _build_enc1_codebook(self) -> None:
        """
        Encoder 1 (NARROW_1BIT_E_ABBREV_OSC — LOSSY_ABBREV_BOUND on raw Latin;
        200/200 RT on ~1,750 abbreviated stems + 1-bit independent 2nd-stream E):
        - Top 64 stems (incl. ALL top-40 function words): paired (Bench_core, Gallows_core)
          doublets for active 2-state Bench <-> Gallows oscillation; K_E = 2 (exact 1-bit)
          independent E|M; ZERO static P-lock (active L1 seam across ALL words!).
        - Next 520 Tier-1 stems: 1:1 dedicated clean real B core; K_E = 2 (exact 1-bit) E|M.
        - Remaining ~1,200 rare stems: packed 4/core onto 313 clean cores with K_E = 2
          per stem (slot + 4*bit < 8 <= 22).
        """
        ac = collections.Counter(self.abbrev_all_stream)
        ranked = [c for c, _ in ac.most_common()]

        n_pair = 64
        pair_b = self.bench_cores[:n_pair]
        pair_g = self.gallows_cores[:n_pair]
        used = set(pair_b) | set(pair_g)
        rem_cores = [m for m in self.real_clean_pool if m not in used]

        self.e1_pair_c2bg: dict[str, tuple[str, str]] = {}
        self.e1_pair_m2c: dict[str, str] = {}
        for i, c in enumerate(ranked[:n_pair]):
            mb, mg = pair_b[i], pair_g[i]
            self.e1_pair_c2bg[c] = (mb, mg)
            self.e1_pair_m2c[mb] = c
            self.e1_pair_m2c[mg] = c

        rem_stems = ranked[n_pair:]
        # Reserve enough Tier-2 cores at 4 stems/core to fit all remaining stems cleanly
        # Choose n_t1 as large as possible so n_t1 + ceil((len(rem_stems) - n_t1)/4) <= len(rem_cores)
        # => 3 * n_t1 <= 4 * len(rem_cores) - len(rem_stems)
        n_t1 = min(len(rem_stems), max(0, (4 * len(rem_cores) - len(rem_stems)) // 3 - 2))
        self.e1_t1_c2m: dict[str, str] = {}
        self.e1_t1_m2c: dict[str, str] = {}
        for i, c in enumerate(rem_stems[:n_t1]):
            m = rem_cores[i]
            self.e1_t1_c2m[c] = m
            self.e1_t1_m2c[m] = c

        t2_stems = rem_stems[n_t1:]
        t2_cores = rem_cores[n_t1:]
        assert len(t2_stems) <= len(t2_cores) * 4, f"Enc1 T2 overflow: {len(t2_stems)} > {len(t2_cores)*4}"
        self.e1_t2_c2ms: dict[str, tuple[str, int]] = {}
        self.e1_t2_ms2c: dict[tuple[str, int], str] = {}
        for idx, c in enumerate(t2_stems):
            m = t2_cores[idx // 4]
            s = idx % 4
            self.e1_t2_c2ms[c] = (m, s)
            self.e1_t2_ms2c[(m, s)] = c

        self.e1_n_pair = n_pair
        self.e1_n_t1 = n_t1
        self.e1_n_t2_cores = (len(t2_stems) + 3) // 4

    def _build_enc2_codebook(self) -> None:
        """
        Encoder 2 (NARROW_1BIT_E_ALT_2DISC_RT — LOSSLESS 200/200 RT on RAW authentic 15th-c Latin):
        Physical 2-alternating-disc wheel (Disc B = Bench cores <-> Disc G = Gallows cores):
        - Top 16 short Latin particles: 16 clean Other cores (K_E = 2, 1-bit E|M).
        - Next 72 high-frequency raw Latin words: 1-token on Disc B (72 Bench cores) when
          disc==0 OR 1-token on Disc G (72 Gallows cores) when disc==1; flips disc ^= 1;
          K_E = 2 (exact 1-bit) independent E|M.
        - Remaining 13,042 rarer raw Latin words: 2 alternating tokens (active disc -> other disc):
            * disc==0 (Bench active): Token 1 in 24 escape Bench cores (e1 in 0..1 -> 48),
              Token 2 in 472 payload Gallows cores (48*472 = 22,656 > 13,042) with e2 in 0..1
              carrying independent 1-bit Stream 2! Ends on G -> next word starts on B (disc=0).
            * disc==1 (Gallows active): Token 1 in 24 escape Gallows cores (e1 in 0..1 -> 48),
              Token 2 in all 96 Bench cores (e2 in 0..2 -> 48*96*3 = 13,824 > 13,042)!
              Ends on B -> next word starts on G (disc=1).
        Every single core uses ONLY K_E <= 3 endings (K_E = 2 on all 1-token & B->G words),
        with active L1 seam across ALL words!
        """
        ranked = [w for w, _ in self.lat_counts_105k.most_common()]
        n_oth = 16
        n_sgl = 72
        n_esc = 24

        self.e2_oth_w2m: dict[str, str] = {}
        self.e2_oth_m2w: dict[str, str] = {}
        for i, w in enumerate(ranked[:n_oth]):
            m = self.other_cores[i]
            self.e2_oth_w2m[w] = m
            self.e2_oth_m2w[m] = w

        self.e2_sgl_b_cores = self.bench_cores[:n_sgl]
        self.e2_esc_b_cores = self.bench_cores[n_sgl : n_sgl + n_esc]
        self.e2_bench96 = self.bench_cores[: n_sgl + n_esc]
        self.e2_bench96_idx = {m: i for i, m in enumerate(self.e2_bench96)}

        self.e2_sgl_g_cores = self.gallows_cores[:n_sgl]
        self.e2_esc_g_cores = self.gallows_cores[n_sgl : n_sgl + n_esc]
        self.e2_pay_g_cores = self.gallows_cores[n_sgl + n_esc : n_sgl + n_esc + 472]
        assert len(self.e2_esc_b_cores) == n_esc and len(self.e2_esc_g_cores) == n_esc
        assert len(self.e2_pay_g_cores) == 472

        self.e2_esc_b_idx = {m: i for i, m in enumerate(self.e2_esc_b_cores)}
        self.e2_esc_g_idx = {m: i for i, m in enumerate(self.e2_esc_g_cores)}
        self.e2_pay_g_idx = {m: i for i, m in enumerate(self.e2_pay_g_cores)}

        self.e2_sgl_w2bg: dict[str, tuple[str, str]] = {}
        self.e2_sgl_m2w: dict[str, str] = {}
        for i, w in enumerate(ranked[n_oth : n_oth + n_sgl]):
            mb, mg = self.e2_sgl_b_cores[i], self.e2_sgl_g_cores[i]
            self.e2_sgl_w2bg[w] = (mb, mg)
            self.e2_sgl_m2w[mb] = w
            self.e2_sgl_m2w[mg] = w

        self.e2_rare_words = ranked[n_oth + n_sgl :]
        self.e2_rare_w2id = {w: i for i, w in enumerate(self.e2_rare_words)}
        assert len(self.e2_rare_words) <= n_esc * 2 * len(self.e2_pay_g_cores)
        assert len(self.e2_rare_words) <= n_esc * 2 * len(self.e2_bench96) * 3

    def _build_enc3_codebook(self) -> None:
        """
        Encoder 3 (NARROW_1BIT_E_MORPHEME_OSC_RT — LOSSLESS 200/200 RT on RAW authentic 15th-c Latin):
        - Lossless 855-unit Latin morpheme/root stream mapped 1:1 to real B cores.
        - Top 64 most frequent morphemes carry paired (Bench_core, Gallows_core) oscillation
          doublets (128 cores) driven by active 2-state B<->G oscillation; remaining 791
          morphemes map 1:1 to single real B cores (919 <= 961 total).
        - Narrow ~1.1-bit (K_E = 3, N_eff ~ 2.3) independent 2nd-half-folio E|M across ALL units.
        - Active L1 fineE22 x bench seam across ALL units (zero static lock).
        """
        n_pair = 64
        pair_b = self.bench_cores[:n_pair]
        pair_g = self.gallows_cores[:n_pair]
        used = set(pair_b) | set(pair_g)
        rem_cores = [m for m in self.real_clean_pool if m not in used]
        assert len(self.morph_vocab) - n_pair <= len(rem_cores)

        self.e3_pair_u2bg: dict[str, tuple[str, str]] = {}
        self.e3_pair_m2u: dict[str, str] = {}
        for i, u in enumerate(self.morph_vocab[:n_pair]):
            mb, mg = pair_b[i], pair_g[i]
            self.e3_pair_u2bg[u] = (mb, mg)
            self.e3_pair_m2u[mb] = u
            self.e3_pair_m2u[mg] = u

        self.e3_sgl_u2m: dict[str, str] = {}
        self.e3_sgl_m2u: dict[str, str] = {}
        for i, u in enumerate(self.morph_vocab[n_pair:]):
            m = rem_cores[i]
            self.e3_sgl_u2m[u] = m
            self.e3_sgl_m2u[m] = u
        self.e3_n_pair = n_pair

    def _choose_p_l1_seam(
        self,
        m: str,
        en: str,
        l1_prev: str,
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
        max_sc = max(sc for sc, _ in scored)
        wts = [math.exp(max(-20.0, (sc - max_sc) / temp)) for sc, _ in scored]
        r = rng.random() * sum(wts)
        acc = 0.0
        for (_, pr), wt in zip(scored, wts):
            acc += wt
            if r <= acc:
                return pr
        return scored[-1][1]

    # ------------------------------------------------------------------
    # ENCODER 1: NARROW_1BIT_E_ABBREV_OSC (LOSSY_ABBREV_BOUND on raw; 200/200 RT on abbrev + 1-bit)
    # ------------------------------------------------------------------
    def enc_model1(
        self,
        abbr_para_lines: list[list[str]],
        bits2: list[int],
        seed: int,
    ) -> list[list[str]]:
        rng = random.Random(seed)
        out: list[list[str]] = []
        bi = 0
        nb = len(bits2)
        for ln in abbr_para_lines:
            row: list[str] = []
            l1_prev = "START"
            last_bg = "G" if rng.random() < 0.5 else "B"
            for c in ln:
                bit = bits2[bi % nb]
                bi += 1
                if c in self.e1_pair_c2bg:
                    mb, mg = self.e1_pair_c2bg[c]
                    # Active 2-state Bench <-> Gallows oscillation across ALL top-64 stems incl. top-40
                    m = mg if last_bg == "B" else mb
                    en = self.e_ord_by_m[m][bit]
                elif c in self.e1_t1_c2m:
                    m = self.e1_t1_c2m[c]
                    en = self.e_ord_by_m[m][bit]
                else:
                    m, slot = self.e1_t2_c2ms[c]
                    en = self.e_ord_by_m[m][slot + 4 * bit]
                pr = self._choose_p_l1_seam(m, en, l1_prev, rng)
                tok = pr + m + en
                row.append(tok)
                l1_prev = f"{w9.fine_end(tok)}|{w12.bench_class(tok)}"
                cbg = bg_class_broad(tok)
                if cbg in ("B", "G"):
                    last_bg = cbg
            out.append(row)
        return out

    def dec_model1(self, para_lines: list[list[str]]) -> tuple[list[list[str]], list[int]]:
        out: list[list[str]] = []
        bits_out: list[int] = []
        for ln in para_lines:
            row: list[str] = []
            for tok in ln:
                _, m, en = w9.canon_pme_split(tok, "CANON_A")
                e_idx = self.e_ord_by_m[m].index(en)
                if m in self.e1_pair_m2c:
                    row.append(self.e1_pair_m2c[m])
                    bits_out.append(e_idx)
                elif m in self.e1_t1_m2c:
                    row.append(self.e1_t1_m2c[m])
                    bits_out.append(e_idx)
                else:
                    row.append(self.e1_t2_ms2c[(m, e_idx % 4)])
                    bits_out.append(e_idx // 4)
            out.append(row)
        return out, bits_out

    # ------------------------------------------------------------------
    # ENCODER 2: NARROW_1BIT_E_ALT_2DISC_RT (LOSSLESS 200/200 RT on RAW authentic 15th-c Latin)
    # ------------------------------------------------------------------
    def enc_model2_words(
        self,
        raw_words: list[str],
        line_lens: list[int],
        bits2: list[int],
        seed: int,
    ) -> tuple[list[list[str]], list[str]]:
        """
        Encodes raw Latin words onto physical alternating Disc B (Bench) <-> Disc G (Gallows)
        until target token count sum(line_lens) is reached (for corpus matching) OR encodes all
        raw_words when line_lens is empty (for exact RT verification). Returns (ct_lines, used_words).
        """
        rng = random.Random(seed)
        target_toks = sum(line_lens) if line_lens else 0
        flat_ct: list[str] = []
        used_words: list[str] = []
        disc = 0  # 0 = Bench disc, 1 = Gallows disc
        l1_prev = "START"
        bi = 0
        nb = len(bits2)
        next_line_end = line_lens[0] if line_lens else -1
        li = 0

        for w in raw_words:
            # Compute token(s) for w
            need = 1 if (w in self.e2_oth_w2m or w in self.e2_sgl_w2bg) else 2
            if target_toks > 0 and len(flat_ct) + need > target_toks:
                if len(flat_ct) == target_toks:
                    break
                continue  # wait for a 1-token word to fill exact last slot cleanly

            if w in self.e2_oth_w2m:
                m = self.e2_oth_w2m[w]
                en = self.e_ord_by_m[m][bits2[bi % nb]]
                bi += 1
                pr = self._choose_p_l1_seam(m, en, l1_prev, rng)
                tok = pr + m + en
                flat_ct.append(tok)
                l1_prev = f"{w9.fine_end(tok)}|{w12.bench_class(tok)}"
            elif w in self.e2_sgl_w2bg:
                mb, mg = self.e2_sgl_w2bg[w]
                m = mb if disc == 0 else mg
                disc ^= 1
                en = self.e_ord_by_m[m][bits2[bi % nb]]
                bi += 1
                pr = self._choose_p_l1_seam(m, en, l1_prev, rng)
                tok = pr + m + en
                flat_ct.append(tok)
                l1_prev = f"{w9.fine_end(tok)}|{w12.bench_class(tok)}"
            else:
                wid = self.e2_rare_w2id[w]
                if disc == 0:
                    # B -> G escape pair (disc stays 0 after 2 steps)
                    n_pg = len(self.e2_pay_g_cores)
                    q, r_pg = divmod(wid, n_pg)
                    esc_i, e1 = divmod(q, 2)
                    m1 = self.e2_esc_b_cores[esc_i]
                    en1 = self.e_ord_by_m[m1][e1]
                    pr1 = self._choose_p_l1_seam(m1, en1, l1_prev, rng)
                    tok1 = pr1 + m1 + en1
                    flat_ct.append(tok1)
                    l1_prev = f"{w9.fine_end(tok1)}|{w12.bench_class(tok1)}"

                    m2 = self.e2_pay_g_cores[r_pg]
                    en2 = self.e_ord_by_m[m2][bits2[bi % nb]]
                    bi += 1
                    pr2 = self._choose_p_l1_seam(m2, en2, l1_prev, rng)
                    tok2 = pr2 + m2 + en2
                    flat_ct.append(tok2)
                    l1_prev = f"{w9.fine_end(tok2)}|{w12.bench_class(tok2)}"
                else:
                    # G -> B escape pair (disc stays 1 after 2 steps)
                    span = len(self.e2_bench96) * 3
                    q, rem = divmod(wid, span)
                    esc_i, e1 = divmod(q, 2)
                    b_i, e2 = divmod(rem, 3)
                    m1 = self.e2_esc_g_cores[esc_i]
                    en1 = self.e_ord_by_m[m1][e1]
                    pr1 = self._choose_p_l1_seam(m1, en1, l1_prev, rng)
                    tok1 = pr1 + m1 + en1
                    flat_ct.append(tok1)
                    l1_prev = f"{w9.fine_end(tok1)}|{w12.bench_class(tok1)}"

                    m2 = self.e2_bench96[b_i]
                    en2 = self.e_ord_by_m[m2][e2]
                    pr2 = self._choose_p_l1_seam(m2, en2, l1_prev, rng)
                    tok2 = pr2 + m2 + en2
                    flat_ct.append(tok2)
                    l1_prev = f"{w9.fine_end(tok2)}|{w12.bench_class(tok2)}"

            used_words.append(w)
            while line_lens and next_line_end >= 0 and len(flat_ct) >= next_line_end:
                l1_prev = "START"
                li += 1
                next_line_end = next_line_end + line_lens[li] if li < len(line_lens) else -1
            if target_toks > 0 and len(flat_ct) == target_toks:
                break

        if not line_lens:
            return [flat_ct], used_words
        lines: list[list[str]] = []
        pos = 0
        for L in line_lens:
            if pos >= len(flat_ct):
                break
            lines.append(flat_ct[pos : pos + L])
            pos += L
        return lines, used_words

    def dec_model2(self, para_lines: list[list[str]]) -> list[str]:
        flat = [tok for ln in para_lines for tok in ln]
        out: list[str] = []
        i = 0
        N = len(flat)
        while i < N:
            _, m, en = w9.canon_pme_split(flat[i], "CANON_A")
            e1 = self.e_ord_by_m[m].index(en)
            if m in self.e2_oth_m2w:
                out.append(self.e2_oth_m2w[m])
                i += 1
            elif m in self.e2_esc_b_idx:
                _, m2, _ = w9.canon_pme_split(flat[i + 1], "CANON_A")
                wid = (self.e2_esc_b_idx[m] * 2 + e1) * len(self.e2_pay_g_cores) + self.e2_pay_g_idx[m2]
                out.append(self.e2_rare_words[wid])
                i += 2
            elif m in self.e2_esc_g_idx:
                _, m2, en2 = w9.canon_pme_split(flat[i + 1], "CANON_A")
                e2 = self.e_ord_by_m[m2].index(en2)
                wid = (
                    (self.e2_esc_g_idx[m] * 2 + e1) * (len(self.e2_bench96) * 3)
                    + self.e2_bench96_idx[m2] * 3
                    + e2
                )
                out.append(self.e2_rare_words[wid])
                i += 2
            else:
                out.append(self.e2_sgl_m2w[m])
                i += 1
        return out

    # ------------------------------------------------------------------
    # ENCODER 3: NARROW_1BIT_E_MORPHEME_OSC_RT (LOSSLESS 200/200 RT on RAW authentic 15th-c Latin)
    # ------------------------------------------------------------------
    def enc_model3_words(
        self,
        raw_words: list[str],
        line_lens: list[int],
        syms3: list[int],
        seed: int,
    ) -> tuple[list[list[str]], list[str]]:
        """
        Losslessly tokenizes raw Latin words into our 855-unit morpheme/root stream,
        packs units until target token count sum(line_lens) (never splitting a word off the
        end) OR encodes all raw_words when line_lens is empty.
        """
        rng = random.Random(seed)
        target_toks = sum(line_lens) if line_lens else 0
        flat_ct: list[str] = []
        used_words: list[str] = []
        l1_prev = "START"
        last_bg = "G" if rng.random() < 0.5 else "B"
        si = 0
        ns = len(syms3)
        next_line_end = line_lens[0] if line_lens else -1
        li = 0

        for w in raw_words:
            units = self.tok_morphemes_word(w)
            if target_toks > 0 and len(flat_ct) + len(units) > target_toks:
                if len(flat_ct) == target_toks:
                    break
                continue
            for u in units:
                if u in self.e3_pair_u2bg:
                    mb, mg = self.e3_pair_u2bg[u]
                    m = mg if last_bg == "B" else mb
                else:
                    m = self.e3_sgl_u2m[u]
                en = self.e_ord_by_m[m][syms3[si % ns]]
                si += 1
                pr = self._choose_p_l1_seam(m, en, l1_prev, rng)
                tok = pr + m + en
                flat_ct.append(tok)
                l1_prev = f"{w9.fine_end(tok)}|{w12.bench_class(tok)}"
                cbg = bg_class_broad(tok)
                if cbg in ("B", "G"):
                    last_bg = cbg
                while line_lens and next_line_end >= 0 and len(flat_ct) >= next_line_end:
                    l1_prev = "START"
                    li += 1
                    next_line_end = next_line_end + line_lens[li] if li < len(line_lens) else -1
            used_words.append(w)
            if target_toks > 0 and len(flat_ct) == target_toks:
                break

        if not line_lens:
            return [flat_ct], used_words
        lines: list[list[str]] = []
        pos = 0
        for L in line_lens:
            if pos >= len(flat_ct):
                break
            lines.append(flat_ct[pos : pos + L])
            pos += L
        return lines, used_words

    def dec_model3(self, para_lines: list[list[str]]) -> tuple[list[str], list[int]]:
        units: list[str] = []
        syms_out: list[int] = []
        for ln in para_lines:
            for tok in ln:
                _, m, en = w9.canon_pme_split(tok, "CANON_A")
                syms_out.append(self.e_ord_by_m[m].index(en))
                if m in self.e3_pair_m2u:
                    units.append(self.e3_pair_m2u[m])
                else:
                    units.append(self.e3_sgl_m2u[m])
        return self.detok_morphemes_words(units), syms_out

    def verify_rt(self, n_msg: int = 200) -> None:
        print("\n=== PART 2 ROUND-TRIP VERIFICATION (200/200 SAMPLES EACH, 0% CANON_A LEAK) ===")
        line_shape = [8, 9, 7, 8, 6]
        n_tok = sum(line_shape)

        def make_para(stream: list[str], w0: int) -> list[list[str]]:
            chunk = stream[w0 : w0 + n_tok]
            para, pos = [], 0
            for L in line_shape:
                para.append(chunk[pos : pos + L])
                pos += L
            return para

        raw_chunks = [
            self.all_lat_words[(i * 53) % (len(self.all_lat_words) - 40) : (i * 53) % (len(self.all_lat_words) - 40) + 32]
            for i in range(n_msg)
        ]
        abbr_msgs = [
            make_para(self.abbrev_all_stream, (i * 53) % (len(self.abbrev_all_stream) - n_tok - 1))
            for i in range(n_msg)
        ]
        bits_msgs = [
            [self._bit1_from_lat(self.all_lat_words[(i * 71 + k) % len(self.all_lat_words)]) for k in range(256)]
            for i in range(n_msg)
        ]
        sym3_msgs = [
            [self._sym3_from_lat(self.all_lat_words[(i * 71 + k) % len(self.all_lat_words)]) for k in range(256)]
            for i in range(n_msg)
        ]

        # Model 1 RT (200/200 on abbreviated stems + 1-bit Stream 2)
        ok1 = 0
        samp1: list[str] = []
        for i, (p, bs) in enumerate(zip(abbr_msgs, bits_msgs)):
            ct = self.enc_model1(p, bs, SEED + 100 + i)
            if i == 0:
                samp1 = [tok for ln in ct for tok in ln]
            for ln in ct:
                for tok in ln:
                    pr, m, en = w9.canon_pme_split(tok, "CANON_A")
                    assert pr + m + en == w9.unpack_bench_state(tok), f"CANON_A leak M1: {tok}"
            dp, db = self.dec_model1(ct)
            if dp == p and db == bs[:n_tok]:
                ok1 += 1
        assert ok1 == n_msg, f"M1 RT failed: {ok1}/{n_msg}"
        print(
            f"  {'NARROW_1BIT_E_ABBREV_OSC':<30}: {ok1}/{n_msg} EXACT RT | 0% CANON_A leak | "
            f"[LOSSY_ABBREV_BOUND on raw; RT on ~1,750 stems + 1-bit E] | sample={samp1[:5]}"
        )

        # Model 2 RT (200/200 LOSSLESS on RAW authentic 15th-c Latin)
        ok2 = 0
        samp2: list[str] = []
        for i, (ws, bs) in enumerate(zip(raw_chunks, bits_msgs)):
            ct, used = self.enc_model2_words(ws, [], bs, SEED + 200 + i)
            if i == 0:
                samp2 = ct[0]
            for ln in ct:
                for tok in ln:
                    pr, m, en = w9.canon_pme_split(tok, "CANON_A")
                    assert pr + m + en == w9.unpack_bench_state(tok), f"CANON_A leak M2: {tok}"
            if used == ws and self.dec_model2(ct) == ws:
                ok2 += 1
        assert ok2 == n_msg, f"M2 RT failed: {ok2}/{n_msg}"
        print(
            f"  {'NARROW_1BIT_E_ALT_2DISC_RT':<30}: {ok2}/{n_msg} EXACT RT | 0% CANON_A leak | "
            f"[LOSSLESS RT on RAW 15th-c Latin, 2-disc B<->G] | sample={samp2[:5]}"
        )

        # Model 3 RT (200/200 LOSSLESS on RAW authentic 15th-c Latin + 3-state narrow E)
        ok3 = 0
        samp3: list[str] = []
        for i, (ws, s3) in enumerate(zip(raw_chunks, sym3_msgs)):
            ct, used = self.enc_model3_words(ws, [], s3, SEED + 300 + i)
            if i == 0:
                samp3 = ct[0]
            for ln in ct:
                for tok in ln:
                    pr, m, en = w9.canon_pme_split(tok, "CANON_A")
                    assert pr + m + en == w9.unpack_bench_state(tok), f"CANON_A leak M3: {tok}"
            dw, ds = self.dec_model3(ct)
            if used == ws and dw == ws and ds == s3[: len(ct[0])]:
                ok3 += 1
        assert ok3 == n_msg, f"M3 RT failed: {ok3}/{n_msg}"
        print(
            f"  {'NARROW_1BIT_E_MORPHEME_OSC_RT':<30}: {ok3}/{n_msg} EXACT RT | 0% CANON_A leak | "
            f"[LOSSLESS RT on RAW 15th-c Latin, 855 morphemes + narrow E] | sample={samp3[:5]}"
        )

    def generate_corpora(self) -> tuple[dict[str, dict[str, list[list[list[str]]]]], dict[str, dict[str, float]]]:
        corps: dict[str, dict[str, list[list[list[str]]]]] = {
            "NARROW_1BIT_E_ABBREV_OSC": {},
            "NARROW_1BIT_E_ALT_2DISC_RT": {},
            "NARROW_1BIT_E_MORPHEME_OSC_RT": {},
        }
        sc1, sc2, sc3 = SEED + 10000, SEED + 20000, SEED + 30000
        for fol in sorted(self.b_by_fol):
            f1, f2, f3 = [], [], []
            for pi in range(len(self.b_by_fol[fol])):
                rp_lines = self.raw_paras_by_fol[fol][pi]
                ap_lines = self.abbr_paras_by_fol[fol][pi]
                b2 = self.bit2_paras_by_fol[fol][pi]
                s3 = self.sym3_paras_by_fol[fol][pi]
                lens = [len(ln) for ln in rp_lines]
                raw_flat = [w for ln in rp_lines for w in ln]

                f1.append(self.enc_model1(ap_lines, b2, sc1))
                ct2, _ = self.enc_model2_words(raw_flat, lens, b2, sc2)
                ct3, _ = self.enc_model3_words(raw_flat, lens, s3, sc3)
                f2.append(ct2)
                f3.append(ct3)
                sc1 += 1
                sc2 += 1
                sc3 += 1
            corps["NARROW_1BIT_E_ABBREV_OSC"][fol] = f1
            corps["NARROW_1BIT_E_ALT_2DISC_RT"][fol] = f2
            corps["NARROW_1BIT_E_MORPHEME_OSC_RT"][fol] = f3

        stats: dict[str, dict[str, float]] = {}
        for nm, corp in corps.items():
            all_ws = [w for ps in corp.values() for p in ps for ln in p for w in ln]
            all_ms = {w9.core_canon(w) for w in all_ws}
            bare_pct = 100.0 * sum(1 for w in all_ws if w9.canon_pme_split(w, "CANON_A")[0] == "") / max(1, len(all_ws))
            aa_p, aba_p = w12.aa_aba_rates(corp)
            w2bg_s = build_bg_map(corp, "strict")
            bg_p = compute_bg_lag_profile(corp, w2bg_s, body_only=True)
            stats[nm] = {
                "tokens": len(all_ws),
                "vocab_types": len(set(all_ws)),
                "M_cores": len(all_ms),
                "bare_P_pct": round(bare_pct, 1),
                "AA_pct": round(aa_p, 2),
                "ABA_pct": round(aba_p, 2),
                "BG_L1_r": round(bg_p[1]["r"], 3),
                "BG_L2_r": round(bg_p[2]["r"], 3),
            }
        return corps, stats


def main() -> None:
    t0 = time.time()
    print("=== ASTROLAB LAB W14: BENCH<->GALLOWS OSCILLATION (L4b->L5a->L5b) & NARROW ~1-BIT E|M LATIN ENCODERS ===")
    w9.run_canonical_unit_tests()

    b_zl, meta_zl = w9.load_b_paras_and_meta("zl")
    b_it, meta_it = w9.load_b_paras_and_meta("it")
    lat_by_tr = w9.load_authentic_latin_by_treatise()
    lat_all = lat_by_tr["egerton"] + lat_by_tr["trotula"] + lat_by_tr["balneis"]
    print(f"Loaded B_ZL={len(b_zl)} fols, B_IT={len(b_it)} fols, authentic 15th-c Latin={len(lat_all)} words", flush=True)

    # ==================================================================================
    # PART 1: FORENSIC BENCH<->GALLOWS LAG-1..4 AUTOCORRELATION & L4b -> L5a -> L5b
    # ==================================================================================
    tabs_zl = w12._fit_seam_lr_tables(b_zl)
    tabs_it = w12._fit_seam_lr_tables(b_it)
    w2bg_zl = build_bg_map(b_zl, "strict")
    w2bg_it = build_bg_map(b_it, "strict")
    w2m_zl = {w: w9.core_canon(w) for ps in b_zl.values() for p in ps for ln in p for w in ln}
    w2m_it = {w: w9.core_canon(w) for ps in b_it.values() for p in ps for ln in p for w in ln}

    aa_real_zl, _ = w12.aa_aba_rates(b_zl)
    aa_real_it, _ = w12.aa_aba_rates(b_it)
    am_zl, _ = w13.calibrate_l4b_aa_mult(b_zl, tabs_zl, aa_real_zl, SEED + 50)
    am_it, _ = w13.calibrate_l4b_aa_mult(b_it, tabs_it, aa_real_it, SEED + 60)

    l4b_5_zl = [w13.generate_para_l4(b_zl, tabs_zl, am_zl, SEED + 100 + r) for r in range(5)]
    l4b_5_it = [w13.generate_para_l4(b_it, tabs_it, am_it, SEED + 200 + r) for r in range(5)]

    report_part1a_autocorr(b_zl, meta_zl, l4b_5_zl, "ZL")
    report_part1a_autocorr(b_it, meta_it, l4b_5_it, "IT")
    print(f"  [Part 1A finished at {time.time() - t0:.1f}s]", flush=True)

    # Part 1B: Calibrate 1-scalar osc_w & 1-scalar tpch_w -> build L4b, L5a, L5b (ZERO full M->M table!)
    osc_zl, tpch_zl = calibrate_l5_scalars(b_zl, tabs_zl, am_zl, w2bg_zl, w2m_zl, SEED + 310)
    osc_it, tpch_it = calibrate_l5_scalars(b_it, tabs_it, am_it, w2bg_it, w2m_it, SEED + 320)
    print(
        f"\n  Calibrated L5 scalars (0 M->M table): ZL osc_w={osc_zl:.2f}, tpch_w={tpch_zl:.2f} (aa_mult={am_zl:.2f}) | "
        f"IT osc_w={osc_it:.2f}, tpch_w={tpch_it:.2f} (aa_mult={am_it:.2f})",
        flush=True,
    )

    surr_zl = {
        "L4b": l4b_5_zl[0],
        "L5a": generate_para_l5(b_zl, tabs_zl, am_zl, w2bg_zl, w2m_zl, osc_w=osc_zl, seed=SEED + 331),
        "L5b": generate_para_l5(
            b_zl, tabs_zl, am_zl, w2bg_zl, w2m_zl, osc_w=osc_zl, line_local_tpch=True, tpch_w=tpch_zl, seed=SEED + 332
        ),
    }
    surr_it = {
        "L4b": l4b_5_it[0],
        "L5a": generate_para_l5(b_it, tabs_it, am_it, w2bg_it, w2m_it, osc_w=osc_it, seed=SEED + 341),
        "L5b": generate_para_l5(
            b_it, tabs_it, am_it, w2bg_it, w2m_it, osc_w=osc_it, line_local_tpch=True, tpch_w=tpch_it, seed=SEED + 342
        ),
    }

    for rlbl, b_real, surrs, w2bg_r in (("ZL", b_zl, surr_zl, w2bg_zl), ("IT", b_it, surr_it, w2bg_it)):
        print(f"\n  --- Cumulative Ladder L4b -> L5a -> L5b -> REAL B ({rlbl}, ZERO full M->M table) ---", flush=True)
        res_map: dict[str, dict[str, float]] = {}
        bg_map: dict[str, dict[int, dict[str, float]]] = {}
        for lv in ("L4b", "L5a", "L5b"):
            res_map[lv] = w12.compute_part1a_quick_metrics(surrs[lv], f"{lv}_{rlbl}", n_perm_9w=3)
            bg_map[lv] = compute_bg_lag_profile(surrs[lv], w2bg_r, body_only=True)
        res_map["REAL"] = w12.compute_part1a_quick_metrics(b_real, f"REAL_{rlbl}", n_perm_9w=5)
        bg_map["REAL"] = compute_bg_lag_profile(b_real, w2bg_r, body_only=True)

        rb = res_map["REAL"]
        print(f"\n  [SUMMARY TABLE — {rlbl} L4b -> L5a -> L5b -> REAL B (% of REAL B)]")
        print(
            "    Level   |    R3 (%B)        | TOP60_MI1_ln (%B) | core_Dir (%B)  | dH(P|M-1) (%B) | "
            "coreMI2 (%B)  | dH_w7(sm) | K3   | STEP4 | AA%  | BG_r(L1,L2,L3,L4)"
        )
        for lv in ("L4b", "L5a", "L5b", "REAL"):
            r = res_map[lv]
            bg = bg_map[lv]
            p_r3 = 100.0 * r["r3"] / max(1e-6, rb["r3"])
            p_m1 = 100.0 * r["mi1_ln"] / max(1e-6, rb["mi1_ln"])
            p_cd = 100.0 * r["core_dir"] / max(1e-6, rb["core_dir"])
            p_pm = 100.0 * r["dh_pm"] / max(1e-6, rb["dh_pm"])
            p_m2 = 100.0 * r["mi2"] / max(1e-6, rb["mi2"])
            bg_s = f"{bg[1]['r']:+.3f},{bg[2]['r']:+.3f},{bg[3]['r']:+.3f},{bg[4]['r']:+.3f}"
            print(
                f"    {lv:<7} | {100.0 * r['r3']:+5.2f}pp ({p_r3:5.1f}%) | "
                f"{r['mi1_ln']:+6.1f}mb ({p_m1:5.1f}%) | "
                f"{r['core_dir']:+5.1f}mb ({p_cd:4.0f}%) | "
                f"{r['dh_pm']:+5.1f}mb ({p_pm:4.0f}%) | "
                f"{r['mi2']:+5.1f}mb ({p_m2:4.0f}%) | "
                f"{r['dh_sm']:+6.1f}mb | {r['k3']:4.2f} | "
                f"{int(r['step4_h']):2d}/{int(r['step4_t']):<2d} | {r['aa']:4.2f} | {bg_s}",
                flush=True,
            )

    print_top10_residual_above_l5b(b_zl, tabs_zl, am_zl, w2bg_zl, w2m_zl, osc_zl, tpch_zl, "ZL", n_rep=5, seed=SEED + 410)
    print_top10_residual_above_l5b(b_it, tabs_it, am_it, w2bg_it, w2m_it, osc_it, tpch_it, "IT", n_rep=5, seed=SEED + 420)
    print(f"  [Part 1B finished at {time.time() - t0:.1f}s]", flush=True)

    # ==================================================================================
    # PART 2: 3 REVERSIBLE NARROW ~1-BIT E|M + ACTIVE TOP-40 B<->G LATIN ENCODERS
    # ==================================================================================
    lab = W14NarrowEOscLab(b_zl, meta_zl, lat_by_tr)
    print(
        f"\nPart 2 Inventories & Codebooks (NO static top-40 lock!):\n"
        f"  Real clean cores={len(lab.real_clean_pool)} (Bench={len(lab.bench_cores)}, "
        f"Gallows={len(lab.gallows_cores)}, Other={len(lab.other_cores)})\n"
        f"  Raw 23k types={lab.raw_types_23k} | Abbrev 23k={lab.abbr_types_23k} (105k={lab.abbr_types_105k}) | "
        f"Lossless Morphemes={len(lab.morph_vocab)}\n"
        f"  Enc1: pair={lab.e1_n_pair}, T1={lab.e1_n_t1}, T2_cores={lab.e1_n_t2_cores} (K_E=2) | "
        f"Enc2: oth=16, sgl=72(B/G), esc=24B+24G, payG=472 (K_E<=3) | "
        f"Enc3: pair={lab.e3_n_pair}, sgl={len(lab.e3_sgl_u2m)} (K_E=3)",
        flush=True,
    )
    lab.verify_rt(n_msg=200)
    syn_models, syn_stats = lab.generate_corpora()
    for nm in ("NARROW_1BIT_E_ABBREV_OSC", "NARROW_1BIT_E_ALT_2DISC_RT", "NARROW_1BIT_E_MORPHEME_OSC_RT"):
        print(f"  Generated {nm:<30}: {syn_stats[nm]}", flush=True)

    syn_eval = (
        ("NARROW_1BIT_E_ABBREV_OSC", syn_models["NARROW_1BIT_E_ABBREV_OSC"], meta_zl),
        ("NARROW_1BIT_E_ALT_2DISC_RT", syn_models["NARROW_1BIT_E_ALT_2DISC_RT"], meta_zl),
        ("NARROW_1BIT_E_MORPHEME_OSC_RT", syn_models["NARROW_1BIT_E_MORPHEME_OSC_RT"], meta_zl),
    )
    eval_corpora = (
        ("REAL_CURRIER_B_ZL", b_zl, meta_zl),
        ("REAL_CURRIER_B_IT", b_it, meta_it),
        ("L4b_PARA_L3_REAL_AA", surr_zl["L4b"], meta_zl),
        ("L5a_L4b_BG_OSC", surr_zl["L5a"], meta_zl),
        ("L5b_L5a_TPCH_LOCAL", surr_zl["L5b"], meta_zl),
    ) + syn_eval

    print("\n=== PART 2.1: 13 SCALAR WALLS, CRYPTANALYTIC & B<->G LAG-1..4 FOR THE 3 ENCODERS ===", flush=True)
    for cname, corp, _ in syn_eval:
        res_s = w12.compute_part1a_quick_metrics(corp, cname, n_perm_9w=6)
        w2bg_c = build_bg_map(corp, "strict")
        bg_c = compute_bg_lag_profile(corp, w2bg_c, body_only=True)
        sh_c = compute_shuf_line_bg_null(corp, w2bg_c, body_only=True, n_rep=15)
        bg_str = " ".join(f"L{k}:{bg_c[k]['r']:+.3f}(n{bg_c[k]['r']-sh_c[k]['r']:+.3f})" for k in (1, 2, 3, 4))
        print(
            f"    -> {cname:<30} | dH(P_t | M_{{t-1}})={res_s['dh_pm']:+5.1f}mb | "
            f"AA={res_s['aa']:.2f}% ABA={res_s['aba']:.2f}% | BG_BODY: {bg_str}",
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
        np_lag = 12 if cname.startswith("L") else 25
        w9.eval_canon_v0_v4_lag3(corp, pm, vm, ks, cname, n_perm=np_lag)
    print(f"  [Part 2.4 finished at {time.time() - t0:.1f}s]", flush=True)

    print("\n=== PART 2.5: PART 1B P(E_a==E_b) vs DIFF_PARA_SAME_FOL (200x CROSS-PARA NULL) ===", flush=True)
    for ci, (cname, corp, meta) in enumerate(
        (
            ("REAL_CURRIER_B_ZL", b_zl, meta_zl),
            ("REAL_CURRIER_B_IT", b_it, meta_it),
            ("L5b_L5a_TPCH_LOCAL", surr_zl["L5b"], meta_zl),
        )
        + syn_eval
    ):
        w12.dissect_v4_keep_lag3_active_avoidance(corp, meta, cname, n_perm=200, seed=SEED + 600 + ci)
    print(f"  [Part 2.5 finished at {time.time() - t0:.1f}s]", flush=True)

    print("\n=== PART 2.6: CANONICAL (CANON_A) 6-LEVEL SPATIAL SCALE LADDER (S1..S6, BODY_ONLY) ===", flush=True)
    for cname, corp, meta in eval_corpora:
        pm, vm, ks = pme_cache[cname]
        w9.print_spatial_ladder(f"{cname} CANON_A", w9.compute_spatial_scale_ladder(corp, meta, pm, vm, ks, True))
    print(f"  [Part 2.6 finished at {time.time() - t0:.1f}s]", flush=True)

    print("\n=== PART 2.7: SPLIT PPMI-SVD (BOTH / LEFT / RIGHT, RANK 16 vs CHAIN_WORDS) ===", flush=True)
    for cname, corp, _ in eval_corpora:
        nc = 2
        w9.eval_stress_a_split_ppmi_svd(corp, cname, n_chain=nc)
    print(f"\nDone in {time.time() - t0:.1f}s.", flush=True)


if __name__ == "__main__":
    main()
