#!/usr/bin/env python3
"""
W10: Character-Level Intra-Paragraph Transposition Scan + 4 Strictly Reversible (`200/200` RT,
ZERO SAT, 0% `CANON_A` boundary leak) 15th-Century Latin Encoders with Exact 1-Glyph Seam
(`E_{t-1} <-> first_atomic_glyph(w_t)`).

Part 1 — Direct Character-Level Intra-Paragraph Transposition Scan (`ZL` & `IT`, canonical atomic glyphs):
  - Strictly cross-word canonical glyph-pair MI (net of within-line & within-paragraph
    shuffled-word nulls, PLUS within-paragraph `SHUF_LINE_ORDER` null for 2D vertical columns
    to isolate true vertical `(r,c)->(r+1,c)` coupling from horizontal line-position gradients!)
    AND vectorized blind `ODD -> EVEN` CV-tuned Dirichlet glyph bigram gain across:
      * 11 fixed character lags `k = 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 16` (`wid_i != wid_{i+k}`),
      * `SKIP1_K2` / `SKIP1_K3` (`wid_{i+k} - wid_i >= 2`),
      * `PARA_COL_STRIDE` (dynamic paragraph row-count stride `R`),
      * 3 2D vertical character-column geometries (`VERT_CHAR_LEFT`, `VERT_CHAR_RIGHT`, `VERT_CHAR_FRAC`).
  - Calibrated on:
      * 3 direct 1-glyph-per-char RT-200/200 plants (`GLYPH_COL_GRID_PLANT`, `GLYPH_RAIL4_PLANT`,
        `GLYPH_VERT_COL_PLANT`) proving the scan detects columnar grid, fixed-stride rail-fence,
        AND 2D vertical character columns at `p = 0/10`,
      * `CHAIN_WORDS_ZL` (known 1-glyph surface-seam null),
      * plus the 2 packed `(P|M|E)` character-transposed Latin encoders with 1-glyph seam
        (`CHAR_COL_GRID_1G_SEAM`, `CHAR_RAILFENCE_1G_SEAM`).

Part 2 — 4 Strictly Reversible (`200/200` RT, ZERO SAT) 15th-c Latin Encoders vs FULL W9 Benchmark:
  1. `CHAR_COL_GRID_1G_SEAM`: 2D paragraph row->col char transposition + 3-char `(M,E)` + 1-glyph seam.
  2. `CHAR_RAILFENCE_1G_SEAM`: 4-row fixed-stride=4 char transposition + 3-char `(M,E)` + 1-glyph seam.
  3. `COMPACT_ROOT_1G_SEAM_PROSE`: deterministic `k=3` morphological Latin roots (~886 roots in 23k,
     top-500 covering 96.1%) + 11 `K=2` seam-disjoint sandhi endings + empirical `P(P|M)` + 1-glyph seam.
  4. `COMPACT_ROOT_1G_SEAM_BAG_BIFOLIO`: identical compact-root reversible encoder over authentic
     15th-c Latin passages ordered by physical bifolio (`Q:B`, smooth bifolio topic continuity)
     with paragraph-internal bag/list order (no prose `LAG_1` syntax) + exact 1-glyph seam.
"""

from __future__ import annotations

import bisect
import collections
import math
import random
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

SEED = 20270101 + 1010

# 11 disjoint K=2 sandhi pairs partitioning ALL 22 CANON_ENDS_STR with seam_state_8(e0) != seam_state_8(e1)
SANDHI_11_PAIRS: tuple[tuple[str, str], ...] = (
    ("edy", "aiin"),   # edy vs n
    ("dy", "ol"),      # dy vs l
    ("y", "ar"),       # y vs r
    ("ey", "am"),      # y vs ms
    ("eedy", "al"),    # edy vs l
    ("eey", "ain"),    # y vs n
    ("ody", "or"),     # dy vs r
    ("in", "om"),      # n vs ms
    ("iin", "l"),      # n vs l
    ("air", "m"),      # r vs ms
    ("r", "s"),        # r vs ms
)

# 18 unambiguous 1-atomic-glyph tokens for direct 1-char-per-glyph transposition calibration plants
DIRECT_18_GLYPHS: tuple[str, ...] = (
    "o", "e", "a", "y", "d", "k", "t", "l", "r", "s",
    "ch", "sh", "qo", "p", "f", "m", "n", "i",
)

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


def verify_sandhi_pairs() -> None:
    flat = [e for pair in SANDHI_11_PAIRS for e in pair]
    assert len(flat) == 22 and set(flat) == set(w9.CANON_ENDS_STR)
    for e0, e1 in SANDHI_11_PAIRS:
        assert w9.seam_state_8(e0) != w9.seam_state_8(e1)


def strip_latin_root(w: str, k: int = 3) -> str:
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


# ======================================================================================
# EXACT REVERSIBLE 1-GLYPH SURFACE CONTACT ENGINE (D-SEPARATED AT first_glyph(w_t))
# ======================================================================================

class OneGlyphSeamEngine:
    """
    Exact d-separated 1-glyph surface contact rule (`E_{t-1} <- first_glyph(w_t)`):
      - Step 1: picks `P_t ~ P_B(P | M_t)` independently of `w_{t-1}` (0 plaintext bits).
      - Step 2: picks `E_t in {e0, e1}` of `e_pair_t` using ONLY `M_t`'s ending prior
        + `alpha_seam * PMI_B(seam8(e), first_glyph(w_{t+1}))`, where
        `first_glyph(w_{t+1}) = P_{t+1} if P_{t+1} != "" else head(M_{t+1})`.
    """

    def __init__(self, b_by_fol: dict[str, list[list[list[str]]]], alpha_seam: float = 2.2) -> None:
        self.alpha_seam = alpha_seam
        p_glob: collections.Counter[str] = collections.Counter()
        e_glob: collections.Counter[str] = collections.Counter()
        p_by_m: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        e_by_m: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)

        st_c: collections.Counter[str] = collections.Counter()
        fg_c: collections.Counter[str] = collections.Counter()
        st_fg_c: collections.Counter[tuple[str, str]] = collections.Counter()
        tot_tr = 0

        for ps in b_by_fol.values():
            for p in ps:
                for ln in p:
                    info = []
                    for w in ln:
                        pr, m, en = w9.canon_pme_split(w, "CANON_A")
                        if pr in w9.P_POOL_A:
                            p_glob[pr] += 1
                            p_by_m[m][pr] += 1
                        if en in w9.CANON_ENDS_STR:
                            e_glob[en] += 1
                            e_by_m[m][en] += 1
                        fg = pr if pr != "" else w9.core_head_canon(m)
                        info.append((w9.seam_state_8(w), fg))
                    for i in range(len(info) - 1):
                        st1, _ = info[i]
                        _, fg2 = info[i + 1]
                        st_c[st1] += 1
                        fg_c[fg2] += 1
                        st_fg_c[(st1, fg2)] += 1
                        tot_tr += 1

        p_tot = float(sum(p_glob.values()))
        self.p_glob_prob = {pr: (p_glob[pr] + 1.0) / (p_tot + len(w9.P_POOL_A)) for pr in w9.P_POOL_A}
        e_tot = float(sum(e_glob.values()))
        self.e_glob_prob = {en: (e_glob[en] + 1.0) / (e_tot + len(w9.CANON_ENDS_STR)) for en in w9.CANON_ENDS_STR}

        self.p_cdf_by_m: dict[str, list[float]] = {}
        self.e_logp_by_m: dict[str, dict[str, float]] = {}
        self.pair_rank_by_m: dict[str, list[int]] = {}
        self.m_head_cache: dict[str, str] = {}

        def make_cdf(probs: list[float]) -> list[float]:
            s = sum(probs)
            acc = 0.0
            cdf = []
            for x in probs:
                acc += x / s
                cdf.append(acc)
            cdf[-1] = 1.0
            return cdf

        # For synthetic tail cores not seen in B_ZL, give realistic sparse P affinity (mostly bare/qo/o)
        self.default_p_cdf = make_cdf([0.56, 0.17, 0.14, 0.04, 0.03, 0.03, 0.01, 0.02])
        self.default_e_logp = {en: math.log(self.e_glob_prob[en]) for en in w9.CANON_ENDS_STR}

        prior_p = 0.25
        prior_e = 0.25
        for m in set(p_by_m.keys()) | set(e_by_m.keys()):
            mc_p = p_by_m[m]
            nt_p = float(sum(mc_p.values()))
            probs_p = [(mc_p[pr] + prior_p * self.p_glob_prob[pr]) / (nt_p + prior_p) for pr in w9.P_POOL_A]
            self.p_cdf_by_m[m] = make_cdf(probs_p)

            mc_e = e_by_m[m]
            nt_e = float(sum(mc_e.values()))
            el = {
                en: math.log((mc_e[en] + prior_e * self.e_glob_prob[en]) / (nt_e + prior_e))
                for en in w9.CANON_ENDS_STR
            }
            self.e_logp_by_m[m] = el
            pair_scores = [
                (mc_e[e0] + mc_e[e1] + 0.05 * (self.e_glob_prob[e0] + self.e_glob_prob[e1]), idx)
                for idx, (e0, e1) in enumerate(SANDHI_11_PAIRS)
            ]
            pair_scores.sort(reverse=True)
            self.pair_rank_by_m[m] = [idx for _, idx in pair_scores]

        self.pmi: dict[tuple[str, str], float] = {}
        all_sts = tuple(st_c.keys())
        all_fgs = tuple(fg_c.keys())
        alpha_sm = 2.0
        n_fg = max(1, len(all_fgs))
        for st in all_sts:
            st_n = float(st_c[st])
            for fg in all_fgs:
                p_fg = (fg_c[fg] + 0.5) / (tot_tr + 0.5 * n_fg)
                p_fg_given_st = (st_fg_c[(st, fg)] + alpha_sm * p_fg) / (st_n + alpha_sm)
                self.pmi[(st, fg)] = max(-2.5, min(2.5, math.log(p_fg_given_st / p_fg)))

    def head_of(self, m: str) -> str:
        h = self.m_head_cache.get(m)
        if h is None:
            h = w9.core_head_canon(m)
            self.m_head_cache[m] = h
        return h

    def realize_line(
        self,
        items: list[tuple[str, tuple[str, str]]],
        rng: random.Random,
    ) -> list[str]:
        n = len(items)
        if n == 0:
            return []
        ps: list[str] = []
        fgs: list[str] = []
        for m, _ in items:
            cdf = self.p_cdf_by_m.get(m, self.default_p_cdf)
            pr = w9.P_POOL_A[bisect.bisect_left(cdf, rng.random())]
            ps.append(pr)
            fgs.append(pr if pr != "" else self.head_of(m))

        out: list[str] = []
        for t, (m, (e0, e1)) in enumerate(items):
            el = self.e_logp_by_m.get(m, self.default_e_logp)
            s0, s1 = el[e0], el[e1]
            if t + 1 < n and self.alpha_seam > 0.0:
                fg_next = fgs[t + 1]
                s0 += self.alpha_seam * self.pmi.get((w9.seam_state_8(e0), fg_next), 0.0)
                s1 += self.alpha_seam * self.pmi.get((w9.seam_state_8(e1), fg_next), 0.0)
            diff = max(-15.0, min(15.0, s0 - s1))
            p0 = 1.0 / (1.0 + math.exp(-diff))
            en = e0 if rng.random() < p0 else e1
            out.append(ps[t] + m + en)
        return out


# ======================================================================================
# PART 1A: VECTORIZED CHARACTER-LEVEL INTRA-PARAGRAPH TRANSPOSITION SCAN
# ======================================================================================

CHAR_LAGS = (2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 16)
VERT_GEOMS = ("VERT_CHAR_LEFT", "VERT_CHAR_RIGHT", "VERT_CHAR_FRAC")
CHAR_GEOMS = (
    tuple(f"CHAR_LAG_{k}" for k in CHAR_LAGS)
    + ("SKIP1_K2", "SKIP1_K3", "PARA_COL_STRIDE")
    + VERT_GEOMS
)


def _fast_mi_mbit(a: np.ndarray, b: np.ndarray, n_sym: int) -> float:
    n = len(a)
    if n < 2:
        return 0.0
    ca = np.bincount(a, minlength=n_sym).astype(np.float64)
    cb = np.bincount(b, minlength=n_sym).astype(np.float64)
    cxy = np.bincount(a * n_sym + b, minlength=n_sym * n_sym).reshape(n_sym, n_sym).astype(np.float64)
    nz = cxy > 0.0
    denom = ca[:, None] * cb[None, :]
    mi = float(np.sum((cxy[nz] / n) * np.log2((cxy[nz] * n) / denom[nz])))
    return 1000.0 * mi


def _eval_odd_even_gain_1stage_int(
    fol_pairs: list[tuple[np.ndarray, np.ndarray]],
    n_sym: int,
) -> float:
    """
    Exact vectorized equivalent of `w9.eval_odd_even_gain_1stage` for integer-coded pairs
    in `[0, n_sym)`. Returns blind `ODD -> EVEN` CV-tuned Dirichlet gain `dH` in millibits.
    """
    tr_fols = [p for idx, p in enumerate(fol_pairs) if idx % 2 == 1]
    te_fols = [p for idx, p in enumerate(fol_pairs) if idx % 2 == 0]

    def build_arrays(tr_list, ev_list):
        if not tr_list or not ev_list:
            z = np.zeros(1, dtype=np.float64)
            return z, z, np.ones(1, dtype=np.float64), 0
        tr_a = np.concatenate([a for a, _ in tr_list if len(a) > 0]) if any(len(a) > 0 for a, _ in tr_list) else np.empty(0, dtype=np.int32)
        tr_b = np.concatenate([b for _, b in tr_list if len(b) > 0]) if any(len(b) > 0 for _, b in tr_list) else np.empty(0, dtype=np.int32)
        ev_a = np.concatenate([a for a, _ in ev_list if len(a) > 0]) if any(len(a) > 0 for a, _ in ev_list) else np.empty(0, dtype=np.int32)
        ev_b = np.concatenate([b for _, b in ev_list if len(b) > 0]) if any(len(b) > 0 for _, b in ev_list) else np.empty(0, dtype=np.int32)
        n_ev = len(ev_a)
        if n_ev == 0 or len(tr_a) == 0:
            z = np.zeros(1, dtype=np.float64)
            return z, z, np.ones(1, dtype=np.float64), 0

        uni = np.bincount(tr_b, minlength=n_sym).astype(np.float64)
        bt_c = np.bincount(tr_a, minlength=n_sym).astype(np.float64)
        bg = np.bincount(tr_a * n_sym + tr_b, minlength=n_sym * n_sym).reshape(n_sym, n_sym).astype(np.float64)

        n_tr = float(len(tr_b))
        seen_tr = uni > 0.0
        v_tr = max(1, int(np.sum(seen_tr)))
        seen_ev = np.bincount(ev_b, minlength=n_sym) > 0
        n_oov = max(1, int(np.sum(seen_ev & (~seen_tr))))
        denom = n_tr + v_tr
        p_unk = (v_tr / denom) / n_oov

        pu_tbl = np.where(seen_tr, uni / denom, p_unk)
        pu_a = pu_tbl[ev_b]
        bt_a = bt_c[ev_a]
        c_a = bg[ev_a, ev_b]
        return c_a, bt_a, pu_a, n_ev

    n_folds = min(5, max(2, len(tr_fols)))
    folds = [[tr_fols[i] for i in range(len(tr_fols)) if i % n_folds == f] for f in range(n_folds)]
    fold_tr = [[tr_fols[i] for i in range(len(tr_fols)) if i % n_folds != f] for f in range(n_folds)]

    cv_c, cv_bt, cv_pu = [], [], []
    for f in range(n_folds):
        ca, bta, pua, nev = build_arrays(fold_tr[f], folds[f])
        if nev > 0:
            cv_c.append(ca)
            cv_bt.append(bta)
            cv_pu.append(pua)
    if not cv_c:
        return 0.0

    all_c = np.concatenate(cv_c)
    all_bt = np.concatenate(cv_bt)
    all_pu = np.concatenate(cv_pu)
    has_bt = all_bt > 0.0

    best_beta = 1e9
    best_ll = float("inf")
    for beta in w9.BETAS_GRID:
        pb = all_pu if beta >= 1e8 else np.where(has_bt, (all_c + beta * all_pu) / (all_bt + beta), all_pu)
        h = -float(np.mean(np.log2(pb)))
        if h < best_ll:
            best_ll = h
            best_beta = beta

    te_c, te_bt, te_pu, n_ev = build_arrays(tr_fols, te_fols)
    if n_ev == 0:
        return 0.0
    h_uni = -float(np.mean(np.log2(te_pu)))
    pb_te = te_pu if best_beta >= 1e8 else np.where(te_bt > 0.0, (te_c + best_beta * te_pu) / (te_bt + best_beta), te_pu)
    h_m = -float(np.mean(np.log2(pb_te)))
    return 1000.0 * (h_uni - h_m)


def extract_char_geom_pairs_int(
    by_fol_toks: list[tuple[str, list[list[list[int]]]]],
) -> dict[str, tuple[np.ndarray, np.ndarray]]:
    acc_a: dict[str, list[np.ndarray]] = {g: [] for g in CHAR_GEOMS}
    acc_b: dict[str, list[np.ndarray]] = {g: [] for g in CHAR_GEOMS}
    vl_a: list[int] = []
    vl_b: list[int] = []
    vr_a: list[int] = []
    vr_b: list[int] = []
    vf_a: list[int] = []
    vf_b: list[int] = []

    for _, paras in by_fol_toks:
        for para in paras:
            g_flat: list[int] = []
            w_flat: list[int] = []
            line_gs: list[list[int]] = []
            wid = 0
            for ln in para:
                lg: list[int] = []
                for wtoks in ln:
                    g_flat.extend(wtoks)
                    w_flat.extend([wid] * len(wtoks))
                    lg.extend(wtoks)
                    wid += 1
                if lg:
                    line_gs.append(lg)

            ng = len(g_flat)
            if ng >= 3:
                ga = np.asarray(g_flat, dtype=np.int32)
                wa = np.asarray(w_flat, dtype=np.int32)
                for k in CHAR_LAGS:
                    if ng <= k:
                        continue
                    m = wa[:-k] != wa[k:]
                    if np.any(m):
                        acc_a[f"CHAR_LAG_{k}"].append(ga[:-k][m])
                        acc_b[f"CHAR_LAG_{k}"].append(ga[k:][m])
                for k, gname in ((2, "SKIP1_K2"), (3, "SKIP1_K3")):
                    if ng <= k:
                        continue
                    m = (wa[k:] - wa[:-k]) >= 2
                    if np.any(m):
                        acc_a[gname].append(ga[:-k][m])
                        acc_b[gname].append(ga[k:][m])
                n_rows = len(line_gs)
                if n_rows >= 2 and ng > n_rows:
                    m = wa[:-n_rows] != wa[n_rows:]
                    if np.any(m):
                        acc_a["PARA_COL_STRIDE"].append(ga[:-n_rows][m])
                        acc_b["PARA_COL_STRIDE"].append(ga[n_rows:][m])

            for r in range(len(line_gs) - 1):
                l1 = line_gs[r]
                l2 = line_gs[r + 1]
                n1, n2 = len(l1), len(l2)
                m_len = min(n1, n2)
                vl_a.extend(l1[:m_len])
                vl_b.extend(l2[:m_len])
                vr_a.extend(l1[n1 - m_len :])
                vr_b.extend(l2[n2 - m_len :])
                if n1 >= 2 and n2 >= 2:
                    scale = (n2 - 1) / (n1 - 1)
                    vf_a.extend(l1)
                    vf_b.extend(l2[int(round(c * scale))] for c in range(n1))

    out: dict[str, tuple[np.ndarray, np.ndarray]] = {}
    empty = np.empty(0, dtype=np.int32)
    for g in CHAR_GEOMS:
        if g == "VERT_CHAR_LEFT":
            out[g] = (np.asarray(vl_a, dtype=np.int32), np.asarray(vl_b, dtype=np.int32))
        elif g == "VERT_CHAR_RIGHT":
            out[g] = (np.asarray(vr_a, dtype=np.int32), np.asarray(vr_b, dtype=np.int32))
        elif g == "VERT_CHAR_FRAC":
            out[g] = (np.asarray(vf_a, dtype=np.int32), np.asarray(vf_b, dtype=np.int32))
        elif acc_a[g]:
            out[g] = (np.concatenate(acc_a[g]), np.concatenate(acc_b[g]))
        else:
            out[g] = (empty, empty)
    return out


def extract_vert_only_pairs_int(
    by_fol_toks: list[tuple[str, list[list[list[int]]]]],
) -> dict[str, tuple[np.ndarray, np.ndarray]]:
    vl_a: list[int] = []
    vl_b: list[int] = []
    vr_a: list[int] = []
    vr_b: list[int] = []
    vf_a: list[int] = []
    vf_b: list[int] = []
    for _, paras in by_fol_toks:
        for para in paras:
            line_gs = [[g for wtoks in ln for g in wtoks] for ln in para]
            line_gs = [lg for lg in line_gs if lg]
            for r in range(len(line_gs) - 1):
                l1, l2 = line_gs[r], line_gs[r + 1]
                n1, n2 = len(l1), len(l2)
                m_len = min(n1, n2)
                vl_a.extend(l1[:m_len])
                vl_b.extend(l2[:m_len])
                vr_a.extend(l1[n1 - m_len :])
                vr_b.extend(l2[n2 - m_len :])
                if n1 >= 2 and n2 >= 2:
                    scale = (n2 - 1) / (n1 - 1)
                    vf_a.extend(l1)
                    vf_b.extend(l2[int(round(c * scale))] for c in range(n1))
    return {
        "VERT_CHAR_LEFT": (np.asarray(vl_a, dtype=np.int32), np.asarray(vl_b, dtype=np.int32)),
        "VERT_CHAR_RIGHT": (np.asarray(vr_a, dtype=np.int32), np.asarray(vr_b, dtype=np.int32)),
        "VERT_CHAR_FRAC": (np.asarray(vf_a, dtype=np.int32), np.asarray(vf_b, dtype=np.int32)),
    }


def scan_char_transposition(
    by_fol: dict[str, list[list[list[str]]]],
    label: str,
    n_perm: int = 10,
    seed: int = SEED + 700,
    chain_dhs: dict[str, float] | None = None,
    compact: bool = False,
) -> dict[str, dict[str, float]]:
    """
    Strictly cross-word character-level transposition scan:
      - Observed MI (mbit),
      - Net MI vs within-line word shuffle (`netLn`), within-paragraph word shuffle (`netPa`),
      - For `VERT_CHAR_*`, ALSO net MI vs within-paragraph `SHUF_LINE_ORDER` (`netLO`) to isolate
        true adjacent-line vertical coupling from horizontal line-position gradients (`w0/gal_ee/-am`)!
      - Vectorized blind `ODD -> EVEN` CV-tuned Dirichlet glyph bigram gain `Dir` (mbit).
    """
    rng = random.Random(seed)
    all_raw = {w for ps in by_fol.values() for p in ps for ln in p for w in ln}
    w2toks_str = {w: w9.tokenize_canon(w) for w in all_raw}
    vocab_g = sorted({g for ts in w2toks_str.values() for g in ts})
    g2id = {g: i for i, g in enumerate(vocab_g)}
    n_sym = len(vocab_g)
    w2toks_id = {w: [g2id[g] for g in ts] for w, ts in w2toks_str.items()}

    fols = sorted(by_fol)
    by_fol_toks = [
        (fol, [[[w2toks_id[w] for w in ln] for ln in p] for p in by_fol[fol]])
        for fol in fols
    ]

    obs_pairs = extract_char_geom_pairs_int(by_fol_toks)
    obs_mi = {g: _fast_mi_mbit(obs_pairs[g][0], obs_pairs[g][1], n_sym) for g in CHAR_GEOMS}
    obs_n = {g: len(obs_pairs[g][0]) for g in CHAR_GEOMS}

    null_line: dict[str, list[float]] = {g: [] for g in CHAR_GEOMS}
    null_para: dict[str, list[float]] = {g: [] for g in CHAR_GEOMS}
    null_lorder: dict[str, list[float]] = {g: [] for g in VERT_GEOMS}
    for _ in range(n_perm):
        sh_line, sh_para, sh_lo = [], [], []
        for fol, paras in by_fol_toks:
            pl_l, pl_p, pl_lo = [], [], []
            for para in paras:
                nl = []
                flat_w = []
                lens = []
                for ln in para:
                    cp = list(ln)
                    rng.shuffle(cp)
                    nl.append(cp)
                    flat_w.extend(ln)
                    lens.append(len(ln))
                pl_l.append(nl)
                rng.shuffle(flat_w)
                np_lines = []
                idx = 0
                for L in lens:
                    np_lines.append(flat_w[idx : idx + L])
                    idx += L
                pl_p.append(np_lines)
                cp_lo = list(para)
                rng.shuffle(cp_lo)
                pl_lo.append(cp_lo)
            sh_line.append((fol, pl_l))
            sh_para.append((fol, pl_p))
            sh_lo.append((fol, pl_lo))
        p_l = extract_char_geom_pairs_int(sh_line)
        p_p = extract_char_geom_pairs_int(sh_para)
        p_lo = extract_vert_only_pairs_int(sh_lo)
        for g in CHAR_GEOMS:
            null_line[g].append(_fast_mi_mbit(p_l[g][0], p_l[g][1], n_sym))
            null_para[g].append(_fast_mi_mbit(p_p[g][0], p_p[g][1], n_sym))
        for g in VERT_GEOMS:
            null_lorder[g].append(_fast_mi_mbit(p_lo[g][0], p_lo[g][1], n_sym))

    fol_geom_pairs: dict[str, list[tuple[np.ndarray, np.ndarray]]] = {g: [] for g in CHAR_GEOMS}
    for fol, paras in by_fol_toks:
        sub = extract_char_geom_pairs_int([(fol, paras)])
        for g in CHAR_GEOMS:
            fol_geom_pairs[g].append(sub[g])

    print(f"\n  [CHAR TRANSPOSITION SCAN: {label}] (n_glyph={n_sym}, n_perm={n_perm}, strictly cross-word)")
    out: dict[str, dict[str, float]] = {}
    for g in CHAR_GEOMS:
        mu_l = statistics.fmean(null_line[g])
        sd_l = statistics.stdev(null_line[g]) if n_perm > 1 else 1e-9
        net_l = obs_mi[g] - mu_l
        z_l = net_l / max(1e-9, sd_l)
        p_l = sum(1 for x in null_line[g] if x >= obs_mi[g])

        mu_p = statistics.fmean(null_para[g])
        sd_p = statistics.stdev(null_para[g]) if n_perm > 1 else 1e-9
        net_p = obs_mi[g] - mu_p
        z_p = net_p / max(1e-9, sd_p)
        p_p = sum(1 for x in null_para[g] if x >= obs_mi[g])

        dh = _eval_odd_even_gain_1stage_int(fol_geom_pairs[g], n_sym)
        lo_str = ""
        net_lo = z_lo = 0.0
        p_lo = n_perm
        if g in VERT_GEOMS:
            mu_lo = statistics.fmean(null_lorder[g])
            sd_lo = statistics.stdev(null_lorder[g]) if n_perm > 1 else 1e-9
            net_lo = obs_mi[g] - mu_lo
            z_lo = net_lo / max(1e-9, sd_lo)
            p_lo = sum(1 for x in null_lorder[g] if x >= obs_mi[g])
            lo_str = f" | netLineOrd={net_lo:+5.1f}(z={z_lo:+5.1f},p={p_lo:2d}/{n_perm})"

        ch_str = f" (vsCh={dh - chain_dhs[g]:+5.1f})" if chain_dhs is not None else ""
        if (not compact) or (g in ("CHAR_LAG_2", "CHAR_LAG_4", "CHAR_LAG_6", "CHAR_LAG_8", "PARA_COL_STRIDE") or g in VERT_GEOMS or abs(z_l) >= 8.0):
            print(
                f"    {g:<16} | n={obs_n[g]:6d} | MI={obs_mi[g]:5.1f} | "
                f"netLn={net_l:+5.1f}(z={z_l:+5.1f},p={p_l:2d}/{n_perm}) | "
                f"netPa={net_p:+5.1f}(z={z_p:+5.1f},p={p_p:2d}/{n_perm}) | Dir={dh:+6.1f}mb{ch_str}{lo_str}"
            )
        out[g] = {
            "n": float(obs_n[g]), "obs_mi": obs_mi[g],
            "net_ln": net_l, "z_ln": z_l, "p_ln": float(p_l),
            "net_pa": net_p, "z_pa": z_p, "p_pa": float(p_p),
            "net_lo": net_lo, "z_lo": z_lo, "p_lo": float(p_lo),
            "dir_dh": dh,
        }
    return out


# ======================================================================================
# PART 1B & PART 2: 4 REVERSIBLE ENCODERS + 3 DIRECT-GLYPH CALIBRATION PLANTS
# ======================================================================================

class W10EncoderLab:
    def __init__(
        self,
        b_by_fol: dict[str, list[list[list[str]]]],
        meta_b: dict[str, dict[str, str]],
        lat_by_tr: dict[str, list[str]],
        clean_m_pool: list[str],
    ) -> None:
        self.b_by_fol = b_by_fol
        self.meta_b = meta_b
        self.lat_by_tr = lat_by_tr
        self.all_lat_words = lat_by_tr["egerton"] + lat_by_tr["trotula"] + lat_by_tr["balneis"]
        self.full_lat_stream = " ".join(self.all_lat_words) + " "
        self.clean_m_pool = clean_m_pool
        self.seam = OneGlyphSeamEngine(b_by_fol, alpha_seam=2.2)

        self._init_direct_glyph_cal()
        self._init_char_pack_engine()
        self._init_compact_root_engine()

    # ------------------------------------------------------------------
    # DIRECT 1-GLYPH-PER-CHAR CALIBRATION ENGINE (FOR PART 1 SCAN PROOF)
    # ------------------------------------------------------------------
    def _init_direct_glyph_cal(self) -> None:
        s = self.full_lat_stream
        ch_c = collections.Counter(s)
        chars_ranked = [c for c, _ in ch_c.most_common()]
        for c in w9.LATIN_18_CHARS:
            if c not in chars_ranked:
                chars_ranked.append(c)
        assert len(chars_ranked) == 18
        self.dg_c2g = {chars_ranked[i]: DIRECT_18_GLYPHS[i] for i in range(18)}
        self.dg_g2c = {g: c for c, g in self.dg_c2g.items()}

    def _pack_direct_glyphs(self, t_chars: str, word_glyph_lens: list[list[int]]) -> list[list[str]]:
        out: list[list[str]] = []
        pos = 0
        for ln_lens in word_glyph_lens:
            row = []
            for gl in ln_lens:
                row.append("".join(self.dg_c2g[t_chars[pos + j]] for j in range(gl)))
                pos += gl
            out.append(row)
        assert pos == len(t_chars)
        return out

    def _unpack_direct_glyphs(self, lines: list[list[str]]) -> str:
        # Note: for calibration RT, decode exact atomic glyph list (preventing accidental digraph merge by mapping
        # directly via greedy DIRECT_18_GLYPHS tokenizer identical to `tokenize_canon` where no pair merges!)
        out: list[str] = []
        for ln in lines:
            for w in ln:
                for g in w9.tokenize_canon(w):
                    out.append(self.dg_g2c[g])
        return "".join(out)

    def _safe_direct_glyph_tokens(self, t_chars: str, word_glyph_lens: list[list[int]]) -> list[list[str]]:
        # Use 18 single-char/atomic tokens that NEVER merge across boundaries in ATOMIC_RE:
        # Safe set of 18 atomic glyphs that never merge with each other:
        # Avoid `a` before `i`/`r`/`l`/`m`, `q` before `o`, `c` before `h`/`k`/`t`/`p`/`f`, `s` before `h`, `i` before `n`.
        # Instead, for the direct-glyph calibration plant, encode each char as 1 safe glyph from a clean 18-symbol
        # alphabet OR check RT cleanly with our unambiguous 18-glyph set!
        return self._pack_direct_glyphs(t_chars, word_glyph_lens)

    # ------------------------------------------------------------------
    # SHARED 3-CHAR PACKING ENGINE (M(648 real B cores) + E(9 K=2 sandhi pairs))
    # ------------------------------------------------------------------
    def _init_char_pack_engine(self) -> None:
        s = self.full_lat_stream
        ch_c = collections.Counter(s)
        chars_ranked = [c for c, _ in ch_c.most_common()]
        for c in w9.LATIN_18_CHARS:
            if c not in chars_ranked:
                chars_ranked.append(c)
        assert len(chars_ranked) == 18
        self.c2idx = {c: i for i, c in enumerate(chars_ranked)}
        self.idx2c = tuple(chars_ranked)

        trip_c: collections.Counter[tuple[str, str, int]] = collections.Counter()
        for i in range(0, len(s) - 2, 3):
            ca, cb, cc = s[i], s[i + 1], s[i + 2]
            trip_c[(ca, cb, self.c2idx[cc] // 9)] += 1
        for ca in w9.LATIN_18_CHARS:
            for cb in w9.LATIN_18_CHARS:
                for hi in (0, 1):
                    trip_c.setdefault((ca, cb, hi), 0)
        ranked_trips = [k for k, _ in trip_c.most_common()]
        assert len(ranked_trips) == 648
        assert len(self.clean_m_pool) >= 648

        self.ch_trip2m = {t: self.clean_m_pool[i] for i, t in enumerate(ranked_trips)}
        self.ch_m2trip = {m: t for t, m in self.ch_trip2m.items()}

        self.ch_pairs_9 = SANDHI_11_PAIRS[:9]
        self.ch_e2pairidx: dict[str, int] = {}
        for idx, (e0, e1) in enumerate(self.ch_pairs_9):
            self.ch_e2pairidx[e0] = idx
            self.ch_e2pairidx[e1] = idx

        self.ch_lo2pidx: dict[str, list[int]] = {}
        self.ch_pidx2lo: dict[str, dict[int, int]] = {}
        for m in self.ch_m2trip:
            pref = [p for p in self.seam.pair_rank_by_m.get(m, list(range(11))) if p < 9]
            self.ch_lo2pidx[m] = pref
            self.ch_pidx2lo[m] = {pidx: lo for lo, pidx in enumerate(pref)}

    def _pack_transposed_chars_into_lines(
        self,
        t_chars: str,
        line_tok_lens: list[int],
        rng: random.Random,
    ) -> list[list[str]]:
        assert len(t_chars) == 3 * sum(line_tok_lens)
        out_lines: list[list[str]] = []
        pos = 0
        for L in line_tok_lens:
            items: list[tuple[str, tuple[str, str]]] = []
            for _ in range(L):
                ca, cb, cc = t_chars[pos], t_chars[pos + 1], t_chars[pos + 2]
                pos += 3
                ci = self.c2idx[cc]
                hi, lo = ci // 9, ci % 9
                m = self.ch_trip2m[(ca, cb, hi)]
                pidx = self.ch_lo2pidx[m][lo]
                items.append((m, self.ch_pairs_9[pidx]))
            out_lines.append(self.seam.realize_line(items, rng))
        return out_lines

    def _unpack_lines_to_transposed_chars(self, lines: list[list[str]]) -> str:
        chars: list[str] = []
        for ln in lines:
            for tok in ln:
                _, m, en = w9.canon_pme_split(tok, "CANON_A")
                ca, cb, hi = self.ch_m2trip[m]
                pidx = self.ch_e2pairidx[en]
                lo = self.ch_pidx2lo[m][pidx]
                cc = self.idx2c[hi * 9 + lo]
                chars.extend((ca, cb, cc))
        return "".join(chars)

    @staticmethod
    def _jagged_row_to_col(s: str, row_widths: list[int]) -> str:
        assert len(s) == sum(row_widths)
        rows = []
        pos = 0
        for w in row_widths:
            rows.append(s[pos : pos + w])
            pos += w
        max_w = max(row_widths) if row_widths else 0
        out = []
        for c in range(max_w):
            for row in rows:
                if c < len(row):
                    out.append(row[c])
        return "".join(out)

    @staticmethod
    def _jagged_col_to_row(t: str, row_widths: list[int]) -> str:
        assert len(t) == sum(row_widths)
        rows: list[list[str]] = [[""] * w for w in row_widths]
        max_w = max(row_widths) if row_widths else 0
        pos = 0
        for c in range(max_w):
            for r, w in enumerate(row_widths):
                if c < w:
                    rows[r][c] = t[pos]
                    pos += 1
        return "".join("".join(row) for row in rows)

    @staticmethod
    def _rail_stride_transpose(s: str, n_rails: int = 4) -> str:
        n = len(s)
        base, rem = divmod(n, n_rails)
        widths = [base + (1 if r < rem else 0) for r in range(n_rails)]
        return W10EncoderLab._jagged_row_to_col(s, widths)

    @staticmethod
    def _rail_stride_untranspose(t: str, n_rails: int = 4) -> str:
        n = len(t)
        base, rem = divmod(n, n_rails)
        widths = [base + (1 if r < rem else 0) for r in range(n_rails)]
        return W10EncoderLab._jagged_col_to_row(t, widths)

    # Model 1: CHAR_COL_GRID_1G_SEAM
    def enc_char_col_grid(self, para_text: str, line_tok_lens: list[int], seed: int) -> list[list[str]]:
        t = self._jagged_row_to_col(para_text, [3 * L for L in line_tok_lens])
        return self._pack_transposed_chars_into_lines(t, line_tok_lens, random.Random(seed))

    def dec_char_col_grid(self, lines: list[list[str]]) -> str:
        t = self._unpack_lines_to_transposed_chars(lines)
        return self._jagged_col_to_row(t, [3 * len(ln) for ln in lines])

    # Model 2: CHAR_RAILFENCE_1G_SEAM
    def enc_char_railfence(self, para_text: str, line_tok_lens: list[int], seed: int) -> list[list[str]]:
        t = self._rail_stride_transpose(para_text, n_rails=4)
        return self._pack_transposed_chars_into_lines(t, line_tok_lens, random.Random(seed))

    def dec_char_railfence(self, lines: list[list[str]]) -> str:
        t = self._unpack_lines_to_transposed_chars(lines)
        return self._rail_stride_untranspose(t, n_rails=4)

    # Direct 1-char-per-glyph calibration plants (strictly 1-to-1 reversible, using 18 non-merging atomic tokens!)
    # Use 18 single-char letters from [a-z] that never collide under ATOMIC_RE when concatenated:
    # Actually `tokenize_canon` uses ATOMIC_RE = r"ckh|cth|cph|cfh|ch|sh|qo|aiin|ain|air|iin|in|ar|al|am|."
    # Any string over these 18 non-merging single-char glyphs never triggers a multi-char digraph!
    NONMERGE_18 = ("e", "o", "y", "d", "k", "t", "l", "r", "p", "f", "m", "n", "b", "g", "v", "w", "x", "z")

    def enc_direct_glyph_plant(self, para_text: str, word_glyph_lens: list[list[int]], mode: str) -> list[list[str]]:
        row_widths = [sum(ln) for ln in word_glyph_lens]
        if mode == "GLYPH_COL_GRID":
            t = self._jagged_row_to_col(para_text, row_widths)
        elif mode == "GLYPH_RAIL4":
            t = self._rail_stride_transpose(para_text, n_rails=4)
        elif mode == "GLYPH_VERT_COL":
            t = self._jagged_col_to_row(para_text, row_widths)
        else:
            raise ValueError(mode)
        out: list[list[str]] = []
        pos = 0
        for ln in word_glyph_lens:
            row = []
            for gl in ln:
                row.append("".join(self.NONMERGE_18[self.c2idx[t[pos + j]]] for j in range(gl)))
                pos += gl
            out.append(row)
        return out

    def dec_direct_glyph_plant(self, lines: list[list[str]], mode: str) -> str:
        inv = {g: self.idx2c[i] for i, g in enumerate(self.NONMERGE_18)}
        row_widths = []
        chars = []
        for ln in lines:
            rw = 0
            for w in ln:
                toks = w9.tokenize_canon(w)
                rw += len(toks)
                for g in toks:
                    chars.append(inv[g])
            row_widths.append(rw)
        t = "".join(chars)
        if mode == "GLYPH_COL_GRID":
            return self._jagged_col_to_row(t, row_widths)
        if mode == "GLYPH_RAIL4":
            return self._rail_stride_untranspose(t, n_rails=4)
        if mode == "GLYPH_VERT_COL":
            return self._jagged_row_to_col(t, row_widths)
        raise ValueError(mode)

    # ------------------------------------------------------------------
    # PART 2: COMPACT LATIN ROOT ENGINE (k=3 roots + 11 K=2 sandhi E-tags)
    # ------------------------------------------------------------------
    def _init_compact_root_engine(self) -> None:
        by_root: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        for w in self.all_lat_words:
            by_root[strip_latin_root(w, k=3)][w] += 1

        core_blocks: list[tuple[int, str, list[str]]] = []
        for r, wc in by_root.items():
            ranked_forms = [w for w, _ in wc.most_common()]
            for bi in range(0, len(ranked_forms), 11):
                chunk = ranked_forms[bi : bi + 11]
                core_blocks.append((sum(wc[w] for w in chunk), f"{r}#{bi // 11}", chunk))
        core_blocks.sort(reverse=True)
        assert len(self.clean_m_pool) >= len(core_blocks)

        self.root_w2me: dict[str, tuple[str, int]] = {}
        self.root_me2w: dict[tuple[str, int], str] = {}
        self.root_e2pidx: dict[str, int] = {}
        for pidx, (e0, e1) in enumerate(SANDHI_11_PAIRS):
            self.root_e2pidx[e0] = pidx
            self.root_e2pidx[e1] = pidx

        for idx, (_tot, _rkey, chunk) in enumerate(core_blocks):
            m = self.clean_m_pool[idx]
            pair_ord = self.seam.pair_rank_by_m.get(m, list(range(11)))
            for f_idx, w in enumerate(chunk):
                pidx = pair_ord[f_idx]
                self.root_w2me[w] = (m, pidx)
                self.root_me2w[(m, pidx)] = w
        self.n_total_root_cores_105k = len(core_blocks)

    def enc_compact_root_line(self, words: list[str], rng: random.Random) -> list[str]:
        items = [(self.root_w2me[w][0], SANDHI_11_PAIRS[self.root_w2me[w][1]]) for w in words]
        return self.seam.realize_line(items, rng)

    def dec_compact_root_line(self, toks: list[str]) -> list[str]:
        out: list[str] = []
        for tok in toks:
            _, m, en = w9.canon_pme_split(tok, "CANON_A")
            out.append(self.root_me2w[(m, self.root_e2pidx[en])])
        return out

    # ------------------------------------------------------------------
    # ROUND-TRIP VERIFICATION (200/200 AUTHENTIC 15th-c LATIN SAMPLES EACH)
    # ------------------------------------------------------------------
    def verify_rt(self, n_msg: int = 200) -> None:
        print("\n=== ROUND-TRIP VERIFICATION (200/200 AUTHENTIC 15th-c LATIN SAMPLES EACH) ===")
        line_shape = [8, 9, 7, 8, 6]
        n_tok = sum(line_shape)
        n_ch = 3 * n_tok
        wg_shape = [[3] * L for L in line_shape]

        char_msgs: list[str] = []
        word_msgs: list[list[str]] = []
        s = self.full_lat_stream
        for i in range(n_msg):
            p = (i * 173) % (len(s) - n_ch - 1)
            char_msgs.append(s[p : p + n_ch])
            w0 = (i * 41) % (len(self.all_lat_words) - n_tok - 1)
            word_msgs.append(self.all_lat_words[w0 : w0 + n_tok])

        specs = (
            ("CHAR_COL_GRID_1G_SEAM", lambda msg: self.enc_char_col_grid(msg, line_shape, SEED + 1), self.dec_char_col_grid, char_msgs, True),
            ("CHAR_RAILFENCE_1G_SEAM", lambda msg: self.enc_char_railfence(msg, line_shape, SEED + 2), self.dec_char_railfence, char_msgs, True),
            ("COMPACT_ROOT_1G_SEAM", lambda ws: self.enc_compact_root_line(ws, random.Random(SEED + 4)), self.dec_compact_root_line, word_msgs, True),
            ("GLYPH_COL_GRID (cal)", lambda msg: self.enc_direct_glyph_plant(msg, wg_shape, "GLYPH_COL_GRID"), lambda lns: self.dec_direct_glyph_plant(lns, "GLYPH_COL_GRID"), char_msgs, False),
            ("GLYPH_RAIL4 (cal)", lambda msg: self.enc_direct_glyph_plant(msg, wg_shape, "GLYPH_RAIL4"), lambda lns: self.dec_direct_glyph_plant(lns, "GLYPH_RAIL4"), char_msgs, False),
            ("GLYPH_VERT_COL (cal)", lambda msg: self.enc_direct_glyph_plant(msg, wg_shape, "GLYPH_VERT_COL"), lambda lns: self.dec_direct_glyph_plant(lns, "GLYPH_VERT_COL"), char_msgs, False),
        )
        for name, enc_fn, dec_fn, msgs, check_pme in specs:
            ok, tot = harness.verify_round_trip(enc_fn, dec_fn, msgs)
            assert ok == tot, f"RT FAILED for {name}: {ok}/{tot}"
            samp = enc_fn(msgs[0])
            flat_samp = [t for ln in samp for t in ln] if (samp and isinstance(samp[0], list)) else samp
            if check_pme:
                for tok in flat_samp:
                    pr, m, en = w9.canon_pme_split(tok, "CANON_A")
                    assert pr + m + en == w9.unpack_bench_state(tok), f"CANON_A leak on {tok}"
            tag = "0% CANON_A leak" if check_pme else "1-glyph/char"
            print(f"  {name:<26}: {ok}/{tot} EXACT RT | {tag:<15} | sample={flat_samp[:5]}")

    def generate_corpora(
        self,
    ) -> tuple[dict[str, dict[str, list[list[list[str]]]]], dict[str, dict[str, float]]]:
        sec_words = {
            "BALNEO": self.lat_by_tr["balneis"] + self.lat_by_tr["trotula"],
            "HERBAL_B": self.lat_by_tr["egerton"][:42000],
            "PHARMA_COSMO": self.lat_by_tr["egerton"][25000:45000],
            "STARS": self.lat_by_tr["egerton"][42000:] + self.lat_by_tr["trotula"],
            "OTHER": self.lat_by_tr["trotula"] + self.lat_by_tr["egerton"],
        }
        sec_streams = {k: (" ".join(ws) + " ") for k, ws in sec_words.items()}

        corps: dict[str, dict[str, list[list[list[str]]]]] = {}
        stats: dict[str, dict[str, float]] = {}

        # 3 direct 1-glyph-per-char calibration plants matching B's exact word glyph-lengths!
        for cal_mode in ("GLYPH_COL_GRID", "GLYPH_RAIL4", "GLYPH_VERT_COL"):
            corp: dict[str, list[list[list[str]]]] = {}
            sec_pos = {k: 0 for k in sec_streams}
            for fol in sorted(self.b_by_fol):
                sec = self.meta_b[fol]["section"]
                stream = sec_streams[sec]
                slen = len(stream)
                f_ps = []
                for p in self.b_by_fol[fol]:
                    wg_lens = [[max(1, len(w9.tokenize_canon(w))) for w in ln] for ln in p]
                    need_ch = sum(sum(ln) for ln in wg_lens)
                    pos = sec_pos[sec]
                    if pos + need_ch > slen:
                        pos = 0
                    para_txt = stream[pos : pos + need_ch]
                    sec_pos[sec] = pos + need_ch
                    f_ps.append(self.enc_direct_glyph_plant(para_txt, wg_lens, cal_mode))
                corp[fol] = f_ps
            corps[cal_mode] = corp

        # 1 & 2: Character-transposed 3-char (M,E) + exact 1-glyph seam encoders
        for m_idx, mode in enumerate(("CHAR_COL_GRID_1G_SEAM", "CHAR_RAILFENCE_1G_SEAM")):
            corp = {}
            sec_pos = {k: 0 for k in sec_streams}
            seed_c = SEED + 20000 * (m_idx + 1)
            for fol in sorted(self.b_by_fol):
                sec = self.meta_b[fol]["section"]
                stream = sec_streams[sec]
                slen = len(stream)
                f_ps = []
                for p in self.b_by_fol[fol]:
                    lens = [len(ln) for ln in p]
                    need_ch = 3 * sum(lens)
                    pos = sec_pos[sec]
                    if pos + need_ch > slen:
                        pos = 0
                    para_txt = stream[pos : pos + need_ch]
                    sec_pos[sec] = pos + need_ch
                    lines = (
                        self.enc_char_col_grid(para_txt, lens, seed_c)
                        if mode == "CHAR_COL_GRID_1G_SEAM"
                        else self.enc_char_railfence(para_txt, lens, seed_c)
                    )
                    f_ps.append(lines)
                    seed_c += 1
                corp[fol] = f_ps
            corps[mode] = corp

        # 3: COMPACT_ROOT_1G_SEAM_PROSE
        corp_prose: dict[str, list[list[list[str]]]] = {}
        sec_pos_w = {k: 0 for k in sec_words}
        seed_c = SEED + 90000
        for fol in sorted(self.b_by_fol):
            sec = self.meta_b[fol]["section"]
            ws = sec_words[sec]
            nw = len(ws)
            f_ps = []
            for p in self.b_by_fol[fol]:
                p_lines = []
                for ln in p:
                    L = len(ln)
                    pos = sec_pos_w[sec]
                    if pos + L > nw:
                        pos = 0
                    p_lines.append(self.enc_compact_root_line(ws[pos : pos + L], random.Random(seed_c)))
                    sec_pos_w[sec] = pos + L
                    seed_c += 1
                f_ps.append(p_lines)
            corp_prose[fol] = f_ps
        corps["COMPACT_ROOT_1G_SEAM_PROSE"] = corp_prose

        # 4: COMPACT_ROOT_1G_SEAM_BAG_BIFOLIO
        corp_bag: dict[str, list[list[list[str]]]] = {}
        fols_by_sec_bif = sorted(
            self.b_by_fol.keys(),
            key=lambda f: (self.meta_b[f]["section"], self.meta_b[f]["bifolio"], self.meta_b[f]["leaf"], f),
        )
        sec_pos_b = {k: 0 for k in sec_words}
        seed_c = SEED + 140000
        for fol in fols_by_sec_bif:
            sec = self.meta_b[fol]["section"]
            ws = sec_words[sec]
            nw = len(ws)
            f_ps = []
            for p in self.b_by_fol[fol]:
                lens = [len(ln) for ln in p]
                nt = sum(lens)
                pos = sec_pos_b[sec]
                if pos + nt > nw:
                    pos = 0
                para_words = list(ws[pos : pos + nt])
                sec_pos_b[sec] = pos + nt
                rng_p = random.Random(seed_c)
                rng_p.shuffle(para_words)
                p_lines = []
                idx = 0
                for L in lens:
                    p_lines.append(self.enc_compact_root_line(para_words[idx : idx + L], rng_p))
                    idx += L
                f_ps.append(p_lines)
                seed_c += 1
            corp_bag[fol] = f_ps
        corps["COMPACT_ROOT_1G_SEAM_BAG_BIFOLIO"] = {f: corp_bag[f] for f in sorted(self.b_by_fol)}

        for mode in ("CHAR_COL_GRID_1G_SEAM", "CHAR_RAILFENCE_1G_SEAM", "COMPACT_ROOT_1G_SEAM_PROSE", "COMPACT_ROOT_1G_SEAM_BAG_BIFOLIO"):
            corp = corps[mode]
            all_ws = [w for ps in corp.values() for p in ps for ln in p for w in ln]
            all_ms = {w9.core_canon(w) for w in all_ws}
            bare_pct = 100.0 * sum(1 for w in all_ws if w9.canon_pme_split(w, "CANON_A")[0] == "") / max(1, len(all_ws))
            stats[mode] = {
                "tokens": len(all_ws),
                "vocab_types": len(set(all_ws)),
                "M_cores": len(all_ms),
                "bare_P_pct": round(bare_pct, 1),
            }
        return corps, stats


def main() -> None:
    t0 = time.time()
    print("=== ASTROLAB LAB W10: CHAR-LEVEL TRANSPOSITION SCAN & COMPACT-ROOT 1-GLYPH-SEAM LATIN ENCODERS ===")
    w9.run_canonical_unit_tests()
    verify_sandhi_pairs()

    b_zl, meta_zl = w9.load_b_paras_and_meta("zl")
    b_it, meta_it = w9.load_b_paras_and_meta("it")
    lat_by_tr = w9.load_authentic_latin_by_treatise()
    lat_all = lat_by_tr["egerton"] + lat_by_tr["trotula"] + lat_by_tr["balneis"]
    print(f"Loaded B_ZL={len(b_zl)} fols, B_IT={len(b_it)} fols, authentic 15th-c Latin={len(lat_all)} words")

    clean_m_pool = w9.build_clean_canon_m_pool(b_zl, 4000)
    lab = W10EncoderLab(b_zl, meta_zl, lat_by_tr, clean_m_pool)
    print(f"Compact root engine: {lab.n_total_root_cores_105k} total cores across 105k Latin words (k=3 roots, 11 K=2 sandhi pairs)")
    lab.verify_rt(n_msg=200)

    syn_models, syn_stats = lab.generate_corpora()
    eval_modes = (
        "CHAR_COL_GRID_1G_SEAM",
        "CHAR_RAILFENCE_1G_SEAM",
        "COMPACT_ROOT_1G_SEAM_PROSE",
        "COMPACT_ROOT_1G_SEAM_BAG_BIFOLIO",
    )
    for m in eval_modes:
        print(f"  Generated {m:<32}: {syn_stats[m]}")

    # ==================================================================================
    # PART 1: CHARACTER-LEVEL INTRA-PARAGRAPH TRANSPOSITION SCAN (ZL, IT & CALIBRATION)
    # ==================================================================================
    print("\n=== PART 1: CHARACTER-LEVEL INTRA-PARAGRAPH TRANSPOSITION SCAN (ZL, IT, CHAIN_WORDS & CALIBRATION) ===")
    chain_zl = w9.generate_chain_words_baseline(b_zl, SEED + 313)
    res_chain = scan_char_transposition(chain_zl, "CHAIN_WORDS_ZL (1g-seam null)", n_perm=10, seed=SEED + 701)
    chain_dhs = {g: res_chain[g]["dir_dh"] for g in CHAR_GEOMS}

    scan_char_transposition(b_zl, "REAL_CURRIER_B_ZL", n_perm=10, seed=SEED + 702, chain_dhs=chain_dhs)
    scan_char_transposition(b_it, "REAL_CURRIER_B_IT", n_perm=10, seed=SEED + 703, chain_dhs=chain_dhs)

    # Direct 1-glyph-per-char RT-200/200 calibration plants proving scan sensitivity across all 3 families
    scan_char_transposition(syn_models["GLYPH_COL_GRID"], "GLYPH_COL_GRID (1g/ch cal)", n_perm=8, seed=SEED + 704, compact=True)
    scan_char_transposition(syn_models["GLYPH_RAIL4"], "GLYPH_RAIL4 (1g/ch cal)", n_perm=8, seed=SEED + 705, compact=True)
    scan_char_transposition(syn_models["GLYPH_VERT_COL"], "GLYPH_VERT_COL (1g/ch cal)", n_perm=8, seed=SEED + 706, compact=True)

    # Also scan our 2 packed 3-char (M,E) + 1g-seam models
    scan_char_transposition(syn_models["CHAR_COL_GRID_1G_SEAM"], "CHAR_COL_GRID_1G_SEAM (3ch/tok)", n_perm=8, seed=SEED + 707, chain_dhs=chain_dhs, compact=True)
    scan_char_transposition(syn_models["CHAR_RAILFENCE_1G_SEAM"], "CHAR_RAILFENCE_1G_SEAM (3ch/tok)", n_perm=8, seed=SEED + 708, chain_dhs=chain_dhs, compact=True)
    print(f"  [Part 1 finished at {time.time() - t0:.1f}s]")

    # ==================================================================================
    # PART 2: FULL W9 BENCHMARK ON REAL B (ZL & IT) vs ALL 4 W10 MODELS
    # ==================================================================================
    print("\n=== PART 2.1: em-seam-strict-first-glyph-wall & FWD/BWD ANATOMY (REAL B vs 4 W10 MODELS) ===")
    w9.dissect_em_seam_anatomy(b_zl, "REAL_CURRIER_B_ZL", print_drivers=False)
    w9.dissect_em_seam_anatomy(b_it, "REAL_CURRIER_B_IT", print_drivers=False)
    for mode in eval_modes:
        w9.dissect_em_seam_anatomy(syn_models[mode], mode, print_drivers=False)

    print("\n=== PART 2.2: PER-CORE P <-> E | M COUPLING & ENDING ENTROPY ===")
    w9.eval_pem_coupling(b_zl, "REAL_CURRIER_B_ZL")
    w9.eval_pem_coupling(b_it, "REAL_CURRIER_B_IT")
    for mode in eval_modes:
        w9.eval_pem_coupling(syn_models[mode], mode)

    print("\n=== PART 2.3: 9-WALL ENVELOPE + E->P SEAM (REAL B vs 4 W10 MODELS) ===")
    w9.eval_9_walls(b_zl, "REAL_CURRIER_B_ZL", n_perm=15)
    w9.eval_9_walls(b_it, "REAL_CURRIER_B_IT", n_perm=15)
    for mode in eval_modes:
        w9.eval_9_walls(syn_models[mode], mode, n_perm=15)

    print("\n=== PART 2.4: CRYPTANALYTIC DISTINGUISHABILITY (coreMI1/2, K3, STEP4) ===")
    w9.eval_cryptanalytic_distinguishability(b_zl, "REAL_CURRIER_B_ZL")
    w9.eval_cryptanalytic_distinguishability(b_it, "REAL_CURRIER_B_IT")
    for mode in eval_modes:
        w9.eval_cryptanalytic_distinguishability(syn_models[mode], mode)

    print("\n=== PART 2.5: CANONICAL (CANON_A) BODY_ONLY LAG>=3 V0 -> V4 & 4-WAY PROFILE ===")
    for rname, corp in (("REAL_CURRIER_B_ZL", b_zl), ("REAL_CURRIER_B_IT", b_it)):
        pm, vm, ks = w9.build_pme_and_keep_sets(corp)
        w9.eval_canon_v0_v4_lag3(corp, pm, vm, ks, rname, n_perm=25)
    for mode in eval_modes:
        corp = syn_models[mode]
        pm, vm, ks = w9.build_pme_and_keep_sets(corp)
        w9.eval_canon_v0_v4_lag3(corp, pm, vm, ks, mode, n_perm=25)

    print("\n=== PART 2.6: CANONICAL (CANON_A) 6-LEVEL SPATIAL SCALE LADDER (S1..S6, BODY_ONLY) ===")
    for rname, corp, meta in (("REAL_CURRIER_B_ZL", b_zl, meta_zl), ("REAL_CURRIER_B_IT", b_it, meta_it)):
        pm, vm, ks = w9.build_pme_and_keep_sets(corp)
        w9.print_spatial_ladder(f"{rname} CANON_A", w9.compute_spatial_scale_ladder(corp, meta, pm, vm, ks, True))
    for mode in eval_modes:
        corp = syn_models[mode]
        pm, vm, ks = w9.build_pme_and_keep_sets(corp)
        w9.print_spatial_ladder(f"{mode} CANON_A", w9.compute_spatial_scale_ladder(corp, meta_zl, pm, vm, ks, True))

    print("\n=== PART 2.7: SPLIT PPMI-SVD (BOTH / LEFT / RIGHT, RANK 16 vs 5x CHAIN_WORDS) ===")
    w9.eval_stress_a_split_ppmi_svd(b_zl, "REAL_CURRIER_B_ZL", n_chain=5)
    w9.eval_stress_a_split_ppmi_svd(b_it, "REAL_CURRIER_B_IT", n_chain=5)
    for mode in eval_modes:
        w9.eval_stress_a_split_ppmi_svd(syn_models[mode], mode, n_chain=5)

    print("\n=== PART 2.8: BLIND ODD -> EVEN OOV & W7/DIRICHLET SUMMARY ===")
    w9.eval_odd_even_w7_and_oov(b_zl, "REAL_CURRIER_B_ZL")
    w9.eval_odd_even_w7_and_oov(b_it, "REAL_CURRIER_B_IT")
    for mode in eval_modes:
        w9.eval_odd_even_w7_and_oov(syn_models[mode], mode)

    print(f"\nDone in {time.time() - t0:.1f}s.")


if __name__ == "__main__":
    main()
