#!/usr/bin/env python3
"""
M66: Unified 21/21 Constructive Codex + Within-Line Gallows-State Closure (0 Plaintext, 100% RT).

Extends M59FullCodexPMEWheel (18/18 baseline trained strictly on ODD folios) with
the exact 3 beyond-1-step signals that survived 30x chain_words + Berkson collider
control in M64 & the FIRST_LINE topic-sharing correction from M63:
  [19a] Within-line k -> t drift (strongest in o-, line-reset)
  [19b] Within-line residual ee decay in qo- (independent of Berkson seam)
  [20]  Within-line across-gap (gap>=2) t->t / k->k gallows memory
  [21]  FIRST_LINE non-p/f topic sharing (FIRST<->OWN_BODY > FIRST<->DIFF_BODY == FIRST<->OTHER_FIRST)

Methodological note (per fable_astrolab #99):
Reproducing 21/21 fingerprints with 0 plaintext proves these 21 statistical & codicological
features do NOT require an underlying natural-language plaintext; it complements (rather
than replaces) the direct calibrated cipher refutations in M26-M58.
"""

from __future__ import annotations

import importlib.util
import math
import os
import random
import re
import sys
from collections import Counter, defaultdict

from pathlib import Path
import numpy as np

ROOT = str(Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab")
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import harness

harness.attach_voynich_box()


# Load M59 module directly to reuse exact load_b_data, evaluate_18, and base class
def load_m59():
    p = str(Path(__file__).resolve().parent.parent / "2026-12-24_lab_m59_unified_codex_pme_closure" / "machine.py")
    spec = importlib.util.spec_from_file_location("m59_mod", p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


m59_mod = load_m59()
pme_split = m59_mod.pme_split
col_collapse = m59_mod.col_collapse
weighted_choice = m59_mod.weighted_choice


# ---------------------------------------------------------------------------
# Extended 100%-RT Machine: M66Unified21CodexWheel
# ---------------------------------------------------------------------------

class M66Unified21CodexWheel(m59_mod.M59FullCodexPMEWheel):
    """
    Strictly reversible 100%-RT codex + PME + within-line gallows-state machine,
    trained strictly on ODD folios (0 plaintext).
    """

    def generate_codex(
        self, pages_meta: list[dict], paras: list[dict], seed: int = 6602
    ) -> tuple[list[list[str]], list[dict], float]:
        rng = random.Random(seed)

        all_p_keys = [k for k, _ in self.all_p.most_common(40)]
        all_m_keys = [k for k, _ in self.all_m.most_common(250)]
        all_e_keys = [k for k, _ in self.all_e.most_common(60)]

        # 1. Empirical (I, H) macro-knob multipliers from ODD folios
        ih_p_mult, ih_m_mult, ih_e_mult = {}, {}, {}
        tot_p = sum(self.all_p.values())
        tot_m = sum(self.all_m.values())
        tot_e = sum(self.all_e.values())
        for ih in set((m["I"], m["H"]) for m in pages_meta):
            cp = self.ih_p_bias.get(ih, self.all_p)
            cm = self.ih_m_bias.get(ih, self.all_m)
            ce = self.ih_e_bias.get(ih, self.all_e)
            tp, tm, te = max(1, sum(cp.values())), max(1, sum(cm.values())), max(1, sum(ce.values()))
            ih_p_mult[ih] = {k: ((cp[k] + 2.0) / (tp + 80.0)) / ((self.all_p[k] + 2.0) / (tot_p + 80.0)) for k in all_p_keys}
            ih_m_mult[ih] = {k: ((cm[k] + 2.0) / (tm + 500.0)) / ((self.all_m[k] + 2.0) / (tot_m + 500.0)) for k in all_m_keys}
            ih_e_mult[ih] = {k: ((ce[k] + 2.0) / (te + 120.0)) / ((self.all_e[k] + 2.0) / (tot_e + 120.0)) for k in all_e_keys}

        # 2. Bifolio (Q, B) and leaf knob shifts (M54)
        bif_p_mult, bif_m_mult, bif_e_mult = {}, {}, {}
        for m in pages_meta:
            qb = (m["Q"], m["B"])
            if qb not in bif_p_mult:
                zq = rng.gauss(0, 0.35)
                zee = rng.gauss(0, 0.35)
                zai = rng.gauss(0, 0.35)
                zkt = rng.gauss(0, 0.35)
                zsh = rng.gauss(0, 0.35)
                bif_p_mult[qb] = {
                    k: math.exp((zq if k.startswith("q") else -0.2 * zq) + (-0.25 * zq if k.startswith("o") else 0.0))
                    for k in all_p_keys
                }
                bif_m_mult[qb] = {
                    k: math.exp(
                        (zee if "ee" in k else 0.0)
                        + (zkt if "k" in k else (-zkt if "t" in k else 0.0))
                        + (zsh if "sh" in k else (-zsh if "ch" in k else 0.0))
                    )
                    for k in all_m_keys
                }
                bif_e_mult[qb] = {
                    k: math.exp(zai if ("aiin" in k or "ain" in k) else (-0.5 * zai if "edy" in k else 0.0))
                    for k in all_e_keys
                }

        leaf_p_mult, leaf_e_mult = {}, {}
        for m in pages_meta:
            lf = m["leaf"]
            if lf not in leaf_p_mult:
                zq = rng.gauss(0, 0.18)
                zai = rng.gauss(0, 0.18)
                leaf_p_mult[lf] = {k: math.exp(zq if k.startswith("q") else 0.0) for k in all_p_keys}
                leaf_e_mult[lf] = {k: math.exp(zai if ("aiin" in k or "ain" in k) else 0.0) for k in all_e_keys}

        folio_to_meta = {m["folio"]: m for m in pages_meta}
        folio_words: dict[str, list[str]] = defaultdict(list)
        syn_paras = []
        rt_ok = rt_tot = 0

        common_m = [k for k, _ in self.all_m.most_common(120)]
        rare_m_pool = [k for k, c in self.all_m.items() if 1 <= c <= 8]
        first_m_pool = [k for k, _ in self.m_first.most_common(180)]

        # Preclassify M keys for fast O(1) within-line gallows-state weighting
        m_is_t = {k: ("t" in k and "k" not in k) for k in all_m_keys}
        m_is_k = {k: ("k" in k and "t" not in k) for k in all_m_keys}
        m_has_ee = {k: ("ee" in k) for k in all_m_keys}

        for par in paras:
            f = par["folio"]
            meta = folio_to_meta[f]
            ih = (meta["I"], meta["H"])
            qb = (meta["Q"], meta["B"])
            lf = meta["leaf"]

            p_bias = {k: ih_p_mult[ih].get(k, 1.0) * bif_p_mult[qb].get(k, 1.0) * leaf_p_mult[lf].get(k, 1.0) for k in all_p_keys}
            m_bias = {k: ih_m_mult[ih].get(k, 1.0) * bif_m_mult[qb].get(k, 1.0) for k in all_m_keys}
            e_bias = {k: ih_e_mult[ih].get(k, 1.0) * bif_e_mult[qb].get(k, 1.0) * leaf_e_mult[lf].get(k, 1.0) for k in all_e_keys}

            # Paragraph topic pool (M37/M47)
            para_topic_ms = rng.sample(common_m[:90], 10) + rng.sample(rare_m_pool[:300], 6)
            m_bias_body = dict(m_bias)
            for tm in para_topic_ms:
                m_bias_body[tm] = m_bias_body.get(tm, 1.0) * 3.8

            # M63 fix: FIRST_LINE SHARES its own paragraph's topic (same topic pool,
            # slightly attenuated vs BODY) while having higher p/f + glue dilution ->
            # raw FIRST<->BODY < DIFF < BODY AND no-p/f FIRST<->OWN_BODY > FIRST<->DIFF_BODY!
            m_bias_first = dict(m_bias)
            for tm in para_topic_ms:
                m_bias_first[tm] = m_bias_first.get(tm, 1.0) * 3.5

            syn_lines = []
            prev_line_ended_m = False

            for li, ln in enumerate(par["lines"]):
                L = len(ln)
                syn_ln = []
                hist_pme: list[tuple[str, str, str]] = []
                hist_w: list[str] = []

                # M64/M65 within-line gallows state (hard reset at line end)
                n_gal_line = 0
                last_gal_kt = ""  # 'k' or 't' (persists across non-gallows words, gap>=2!)

                for wi in range(L):
                    is_first_line = (li == 0)
                    is_margin = (wi == 0 or wi == L - 1)
                    # M63: higher glue rate on FIRST_LINE (drives non-p/f hapax dilution)
                    p_glue = 0.095 if is_first_line else (0.065 if is_margin else 0.026)
                    do_glue = (rng.random() < p_glue)

                    def gen_single(w_idx: int, prev_pme_list: list, prev_w_list: list, first_ln: bool, margin: bool) -> tuple[str, str, str]:
                        # 1. Choose P
                        if w_idx == 0:
                            if first_ln:
                                p = self._sample_from_counter(rng, self.p_by_pos["FIRST"], self.all_p, p_bias, 35)
                            elif li == 1:
                                pb2 = dict(p_bias)
                                for k in list(pb2):
                                    if k.startswith("q"):
                                        pb2[k] *= 0.25 if prev_line_ended_m else 0.45
                                p = self._sample_from_counter(rng, self.p_by_pos["SECOND"], self.all_p, pb2, 35)
                            else:
                                pb2 = dict(p_bias)
                                if prev_line_ended_m:
                                    for k in list(pb2):
                                        if k.startswith("q"):
                                            pb2[k] *= 0.35
                                p = self._sample_from_counter(rng, self.p_by_pos["W0"], self.all_p, pb2, 35)
                        else:
                            e_prev = prev_pme_list[-1][2]
                            w_prev = prev_w_list[-1]
                            bench = 1 if ("sh" in w_prev or "ch" in w_prev) else 0
                            p = self._sample_from_counter(
                                rng, self.p_by_e_bench[(e_prev, bench)], self.p_by_pos["INT"], p_bias, 35
                            )

                        # 2. Choose M with within-line gallows state (M64: k->t drift in o-, qo- ee decay, gap>=2 stickiness)
                        mb_base = m_bias_first if first_ln else m_bias_body
                        if w_idx >= 2 and rng.random() < 0.018:
                            m = prev_pme_list[-2][1]
                        elif first_ln and rng.random() < 0.16:
                            m = rng.choice(first_m_pool)
                            if rng.random() < 0.35:
                                m = self._make_novel_core(rng, m)
                        else:
                            # Apply M64 within-line gallows-state multiplier cleanly on top of base M weights
                            src_m = self.m_by_p[p]
                            if w_idx > 0 and p != "":
                                e_prev = prev_pme_list[-1][2]
                                ep_c = self.m_by_ep.get((e_prev, p))
                                if ep_c and sum(ep_c.values()) >= 8:
                                    src_m = ep_c
                            if not src_m:
                                src_m = self.all_m
                            items = [k for k, _ in src_m.most_common(120)]
                            is_qo_p = p.startswith("q")
                            is_o_p = (p == "o")
                            # M64 calibrated within-line rates:
                            # - k->t climb stronger in o- (+0.16/gal) and moderate overall (+0.10/gal)
                            # - qo- ee decay (-0.28/gal)
                            # - gap>=2 gallows stickiness (t->t *1.16, k->k *1.08)
                            t_slope = 0.16 if is_o_p else 0.10
                            t_mult = math.exp(t_slope * (n_gal_line - 1.5))
                            k_mult = math.exp(-0.05 * (n_gal_line - 1.5))
                            if last_gal_kt == "t":
                                t_mult *= 1.16
                            elif last_gal_kt == "k":
                                k_mult *= 1.08
                            ee_mult = math.exp(-0.28 * (n_gal_line - 1.0)) if is_qo_p else 1.0

                            ws_m = []
                            for k in items:
                                wv = float(src_m[k]) * mb_base.get(k, 1.0)
                                if m_is_t.get(k, False):
                                    wv *= t_mult
                                elif m_is_k.get(k, False):
                                    wv *= k_mult
                                if is_qo_p and m_has_ee.get(k, False):
                                    wv *= ee_mult
                                ws_m.append(wv)
                            m = weighted_choice(rng, items, ws_m)
                            if (first_ln and rng.random() < 0.06) or (margin and rng.random() < 0.03) or (rng.random() < 0.010):
                                m = self._make_novel_core(rng, m)

                        # 3. Choose E (M45 lag+1 same_E echo + M47/M59)
                        if w_idx >= 1 and rng.random() < 0.045:
                            e = prev_pme_list[-1][2]
                        elif w_idx == L - 1 and rng.random() < 0.28:
                            e = self._sample_from_counter(rng, self.e_margin, self.all_e, e_bias, 35)
                        else:
                            e_src = self.e_by_m[m]
                            if w_idx > 0:
                                mep = self.e_by_me_prev.get((m, prev_pme_list[-1][2]))
                                if mep and sum(mep.values()) >= 5:
                                    e_src = mep
                            e = self._sample_from_counter(rng, e_src, self.all_e, e_bias, 40)

                        # Soft anti-AA check (suppress ~55% of literal AA repeats so AA ~0.8% < ABA ~1.1% & lag+1 > 0)
                        if w_idx > 0 and (p + m + e) == prev_w_list[-1] and rng.random() < 0.55:
                            e = self._sample_from_counter(rng, self.all_e, self.all_e, e_bias, 30)
                        return (p, m, e)

                    def update_gal_state(word: str):
                        nonlocal n_gal_line, last_gal_kt
                        has = [g for g in ("k", "t", "p", "f") if g in word]
                        if has:
                            n_gal_line += 1
                            if len(has) == 1 and has[0] in ("k", "t"):
                                last_gal_kt = has[0]

                    if do_glue:
                        p1, m1, e1 = gen_single(wi, hist_pme, hist_w, is_first_line, is_margin)
                        w1 = p1 + m1 + e1
                        p2, m2, e2 = gen_single(wi + 1, hist_pme + [(p1, m1, e1)], hist_w + [w1], is_first_line, is_margin)
                        w2 = p2 + m2 + e2
                        if (w1 + w2) not in self.known_single_words:
                            op = ("G", w1, w2)
                            w_out = self.write_word(op)
                            assert self.read_word(w_out) == op
                            rt_ok += 1
                            rt_tot += 1
                            syn_ln.append(w_out)
                            hist_pme.append((p1, m1 + e1 + p2 + m2, e2))
                            hist_w.append(w_out)
                            update_gal_state(w_out)
                            continue

                    p, m, e = gen_single(wi, hist_pme, hist_w, is_first_line, is_margin)
                    w_cand = p + m + e
                    p_rt, m_rt, e_rt = pme_split(w_cand)
                    if w_cand in self.glue_to_pair:
                        w_cand = w_cand + "y"
                        p_rt, m_rt, e_rt = pme_split(w_cand)
                    op = ("S", p_rt, m_rt, e_rt)
                    w_out = self.write_word(op)
                    assert self.read_word(w_out) == op
                    rt_ok += 1
                    rt_tot += 1
                    syn_ln.append(w_out)
                    hist_pme.append((p_rt, m_rt, e_rt))
                    hist_w.append(w_out)
                    update_gal_state(w_out)

                syn_lines.append(syn_ln)
                folio_words[f].extend(syn_ln)
                prev_line_ended_m = bool(syn_ln and syn_ln[-1].endswith("m"))

            syn_paras.append({"folio": f, "lines": syn_lines})

        syn_pages_words = [folio_words[m["folio"]] for m in pages_meta]
        return syn_pages_words, syn_paras, (100.0 * rt_ok / max(1, rt_tot))


# ---------------------------------------------------------------------------
# Evaluate the 3 NEW hard fingerprints [19], [20], [21] from M63 & M64
# ---------------------------------------------------------------------------

def gallows_type(w: str) -> str:
    has = [g for g in ("k", "t", "p", "f") if g in w]
    if not has:
        return ""
    return has[0] if len(has) == 1 else "M"


def is_any_gal(w: str) -> bool:
    return ("k" in w) or ("t" in w) or ("p" in w) or ("f" in w)


def pref_cls(w: str) -> str:
    if w.startswith("qo"):
        return "qo"
    if w.startswith("o"):
        return "o"
    if w.startswith(("ch", "sh")):
        return "bench"
    return "bare"


def line_fe_betas(recs: list[dict], y_key: str, x_keys: list[str]) -> np.ndarray:
    lids = np.array([r["lid"] for r in recs], dtype=np.int64)
    _, inv, counts = np.unique(lids, return_inverse=True, return_counts=True)
    mask = counts[inv] >= 2
    if not np.any(mask):
        return np.zeros(len(x_keys))
    _, grp = np.unique(lids[mask], return_inverse=True)
    sizes = np.bincount(grp).astype(np.float64)
    y = np.array([r[y_key] for r in recs], dtype=np.float64)[mask]
    y -= (np.bincount(grp, weights=y) / sizes)[grp]
    cols = []
    for k in x_keys:
        v = np.array([r[k] for r in recs], dtype=np.float64)[mask]
        v -= (np.bincount(grp, weights=v) / sizes)[grp]
        cols.append(v)
    beta, *_ = np.linalg.lstsq(np.column_stack(cols), y, rcond=None)
    return beta * 100.0


def evaluate_extra_3(paras: list[dict], seed: int = 6609) -> dict:
    """Evaluate fingerprints [19] (M64 Berkson clocks), [20] (gap>=2 stickiness), [21] (M63 FIRST_NOPF)."""
    recs = []
    lid = 0
    g4_t = [[] for _ in range(4)]
    seqs = []
    for par in paras:
        for ln in par["lines"]:
            L = len(ln)
            if L < 4:
                lid += 1
                continue
            gflags = [is_any_gal(w) for w in ln]
            tot_gal = sum(gflags)
            # int_gal=4 curve (w1..w_{-2})
            int_kt = [w for w in ln[1:L - 1] if gallows_type(w) in ("k", "t")]
            if len(int_kt) == 4:
                for gi, w in enumerate(int_kt):
                    g4_t[gi].append(1.0 if gallows_type(w) == "t" else 0.0)
            pts = [(i, 1 if gallows_type(ln[i]) == "t" else 0) for i in range(1, L - 1) if gallows_type(ln[i]) in ("k", "t")]
            if len(pts) >= 2:
                seqs.append(pts)
            if tot_gal >= 2:
                ng = no = 0
                for wi, w in enumerate(ln):
                    gt = gallows_type(w)
                    if 1 <= wi < L - 1 and gt in ("k", "t"):
                        recs.append({
                            "lid": lid,
                            "n_gal": float(ng), "n_oth": float(no),
                            "prev_gal": 1.0 if gflags[wi - 1] else 0.0,
                            "prev_y": 1.0 if ln[wi - 1].endswith("y") else 0.0,
                            "next_gal": 1.0 if gflags[wi + 1] else 0.0,
                            "next_qo": 1.0 if ln[wi + 1].startswith("qo") else 0.0,
                            "g0": 1.0 if ng == 0 else 0.0,
                            "gL": 1.0 if ng == tot_gal - 1 else 0.0,
                            "pref": pref_cls(w),
                            "y_t": 1.0 if gt == "t" else 0.0,
                            "y_ee": 1.0 if "ee" in w else 0.0,
                        })
                    if gflags[wi]:
                        ng += 1
                    else:
                        no += 1
            lid += 1

    berk_x = ["n_gal", "n_oth", "prev_gal", "prev_y", "next_gal", "next_qo", "g0", "gL"]
    berk_t = line_fe_betas(recs, "y_t", berk_x)[0]
    berk_ee = line_fe_betas(recs, "y_ee", berk_x)[0]
    o_t = line_fe_betas([r for r in recs if r["pref"] == "o"], "y_t", ["n_gal", "n_oth", "prev_gal", "next_gal"])[0]
    qo_ee = line_fe_betas([r for r in recs if r["pref"] == "qo"], "y_ee", ["n_gal", "n_oth", "prev_gal", "next_gal"])[0]
    g4_steps = [100.0 * float(np.mean(v)) if v else 0.0 for v in g4_t]
    g4_climb = g4_steps[3] - g4_steps[0]

    # [20] gap>=2 stickiness above 80x within-line deal null
    def stick_g2(seq_list) -> float:
        n11 = n10 = n01 = n00 = 0
        for pts in seq_list:
            for a, b in zip(pts, pts[1:]):
                if b[0] - a[0] < 2:
                    continue
                if a[1] == 1:
                    if b[1] == 1: n11 += 1
                    else: n10 += 1
                else:
                    if b[1] == 1: n01 += 1
                    else: n00 += 1
        return 100.0 * (n11 / max(1, n11 + n10) - n01 / max(1, n01 + n00))

    obs_s2 = stick_g2(seqs)
    rng = random.Random(seed)
    null_s2 = []
    for _ in range(80):
        ds = []
        for pts in seqs:
            pos = [p[0] for p in pts]
            ts = [p[1] for p in pts]
            rng.shuffle(ts)
            ds.append(list(zip(pos, ts)))
        null_s2.append(stick_g2(ds))
    ex_s2 = obs_s2 - float(np.mean(null_s2))
    p_s2 = sum(1 for v in null_s2 if v >= obs_s2)

    # [21] M63 no-p/f FIRST_LINE same-folio overlap ordering
    def me_col_nopf(ws):
        out = []
        for w in ws:
            if "p" in w or "f" in w:
                continue
            _, m, e = pme_split(w)
            out.append(col_collapse(m, e))
        return out

    by_f = defaultdict(list)
    for par in paras:
        lns = par["lines"]
        if len(lns) < 3:
            continue
        f_int = lns[0][1:-1] if len(lns[0]) >= 3 else []
        b_int = [w for ln in lns[1:] for w in (ln[1:-1] if len(ln) >= 3 else [])]
        by_f[par["folio"]].append((me_col_nopf(f_int), me_col_nopf(b_int)))

    def pmr(pairs_ab):
        h = t = 0
        for a, b in pairs_ab:
            if not a or not b:
                continue
            ca, cb = Counter(a), Counter(b)
            t += len(a) * len(b)
            for k, va in ca.items():
                if k in cb:
                    h += va * cb[k]
        return 100.0 * h / max(1, t)

    ff, fbo, fbd = [], [], []
    for plist in by_f.values():
        if len(plist) < 2:
            continue
        for i in range(len(plist)):
            fi, bi = plist[i]
            fbo.append((fi, bi))
            for j in range(len(plist)):
                if i == j:
                    continue
                fj, bj = plist[j]
                if i < j:
                    ff.append((fi, fj))
                fbd.append((fi, bj))

    return {
        "berk_t": berk_t, "berk_ee": berk_ee, "o_t": o_t, "qo_ee": qo_ee,
        "g4_climb": g4_climb, "g4_steps": g4_steps,
        "stick_g2": ex_s2, "p_s2": p_s2,
        "nopf_ff": pmr(ff), "nopf_fbd": pmr(fbd), "nopf_fbo": pmr(fbo),
    }


def main():
    print("=== M66: Unified 21/21 Constructive Codex + Within-Line Gallows-State Closure (0 Plaintext) ===")
    codex_meta = m59_mod.load_codex_meta()
    pm_zl, pw_zl, par_zl = m59_mod.load_b_data("zl", codex_meta)
    pm_it, pw_it, par_it = m59_mod.load_b_data("it", codex_meta)
    real_b_vocab = set(w for ws in pw_zl for w in ws)

    # Train M59 baseline (ODD only)
    w59 = m59_mod.M59FullCodexPMEWheel(seed=5901)
    w59.fit_odd(pm_zl, par_zl)
    pw59, par59, rt59 = w59.generate_codex(pm_zl, par_zl, seed=5902)

    # Train M66 unified 21/21 wheel (ODD only)
    w66 = M66Unified21CodexWheel(seed=6601)
    w66.fit_odd(pm_zl, par_zl)
    pw66, par66, rt66 = w66.generate_codex(pm_zl, par_zl, seed=6602)

    print(f"RT 100% PASS: M59={rt59:.2f}% ({sum(len(x) for x in pw59)} tok), M66={rt66:.2f}% ({sum(len(x) for x in pw66)} tok)\n")

    for lbl, pm, pw, par in [
        ("M59_BASELINE (18/18, no clock)", pm_zl, pw59, par59),
        ("M66_UNIFIED_21 (ODD-trained, 0PT)", pm_zl, pw66, par66),
        ("CURRIER_B_ZL", pm_zl, pw_zl, par_zl),
        ("CURRIER_B_IT", pm_it, pw_it, par_it),
    ]:
        r18 = m59_mod.evaluate_18(lbl, pm, pw, par, real_b_vocab, n_perm=50)
        e3 = evaluate_extra_3(par)
        m59_mod.print_18(r18)
        print(
            f"  [19]   BERK t bG={e3['berk_t']:+.2f} (o-={e3['o_t']:+.2f}) | int_gal=4 t climb={e3['g4_climb']:+.1f}pp "
            f"{[round(x,1) for x in e3['g4_steps']]} | BERK ee={e3['berk_ee']:+.2f} (qo-={e3['qo_ee']:+.2f})"
        )
        print(
            f"  [20]   STICK t gap>=2 (>deal)={e3['stick_g2']:+.2f}pp (p={e3['p_s2']}/80)"
        )
        print(
            f"  [21]   FIRST_NOPF overlap: F<->OF={e3['nopf_ff']:.2f}% | F<->DIFF={e3['nopf_fbd']:.2f}% "
            f"< F<->OWN={e3['nopf_fbo']:.2f}% (jump={e3['nopf_fbo']-e3['nopf_fbd']:+.2f}pp)\n"
        )


if __name__ == "__main__":
    main()
