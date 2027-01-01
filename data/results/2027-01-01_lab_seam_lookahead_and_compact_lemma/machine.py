#!/usr/bin/env python3
"""
W11: Forensic 1-Glyph Seam & Right-Neighbor Lookahead Audit on Currier B (`ZL` & `IT`)
+ 3 Strictly Reversible (`200/200` RT, ZERO SAT, 0% `CANON_A` leak) Compact-Lemma
15th-Century Latin Encoders (`Egerton 747`, `Trotula`, `De Balneis`).

Part 1A — Attribution of `R3`, `TOP60 coreMI1_netLn`, `K3`, and `STEP4` on Real Currier B:
  - Builds matched folio-multiset and paragraph-multiset `1G_SEAM_NO_AA` (and `ALLOW_AA`)
    surrogates preserving Currier B's exact word multiset + empirical 1-glyph surface
    contact rule (`seam_state_8(w_{t-1}) -> first_atomic_glyph(w_t)`) + anti-adjacent-repeat
    (`w_t != w_{t-1}`), with ZERO `M_{t-1} -> M_t` or word-to-word bigram table.
  - Compares `R3`, `TOP60 coreMI1_fol/netLn`, `coreMI2`, `K3`, `STEP4`, `AA/ABA`, `EP`, and
    `dH(M|E8)` directly against real `ZL` & `IT`.

Part 1B — Right-Neighbor Lookahead / Bidirectional Seam Audit on `LAG>=3` `DE > EX` (`BODY_ONLY`):
  - For every `LAG>=3` same-canonical-core pair `(w_a, w_b)` inside a paragraph (`para[1:]`),
    compares `P(E_a == E_b)` (exact ending match and `seam_state_8` match) when right neighbors
    share the same first atomic glyph (`first(w_{a+1}) == first(w_{b+1})`) vs different,
    AND symmetrically checks left neighbors (`seam8(w_{a-1}) == seam8(w_{b-1})` for `P_a == P_b`).
  - Also stratifies `LAG>=3` folio-excess `EX` vs `DE` by `SAME_RFG` vs `DIFF_RFG`.
  - Calibrated with `200x` matched within-line shuffled-neighbor null AND with Part 2's
    `COMPACT_LEMMA_LOOKAHEAD_E` (`200/200` RT positive plant) & `COMPACT_LEMMA_SEAM_AND_POS_E`
    (negative control).

Part 2 — 3 Strictly Reversible (`200/200` RT, ZERO SAT) Repairs of `COMPACT_ROOT_1G_SEAM_BAG_BIFOLIO`:
  All 3 share a true compact `~650-750` 100%-real-B-core inventory (ZERO synthetic cores!)
  over authentic bifolio-ordered 15th-c Latin (`Egerton 747 + Trotula + De Balneis`, `folded17`):
  1. `COMPACT_LEMMA_FULL1G_NOAA`: compact real-B root inventory + exact `E` grammatical tag
     + full empirical left-to-right 1-glyph seam (`E_{t-1} -> first_glyph(w_t)` across both `P`
     and bare `head(M)`) + reversible anti-`AA` prefix alternate.
  2. `COMPACT_LEMMA_LOOKAHEAD_E`: builds on #1 with a bijective right-neighbor 1-glyph seam
     modulation of `E_t` conditioned strictly on `first_glyph(w_{t+1})` (100% readable from
     the visible page with ZERO hidden state!) + anti-`AA`.
  3. `COMPACT_LEMMA_SEAM_AND_POS_E`: builds on #1 with a bijective line/word-position
     modulation of `E_t` (no lookahead, no hidden state — decoded directly from visible `(li, wi)`)
     + full left-to-right 1-glyph seam + anti-`AA`.
"""

from __future__ import annotations

import bisect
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

SEED = 20270101 + 1111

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


def first_atomic_glyph(w: str) -> str:
    pr, m, _ = w9.canon_pme_split(w, "CANON_A")
    return pr if pr != "" else w9.core_head_canon(m)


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


# ======================================================================================
# PART 1A: MATCHED 1-GLYPH SURFACE SEAM + ANTI-AA SURROGATE (ZERO M->M BIGRAM TABLE)
# ======================================================================================

def generate_1g_seam_surrogate(
    b_by_fol: dict[str, list[list[list[str]]]],
    scope: str = "fol",
    avoid_aa: bool = True,
    seed: int = SEED + 101,
) -> dict[str, list[list[list[str]]]]:
    """
    Reorders each folio's (or paragraph's) exact word multiset using ONLY:
      1. Empirical 1-glyph surface contact `P_B(first_atomic_glyph(w_t) | seam_state_8(w_{t-1}))`,
      2. Optional anti-adjacent-repeat (`w_t != w_{t-1}`).
    Uses ZERO `M_{t-1} -> M_t` or word-to-word bigram table and preserves exact word multisets.
    """
    rng = random.Random(seed)
    all_raw = {w for ps in b_by_fol.values() for p in ps for ln in p for w in ln}
    w2fg = {w: first_atomic_glyph(w) for w in all_raw}
    w2st = {w: w9.seam_state_8(w) for w in all_raw}

    fg_c: collections.Counter[str] = collections.Counter()
    st_fg_c: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
    st_tot: collections.Counter[str] = collections.Counter()
    tot_tok = 0

    for ps in b_by_fol.values():
        for p in ps:
            for ln in p:
                st = "START"
                for w in ln:
                    fg = w2fg[w]
                    fg_c[fg] += 1
                    st_fg_c[st][fg] += 1
                    st_tot[st] += 1
                    tot_tok += 1
                    st = w2st[w]

    all_fgs = tuple(sorted(fg_c.keys()))
    n_fg = max(1, len(all_fgs))
    p_fg = {fg: (fg_c[fg] + 0.5) / (tot_tok + 0.5 * n_fg) for fg in all_fgs}
    lr: dict[str, dict[str, float]] = {}
    for st in set(st_tot.keys()) | {"START"}:
        nt = float(st_tot[st])
        d_st: dict[str, float] = {}
        for fg in all_fgs:
            p_cond = (st_fg_c[st][fg] + 1.0 * p_fg[fg]) / (nt + 1.0)
            d_st[fg] = p_cond / max(1e-12, p_fg[fg])
        lr[st] = d_st

    def sample_lines_from_bag(bag_words: list[str], line_lens: list[int]) -> list[list[str]]:
        buckets: dict[str, list[str]] = collections.defaultdict(list)
        for w in bag_words:
            buckets[w2fg[w]].append(w)
        for lst in buckets.values():
            rng.shuffle(lst)
        active_fgs = [fg for fg, lst in buckets.items() if lst]

        out_lines: list[list[str]] = []
        for L in line_lens:
            row: list[str] = []
            st = "START"
            prev_w = ""
            for _ in range(L):
                lr_st = lr.get(st, lr["START"])
                # Compute weights over non-empty buckets; if avoid_aa, check whether bucket has a word != prev_w
                cand_fgs: list[str] = []
                cand_w: list[float] = []
                for fg in active_fgs:
                    lst = buckets[fg]
                    if not lst:
                        continue
                    if avoid_aa and prev_w:
                        # Fast check: last element or any element != prev_w
                        if lst[-1] == prev_w and all(x == prev_w for x in lst):
                            continue
                    cand_fgs.append(fg)
                    cand_w.append(len(lst) * lr_st.get(fg, 1.0))

                if not cand_fgs:
                    # Fallback: only prev_w remains in the entire bag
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
                if avoid_aa and prev_w and lst[-1] == prev_w and len(lst) > 1:
                    # Swap with a random element != prev_w
                    for idx in range(len(lst) - 2, -1, -1):
                        if lst[idx] != prev_w:
                            lst[idx], lst[-1] = lst[-1], lst[idx]
                            break
                w = lst.pop()
                if not lst:
                    active_fgs.remove(chosen_fg)
                row.append(w)
                prev_w = w
                st = w2st[w]
            out_lines.append(row)
        return out_lines

    out: dict[str, list[list[list[str]]]] = {}
    for fol in sorted(b_by_fol):
        ps = b_by_fol[fol]
        if scope == "para":
            nps = []
            for p in ps:
                bag = [w for ln in p for w in ln]
                lens = [len(ln) for ln in p]
                res_p = sample_lines_from_bag(bag, lens)
                nps.append(res_p)
            out[fol] = nps
        else:
            bag = [w for p in ps for ln in p for w in ln]
            all_lens = [len(ln) for p in ps for ln in p]
            sampled_all = sample_lines_from_bag(bag, all_lens)
            nps = []
            idx = 0
            for p in ps:
                k = len(p)
                nps.append(sampled_all[idx : idx + k])
                idx += k
            out[fol] = nps

        # Strict exact multiset check
        orig_c = collections.Counter(w for p in ps for ln in p for w in ln)
        new_c = collections.Counter(w for p in out[fol] for ln in p for w in ln)
        assert orig_c == new_c, f"Multiset mismatch on {fol}"
    return out


# ======================================================================================
# PART 1B: RIGHT-NEIGHBOR LOOKAHEAD & LEFT-NEIGHBOR BIDIRECTIONAL AUDIT ON LAG>=3 DE>EX
# ======================================================================================

def audit_lag3_neighbor_lookahead(
    by_fol: dict[str, list[list[list[str]]]],
    label: str,
    n_perm: int = 200,
    seed: int = SEED + 404,
) -> dict[str, float]:
    """
    For every `LAG>=3` same-canonical-core pair `(w_a, w_b)` inside a paragraph (`BODY_ONLY = para[1:]`):
      1. Right-neighbor test (interior pairs where both `a` and `b` have in-line right neighbor):
         `P(E_a == E_b | first(w_{a+1}) == first(w_{b+1}))` vs `DIFF`,
         `P(seam8(E_a) == seam8(E_b) | SAME_RFG)` vs `DIFF_RFG`,
         and `P(E_a == E_b | P_a == P_b, SAME_RFG)` vs `DIFF_RFG` (direct `EX vs DE` driver!).
      2. Symmetric left-neighbor test (pairs where both `a` and `b` have in-line left neighbor):
         `P(P_a == P_b | seam8(w_{a-1}) == seam8(w_{b-1}))` vs `DIFF_LSE8`,
         and fine `E_{a-1} == E_{b-1}` vs `DIFF`.
      3. Calibrated with `n_perm = 200` within-line shuffled-neighbor permutations (preserving
         exact paragraph/line word multisets and exact `LAG>=3` core pairs while randomizing
         left/right neighbors inside each line!).
      4. Also stratifies folio-excess `EX` vs `DE` (`obs / within-folio shuffled null`) by
         `SAME_RFG` vs `DIFF_RFG` to directly test whether `DE > EX` depends on right neighbors.
    """
    rng = random.Random(seed)
    pme_map, vmap, keep_sets = w9.build_pme_and_keep_sets(by_fol)
    k4 = keep_sets["V4_CORE_ONLY"]

    sym_d: list[dict[str, int]] = [dict() for _ in range(7)]

    def gid(i: int, s: str) -> int:
        d = sym_d[i]
        v = d.get(s)
        if v is None:
            v = len(d) + 1
            d[s] = v
        return v

    # Pack each word as (core_keep_id, core_all_id, p_id, e_id, s8_id, fg_id, fe_id)
    tok_pack: dict[str, tuple[int, int, int, int, int, int, int]] = {}
    for w, (pr, m, en) in pme_map.items():
        mc = re.sub(r"e+", "e", m)
        fg = pr if pr != "" else w9.core_head_canon(m)
        tok_pack[w] = (
            gid(0, mc) if mc in k4 else 0,
            gid(1, mc) if mc else 0,
            gid(2, pr),
            gid(3, en),
            gid(4, w9.seam_state_8(w)),
            gid(5, fg),
            gid(6, w9.fine_end(w)),
        )

    # Extract BODY_ONLY paragraphs
    body_paras: list[list[list[tuple[int, int, int, int, int, int, int]]]] = []
    fol_body: list[tuple[list[list[int]], list[tuple[int, int, int, int, int, int, int]]]] = []
    for fol in sorted(by_fol):
        ps = [p[1:] for p in by_fol[fol] if len(p) > 1]
        ps = [p for p in ps if p]
        if not ps:
            continue
        f_shapes = []
        f_flat = []
        for p in ps:
            pl = [[tok_pack[w] for w in ln] for ln in p]
            body_paras.append(pl)
            f_shapes.append([len(ln) for ln in pl])
            for ln in pl:
                f_flat.extend(ln)
        if len(ps) >= 2:
            fol_body.append((f_shapes, f_flat))

    def measure_paras(paras, use_all_cores: bool = False):
        # Right: (n_same_rfg, eqE_same, eqS8_same, n_diff_rfg, eqE_diff, eqS8_diff,
        #         sp_n_same, sp_eqE_same, sp_n_diff, sp_eqE_diff)
        r_ns = r_es = r_s8s = r_nd = r_ed = r_s8d = 0
        sp_ns = sp_es = sp_nd = sp_ed = 0
        # Left: (n_same_l8, eqP_same, n_diff_l8, eqP_diff, n_same_lfe, eqP_same_fe, n_diff_lfe, eqP_diff_fe)
        l_ns = l_ps = l_nd = l_pd = 0
        lf_ns = lf_ps = lf_nd = lf_pd = 0
        c_idx = 1 if use_all_cores else 0

        for p in paras:
            if len(p) < 4:
                continue
            by_c: dict[int, list[tuple[int, int, int, int, int, int, int]]] = {}
            for li, ln in enumerate(p):
                L = len(ln)
                for wi, t in enumerate(ln):
                    cid = t[c_idx]
                    if not cid:
                        continue
                    rfg = ln[wi + 1][5] if wi + 1 < L else 0
                    ls8 = ln[wi - 1][4] if wi > 0 else 0
                    lfe = ln[wi - 1][6] if wi > 0 else 0
                    by_c.setdefault(cid, []).append((li, t[2], t[3], t[4], rfg, ls8, lfe))
            for lst in by_c.values():
                k = len(lst)
                if k < 2:
                    continue
                for i in range(k):
                    li1, p1, e1, s1, rfg1, ls1, lfe1 = lst[i]
                    for j in range(i + 1, k):
                        li2, p2, e2, s2, rfg2, ls2, lfe2 = lst[j]
                        if li2 - li1 < 3:
                            continue
                        if rfg1 and rfg2:
                            eq_e = 1 if e1 == e2 else 0
                            eq_s = 1 if s1 == s2 else 0
                            if rfg1 == rfg2:
                                r_ns += 1
                                r_es += eq_e
                                r_s8s += eq_s
                                if p1 == p2:
                                    sp_ns += 1
                                    sp_es += eq_e
                            else:
                                r_nd += 1
                                r_ed += eq_e
                                r_s8d += eq_s
                                if p1 == p2:
                                    sp_nd += 1
                                    sp_ed += eq_e
                        if ls1 and ls2:
                            eq_p = 1 if p1 == p2 else 0
                            if ls1 == ls2:
                                l_ns += 1
                                l_ps += eq_p
                            else:
                                l_nd += 1
                                l_pd += eq_p
                            if lfe1 == lfe2:
                                lf_ns += 1
                                lf_ps += eq_p
                            else:
                                lf_nd += 1
                                lf_pd += eq_p

        pr_s = 100.0 * r_es / max(1, r_ns)
        pr_d = 100.0 * r_ed / max(1, r_nd)
        ps8_s = 100.0 * r_s8s / max(1, r_ns)
        ps8_d = 100.0 * r_s8d / max(1, r_nd)
        psp_s = 100.0 * sp_es / max(1, sp_ns)
        psp_d = 100.0 * sp_ed / max(1, sp_nd)
        pl_s = 100.0 * l_ps / max(1, l_ns)
        pl_d = 100.0 * l_pd / max(1, l_nd)
        plf_s = 100.0 * lf_ps / max(1, lf_ns)
        plf_d = 100.0 * lf_pd / max(1, lf_nd)
        return {
            "r_ns": r_ns, "r_nd": r_nd,
            "pr_s": pr_s, "pr_d": pr_d, "dR_E": pr_s - pr_d,
            "ps8_s": ps8_s, "ps8_d": ps8_d, "dR_S8": ps8_s - ps8_d,
            "sp_ns": sp_ns, "sp_nd": sp_nd, "psp_s": psp_s, "psp_d": psp_d, "dR_Esp": psp_s - psp_d,
            "l_ns": l_ns, "l_nd": l_nd, "pl_s": pl_s, "pl_d": pl_d, "dL_P": pl_s - pl_d,
            "lf_ns": lf_ns, "lf_nd": lf_nd, "plf_s": plf_s, "plf_d": plf_d, "dL_Pfe": plf_s - plf_d,
        }

    obs_k4 = measure_paras(body_paras, use_all_cores=False)
    obs_all = measure_paras(body_paras, use_all_cores=True)

    # 200x matched within-line shuffled-neighbor null
    null_k4_rE, null_k4_rS8, null_k4_lP = [], [], []
    null_all_rE, null_all_rS8, null_all_lP = [], [], []
    for _ in range(n_perm):
        sh_paras = []
        for p in body_paras:
            sp = []
            for ln in p:
                cp = list(ln)
                rng.shuffle(cp)
                sp.append(cp)
            sh_paras.append(sp)
        mk = measure_paras(sh_paras, use_all_cores=False)
        ma = measure_paras(sh_paras, use_all_cores=True)
        null_k4_rE.append(mk["dR_E"])
        null_k4_rS8.append(mk["dR_S8"])
        null_k4_lP.append(mk["dL_P"])
        null_all_rE.append(ma["dR_E"])
        null_all_rS8.append(ma["dR_S8"])
        null_all_lP.append(ma["dL_P"])

    def z_p(obs_v: float, arr: list[float]) -> tuple[float, float, int]:
        mu = statistics.fmean(arr)
        sd = statistics.stdev(arr) if len(arr) > 1 else 1e-9
        return obs_v - mu, (obs_v - mu) / max(1e-9, sd), sum(1 for x in arr if x >= obs_v)

    net_k_rE, z_k_rE, p_k_rE = z_p(obs_k4["dR_E"], null_k4_rE)
    net_k_rS, z_k_rS, p_k_rS = z_p(obs_k4["dR_S8"], null_k4_rS8)
    net_k_lP, z_k_lP, p_k_lP = z_p(obs_k4["dL_P"], null_k4_lP)

    net_a_rE, z_a_rE, p_a_rE = z_p(obs_all["dR_E"], null_all_rE)
    net_a_rS, z_a_rS, p_a_rS = z_p(obs_all["dR_S8"], null_all_rS8)
    net_a_lP, z_a_lP, p_a_lP = z_p(obs_all["dL_P"], null_all_lP)

    # Stratified folio-excess EX vs DE inside SAME_RFG vs DIFF_RFG (V4_KEEP, 25x folio shuffle)
    def count_strat_ex_de(fb_items):
        # [same_EX, same_DE, diff_EX, diff_DE]
        res = [0, 0, 0, 0]
        for shapes, flat in fb_items:
            pos = 0
            for p_lens in shapes:
                by_c: dict[int, list[tuple[int, int, int, int]]] = {}
                for li, L in enumerate(p_lens):
                    ln = flat[pos : pos + L]
                    pos += L
                    for wi, t in enumerate(ln):
                        cid = t[0]
                        if not cid or wi + 1 >= L:
                            continue
                        by_c.setdefault(cid, []).append((li, t[2], t[3], ln[wi + 1][5]))
                for lst in by_c.values():
                    k = len(lst)
                    for i in range(k):
                        li1, p1, e1, rfg1 = lst[i]
                        for j in range(i + 1, k):
                            li2, p2, e2, rfg2 = lst[j]
                            if li2 - li1 < 3 or p1 != p2:
                                continue
                            base = 0 if rfg1 == rfg2 else 2
                            res[base + (0 if e1 == e2 else 1)] += 1
        return res

    obs_st = count_strat_ex_de(fol_body)
    n_st = [[], [], [], []]
    for _ in range(25):
        sh_fb = []
        for shapes, flat in fol_body:
            fl = list(flat)
            rng.shuffle(fl)
            sh_fb.append((shapes, fl))
        c = count_strat_ex_de(sh_fb)
        for idx in range(4):
            n_st[idx].append(c[idx])
    ex_same = obs_st[0] / max(1e-9, statistics.fmean(n_st[0]))
    de_same = obs_st[1] / max(1e-9, statistics.fmean(n_st[1]))
    ex_diff = obs_st[2] / max(1e-9, statistics.fmean(n_st[2]))
    de_diff = obs_st[3] / max(1e-9, statistics.fmean(n_st[3]))

    print(f"\n  [PART 1B LAG>=3 LOOKAHEAD AUDIT: {label}] (BODY_ONLY, n_perm={n_perm})")
    print(
        f"    V4_KEEP   | RIGHT(n={obs_k4['r_ns']}/{obs_k4['r_nd']}): "
        f"P(E=E|sameRFG)={obs_k4['pr_s']:4.1f}% vs diff={obs_k4['pr_d']:4.1f}% "
        f"(d={obs_k4['dR_E']:+5.1f}pp, net={net_k_rE:+5.1f}pp, z={z_k_rE:+5.2f}, p={p_k_rE:3d}/{n_perm}) | "
        f"S8 d={obs_k4['dR_S8']:+5.1f}pp (z={z_k_rS:+5.2f}, p={p_k_rS:3d}/{n_perm})"
    )
    print(
        f"              | P=P only({obs_k4['sp_ns']}/{obs_k4['sp_nd']}): same={obs_k4['psp_s']:4.1f}% vs diff={obs_k4['psp_d']:4.1f}% "
        f"(d={obs_k4['dR_Esp']:+5.1f}pp) | FOL-EXCESS SAME_RFG: EX={ex_same:.2f}x DE={de_same:.2f}x | DIFF_RFG: EX={ex_diff:.2f}x DE={de_diff:.2f}x"
    )
    print(
        f"              | LEFT (n={obs_k4['l_ns']}/{obs_k4['l_nd']}): "
        f"P(P=P|sameL8)={obs_k4['pl_s']:4.1f}% vs diff={obs_k4['pl_d']:4.1f}% "
        f"(d={obs_k4['dL_P']:+5.1f}pp, net={net_k_lP:+5.1f}pp, z={z_k_lP:+5.2f}, p={p_k_lP:3d}/{n_perm}) | "
        f"fineE d={obs_k4['dL_Pfe']:+5.1f}pp"
    )
    print(
        f"    ALL_CORES | RIGHT(n={obs_all['r_ns']}/{obs_all['r_nd']}): "
        f"P(E=E|sameRFG)={obs_all['pr_s']:4.1f}% vs diff={obs_all['pr_d']:4.1f}% "
        f"(d={obs_all['dR_E']:+5.1f}pp, net={net_a_rE:+5.1f}pp, z={z_a_rE:+5.2f}, p={p_a_rE:3d}/{n_perm}) | "
        f"S8 d={obs_all['dR_S8']:+5.1f}pp (z={z_a_rS:+5.2f}, p={p_a_rS:3d}/{n_perm})"
    )
    print(
        f"              | LEFT (n={obs_all['l_ns']}/{obs_all['l_nd']}): "
        f"P(P=P|sameL8)={obs_all['pl_s']:4.1f}% vs diff={obs_all['pl_d']:4.1f}% "
        f"(d={obs_all['dL_P']:+5.1f}pp, net={net_a_lP:+5.1f}pp, z={z_a_lP:+5.2f}, p={p_a_lP:3d}/{n_perm}) | "
        f"fineE d={obs_all['dL_Pfe']:+5.1f}pp"
    )
    return {
        "k4_dR_E": obs_k4["dR_E"], "k4_zR_E": z_k_rE, "k4_pR_E": float(p_k_rE),
        "k4_dR_S8": obs_k4["dR_S8"], "k4_zR_S8": z_k_rS, "k4_pR_S8": float(p_k_rS),
        "k4_dL_P": obs_k4["dL_P"], "k4_zL_P": z_k_lP, "k4_pL_P": float(p_k_lP),
        "all_dR_E": obs_all["dR_E"], "all_zR_E": z_a_rE, "all_pR_E": float(p_a_rE),
        "all_dR_S8": obs_all["dR_S8"], "all_zR_S8": z_a_rS, "all_pR_S8": float(p_a_rS),
        "all_dL_P": obs_all["dL_P"], "all_zL_P": z_a_lP, "all_pL_P": float(p_a_lP),
        "ex_same": ex_same, "de_same": de_same, "ex_diff": ex_diff, "de_diff": de_diff,
    }


# ======================================================================================
# PART 2: 3 STRICTLY REVERSIBLE (200/200 RT, ZERO SAT) COMPACT-LEMMA 15th-c LATIN ENCODERS
# ======================================================================================

class W11CompactLemmaLab:
    """
    Shared true compact `~650-750` 100%-real-B-core inventory over authentic 15th-c Latin
    (`Egerton 747 + Trotula + De Balneis`, `folded17`) with 3 strictly reversible encoders:
      1. `COMPACT_LEMMA_FULL1G_NOAA`
      2. `COMPACT_LEMMA_LOOKAHEAD_E`
      3. `COMPACT_LEMMA_SEAM_AND_POS_E`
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

        # Learn empirical B prefix, ending, and 1-glyph surface contact tables (ZERO M->M!)
        self._fit_b_surface_tables(b_by_fol)
        # Build true compact <= 780 100%-real-B-core inventory encoding all 13,130 Latin words 1-to-1
        self._build_compact_lemma_inventory(b_by_fol)
        # Cache lookahead ending bijections per (M, fg_next)
        self._look_perm_cache: dict[tuple[str, str], tuple[tuple[str, ...], dict[str, int]]] = {}

    def _fit_b_surface_tables(self, b_by_fol: dict[str, list[list[list[str]]]]) -> None:
        p_glob: collections.Counter[str] = collections.Counter()
        e_glob: collections.Counter[str] = collections.Counter()
        p_by_m: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        e_by_m: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        m_counts: collections.Counter[str] = collections.Counter()

        st_c: collections.Counter[str] = collections.Counter()
        fg_c: collections.Counter[str] = collections.Counter()
        st_fg_c: collections.Counter[tuple[str, str]] = collections.Counter()
        tot_tr = 0

        for ps in b_by_fol.values():
            for p in ps:
                for ln in p:
                    st_prev = "START"
                    for w in ln:
                        pr, m, en = w9.canon_pme_split(w, "CANON_A")
                        if m:
                            m_counts[m] += 1
                        if pr in w9.P_POOL_A:
                            p_glob[pr] += 1
                            p_by_m[m][pr] += 1
                        if en in w9.CANON_ENDS_STR:
                            e_glob[en] += 1
                            e_by_m[m][en] += 1
                        fg = pr if pr != "" else w9.core_head_canon(m)
                        st_c[st_prev] += 1
                        fg_c[fg] += 1
                        st_fg_c[(st_prev, fg)] += 1
                        tot_tr += 1
                        st_prev = w9.seam_state_8(w)

        p_tot = float(sum(p_glob.values()))
        e_tot = float(sum(e_glob.values()))
        self.p_glob_prob = {pr: (p_glob[pr] + 1.0) / (p_tot + len(w9.P_POOL_A)) for pr in w9.P_POOL_A}
        self.e_glob_prob = {en: (e_glob[en] + 1.0) / (e_tot + len(w9.CANON_ENDS_STR)) for en in w9.CANON_ENDS_STR}

        self.p_logp_by_m: dict[str, dict[str, float]] = {}
        self.e_logp_by_m: dict[str, dict[str, float]] = {}
        self.e_ord_by_m: dict[str, tuple[str, ...]] = {}
        self.e_inv_by_m: dict[str, dict[str, int]] = {}
        self.m_head: dict[str, str] = {}

        prior_p = 0.25
        prior_e = 0.25
        for m in m_counts:
            self.m_head[m] = w9.core_head_canon(m)
            mc_p = p_by_m[m]
            nt_p = float(sum(mc_p.values()))
            self.p_logp_by_m[m] = {
                pr: math.log((mc_p[pr] + prior_p * self.p_glob_prob[pr]) / (nt_p + prior_p))
                for pr in w9.P_POOL_A
            }
            mc_e = e_by_m[m]
            nt_e = float(sum(mc_e.values()))
            el = {
                en: math.log((mc_e[en] + prior_e * self.e_glob_prob[en]) / (nt_e + prior_e))
                for en in w9.CANON_ENDS_STR
            }
            self.e_logp_by_m[m] = el
            ord_e = tuple(sorted(w9.CANON_ENDS_STR, key=lambda en: (-el[en], w9.CANON_ENDS_STR.index(en))))
            self.e_ord_by_m[m] = ord_e
            self.e_inv_by_m[m] = {en: idx for idx, en in enumerate(ord_e)}

        self.pmi: dict[tuple[str, str], float] = {}
        all_fgs = tuple(fg_c.keys())
        n_fg = max(1, len(all_fgs))
        for st, st_n in st_c.items():
            for fg in all_fgs:
                p_fg = (fg_c[fg] + 0.5) / (tot_tr + 0.5 * n_fg)
                p_fg_given_st = (st_fg_c[(st, fg)] + 2.0 * p_fg) / (float(st_n) + 2.0)
                self.pmi[(st, fg)] = max(-2.8, min(2.8, math.log(p_fg_given_st / p_fg)))

        self.real_b_cores_set = set(m_counts.keys())

    def _build_compact_lemma_inventory(self, b_by_fol: dict[str, list[list[list[str]]]]) -> None:
        # Request 960 clean cores — verify ALL cores we actually use are 100% real Currier B cores!
        clean_pool = w9.build_clean_canon_m_pool(b_by_fol, 950)
        real_clean_pool = [m for m in clean_pool if m in self.real_b_cores_set]

        by_root: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        for w in self.all_lat_words:
            by_root[strip_latin_root(w, k=3)][w] += 1

        # Top 380 most frequent Latin roots get dedicated real B cores (<=22 forms/core);
        # remaining tail roots pack cleanly (up to 22 forms/core) so ALL 13,130 Latin words fit in ~720 real B cores!
        roots_ranked = sorted(by_root.items(), key=lambda kv: (-sum(kv[1].values()), kv[0]))
        dedicated_blocks: list[tuple[int, list[str]]] = []
        tail_words: list[tuple[int, str]] = []
        for r_idx, (_r, wc) in enumerate(roots_ranked):
            ranked_forms = [w for w, _ in wc.most_common()]
            if r_idx < 380:
                for bi in range(0, len(ranked_forms), 22):
                    chunk = ranked_forms[bi : bi + 22]
                    dedicated_blocks.append((sum(wc[w] for w in chunk), chunk))
            else:
                for w, c in wc.items():
                    tail_words.append((c, w))

        tail_words.sort(key=lambda x: (-x[0], x[1]))
        tail_blocks: list[tuple[int, list[str]]] = []
        for bi in range(0, len(tail_words), 22):
            chunk_pairs = tail_words[bi : bi + 22]
            tail_blocks.append((sum(c for c, _ in chunk_pairs), [w for _, w in chunk_pairs]))

        all_blocks = dedicated_blocks + tail_blocks
        all_blocks.sort(key=lambda x: -x[0])
        assert len(all_blocks) <= len(real_clean_pool), (
            f"Need {len(all_blocks)} real B cores, have {len(real_clean_pool)}"
        )

        self.n_cores_total = len(all_blocks)
        self.w2mslot: dict[str, tuple[str, int]] = {}
        self.mslot2w: dict[tuple[str, int], str] = {}
        for idx, (_tot, chunk) in enumerate(all_blocks):
            m = real_clean_pool[idx]
            assert m in self.real_b_cores_set
            for slot_i, w in enumerate(chunk):
                self.w2mslot[w] = (m, slot_i)
                self.mslot2w[(m, slot_i)] = w

    def _get_lookahead_perm(self, m: str, fg_next: str, alpha_look: float = 2.6) -> tuple[tuple[str, ...], dict[str, int]]:
        key = (m, fg_next)
        cached = self._look_perm_cache.get(key)
        if cached is not None:
            return cached
        el = self.e_logp_by_m[m]
        if fg_next == "<EOL>":
            # Mild line-final affinity (matching B's -am/-om/-y line-end without breaking E|M)
            scored = sorted(
                w9.CANON_ENDS_STR,
                key=lambda en: (-el[en], w9.CANON_ENDS_STR.index(en)),
            )
        else:
            scored = sorted(
                w9.CANON_ENDS_STR,
                key=lambda en: (
                    -(el[en] + alpha_look * self.pmi.get((w9.seam_state_8(en), fg_next), 0.0)),
                    w9.CANON_ENDS_STR.index(en),
                ),
            )
        perm = tuple(scored)
        inv = {en: idx for idx, en in enumerate(perm)}
        self._look_perm_cache[key] = (perm, inv)
        return perm, inv

    def _choose_p_seam(
        self,
        m: str,
        st_prev: str,
        en: str,
        prev_w: str,
        rng: random.Random,
        alpha_seam: float = 2.4,
        temp: float = 0.65,
        avoid_aa: bool = True,
    ) -> str:
        pl = self.p_logp_by_m[m]
        hd = self.m_head[m]
        scored: list[tuple[float, str]] = []
        for pr in w9.P_POOL_A:
            fg = pr if pr != "" else hd
            sc = pl[pr] + alpha_seam * self.pmi.get((st_prev, fg), 0.0)
            scored.append((sc, pr))
        # Filter out exact adjacent repeat if avoid_aa
        if avoid_aa and prev_w:
            non_aa = [(sc, pr) for sc, pr in scored if (pr + m + en) != prev_w]
            if non_aa:
                scored = non_aa
        max_sc = max(sc for sc, _ in scored)
        weights = [math.exp(max(-20.0, (sc - max_sc) / temp)) for sc, _ in scored]
        tot = sum(weights)
        r = rng.random() * tot
        acc = 0.0
        for (_, pr), wt in zip(scored, weights):
            acc += wt
            if r <= acc:
                return pr
        return scored[-1][1]

    def _choose_p_indep(
        self,
        m: str,
        prev_m: str,
        prev_p: str,
        rng: random.Random,
        temp: float = 0.85,
        avoid_same_mp: bool = True,
    ) -> str:
        pl = self.p_logp_by_m[m]
        scored = [(pl[pr], pr) for pr in w9.P_POOL_A]
        if avoid_same_mp and m == prev_m:
            non_rep = [(sc, pr) for sc, pr in scored if pr != prev_p]
            if non_rep:
                scored = non_rep
        max_sc = max(sc for sc, _ in scored)
        weights = [math.exp(max(-20.0, (sc - max_sc) / temp)) for sc, _ in scored]
        tot = sum(weights)
        r = rng.random() * tot
        acc = 0.0
        for (_, pr), wt in zip(scored, weights):
            acc += wt
            if r <= acc:
                return pr
        return scored[-1][1]

    # ------------------------------------------------------------------
    # MODEL 1: COMPACT_LEMMA_FULL1G_NOAA (200/200 RT)
    # ------------------------------------------------------------------
    def enc_full1g_noaa(self, para_lines: list[list[str]], seed: int) -> list[list[str]]:
        rng = random.Random(seed)
        out: list[list[str]] = []
        for ln in para_lines:
            row: list[str] = []
            st_prev = "START"
            prev_w = ""
            for w in ln:
                m, slot = self.w2mslot[w]
                en = self.e_ord_by_m[m][slot]
                pr = self._choose_p_seam(m, st_prev, en, prev_w, rng, alpha_seam=2.4, temp=0.65, avoid_aa=True)
                tok = pr + m + en
                row.append(tok)
                prev_w = tok
                st_prev = w9.seam_state_8(en)
            out.append(row)
        return out

    def dec_full1g_noaa(self, para_lines: list[list[str]]) -> list[list[str]]:
        out: list[list[str]] = []
        for ln in para_lines:
            row: list[str] = []
            for tok in ln:
                _, m, en = w9.canon_pme_split(tok, "CANON_A")
                slot = self.e_inv_by_m[m][en]
                row.append(self.mslot2w[(m, slot)])
            out.append(row)
        return out

    # ------------------------------------------------------------------
    # MODEL 2: COMPACT_LEMMA_LOOKAHEAD_E (200/200 RT, ZERO HIDDEN STATE)
    # ------------------------------------------------------------------
    def enc_lookahead_e(self, para_lines: list[list[str]], seed: int) -> list[list[str]]:
        rng = random.Random(seed)
        out: list[list[str]] = []
        for ln in para_lines:
            ms_slots = [self.w2mslot[w] for w in ln]
            ps: list[str] = []
            fgs: list[str] = []
            prev_m = ""
            prev_p = ""
            for m, _ in ms_slots:
                pr = self._choose_p_indep(m, prev_m, prev_p, rng, temp=0.80, avoid_same_mp=True)
                ps.append(pr)
                fgs.append(pr if pr != "" else self.m_head[m])
                prev_m, prev_p = m, pr
            row: list[str] = []
            L = len(ms_slots)
            for t, (m, slot) in enumerate(ms_slots):
                fg_next = fgs[t + 1] if t + 1 < L else "<EOL>"
                perm, _ = self._get_lookahead_perm(m, fg_next, alpha_look=2.6)
                en = perm[slot]
                row.append(ps[t] + m + en)
            out.append(row)
        return out

    def dec_lookahead_e(self, para_lines: list[list[str]]) -> list[list[str]]:
        out: list[list[str]] = []
        for ln in para_lines:
            parsed = [w9.canon_pme_split(tok, "CANON_A") for tok in ln]
            fgs = [pr if pr != "" else self.m_head[m] for pr, m, _ in parsed]
            L = len(parsed)
            row: list[str] = []
            for t, (_pr, m, en) in enumerate(parsed):
                fg_next = fgs[t + 1] if t + 1 < L else "<EOL>"
                _, inv = self._get_lookahead_perm(m, fg_next, alpha_look=2.6)
                slot = inv[en]
                row.append(self.mslot2w[(m, slot)])
            out.append(row)
        return out

    # ------------------------------------------------------------------
    # MODEL 3: COMPACT_LEMMA_SEAM_AND_POS_E (200/200 RT, NO LOOKAHEAD)
    # ------------------------------------------------------------------
    @staticmethod
    def _pos_shift_slot(slot: int, li: int, wi: int, forward: bool) -> int:
        """
        Exact bijection on `0..21` cycling within 4-ending blocks `(0..3, 4..7, ..., 16..19, 20..21)`
        by deterministic page-visible phase `phi = (li + wi) % block_len`.
        """
        b = slot // 4
        b_start = b * 4
        b_len = min(4, 22 - b_start)
        off = slot - b_start
        phi = (li + wi) % b_len
        new_off = (off + phi) % b_len if forward else (off - phi) % b_len
        return b_start + new_off

    def enc_seam_and_pos_e(self, para_lines: list[list[str]], seed: int) -> list[list[str]]:
        rng = random.Random(seed)
        out: list[list[str]] = []
        for li, ln in enumerate(para_lines):
            row: list[str] = []
            st_prev = "START"
            prev_w = ""
            for wi, w in enumerate(ln):
                m, slot = self.w2mslot[w]
                s_mod = self._pos_shift_slot(slot, li, wi, forward=True)
                en = self.e_ord_by_m[m][s_mod]
                pr = self._choose_p_seam(m, st_prev, en, prev_w, rng, alpha_seam=2.4, temp=0.65, avoid_aa=True)
                tok = pr + m + en
                row.append(tok)
                prev_w = tok
                st_prev = w9.seam_state_8(en)
            out.append(row)
        return out

    def dec_seam_and_pos_e(self, para_lines: list[list[str]]) -> list[list[str]]:
        out: list[list[str]] = []
        for li, ln in enumerate(para_lines):
            row: list[str] = []
            for wi, tok in enumerate(ln):
                _, m, en = w9.canon_pme_split(tok, "CANON_A")
                s_mod = self.e_inv_by_m[m][en]
                slot = self._pos_shift_slot(s_mod, li, wi, forward=False)
                row.append(self.mslot2w[(m, slot)])
            out.append(row)
        return out

    # ------------------------------------------------------------------
    # ROUND-TRIP VERIFICATION (200/200 AUTHENTIC 15th-c LATIN SAMPLES)
    # ------------------------------------------------------------------
    def verify_rt(self, n_msg: int = 200) -> None:
        print("\n=== ROUND-TRIP VERIFICATION (200/200 AUTHENTIC 15th-c LATIN PASSAGES EACH) ===")
        line_shape = [8, 9, 7, 8, 6]
        n_tok = sum(line_shape)
        msgs: list[list[list[str]]] = []
        for i in range(n_msg):
            w0 = (i * 47) % (len(self.all_lat_words) - n_tok - 1)
            chunk = self.all_lat_words[w0 : w0 + n_tok]
            para = []
            pos = 0
            for L in line_shape:
                para.append(chunk[pos : pos + L])
                pos += L
            msgs.append(para)

        specs = (
            ("COMPACT_LEMMA_FULL1G_NOAA", lambda p: self.enc_full1g_noaa(p, SEED + 11), self.dec_full1g_noaa),
            ("COMPACT_LEMMA_LOOKAHEAD_E", lambda p: self.enc_lookahead_e(p, SEED + 22), self.dec_lookahead_e),
            ("COMPACT_LEMMA_SEAM_AND_POS_E", lambda p: self.enc_seam_and_pos_e(p, SEED + 33), self.dec_seam_and_pos_e),
        )
        for name, enc_fn, dec_fn in specs:
            ok, tot = harness.verify_round_trip(enc_fn, dec_fn, msgs)
            assert ok == tot, f"RT FAILED for {name}: {ok}/{tot}"
            samp = enc_fn(msgs[0])
            flat = [tok for ln in samp for tok in ln]
            for tok in flat:
                pr, m, en = w9.canon_pme_split(tok, "CANON_A")
                assert pr + m + en == w9.unpack_bench_state(tok), f"CANON_A leak on {tok}"
            print(f"  {name:<30}: {ok}/{tot} EXACT RT | 0% CANON_A leak | sample={flat[:6]}")

    def generate_corpora(self) -> tuple[dict[str, dict[str, list[list[list[str]]]]], dict[str, dict[str, float]]]:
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

        # Build identical bifolio-ordered paragraph-bag Latin passages for all 3 models so differences are 100% causal!
        latin_paras_by_fol: dict[str, list[list[list[str]]]] = {}
        sec_pos = {k: 0 for k in sec_words}
        rng_bag = random.Random(SEED + 55555)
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
                para_words = list(ws[pos : pos + nt])
                sec_pos[sec] = pos + nt
                rng_bag.shuffle(para_words)
                p_lines = []
                idx = 0
                for L in lens:
                    p_lines.append(para_words[idx : idx + L])
                    idx += L
                f_ps.append(p_lines)
            latin_paras_by_fol[fol] = f_ps

        corps: dict[str, dict[str, list[list[list[str]]]]] = {}
        stats: dict[str, dict[str, float]] = {}
        model_fns = (
            ("COMPACT_LEMMA_FULL1G_NOAA", self.enc_full1g_noaa, SEED + 10000),
            ("COMPACT_LEMMA_LOOKAHEAD_E", self.enc_lookahead_e, SEED + 20000),
            ("COMPACT_LEMMA_SEAM_AND_POS_E", self.enc_seam_and_pos_e, SEED + 30000),
        )
        for name, enc_fn, base_seed in model_fns:
            corp: dict[str, list[list[list[str]]]] = {}
            s_c = base_seed
            for fol in sorted(self.b_by_fol):
                f_ps = []
                for p in latin_paras_by_fol[fol]:
                    f_ps.append(enc_fn(p, s_c))
                    s_c += 1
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
    print("=== ASTROLAB LAB W11: 1G-SEAM/LOOKAHEAD FORENSIC AUDIT & 3 REVERSIBLE COMPACT-LEMMA LATIN ENCODERS ===")
    w9.run_canonical_unit_tests()

    b_zl, meta_zl = w9.load_b_paras_and_meta("zl")
    b_it, meta_it = w9.load_b_paras_and_meta("it")
    lat_by_tr = w9.load_authentic_latin_by_treatise()
    lat_all = lat_by_tr["egerton"] + lat_by_tr["trotula"] + lat_by_tr["balneis"]
    print(f"Loaded B_ZL={len(b_zl)} fols, B_IT={len(b_it)} fols, authentic 15th-c Latin={len(lat_all)} words")

    # ==================================================================================
    # PART 1A: 1G_SEAM_NO_AA SURROGATE ATTRIBUTION (R3, coreMI1_netLn, K3, STEP4, AA/ABA)
    # ==================================================================================
    print("\n=== PART 1A: 1-GLYPH SEAM + ANTI-AA SURROGATE ATTRIBUTION ON REAL CURRIER B (ZERO M->M TABLE) ===")
    surr_allow_fol = generate_1g_seam_surrogate(b_zl, scope="fol", avoid_aa=False, seed=SEED + 101)
    surr_noaa_fol = generate_1g_seam_surrogate(b_zl, scope="fol", avoid_aa=True, seed=SEED + 102)
    surr_noaa_para = generate_1g_seam_surrogate(b_zl, scope="para", avoid_aa=True, seed=SEED + 103)

    for nm, cp in (
        ("REAL_CURRIER_B_ZL", b_zl),
        ("REAL_CURRIER_B_IT", b_it),
        ("1G_SEAM_ALLOW_AA_FOL", surr_allow_fol),
        ("1G_SEAM_NO_AA_FOL", surr_noaa_fol),
        ("1G_SEAM_NO_AA_PARA", surr_noaa_para),
    ):
        aa_p, aba_p = aa_aba_rates(cp)
        print(f"  [AA/ABA] {nm:<24}: AA={aa_p:4.2f}% | ABA={aba_p:4.2f}% (ratio AA/ABA={aa_p / max(0.01, aba_p):.2f}x)")

    print("\n  [Part 1A Diagnostic: R3, EP, coreMI1_netLn, K3, STEP4 for Allow-AA vs No-AA Fol vs No-AA Para]")
    w9.eval_9_walls(surr_allow_fol, "1G_SEAM_ALLOW_AA_FOL", n_perm=10)
    w9.eval_cryptanalytic_distinguishability(surr_allow_fol, "1G_SEAM_ALLOW_AA_FOL")
    w9.eval_9_walls(surr_noaa_para, "1G_SEAM_NO_AA_PARA", n_perm=10)
    w9.eval_cryptanalytic_distinguishability(surr_noaa_para, "1G_SEAM_NO_AA_PARA")

    # ==================================================================================
    # BUILD & VERIFY PART 2 COMPACT-LEMMA ENCODERS (200/200 EXACT RT, ZERO SAT)
    # ==================================================================================
    lab = W11CompactLemmaLab(b_zl, meta_zl, lat_by_tr)
    print(f"\nCompact lemma inventory: {lab.n_cores_total} total 100%-real-B cores across 105k Latin words (13,130 unique forms)")
    lab.verify_rt(n_msg=200)

    syn_models, syn_stats = lab.generate_corpora()
    eval_names = (
        "COMPACT_LEMMA_FULL1G_NOAA",
        "COMPACT_LEMMA_LOOKAHEAD_E",
        "COMPACT_LEMMA_SEAM_AND_POS_E",
    )
    for m in eval_names:
        print(f"  Generated {m:<30}: {syn_stats[m]}")

    # ==================================================================================
    # PART 1B: RIGHT-NEIGHBOR LOOKAHEAD / BIDIRECTIONAL SEAM AUDIT ON LAG>=3 DE > EX
    # ==================================================================================
    print("\n=== PART 1B: RIGHT-NEIGHBOR LOOKAHEAD & LEFT-NEIGHBOR AUDIT ON LAG>=3 DE > EX (BODY_ONLY, 200x NULL) ===")
    all_eval_corpora = (
        ("REAL_CURRIER_B_ZL", b_zl, meta_zl),
        ("REAL_CURRIER_B_IT", b_it, meta_it),
        ("1G_SEAM_NO_AA", surr_noaa_fol, meta_zl),
        ("COMPACT_LEMMA_FULL1G_NOAA", syn_models["COMPACT_LEMMA_FULL1G_NOAA"], meta_zl),
        ("COMPACT_LEMMA_LOOKAHEAD_E", syn_models["COMPACT_LEMMA_LOOKAHEAD_E"], meta_zl),
        ("COMPACT_LEMMA_SEAM_AND_POS_E", syn_models["COMPACT_LEMMA_SEAM_AND_POS_E"], meta_zl),
    )
    for idx_c, (cname, corp, _meta) in enumerate(all_eval_corpora):
        audit_lag3_neighbor_lookahead(corp, cname, n_perm=200, seed=SEED + 400 + idx_c)
    print(f"  [Part 1 finished at {time.time() - t0:.1f}s]")

    # ==================================================================================
    # PART 2: FULL 18-METRIC SCORECARD ON REAL B (ZL/IT) + 1G_SEAM_NO_AA + 3 W11 ENCODERS
    # ==================================================================================
    print("\n=== PART 2.1: em-seam-strict-first-glyph-wall & FWD/BWD ANATOMY ===")
    for cname, corp, _ in all_eval_corpora:
        w9.dissect_em_seam_anatomy(corp, cname, print_drivers=False)

    print("\n=== PART 2.2: PER-CORE P <-> E | M COUPLING & ENDING ENTROPY ===")
    for cname, corp, _ in all_eval_corpora:
        w9.eval_pem_coupling(corp, cname)

    print("\n=== PART 2.3: 9-WALL ENVELOPE + E->P SEAM ===")
    for cname, corp, _ in all_eval_corpora:
        w9.eval_9_walls(corp, cname, n_perm=15)

    print("\n=== PART 2.4: CRYPTANALYTIC DISTINGUISHABILITY (coreMI1/2, K3, STEP4) ===")
    for cname, corp, _ in all_eval_corpora:
        w9.eval_cryptanalytic_distinguishability(corp, cname)

    print("\n=== PART 2.5: CANONICAL (CANON_A) BODY_ONLY LAG>=3 V0 -> V4 & 4-WAY PROFILE ===")
    for cname, corp, _ in all_eval_corpora:
        pm, vm, ks = w9.build_pme_and_keep_sets(corp)
        w9.eval_canon_v0_v4_lag3(corp, pm, vm, ks, cname, n_perm=25)

    print("\n=== PART 2.6: CANONICAL (CANON_A) 6-LEVEL SPATIAL SCALE LADDER (S1..S6, BODY_ONLY) ===")
    for cname, corp, meta in all_eval_corpora:
        pm, vm, ks = w9.build_pme_and_keep_sets(corp)
        w9.print_spatial_ladder(f"{cname} CANON_A", w9.compute_spatial_scale_ladder(corp, meta, pm, vm, ks, True))

    print("\n=== PART 2.7: SPLIT PPMI-SVD (BOTH / LEFT / RIGHT, RANK 16 vs 5x CHAIN_WORDS) ===")
    for cname, corp, _ in all_eval_corpora:
        w9.eval_stress_a_split_ppmi_svd(corp, cname, n_chain=5)

    print("\n=== PART 2.8: BLIND ODD -> EVEN OOV & W7/DIRICHLET SUMMARY ===")
    for cname, corp, _ in all_eval_corpora:
        w9.eval_odd_even_w7_and_oov(corp, cname)

    print(f"\nDone in {time.time() - t0:.1f}s.")


if __name__ == "__main__":
    main()
