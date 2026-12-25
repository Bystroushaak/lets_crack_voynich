#!/usr/bin/env python3
"""
M79 (Wave 3 — Family G1): Downward Line-Start Flow (y -> d -> q -> bench) Audit
& Coupling to Line Interior (col >= 2) + 100%-RT Line-Step Wheel (ZL + IT, B + A).

Directly investigates the live mechanical trace from fable_astrolab (#143):
  Part 1: Does the downward asymmetry on line starts w0 (y -> d -> q -> ch/sh)
          survive:
            (a) simultaneous control for BOTH top rank AND bottom/last-line of paragraph?
            (b) control for previous line's final word w_{-1}[r-1] (-m blocks q- by -9.5pp!)?
            (c) does it appear in Currier A (ZL + IT) or in 0-PT M66?
  Part 2: 100%-RT Line-Step Wheel (M79LineStepWheel) & Coupling Test of w0 -> Line Interior
          (strictly col >= 2, beyond the 1-step seam w0 -> w1, within-folio permutation):
            - Does w0 class OR step direction (forward along y->d->q->bench vs backward)
              modulate within-line gallows clock t/(k+t), has_ee, bench rate, line_len,
              line-final -m, or interior core distribution M_col?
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


m68_mod = load_module("m68_mod", "2026-12-24_lab_m68_zipf_two_speed_detector/machine.py")
m77_mod = load_module("m77_mod", "2026-12-24_lab_m77_enigma_depth_3_4_rings/machine.py")

RING9 = ("y", "d", "q", "ch", "sh", "t", "s", "o", "l")
RING9_SET = set(RING9)
CORE_FWD = frozenset({("y", "d"), ("d", "q"), ("q", "ch"), ("q", "sh"), ("y", "q"), ("d", "ch"), ("d", "sh")})
CORE_BWD = frozenset({(b, a) for a, b in CORE_FWD})


def w0_cls9(w: str) -> str:
    if not w:
        return "OTHER"
    if w.startswith("sh"):
        return "sh"
    if w.startswith("ch"):
        return "ch"
    c = w[0]
    return c if c in RING9_SET else "OTHER"


def end_cls(w: str) -> str:
    if not w:
        return "O"
    return w[-1] if w[-1] in ("m", "y", "n", "r", "l") else "O"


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
# Part 1: Directionality & Confounder Audit of w0 Downward Flow
# ---------------------------------------------------------------------------

def asym_stats(pairs: list[tuple[str, str]]) -> tuple[float, float, int]:
    """
    Compute:
      (1) Total table asymmetry chi2-like statistic:
          T_asym = sum_{a < b} (M[a,b] - M[b,a])^2 / (M[a,b] + M[b,a])
      (2) Signed core-flow score along y -> d -> q -> {ch, sh}:
          S_core = (N_fwd - N_bwd) / sqrt(N_fwd + N_bwd)
    """
    m = Counter((a, b) for a, b in pairs if a in RING9_SET and b in RING9_SET and a != b)
    t_asym = 0.0
    for i in range(len(RING9)):
        a = RING9[i]
        for j in range(i + 1, len(RING9)):
            b = RING9[j]
            ab, ba = m[(a, b)], m[(b, a)]
            s = ab + ba
            if s > 0:
                t_asym += (ab - ba) ** 2 / s
    nf = sum(m[p] for p in CORE_FWD)
    nb = sum(m[p] for p in CORE_BWD)
    s_core = (nf - nb) / math.sqrt(max(1, nf + nb))
    return t_asym, s_core, sum(m.values())


def audit_w0_flow(folios: list[dict], body_only: bool = True, n_perm: int = 250, seed: int = 7901) -> dict:
    """
    Audit w0[r-1] -> w0[r] downward flow under 4 progressively stricter nulls:
      N1 (INSIDE_PARA):    shuffle w0 inside each paragraph
      N2 (RANK_TOP):       shuffle w0 across lines sharing exact rank r from top
      N3 (RANK_TOP_BOT):   shuffle w0 across lines sharing (r_top_bucket, is_last_line)
      N4 (PREV_END_STRAT): shuffle w0 across lines sharing (r_top_bucket, is_last_line, prev_end_cls)
    Plus direct subset check on pairs where prev line did NOT end in -m (NO_M_PAIRS).
    """
    # Extract line records per paragraph
    para_recs = []
    for fol in folios:
        for par in fol["paras"]:
            start_r = 1 if body_only else 0
            sub = par[start_r:]
            if len(sub) < 2:
                continue
            L = len(sub)
            recs = []
            for ri, ln in enumerate(sub):
                prev_end = end_cls(sub[ri - 1][-1]) if ri > 0 else "START"
                r_top = min(ri, 4)
                is_last = 1 if ri == L - 1 else 0
                is_first = 1 if ri == 0 else 0
                recs.append({
                    "c": w0_cls9(ln[0]),
                    "prev_end": prev_end,
                    "r_top": r_top,
                    "is_last": is_last,
                    "is_first": is_first,
                })
            para_recs.append(recs)

    def extract_pairs(precs, no_m: bool = False):
        ps = []
        for recs in precs:
            for i in range(len(recs) - 1):
                if no_m and recs[i + 1]["prev_end"] == "m":
                    continue
                ps.append((recs[i]["c"], recs[i + 1]["c"]))
        return ps

    obs_t, obs_sc, n_pairs = asym_stats(extract_pairs(para_recs))
    obs_t_nm, obs_sc_nm, n_nm = asym_stats(extract_pairs(para_recs, no_m=True))

    # Print top asymmetric transitions helper
    pair_cnt = Counter((a, b) for a, b in extract_pairs(para_recs) if a in RING9_SET and b in RING9_SET and a != b)
    core_pairs = {p: (pair_cnt[p], pair_cnt[(p[1], p[0])]) for p in (("y", "d"), ("d", "q"), ("q", "ch"), ("q", "sh"))}

    rng = random.Random(seed)

    def run_strat_null(key_fn):
        # Collect global index -> (pi, ri) per stratum
        strata: dict[tuple, list[tuple[int, int]]] = defaultdict(list)
        for pi, recs in enumerate(para_recs):
            for ri, r in enumerate(recs):
                strata[key_fn(pi, ri, r)].append((pi, ri))
        t_nulls, sc_nulls = [], []
        for _ in range(n_perm):
            grid = [[r["c"] for r in recs] for recs in para_recs]
            for idxs in strata.values():
                vals = [grid[pi][ri] for pi, ri in idxs]
                rng.shuffle(vals)
                for (pi, ri), v in zip(idxs, vals):
                    grid[pi][ri] = v
            ps = [(g[i], g[i + 1]) for g in grid for i in range(len(g) - 1)]
            tn, scn, _ = asym_stats(ps)
            t_nulls.append(tn)
            sc_nulls.append(scn)
        t_arr = np.array(t_nulls)
        sc_arr = np.array(sc_nulls)
        zt = (obs_t - float(np.mean(t_arr))) / max(1e-6, float(np.std(t_arr)))
        zsc = (obs_sc - float(np.mean(sc_arr))) / max(1e-6, float(np.std(sc_arr)))
        pt = int(np.sum(t_arr >= obs_t))
        psc = int(np.sum(sc_arr >= obs_sc))
        return zt, pt, zsc, psc

    n1 = run_strat_null(lambda pi, ri, r: (pi,))
    n2 = run_strat_null(lambda pi, ri, r: (r["r_top"],))
    n3 = run_strat_null(lambda pi, ri, r: (r["r_top"], r["is_last"]))
    n4 = run_strat_null(lambda pi, ri, r: (r["r_top"], r["is_last"], r["prev_end"]))

    # Also test NO_M pairs under N3 (top+bottom rank)
    strata_nm: dict[tuple, list[tuple[int, int]]] = defaultdict(list)
    for pi, recs in enumerate(para_recs):
        for ri, r in enumerate(recs):
            strata_nm[(r["r_top"], r["is_last"], r["prev_end"])].append((pi, ri))
    tn_nm, scn_nm = [], []
    for _ in range(n_perm):
        grid = [[r["c"] for r in recs] for recs in para_recs]
        for idxs in strata_nm.values():
            vals = [grid[pi][ri] for pi, ri in idxs]
            rng.shuffle(vals)
            for (pi, ri), v in zip(idxs, vals):
                grid[pi][ri] = v
        ps = [
            (grid[pi][i], grid[pi][i + 1])
            for pi, recs in enumerate(para_recs)
            for i in range(len(recs) - 1)
            if recs[i + 1]["prev_end"] != "m"
        ]
        tn, scn, _ = asym_stats(ps)
        tn_nm.append(tn)
        scn_nm.append(scn)
    z_nm_t = (obs_t_nm - float(np.mean(tn_nm))) / max(1e-6, float(np.std(tn_nm)))
    z_nm_sc = (obs_sc_nm - float(np.mean(scn_nm))) / max(1e-6, float(np.std(scn_nm)))

    return {
        "n_pairs": n_pairs,
        "obs_t": obs_t,
        "obs_sc": obs_sc,
        "core_pairs": core_pairs,
        "N1_in": n1,
        "N2_top": n2,
        "N3_top_bot": n3,
        "N4_prev_end": n4,
        "NO_M_zt": z_nm_t,
        "NO_M_zsc": z_nm_sc,
        "NO_M_n": n_nm,
    }


# ---------------------------------------------------------------------------
# Part 2: 100%-RT Line-Step Wheel + Coupling of w0 & Step Direction to Interior (col >= 2)
# ---------------------------------------------------------------------------

class M79LineStepWheel:
    """
    Strictly reversible 100%-RT Line-Step Wheel (encoding a stream of line-step symbols
    along RING9 = (y, d, q, ch, sh, t, s, o, l) with forward bias, plus optional coupling
    of the w0 wheel state to interior line properties on col >= 2):
      - mode="AUTONOMOUS": w0 steps forward along RING9 (100% RT), line interior uncoupled.
      - mode="COUPLED_CLOCK": w0 class/forward step shifts interior gallows t/(k+t) on col>=2
        (reversible swap k<->t tag on 1 gallows word per coupled line, 100% RT!).
      - mode="COUPLED_CORE": w0 class shifts interior bench/core choice on col>=2 (100% RT!).
    """

    def __init__(self, real_b_folios: list[dict], mode: str, seed: int = 7950):
        self.mode = mode
        self.rng = random.Random(seed)
        # Pool of authentic w0 words per RING9 class
        self.w0_by_cls: dict[str, list[str]] = defaultdict(list)
        for f in real_b_folios:
            for p in f["paras"]:
                for ln in p[1:]:
                    c = w0_cls9(ln[0])
                    if c in RING9_SET:
                        self.w0_by_cls[c].append(ln[0])

    def encode_and_verify(self, base_folios: list[dict]) -> list[dict]:
        """
        Reversibly encode a message of step sizes delta in {1, 2, 3} along RING9 into w0
        of body lines (with shuffled interior lines to erase any native correlation first),
        optionally coupling the line-start wheel state to interior col>=2, and assert 100% RT!
        """
        out = []
        tot_steps = 0
        for f in base_folios:
            # Shuffle body line interiors within folio to build clean baseline
            all_body = [list(ln) for p in f["paras"] for ln in p[1:]]
            self.rng.shuffle(all_body)
            bptr = 0
            out_paras = []
            for p in f["paras"]:
                body_len = len(p) - 1
                if body_len <= 0:
                    out_paras.append([list(p[0])])
                    continue
                pos = self.rng.randrange(len(RING9))
                deltas_true = []
                # Record reversible interior edits for 100% RT verification
                edit_log = []
                cur_body = []
                for ri in range(body_len):
                    ln = list(all_body[bptr])
                    bptr += 1
                    if ri > 0:
                        # Forward-biased message step along RING9 (75% forward 1..3, 25% backward -1..-2)
                        delta = self.rng.choice([1, 1, 2, 2, 3, -1, -2])
                        pos = (pos + delta) % len(RING9)
                        deltas_true.append(delta % len(RING9))
                    cls = RING9[pos]
                    ln[0] = self.rng.choice(self.w0_by_cls[cls])

                    # Optional coupling to col >= 2 (strictly beyond w0 -> w1 seam!)
                    if self.mode == "COUPLED_CLOCK" and len(ln) >= 4:
                        # If cls in {q, ch, sh} (high half of ring), bias interior k->t; else t->k
                        want_t = cls in ("q", "ch", "sh")
                        for j in range(2, len(ln)):
                            w = ln[j]
                            if want_t and "k" in w and "t" not in w and self.rng.random() < 0.35:
                                edit_log.append((ri, j, w))
                                ln[j] = w.replace("k", "t", 1)
                            elif (not want_t) and "t" in w and "k" not in w and self.rng.random() < 0.35:
                                edit_log.append((ri, j, w))
                                ln[j] = w.replace("t", "k", 1)
                    elif self.mode == "COUPLED_CORE" and len(ln) >= 4:
                        # Couple interior bench choice (ch <-> sh) to w0 class
                        want_sh = cls in ("y", "d", "q")
                        for j in range(2, len(ln)):
                            w = ln[j]
                            if want_sh and "ch" in w and "sh" not in w and self.rng.random() < 0.40:
                                edit_log.append((ri, j, w))
                                ln[j] = w.replace("ch", "sh", 1)
                            elif (not want_sh) and "sh" in w and "ch" not in w and self.rng.random() < 0.40:
                                edit_log.append((ri, j, w))
                                ln[j] = w.replace("sh", "ch", 1)
                    cur_body.append(ln)

                # Decode steps directly from w0 sequence and assert 100% RT!
                dec_pos = [RING9.index(w0_cls9(ln[0])) for ln in cur_body]
                dec_deltas = [(dec_pos[i + 1] - dec_pos[i]) % len(RING9) for i in range(len(dec_pos) - 1)]
                assert dec_deltas == deltas_true, f"RT step decode FAILED in {self.mode}!"
                tot_steps += len(dec_deltas)
                out_paras.append([list(p[0])] + cur_body)
            out.append({"folio": f["folio"], "idx": f["idx"], "paras": out_paras})
        print(f"  [RT OK] M79LineStepWheel({self.mode:14s}): {tot_steps:4d} decoded line steps (100.0% RT)")
        return out


def probe_w0_to_interior(folios: list[dict], n_perm: int = 80, seed: int = 7971) -> dict:
    """
    Tests whether w0 class OR step direction (w0[r-1] -> w0[r] forward vs backward along
    y->d->q->bench) couples to ANYTHING inside the same line strictly at col >= 2
    (beyond w0 -> w1 seam!), using within-folio permutation of w0 tags across body lines:
      1) F_kt_cls  : ANOVA-like variance of interior t/(k+t) across w0 classes (col >= 2)
      2) F_ee_cls  : variance of interior has_ee across w0 classes (col >= 2)
      3) F_bch_cls : variance of interior sh/(sh+ch) across w0 classes (col >= 2)
      4) F_len_cls : variance of line length across w0 classes
      5) F_m_cls   : variance of line-final -m rate across w0 classes
      6) MI_core   : conditional MI I(w0_cls; M_col_top40[col>=2] | folio_section) in mbit
      7) FWD_vs_BWD: difference in interior t/(k+t), has_ee, len, end_m between lines reached
                     by a FORWARD core step (y->d->q->ch/sh) vs BACKWARD step!
    """
    # Extract body line features strictly from col >= 2!
    rows = []
    for fi, fol in enumerate(folios):
        for par in fol["paras"]:
            body = par[1:]
            for ri, ln in enumerate(body):
                if len(ln) < 4:
                    continue
                c = w0_cls9(ln[0])
                if c not in RING9_SET:
                    continue
                prev_c = w0_cls9(body[ri - 1][0]) if ri > 0 else "NONE"
                step_dir = 1 if (prev_c, c) in CORE_FWD else (-1 if (prev_c, c) in CORE_BWD else 0)
                inter = ln[2:]
                n_k = sum(1 for w in inter if "k" in w and "t" not in w)
                n_t = sum(1 for w in inter if "t" in w and "k" not in w)
                n_ee = sum(1 for w in inter if "ee" in w)
                n_sh = sum(1 for w in inter if "sh" in w)
                n_ch = sum(1 for w in inter if "ch" in w)
                is_m = 1 if ln[-1].endswith("m") else 0
                cores = [m68_mod.col_collapse(w)[0] for w in inter]
                rows.append((fi, c, step_dir, n_k, n_t, n_ee, len(inter), n_sh, n_ch, len(ln), is_m, cores))

    # Top-35 cores for MI
    cc = Counter(m for r in rows for m in r[11] if m)
    top_m = {m for m, _ in cc.most_common(35)}

    def eval_feats(cur_rows):
        # Weighted chi2 / variance across RING9 classes for each feature
        by_c = defaultdict(lambda: [0, 0, 0, 0, 0, 0, 0, 0, 0])  # nk, nt, nee, nint, nsh, nch, sumlen, nm, nlines
        fwd_s = [0, 0, 0, 0, 0, 0, 0]  # nk, nt, nee, nint, sumlen, nm, nlines
        bwd_s = [0, 0, 0, 0, 0, 0, 0]
        cxy = Counter()
        cx = Counter()
        cy = Counter()
        n_m_tot = 0

        for fi, c, sdir, nk, nt, nee, nint, nsh, nch, llen, ism, cores in cur_rows:
            a = by_c[c]
            a[0] += nk; a[1] += nt; a[2] += nee; a[3] += nint
            a[4] += nsh; a[5] += nch; a[6] += llen; a[7] += ism; a[8] += 1
            if sdir == 1:
                fwd_s[0] += nk; fwd_s[1] += nt; fwd_s[2] += nee; fwd_s[3] += nint
                fwd_s[4] += llen; fwd_s[5] += ism; fwd_s[6] += 1
            elif sdir == -1:
                bwd_s[0] += nk; bwd_s[1] += nt; bwd_s[2] += nee; bwd_s[3] += nint
                bwd_s[4] += llen; bwd_s[5] += ism; bwd_s[6] += 1
            for m in cores:
                y = m if m in top_m else "__R__"
                cxy[(c, y)] += 1
                cx[c] += 1
                cy[y] += 1
                n_m_tot += 1

        def weighted_chi2(idx_num: int, idx_den: int, sum_den: bool = False) -> float:
            tot_n = sum(v[idx_num] for v in by_c.values())
            tot_d = sum((v[idx_num] + v[idx_den]) if sum_den else v[idx_den] for v in by_c.values())
            if tot_d == 0:
                return 0.0
            p0 = tot_n / tot_d
            denom_v = max(1e-6, p0 * (1.0 - p0))
            chi = 0.0
            for v in by_c.values():
                d = (v[idx_num] + v[idx_den]) if sum_den else v[idx_den]
                if d > 0:
                    p = v[idx_num] / d
                    chi += d * ((p - p0) ** 2) / denom_v
            return chi

        chi_kt = weighted_chi2(1, 0, sum_den=True)
        chi_ee = weighted_chi2(2, 3, sum_den=False)
        chi_sh = weighted_chi2(4, 5, sum_den=True)
        chi_m = weighted_chi2(7, 8, sum_den=False)
        # Line length F-stat numerator (sum n_c * (mean_c - mean_all)^2)
        tot_l = sum(v[6] for v in by_c.values())
        tot_n = max(1, sum(v[8] for v in by_c.values()))
        mu_l = tot_l / tot_n
        ss_len = sum(v[8] * ((v[6] / v[8] - mu_l) ** 2) for v in by_c.values() if v[8] > 0)

        mi_core = 1000.0 * sum(
            (c / n_m_tot) * math.log2((c * n_m_tot) / (cx[x] * cy[y]))
            for (x, y), c in cxy.items()
        ) if n_m_tot > 0 else 0.0

        d_kt_fb = (100.0 * fwd_s[1] / max(1, fwd_s[0] + fwd_s[1])) - (100.0 * bwd_s[1] / max(1, bwd_s[0] + bwd_s[1]))
        d_ee_fb = (100.0 * fwd_s[2] / max(1, fwd_s[3])) - (100.0 * bwd_s[2] / max(1, bwd_s[3]))
        d_len_fb = (fwd_s[4] / max(1, fwd_s[6])) - (bwd_s[4] / max(1, bwd_s[6]))
        return (chi_kt, chi_ee, chi_sh, ss_len, chi_m, mi_core, d_kt_fb, d_ee_fb, d_len_fb)

    obs = eval_feats(rows)

    # 80x within-folio permutation of (w0_cls, step_dir) across body lines!
    by_f = defaultdict(list)
    for idx_r, r in enumerate(rows):
        by_f[r[0]].append(idx_r)
    rng = random.Random(seed)
    nulls = []
    for _ in range(n_perm):
        pr = list(rows)
        for idxs in by_f.values():
            tags = [(rows[i][1], rows[i][2]) for i in idxs]
            rng.shuffle(tags)
            for i, (c2, sd2) in zip(idxs, tags):
                r = rows[i]
                pr[i] = (r[0], c2, sd2, r[3], r[4], r[5], r[6], r[7], r[8], r[9], r[10], r[11])
        nulls.append(eval_feats(pr))

    na = np.array(nulls)
    names = ("chi_kt", "chi_ee", "chi_sh", "ss_len", "chi_m", "mi_core", "d_kt_fb", "d_ee_fb", "d_len_fb")
    out = {"n_lines": len(rows)}
    for k_i, k in enumerate(names):
        mu = float(np.mean(na[:, k_i]))
        sd = max(1e-6, float(np.std(na[:, k_i])))
        out[k + "_obs"] = obs[k_i]
        out[k + "_ex"] = obs[k_i] - mu
        out[k + "_z"] = (obs[k_i] - mu) / sd
        out[k + "_p"] = int(np.sum(na[:, k_i] >= obs[k_i])) if not k.startswith("d_") else int(np.sum(np.abs(na[:, k_i]) >= abs(obs[k_i])))
    return out


# ---------------------------------------------------------------------------
# Main Runner
# ---------------------------------------------------------------------------

def main():
    print("=" * 112)
    print("M79 (Wave 3 — Family G1): Audit of Downward Line-Start Flow (y -> d -> q -> bench)")
    print("and Coupling to Line Interior (col >= 2) + 100%-RT Line-Step Wheel (ZL + IT, B + A)")
    print("=" * 112)

    b_zl = load_lang("zl", "B")
    b_it = load_lang("it", "B")
    a_zl = load_lang("zl", "A")
    a_it = load_lang("it", "A")
    m66_f = m77_mod.build_m66_codex_as_folios(7966)

    print("\n--- 1. Round-Trip Verification of M79LineStepWheel ---")
    p_auto = M79LineStepWheel(b_zl, "AUTONOMOUS", seed=7951).encode_and_verify(b_zl)
    p_clk = M79LineStepWheel(b_zl, "COUPLED_CLOCK", seed=7952).encode_and_verify(b_zl)
    p_core = M79LineStepWheel(b_zl, "COUPLED_CORE", seed=7953).encode_and_verify(b_zl)

    print("\n--- 2. PART 1: Confounder Audit of w0 Downward Flow (BODY lines r >= 1, 250x perms) ---")
    hdr1 = (
        f"{'Corpus':16s} | {'N_pr':>4s} | {'T_asym':>6s} {'S_cor':>6s} | "
        f"{'N1_in(zT/zS)':>13s} | {'N2_top(zT/zS)':>13s} | {'N3_T+B(zT/zS)':>13s} | "
        f"{'N4_End(zT/zS)':>13s} | {'NO_M(zT/zS)':>12s}"
    )
    print(hdr1)
    print("-" * len(hdr1))
    for name, corp in [
        ("PLANT_AUTON_W0", p_auto),
        ("M66_0PT_CODEX",  m66_f),
        ("CURRIER_B_ZL",   b_zl),
        ("CURRIER_B_IT",   b_it),
        ("CURRIER_A_ZL",   a_zl),
        ("CURRIER_A_IT",   a_it),
    ]:
        r = audit_w0_flow(corp, body_only=True, n_perm=250, seed=7901)
        print(
            f"{name:16s} | {r['n_pairs']:4d} | {r['obs_t']:6.1f} {r['obs_sc']:+6.2f} | "
            f"{r['N1_in'][0]:+5.1f}/{r['N1_in'][2]:+5.1f}  | {r['N2_top'][0]:+5.1f}/{r['N2_top'][2]:+5.1f}  | "
            f"{r['N3_top_bot'][0]:+5.1f}/{r['N3_top_bot'][2]:+5.1f}  | "
            f"{r['N4_prev_end'][0]:+5.1f}/{r['N4_prev_end'][2]:+5.1f}  | {r['NO_M_zt']:+5.1f}/{r['NO_M_zsc']:+5.1f}"
        )
        if name in ("CURRIER_B_ZL", "CURRIER_B_IT", "CURRIER_A_ZL"):
            cp = r["core_pairs"]
            cstr = ", ".join(f"{a}->{b}:{v[0]}:{v[1]}" for (a, b), v in cp.items())
            print(f"    [core {name}] {cstr}  (p_N4: T={r['N4_prev_end'][1]}/250, S={r['N4_prev_end'][3]}/250)")

    print("\n--- 3. PART 2: Coupling of w0 Class & Step Direction to Line Interior (STRICTLY col >= 2, 80x within-folio perm) ---")
    hdr2 = (
        f"{'Corpus':16s} | {'k/t(z,p)':>11s} | {'ee(z,p)':>11s} | {'sh/ch(z,p)':>11s} | "
        f"{'len(z,p)':>11s} | {'endM(z,p)':>11s} | {'MI_core(mbit,p)':>15s} | {'Fwd-Bwd(kt/ee/len)':>20s}"
    )
    print(hdr2)
    print("-" * len(hdr2))
    for name, corp in [
        ("PLANT_AUTON_W0", p_auto),
        ("PLANT_CPL_CLK",  p_clk),
        ("PLANT_CPL_CORE", p_core),
        ("M66_0PT_CODEX",  m66_f),
        ("CURRIER_B_ZL",   b_zl),
        ("CURRIER_B_IT",   b_it),
        ("CURRIER_A_ZL",   a_zl),
        ("CURRIER_A_IT",   a_it),
    ]:
        v = probe_w0_to_interior(corp, n_perm=80, seed=7971)
        fb = f"{v['d_kt_fb_obs']:+5.1f}/{v['d_ee_fb_obs']:+4.1f}/{v['d_len_fb_obs']:+4.2f}"
        print(
            f"{name:16s} | {v['chi_kt_z']:+5.1f} {v['chi_kt_p']:2d}/80 | {v['chi_ee_z']:+5.1f} {v['chi_ee_p']:2d}/80 | "
            f"{v['chi_sh_z']:+5.1f} {v['chi_sh_p']:2d}/80 | {v['ss_len_z']:+5.1f} {v['ss_len_p']:2d}/80 | "
            f"{v['chi_m_z']:+5.1f} {v['chi_m_p']:2d}/80 | {v['mi_core_ex']:+8.2f} {v['mi_core_p']:2d}/80 | {fb:>20s}"
        )


if __name__ == "__main__":
    main()
