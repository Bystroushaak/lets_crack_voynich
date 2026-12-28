#!/usr/bin/env python3
"""
M96: Seam-Residual Channel Audit After Subtracting M94 L7 (S_t = -log2 P_L7(w_t) and
Prefix-Seam Surprisal S_P(t)) on Blind EVEN Currier B (ZL + IT).

Calibrated by 3 strict 100.0% Round-Trip Latin Plants on top of 0-PT M94MinimalQuantWheel:
  1. PLANT_RARE_LAT15  : 15% of tokens carry coherent medieval Latin (topical 1-to-2 rare B words
                         so injected Latin stays in the TOP-20% L7 surprisal tail S_t!).
  2. PLANT_ANTI_SEAM15 : 15% of tokens carry coherent medieval Latin encoded in anti-seam
                         prefixes (high S_P(t), against prev_E / prev_SH!).
  3. PLANT_SEAM_VIOL   : ~11% explicit seam-violation tokens (q- after -n/-m/<->) carry Latin.

Detectors (all strictly blind ODD -> EVEN, ZL + IT vs 0-PT M94 vs Plants):
  - D1_XBIF_TOP20 : Cross-bifolio co-occurrence (task-10) on TOP-20% high-S_t words (50x within-quire)
  - D2_COND_BG    : Condensed-stream bigram repeats & MI on TOP-20% S_t and TOP-20% S_P (50x within-folio)
  - D3_SURP_QMI   : 2nd-order MI(Q(S_{t-1}); Q(S_t)) & LZMA on ALL tokens vs BODY_KNOWN_INTERIOR
  - D4_SEAM_VIOL  : Cross-bifolio & condensed bigrams strictly inside explicit q- after -n/-m/<-> violations
"""

from __future__ import annotations

import importlib.util
import lzma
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
from box.sources import corpora


def load_module(name: str, rel_path: str):
    p = Path(__file__).resolve().parent.parent / rel_path
    spec = importlib.util.spec_from_file_location(name, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


m59_mod = load_module("m59_mod", "2026-12-24_lab_m59_unified_codex_pme_closure/machine.py")
m80_mod = load_module("m80_mod", "2026-12-25_lab_m80_two_layer_clock_cipher/machine.py")
m94_mod = load_module("m94_mod", "2026-12-25_lab_m94_blind_odd_even_entropy_budget/machine.py")


def load_latin_words(min_len: int = 4, max_n: int = 30000) -> list[str]:
    out = []
    for chunk in corpora.words("latin"):
        for w in chunk:
            w_clean = "".join(ch for ch in w.lower() if "a" <= ch <= "z")
            if len(w_clean) >= min_len:
                out.append(w_clean)
                if len(out) >= max_n:
                    return out
    return out


# ---------------------------------------------------------------------------
# 100% RT Residual Latin Plants (Guaranteed to sit in the extracted residual!)
# ---------------------------------------------------------------------------

def build_plant_rare_latin(
    base_brk: list[dict],
    real_b_counts: Counter,
    latin_words: list[str],
    rate: float = 0.15,
    seed: int = 9601,
) -> tuple[list[dict], int]:
    """
    100% RT Plant: maps Latin words (content words, freq <= 40 in Latin) 1-to-1 onto
    rare real Currier B words (freq 1-3 in B) so that even after ODD training, the
    injected Latin words remain in the TOP-20% L7 surprisal tail S_t!
    """
    rng = random.Random(seed)
    lc = Counter(latin_words)
    # Content-bearing Latin words (not ultra-frequent function words, so they stay rare/high-S_t)
    lat_vocab = [w for w, c in lc.items() if 3 <= c <= 45]
    rng.shuffle(lat_vocab)
    rare_b = [w for w, c in real_b_counts.items() if 1 <= c <= 4]
    rng.shuffle(rare_b)

    n_map = min(len(lat_vocab), len(rare_b), 2500)
    lat2b = {lat_vocab[i]: rare_b[i] for i in range(n_map)}
    b2lat = {rare_b[i]: lat_vocab[i] for i in range(n_map)}
    lat_stream = [w for w in latin_words if w in lat2b]

    l_ptr = 0
    n_inj = 0
    out_brk = []
    for f in base_brk:
        out_paras = []
        for par in f["paras"]:
            out_lines = []
            for ln in par:
                out_w = []
                for w in ln["words"]:
                    if rng.random() < rate:
                        lw = lat_stream[l_ptr % len(lat_stream)]
                        l_ptr += 1
                        cw = lat2b[lw]
                        assert b2lat[cw] == lw
                        out_w.append(cw)
                        n_inj += 1
                    else:
                        out_w.append(w)
                out_lines.append({"words": out_w, "breaks": set(ln["breaks"])})
            out_paras.append(out_lines)
        out_brk.append({"folio": f["folio"], "idx": f["idx"], "paras": out_paras})
    return out_brk, n_inj


def build_plant_anti_seam_latin(
    base_brk: list[dict],
    real_b_counts: Counter,
    latin_words: list[str],
    mode: str = "anti_seam",
    seed: int = 9602,
) -> tuple[list[dict], int]:
    """
    100% RT Plant: injects coherent medieval Latin exclusively into anti-seam prefix choices:
      - mode='anti_seam': uses rare prefix words (p-/f-/s-/l- initial) right after sh/ch/-y
        (where q- is strongly expected!) -> high S_P(t) even for moderate-frequency words.
      - mode='seam_viol': uses q-initial real B words right after -n/-m/<-> break.
    """
    rng = random.Random(seed)
    lat_top = [w for w, _ in Counter(latin_words).most_common(900)]
    if mode == "seam_viol":
        pool = [w for w, c in sorted(real_b_counts.items(), key=lambda x: x[1]) if w.startswith("q")]
    else:
        pool = [w for w, c in sorted(real_b_counts.items(), key=lambda x: x[1]) if w[:1] in ("p", "f", "l", "r")]

    n_map = min(len(lat_top), len(pool))
    lat2b = {lat_top[i]: pool[i] for i in range(n_map)}
    b2lat = {pool[i]: lat_top[i] for i in range(n_map)}
    lat_stream = [w for w in latin_words if w in lat2b]

    l_ptr = 0
    n_inj = 0
    out_brk = []
    for f in base_brk:
        out_paras = []
        for par in f["paras"]:
            out_lines = []
            for ln in par:
                ws = ln["words"]
                brks = ln["breaks"]
                out_w = []
                prev_w = ""
                for wi, w in enumerate(ws):
                    do_inj = False
                    if mode == "seam_viol":
                        if (wi > 0 and (wi - 1) in brks) or prev_w.endswith("n") or prev_w.endswith("m"):
                            if rng.random() < 0.70:
                                do_inj = True
                    else:
                        if wi > 0 and (wi - 1) not in brks and (m94_mod.word_sh_ch(prev_w) or prev_w.endswith("y")):
                            if rng.random() < 0.35:
                                do_inj = True
                    if do_inj:
                        lw = lat_stream[l_ptr % len(lat_stream)]
                        l_ptr += 1
                        cw = lat2b[lw]
                        assert b2lat[cw] == lw
                        out_w.append(cw)
                        n_inj += 1
                        prev_w = "" if (wi in brks) else cw
                    else:
                        out_w.append(w)
                        prev_w = "" if (wi in brks) else w
                out_lines.append({"words": out_w, "breaks": set(brks)})
            out_paras.append(out_lines)
        out_brk.append({"folio": f["folio"], "idx": f["idx"], "paras": out_paras})
    return out_brk, n_inj


# ---------------------------------------------------------------------------
# Causal Blind L7 & S_P Extractor (reusing M94 BlindEntropyBudgetModel)
# ---------------------------------------------------------------------------

def extract_blind_surprisals(odd_brk: list[dict], even_brk: list[dict], codex_meta: dict) -> list[dict]:
    bud = m94_mod.BlindEntropyBudgetModel(codex_meta)
    bud.fit(odd_brk)

    bif_word_c = defaultdict(Counter)
    bif_word_tot = Counter()
    bif_m_c = defaultdict(Counter)
    bif_m_tot = Counter()
    bif_e_c = defaultdict(Counter)
    bif_e_tot = Counter()

    scored_folios = []
    for f in even_brk:
        fname = f["folio"]
        meta = codex_meta.get(fname, {})
        bif_id = meta.get("bifolio_id", fname)
        quire = meta.get("quire", "Q0")
        fol_word_c = Counter()
        fol_word_tot = 0
        fol_paras = []

        for par in f["paras"]:
            prev_w0_c = None
            prev_line_last_kt = -1
            par_toks = []
            for ri, ln in enumerate(par):
                ws = ln["words"]
                brks = ln["breaks"]
                prev_w = ""
                prev_ec = "START"
                prev_sh = 0
                clk = 0
                prev_gal = -1
                line_last_kt = -1

                for wi, w in enumerate(ws):
                    ok, p, m, e = m94_mod.strict_pme(w)
                    is_body_int = (ri > 0 and wi > 0 and wi < len(ws) - 1 and wi not in brks and (wi - 1) not in brks)
                    pos_tag = (
                        "W0" if wi == 0 else
                        ("AFTER_BRK" if (wi - 1) in brks else
                         ("BEFORE_BRK" if wi in brks else
                          ("END" if wi == len(ws) - 1 else "MID")))
                    )
                    p_l0b = bud.prob_l0b_uni(w)
                    p_l3_pme = bud._wrap_pme(True, w, bud._prob_m_marg(m) * bud._prob_pe_given_m(p, e, m)) if ok else bud._wrap_pme(False, w, 0.0)
                    p_l3 = 0.55 * p_l3_pme + 0.45 * p_l0b

                    ec_key = (prev_ec, prev_sh, 1 if wi == 0 else (2 if (wi - 1) in brks else 0))
                    if ok:
                        p_p_seam = (bud.c_p_given_ec[ec_key][p] + 10.0 * bud._prob_p_marg(p)) / (bud.c_p_given_ec_tot[ec_key] + 10.0)
                        p_m_seam = (bud.c_m_given_ecp[(prev_ec, p)][m] + 18.0 * bud._prob_m_marg(m)) / (bud.c_m_given_ecp_tot[(prev_ec, p)] + 18.0)
                        p_e_seam = (bud.c_e_given_me[(m, prev_ec)][e] + 10.0 * bud._prob_e_given_m(e, m)) / (bud.c_e_given_me_tot[(m, prev_ec)] + 10.0)
                        p_seam_w = bud._wrap_pme(True, w, p_p_seam * p_m_seam * p_e_seam)
                        p_l4 = (1.0 - bud.w_l4_seam) * p_l3 + bud.w_l4_seam * p_seam_w
                        s_p = -math.log2(max(p_p_seam, 1e-300))
                    else:
                        p_l4 = p_l3
                        s_p = 4.0

                    if prev_w and bud.c_w_bg_tot[prev_w] > 0:
                        n_bg = bud.c_w_bg_tot[prev_w]
                        alpha_wb = max(4.0, 2.5 * len(bud.c_w_bg[prev_w]))
                        p_l5 = (bud.c_w_bg[prev_w][w] + alpha_wb * p_l4) / (n_bg + alpha_wb)
                    else:
                        p_l5 = p_l4

                    if pos_tag != "MID":
                        n_pos = bud.c_w_pos_tot[pos_tag]
                        alpha_pos = max(15.0, 2.0 * len(bud.c_w_pos[pos_tag]))
                        p_pos_w = (bud.c_w_pos[pos_tag][w] + alpha_pos * p_l5) / (n_pos + alpha_pos)
                        p_l6 = 0.72 * p_l5 + 0.28 * p_pos_w
                    else:
                        p_l6 = p_l5

                    if wi == 0 and prev_w0_c is not None:
                        wc = m94_mod.word_w0_char(w)
                        tot_m = sum(bud.c_w0_marg.values())
                        p_wc_m = (bud.c_w0_marg[wc] + 1.0) / (tot_m + 20.0)
                        p_wc_c = (bud.c_w0_trans[prev_w0_c][wc] + 18.0 * p_wc_m) / (bud.c_w0_trans_tot[prev_w0_c] + 18.0)
                        p_l6 = p_l6 * (0.75 + 0.25 * (p_wc_c / p_wc_m))

                    kt = m80_mod.word_kt(w)
                    if kt != -1:
                        cbin = min(clk, 4)
                        k_ctx = (cbin, prev_gal, prev_line_last_kt if clk == 0 else -2)
                        tot_km = bud.c_kt_marg[0] + bud.c_kt_marg[1]
                        p_kt_m = (bud.c_kt_marg[kt] + 1.0) / (tot_km + 2.0)
                        p_kt_c = (bud.c_kt_clk[k_ctx][kt] + 25.0 * p_kt_m) / (bud.c_kt_clk_tot[k_ctx] + 25.0)
                        p_l6 = p_l6 * (0.60 + 0.40 * (p_kt_c / p_kt_m))

                    if fol_word_tot > 0:
                        p_fc = fol_word_c[w] / fol_word_tot
                        lam_f = 0.14 * (fol_word_tot / (fol_word_tot + 60.0))
                    else:
                        p_fc, lam_f = 0.0, 0.0
                    if bif_word_tot[bif_id] > 0:
                        p_bc = bif_word_c[bif_id][w] / bif_word_tot[bif_id]
                        lam_b = 0.08 * (bif_word_tot[bif_id] / (bif_word_tot[bif_id] + 100.0))
                    else:
                        p_bc, lam_b = 0.0, 0.0
                    if ok and bif_m_tot[bif_id] > 0:
                        p_bp = bud._wrap_pme(
                            True, w,
                            ((bif_m_c[bif_id][m] + 18.0 * bud._prob_m_marg(m)) / (bif_m_tot[bif_id] + 18.0))
                            * bud._prob_p_given_m(p, m)
                            * ((bif_e_c[bif_id][e] + 18.0 * bud._prob_e_given_m(e, m)) / (bif_e_tot[bif_id] + 18.0))
                        )
                        lam_bp = 0.08 * (bif_m_tot[bif_id] / (bif_m_tot[bif_id] + 100.0))
                    else:
                        p_bp, lam_bp = 0.0, 0.0

                    p_l7 = (1.0 - lam_f - lam_b - lam_bp) * p_l6 + lam_f * p_fc + lam_b * p_bc + lam_bp * p_bp
                    s_t = -math.log2(max(p_l7, 1e-300))

                    is_seam_viol = (
                        w.startswith("q") and (
                            (wi > 0 and (wi - 1) in brks)
                            or prev_w.endswith("n")
                            or prev_w.endswith("m")
                        )
                    )

                    par_toks.append({
                        "w": w,
                        "s_t": s_t,
                        "s_p": s_p,
                        "is_viol": is_seam_viol,
                        "is_known": (bud.c_w[w] > 0),
                        "is_body_int": is_body_int,
                    })

                    fol_word_c[w] += 1; fol_word_tot += 1
                    bif_word_c[bif_id][w] += 1; bif_word_tot[bif_id] += 1
                    if ok:
                        bif_m_c[bif_id][m] += 1; bif_m_tot[bif_id] += 1
                        bif_e_c[bif_id][e] += 1; bif_e_tot[bif_id] += 1
                    if wi == 0:
                        prev_w0_c = m94_mod.word_w0_char(w)
                    if kt != -1:
                        clk += 1; prev_gal = kt; line_last_kt = kt
                    if wi in brks:
                        prev_w = ""; prev_ec = "BRK"; prev_sh = 0
                    else:
                        prev_w = w; prev_ec = m94_mod.word_e_class(w); prev_sh = 1 if m94_mod.word_sh_ch(w) else 0
                prev_line_last_kt = line_last_kt
            if par_toks:
                fol_paras.append(par_toks)
        scored_folios.append({"folio": fname, "bif_id": bif_id, "quire": quire, "paras": fol_paras})
    return scored_folios


# ---------------------------------------------------------------------------
# Four Orthogonal Residual Detectors
# ---------------------------------------------------------------------------

def cross_bifolio_company_score(para_word_sets: list[tuple[str, set[str]]]) -> int:
    pair_bifs = defaultdict(set)
    for bif_id, wset in para_word_sets:
        ws = sorted(wset)[:45]
        for i in range(len(ws)):
            a = ws[i]
            for j in range(i + 1, len(ws)):
                pair_bifs[(a, ws[j])].add(bif_id)
    return sum(1 for bifs in pair_bifs.values() if len(bifs) >= 2)


def eval_d1_cross_bifolio(scored_folios: list[dict], top_frac: float = 0.20, mode: str = "top_s", n_perm: int = 50, seed: int = 9610):
    quire_paras = defaultdict(list)
    for f in scored_folios:
        vals = [t["s_p"] if mode == "top_sp" else t["s_t"] for p in f["paras"] for t in p]
        if not vals:
            continue
        thresh = float(np.quantile(vals, 1.0 - top_frac))
        for p in f["paras"]:
            if mode == "seam_viol":
                rw = [t["w"] for t in p if t["is_viol"]]
            elif mode == "top_sp":
                rw = [t["w"] for t in p if t["s_p"] >= thresh]
            else:
                rw = [t["w"] for t in p if t["s_t"] >= thresh]
            if len(rw) >= 2:
                quire_paras[f["quire"]].append((f["bif_id"], rw))

    df_c = Counter()
    for plist in quire_paras.values():
        for _, rw in plist:
            for w in set(rw):
                df_c[w] += 1
    valid_w = {w for w, c in df_c.items() if 2 <= c <= 25}

    obs_sets = []
    q_filtered = defaultdict(list)
    for q, plist in quire_paras.items():
        for bif, rw in plist:
            fw = [w for w in rw if w in valid_w]
            if len(fw) >= 2:
                obs_sets.append((bif, set(fw)))
                q_filtered[q].append((bif, fw))

    obs = cross_bifolio_company_score(obs_sets)
    rng = random.Random(seed)
    nulls = []
    for _ in range(n_perm):
        sh_sets = []
        for q, plist in q_filtered.items():
            pool = [w for _, fw in plist for w in fw]
            rng.shuffle(pool)
            idx = 0
            for bif, fw in plist:
                L = len(fw)
                sh_sets.append((bif, set(pool[idx: idx + L])))
                idx += L
        nulls.append(cross_bifolio_company_score(sh_sets))

    mu = float(np.mean(nulls))
    sd = float(np.std(nulls)) + 1e-9
    return {"obs": obs, "z": (obs - mu) / sd, "p": sum(1 for v in nulls if v >= obs), "n_perm": n_perm}


def eval_d2_condensed_stream(scored_folios: list[dict], top_frac: float = 0.20, mode: str = "top_s", n_perm: int = 50, seed: int = 9620):
    fol_streams = []
    for f in scored_folios:
        vals = [t["s_p"] if mode == "top_sp" else t["s_t"] for p in f["paras"] for t in p]
        if not vals:
            continue
        thresh = float(np.quantile(vals, 1.0 - top_frac))
        stream = []
        for p in f["paras"]:
            for t in p:
                if mode == "seam_viol":
                    if t["is_viol"]:
                        stream.append(t["w"])
                elif mode == "top_sp":
                    if t["s_p"] >= thresh:
                        stream.append(t["w"])
                else:
                    if t["s_t"] >= thresh:
                        stream.append(t["w"])
        if len(stream) >= 4:
            fol_streams.append(stream)

    def bg_repeats_and_mi(streams: list[list[str]]) -> tuple[int, float]:
        bg = Counter()
        u1, u2 = Counter(), Counter()
        n = 0
        for st in streams:
            for i in range(len(st) - 1):
                a, b = st[i], st[i + 1]
                if a == b:
                    continue
                bg[(a, b)] += 1; u1[a] += 1; u2[b] += 1; n += 1
        rep = sum(c - 1 for c in bg.values() if c >= 2)
        mi = 1000.0 * sum((c / n) * math.log2((c * n) / (u1[a] * u2[b])) for (a, b), c in bg.items()) if n > 0 else 0.0
        return rep, mi

    obs_rep, obs_mi = bg_repeats_and_mi(fol_streams)
    rng = random.Random(seed)
    n_reps, n_mis = [], []
    for _ in range(n_perm):
        sh = []
        for st in fol_streams:
            cp = list(st)
            rng.shuffle(cp)
            sh.append(cp)
        r, m = bg_repeats_and_mi(sh)
        n_reps.append(r); n_mis.append(m)

    rep_ex = obs_rep - float(np.mean(n_reps))
    rep_z = rep_ex / (float(np.std(n_reps)) + 1e-9)
    return {
        "rep_ex": rep_ex, "rep_z": rep_z, "p_rep": sum(1 for v in n_reps if v >= obs_rep),
        "mi_ex": obs_mi - float(np.mean(n_mis)), "n_tok": sum(len(s) for s in fol_streams),
    }


def eval_d3_surprisal_sequence(scored_folios: list[dict], body_known_only: bool = False, n_perm: int = 40, seed: int = 9630):
    fol_qs = []
    for f in scored_folios:
        if body_known_only:
            s_vals = [t["s_t"] for p in f["paras"] for t in p if t["is_body_int"] and t["is_known"]]
        else:
            s_vals = [t["s_t"] for p in f["paras"] for t in p]
        if len(s_vals) < 12:
            continue
        q25, q50, q75 = np.quantile(s_vals, [0.25, 0.50, 0.75])
        qs = [0 if v < q25 else (1 if v < q50 else (2 if v < q75 else 3)) for v in s_vals]
        fol_qs.append(qs)

    def mi_and_lzma(qlists: list[list[int]]) -> tuple[float, float]:
        bg = Counter()
        u1, u2 = Counter(), Counter()
        n = 0
        raw = bytearray()
        for qs in qlists:
            for i in range(len(qs) - 1):
                a, b = qs[i], qs[i + 1]
                bg[(a, b)] += 1; u1[a] += 1; u2[b] += 1; n += 1
            raw.extend(bytes(qs))
            raw.append(255)
        mi = 1000.0 * sum((c / n) * math.log2((c * n) / (u1[a] * u2[b])) for (a, b), c in bg.items()) if n > 0 else 0.0
        comp_bits = 8.0 * len(lzma.compress(bytes(raw), preset=3))
        return mi, 1000.0 * comp_bits / max(1, sum(len(q) for q in qlists))

    obs_mi, obs_lz = mi_and_lzma(fol_qs)
    rng = random.Random(seed)
    n_mis, n_lzs = [], []
    for _ in range(n_perm):
        sh = []
        for qs in fol_qs:
            cp = list(qs)
            rng.shuffle(cp)
            sh.append(cp)
        m, lz = mi_and_lzma(sh)
        n_mis.append(m); n_lzs.append(lz)

    return {
        "mi_ex": obs_mi - float(np.mean(n_mis)),
        "p_mi": sum(1 for v in n_mis if v >= obs_mi),
        "lz_gain": float(np.mean(n_lzs)) - obs_lz,
        "p_lz": sum(1 for v in n_lzs if v <= obs_lz),
    }


def main():
    print("=" * 124)
    print("M96: Seam-Residual Channel Audit After Subtracting M94 L7 (S_t & S_P) on Blind EVEN Currier B (ZL + IT)")
    print("=" * 124)

    codex_meta = m59_mod.load_codex_meta()
    b_zl_brk = m80_mod.load_lang_with_breaks("zl", "B")
    b_it_brk = m80_mod.load_lang_with_breaks("it", "B")
    real_b_counts = Counter(w for f in b_zl_brk for p in f["paras"] for ln in p for w in ln["words"])
    latin_words = load_latin_words(min_len=4, max_n=30000)

    odd_zl = [f for f in b_zl_brk if f["idx"] % 2 == 1]
    m94_wheel = m94_mod.M94MinimalQuantWheel(odd_zl, seed=9600)
    m94_brk, _ = m94_wheel.generate(b_zl_brk, codex_meta, seed=9601)

    pr15_brk, n_r15 = build_plant_rare_latin(m94_brk, real_b_counts, latin_words, rate=0.15, seed=9602)
    pas_brk, n_as = build_plant_anti_seam_latin(m94_brk, real_b_counts, latin_words, mode="anti_seam", seed=9603)
    psv_brk, n_sv = build_plant_anti_seam_latin(m94_brk, real_b_counts, latin_words, mode="seam_viol", seed=9604)
    print(f"  100.0% RT Plants injected: PLANT_RARE_LAT15={n_r15} tok, PLANT_ANTI_SEAM15={n_as} tok, PLANT_SEAM_VIOL={n_sv} tok")

    corpora_list = [
        ("PLANT_RARE_LAT15",  pr15_brk),
        ("PLANT_ANTI_SEAM15", pas_brk),
        ("PLANT_SEAM_VIOL",   psv_brk),
        ("M94_NULL_0PT",      m94_brk),
        ("CURRIER_B_ZL",      b_zl_brk),
        ("CURRIER_B_IT",      b_it_brk),
    ]

    scored_cache = {}
    for name, c_brk in corpora_list:
        c_odd = [f for f in c_brk if f["idx"] % 2 == 1]
        c_even = [f for f in c_brk if f["idx"] % 2 == 0]
        scored_cache[name] = extract_blind_surprisals(c_odd, c_even, codex_meta)

    print("\n--- TABLE 1: TOP-20% High-Surprisal S_t (L7) & Anti-Seam S_P Channels (Blind ODD -> EVEN) ---")
    hdr1 = (
        f"{'Corpus':18s} | {'D1_St_XBif (p)':>15s} | {'D2_St_BG   z (p)':>18s} | "
        f"{'D1_Sp_XBif (p)':>15s} | {'D2_Sp_BG   z (p)':>18s}"
    )
    print(hdr1)
    print("-" * len(hdr1))
    for name, _ in corpora_list:
        sc = scored_cache[name]
        d1s = eval_d1_cross_bifolio(sc, top_frac=0.20, mode="top_s", n_perm=50, seed=9610)
        d2s = eval_d2_condensed_stream(sc, top_frac=0.20, mode="top_s", n_perm=50, seed=9620)
        d1p = eval_d1_cross_bifolio(sc, top_frac=0.20, mode="top_sp", n_perm=50, seed=9611)
        d2p = eval_d2_condensed_stream(sc, top_frac=0.20, mode="top_sp", n_perm=50, seed=9621)
        print(
            f"{name:18s} | {d1s['z']:+6.2f} ({d1s['p']:2d}/50) | {d2s['rep_ex']:+5.1f} {d2s['rep_z']:+5.1f} ({d2s['p_rep']:2d}/50) | "
            f"{d1p['z']:+6.2f} ({d1p['p']:2d}/50) | {d2p['rep_ex']:+5.1f} {d2p['rep_z']:+5.1f} ({d2p['p_rep']:2d}/50)"
        )

    print("\n--- TABLE 2: Explicit Seam-Violation (q- after -n/-m/<->) & Surprisal Stream D3_QMI (ALL vs BODY_KNOWN_INT) ---")
    hdr2 = (
        f"{'Corpus':18s} | {'N_v':>4s} {'D4_XBif (p)':>13s} {'D4_BG   z (p)':>17s} | "
        f"{'D3_ALL_QMI (p)':>16s} {'D3_ALL_LZ (p)':>15s} | {'D3_BODY_QMI (p)':>16s} {'D3_BODY_LZ (p)':>15s}"
    )
    print(hdr2)
    print("-" * len(hdr2))
    for name, _ in corpora_list:
        sc = scored_cache[name]
        d4x = eval_d1_cross_bifolio(sc, mode="seam_viol", n_perm=50, seed=9640)
        d4b = eval_d2_condensed_stream(sc, mode="seam_viol", n_perm=50, seed=9641)
        d3a = eval_d3_surprisal_sequence(sc, body_known_only=False, n_perm=40, seed=9630)
        d3b = eval_d3_surprisal_sequence(sc, body_known_only=True, n_perm=40, seed=9631)
        print(
            f"{name:18s} | {d4b['n_tok']:4d} {d4x['z']:+5.2f} ({d4x['p']:2d}/50) {d4b['rep_ex']:+5.1f} {d4b['rep_z']:+4.1f} ({d4b['p_rep']:2d}/50) | "
            f"{d3a['mi_ex']:+6.2f}m ({d3a['p_mi']:2d}/40) {d3a['lz_gain']:+5.1f}m ({d3a['p_lz']:2d}/40) | "
            f"{d3b['mi_ex']:+6.2f}m ({d3b['p_mi']:2d}/40) {d3b['lz_gain']:+5.1f}m ({d3b['p_lz']:2d}/40)"
        )


if __name__ == "__main__":
    main()
