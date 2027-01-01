#!/usr/bin/env python3
"""
W13: Paragraph-Level L4a / L4b Surrogate Test (ZL & IT, CANON_A, ZERO M_{t-1}->M_t Table)
and 3 Reversible (200/200 RT, ZERO SAT) Decoupled Dual-Channel (M, E) + Locked Zipf-Head
15th-Century Latin Encoders on the Complete 19-Metric Currier B Scorecard.
"""

from __future__ import annotations

import collections
import importlib.util
import math
import random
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

_W12_PATH = LAB / "runs" / "neon_astrolab" / "2027-01-01_residual_anatomy_and_abbrev_latin" / "machine.py"
_w12_spec = importlib.util.spec_from_file_location("w12_mod", str(_W12_PATH))
assert _w12_spec is not None and _w12_spec.loader is not None
w12 = importlib.util.module_from_spec(_w12_spec)
_w12_spec.loader.exec_module(w12)

SEED = 20270101 + 1313
P_REG0: tuple[str, ...] = ("", "qo", "o", "l")
P_REG1: tuple[str, ...] = ("y", "d", "r", "s")


# ======================================================================================
# PART 1: PARAGRAPH-LEVEL L4a / L4b SURROGATE TEST (ZERO M_{t-1} -> M_t TABLE!)
# ======================================================================================

def generate_para_l4(
    b_by_fol: dict[str, list[list[list[str]]]],
    tables: tuple,
    aa_mult: float,
    seed: int,
) -> dict[str, list[list[list[str]]]]:
    """
    Paragraph-level matched-multiset surrogate with ZERO M_{t-1} -> M_t bigram table.
    Preserves every paragraph's exact word multiset, exact line lengths, L1
    (fineE22, bench_class) -> first_atomic_glyph likelihood ratios, exact horizontal
    LINE_ZONE (w0/early/mid/late/w_last), and frozen len<=3 split-particle pairs.
      - aa_mult == 0.0 -> L4a (PARA_L3_NOAA: avoids w_t == w_{t-1} whenever possible)
      - aa_mult == 1.0 -> unbiased natural AA draws inside each paragraph pool
      - aa_mult  > 0.0 -> word-blind scalar multiplier for exact w_t == w_{t-1}
                          matching Currier B's empirical AA = 0.92% (L4b).
    """
    w2fg, _, w2l1, _, lr_l1 = tables
    rng = random.Random(seed)
    out: dict[str, list[list[list[str]]]] = {}

    for fol in sorted(b_by_fol):
        new_ps: list[list[list[str]]] = []
        for p in b_by_fol[fol]:
            pools: dict[tuple[str, int], dict[str, list[tuple[str, ...]]]] = collections.defaultdict(
                lambda: collections.defaultdict(list)
            )
            p_bp: list[list[tuple[str, int]]] = []
            for ln in p:
                L = len(ln)
                ln_bp: list[tuple[str, int]] = []
                i = 0
                while i < L:
                    if i + 1 < L and len(ln[i]) <= 3:
                        unit: tuple[str, ...] = (ln[i], ln[i + 1])
                        pk = (w12.line_zone(i, L), 2)
                        i += 2
                    else:
                        unit = (ln[i],)
                        pk = (w12.line_zone(i, L), 1)
                        i += 1
                    pools[pk][w2fg[unit[0]]].append(unit)
                    ln_bp.append(pk)
                p_bp.append(ln_bp)

            act: dict[tuple[str, int], list[str]] = {}
            for pk, bkts in pools.items():
                for lst in bkts.values():
                    rng.shuffle(lst)
                act[pk] = [fg for fg, lst in bkts.items() if lst]

            new_p: list[list[str]] = []
            for ln_bp in p_bp:
                row: list[str] = []
                st_prev = "START"
                prev_w = ""
                for pk in ln_bp:
                    bkts = pools[pk]
                    af = act[pk]
                    lr_st = lr_l1.get(st_prev, lr_l1["START"])
                    cand_fgs: list[str] = []
                    cand_w: list[float] = []
                    for fg in af:
                        lst = bkts[fg]
                        if not lst:
                            continue
                        if prev_w:
                            n_same = sum(1 for u in lst if u[0] == prev_w)
                            n_diff = len(lst) - n_same
                            if aa_mult == 0.0:
                                if n_diff == 0:
                                    continue
                                wt = n_diff * lr_st.get(fg, 1.0)
                            else:
                                wt = (n_diff + aa_mult * n_same) * lr_st.get(fg, 1.0)
                        else:
                            wt = len(lst) * lr_st.get(fg, 1.0)
                        cand_fgs.append(fg)
                        cand_w.append(wt)

                    if not cand_fgs:
                        for fg in af:
                            lst = bkts[fg]
                            if lst:
                                cand_fgs.append(fg)
                                cand_w.append(len(lst) * lr_st.get(fg, 1.0))

                    r = rng.random() * sum(cand_w)
                    acc = 0.0
                    chosen_fg = cand_fgs[-1]
                    for fg, wt in zip(cand_fgs, cand_w):
                        acc += wt
                        if r <= acc:
                            chosen_fg = fg
                            break

                    lst = bkts[chosen_fg]
                    if prev_w and len(lst) > 1:
                        same_idx = [k for k, u in enumerate(lst) if u[0] == prev_w]
                        diff_idx = [k for k, u in enumerate(lst) if u[0] != prev_w]
                        if same_idx and diff_idx:
                            if aa_mult == 0.0:
                                pick_i = diff_idx[-1]
                            else:
                                p_same = (aa_mult * len(same_idx)) / (len(diff_idx) + aa_mult * len(same_idx))
                                pick_i = same_idx[-1] if rng.random() < p_same else diff_idx[-1]
                            lst[pick_i], lst[-1] = lst[-1], lst[pick_i]

                    unit = lst.pop()
                    if not lst:
                        af.remove(chosen_fg)
                    row.extend(unit)
                    prev_w = unit[-1]
                    st_prev = w2l1[prev_w]
                new_p.append(row)

            orig_pc = collections.Counter(w for ln in p for w in ln)
            new_pc = collections.Counter(w for ln in new_p for w in ln)
            assert orig_pc == new_pc, f"Paragraph multiset mismatch on {fol}"
            new_ps.append(new_p)
        out[fol] = new_ps
    return out


def calibrate_l4b_aa_mult(
    b_by_fol: dict[str, list[list[list[str]]]],
    tables: tuple,
    target_aa: float,
    seed: int,
) -> tuple[float, float]:
    """
    Finds the word-blind scalar aa_mult matching target_aa cleanly, and reports
    the unbiased aa_mult=1.0 natural AA rate alongside it.
    """
    c_unb = generate_para_l4(b_by_fol, tables, 1.0, seed)
    aa_unb, _ = w12.aa_aba_rates(c_unb)
    best_m = 1.0
    best_err = abs(aa_unb - target_aa)
    for m in (0.9, 1.0, 1.15, 1.25, 1.35, 1.5, 1.65):
        c = generate_para_l4(b_by_fol, tables, m, seed + int(m * 100))
        aa_v, _ = w12.aa_aba_rates(c)
        err = abs(aa_v - target_aa)
        if err < best_err:
            best_err = err
            best_m = m
    return best_m, aa_unb


def print_top15_residual_pairs_above_l4b(
    b_by_fol: dict[str, list[list[list[str]]]],
    tables: tuple,
    aa_mult: float,
    label: str,
    n_rep: int = 5,
    seed: int = SEED + 400,
) -> None:
    all_raw = {w for ps in b_by_fol.values() for p in ps for ln in p for w in ln}
    w2m = {w: w9.core_canon(w) for w in all_raw}

    def count_bg(corp):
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
    l4_wb_sum: collections.Counter[tuple[str, str]] = collections.Counter()
    l4_mb_sum: collections.Counter[tuple[str, str]] = collections.Counter()
    for r in range(n_rep):
        s_l4 = generate_para_l4(b_by_fol, tables, aa_mult, seed + r)
        wb_r, mb_r, _ = count_bg(s_l4)
        l4_wb_sum.update(wb_r)
        l4_mb_sum.update(mb_r)

    m_rows = []
    for pair, obs in obs_mb.items():
        exp = l4_mb_sum[pair] / n_rep
        ex = obs - exp
        if obs >= 5 and ex > 0:
            m_rows.append((ex, obs, exp, obs / max(0.2, exp), pair))
    m_rows.sort(reverse=True)

    w_rows = []
    for pair, obs in obs_wb.items():
        exp = l4_wb_sum[pair] / n_rep
        ex = obs - exp
        if obs >= 4 and ex > 0:
            w_rows.append((ex, obs, exp, obs / max(0.2, exp), pair))
    w_rows.sort(reverse=True)

    print(f"\n  [TOP-15 SURVIVING RESIDUAL PAIRS ABOVE L4b ({n_rep}x L4b mean, aa_mult={aa_mult:.2f}): {label}] (adj={tot})")
    print("    --- Top-15 (M_{t-1}, M_t) core bigrams above L4b ---")
    for rank, (ex, obs, exp, rat, (m1, m2)) in enumerate(m_rows[:15], 1):
        print(f"    {rank:2d}. ({m1:<10}, {m2:<10}) | obs={obs:4d}  L4b={exp:5.1f}  excess={ex:+6.1f}  ratio={rat:5.2f}x")
    print("    --- Top-15 (w_{t-1}, w_t) word bigrams above L4b ---")
    for rank, (ex, obs, exp, rat, (w1, w2)) in enumerate(w_rows[:15], 1):
        print(f"    {rank:2d}. ({w1:<12}, {w2:<12}) | obs={obs:4d}  L4b={exp:5.1f}  excess={ex:+6.1f}  ratio={rat:5.2f}x")


# ======================================================================================
# PART 2: 3 REVERSIBLE (200/200 RT, ZERO SAT) DECOUPLED DUAL-CHANNEL (M, E)
#         + LOCKED ZIPF-HEAD AUTHENTIC 15th-CENTURY LATIN ENCODERS
# ======================================================================================

class W13DualChannelLab:
    """
    3 reversible (200/200 RT, ZERO SAT, 0% CANON_A leak, 100%-real B cores) encoders
    over authentic bifolio-ordered 15th-century Latin (Egerton 747, Trotula, De Balneis):
      1. DUAL_CH_FIXED_HEAD_LETTER_E (200/200 RT on RAW authentic 15th-c Latin):
         Top-40 Latin function words locked 1:1 to top-40 real B words; content stems
         map to real B cores M_t while E_t carries the decoupled offset form/suffix
         disambiguation code of a distant word j = (i + N_c // 2) % N_c in the same
         paragraph via empirical E|M_t rank order + L1 seam + natural AA.
      2. DUAL_CH_TWO_WORD_PACK_ME (200/200 RT on RAW authentic 15th-c Latin + 2nd stream):
         Top-40 function words locked 1:1; Tier-1 top-550 raw content words map 1:1 to
         dedicated real B cores M_t and pack 1 independent 2nd-half-folio Latin modifier
         word (from MOD_22) into E_t via empirical E|M_t rank order; Tier-2 rare raw
         words pack onto remaining clean real B cores with offset-decoupled E_t + L1 seam.
      3. DUAL_CH_ABBREV_FIXED_HEAD_IND_E (explicitly LOSSY_ABBREV_BOUND on raw Latin,
         200/200 RT on the <=1,800-stem abbreviated + 2nd-stream input):
         Combines <=1,800 abbreviated stems + locked top-40 Zipf head + paragraph-level
         k/t regime (1-bit self-decoding visible switch on 12 locked k<->t pairs + paired
         k/t content cores) + independent 2nd-half-folio MOD_22 packed into E|M_t +
         L1 (fineE22, bench) seam + natural empirical AA ~ 0.9%.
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
        self._build_locked_head_and_kt_regime()
        self._build_authentic_latin_streams()
        self._build_enc1_codebook()
        self._build_enc2_codebook()
        self._build_enc3_codebook()

    def _fit_b_tables(self, b_by_fol: dict[str, list[list[list[str]]]]) -> None:
        w_counts: collections.Counter[str] = collections.Counter()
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
                        w_counts[w] += 1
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

        self.b_word_counts = w_counts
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

        # Keep strictly 100%-real Currier B cores with 0% CANON_A boundary leak across ALL 8x22 combos
        clean_all = w9.build_clean_canon_m_pool(b_by_fol, 2000)
        self.real_clean_pool: list[str] = [m for m in clean_all if m in m_counts]

    def _build_locked_head_and_kt_regime(self) -> None:
        # Select top-40 real Currier B words that pass CANON_A cleanly
        top_b: list[str] = []
        for w, _ in self.b_word_counts.most_common():
            pr, m, en = w9.canon_pme_split(w, "CANON_A")
            if pr + m + en == w9.unpack_bench_state(w):
                top_b.append(w)
            if len(top_b) == 40:
                break
        assert len(top_b) == 40

        lc = collections.Counter(self.all_lat_words)
        top_lat = [w for w, _ in lc.most_common(40)]
        self.lat_counts_105k = lc
        self.top40_lat: tuple[str, ...] = tuple(top_lat)
        self.top40_b: tuple[str, ...] = tuple(top_b)
        self.locked_lat2b: dict[str, str] = dict(zip(top_lat, top_b))
        self.locked_b2lat: dict[str, str] = dict(zip(top_b, top_lat))
        self.locked_set_40: set[str] = set(top_b)

        # Top-22 authentic Latin grammatical/function modifier words (for 2nd-stream packing)
        self.mod22_words: tuple[str, ...] = tuple(top_lat[:22])
        self.mod22_to_idx: dict[str, int] = {w: i for i, w in enumerate(self.mod22_words)}

        # Paragraph-level k <-> t regime map for Encoder 3:
        # Swap the 12 top-40 k-words with their real Currier B t-partners (strictly disjoint from top40_b)
        self.locked_lat2b_t: dict[str, str] = dict(self.locked_lat2b)
        self.locked_t_extra: set[str] = set()
        for lw, bw in self.locked_lat2b.items():
            if "k" in bw and "t" not in bw:
                cand_t = bw.replace("k", "t")
                if cand_t not in self.locked_set_40 and self.b_word_counts[cand_t] >= 5:
                    pr, m, en = w9.canon_pme_split(cand_t, "CANON_A")
                    if pr + m + en == w9.unpack_bench_state(cand_t):
                        self.locked_lat2b_t[lw] = cand_t
                        self.locked_t_extra.add(cand_t)
        self.locked_b2lat_t: dict[str, str] = {v: k for k, v in self.locked_lat2b_t.items()}
        assert len(self.locked_b2lat_t) == 40
        self.locked_set_all: set[str] = self.locked_set_40 | self.locked_t_extra

        # Filter content cores so EVERY (m, en) has >=1 leak-free non-locked prefix in BOTH P_REG0 and P_REG1
        safe_cores: list[str] = []
        for m in self.real_clean_pool:
            ok = True
            for en in w9.CANON_ENDS_STR:
                ok0 = any((pr + m + en) not in self.locked_set_all for pr in P_REG0)
                ok1 = any((pr + m + en) not in self.locked_set_all for pr in P_REG1)
                if not (ok0 and ok1):
                    ok = False
                    break
            if ok:
                safe_cores.append(m)
        self.safe_cores: list[str] = safe_cores

        # Build bijective k <-> t core involution among safe_cores for Encoder 3's paragraph k/t regime
        safe_set = set(safe_cores)
        self.kt_core_swap: dict[str, str] = {}
        for m in safe_cores:
            if m in self.kt_core_swap:
                continue
            if "k" in m and "t" not in m:
                mt = m.replace("k", "t")
                if mt in safe_set and mt != m and mt not in self.kt_core_swap:
                    self.kt_core_swap[m] = mt
                    self.kt_core_swap[mt] = m

    def _build_authentic_latin_streams(self) -> None:
        sec_words = {
            "BALNEO": self.lat_by_tr["balneis"] + self.lat_by_tr["trotula"],
            "HERBAL_B": self.lat_by_tr["egerton"][:42000],
            "PHARMA_COSMO": self.lat_by_tr["egerton"][25000:45000],
            "STARS": self.lat_by_tr["egerton"][42000:] + self.lat_by_tr["trotula"],
            "OTHER": self.lat_by_tr["trotula"] + self.lat_by_tr["egerton"],
        }
        # Pre-extract pure MOD_22 word streams per section (for independent 2nd-half-folio Stream 2)
        sec_mods = {
            sec: [w for w in ws if w in self.mod22_to_idx]
            for sec, ws in sec_words.items()
        }
        self.all_lat_mods = [w for w in self.all_lat_words if w in self.mod22_to_idx]

        # Abbreviated vocabulary (top 1,350 k=4 stems + k=3 fallback; keeping top-40 raw function words intact)
        k4_counts = collections.Counter(
            w12.strip_latin_root(w, k=4) for w in self.all_lat_words if w not in self.locked_lat2b
        )
        self.top_k4_set = {s for s, _ in k4_counts.most_common(1350)}

        def abbr_tok(w: str) -> str:
            if w in self.locked_lat2b:
                return w
            s4 = w12.strip_latin_root(w, k=4)
            return s4 if s4 in self.top_k4_set else ("3_" + w12.strip_latin_root(w, k=3))

        self.abbr_tok = abbr_tok
        self.abbrev_all_stream = [abbr_tok(w) for w in self.all_lat_words]

        fols_by_sec_bif = sorted(
            self.b_by_fol.keys(),
            key=lambda f: (self.meta_b[f]["section"], self.meta_b[f]["bifolio"], self.meta_b[f]["leaf"], f),
        )
        self.raw_paras_by_fol: dict[str, list[list[list[str]]]] = {}
        self.abbr_paras_by_fol: dict[str, list[list[list[str]]]] = {}
        self.mod2_paras_by_fol: dict[str, list[list[str]]] = {}
        self.para_kt_reg_by_fol: dict[str, list[int]] = {}

        sec_pos = {k: 0 for k in sec_words}
        rng_bag = random.Random(SEED + 55555)
        raw_23k: list[str] = []
        abbr_23k: list[str] = []

        for fol in fols_by_sec_bif:
            sec = self.meta_b[fol]["section"]
            ws = sec_words[sec]
            nw = len(ws)
            ms = sec_mods[sec]
            nm = len(ms)
            f_raw_ps = []
            f_abbr_ps = []
            f_mod2_ps = []
            f_regs = []

            for pi, p in enumerate(self.b_by_fol[fol]):
                lens = [len(ln) for ln in p]
                nt = sum(lens)
                pos = sec_pos[sec]
                if pos + nt > nw:
                    pos = 0
                raw_p = list(ws[pos : pos + nt])
                sec_pos[sec] = pos + nt
                raw_23k.extend(raw_p)

                # Independent 2nd stream drawn strictly from the opposite half of the same section
                m_start = ((pos * nm) // max(1, nw) + nm // 2) % max(1, nm)
                mod2_p = [ms[(m_start + k) % nm] for k in range(nt)]

                # Paragraph-level k/t regime bit matching Currier B's empirical paragraph t/(k+t) wave
                b_ws = [w for ln in p for w in ln]
                nk = sum(1 for w in b_ws if w9.core_canon(w) == "k")
                nt_c = sum(1 for w in b_ws if w9.core_canon(w) == "t")
                reg = 1 if (nk + nt_c > 0 and (nt_c / (nk + nt_c)) >= 0.40) else 0
                f_regs.append(reg)

                # Paragraph-bag order (preserving exact authentic paragraph word multisets)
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
                f_mod2_ps.append(mod2_p)

            self.raw_paras_by_fol[fol] = f_raw_ps
            self.abbr_paras_by_fol[fol] = f_abbr_ps
            self.mod2_paras_by_fol[fol] = f_mod2_ps
            self.para_kt_reg_by_fol[fol] = f_regs

        self.raw_types_23k = len(set(raw_23k))
        self.abbr_types_23k = len(set(abbr_23k))
        self.abbr_types_105k = len(set(self.abbrev_all_stream))

    def _build_enc1_codebook(self) -> None:
        """
        Encoder 1 (DUAL_CH_FIXED_HEAD_LETTER_E):
        Maps all 13,090 non-top-40 raw Latin words onto <= 800 clean 100%-real B cores
        with <= 22 frequency-ranked forms per core, grouped by k=3 Latin morphological stem.
        """
        by_s3: dict[str, list[str]] = collections.defaultdict(list)
        for w, _ in self.lat_counts_105k.most_common():
            if w in self.locked_lat2b:
                continue
            by_s3[w12.strip_latin_root(w, k=3)].append(w)

        # Rank stems by total token frequency; split stems >22 forms into chunks of <=22;
        # merge tiny tail stems (<= 5 forms) into shared buckets up to 22 forms so total <= 800 cores.
        stem_items = sorted(
            by_s3.items(),
            key=lambda kv: (-sum(self.lat_counts_105k[w] for w in kv[1]), kv[0]),
        )
        buckets: list[list[str]] = []
        tail_words: list[str] = []
        for idx_s, (_, ws) in enumerate(stem_items):
            if idx_s < 420:
                for i in range(0, len(ws), 22):
                    buckets.append(ws[i : i + 22])
            else:
                tail_words.extend(ws)
        for i in range(0, len(tail_words), 22):
            buckets.append(tail_words[i : i + 22])

        # Re-rank buckets by total frequency so frequent Latin stems get frequent real B cores
        buckets.sort(key=lambda b: -sum(self.lat_counts_105k[w] for w in b))
        assert len(buckets) <= len(self.safe_cores), f"Enc1 needs {len(buckets)}, have {len(self.safe_cores)}"

        self.e1_n_cores = len(buckets)
        self.e1_w2md: dict[str, tuple[str, int]] = {}
        self.e1_md2w: dict[tuple[str, int], str] = {}
        for bi, b_ws in enumerate(buckets):
            m = self.safe_cores[bi]
            b_sorted = sorted(b_ws, key=lambda w: (-self.lat_counts_105k[w], w))
            for di, w in enumerate(b_sorted):
                self.e1_w2md[w] = (m, di)
                self.e1_md2w[(m, di)] = w

    def _build_enc2_codebook(self) -> None:
        """
        Encoder 2 (DUAL_CH_TWO_WORD_PACK_ME):
        - Tier 0 (top-40): locked 1:1 to LOCKED_B_40.
        - Tier 1 (next 550 raw Latin words): 1:1 dedicated clean real B core M_t;
          E_t packs 1 independent 2nd-half-folio Latin modifier from MOD_22!
        - Tier 2 (next ~6,490 raw tail words): packed 22/core onto 295 clean real B cores
          (covering 100% of 23k raw tail words directly, with offset-decoupled E_t);
          ultra-rare 105k overflow uses 1 dedicated escape core + 2nd token so 200/200 RT holds on all 105k!
        """
        non_top40 = [w for w, _ in self.lat_counts_105k.most_common() if w not in self.locked_lat2b]
        n_t1 = 550
        n_t2_cores = min(295, len(self.safe_cores) - n_t1 - 2)
        assert n_t2_cores >= 240, f"Too few safe cores for Enc2: {len(self.safe_cores)}"

        self.e2_t1_w2m: dict[str, str] = {}
        self.e2_t1_m2w: dict[str, str] = {}
        for i, w in enumerate(non_top40[:n_t1]):
            m = self.safe_cores[i]
            self.e2_t1_w2m[w] = m
            self.e2_t1_m2w[m] = w

        t2_cap = n_t2_cores * 22
        self.e2_t2_w2md: dict[str, tuple[str, int]] = {}
        self.e2_t2_md2w: dict[tuple[str, int], str] = {}
        for idx, w in enumerate(non_top40[n_t1 : n_t1 + t2_cap]):
            ci = idx // 22
            di = idx % 22
            m = self.safe_cores[n_t1 + ci]
            self.e2_t2_w2md[w] = (m, di)
            self.e2_t2_md2w[(m, di)] = w

        # Escape core for ultra-rare 105k words beyond n_t1 + t2_cap (0 occurrences in 23k)
        self.e2_esc_core = self.safe_cores[n_t1 + n_t2_cores]
        overflow = non_top40[n_t1 + t2_cap :]
        self.e2_ovf_w2pair: dict[str, tuple[int, str, int]] = {}
        self.e2_ovf_pair2w: dict[tuple[int, str, int], str] = {}
        n_c_avail = len(self.safe_cores)
        for oi, w in enumerate(overflow):
            d1 = (oi // (n_c_avail * 22)) % 22
            rem = oi % (n_c_avail * 22)
            m2 = self.safe_cores[rem // 22]
            d2 = rem % 22
            self.e2_ovf_w2pair[w] = (d1, m2, d2)
            self.e2_ovf_pair2w[(d1, m2, d2)] = w

        self.e2_n_t1 = n_t1
        self.e2_n_t2_cores = n_t2_cores

    def _build_enc3_codebook(self) -> None:
        """
        Encoder 3 (DUAL_CH_ABBREV_FIXED_HEAD_IND_E):
        Explicitly LOSSY_ABBREV_BOUND on raw Latin; 200/200 EXACT RT on the <=1,800-stem
        abbreviated + 2nd-stream MOD_22 input!
        - Top-40 Latin function words: locked 1:1 to LOCKED_B_40 (swapping 12 k<->t words in reg==1).
        - Tier 1 (top 540 abbreviated content concepts): 1:1 dedicated real clean B core M_t
          (swapping paired k<->t cores in reg==1), packing full 22-way MOD_22 into E_t!
        - Tier 2 (remaining <=1,800 abbreviated concepts): packed 7/core (slot + 7*(mod%3) < 21 <= 22)
          onto remaining clean real B cores, reversibly packing BOTH rare concept AND mod%3!
        """
        ac = collections.Counter(c for c in self.abbrev_all_stream if c not in self.locked_lat2b)
        ranked = [c for c, _ in ac.most_common()]

        # Reserve paired k/t cores first in Tier 1 so reg==1 swaps Tier 1 -> Tier 1 bijectively!
        paired_list: list[str] = []
        seen_p: set[str] = set()
        for m in self.safe_cores:
            if m in self.kt_core_swap and m not in seen_p:
                mt = self.kt_core_swap[m]
                paired_list.append(m)
                paired_list.append(mt)
                seen_p.add(m)
                seen_p.add(mt)
        unpaired_list = [m for m in self.safe_cores if m not in seen_p]
        ordered_cores = paired_list + unpaired_list

        # Ensure Tier-1 core slice is closed under kt_core_swap (even count covering all pairs cleanly)
        n_t1 = min(540, len(ordered_cores) - 260)
        if n_t1 < len(paired_list) and (n_t1 % 2 == 1):
            n_t1 -= 1

        self.e3_t1_c2m: dict[str, str] = {}
        self.e3_t1_m2c: dict[str, str] = {}
        self.e3_t1_cores: set[str] = set()
        for i, c in enumerate(ranked[:n_t1]):
            m = ordered_cores[i]
            self.e3_t1_c2m[c] = m
            self.e3_t1_m2c[m] = c
            self.e3_t1_cores.add(m)

        rem_concepts = ranked[n_t1:]
        rem_cores = ordered_cores[n_t1:]
        per_core = 7
        assert len(rem_concepts) <= len(rem_cores) * per_core, (
            f"Enc3 needs {(len(rem_concepts) + per_core - 1) // per_core} Tier-2 cores, have {len(rem_cores)}"
        )
        self.e3_t2_per_core = per_core
        self.e3_t2_c2ms: dict[str, tuple[str, int]] = {}
        self.e3_t2_ms2c: dict[tuple[str, int], str] = {}
        for idx, c in enumerate(rem_concepts):
            ci = idx // per_core
            si = idx % per_core
            m = rem_cores[ci]
            self.e3_t2_c2ms[c] = (m, si)
            self.e3_t2_ms2c[(m, si)] = c

        # Restrict kt_core_swap to cores inside Tier 1 (guaranteed closed involution!)
        self.e3_kt_swap = {
            m: mt for m, mt in self.kt_core_swap.items() if m in self.e3_t1_cores and mt in self.e3_t1_cores
        }
        self.e3_n_t1 = n_t1
        self.e3_n_t2_cores = (len(rem_concepts) + per_core - 1) // per_core

    def _choose_p_l1_seam(
        self,
        m: str,
        en: str,
        l1_prev: str,
        prev_w: str,
        rng: random.Random,
        locked_set: set[str],
        allowed_ps: tuple[str, ...] = w9.P_POOL_A,
        allow_aa: bool = True,
        alpha_seam: float = 2.0,
        temp: float = 0.72,
    ) -> str:
        pl = self.p_logp_by_me.get((m, en), self.p_logp_by_m[m])
        hd = self.m_head[m]
        scored: list[tuple[float, str]] = []
        for pr in allowed_ps:
            if (pr + m + en) in locked_set:
                continue
            fg = pr if pr != "" else hd
            sc = pl[pr] + alpha_seam * self.pmi_l1.get((l1_prev, fg), 0.0)
            scored.append((sc, pr))
        assert scored, f"No valid prefix for ({m}, {en}) in {allowed_ps}"
        if (not allow_aa) and prev_w:
            non_aa = [(sc, pr) for sc, pr in scored if (pr + m + en) != prev_w]
            if non_aa:
                scored = non_aa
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
    # MODEL 1: DUAL_CH_FIXED_HEAD_LETTER_E (200/200 RT on RAW 15th-c Latin)
    # ------------------------------------------------------------------
    def enc_model1(self, para_lines: list[list[str]], seed: int) -> list[list[str]]:
        rng = random.Random(seed)
        content_md: list[tuple[str, int]] = []
        for ln in para_lines:
            for w in ln:
                if w not in self.locked_lat2b:
                    content_md.append(self.e1_w2md[w])

        nc = len(content_md)
        shift = nc // 2
        out: list[list[str]] = []
        ci = 0
        for ln in para_lines:
            row: list[str] = []
            l1_prev = "START"
            prev_w = ""
            for w in ln:
                if w in self.locked_lat2b:
                    tok = self.locked_lat2b[w]
                else:
                    m, _ = content_md[ci]
                    _, d_off = content_md[(ci + shift) % nc]
                    en = self.e_ord_by_m[m][d_off]
                    pr = self._choose_p_l1_seam(
                        m, en, l1_prev, prev_w, rng, self.locked_set_40, allow_aa=True
                    )
                    tok = pr + m + en
                    ci += 1
                row.append(tok)
                prev_w = tok
                l1_prev = f"{w9.fine_end(tok)}|{w12.bench_class(tok)}"
            out.append(row)
        return out

    def dec_model1(self, para_lines: list[list[str]]) -> list[list[str]]:
        content_slots: list[tuple[int, int, str, int]] = []
        out: list[list[str]] = [["" for _ in ln] for ln in para_lines]
        for li, ln in enumerate(para_lines):
            for wi, tok in enumerate(ln):
                if tok in self.locked_b2lat:
                    out[li][wi] = self.locked_b2lat[tok]
                else:
                    _, m, en = w9.canon_pme_split(tok, "CANON_A")
                    rank = self.e_ord_by_m[m].index(en)
                    content_slots.append((li, wi, m, rank))
        nc = len(content_slots)
        shift = nc // 2
        for j, (li, wi, m, _) in enumerate(content_slots):
            _, _, _, d_j = content_slots[(j - shift) % nc]
            out[li][wi] = self.e1_md2w[(m, d_j)]
        return out

    # ------------------------------------------------------------------
    # MODEL 2: DUAL_CH_TWO_WORD_PACK_ME (200/200 RT on RAW Latin + 2nd Stream)
    # ------------------------------------------------------------------
    def enc_model2(
        self,
        para_lines: list[list[str]],
        stream2_mods: list[str],
        seed: int,
    ) -> list[list[str]]:
        rng = random.Random(seed)
        t2_md: list[tuple[str, int]] = []
        for ln in para_lines:
            for w in ln:
                if w in self.e2_t2_w2md:
                    t2_md.append(self.e2_t2_w2md[w])
        n_t2 = len(t2_md)
        shift2 = n_t2 // 2

        out: list[list[str]] = []
        t2_i = 0
        mod_i = 0
        n_mod = len(stream2_mods)
        for ln in para_lines:
            row: list[str] = []
            l1_prev = "START"
            prev_w = ""
            for w in ln:
                if w in self.locked_lat2b:
                    tok = self.locked_lat2b[w]
                    row.append(tok)
                    prev_w = tok
                    l1_prev = f"{w9.fine_end(tok)}|{w12.bench_class(tok)}"
                elif w in self.e2_t1_w2m:
                    m = self.e2_t1_w2m[w]
                    mod_w = stream2_mods[mod_i % n_mod]
                    mod_i += 1
                    en = self.e_ord_by_m[m][self.mod22_to_idx[mod_w]]
                    pr = self._choose_p_l1_seam(
                        m, en, l1_prev, prev_w, rng, self.locked_set_40, allow_aa=True
                    )
                    tok = pr + m + en
                    row.append(tok)
                    prev_w = tok
                    l1_prev = f"{w9.fine_end(tok)}|{w12.bench_class(tok)}"
                elif w in self.e2_t2_w2md:
                    m, _ = t2_md[t2_i]
                    _, d_off = t2_md[(t2_i + shift2) % n_t2]
                    t2_i += 1
                    en = self.e_ord_by_m[m][d_off]
                    pr = self._choose_p_l1_seam(
                        m, en, l1_prev, prev_w, rng, self.locked_set_40, allow_aa=True
                    )
                    tok = pr + m + en
                    row.append(tok)
                    prev_w = tok
                    l1_prev = f"{w9.fine_end(tok)}|{w12.bench_class(tok)}"
                else:
                    # Ultra-rare 105k escape (2-token reversible code)
                    d1, m2, d2 = self.e2_ovf_w2pair[w]
                    en1 = self.e_ord_by_m[self.e2_esc_core][d1]
                    pr1 = self._choose_p_l1_seam(
                        self.e2_esc_core, en1, l1_prev, prev_w, rng, self.locked_set_40, allow_aa=True
                    )
                    tok1 = pr1 + self.e2_esc_core + en1
                    row.append(tok1)
                    l1_prev = f"{w9.fine_end(tok1)}|{w12.bench_class(tok1)}"
                    en2 = self.e_ord_by_m[m2][d2]
                    pr2 = self._choose_p_l1_seam(
                        m2, en2, l1_prev, tok1, rng, self.locked_set_40, allow_aa=True
                    )
                    tok2 = pr2 + m2 + en2
                    row.append(tok2)
                    prev_w = tok2
                    l1_prev = f"{w9.fine_end(tok2)}|{w12.bench_class(tok2)}"
            out.append(row)
        return out

    def dec_model2(self, para_lines: list[list[str]]) -> tuple[list[list[str]], list[str]]:
        out: list[list[str]] = []
        mods_out: list[str] = []
        t2_slots: list[tuple[int, int, str, int]] = []
        for li, ln in enumerate(para_lines):
            row: list[str] = []
            i = 0
            L = len(ln)
            while i < L:
                tok = ln[i]
                if tok in self.locked_b2lat:
                    row.append(self.locked_b2lat[tok])
                    i += 1
                else:
                    _, m, en = w9.canon_pme_split(tok, "CANON_A")
                    if m == self.e2_esc_core:
                        d1 = self.e_ord_by_m[m].index(en)
                        _, m2, en2 = w9.canon_pme_split(ln[i + 1], "CANON_A")
                        d2 = self.e_ord_by_m[m2].index(en2)
                        row.append(self.e2_ovf_pair2w[(d1, m2, d2)])
                        i += 2
                    elif m in self.e2_t1_m2w:
                        row.append(self.e2_t1_m2w[m])
                        mods_out.append(self.mod22_words[self.e_ord_by_m[m].index(en)])
                        i += 1
                    else:
                        rank = self.e_ord_by_m[m].index(en)
                        t2_slots.append((li, len(row), m, rank))
                        row.append("")
                        i += 1
            out.append(row)
        n_t2 = len(t2_slots)
        shift2 = n_t2 // 2
        for j, (li, wi, m, _) in enumerate(t2_slots):
            _, _, _, d_j = t2_slots[(j - shift2) % n_t2]
            out[li][wi] = self.e2_t2_md2w[(m, d_j)]
        return out, mods_out

    # ------------------------------------------------------------------
    # MODEL 3: DUAL_CH_ABBREV_FIXED_HEAD_IND_E
    # (LOSSY_ABBREV_BOUND on raw Latin; 200/200 EXACT RT on <=1,800 stems + 2nd stream)
    # ------------------------------------------------------------------
    def enc_model3(
        self,
        abbr_para_lines: list[list[str]],
        stream2_mods: list[str],
        reg: int,
        seed: int,
    ) -> list[list[str]]:
        rng = random.Random(seed)
        lmap = self.locked_lat2b_t if reg == 1 else self.locked_lat2b
        out: list[list[str]] = []
        first_content_done = False
        mod_i = 0
        n_mod = len(stream2_mods)

        for ln in abbr_para_lines:
            row: list[str] = []
            l1_prev = "START"
            prev_w = ""
            for c in ln:
                if c in lmap:
                    tok = lmap[c]
                else:
                    mod_idx = self.mod22_to_idx[stream2_mods[mod_i % n_mod]]
                    mod_i += 1
                    if c in self.e3_t1_c2m:
                        m = self.e3_t1_c2m[c]
                        if reg == 1 and m in self.e3_kt_swap:
                            m = self.e3_kt_swap[m]
                        en = self.e_ord_by_m[m][mod_idx]
                    else:
                        m, slot = self.e3_t2_c2ms[c]
                        en_idx = slot + self.e3_t2_per_core * (mod_idx % 3)
                        en = self.e_ord_by_m[m][en_idx]

                    if not first_content_done:
                        allowed = P_REG1 if reg == 1 else P_REG0
                        first_content_done = True
                    else:
                        allowed = w9.P_POOL_A

                    pr = self._choose_p_l1_seam(
                        m, en, l1_prev, prev_w, rng, self.locked_set_all,
                        allowed_ps=allowed, allow_aa=True
                    )
                    tok = pr + m + en
                row.append(tok)
                prev_w = tok
                l1_prev = f"{w9.fine_end(tok)}|{w12.bench_class(tok)}"
            out.append(row)
        return out

    def dec_model3(self, para_lines: list[list[str]]) -> tuple[list[list[str]], list[int]]:
        # Read 1-bit visible paragraph k/t regime from the first non-locked content token's P
        reg = 0
        for ln in para_lines:
            found = False
            for tok in ln:
                if tok not in self.locked_set_all:
                    pr, _, _ = w9.canon_pme_split(tok, "CANON_A")
                    reg = 1 if pr in P_REG1 else 0
                    found = True
                    break
            if found:
                break

        b2l = self.locked_b2lat_t if reg == 1 else self.locked_b2lat
        out: list[list[str]] = []
        mods_out: list[int] = []
        for ln in para_lines:
            row: list[str] = []
            for tok in ln:
                if tok in b2l:
                    row.append(b2l[tok])
                else:
                    _, m, en = w9.canon_pme_split(tok, "CANON_A")
                    e_idx = self.e_ord_by_m[m].index(en)
                    if m in self.e3_t1_cores:
                        m_orig = self.e3_kt_swap[m] if (reg == 1 and m in self.e3_kt_swap) else m
                        row.append(self.e3_t1_m2c[m_orig])
                        mods_out.append(e_idx)
                    else:
                        slot = e_idx % self.e3_t2_per_core
                        m3 = e_idx // self.e3_t2_per_core
                        row.append(self.e3_t2_ms2c[(m, slot)])
                        mods_out.append(m3)
            out.append(row)
        return out, mods_out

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

        raw_msgs = [make_para(self.all_lat_words, (i * 53) % (len(self.all_lat_words) - n_tok - 1)) for i in range(n_msg)]
        abbr_msgs = [make_para(self.abbrev_all_stream, (i * 53) % (len(self.abbrev_all_stream) - n_tok - 1)) for i in range(n_msg)]
        mod_msgs = [
            [self.all_lat_mods[(i * 71 + k) % len(self.all_lat_mods)] for k in range(n_tok)]
            for i in range(n_msg)
        ]

        # Model 1 RT (200/200 on RAW authentic 15th-c Latin)
        ok1 = 0
        samp1: list[str] = []
        for i, p in enumerate(raw_msgs):
            ct = self.enc_model1(p, SEED + 100 + i)
            if i == 0:
                samp1 = [tok for ln in ct for tok in ln]
            for ln in ct:
                for tok in ln:
                    pr, m, en = w9.canon_pme_split(tok, "CANON_A")
                    assert pr + m + en == w9.unpack_bench_state(tok), f"CANON_A leak M1: {tok}"
            if self.dec_model1(ct) == p:
                ok1 += 1
        assert ok1 == n_msg, f"M1 RT failed: {ok1}/{n_msg}"
        print(
            f"  {'DUAL_CH_FIXED_HEAD_LETTER_E':<32}: {ok1}/{n_msg} EXACT RT | 0% CANON_A leak | "
            f"[LOSSLESS RT on RAW 15th-c Latin] | sample={samp1[:5]}"
        )

        # Model 2 RT (200/200 on RAW authentic 15th-c Latin + every packed MOD_22 2nd-stream word)
        ok2 = 0
        samp2: list[str] = []
        for i, (p, ms) in enumerate(zip(raw_msgs, mod_msgs)):
            ct = self.enc_model2(p, ms, SEED + 200 + i)
            if i == 0:
                samp2 = [tok for ln in ct for tok in ln]
            for ln in ct:
                for tok in ln:
                    pr, m, en = w9.canon_pme_split(tok, "CANON_A")
                    assert pr + m + en == w9.unpack_bench_state(tok), f"CANON_A leak M2: {tok}"
            dec_p, dec_mods = self.dec_model2(ct)
            n_t1_used = sum(1 for ln in p for w in ln if w in self.e2_t1_w2m)
            if dec_p == p and dec_mods == ms[:n_t1_used]:
                ok2 += 1
        assert ok2 == n_msg, f"M2 RT failed: {ok2}/{n_msg}"
        print(
            f"  {'DUAL_CH_TWO_WORD_PACK_ME':<32}: {ok2}/{n_msg} EXACT RT | 0% CANON_A leak | "
            f"[LOSSLESS RT on RAW 15th-c Latin + 2nd-stream MOD_22] | sample={samp2[:5]}"
        )

        # Model 3 RT (200/200 on <=1,800-stem abbreviated + 2nd-stream MOD_22, testing BOTH reg=0 & reg=1)
        ok3 = 0
        samp3: list[str] = []
        for i, (p, ms) in enumerate(zip(abbr_msgs, mod_msgs)):
            reg = i % 2
            ct = self.enc_model3(p, ms, reg, SEED + 300 + i)
            if i == 0:
                samp3 = [tok for ln in ct for tok in ln]
            for ln in ct:
                for tok in ln:
                    pr, m, en = w9.canon_pme_split(tok, "CANON_A")
                    assert pr + m + en == w9.unpack_bench_state(tok), f"CANON_A leak M3: {tok}"
            dec_p, dec_m3 = self.dec_model3(ct)
            exp_m3: list[int] = []
            mi = 0
            for ln in p:
                for c in ln:
                    if c in self.locked_lat2b:
                        continue
                    idx_m = self.mod22_to_idx[ms[mi % len(ms)]]
                    mi += 1
                    exp_m3.append(idx_m if c in self.e3_t1_c2m else (idx_m % 3))
            if dec_p == p and dec_m3 == exp_m3:
                ok3 += 1
        assert ok3 == n_msg, f"M3 RT failed: {ok3}/{n_msg}"
        print(
            f"  {'DUAL_CH_ABBREV_FIXED_HEAD_IND_E':<32}: {ok3}/{n_msg} EXACT RT | 0% CANON_A leak | "
            f"[LOSSY_ABBREV_BOUND on raw; RT on <=1,800 stems + 2nd-stream + k/t reg] | sample={samp3[:5]}"
        )

    def generate_corpora(self) -> tuple[dict[str, dict[str, list[list[list[str]]]]], dict[str, dict[str, float]]]:
        corps: dict[str, dict[str, list[list[list[str]]]]] = {
            "DUAL_CH_FIXED_HEAD_LETTER_E": {},
            "DUAL_CH_TWO_WORD_PACK_ME": {},
            "DUAL_CH_ABBREV_FIXED_HEAD_IND_E": {},
        }
        sc1, sc2, sc3 = SEED + 10000, SEED + 20000, SEED + 30000
        for fol in sorted(self.b_by_fol):
            f1, f2, f3 = [], [], []
            for pi in range(len(self.b_by_fol[fol])):
                rp = self.raw_paras_by_fol[fol][pi]
                ap = self.abbr_paras_by_fol[fol][pi]
                m2 = self.mod2_paras_by_fol[fol][pi]
                reg = self.para_kt_reg_by_fol[fol][pi]
                f1.append(self.enc_model1(rp, sc1))
                f2.append(self.enc_model2(rp, m2, sc2))
                f3.append(self.enc_model3(ap, m2, reg, sc3))
                sc1 += 1
                sc2 += 1
                sc3 += 1
            corps["DUAL_CH_FIXED_HEAD_LETTER_E"][fol] = f1
            corps["DUAL_CH_TWO_WORD_PACK_ME"][fol] = f2
            corps["DUAL_CH_ABBREV_FIXED_HEAD_IND_E"][fol] = f3

        stats: dict[str, dict[str, float]] = {}
        for nm, corp in corps.items():
            all_ws = [w for ps in corp.values() for p in ps for ln in p for w in ln]
            all_ms = {w9.core_canon(w) for w in all_ws}
            bare_pct = 100.0 * sum(1 for w in all_ws if w9.canon_pme_split(w, "CANON_A")[0] == "") / max(1, len(all_ws))
            aa_p, aba_p = w12.aa_aba_rates(corp)
            stats[nm] = {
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
    print("=== ASTROLAB LAB W13: PARAGRAPH-LEVEL L4a/L4b SURROGATES & DUAL-CHANNEL (M,E) + LOCKED ZIPF-HEAD ENCODERS ===")
    w9.run_canonical_unit_tests()

    b_zl, meta_zl = w9.load_b_paras_and_meta("zl")
    b_it, meta_it = w9.load_b_paras_and_meta("it")
    lat_by_tr = w9.load_authentic_latin_by_treatise()
    lat_all = lat_by_tr["egerton"] + lat_by_tr["trotula"] + lat_by_tr["balneis"]
    print(f"Loaded B_ZL={len(b_zl)} fols, B_IT={len(b_it)} fols, authentic 15th-c Latin={len(lat_all)} words")

    # ==================================================================================
    # PART 1: PARAGRAPH-LEVEL L4a / L4b SURROGATE TEST (ZL & IT, ZERO M->M TABLE!)
    # ==================================================================================
    print("\n=== PART 1: CUMULATIVE L3 -> L4a (PARA_L3_NOAA) -> L4b (PARA_L3_REAL_AA) -> REAL B (ZL & IT, 0 M->M TABLE) ===")
    tabs_zl = w12._fit_seam_lr_tables(b_zl)
    tabs_it = w12._fit_seam_lr_tables(b_it)

    aa_real_zl, _ = w12.aa_aba_rates(b_zl)
    aa_real_it, _ = w12.aa_aba_rates(b_it)
    am_zl, aa_unb_zl = calibrate_l4b_aa_mult(b_zl, tabs_zl, aa_real_zl, SEED + 50)
    am_it, aa_unb_it = calibrate_l4b_aa_mult(b_it, tabs_it, aa_real_it, SEED + 60)
    print(
        f"  Natural unbiased para-L4 AA (aa_mult=1.0): ZL={aa_unb_zl:.2f}% (real {aa_real_zl:.2f}%, cal aa_mult={am_zl:.2f}) | "
        f"IT={aa_unb_it:.2f}% (real {aa_real_it:.2f}%, cal aa_mult={am_it:.2f})",
        flush=True,
    )

    surr_zl = {
        "L3": w12.generate_surrogate_level(b_zl, "L3", tabs_zl, SEED + 101),
        "L4a": generate_para_l4(b_zl, tabs_zl, 0.0, SEED + 102),
        "L4b": generate_para_l4(b_zl, tabs_zl, am_zl, SEED + 103),
    }
    surr_it = {
        "L3": w12.generate_surrogate_level(b_it, "L3", tabs_it, SEED + 201),
        "L4a": generate_para_l4(b_it, tabs_it, 0.0, SEED + 202),
        "L4b": generate_para_l4(b_it, tabs_it, am_it, SEED + 203),
    }

    for rlbl, b_real, surrs in (("ZL", b_zl, surr_zl), ("IT", b_it, surr_it)):
        print(f"\n  --- Paragraph-Level Cumulative Ladder on Currier B ({rlbl}) ---", flush=True)
        res_map: dict[str, dict[str, float]] = {}
        for lv in ("L3", "L4a", "L4b"):
            res_map[lv] = w12.compute_part1a_quick_metrics(surrs[lv], f"{lv}_{rlbl}", n_perm_9w=5)
        res_map["REAL"] = w12.compute_part1a_quick_metrics(b_real, f"REAL_{rlbl}", n_perm_9w=8)

        rb = res_map["REAL"]
        print(f"\n  [SUMMARY TABLE — {rlbl} L3 -> L4a -> L4b -> REAL B (% of REAL B)]")
        print(
            "    Level   |    R3 (%B)        | TOP60_MI1_ln (%B) | core_Dir (%B)  | dH(P|M-1) (%B) | "
            "coreMI2 (%B)  | dH_w7(sm) | K3   | STEP4 | AA%"
        )
        for lv in ("L3", "L4a", "L4b", "REAL"):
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
                f"{r['dh_sm']:+6.1f}mb | {r['k3']:4.2f} | "
                f"{int(r['step4_h']):2d}/{int(r['step4_t']):<2d} | {r['aa']:4.2f}",
                flush=True,
            )

    print_top15_residual_pairs_above_l4b(b_zl, tabs_zl, am_zl, "ZL", n_rep=5, seed=SEED + 410)
    print_top15_residual_pairs_above_l4b(b_it, tabs_it, am_it, "IT", n_rep=5, seed=SEED + 420)
    print(f"  [Part 1 finished at {time.time() - t0:.1f}s]", flush=True)

    # ==================================================================================
    # PART 2: 3 REVERSIBLE DUAL-CHANNEL (M, E) + LOCKED ZIPF-HEAD LATIN ENCODERS
    # ==================================================================================
    lab = W13DualChannelLab(b_zl, meta_zl, lat_by_tr)
    print(
        f"\nPart 2 Inventories & Codebooks:\n"
        f"  Safe 100%-real B cores={len(lab.safe_cores)} | locked_40={len(lab.locked_set_40)} | "
        f"k<->t locked swaps={len(lab.locked_t_extra)} | k<->t T1 core pairs={len(lab.e3_kt_swap)//2}\n"
        f"  Raw 23k types={lab.raw_types_23k} | Abbrev 23k concepts={lab.abbr_types_23k} (105k={lab.abbr_types_105k})\n"
        f"  Enc1 cores={lab.e1_n_cores} | Enc2 T1={lab.e2_n_t1}, T2={lab.e2_n_t2_cores}+1esc | "
        f"Enc3 T1={lab.e3_n_t1}, T2={lab.e3_n_t2_cores}",
        flush=True,
    )
    lab.verify_rt(n_msg=200)
    syn_models, syn_stats = lab.generate_corpora()
    for nm in ("DUAL_CH_FIXED_HEAD_LETTER_E", "DUAL_CH_TWO_WORD_PACK_ME", "DUAL_CH_ABBREV_FIXED_HEAD_IND_E"):
        print(f"  Generated {nm:<32}: {syn_stats[nm]}", flush=True)

    syn_eval = (
        ("DUAL_CH_FIXED_HEAD_LETTER_E", syn_models["DUAL_CH_FIXED_HEAD_LETTER_E"], meta_zl),
        ("DUAL_CH_TWO_WORD_PACK_ME", syn_models["DUAL_CH_TWO_WORD_PACK_ME"], meta_zl),
        ("DUAL_CH_ABBREV_FIXED_HEAD_IND_E", syn_models["DUAL_CH_ABBREV_FIXED_HEAD_IND_E"], meta_zl),
    )
    eval_corpora = (
        ("REAL_CURRIER_B_ZL", b_zl, meta_zl),
        ("REAL_CURRIER_B_IT", b_it, meta_it),
        ("L3_SOFT_PARTICLES", surr_zl["L3"], meta_zl),
        ("L4a_PARA_L3_NOAA", surr_zl["L4a"], meta_zl),
        ("L4b_PARA_L3_REAL_AA", surr_zl["L4b"], meta_zl),
    ) + syn_eval

    print("\n=== PART 2.1: 13 SCALAR WALLS, CRYPTANALYTIC & ODD->EVEN FOR THE 3 DUAL-CHANNEL ENCODERS ===", flush=True)
    for cname, corp, _ in syn_eval:
        res_s = w12.compute_part1a_quick_metrics(corp, cname, n_perm_9w=8)
        print(
            f"    -> {cname:<32} | dH(P_t | M_{{t-1}})={res_s['dh_pm']:+5.1f}mb | "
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
        np_lag = 15 if cname.startswith("L") else 25
        w9.eval_canon_v0_v4_lag3(corp, pm, vm, ks, cname, n_perm=np_lag)
    print(f"  [Part 2.4 finished at {time.time() - t0:.1f}s]", flush=True)

    print("\n=== PART 2.5: PART 1B P(E_a==E_b) vs DIFF_PARA_SAME_FOL (200x CROSS-PARA NULL) ===", flush=True)
    for ci, (cname, corp, meta) in enumerate(
        (
            ("REAL_CURRIER_B_ZL", b_zl, meta_zl),
            ("REAL_CURRIER_B_IT", b_it, meta_it),
            ("L4b_PARA_L3_REAL_AA", surr_zl["L4b"], meta_zl),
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
        nc = 2 if cname.startswith("L") else 3
        w9.eval_stress_a_split_ppmi_svd(corp, cname, n_chain=nc)
    print(f"\nDone in {time.time() - t0:.1f}s.", flush=True)


if __name__ == "__main__":
    main()
