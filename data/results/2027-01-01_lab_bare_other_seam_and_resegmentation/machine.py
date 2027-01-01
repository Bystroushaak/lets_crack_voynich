#!/usr/bin/env python3
"""
W16: Part 1 — Forensic Sub-Class & Length Dissection of Currier B's Bare Other / Bare
Gallows Seam (`ZL` & `IT`, `CANON_A`) + Direct Soft-Space Re-Gluing Counterfactuals
(`REGLUE_A`, `REGLUE_LRS`); Part 2 — 3 Strictly Reversible (`200/200` RT, ZERO SAT,
ZERO Core Homophones, 0% `CANON_A` leak) Soft-Space Splitting & 1-Glyph Boundary
Re-Segmentation 15th-Century Latin Wheels on the Complete 19-Metric Scorecard + BG_r(L1..L6).
"""

from __future__ import annotations

import collections
import importlib.util
import math
import random
import re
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

SEED = 20270101 + 1616
LAGS = (1, 2, 3, 4, 5, 6)

TAIL_SPLIT_SET: tuple[str, ...] = ("aiin", "ain", "ar", "al", "am", "air")
TAIL_SPLIT_FS: frozenset[str] = frozenset(TAIL_SPLIT_SET)
HEAD_SPLIT_SET: tuple[str, ...] = ("ol", "or", "l", "r", "s")
HEAD_SPLIT_FS: frozenset[str] = frozenset(HEAD_SPLIT_SET)
RESERVED_PARTICLES: frozenset[str] = TAIL_SPLIT_FS | HEAD_SPLIT_FS

BRIDGE_OF_TAIL: dict[str, str] = {
    "aiin": "ar",
    "ain": "ar",
    "ar": "or",
    "al": "ol",
    "am": "s",
    "air": "or",
}

SHIFT_RIGHT_PREFS: frozenset[str] = frozenset({"y", "l", "r", "s", "o", "d"})
SHIFT_LEFT_HEADS: tuple[str, ...] = ("d", "s", "r", "l", "o")
SHIFT_LEFT_HEADS_FS: frozenset[str] = frozenset(SHIFT_LEFT_HEADS)


# ======================================================================================
# PART 1.1: FORENSIC SUB-CLASS & LENGTH DISSECTION OF BARE OTHER & BARE GALLOWS SEAM
# ======================================================================================

def bare_other_subclass(w: str) -> str:
    if not w:
        return "rest"
    c0 = w[0]
    if c0 == "a":
        return "a-fam"
    if c0 == "d":
        return "d-head"
    if c0 == "o":
        return "o-head"
    if c0 in ("l", "r", "s"):
        return "lrs-head"
    return "rest"


def bare_gallows_subclass(w: str) -> str:
    if w.startswith(("ch", "sh")):
        return "chsh+kt"
    if w.startswith("k"):
        return "k-head"
    if w.startswith("t"):
        return "t-head"
    return "rest-G"


def eval_subset_seam_and_top_pmi(
    corp: dict[str, list[list[list[str]]]],
    winfo: dict[str, tuple[str, str, str, str]],
    pred_fn,
    top_k: int = 15,
) -> dict[str, object]:
    """
    Computes BWD E|M, P=='' head|E8, FWD M|E8 (blind ODD->EVEN 1-stage CV-tuned)
    and top-K (E_{t-1}, w_t) PMI/excess pairs on within-line transitions matching pred_fn(w_t).
    """
    fol_bwd: list[tuple[str, list[tuple[str, str]]]] = []
    fol_hd: list[tuple[str, list[tuple[str, str]]]] = []
    fol_fwd: list[tuple[str, list[tuple[str, str]]]] = []

    pair_c: collections.Counter[tuple[str, str]] = collections.Counter()
    e_c: collections.Counter[str] = collections.Counter()
    w_c: collections.Counter[str] = collections.Counter()
    m_set: set[str] = set()
    n_tot = 0

    for fol in sorted(corp):
        pb: list[tuple[str, str]] = []
        ph: list[tuple[str, str]] = []
        pf: list[tuple[str, str]] = []
        for p in corp[fol]:
            for ln in p:
                for i in range(1, len(ln)):
                    wp, wc = ln[i - 1], ln[i]
                    if not pred_fn(wc):
                        continue
                    _, mc, hd, _ = winfo[wc]
                    ep = winfo[wp][3]
                    n_tot += 1
                    pb.append((mc, ep))
                    ph.append((ep, hd))
                    pf.append((ep, mc))
                    pair_c[(ep, wc)] += 1
                    e_c[ep] += 1
                    w_c[wc] += 1
                    m_set.add(mc)
        fol_bwd.append((fol, pb))
        fol_hd.append((fol, ph))
        fol_fwd.append((fol, pf))

    def safe_dh(pairs: list[tuple[str, list[tuple[str, str]]]]) -> float:
        if sum(len(xs) for _, xs in pairs) < 60:
            return float("nan")
        r = w9.eval_odd_even_gain_1stage(pairs)
        return float(r.get("dH", float("nan")))

    scored_pairs: list[tuple[float, float, int, float, str, str]] = []
    if n_tot > 0:
        for (ep, wc), cnt in pair_c.items():
            if cnt < 5:
                continue
            exp = (e_c[ep] * w_c[wc]) / n_tot
            if exp <= 1e-9 or cnt <= exp:
                continue
            pmi = math.log2(cnt / exp)
            exc = cnt - exp
            mi_c = (cnt / n_tot) * pmi * 1000.0
            scored_pairs.append((mi_c, pmi, cnt, exc, ep, wc))
    scored_pairs.sort(key=lambda x: (-x[0], -x[2]))

    return {
        "n": n_tot,
        "types": len(w_c),
        "M": len(m_set),
        "bwd_em": safe_dh(fol_bwd),
        "hd_e8": safe_dh(fol_hd),
        "fwd_me8": safe_dh(fol_fwd),
        "top_pmi": scored_pairs[:top_k],
    }


def dissect_bare_other_and_gallows(
    corp: dict[str, list[list[list[str]]]],
    label: str,
) -> None:
    print(f"\n=== PART 1.1: BARE OTHER & BARE GALLOWS SUB-CLASS SEAM DISSECTION ({label}) ===")
    w2c = w14.build_bg_map(corp, "broad")
    vocab = {w for ps in corp.values() for p in ps for ln in p for w in ln}
    winfo: dict[str, tuple[str, str, str, str]] = {}
    for w in vocab:
        pr, m, _ = w9.canon_pme_split(w, "CANON_A")
        mc = re.sub(r"e+", "e", m)
        winfo[w] = (pr, mc, w9.core_head_canon(mc), w9.seam_state_8(w))

    tot_trans = sum(max(0, len(ln) - 1) for ps in corp.values() for p in ps for ln in p)

    def is_bare_o(w: str) -> bool:
        return w2c[w] == "O" and winfo[w][0] == ""

    def is_bare_g(w: str) -> bool:
        return w2c[w] == "G" and winfo[w][0] == ""

    groups: list[tuple[str, object, bool]] = [
        ("BARE_OTHER [ALL]", is_bare_o, True),
        ("  O: len<=3 (short)", lambda w: is_bare_o(w) and len(w) <= 3, True),
        ("  O: len>=4 (full)", lambda w: is_bare_o(w) and len(w) >= 4, True),
        ("  O: len>=4 excl a-fam", lambda w: is_bare_o(w) and len(w) >= 4 and bare_other_subclass(w) != "a-fam", True),
        ("  O: a-fam (ALL)", lambda w: is_bare_o(w) and bare_other_subclass(w) == "a-fam", True),
        ("    O: a-fam len<=3", lambda w: is_bare_o(w) and bare_other_subclass(w) == "a-fam" and len(w) <= 3, False),
        ("    O: a-fam len>=4", lambda w: is_bare_o(w) and bare_other_subclass(w) == "a-fam" and len(w) >= 4, False),
        ("  O: d-head (ALL)", lambda w: is_bare_o(w) and bare_other_subclass(w) == "d-head", True),
        ("    O: d-head len<=3", lambda w: is_bare_o(w) and bare_other_subclass(w) == "d-head" and len(w) <= 3, False),
        ("    O: d-head len>=4", lambda w: is_bare_o(w) and bare_other_subclass(w) == "d-head" and len(w) >= 4, False),
        ("  O: o-head (ALL)", lambda w: is_bare_o(w) and bare_other_subclass(w) == "o-head", True),
        ("    O: o-head len<=3", lambda w: is_bare_o(w) and bare_other_subclass(w) == "o-head" and len(w) <= 3, False),
        ("    O: o-head len>=4", lambda w: is_bare_o(w) and bare_other_subclass(w) == "o-head" and len(w) >= 4, False),
        ("  O: l/r/s-head (ALL)", lambda w: is_bare_o(w) and bare_other_subclass(w) == "lrs-head", True),
        ("    O: lrs-head len<=3", lambda w: is_bare_o(w) and bare_other_subclass(w) == "lrs-head" and len(w) <= 3, False),
        ("    O: lrs-head len>=4", lambda w: is_bare_o(w) and bare_other_subclass(w) == "lrs-head" and len(w) >= 4, False),
        ("  O: rest (ALL)", lambda w: is_bare_o(w) and bare_other_subclass(w) == "rest", True),
        ("    O: rest len<=3", lambda w: is_bare_o(w) and bare_other_subclass(w) == "rest" and len(w) <= 3, False),
        ("    O: rest len>=4", lambda w: is_bare_o(w) and bare_other_subclass(w) == "rest" and len(w) >= 4, False),
        ("BARE_GALLOWS [ALL]", is_bare_g, True),
        ("  G: len<=3 (short)", lambda w: is_bare_g(w) and len(w) <= 3, True),
        ("  G: len>=4 (full)", lambda w: is_bare_g(w) and len(w) >= 4, True),
        ("  G: k-head", lambda w: is_bare_g(w) and bare_gallows_subclass(w) == "k-head", True),
        ("  G: t-head", lambda w: is_bare_g(w) and bare_gallows_subclass(w) == "t-head", True),
        ("  G: ch/sh+kt", lambda w: is_bare_g(w) and bare_gallows_subclass(w) == "chsh+kt", True),
        ("  G: rest-G", lambda w: is_bare_g(w) and bare_gallows_subclass(w) == "rest-G", False),
    ]

    def fmt(x: float) -> str:
        return "   -- " if math.isnan(x) else f"{x:+6.1f}"

    print(f"  {'Sub-class':<24} | {'n':>5} ({'%B':>4}) | {'typ':>4} {'M':>4} | {'BWD E|M':>7} | {'hd|E8':>7} | {'FWD M|E':>7}")
    print("  " + "-" * 78)
    pmi_dump: list[tuple[str, list[tuple[float, float, int, float, str, str]]]] = []
    for gname, fn, dump_pmi in groups:
        r = eval_subset_seam_and_top_pmi(corp, winfo, fn, top_k=15)
        pct = 100.0 * int(r["n"]) / max(1, tot_trans)
        print(
            f"  {gname:<24} | {int(r['n']):5d} ({pct:4.1f}) | {int(r['types']):4d} {int(r['M']):4d} | "
            f"{fmt(float(r['bwd_em'])):>7} | {fmt(float(r['hd_e8'])):>7} | {fmt(float(r['fwd_me8'])):>7}"
        )
        if dump_pmi and r["top_pmi"]:
            pmi_dump.append((gname.strip(), r["top_pmi"]))  # type: ignore[arg-type]

    print(f"\n  --- Top-15 (E_{{t-1}}, w_t) MI/PMI drivers by sub-class ({label}) ---")
    for gname, pairs in pmi_dump:
        items = [f"({ep},{wc}:{cnt}/+{exc:.0f}/pmi={pmi:.2f})" for _, pmi, cnt, exc, ep, wc in pairs]
        print(f"    [{gname}]: " + ", ".join(items[:8]))
        if len(items) > 8:
            print(f"      cont: " + ", ".join(items[8:15]))


# ======================================================================================
# PART 1.2: DIRECT RE-GLUING COUNTERFACTUALS ON REAL CURRIER B (REGLUE_A, REGLUE_LRS)
# ======================================================================================

def apply_reglue_counterfactual(
    corp: dict[str, list[list[list[str]]]],
    mode: str,
) -> tuple[dict[str, list[list[list[str]]]], dict[str, float]]:
    """
    Re-glues soft-space particles directly on real Currier B prose:
      - REGLUE_A: glue (prev_word + bare Other a-fam token) -> prev_word + w_t
      - REGLUE_LRS: REGLUE_A PLUS glue remaining len<=2 bare Other l/r/s/o tokens
        onto their right neighbor -> w_t + next_word
    """
    w2c = w14.build_bg_map(corp, "broad")
    p_cache: dict[str, str] = {}
    for ps in corp.values():
        for p in ps:
            for ln in p:
                for w in ln:
                    if w not in p_cache:
                        p_cache[w] = w9.canon_pme_split(w, "CANON_A")[0]

    def is_bare_afam(w: str) -> bool:
        return w2c.get(w) == "O" and p_cache.get(w, "") == "" and w.startswith("a")

    def is_bare_lrso_short(w: str) -> bool:
        return (
            w2c.get(w) == "O"
            and p_cache.get(w, "") == ""
            and len(w) <= 2
            and len(w) > 0
            and w[0] in ("l", "r", "s", "o")
        )

    out: dict[str, list[list[list[str]]]] = {}
    n_orig = 0
    n_a_glued = 0
    n_lrs_glued = 0
    n_new = 0
    ex_a: list[str] = []
    ex_lrs: list[str] = []

    for fol, ps in corp.items():
        new_ps: list[list[list[str]]] = []
        for p in ps:
            new_lns: list[list[str]] = []
            for ln in p:
                n_orig += len(ln)
                # Step 1: REGLUE_A (leftward glue of bare a-fam onto previous word)
                s1: list[str] = []
                for w in ln:
                    if s1 and is_bare_afam(w):
                        if len(ex_a) < 8:
                            ex_a.append(f"{s1[-1]}+{w}->{s1[-1]+w}")
                        s1[-1] = s1[-1] + w
                        n_a_glued += 1
                    else:
                        s1.append(w)
                if mode == "REGLUE_A":
                    final_ln = s1
                else:
                    # Step 2: REGLUE_LRS (rightward glue of len<=2 bare l/r/s/o onto right neighbor)
                    final_ln = []
                    i = 0
                    L = len(s1)
                    while i < L:
                        if i + 1 < L and is_bare_lrso_short(s1[i]):
                            glued = s1[i] + s1[i + 1]
                            if len(ex_lrs) < 8:
                                ex_lrs.append(f"{s1[i]}+{s1[i+1]}->{glued}")
                            final_ln.append(glued)
                            n_lrs_glued += 1
                            i += 2
                        else:
                            final_ln.append(s1[i])
                            i += 1
                n_new += len(final_ln)
                new_lns.append(final_ln)
            new_ps.append(new_lns)
        out[fol] = new_ps

    stats = {
        "n_orig": float(n_orig),
        "n_new": float(n_new),
        "a_glued": float(n_a_glued),
        "lrs_glued": float(n_lrs_glued),
        "pct_reduced": 100.0 * (n_orig - n_new) / max(1, n_orig),
        "ex_a": ", ".join(ex_a[:6]),
        "ex_lrs": ", ".join(ex_lrs[:6]),
    }
    return out, stats


# ======================================================================================
# PART 2: 3 STRICTLY REVERSIBLE (200/200 RT, ZERO SAT, ZERO HOMOPHONES)
#         SOFT-SPACE SPLITTING & 1-GLYPH BOUNDARY RE-SEGMENTATION LATIN WHEELS
# ======================================================================================

def is_canon_a_clean(tok: str) -> bool:
    if not tok:
        return False
    pr, m, en = w9.canon_pme_split(tok, "CANON_A")
    return pr + m + en == w9.unpack_bench_state(tok)


class W16ReSegLatinLab:
    """
    3 strictly reversible (200/200 EXACT RT, ZERO SAT, ZERO core homophones, 0% CANON_A leak)
    re-segmentation encoders over authentic bifolio-ordered 15th-century Latin
    (Egerton 747, Trotula, De Balneis; folded17):
      1. RE_SEG_SOFT_SPACE_ABBREV (LOSSY_ABBREV_BOUND on raw Latin; 200/200 RT on ~1,750
         abbreviated stems + 1-bit K_E=2 E|M in zero-PPMI-SVD bifolio-bag base + reversible
         soft-space splitting of a-fam tails & ol/or/l/r/s heads).
      2. RE_SEG_SHIFT_1GLYPH_RT (LOSSLESS 200/200 RT on RAW authentic 15th-c Latin prose;
         encodes into P|M|E and reversibly shifts word boundaries by 1 atomic glyph across
         spaces — leftward h|a-fam -> +h|a-fam and rightward +g|bare -> |g+bare).
      3. RE_SEG_SOFT_SPACE_2PART_BG (LOSSY_ABBREV_BOUND on raw Latin; 200/200 RT on ~1,750
         abbreviated stems + 1-bit E|M; combines reversible soft-space splitting with
         non-rigid variable-phase ch/sh <-> qok- phrase grouping + L->R body gradient).
    """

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
        self._build_clean_banks_for_soft_space()
        self._build_soft_space_abbrev_codebook()
        self._build_shift_1glyph_raw_codebook()

    def _build_clean_banks_for_soft_space(self) -> None:
        """
        Ensures no unsplit codebook word can collide with RESERVED_PARTICLES
        (TAIL_SPLIT_FS | HEAD_SPLIT_FS), guaranteeing 100% side-channel-free RT.
        """
        def safe_core(m: str) -> bool:
            if m in RESERVED_PARTICLES:
                return False
            for en in w9.CANON_ENDS_STR:
                if (m + en) in RESERVED_PARTICLES:
                    return False
                for pr in w9.P_POOL_A:
                    if (pr + m + en) in RESERVED_PARTICLES:
                        return False
            return True

        self.ss_bench_cores = [m for m in self.base.bench_cores if safe_core(m)]
        self.ss_gallows_cores = [m for m in self.base.gallows_cores if safe_core(m)]
        self.ss_other_cores = [m for m in self.base.other_cores if safe_core(m)]
        assert len(self.ss_bench_cores) >= 90
        assert len(self.ss_gallows_cores) >= 550
        assert len(self.ss_other_cores) >= 260

    def _build_soft_space_abbrev_codebook(self) -> None:
        """
        ZERO-core-homophone codebook for Enc1 (RE_SEG_SOFT_SPACE_ABBREV) and Enc3
        (RE_SEG_SOFT_SPACE_2PART_BG): maps ~1,779 abbreviated stems disjointly onto
        Bench/Gallows/Other banks with K_E=2 independent E|M and guaranteed 0 collision
        with RESERVED_PARTICLES. Prioritizes empirical B endings (including a-fam on
        Gallows/Other so tail-splitting fires at authentic Currier B frequency).
        """
        self.ss_core_stride: dict[str, int] = {}
        self.ss_e_ord: dict[str, tuple[str, ...]] = {}
        for m in self.ss_bench_cores + self.ss_gallows_cores + self.ss_other_cores:
            self.ss_e_ord[m] = self.base.e_ord_by_m[m]

        by_cls: dict[str, list[str]] = {"B": [], "G": [], "O": []}
        for st, _ in self.base.abbr_counts_105k.most_common():
            by_cls[self.base.abbr_stem_cls[st]].append(st)

        def pack_2bit(
            stems: list[str],
            cores: list[str],
            head_n: int,
            head_slots: int,
        ) -> tuple[dict[str, tuple[str, int, int]], dict[tuple[str, int], str]]:
            n_end = len(w9.CANON_ENDS_STR)
            max_slots = n_end // 2
            c_list: dict[str, list[str]] = {m: [] for m in cores}
            idx = 0
            for _ in range(head_slots):
                for ci in range(min(head_n, len(cores))):
                    if idx < len(stems):
                        c_list[cores[ci]].append(stems[idx])
                        idx += 1
            rem = cores[head_n:]
            ri = 0
            while idx < len(stems):
                m = rem[ri % len(rem)]
                assert len(c_list[m]) < max_slots, f"Soft-space 2bit overflow on {m}"
                c_list[m].append(stems[idx])
                idx += 1
                ri += 1
            s2ms: dict[str, tuple[str, int, int]] = {}
            ms2s: dict[tuple[str, int], str] = {}
            for m, slist in c_list.items():
                if not slist:
                    continue
                stride = len(slist)
                self.ss_core_stride[m] = stride
                for slot, st in enumerate(slist):
                    s2ms[st] = (m, slot, stride)
                    ms2s[(m, slot)] = st
            return s2ms, ms2s

        b_s2, b_m2 = pack_2bit(by_cls["B"], self.ss_bench_cores, 2, 4)
        g_s2, g_m2 = pack_2bit(by_cls["G"], self.ss_gallows_cores, 2, 6)
        o_s2, o_m2 = pack_2bit(by_cls["O"], self.ss_other_cores, 0, 0)

        self.ss_s2ms = {**b_s2, **g_s2, **o_s2}
        self.ss_ms2s = {**b_m2, **g_m2, **o_m2}
        assert len(self.ss_s2ms) == len(self.base.abbr_counts_105k)

    def _build_shift_1glyph_raw_codebook(self) -> None:
        """
        LOSSLESS 1:1 (M, E) codebook on all 13,130 raw authentic 15th-c Latin words
        for Enc2 (RE_SEG_SHIFT_1GLYPH_RT):
          - ZERO core homophones;
          - Base words use ONLY P in {'', 'qo'} (NEVER P in SHIFT_RIGHT_PREFS);
          - Base words are NEVER in TAIL_SPLIT_FS (so bare a-fam occurs ONLY via
            leftward 1-glyph shift from h+a-fam words such as daiin, saiin, dar, sar);
          - Leading Other slots explicitly populate h+a-fam (h in d,s,r,l,o) so leftward
            1-glyph shift fires at realistic Currier B frequency.
        """
        def safe_raw_core(m: str) -> bool:
            if m in TAIL_SPLIT_FS:
                return False
            # Ensure base bare word (P=='') never accidentally parses with P in SHIFT_RIGHT_PREFS
            for en in w9.CANON_ENDS_STR:
                w = m + en
                if w in TAIL_SPLIT_FS:
                    return False
                pr, m2, en2 = w9.canon_pme_split(w, "CANON_A")
                if pr != "" or m2 != m or en2 != en:
                    return False
            return True

        b_cores = [m for m in self.base.bench_cores if safe_raw_core(m)]
        g_cores = [m for m in self.base.gallows_cores if safe_raw_core(m)]
        o_cores = [m for m in self.base.other_cores if safe_raw_core(m)]

        # Also include clean 1-char heads d, s, r, l, o for h+a-fam Other slots
        lead_h_pairs: list[tuple[str, str]] = []
        for h in SHIFT_LEFT_HEADS:
            for en in TAIL_SPLIT_SET:
                w = h + en
                pr, m2, en2 = w9.canon_pme_split(w, "CANON_A")
                if pr == "" and m2 == h and en2 == en and w not in TAIL_SPLIT_FS:
                    lead_h_pairs.append((h, en))

        by_cls: dict[str, list[str]] = {"B": [], "G": [], "O": []}
        for w, _ in self.base.lat_counts_105k.most_common():
            by_cls[w15.lat_class_matched(w)].append(w)

        def pack_1to1(
            words: list[str],
            cores: list[str],
            head_n: int,
            head_slots: int,
            priority_pairs: list[tuple[str, str]] | None = None,
        ) -> tuple[dict[str, tuple[str, str]], dict[tuple[str, str], str]]:
            w2me: dict[str, tuple[str, str]] = {}
            me2w: dict[tuple[str, str], str] = {}
            used: set[tuple[str, str]] = set()
            idx = 0
            if priority_pairs:
                for pair in priority_pairs:
                    if idx >= len(words):
                        break
                    w = words[idx]
                    w2me[w] = pair
                    me2w[pair] = w
                    used.add(pair)
                    idx += 1
            for e_rank in range(head_slots):
                for ci in range(min(head_n, len(cores))):
                    if idx >= len(words):
                        break
                    m = cores[ci]
                    en = self.base.e_ord_by_m[m][e_rank]
                    if (m, en) in used:
                        continue
                    w = words[idx]
                    w2me[w] = (m, en)
                    me2w[(m, en)] = w
                    used.add((m, en))
                    idx += 1
            n_end = len(w9.CANON_ENDS_STR)
            for e_rank in range(n_end):
                for m in cores[head_n:]:
                    if idx >= len(words):
                        break
                    en = self.base.e_ord_by_m[m][e_rank]
                    if (m, en) in used:
                        continue
                    w = words[idx]
                    w2me[w] = (m, en)
                    me2w[(m, en)] = w
                    used.add((m, en))
                    idx += 1
            for e_rank in range(head_slots, n_end):
                for ci in range(min(head_n, len(cores))):
                    if idx >= len(words):
                        break
                    m = cores[ci]
                    en = self.base.e_ord_by_m[m][e_rank]
                    if (m, en) in used:
                        continue
                    w = words[idx]
                    w2me[w] = (m, en)
                    me2w[(m, en)] = w
                    used.add((m, en))
                    idx += 1
            assert idx == len(words), f"Raw shift bank overflow: {idx} < {len(words)}"
            return w2me, me2w

        b_w2, b_m2 = pack_1to1(by_cls["B"], b_cores, 2, 6)
        g_w2, g_m2 = pack_1to1(by_cls["G"], g_cores, 2, 12)
        o_w2, o_m2 = pack_1to1(by_cls["O"], o_cores, 0, 0, priority_pairs=lead_h_pairs)

        self.sh_w2me = {**b_w2, **g_w2, **o_w2}
        self.sh_me2w = {**b_m2, **g_m2, **o_m2}
        assert len(self.sh_w2me) == len(self.base.lat_counts_105k)
        assert len(self.sh_me2w) == len(self.base.lat_counts_105k)

    # --- Shared Soft-Space Splitting Encode / Decode (Enc1 & Enc3) ---
    def enc_soft_space_lines(
        self,
        abbr_para_lines: list[list[str]],
        bits2: list[int],
        seed: int,
        p_tail_split: float = 0.34,
        p_head_split: float = 0.24,
    ) -> list[list[str]]:
        """
        Reversible soft-space splitting encoder:
          - Encodes each (stem, bit) -> (pr, m, en) via zero-homophone codebook + L1 seam.
          - Tail-split: when en in TAIL_SPLIT_FS and pr+m+BRIDGE_OF_TAIL[en] is clean CANON_A
            and not in TAIL_SPLIT_FS, splits into [pr+m+bridge, en] (e.g. qokar | aiin).
          - Head-split: else when pr in {'o', 'l', 'r', 's'} and m+en is clean CANON_A and
            not in RESERVED_PARTICLES, splits into [h_tok, m+en] where h_tok in
            {'ol', 'or', 'l', 'r', 's'} (e.g. ol | shedy, or | kedy, s | chedy).
          - 100% side-channel-free RT guaranteed by disjointness of RESERVED_PARTICLES.
        """
        rng = random.Random(seed)
        out: list[list[str]] = []
        bi = 0
        nb = len(bits2)
        for ln in abbr_para_lines:
            row: list[str] = []
            l1_prev = "START"
            for st in ln:
                bit = bits2[bi % nb]
                bi += 1
                m, slot, stride = self.ss_s2ms[st]
                en = self.ss_e_ord[m][slot + stride * bit]
                cls = self.base.abbr_stem_cls[st]
                allow_qo = cls == "G"
                pr = self.base._choose_p_l1_seam(m, en, l1_prev, rng, allow_qo=allow_qo)
                full_tok = pr + m + en
                assert full_tok not in RESERVED_PARTICLES

                did_split = False
                if en in TAIL_SPLIT_FS and rng.random() < p_tail_split:
                    br = BRIDGE_OF_TAIL[en]
                    left_tok = pr + m + br
                    if left_tok not in TAIL_SPLIT_FS and is_canon_a_clean(left_tok):
                        row.append(left_tok)
                        row.append(en)
                        l1_prev = f"{w9.fine_end(en)}|{w12.bench_class(en)}"
                        did_split = True

                if not did_split and pr in ("o", "l", "r", "s") and rng.random() < p_head_split:
                    right_tok = m + en
                    if right_tok not in RESERVED_PARTICLES and is_canon_a_clean(right_tok):
                        if pr == "o":
                            h_tok = "ol" if cls != "G" else "or"
                        else:
                            h_tok = pr
                        row.append(h_tok)
                        row.append(right_tok)
                        l1_prev = f"{w9.fine_end(right_tok)}|{w12.bench_class(right_tok)}"
                        did_split = True

                if not did_split:
                    row.append(full_tok)
                    l1_prev = f"{w9.fine_end(full_tok)}|{w12.bench_class(full_tok)}"
            out.append(row)
        return out

    def dec_soft_space_lines(self, para_lines: list[list[str]]) -> tuple[list[list[str]], list[int]]:
        """
        Exact 2-pass side-channel-free decoder for enc_soft_space_lines:
          Pass 1: re-glue every token in TAIL_SPLIT_FS onto its left neighbor by stripping
                  exact BRIDGE_OF_TAIL[tok] and appending tok -> recovers pr+m+en.
          Pass 2: re-glue every remaining unmerged token in HEAD_SPLIT_FS onto its right
                  neighbor (discarding head particle; core+ending recovers exact stem+bit).
        """
        out: list[list[str]] = []
        bits_out: list[int] = []
        for ln in para_lines:
            # Pass 1: merge tail splits
            pass1: list[tuple[str, bool]] = []
            for tok in ln:
                if tok in TAIL_SPLIT_FS:
                    assert pass1, f"Orphan tail particle {tok}"
                    prev_tok, prev_merged = pass1.pop()
                    assert not prev_merged, f"Double tail merge on {prev_tok} + {tok}"
                    br = BRIDGE_OF_TAIL[tok]
                    assert prev_tok.endswith(br), f"Bridge mismatch {prev_tok} vs {br} for {tok}"
                    rebuilt = prev_tok[: -len(br)] + tok
                    pass1.append((rebuilt, True))
                else:
                    pass1.append((tok, False))

            # Pass 2: merge remaining unmerged head particles onto right neighbor
            words: list[str] = []
            i = 0
            n1 = len(pass1)
            while i < n1:
                tok, merged = pass1[i]
                if not merged and tok in HEAD_SPLIT_FS:
                    assert i + 1 < n1, f"Orphan head particle {tok}"
                    right_tok, _ = pass1[i + 1]
                    words.append(right_tok)
                    i += 2
                else:
                    words.append(tok)
                    i += 1

            row: list[str] = []
            for tok in words:
                _, m, en = w9.canon_pme_split(tok, "CANON_A")
                e_idx = self.ss_e_ord[m].index(en)
                stride = self.ss_core_stride[m]
                slot = e_idx % stride
                bit = e_idx // stride
                row.append(self.ss_ms2s[(m, slot)])
                bits_out.append(bit)
            out.append(row)
        return out, bits_out

    # --- Ordering helpers for Enc1 (bag) and Enc3 (non-rigid variable-phase BG) ---
    def reorder_para_bag_random(
        self,
        abbr_para_lines: list[list[str]],
        seed: int,
    ) -> list[list[str]]:
        """
        Preserves the exact paragraph multiset of abbreviated stems in uniform random
        order (W15 zero-PPMI-SVD bifolio-bag base, without rigid [B,G] checkerboard).
        """
        rng = random.Random(seed)
        bag = [st for ln in abbr_para_lines for st in ln]
        rng.shuffle(bag)
        out: list[list[str]] = []
        idx = 0
        for ln in abbr_para_lines:
            L = len(ln)
            out.append(bag[idx : idx + L])
            idx += L
        return out

    def reorder_para_variable_phase_bg(
        self,
        abbr_para_lines: list[list[str]],
        seed: int,
        p_pair_ext: float = 0.48,
    ) -> list[list[str]]:
        """
        Preserves the exact paragraph multiset of abbreviated stems while grouping tokens
        into variable-phase 2- and 4-word [B, G] / [B, G, B, G] phrases interspersed with
        natural Other & unmatched Gallows spacers (preventing rigid negative L3/L5) plus
        a mild Currier-B-matched L->R line-body gradient (more Bench on left, Gallows right).
        """
        rng = random.Random(seed)
        pool_b: list[str] = []
        pool_g: list[str] = []
        pool_o: list[str] = []
        for ln in abbr_para_lines:
            for st in ln:
                c = self.base.abbr_stem_cls[st]
                if c == "B":
                    pool_b.append(st)
                elif c == "G":
                    pool_g.append(st)
                else:
                    pool_o.append(st)
        rng.shuffle(pool_b)
        rng.shuffle(pool_g)
        rng.shuffle(pool_o)

        # Build natural phrase chunks from the paragraph pools:
        # 4-word [B,G,B,G] chains, 2-word [B,G] pairs, and 1-word G/O/B spacers
        bg_chunks: list[list[str]] = []
        sp_chunks: list[list[str]] = []
        while pool_b and pool_g:
            if len(pool_b) >= 2 and len(pool_g) >= 2 and rng.random() < p_pair_ext:
                bg_chunks.append([pool_b.pop(), pool_g.pop(), pool_b.pop(), pool_g.pop()])
            else:
                bg_chunks.append([pool_b.pop(), pool_g.pop()])
        for st in pool_b:
            sp_chunks.append([st])
        for st in pool_g:
            sp_chunks.append([st])
        for st in pool_o:
            sp_chunks.append([st])
        rng.shuffle(bg_chunks)
        rng.shuffle(sp_chunks)

        # Place chunks onto lines with mild L->R bias (BG chunks earlier in line, spacers later)
        out: list[list[str]] = []
        for ln in abbr_para_lines:
            L = len(ln)
            row: list[str] = []
            while len(row) < L:
                rem = L - len(row)
                frac = len(row) / max(1, L)
                # Prefer BG phrase chunks in left/middle of line, spacers more on right
                want_bg = bool(bg_chunks) and (
                    not sp_chunks or rng.random() < max(0.18, min(0.75, 0.58 - 0.35 * frac))
                )
                picked: list[str] | None = None
                if want_bg:
                    for ci, ch in enumerate(bg_chunks):
                        if len(ch) <= rem:
                            picked = bg_chunks.pop(ci)
                            break
                if picked is None and sp_chunks:
                    picked = sp_chunks.pop()
                if picked is None and bg_chunks:
                    # Split a remaining BG chunk cleanly across line boundary if needed
                    ch = bg_chunks.pop()
                    picked = ch[:rem]
                    if len(ch) > rem:
                        bg_chunks.append(ch[rem:])
                assert picked is not None
                row.extend(picked)
            out.append(row)
        assert not bg_chunks and not sp_chunks
        assert collections.Counter(s for ln in abbr_para_lines for s in ln) == collections.Counter(
            s for ln in out for s in ln
        )
        return out

    # --- Encoder 2: RE_SEG_SHIFT_1GLYPH_RT (LOSSLESS 200/200 RT on RAW 15th-c Latin) ---
    def enc_shift_1glyph_raw(
        self,
        raw_para_lines: list[list[str]],
        seed: int,
        p_lshift: float = 0.90,
        p_rshift: float = 0.65,
    ) -> list[list[str]]:
        """
        LOSSLESS 200/200 RT 1-glyph boundary re-segmentation on raw authentic 15th-c Latin:
          1. Base encode every raw Latin word -> (P in {'', 'qo'}, M, E) with 0 homophones.
          2. Across each within-line space (i-1, i):
             - Leftward 1-glyph shift: if w_i == h + tail (h in d,s,r,l,o; tail in TAIL_SPLIT_FS),
               move h leftward onto w_{i-1}: (w_{i-1}+h, tail) whenever CANON_A-clean.
             - Rightward 1-glyph shift: else if w_{i-1} ends in g in SHIFT_RIGHT_PREFS and
               w_i has P=='', move g rightward onto w_i: (w_{i-1}[:-1], g+w_i) whenever
               CANON_A parses g+w_i with exact P==g and w_{i-1}[:-1] is clean & not in TAIL_SPLIT_FS.
        """
        rng = random.Random(seed)
        out: list[list[str]] = []
        for ln in raw_para_lines:
            # Step 0: base encode with P in {'', 'qo'} ONLY
            toks: list[str] = []
            for w in ln:
                m, en = self.sh_w2me[w]
                cls = w15.lat_class_matched(w)
                pr = "qo" if (cls == "G" and rng.random() < 0.35 and is_canon_a_clean("qo" + m + en)) else ""
                if pr == "qo":
                    p_chk, m_chk, e_chk = w9.canon_pme_split(pr + m + en, "CANON_A")
                    if p_chk != "qo" or m_chk != m or e_chk != en:
                        pr = ""
                toks.append(pr + m + en)

            L = len(toks)
            left_shifted_src = [False] * L  # True if toks[i] became a bare tail in TAIL_SPLIT_FS
            rshifted_dst = [False] * L      # True if toks[i] already received a rightward prefix

            for i in range(1, L):
                prev = toks[i - 1]
                cur = toks[i]

                # Attempt 1: Leftward 1-glyph shift (h + tail -> prev+h | tail)
                pr_c, m_c, en_c = w9.canon_pme_split(cur, "CANON_A")
                if (
                    not left_shifted_src[i - 1]
                    and pr_c == ""
                    and len(m_c) == 1
                    and m_c in SHIFT_LEFT_HEADS_FS
                    and en_c in TAIL_SPLIT_FS
                    and rng.random() < p_lshift
                ):
                    cand_prev = prev + m_c
                    # If prev already had a rightward prefix, ensure appending m_c preserves that prefix
                    ok_prev = cand_prev not in TAIL_SPLIT_FS and is_canon_a_clean(cand_prev)
                    if ok_prev and rshifted_dst[i - 1]:
                        p_before = w9.canon_pme_split(prev, "CANON_A")[0]
                        p_after = w9.canon_pme_split(cand_prev, "CANON_A")[0]
                        ok_prev = p_before == p_after
                    if ok_prev:
                        toks[i - 1] = cand_prev
                        toks[i] = en_c
                        left_shifted_src[i] = True
                        continue

                # Attempt 2: Rightward 1-glyph shift (base+g | cur -> base | g+cur)
                if (
                    not left_shifted_src[i - 1]
                    and len(prev) >= 3
                    and pr_c == ""
                    and cur not in TAIL_SPLIT_FS
                    and rng.random() < p_rshift
                ):
                    g = prev[-1]
                    if g in SHIFT_RIGHT_PREFS:
                        base = prev[:-1]
                        cand_cur = g + cur
                        if base not in TAIL_SPLIT_FS and is_canon_a_clean(base) and is_canon_a_clean(cand_cur):
                            p_new, _, _ = w9.canon_pme_split(cand_cur, "CANON_A")
                            if p_new == g:
                                ok_base = True
                                if rshifted_dst[i - 1]:
                                    p_b0 = w9.canon_pme_split(prev, "CANON_A")[0]
                                    p_b1 = w9.canon_pme_split(base, "CANON_A")[0]
                                    ok_base = p_b0 == p_b1
                                if ok_base:
                                    toks[i - 1] = base
                                    toks[i] = cand_cur
                                    rshifted_dst[i] = True
            out.append(toks)
        return out

    def dec_shift_1glyph_raw(self, para_lines: list[list[str]]) -> list[list[str]]:
        """
        Exact 2-pass lossless decoder for enc_shift_1glyph_raw:
          Pass 1: reverse leftward shifts (every toks[i] in TAIL_SPLIT_FS pulls back
                  last glyph of toks[i-1]).
          Pass 2: reverse rightward shifts (every toks[i] with CANON_A P in SHIFT_RIGHT_PREFS
                  returns P onto end of toks[i-1]).
          Pass 3: CANON_A (M, E) -> exact raw 15th-century Latin word.
        """
        out: list[list[str]] = []
        for ln in para_lines:
            toks = list(ln)
            L = len(toks)
            # Pass 1: reverse leftward shifts
            for i in range(1, L):
                if toks[i] in TAIL_SPLIT_FS:
                    h = toks[i - 1][-1]
                    toks[i - 1] = toks[i - 1][:-1]
                    toks[i] = h + toks[i]
            # Pass 2: reverse rightward shifts
            for i in range(1, L):
                pr, _, _ = w9.canon_pme_split(toks[i], "CANON_A")
                if pr in SHIFT_RIGHT_PREFS:
                    toks[i - 1] = toks[i - 1] + pr
                    toks[i] = toks[i][len(pr) :]
            # Pass 3: decode base (M, E)
            row: list[str] = []
            for tok in toks:
                _, m, en = w9.canon_pme_split(tok, "CANON_A")
                row.append(self.sh_me2w[(m, en)])
            out.append(row)
        return out

    def verify_rt(self, n_msg: int = 200) -> None:
        print("\n=== PART 2 ROUND-TRIP VERIFICATION (200/200 SAMPLES EACH, ZERO HOMOPHONES, 0% CANON_A LEAK) ===")
        line_shape = [8, 9, 7, 8, 6]
        n_tok = sum(line_shape)

        def make_para(stream: list[str], w0: int) -> list[list[str]]:
            chunk = stream[w0 : w0 + n_tok]
            para, pos = [], 0
            for L in line_shape:
                para.append(chunk[pos : pos + L])
                pos += L
            return para

        raw_msgs = [
            make_para(self.base.all_lat_words, (i * 53) % (len(self.base.all_lat_words) - n_tok - 1))
            for i in range(n_msg)
        ]
        abbr_msgs = [
            make_para(self.base.abbrev_all_stream, (i * 53) % (len(self.base.abbrev_all_stream) - n_tok - 1))
            for i in range(n_msg)
        ]
        bits_msgs = [
            [self.base._bit1_from_lat(self.base.all_lat_words[(i * 71 + k) % len(self.base.all_lat_words)]) for k in range(n_tok)]
            for i in range(n_msg)
        ]

        # Enc1: RE_SEG_SOFT_SPACE_ABBREV
        ok1 = 0
        s1: list[str] = []
        for i, (p, bs) in enumerate(zip(abbr_msgs, bits_msgs)):
            bag_p = self.reorder_para_bag_random(p, SEED + 100 + i)
            ct = self.enc_soft_space_lines(bag_p, bs, SEED + 200 + i)
            if i == 0:
                s1 = [tok for ln in ct for tok in ln]
            for ln in ct:
                for tok in ln:
                    assert is_canon_a_clean(tok), f"CANON_A leak E1: {tok}"
            dp, db = self.dec_soft_space_lines(ct)
            if dp == bag_p and db == bs:
                ok1 += 1
        assert ok1 == n_msg
        print(
            f"  {'RE_SEG_SOFT_SPACE_ABBREV':<28}: {ok1}/{n_msg} EXACT RT | 0% CANON_A leak | "
            f"[LOSSY_ABBREV_BOUND on raw; RT on ~1,750 stems + 1-bit E] | sample={s1[:7]}"
        )

        # Enc2: RE_SEG_SHIFT_1GLYPH_RT (LOSSLESS RAW 15th-c LATIN)
        ok2 = 0
        s2: list[str] = []
        for i, p in enumerate(raw_msgs):
            ct = self.enc_shift_1glyph_raw(p, SEED + 300 + i)
            if i == 0:
                s2 = [tok for ln in ct for tok in ln]
            for ln in ct:
                for tok in ln:
                    assert is_canon_a_clean(tok), f"CANON_A leak E2: {tok}"
            if self.dec_shift_1glyph_raw(ct) == p:
                ok2 += 1
        assert ok2 == n_msg
        print(
            f"  {'RE_SEG_SHIFT_1GLYPH_RT':<28}: {ok2}/{n_msg} EXACT RT | 0% CANON_A leak | "
            f"[LOSSLESS RAW 15th-c Latin prose, 1-glyph boundary shift] | sample={s2[:7]}"
        )

        # Enc3: RE_SEG_SOFT_SPACE_2PART_BG
        ok3 = 0
        s3: list[str] = []
        for i, (p, bs) in enumerate(zip(abbr_msgs, bits_msgs)):
            bg_p = self.reorder_para_variable_phase_bg(p, SEED + 400 + i)
            ct = self.enc_soft_space_lines(bg_p, bs, SEED + 500 + i)
            if i == 0:
                s3 = [tok for ln in ct for tok in ln]
            for ln in ct:
                for tok in ln:
                    assert is_canon_a_clean(tok), f"CANON_A leak E3: {tok}"
            dp, db = self.dec_soft_space_lines(ct)
            if dp == bg_p and db == bs:
                ok3 += 1
        assert ok3 == n_msg
        print(
            f"  {'RE_SEG_SOFT_SPACE_2PART_BG':<28}: {ok3}/{n_msg} EXACT RT | 0% CANON_A leak | "
            f"[LOSSY_ABBREV_BOUND on raw; RT on var-phase BG + soft-space] | sample={s3[:7]}"
        )

    def _shrink_para_for_split_budget(
        self,
        abbr_para_lines: list[list[str]],
        keep_frac: float = 0.85,
    ) -> list[list[str]]:
        """
        Takes ~85% of tokens per line so that after ~18% reversible soft-space splitting
        each output line matches Currier B's empirical line lengths (~23k total tokens).
        """
        out: list[list[str]] = []
        for ln in abbr_para_lines:
            k = max(2, int(round(len(ln) * keep_frac))) if len(ln) >= 3 else len(ln)
            out.append(ln[:k])
        return out

    def generate_corpora(self) -> tuple[dict[str, dict[str, list[list[list[str]]]]], dict[str, dict[str, float]]]:
        corps: dict[str, dict[str, list[list[list[str]]]]] = {
            "RE_SEG_SOFT_SPACE_ABBREV": {},
            "RE_SEG_SHIFT_1GLYPH_RT": {},
            "RE_SEG_SOFT_SPACE_2PART_BG": {},
        }
        sc1, sc2, sc3 = SEED + 10000, SEED + 20000, SEED + 30000
        for fol in sorted(self.b_by_fol):
            f1, f2, f3 = [], [], []
            for pi in range(len(self.b_by_fol[fol])):
                rp = self.lat_prose_corp[fol][pi]
                ap_full = self.base.abbr_prose_by_fol[fol][pi]
                ap = self._shrink_para_for_split_budget(ap_full, keep_frac=0.90)
                b2 = self.base.bit2_by_fol[fol][pi]

                bag_ap = self.reorder_para_bag_random(ap, sc1 + 50000)
                bg_ap = self.reorder_para_variable_phase_bg(ap, sc3 + 50000)

                f1.append(self.enc_soft_space_lines(bag_ap, b2, sc1))
                f2.append(self.enc_shift_1glyph_raw(rp, sc2))
                f3.append(self.enc_soft_space_lines(bg_ap, b2, sc3))
                sc1 += 1
                sc2 += 1
                sc3 += 1
            corps["RE_SEG_SOFT_SPACE_ABBREV"][fol] = f1
            corps["RE_SEG_SHIFT_1GLYPH_RT"][fol] = f2
            corps["RE_SEG_SOFT_SPACE_2PART_BG"][fol] = f3

        stats: dict[str, dict[str, float]] = {}
        for nm, corp in corps.items():
            all_ws = [w for ps in corp.values() for p in ps for ln in p for w in ln]
            all_ms = {w9.core_canon(w) for w in all_ws}
            bare_pct = 100.0 * sum(1 for w in all_ws if w9.canon_pme_split(w, "CANON_A")[0] == "") / max(1, len(all_ws))
            afam_pct = 100.0 * sum(1 for w in all_ws if w in TAIL_SPLIT_FS) / max(1, len(all_ws))
            hpart_pct = 100.0 * sum(1 for w in all_ws if w in HEAD_SPLIT_FS) / max(1, len(all_ws))
            aa_p, aba_p = w12.aa_aba_rates(corp)
            w2bg_b = w14.build_bg_map(corp, "broad")
            cnt_b = collections.Counter(w2bg_b[w] for w in all_ws)
            tot = max(1, len(all_ws))
            stats[nm] = {
                "tokens": len(all_ws),
                "vocab_types": len(set(all_ws)),
                "M_cores": len(all_ms),
                "bare_P_pct": round(bare_pct, 1),
                "afam_pct": round(afam_pct, 1),
                "hpart_pct": round(hpart_pct, 1),
                "B/G/O": f"{100.0*cnt_b['B']/tot:.1f}/{100.0*cnt_b['G']/tot:.1f}/{100.0*cnt_b['O']/tot:.1f}",  # type: ignore[dict-item]
                "AA_pct": round(aa_p, 2),
                "ABA_pct": round(aba_p, 2),
            }
        return corps, stats


def main() -> None:
    t0 = time.time()
    print("=== ASTROLAB LAB W16: BARE OTHER/GALLOWS SEAM DISSECTION, RE-GLUING & RE-SEGMENTATION WHEELS ===")
    w9.run_canonical_unit_tests()

    b_zl, meta_zl = w9.load_b_paras_and_meta("zl")
    b_it, meta_it = w9.load_b_paras_and_meta("it")
    lat_by_tr = w9.load_authentic_latin_by_treatise()
    lat_prose = w15.build_authentic_latin_prose_corpus(b_zl, meta_zl, lat_by_tr)
    print(
        f"Loaded B_ZL={len(b_zl)} fols, B_IT={len(b_it)} fols, "
        f"authentic 15th-c Latin={sum(len(v) for v in lat_by_tr.values())} words",
        flush=True,
    )

    # ==================================================================================
    # PART 1.1: FORENSIC SUB-CLASS & LENGTH DISSECTION OF BARE OTHER & BARE GALLOWS
    # ==================================================================================
    dissect_bare_other_and_gallows(b_zl, "CURRIER B ZL")
    dissect_bare_other_and_gallows(b_it, "CURRIER B IT")
    print(f"  [Part 1.1 finished at {time.time() - t0:.1f}s]", flush=True)

    # ==================================================================================
    # PART 1.2: RE-GLUING COUNTERFACTUALS ON REAL CURRIER B (ZL & IT)
    # ==================================================================================
    print("\n=== PART 1.2: DIRECT RE-GLUING COUNTERFACTUALS ON REAL CURRIER B (ZL & IT) ===", flush=True)
    reglue_a_zl, st_az = apply_reglue_counterfactual(b_zl, "REGLUE_A")
    reglue_lrs_zl, st_lz = apply_reglue_counterfactual(b_zl, "REGLUE_LRS")
    reglue_a_it, st_ai = apply_reglue_counterfactual(b_it, "REGLUE_A")
    reglue_lrs_it, st_li = apply_reglue_counterfactual(b_it, "REGLUE_LRS")
    for nm, st in (
        ("REGLUE_A_ZL", st_az),
        ("REGLUE_LRS_ZL", st_lz),
        ("REGLUE_A_IT", st_ai),
        ("REGLUE_LRS_IT", st_li),
    ):
        print(
            f"  {nm:<15}: {int(st['n_orig'])} -> {int(st['n_new'])} toks (-{st['pct_reduced']:.1f}%) | "
            f"a_glued={int(st['a_glued'])}, lrs_glued={int(st['lrs_glued'])} | "
            f"ex_a=[{st['ex_a']}]" + (f" ex_lrs=[{st['ex_lrs']}]" if st["lrs_glued"] else ""),
            flush=True,
        )

    # ==================================================================================
    # PART 2: 3 REVERSIBLE (200/200 RT, ZERO SAT) RE-SEGMENTATION 15th-c LATIN WHEELS
    # ==================================================================================
    lab = W16ReSegLatinLab(b_zl, meta_zl, lat_by_tr, lat_prose)
    print(
        f"\nPart 2 Re-Segmentation Banks (0 homophones, 0 collision with {sorted(RESERVED_PARTICLES)}):\n"
        f"  Soft-space clean banks: Bench={len(lab.ss_bench_cores)}, "
        f"Gallows={len(lab.ss_gallows_cores)}, Other={len(lab.ss_other_cores)} | "
        f"Abbrev stems={len(lab.ss_s2ms)} | Raw 1-glyph shift words={len(lab.sh_w2me)}",
        flush=True,
    )
    lab.verify_rt(n_msg=200)
    syn_models, syn_stats = lab.generate_corpora()
    for nm in ("RE_SEG_SOFT_SPACE_ABBREV", "RE_SEG_SHIFT_1GLYPH_RT", "RE_SEG_SOFT_SPACE_2PART_BG"):
        print(f"  Generated {nm:<28}: {syn_stats[nm]}", flush=True)

    eval_corpora = (
        ("REAL_CURRIER_B_ZL", b_zl, meta_zl),
        ("REAL_CURRIER_B_IT", b_it, meta_it),
        ("REGLUE_A_ZL", reglue_a_zl, meta_zl),
        ("REGLUE_LRS_ZL", reglue_lrs_zl, meta_zl),
        ("REGLUE_A_IT", reglue_a_it, meta_it),
        ("REGLUE_LRS_IT", reglue_lrs_it, meta_it),
        ("RE_SEG_SOFT_SPACE_ABBREV", syn_models["RE_SEG_SOFT_SPACE_ABBREV"], meta_zl),
        ("RE_SEG_SHIFT_1GLYPH_RT", syn_models["RE_SEG_SHIFT_1GLYPH_RT"], meta_zl),
        ("RE_SEG_SOFT_SPACE_2PART_BG", syn_models["RE_SEG_SOFT_SPACE_2PART_BG"], meta_zl),
    )

    print("\n=== SCORECARD 1: 13 SCALAR WALLS, CRYPTANALYTIC & RAW/CENTERED BG_r(L1..L6) ===", flush=True)
    for cname, corp, _ in eval_corpora:
        res_s = w12.compute_part1a_quick_metrics(corp, cname, n_perm_9w=3)
        for mode in ("strict", "broad"):
            w2c = w14.build_bg_map(corp, mode)
            bg = w15.eval_lag16_with_shuffle_null(corp, w2c, body_only=True, compressed_bg=False, n_rep=60, seed=SEED + 800)
            raw_s = ",".join(f"{bg[k]['r_raw']:+.3f}" for k in LAGS)
            cen_s = ",".join(f"{bg[k]['net_cen']:+.3f}" for k in LAGS)
            print(f"    -> {cname:<26} [{mode.upper():6s}] BG_raw(1..6)={raw_s} | BG_netCen(1..6)={cen_s}")
        grad_b = w15.positional_bg_gradient(corp, w14.build_bg_map(corp, "broad"))
        grad_s = "/".join(f"{x:.1f}%" for x in grad_b)
        print(
            f"    -> {cname:<26} | dH(P|M-1)={res_s['dh_pm']:+5.1f}mb | AA={res_s['aa']:.2f}% ABA={res_s['aba']:.2f}% | "
            f"P(B|BG) L->R={grad_s}",
            flush=True,
        )
    print(f"  [Scorecard 1 finished at {time.time() - t0:.1f}s]", flush=True)

    print("\n=== SCORECARD 2: em-seam-strict-first-glyph-wall & FWD/BWD ANATOMY ===", flush=True)
    for cname, corp, _ in eval_corpora:
        w9.dissect_em_seam_anatomy(corp, cname, print_drivers=False)
    print(f"  [Scorecard 2 finished at {time.time() - t0:.1f}s]", flush=True)

    print("\n=== SCORECARD 3: PER-CORE P <-> E | M COUPLING & ENDING ENTROPY ===", flush=True)
    for cname, corp, _ in eval_corpora:
        w9.eval_pem_coupling(corp, cname)

    print("\n=== SCORECARD 4: CANONICAL (CANON_A) BODY_ONLY LAG>=3 V0 -> V4 & 4-WAY PROFILE ===", flush=True)
    pme_cache: dict[str, tuple] = {}
    for cname, corp, _ in eval_corpora:
        pm, vm, ks = w9.build_pme_and_keep_sets(corp)
        pme_cache[cname] = (pm, vm, ks)
        w9.eval_canon_v0_v4_lag3(corp, pm, vm, ks, cname, n_perm=20)
    print(f"  [Scorecard 4 finished at {time.time() - t0:.1f}s]", flush=True)

    print("\n=== SCORECARD 5: PART 1B P(E_a==E_b) vs DIFF_PARA_SAME_FOL (CROSS-PARA NULL) ===", flush=True)
    for ci, (cname, corp, meta) in enumerate(eval_corpora):
        n_p = 100 if cname.startswith("REGLUE_") else 200
        w12.dissect_v4_keep_lag3_active_avoidance(corp, meta, cname, n_perm=n_p, seed=SEED + 900 + ci)
    print(f"  [Scorecard 5 finished at {time.time() - t0:.1f}s]", flush=True)

    print("\n=== SCORECARD 6: CANONICAL (CANON_A) 6-LEVEL SPATIAL SCALE LADDER (S1..S6, BODY_ONLY) ===", flush=True)
    for cname, corp, meta in eval_corpora:
        pm, vm, ks = pme_cache[cname]
        w9.print_spatial_ladder(f"{cname} CANON_A", w9.compute_spatial_scale_ladder(corp, meta, pm, vm, ks, True))
    print(f"  [Scorecard 6 finished at {time.time() - t0:.1f}s]", flush=True)

    print("\n=== SCORECARD 7: SPLIT PPMI-SVD (BOTH / LEFT / RIGHT, RANK 16 vs CHAIN_WORDS) ===", flush=True)
    for cname, corp, _ in eval_corpora:
        w9.eval_stress_a_split_ppmi_svd(corp, cname, n_chain=2)
    print(f"\nDone in {time.time() - t0:.1f}s.", flush=True)


if __name__ == "__main__":
    main()
