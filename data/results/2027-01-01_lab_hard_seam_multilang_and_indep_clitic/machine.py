#!/usr/bin/env python3
"""
W17:
  - Part 1A: Dissection of the remaining 50% hard seam inside REGLUE_LRS(Currier B)
    (ZL & IT) via 2x2 length matrix (SS/SL/LS/LL + LL without short-family residues),
    plus in-vocab & P-M-E morphological validity test (100x line-paired nulls) and
    clean-anchor audit on f66r & f85r1.
  - Part 1B: Multilingual historical cleartext benchmark across all major locally
    available period corpora (35 corpora / 28 languages) aligned to Currier B length
    and paragraph structure vs Currier B (ZL/IT) and REGLUE_LRS(B) (ZL/IT).
  - Part 2: 3 strictly reversible (200/200 RT, ZERO SAT, ZERO Core Homophones,
    0% CANON_A leak) independent-clitic wheels evaluated on the complete 19-metric
    scorecard + BG_r(L1..L6):
      1. INDEP_CLITIC_ABBREV_RT (LOSSY_ABBREV_BOUND on raw Latin; ~1,750 stems + 1-bit E|M
         calibrated to H(E)~4.0b, I(M;E)~1500mb + E-only deterministic clitic + calibrated BG)
      2. INDEP_CLITIC_COMPOUND_LATIN_RT (100% LOSSLESS raw 15th-c Latin via productive
         stem+ending P+M+E + E-only deterministic clitic + calibrated BG)
      3. INDEP_CLITIC_BEST_NONLATIN_RT (100% LOSSLESS raw closest non-Latin historical
         corpus from Part 1B via productive P+M+E + E-only deterministic clitic + calibrated BG)
"""

from __future__ import annotations

import collections
import importlib.util
import math
import random
import re
import statistics
import sys
import time
import unicodedata
import zlib
from pathlib import Path

import numpy as np

LAB = Path(__file__).resolve().parents[3]
if str(LAB) not in sys.path:
    sys.path.insert(0, str(LAB))

W9_DIR = LAB / "runs" / "neon_astrolab" / "2027-01-01_em_seam_anatomy_and_chain_pme"
if str(W9_DIR) not in sys.path:
    sys.path.insert(0, str(W9_DIR))

import harness
import probes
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

SEED = 20270101 + 1717
LAGS = (1, 2, 3, 4, 5, 6)
PERIOD_DIR = Path("~/public/tmp/voynich/data/period").expanduser()

SHORT_FAM_RESIDUES: frozenset[str] = frozenset({
    "daiin", "dain", "aiin", "ain", "air", "am",
    "ol", "al", "ar", "or", "qol", "chol", "shol",
    "dar", "dal", "dor", "dol", "sal", "sar", "sol", "sor",
    "o", "l", "r", "s", "y",
})

CLITIC_SET: frozenset[str] = frozenset({
    "aiin", "ain", "ar", "al", "am", "air", "ol", "or", "l", "r", "s",
})

# Pure E_{t-1}-determined clitic map (depends ONLY on fine_end of previous word, NEVER on M_{t-1})
CLITIC_BY_FE: dict[str, str] = {
    "r": "aiin",
    "ar": "aiin",
    "or": "ar",
    "ir": "ar",
    "m": "al",
    "am": "al",
    "s": "ain",
    "n": "ol",
    "in": "ol",
    "iin": "ol",
    "ain": "ol",
    "l": "or",
    "ol": "or",
    "al": "r",
    "y": "l",
    "ey": "l",
    "dy": "s",
    "edy": "s",
    "eedy": "s",
}

LATIN_SUFFIXES: tuple[str, ...] = (
    "orum", "arum", "ibus", "atur", "entur", "antur", "itur", "eret", "ebat",
    "ione", "onis", "ibus", "atis", "etis", "itis", "emus", "imus", "amus",
    "um", "us", "is", "em", "am", "ae", "as", "os", "es", "it", "at", "et",
    "nt", "re", "te", "ur", "er", "en", "a", "e", "i", "o", "u",
)


def is_canon_a_clean(tok: str) -> bool:
    if not tok:
        return False
    pr, m, en = w9.canon_pme_split(tok, "CANON_A")
    return pr + m + en == w9.unpack_bench_state(tok)


def is_short_fam_word(w: str) -> bool:
    if w in SHORT_FAM_RESIDUES:
        return True
    if w.startswith(("a", "ol", "al", "ar", "or")) and len(w) <= 5:
        return True
    return False


# ======================================================================================
# PART 1A: HARD-SEAM 2x2 LENGTH-MATRIX DISSECTION INSIDE REGLUE_LRS + IN-VOCAB & ANCHORS
# ======================================================================================

def dissect_reglue_lrs_2x2(
    reglued_corp: dict[str, list[list[list[str]]]],
    label: str,
) -> dict[str, dict[str, object]]:
    """
    Splits adjacent within-line pairs (w_{t-1}, w_t) inside REGLUE_LRS(B) into the 2x2
    length matrix SS/SL/LS/LL (+ LL without daiin/aiin/ol/al/ar/or family residues) and
    measures pair share, BWD E|M, P=='' head|E8, dH(P|E8), M|P,E8-P, and top-10 PMI drivers.
    """
    print(f"\n=== PART 1A.1: 2x2 LENGTH-MATRIX HARD-SEAM DISSECTION INSIDE {label} ===")
    vocab = {w for ps in reglued_corp.values() for p in ps for ln in p for w in ln}
    winfo: dict[str, tuple[str, str, str, str]] = {}
    for w in vocab:
        pr, m, _ = w9.canon_pme_split(w, "CANON_A")
        mc = re.sub(r"e+", "e", m)
        winfo[w] = (pr, mc, w9.core_head_canon(mc), w9.seam_state_8(w))

    tot_pairs = sum(max(0, len(ln) - 1) for ps in reglued_corp.values() for p in ps for ln in p)

    cells: list[tuple[str, object]] = [
        ("ALL_PAIRS", lambda a, b: True),
        ("SS (<=3, <=3)", lambda a, b: len(a) <= 3 and len(b) <= 3),
        ("SL (<=3, >=4)", lambda a, b: len(a) <= 3 and len(b) >= 4),
        ("LS (>=4, <=3)", lambda a, b: len(a) >= 4 and len(b) <= 3),
        ("LL (>=4, >=4)", lambda a, b: len(a) >= 4 and len(b) >= 4),
        ("LL_NO_FAM (w_t excl)", lambda a, b: len(a) >= 4 and len(b) >= 4 and not is_short_fam_word(b)),
        ("LL_NO_FAM (both excl)", lambda a, b: len(a) >= 4 and len(b) >= 4 and not is_short_fam_word(a) and not is_short_fam_word(b)),
    ]

    def safe_1stage(fol_pairs: list[tuple[str, list[tuple[str, str]]]]) -> float:
        if sum(len(xs) for _, xs in fol_pairs) < 60:
            return float("nan")
        return float(w9.eval_odd_even_gain_1stage(fol_pairs).get("dH", float("nan")))

    def safe_2stage(fol_triples: list[tuple[str, list[tuple[str, str, str]]]]) -> float:
        if sum(len(xs) for _, xs in fol_triples) < 60:
            return float("nan")
        return float(w9.eval_odd_even_gain_2stage(fol_triples).get("dH_x_given_z", float("nan")))

    def fmt(x: float) -> str:
        return "   -- " if math.isnan(x) else f"{x:+6.1f}"

    print(
        f"  {'Cell':<22} | {'n':>5} ({'%':>4}) | {'BWD E|M':>7} | {'P==\"\"hd|E8':>10} | "
        f"{'dH(P|E8)':>8} | {'M|P,E8-P':>8}"
    )
    print("  " + "-" * 78)

    out_summary: dict[str, dict[str, object]] = {}
    drivers_dump: list[tuple[str, list[tuple[float, float, int, float, str, str]]]] = []

    for cname, pred in cells:
        fol_bwd: list[tuple[str, list[tuple[str, str]]]] = []
        fol_hd: list[tuple[str, list[tuple[str, str]]]] = []
        fol_pe: list[tuple[str, list[tuple[str, str]]]] = []
        fol_mpe: list[tuple[str, list[tuple[str, str, str]]]] = []

        pair_c: collections.Counter[tuple[str, str]] = collections.Counter()
        e_c: collections.Counter[str] = collections.Counter()
        w_c: collections.Counter[str] = collections.Counter()
        n_cell = 0

        for fol in sorted(reglued_corp):
            pb, ph, pp, pmpe = [], [], [], []
            for p in reglued_corp[fol]:
                for ln in p:
                    for i in range(1, len(ln)):
                        wp, wc = ln[i - 1], ln[i]
                        if not pred(wp, wc):
                            continue
                        pr_c, mc, hd, _ = winfo[wc]
                        ep = winfo[wp][3]
                        n_cell += 1
                        pb.append((mc, ep))
                        if pr_c == "":
                            ph.append((ep, hd))
                        pp.append((ep, pr_c))
                        pmpe.append((pr_c, ep, mc))
                        pair_c[(ep, wc)] += 1
                        e_c[ep] += 1
                        w_c[wc] += 1
            fol_bwd.append((fol, pb))
            fol_hd.append((fol, ph))
            fol_pe.append((fol, pp))
            fol_mpe.append((fol, pmpe))

        bwd = safe_1stage(fol_bwd)
        hd = safe_1stage(fol_hd)
        dpe = safe_1stage(fol_pe)
        mpe = safe_2stage(fol_mpe)
        pct = 100.0 * n_cell / max(1, tot_pairs)
        print(
            f"  {cname:<22} | {n_cell:5d} ({pct:4.1f}) | {fmt(bwd):>7} | {fmt(hd):>10} | "
            f"{fmt(dpe):>8} | {fmt(mpe):>8}"
        )

        scored: list[tuple[float, float, int, float, str, str]] = []
        if n_cell > 0:
            for (ep, wc), cnt in pair_c.items():
                if cnt < 4:
                    continue
                exp = (e_c[ep] * w_c[wc]) / n_cell
                if exp <= 1e-9 or cnt <= exp:
                    continue
                pmi = math.log2(cnt / exp)
                exc = cnt - exp
                mi_c = (cnt / n_cell) * pmi * 1000.0
                scored.append((mi_c, pmi, cnt, exc, ep, wc))
        scored.sort(key=lambda x: (-x[0], -x[2]))
        drivers_dump.append((cname, scored[:10]))
        out_summary[cname] = {
            "n": n_cell,
            "pct": pct,
            "bwd": bwd,
            "hd": hd,
            "dpe": dpe,
            "mpe": mpe,
            "top10": scored[:10],
        }

    print(f"\n  --- Top-10 (E_{{t-1}}, w_t) MI/PMI drivers by length cell ({label}) ---")
    for cname, pairs in drivers_dump:
        items = [f"({ep},{wc}:{cnt}/+{exc:.0f}/pmi={pmi:.2f})" for _, pmi, cnt, exc, ep, wc in pairs]
        print(f"    [{cname}]: " + ", ".join(items[:5]))
        if len(items) > 5:
            print(f"      cont: " + ", ".join(items[5:10]))
    return out_summary


def collect_reglue_events(
    corp: dict[str, list[list[list[str]]]],
    w2c: dict[str, str],
    p_cache: dict[str, str],
) -> tuple[list[tuple[str, str, str]], list[tuple[str, str, str]]]:
    """
    Returns (events_a, events_lrs) where each event is (left_tok, right_tok, glued_tok).
    """
    def is_bare_afam(w: str) -> bool:
        return w2c.get(w) == "O" and p_cache.get(w, "") == "" and w.startswith("a")

    def is_bare_lrso_short(w: str) -> bool:
        return (
            w2c.get(w) == "O"
            and p_cache.get(w, "") == ""
            and 0 < len(w) <= 2
            and w[0] in ("l", "r", "s", "o")
        )

    ev_a: list[tuple[str, str, str]] = []
    ev_lrs: list[tuple[str, str, str]] = []
    for ps in corp.values():
        for p in ps:
            for ln in p:
                s1: list[str] = []
                for w in ln:
                    if s1 and is_bare_afam(w):
                        prev = s1[-1]
                        gl = prev + w
                        ev_a.append((prev, w, gl))
                        s1[-1] = gl
                    else:
                        s1.append(w)
                i = 0
                L = len(s1)
                while i < L:
                    if i + 1 < L and is_bare_lrso_short(s1[i]):
                        gl = s1[i] + s1[i + 1]
                        ev_lrs.append((s1[i], s1[i + 1], gl))
                        i += 2
                    else:
                        i += 1
    return ev_a, ev_lrs


def test_reglue_invocab_and_morphology(
    corp: dict[str, list[list[list[str]]]],
    label: str,
    n_null: int = 100,
    seed: int = SEED,
) -> dict[str, float]:
    print(f"\n=== PART 1A.2: IN-VOCAB & P-M-E MORPHOLOGICAL VALIDITY OF REGLUE_LRS ({label}) ===")
    w2c = w14.build_bg_map(corp, "broad")
    orig_wc: collections.Counter[str] = collections.Counter(
        w for ps in corp.values() for p in ps for ln in p for w in ln
    )
    orig_vocab = set(orig_wc.keys())
    p_cache: dict[str, str] = {}
    orig_m_vocab: set[str] = set()
    for w in orig_vocab:
        pr, m, _ = w9.canon_pme_split(w, "CANON_A")
        p_cache[w] = pr
        orig_m_vocab.add(re.sub(r"e+", "e", m))

    ev_a, ev_lrs = collect_reglue_events(corp, w2c, p_cache)
    ev_all = ev_a + ev_lrs

    ends_fs = frozenset(w9.CANON_ENDS_STR)
    pref_fs = frozenset(w9.P_POOL_A)

    def analyze_events(evs: list[tuple[str, str, str]], tag: str) -> dict[str, float]:
        n = len(evs)
        glued_list = [g for _, _, g in evs]
        uniq = set(glued_list)
        in_tok = sum(1 for g in glued_list if g in orig_vocab)
        in_typ = sum(1 for g in uniq if g in orig_vocab)
        clean_cnt = 0
        m_valid = 0
        pme_full = 0
        dbl_end = 0
        for a, b, g in evs:
            cl = is_canon_a_clean(g)
            pr, m, en = w9.canon_pme_split(g, "CANON_A")
            mc = re.sub(r"e+", "e", m)
            if cl:
                clean_cnt += 1
            if mc in orig_m_vocab:
                m_valid += 1
            if cl and pr in pref_fs and mc in orig_m_vocab and en in ends_fs:
                pme_full += 1
            if a.endswith(("y", "n", "m", "dy")):
                dbl_end += 1
        in_c = collections.Counter(g for g in glued_list if g in orig_vocab).most_common(8)
        oov_c = collections.Counter(g for g in glued_list if g not in orig_vocab).most_common(8)
        print(
            f"  {tag:<14}: n={n:4d} (types={len(uniq):4d}) | in_B_tok={100*in_tok/max(1,n):5.1f}% "
            f"in_B_typ={100*in_typ/max(1,len(uniq)):5.1f}% | CANON_A_clean={100*clean_cnt/max(1,n):5.1f}% "
            f"M_in_B={100*m_valid/max(1,n):5.1f}% PME_full={100*pme_full/max(1,n):5.1f}% "
            f"prev_end_ynmdy={100*dbl_end/max(1,n):4.1f}%"
        )
        print(f"    top in_B : {[(w, c, orig_wc[w]) for w, c in in_c[:6]]}")
        print(f"    top OOV  : {oov_c[:6]}")
        return {
            "n": float(n),
            "in_tok_pct": 100.0 * in_tok / max(1, n),
            "in_typ_pct": 100.0 * in_typ / max(1, len(uniq)),
            "clean_pct": 100.0 * clean_cnt / max(1, n),
            "m_valid_pct": 100.0 * m_valid / max(1, n),
            "pme_full_pct": 100.0 * pme_full / max(1, n),
        }

    st_a = analyze_events(ev_a, "REGLUE_A")
    st_l = analyze_events(ev_lrs, "REGLUE_LRS_HD")
    st_t = analyze_events(ev_all, "TOTAL_REGLUE")

    # 100x Line-paired nulls:
    # (1) RAND_ADJ_SAME_LINE: random adjacent pairs on the same line (matched count to len(ev_all))
    # (2) LINE_SHUF_REGLUE: shuffle words within each line and apply exact same REGLUE_LRS rule
    rng = random.Random(seed)
    all_lines = [ln for ps in corp.values() for p in ps for ln in p if len(ln) >= 2]
    all_adj = [(ln[i], ln[i + 1]) for ln in all_lines for i in range(len(ln) - 1)]
    k_tot = min(len(ev_all), len(all_adj))

    null_rand_in: list[float] = []
    null_shuf_in_all: list[float] = []
    null_shuf_in_a: list[float] = []
    null_shuf_in_l: list[float] = []

    def is_bare_afam(w: str) -> bool:
        return w2c.get(w) == "O" and p_cache.get(w, "") == "" and w.startswith("a")

    def is_bare_lrso_short(w: str) -> bool:
        return w2c.get(w) == "O" and p_cache.get(w, "") == "" and 0 < len(w) <= 2 and w[0] in ("l", "r", "s", "o")

    for _ in range(n_null):
        samp = rng.sample(all_adj, k_tot)
        null_rand_in.append(100.0 * sum(1 for a, b in samp if (a + b) in orig_vocab) / max(1, k_tot))

        na = in_a = nl = in_l = 0
        for ln in all_lines:
            sh = list(ln)
            rng.shuffle(sh)
            s1: list[str] = []
            for w in sh:
                if s1 and is_bare_afam(w):
                    gl = s1[-1] + w
                    na += 1
                    if gl in orig_vocab:
                        in_a += 1
                    s1[-1] = gl
                else:
                    s1.append(w)
            i = 0
            L = len(s1)
            while i < L:
                if i + 1 < L and is_bare_lrso_short(s1[i]):
                    gl = s1[i] + s1[i + 1]
                    nl += 1
                    if gl in orig_vocab:
                        in_l += 1
                    i += 2
                else:
                    i += 1
        null_shuf_in_a.append(100.0 * in_a / max(1, na))
        null_shuf_in_l.append(100.0 * in_l / max(1, nl))
        null_shuf_in_all.append(100.0 * (in_a + in_l) / max(1, na + nl))

    def z_p(obs: float, dist: list[float]) -> str:
        mu = statistics.fmean(dist)
        sd = statistics.stdev(dist) if len(dist) > 1 else 1e-9
        z = (obs - mu) / max(1e-9, sd)
        p_hi = sum(1 for x in dist if x >= obs)
        return f"null={mu:.2f}%±{sd:.2f}% (z={z:+.1f}, p_hi={p_hi}/{len(dist)})"

    print(f"  [100x Null RAND_ADJ_SAME_LINE] TOTAL obs={st_t['in_tok_pct']:.1f}% vs {z_p(st_t['in_tok_pct'], null_rand_in)}")
    print(f"  [100x Null LINE_SHUF_REGLUE  ] TOTAL obs={st_t['in_tok_pct']:.1f}% vs {z_p(st_t['in_tok_pct'], null_shuf_in_all)}")
    print(f"    -> Step1 REGLUE_A          : obs={st_a['in_tok_pct']:.1f}% vs {z_p(st_a['in_tok_pct'], null_shuf_in_a)}")
    print(f"    -> Step2 REGLUE_LRS_HD     : obs={st_l['in_tok_pct']:.1f}% vs {z_p(st_l['in_tok_pct'], null_shuf_in_l)}")
    return st_t


def audit_reglue_on_clean_anchors(
    b_zl: dict[str, list[list[list[str]]]],
    b_it: dict[str, list[list[list[str]]]],
) -> None:
    print("\n=== PART 1A.3: CLEAN ANCHORS AUDIT (f66r & f85r1) FOR REGLUE_LRS ===")
    zl_vocab = {w for ps in b_zl.values() for p in ps for ln in p for w in ln}
    it_vocab = {w for ps in b_it.values() for p in ps for ln in p for w in ln}
    w2c_zl = w14.build_bg_map(b_zl, "broad")

    def is_bare_afam(w: str) -> bool:
        pr, _, _ = w9.canon_pme_split(w, "CANON_A")
        cls = w2c_zl.get(w, "O" if w.startswith("a") else "X")
        return cls == "O" and pr == "" and w.startswith("a")

    def is_bare_lrso_short(w: str) -> bool:
        pr, _, _ = w9.canon_pme_split(w, "CANON_A")
        cls = w2c_zl.get(w, "O" if len(w) <= 2 else "X")
        return cls == "O" and pr == "" and 0 < len(w) <= 2 and w[0] in ("l", "r", "s", "o")

    for page in ("f66r", "f85r1"):
        lines = harness.load_clean(page)
        prose_lines = [cl for cl in lines if len(cl.words) >= 3]
        n_tok_hard = 0
        n_tok_split_comma = 0
        n_comma_seams = 0
        a_hits: list[str] = []
        lrs_hits: list[str] = []
        comma_matched = 0
        in_zl_cnt = 0
        in_it_cnt = 0
        tot_hits = 0

        for cl in prose_lines:
            # Expand comma-uncertain spaces while recording which boundaries were commas
            toks: list[str] = []
            was_comma_before: list[bool] = []
            n_tok_hard += len(cl.words)
            for raw_w in cl.words:
                parts = [x for x in raw_w.split(",") if x]
                for pi, part in enumerate(parts):
                    toks.append(part)
                    was_comma_before.append(pi > 0)
                    if pi > 0:
                        n_comma_seams += 1
            n_tok_split_comma += len(toks)

            # Step 1: REGLUE_A
            s1: list[str] = []
            for ti, w in enumerate(toks):
                if s1 and is_bare_afam(w):
                    gl = s1[-1] + w
                    in_z = gl in zl_vocab
                    in_i = gl in it_vocab
                    tot_hits += 1
                    if in_z:
                        in_zl_cnt += 1
                    if in_i:
                        in_it_cnt += 1
                    if was_comma_before[ti]:
                        comma_matched += 1
                    pr, m, en = w9.canon_pme_split(gl, "CANON_A")
                    cm = "[COMMA]" if was_comma_before[ti] else "[SPACE]"
                    a_hits.append(f"{cl.locus}:{s1[-1]}+{w}->{gl}{cm}(inZL={int(in_z)},inIT={int(in_i)},PME={pr}|{m}|{en})")
                    s1[-1] = gl
                else:
                    s1.append(w)

            # Step 2: REGLUE_LRS
            i = 0
            L = len(s1)
            while i < L:
                if i + 1 < L and is_bare_lrso_short(s1[i]):
                    gl = s1[i] + s1[i + 1]
                    in_z = gl in zl_vocab
                    in_i = gl in it_vocab
                    tot_hits += 1
                    if in_z:
                        in_zl_cnt += 1
                    if in_i:
                        in_it_cnt += 1
                    pr, m, en = w9.canon_pme_split(gl, "CANON_A")
                    lrs_hits.append(f"{cl.locus}:{s1[i]}+{s1[i+1]}->{gl}(inZL={int(in_z)},inIT={int(in_i)},PME={pr}|{m}|{en})")
                    i += 2
                else:
                    i += 1

        print(
            f"  Anchor {page:<5}: prose_lines={len(prose_lines)}, toks={n_tok_split_comma} "
            f"(hard={n_tok_hard}, uncertain_commas={n_comma_seams}) | REGLUE_A={len(a_hits)}, "
            f"REGLUE_LRS_HD={len(lrs_hits)}, total={tot_hits} ({100*tot_hits/max(1,n_tok_split_comma):.1f}%) | "
            f"in_B_ZL={in_zl_cnt}/{tot_hits} ({100*in_zl_cnt/max(1,tot_hits):.1f}%), "
            f"in_B_IT={in_it_cnt}/{tot_hits} ({100*in_it_cnt/max(1,tot_hits):.1f}%) | "
            f"hits_on_comma={comma_matched}"
        )
        print("    REGLUE_A examples   : " + "; ".join(a_hits[:6]))
        print("    REGLUE_LRS examples : " + "; ".join(lrs_hits[:6]))


# ======================================================================================
# PART 1B: MULTILINGUAL HISTORICAL CLEARTEXT BENCHMARK VS CURRIER B & REGLUE_LRS(B)
# ======================================================================================

def normalize_historical_words(text: str) -> list[str]:
    """
    Cross-script canonical normalization: NFKD, map historical r-rotunda/long-s, strip
    combining diacritics (Mn) so orthographic accents do not inflate Hapax, lowercase.
    """
    text = text.replace("\ua75b", "r").replace("\u017f", "s")
    s = unicodedata.normalize("NFKD", text)
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn").lower()
    return re.findall(r"[^\W\d_]+", s)


def build_aligned_corpus(
    raw_paras: list[list[str]],
    b_shape: list[list[list[int]]],
    target_n: int,
    force_fixed: bool = False,
) -> tuple[dict[str, list[list[list[str]]]], str]:
    """
    Aligns a historical corpus to Currier B's ~23k length and folio/paragraph layout.
    Marks corpora without usable natural paragraphs explicitly as FIXED_PARA_LEN.
    """
    all_ws = [w for p in raw_paras for w in p]
    has_nat = (
        not force_fixed
        and len(raw_paras) >= 25
        and (len(all_ws) / max(1, len(raw_paras))) <= 250.0
    )
    corp: dict[str, list[list[list[str]]]] = {}
    if has_nat:
        pi = 0
        toks = 0
        for fi, fp in enumerate(b_shape):
            f_paras: list[list[list[str]]] = []
            for _ in fp:
                if pi >= len(raw_paras) or toks >= target_n:
                    break
                pw = raw_paras[pi]
                pi += 1
                lns = [pw[k : k + 8] for k in range(0, len(pw), 8)]
                f_paras.append(lns)
                toks += len(pw)
            if f_paras:
                corp[f"f{fi:03d}"] = f_paras
            if toks >= target_n or pi >= len(raw_paras):
                break
        if toks >= min(target_n * 0.70, len(all_ws) * 0.70) and len(corp) >= 12:
            return corp, "NAT_PARA"
        # Fallback if natural paragraphs were ultra-short lines (e.g. verse/short phrases)
        corp = {}

    idx = 0
    for fi, fp in enumerate(b_shape):
        f_paras = []
        for p_lns in fp:
            lns = []
            for L in p_lns:
                if idx + L > len(all_ws):
                    break
                lns.append(all_ws[idx : idx + L])
                idx += L
            if lns:
                f_paras.append(lns)
        if f_paras:
            corp[f"f{fi:03d}"] = f_paras
        if idx >= len(all_ws) or idx >= target_n:
            break
    return corp, "FIXED_PARA_LEN"


def eval_lang_benchmark_row(
    corp: dict[str, list[list[list[str]]]],
    name: str,
    para_tag: str,
    use_canon_b: bool = False,
    n_perm: int = 8,
    seed: int = SEED,
) -> dict[str, object]:
    """
    Computes unified Part 1B metrics:
      N_tok, Types, TTR1k, Hapax%, OOV_50/50%, H(W), PB_ex, PB_bd, IB, XFolComp, R3,
      KN_w7 (word-level KN D=0.75 ODD->EVEN gain) & Dir_opt (word-level CV-tuned ODD->EVEN).
    """
    rng = random.Random(seed + (zlib.crc32(name.encode("utf-8")) & 0xFFFF))
    all_w = [w for ps in corp.values() for p in ps for ln in p for w in ln]
    n_tot = len(all_w)
    wc = collections.Counter(all_w)
    n_typ = len(wc)

    ttr_chunks = [len(set(all_w[i : i + 1000])) / 1000.0 for i in range(0, n_tot - 1000, 1000)]
    ttr1k = statistics.fmean(ttr_chunks) if ttr_chunks else (n_typ / max(1, n_tot))
    hapax_pct = 100.0 * sum(1 for c in wc.values() if c == 1) / max(1, n_typ)
    H_w = -sum((c / n_tot) * math.log2(c / n_tot) for c in wc.values())

    # R3: repeated bigrams excess vs within-folio word shuffle
    bg_seen: collections.Counter[tuple[str, str]] = collections.Counter()
    for ps in corp.values():
        for p in ps:
            for ln in p:
                for a, b in zip(ln, ln[1:]):
                    bg_seen[(a, b)] += 1
    tot_bg = sum(bg_seen.values())
    rep_bg = sum(c for c in bg_seen.values() if c >= 2) / max(1, tot_bg)
    sh_bg_c: collections.Counter[tuple[str, str]] = collections.Counter()
    for ps in corp.values():
        fw = [w for p in ps for ln in p for w in ln]
        rng.shuffle(fw)
        idx = 0
        for p in ps:
            for ln in p:
                ln_s = fw[idx : idx + len(ln)]
                idx += len(ln)
                for a, b in zip(ln_s, ln_s[1:]):
                    sh_bg_c[(a, b)] += 1
    r3_pp = 100.0 * (rep_bg - (sum(c for c in sh_bg_c.values() if c >= 2) / max(1, tot_bg)))

    # Morphological stem/end mapping (CANON_A for Voynich; language-neutral suffix-2 for natural languages)
    all_raw = set(all_w)
    if use_canon_b:
        bmap = {w: w9.body_key_canon(w) for w in all_raw}
        semap = {w: w9.stem_and_end_canon(w) for w in all_raw}
    else:
        bmap = {w: (w[:-2] if len(w) >= 5 else (w[:-1] if len(w) >= 4 else w)) for w in all_raw}
        semap = {w: ((w[:-2], w[-2:]) if len(w) >= 5 else ((w[:-1], w[-1:]) if len(w) >= 4 else (w, ""))) for w in all_raw}

    body_c = collections.Counter(bmap[w] for w in all_w)
    top30_b = {b for b, _ in body_c.most_common(30)}
    top30_w = {w for w, _ in wc.most_common(30)}

    def count_pb_ib(fp_dict):
        pb_ex = pb_bd = ib = 0
        for ps in fp_dict.values():
            if len(ps) < 2:
                continue
            for p in ps:
                ws = [w for ln in p for w in ln]
                ce = collections.Counter(w for w in ws if w not in top30_w)
                for c in ce.values():
                    if c >= 2:
                        pb_ex += c * (c - 1) // 2
                cb = collections.Counter(bmap[w] for w in ws if bmap[w] not in top30_b)
                for c in cb.values():
                    if c >= 2:
                        pb_bd += c * (c - 1) // 2
                st_ends: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
                for w in ws:
                    st, fe = semap[w]
                    if len(st) >= 2 and st not in top30_b:
                        st_ends[st][fe] += 1
                for ec_d in st_ends.values():
                    if len(ec_d) >= 2:
                        vals = list(ec_d.values())
                        ts = sum(vals)
                        ib += (ts * (ts - 1) // 2) - sum(v * (v - 1) // 2 for v in vals)
        return pb_ex, pb_bd, ib

    obs_ex, obs_bd, obs_ib = count_pb_ib(corp)
    ex_n, bd_n, ib_n = [], [], []
    for _ in range(n_perm):
        sh_f = {}
        for fol, ps in corp.items():
            fw = [w for p in ps for ln in p for w in ln]
            rng.shuffle(fw)
            idx = 0
            nps = []
            for p in ps:
                np_ = sum(len(ln) for ln in p)
                nps.append([fw[idx : idx + np_]])
                idx += np_
            sh_f[fol] = nps
        a, b, c = count_pb_ib(sh_f)
        ex_n.append(a)
        bd_n.append(b)
        ib_n.append(c)
    pb_ex_r = obs_ex / max(1.0, statistics.fmean(ex_n))
    pb_bd_r = obs_bd / max(1.0, statistics.fmean(bd_n))
    ib_r = obs_ib / max(1.0, statistics.fmean(ib_n))

    # XFolComp (exact same cross-folio pair count + within-folio edge-swap null as w9, vectorized via numpy)
    para_bodies = []
    for fol, ps in sorted(corp.items()):
        for p in ps:
            body_lns = p[1:] if len(p) > 1 else p
            bs = {bmap[w] for ln in body_lns for w in ln if bmap[w] not in top30_b}
            para_bodies.append((fol, bs))
    pdf: collections.Counter[str] = collections.Counter()
    for _, bset in para_bodies:
        for b in bset:
            pdf[b] += 1
    rare_b = sorted(b for b, c in pdf.items() if c >= 2)
    rare_set = set(rare_b)
    t_to_idx = {b: idx for idx, b in enumerate(rare_b)}
    pf = [(fol, bset & rare_set) for fol, bset in para_bodies]
    n_p = len(pf)
    n_t = len(rare_b)
    fol_ids = np.array([hash(fol) for fol, _ in pf], dtype=np.int64)
    diff_fol_upper = np.triu(fol_ids[:, None] != fol_ids[None, :], k=1)

    def xfc_np(p_list: list[tuple[str, set[str]]]) -> int:
        if n_p < 2 or n_t == 0:
            return 0
        mat = np.zeros((n_p, n_t), dtype=np.float32)
        for i, (_, bs) in enumerate(p_list):
            for b in bs:
                mat[i, t_to_idx[b]] = 1.0
        ov = (mat @ mat.T).astype(np.int32)
        k = ov[diff_fol_upper]
        k2 = k[k >= 2]
        return int(np.sum(k2 * (k2 - 1) // 2))

    obs_xf = xfc_np(pf)
    fol_idx: dict[str, list[int]] = collections.defaultdict(list)
    for idx, (fol, _) in enumerate(pf):
        fol_idx[fol].append(idx)
    xf_null = []
    for _ in range(n_perm):
        pf_sh = [(fol, set(bs)) for fol, bs in pf]
        for fol, idxs in fol_idx.items():
            if len(idxs) < 2:
                continue
            edges = [(i, b) for i in idxs for b in pf_sh[i][1]]
            ne = len(edges)
            if ne < 4:
                continue
            for _s in range(ne * 2):
                a = rng.randrange(ne)
                b = rng.randrange(ne)
                p1, w1 = edges[a]
                p2, w2 = edges[b]
                if p1 == p2 or w1 == w2 or w2 in pf_sh[p1][1] or w1 in pf_sh[p2][1]:
                    continue
                pf_sh[p1][1].remove(w1)
                pf_sh[p1][1].add(w2)
                pf_sh[p2][1].remove(w2)
                pf_sh[p2][1].add(w1)
                edges[a] = (p1, w2)
                edges[b] = (p2, w1)
        xf_null.append(xfc_np(pf_sh))
    xf_z = (obs_xf - statistics.fmean(xf_null)) / max(1e-9, statistics.stdev(xf_null)) if len(xf_null) > 1 else 0.0

    # ODD->EVEN OOV, word-level KN (D=0.75) and CV-tuned Dir_opt bigram gain
    fols = sorted(corp)
    tr_lns: list[list[str]] = []
    te_lns: list[list[str]] = []
    fol_pairs: list[tuple[str, list[tuple[str, str]]]] = []
    for idx, f in enumerate(fols):
        dst = tr_lns if (idx % 2 == 1) else te_lns
        pl: list[tuple[str, str]] = []
        for p in corp[f]:
            for ln in p:
                if ln:
                    dst.append(ln)
                    for i in range(len(ln) - 1):
                        pl.append((ln[i], ln[i + 1]))
        fol_pairs.append((f, pl))

    uni: collections.Counter[str] = collections.Counter()
    bg: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
    bg_tot: collections.Counter[str] = collections.Counter()
    for ln in tr_lns:
        prev = "<BOS>"
        for w in ln:
            uni[w] += 1
            bg[prev][w] += 1
            bg_tot[prev] += 1
            prev = w
    n_tr = float(sum(uni.values()))
    v_tr = max(1, len(uni))
    te_vocab = {w for ln in te_lns for w in ln}
    n_oov_typ = max(1, len(te_vocab - set(uni.keys())))
    denom = n_tr + v_tr
    p_unk = (v_tr / denom) / n_oov_typ
    D = 0.75
    ll_u = ll_b = 0.0
    n_te = oov_tok = 0
    for ln in te_lns:
        prev = "<BOS>"
        for w in ln:
            n_te += 1
            if w not in uni:
                oov_tok += 1
            pu = (uni[w] / denom) if w in uni else p_unk
            ll_u -= math.log2(pu)
            bt = bg_tot.get(prev, 0)
            if bt > 0:
                lam = (D * len(bg[prev])) / bt
                pb = (max(0.0, bg[prev].get(w, 0) - D) / bt) + lam * pu
            else:
                pb = pu
            ll_b -= math.log2(pb)
            prev = w
    oov_pct = 100.0 * oov_tok / max(1, n_te)
    kn_gain = 1000.0 * (ll_u - ll_b) / max(1, n_te)
    dir_opt = float(w9.eval_odd_even_gain_1stage(fol_pairs).get("dH", 0.0))

    return {
        "name": name,
        "para_tag": para_tag,
        "n_tok": n_tot,
        "types": n_typ,
        "ttr1k": ttr1k,
        "hapax": hapax_pct,
        "oov": oov_pct,
        "H_w": H_w,
        "pb_ex": pb_ex_r,
        "pb_bd": pb_bd_r,
        "ib": ib_r,
        "xfol": xf_z,
        "r3": r3_pp,
        "kn_w7": kn_gain,
        "dir_opt": dir_opt,
    }


def run_part1b_multilingual_benchmark(
    b_zl: dict[str, list[list[list[str]]]],
    b_it: dict[str, list[list[list[str]]]],
    reglue_zl: dict[str, list[list[list[str]]]],
    reglue_it: dict[str, list[list[list[str]]]],
    lat_prose: dict[str, list[list[list[str]]]],
) -> tuple[list[dict[str, object]], str, Path]:
    print("\n=== PART 1B: MULTILINGUAL HISTORICAL CLEARTEXT BENCHMARK VS CURRIER B & REGLUE_LRS(B) ===", flush=True)
    all_period_langs = sorted({p.name.split("_", 1)[0] for p in PERIOD_DIR.glob("*.txt")})
    print(f"  Local period inventory: {len(all_period_langs)} languages, {len(list(PERIOD_DIR.glob('*.txt')))} texts in data/period/")

    b_shape = [[[len(ln) for ln in p] for p in b_zl[f]] for f in sorted(b_zl)]
    target_n = sum(L for fp in b_shape for p in fp for L in p)

    specs: list[tuple[str, str | None, bool]] = [
        ("LAT_EGERTON747", "latin_herbarium_egerton747.txt", False),
        ("LAT_TROTULA", "latin_trotula.txt", False),
        ("LAT_BALNEIS (<8k)", "latin_viterbo_de_balneis.txt", False),
        ("LAT_3TR_COMB", None, False),
        ("LAT_ALPHITA", "latin_alphita.txt", False),
        ("LAT_GORDON_CRISI", "latin_bernard_gordon_de_crisi.txt", True),
        ("ITAMED_CRESCENZI", "italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento.txt", False),
        ("ITAMED_ALDOBRAND", "italianmed_aldobrandino_libro_cura_malattie.txt", False),
        ("ITA_BOCCACCIO", "italian_boccaccio_comento_inferno.txt", False),
        ("FRM_MENAGIER", "frm_menagier_de_paris.txt", True),
        ("CAT_TIRANT", "catalan_tirant_lo_blanch.txt", False),
        ("CAST_VILLENA", "castilian_arte_cisoria_villena.txt", True),
        ("OCC_FLAMENCA", "occitan_flamenca.txt", True),
        ("ENHG_WUNDARZNEI", "enhg_feldbuch_der_wundarznei.txt", True),
        ("MHG_BARTHOLOM", "mhg_bartholomaus_m1.txt", True),
        ("ME_ARDERNE", "me_arderne_fistula.txt", True),
        ("OLDCZ_HERBAR", "oldczech_herbar_se_zdravovedou.txt", True),
        ("OLDCZ_JADRO1518", "oldczech_jadro_lekarske_1518.txt", True),
        ("POLISH_ZOFII", "polish_biblia_krolowej_zofii.txt", True),
        ("GREEK_DIOSCORID", "greek_dioscorides_materia_medica.txt", False),
        ("IRISH_MAT_MED", "irish_materia_medica_o_cuinn.txt", False),
        ("WELSH_MEDDYG", "welsh_meddyginiaethau_red_book.txt", True),
        ("ARABIC_BAYTAR", "arabic_abu_bakr_baytar_kamil_sinaatayn.txt", True),
        ("ARABIC_TIBB", "arabic_dhahabi_tibb_nabawi.txt", True),
        ("HEBREW_ALBO", "hebrew_albo_ikkarim.txt", True),
        ("PERSIAN_KIFAYA", "persian_ibn_ilyas_kifaya_mansuri.txt", True),
        ("HUNG_JOKAI", "hungarian_jokai_kodex.txt", True),
        ("HUNG_BECSI", "hungarian_becsi_kodex.txt", True),
        ("FINNISH_NT", "finnish_bible_nt_1938.txt", False),
        ("ESTONIAN_NT", "estonian_bible_nt.txt", False),
        ("BASQUE_AXULAR", "basque_axular_gero.txt", False),
        ("TURKISH_DEDE", "turkish_dede_korkut_dresden.txt", True),
        ("SANSKRIT_CARAKA", "sanskrit_caraka_ayurvedadipika.txt", False),
        ("NAHUATL_NT", "nahuatl_bible_nt_modern.txt", False),
        ("QUECHUA_NT", "quechua_bible_nt_quichua.txt", False),
        ("SWAHILI_NT", "swahili_bible_nt.txt", False),
        ("ZULU_NT", "zulu_bible_nt.txt", False),
        ("TIBETAN_MED", "tibetan_tengyur_medicine_vol198.txt", True),
    ]

    rows: list[dict[str, object]] = []
    # Anchors: Currier B (ZL/IT) and REGLUE_LRS(B) (ZL/IT) — canonical & language-neutral suffix-2
    n_perm_1b = 5
    for nm, corp, ucb in (
        ("CURRIER_B_ZL (CANON)", b_zl, True),
        ("CURRIER_B_IT (CANON)", b_it, True),
        ("CURRIER_B_ZL (SUF2)", b_zl, False),
        ("REGLUE_LRS_ZL (CANON)", reglue_zl, True),
        ("REGLUE_LRS_IT (CANON)", reglue_it, True),
        ("REGLUE_LRS_ZL (SUF2)", reglue_zl, False),
    ):
        rows.append(eval_lang_benchmark_row(corp, nm, "B_REAL", use_canon_b=ucb, n_perm=n_perm_1b))

    nonlatin_cands: list[tuple[float, str, Path, dict[str, object]]] = []
    for nm, fn, force_fix in specs:
        if nm == "LAT_3TR_COMB":
            r = eval_lang_benchmark_row(lat_prose, nm, "FIXED_PARA_LEN", use_canon_b=False, n_perm=n_perm_1b)
            rows.append(r)
            continue
        assert fn is not None
        p = PERIOD_DIR / fn
        if not p.exists():
            continue
        txt = p.read_text(encoding="utf-8", errors="replace")
        raw_paras = [normalize_historical_words(pg) for pg in re.split(r"\n\s*\n", txt) if pg.strip()]
        raw_paras = [pg for pg in raw_paras if pg]
        corp, ptag = build_aligned_corpus(raw_paras, b_shape, target_n, force_fixed=force_fix)
        r = eval_lang_benchmark_row(corp, nm, ptag, use_canon_b=False, n_perm=n_perm_1b)
        rows.append(r)
        if not nm.startswith("LAT_") and int(r["n_tok"]) >= 15000:
            # Proximity score to REGLUE_LRS(B): high Hapax (>=65%), low PB_ex (<=1.25x), reasonable TTR
            # Rank by highest Hapax penalized by excess PB_ex above 1.16 and extreme TTR (>0.65)
            hap = float(r["hapax"])
            pb = float(r["pb_ex"])
            ttr = float(r["ttr1k"])
            score = hap - 25.0 * max(0.0, pb - 1.16) - 40.0 * max(0.0, ttr - 0.60)
            nonlatin_cands.append((score, nm, p, r))

    print(
        f"  {'Corpus':<22} | {'Para':<14} | {'N_tok':>5} {'Types':>5} | {'TTR':>5} {'Hap%':>5} {'OOV%':>5} {'H(W)':>5} | "
        f"{'PB_ex':>5} {'PB_bd':>5} {'IB':>5} {'XFol':>5} | {'R3pp':>6} {'KN_w7':>6} {'Dir_o':>6}"
    )
    print("  " + "-" * 124)
    in_window: list[str] = []
    for r in rows:
        nm = str(r["name"])
        mark = ""
        if not nm.startswith(("CURRIER_B", "REGLUE_LRS")):
            if float(r["hapax"]) >= 65.0 and float(r["pb_ex"]) <= 1.25 and 0.50 <= float(r["ttr1k"]) <= 0.56:
                mark = " *HIT*"
                in_window.append(nm)
        print(
            f"  {nm:<22} | {str(r['para_tag']):<14} | {int(r['n_tok']):5d} {int(r['types']):5d} | "
            f"{float(r['ttr1k']):5.3f} {float(r['hapax']):5.1f} {float(r['oov']):5.1f} {float(r['H_w']):5.2f} | "
            f"{float(r['pb_ex']):5.2f} {float(r['pb_bd']):5.2f} {float(r['ib']):5.2f} {float(r['xfol']):+5.1f} | "
            f"{float(r['r3']):+6.2f} {float(r['kn_w7']):+6.1f} {float(r['dir_opt']):+6.1f}{mark}"
        )

    nonlatin_cands.sort(key=lambda x: -x[0])
    print(f"\n  Window check (Hapax>=65% AND PB_ex<=1.25x AND 0.50<=TTR<=0.56): {len(in_window)} hits -> {in_window}")
    print("  Top-5 closest non-Latin historical corpora (>=15k tokens) for Part 2.3:")
    for sc, nm, _, r in nonlatin_cands[:5]:
        print(
            f"    {nm:<18}: score={sc:+5.1f} | TTR={float(r['ttr1k']):.3f} Hap={float(r['hapax']):.1f}% "
            f"OOV={float(r['oov']):.1f}% PB_ex={float(r['pb_ex']):.2f}x PB_bd={float(r['pb_bd']):.2f}x "
            f"IB={float(r['ib']):.2f}x R3={float(r['r3']):+.2f}pp Dir={float(r['dir_opt']):+.1f}mb"
        )
    best_sc, best_nm, best_path, _ = nonlatin_cands[0]
    return rows, best_nm, best_path


# ======================================================================================
# PART 2: 3 STRICTLY REVERSIBLE (200/200 RT, ZERO SAT, ZERO HOMOPHONES)
#         INDEPENDENT-CLITIC WHEELS AGAINST COMPLETE 19-METRIC SCORECARD
# ======================================================================================

def split_latin_productive(w: str) -> tuple[str, str]:
    if len(w) <= 3:
        return w, ""
    for suf in LATIN_SUFFIXES:
        if w.endswith(suf) and len(w) - len(suf) >= 2:
            return w[: -len(suf)], suf
    return w, ""


def split_generic_productive(w: str, top_sufs: tuple[str, ...]) -> tuple[str, str]:
    if len(w) <= 3:
        return w, ""
    for suf in top_sufs:
        if w.endswith(suf) and len(w) - len(suf) >= 3:
            return w[: -len(suf)], suf
    return w, ""


def learn_top_suffixes(words: list[str], k: int = 36) -> tuple[str, ...]:
    sc: collections.Counter[str] = collections.Counter()
    for w in words:
        if len(w) >= 5:
            sc[w[-3:]] += 2
            sc[w[-2:]] += 1
        elif len(w) == 4:
            sc[w[-2:]] += 1
            sc[w[-1:]] += 1
    cands = [s for s, _ in sc.most_common(k)]
    cands.sort(key=lambda s: (-len(s), s))
    return tuple(cands)


def word_class_bgo(w: str, wc: collections.Counter[str], top_b_cutoff: set[str], top_o_set: set[str]) -> str:
    """
    Deterministic language-neutral B/G/O class assignment matching Currier B's empirical
    ~20% Bench / ~49% Gallows / ~31% Other token split (consistent across Latin & non-Latin).
    """
    if w in top_b_cutoff:
        return "B"
    if w in top_o_set:
        return "O"
    h = sum((i + 1) * ord(c) for i, c in enumerate(w)) % 100
    if h < 19:
        return "B"
    if h < 69:
        return "G"
    return "O"


class W17IndepCliticLab:
    """
    3 strictly reversible (200/200 EXACT RT, ZERO SAT, ZERO core homophones, 0% CANON_A leak)
    independent-clitic wheels with calibrated realistic B<->G amplitude:
      1. INDEP_CLITIC_ABBREV_RT (LOSSY_ABBREV_BOUND on raw Latin; ~1,750 stems + 1-bit E|M
         calibrated to H(E)~4.0b, I(M;E)~1500mb + E_{t-1}-only deterministic clitic).
      2. INDEP_CLITIC_COMPOUND_LATIN_RT (100% LOSSLESS raw 15th-c Latin via productive
         stem+ending P+M+E + E_{t-1}-only deterministic clitic).
      3. INDEP_CLITIC_BEST_NONLATIN_RT (100% LOSSLESS raw best non-Latin historical corpus
         from Part 1B via productive stem+ending P+M+E + E_{t-1}-only deterministic clitic).
    """

    def __init__(
        self,
        b_by_fol: dict[str, list[list[list[str]]]],
        meta_b: dict[str, dict[str, str]],
        lat_by_tr: dict[str, list[str]],
        lat_prose_corp: dict[str, list[list[list[str]]]],
        nonlat_name: str,
        nonlat_path: Path,
    ) -> None:
        self.base = w15.W15PosSplitZeroHomLab(b_by_fol, meta_b, lat_by_tr, lat_prose_corp)
        self.b_by_fol = b_by_fol
        self.meta_b = meta_b
        self.lat_prose_corp = lat_prose_corp
        self.nonlat_name = nonlat_name
        self.nonlat_path = nonlat_path

        self._build_clean_banks()
        self._build_enc1_abbrev_codebook()
        self._build_enc2_lossless_latin_codebook()
        self._build_enc3_lossless_nonlatin_codebook()

    def _build_clean_banks(self) -> None:
        def safe_core(m: str) -> bool:
            if m in CLITIC_SET:
                return False
            for en in w9.CANON_ENDS_STR:
                w0 = m + en
                if w0 in CLITIC_SET:
                    return False
                pr0, m0, e0 = w9.canon_pme_split(w0, "CANON_A")
                if pr0 != "" or m0 != m or e0 != en:
                    return False
                for pr in w9.P_POOL_A:
                    if (pr + w0) in CLITIC_SET:
                        return False
            return True

        self.b_cores = [m for m in self.base.bench_cores if safe_core(m)]
        self.g_cores = [m for m in self.base.gallows_cores if safe_core(m)]
        self.o_cores = [m for m in self.base.other_cores if safe_core(m)]
        assert len(self.b_cores) >= 85
        assert len(self.g_cores) >= 520
        assert len(self.o_cores) >= 240

        # Global empirical ending distribution in B (for calibrating H(E)~4.0b)
        b_ends = collections.Counter(
            w9.canon_pme_split(w, "CANON_A")[2]
            for ps in self.b_by_fol.values()
            for p in ps
            for ln in p
            for w in ln
        )
        self.b_end_ranked = tuple(
            sorted(w9.CANON_ENDS_STR, key=lambda e: (-b_ends.get(e, 0), e))
        )

    def _build_enc1_abbrev_codebook(self) -> None:
        """
        Enc1 (INDEP_CLITIC_ABBREV_RT, LOSSY_ABBREV_BOUND on raw Latin):
        ~1,779 abbreviated stems + 1-bit E|M with rotated B-weighted ending permutations
        across cores so H(E) ~ 4.0b and I(M;E) ~ 1500mb (instead of W16's 3.62b / 2000mb).
        """
        rng = random.Random(SEED + 101)
        self.e1_e_ord: dict[str, tuple[str, ...]] = {}
        self.e1_stride: dict[str, int] = {}

        # Spread ending ranks across cores while preserving high frequency on clitic-eligible endings
        b_end_weights = []
        b_ec = collections.Counter(
            w9.canon_pme_split(w, "CANON_A")[2]
            for ps in self.b_by_fol.values()
            for p in ps
            for ln in p
            for w in ln
        )
        for e in w9.CANON_ENDS_STR:
            b_end_weights.append(max(5.0, float(b_ec.get(e, 1))))

        for idx, m in enumerate(self.b_cores + self.g_cores + self.o_cores):
            # Weighted permutation without replacement (Gumbel-top-k) matching B's H(E)~4.0b
            # while giving every core distinct realistic ending preferences
            pool = list(w9.CANON_ENDS_STR)
            scored = []
            for e, wt in zip(pool, b_end_weights):
                u = max(1e-9, rng.random())
                key = (wt ** 0.82) / (-math.log(u))
                scored.append((key, e))
            scored.sort(key=lambda x: -x[0])
            self.e1_e_ord[m] = tuple(e for _, e in scored)

        by_cls: dict[str, list[str]] = {"B": [], "G": [], "O": []}
        for st, _ in self.base.abbr_counts_105k.most_common():
            by_cls[self.base.abbr_stem_cls[st]].append(st)

        def pack_2bit(stems: list[str], cores: list[str], head_n: int, head_slots: int):
            max_slots = len(w9.CANON_ENDS_STR) // 2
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
                assert len(c_list[m]) < max_slots
                c_list[m].append(stems[idx])
                idx += 1
                ri += 1
            s2ms, ms2s = {}, {}
            for m, slist in c_list.items():
                if not slist:
                    continue
                stride = len(slist)
                self.e1_stride[m] = stride
                for slot, st in enumerate(slist):
                    s2ms[st] = (m, slot, stride)
                    ms2s[(m, slot)] = st
            return s2ms, ms2s

        b1, b2 = pack_2bit(by_cls["B"], self.b_cores, 2, 4)
        g1, g2 = pack_2bit(by_cls["G"], self.g_cores, 2, 6)
        o1, o2 = pack_2bit(by_cls["O"], self.o_cores, 0, 0)
        self.e1_s2ms = {**b1, **g1, **o1}
        self.e1_ms2s = {**b2, **g2, **o2}
        assert len(self.e1_s2ms) == len(self.base.abbr_counts_105k)

    def _pack_productive_lossless_codebook(
        self,
        word_counts: collections.Counter[str],
        cls_of_word: dict[str, str],
        split_fn,
        seed_off: int,
    ) -> tuple[dict[str, tuple[str, str]], dict[tuple[str, str], str]]:
        """
        100% LOSSLESS productive P+M+E codebook (ZERO core homophones, ZERO CLITIC_SET overlap):
          - Groups inflected forms of the same productive stem onto a single Voynich core M
            with distinct endings E (so morphological paradigms share M and vary E).
          - Packs remaining rare/overflow words 1:1 into unused clean (M, E) pairs in the
            same B/G/O bank.
          - Guarantees exact 1:1 bijective (M, E) <-> raw_word on 100% of corpus vocabulary.
        """
        rng = random.Random(SEED + seed_off)
        b_ec = collections.Counter(
            w9.canon_pme_split(w, "CANON_A")[2]
            for ps in self.b_by_fol.values()
            for p in ps
            for ln in p
            for w in ln
        )
        b_wts = [max(5.0, float(b_ec.get(e, 1))) for e in w9.CANON_ENDS_STR]

        def core_end_order(m: str) -> list[str]:
            scored = []
            for e, wt in zip(w9.CANON_ENDS_STR, b_wts):
                u = max(1e-9, rng.random())
                scored.append(((wt ** 0.85) / (-math.log(u)), e))
            scored.sort(key=lambda x: -x[0])
            return [e for _, e in scored]

        w2me: dict[str, tuple[str, str]] = {}
        me2w: dict[tuple[str, str], str] = {}

        bank_map = {"B": self.b_cores, "G": self.g_cores, "O": self.o_cores}
        for cls in ("B", "G", "O"):
            cores = bank_map[cls]
            words_cls = [w for w, _ in word_counts.most_common() if cls_of_word[w] == cls]
            # Group by productive stem
            by_stem: dict[str, list[str]] = collections.defaultdict(list)
            for w in words_cls:
                st, _ = split_fn(w)
                by_stem[st].append(w)

            # Sort stems by total token frequency (productive multi-form stems first)
            stem_order = sorted(
                by_stem.keys(),
                key=lambda s: (-(1 if len(by_stem[s]) >= 2 else 0), -sum(word_counts[w] for w in by_stem[s]), s),
            )

            free_ends: dict[str, list[str]] = {m: core_end_order(m) for m in cores}
            unassigned: list[str] = []

            # Assign top productive stems one-per-core M (shared M across inflections!)
            for ci, st in enumerate(stem_order):
                forms = sorted(by_stem[st], key=lambda w: (-word_counts[w], w))
                if ci < len(cores):
                    m = cores[ci]
                    for w in forms:
                        if free_ends[m]:
                            en = free_ends[m].pop(0)
                            w2me[w] = (m, en)
                            me2w[(m, en)] = w
                        else:
                            unassigned.append(w)
                else:
                    unassigned.extend(forms)

            # Pack remaining words round-robin across cores with free (M, E) slots
            unassigned.sort(key=lambda w: (-word_counts[w], w))
            # Prefer filling across cores in rank order of free slots
            ci = 0
            n_c = len(cores)
            for w in unassigned:
                placed = False
                for _ in range(n_c):
                    m = cores[ci % n_c]
                    ci += 1
                    if free_ends[m]:
                        en = free_ends[m].pop(0)
                        w2me[w] = (m, en)
                        me2w[(m, en)] = w
                        placed = True
                        break
                assert placed, f"Lossless codebook overflow in class {cls} (words={len(words_cls)}, cap={n_c*len(w9.CANON_ENDS_STR)})"

        assert len(w2me) == len(word_counts)
        assert len(me2w) == len(word_counts)
        return w2me, me2w

    def _build_enc2_lossless_latin_codebook(self) -> None:
        # Cap B class at <= 1,600 unique words to guarantee fitting 85*22=1,870 B slots
        lat_wc = self.base.lat_counts_105k
        cls_map: dict[str, str] = {}
        b_used = 0
        o_used = 0
        for w, _ in lat_wc.most_common():
            c = w15.lat_class_matched(w)
            if c == "B" and b_used >= len(self.b_cores) * 20:
                c = "G"
            elif c == "O" and o_used >= len(self.o_cores) * 20:
                c = "G"
            if c == "B":
                b_used += 1
            elif c == "O":
                o_used += 1
            cls_map[w] = c
        self.e2_cls = cls_map
        self.e2_w2me, self.e2_me2w = self._pack_productive_lossless_codebook(
            lat_wc, cls_map, split_latin_productive, seed_off=202
        )

    def _build_enc3_lossless_nonlatin_codebook(self) -> None:
        txt = self.nonlat_path.read_text(encoding="utf-8", errors="replace")
        raw_paras = [normalize_historical_words(pg) for pg in re.split(r"\n\s*\n", txt) if pg.strip()]
        raw_paras = [pg for pg in raw_paras if pg]
        all_ws = [w for pg in raw_paras for w in pg]
        self.nonlat_all_words = all_ws

        b_shape = [[[len(ln) for ln in p] for p in self.b_by_fol[f]] for f in sorted(self.b_by_fol)]
        target_n = sum(L for fp in b_shape for p in fp for L in p)
        corp, ptag = build_aligned_corpus(raw_paras, b_shape, target_n, force_fixed=False)
        self.nonlat_para_tag = ptag

        # Map into exact B folio keys for scorecard compatibility (with meta_b)
        b_fols = sorted(self.b_by_fol)
        src_fols = sorted(corp)
        self.nonlat_prose_corp: dict[str, list[list[list[str]]]] = {}
        for i, bf in enumerate(b_fols):
            if i < len(src_fols):
                self.nonlat_prose_corp[bf] = corp[src_fols[i]]
            else:
                self.nonlat_prose_corp[bf] = corp[src_fols[i % len(src_fols)]]

        # Build vocabulary over full non-Latin stream slice used in corpus + RT samples
        used_ws = [w for ps in self.nonlat_prose_corp.values() for p in ps for ln in p for w in ln]
        rt_slice = all_ws[: min(len(all_ws), max(30000, len(used_ws)))]
        wc = collections.Counter(used_ws)
        for w in rt_slice:
            wc[w] = wc.get(w, 0) + 1
        self.nonlat_rt_stream = rt_slice

        # Match Currier B's ~20% B / ~49% G / ~31% O class proportions deterministically
        ranked = [w for w, _ in wc.most_common()]
        top_b: set[str] = set()
        top_o: set[str] = set()
        # Distribute top-30 high-frequency words across B/G/O just like B
        for idx, w in enumerate(ranked[:30]):
            if idx % 5 == 0:
                top_b.add(w)
            elif idx % 3 == 0:
                top_o.add(w)

        cls_map: dict[str, str] = {}
        b_used = o_used = 0
        for w in ranked:
            c = word_class_bgo(w, wc, top_b, top_o)
            if c == "B" and b_used >= len(self.b_cores) * 20:
                c = "G"
            elif c == "O" and o_used >= len(self.o_cores) * 20:
                c = "G"
            if c == "B":
                b_used += 1
            elif c == "O":
                o_used += 1
            cls_map[w] = c

        self.e3_cls = cls_map
        top_sufs = learn_top_suffixes(rt_slice, k=36)
        self.e3_w2me, self.e3_me2w = self._pack_productive_lossless_codebook(
            wc, cls_map, lambda w: split_generic_productive(w, top_sufs), seed_off=303
        )

    # --- Calibrated realistic B<->G paragraph ordering (target L1~-0.15, L2~+0.13) ---
    def reorder_para_calibrated_bg(
        self,
        para_lines: list[list[str]],
        cls_of_item: dict[str, str],
        seed: int,
        pair_frac: float = 0.36,
        p_pair_ext: float = 0.45,
    ) -> list[list[str]]:
        """
        Preserves the exact paragraph multiset while pairing ONLY pair_frac (~36%) of Bench
        tokens into variable-phase [B,G] / [B,G,B,G] phrases + mild L->R gradient, matching
        Currier B's empirical BG_r(L1~-0.15, L2~+0.13, L3~+0.02, L4~+0.05) without W16's 4x overshoot.
        """
        rng = random.Random(seed)
        pool_b, pool_g, pool_o = [], [], []
        for ln in para_lines:
            for item in ln:
                c = cls_of_item[item]
                if c == "B":
                    pool_b.append(item)
                elif c == "G":
                    pool_g.append(item)
                else:
                    pool_o.append(item)
        rng.shuffle(pool_b)
        rng.shuffle(pool_g)
        rng.shuffle(pool_o)

        n_pair_target = int(round(len(pool_b) * pair_frac))
        bg_chunks: list[list[str]] = []
        sp_chunks: list[list[str]] = []
        paired = 0
        while paired < n_pair_target and pool_b and pool_g:
            if (
                paired + 2 <= n_pair_target
                and len(pool_b) >= 2
                and len(pool_g) >= 2
                and rng.random() < p_pair_ext
            ):
                bg_chunks.append([pool_b.pop(), pool_g.pop(), pool_b.pop(), pool_g.pop()])
                paired += 2
            else:
                bg_chunks.append([pool_b.pop(), pool_g.pop()])
                paired += 1

        # Remaining unpaired B, G, O act as independent spacers
        for x in pool_b:
            sp_chunks.append([x])
        for x in pool_g:
            sp_chunks.append([x])
        for x in pool_o:
            sp_chunks.append([x])
        rng.shuffle(bg_chunks)
        rng.shuffle(sp_chunks)

        out: list[list[str]] = []
        for ln in para_lines:
            L = len(ln)
            row: list[str] = []
            while len(row) < L:
                rem = L - len(row)
                frac = len(row) / max(1, L)
                # Mild L->R preference for Bench/BG earlier in the line
                want_bg = bool(bg_chunks) and (
                    not sp_chunks or rng.random() < max(0.10, min(0.55, 0.42 - 0.30 * frac))
                )
                picked: list[str] | None = None
                if want_bg:
                    for ci, ch in enumerate(bg_chunks):
                        if len(ch) <= rem:
                            picked = bg_chunks.pop(ci)
                            break
                if picked is None and sp_chunks:
                    # Slight L->R gradient on lone B vs G spacers too
                    picked = sp_chunks.pop()
                if picked is None and bg_chunks:
                    ch = bg_chunks.pop()
                    picked = ch[:rem]
                    if len(ch) > rem:
                        bg_chunks.append(ch[rem:])
                assert picked is not None
                row.extend(picked)
            out.append(row)
        assert not bg_chunks and not sp_chunks
        return out

    # --- Shared E_{t-1}-ONLY Independent Clitic Encode / Decode ---
    def _choose_clean_p(
        self,
        m: str,
        en: str,
        l1_prev: str,
        rng: random.Random,
        allow_qo: bool,
    ) -> str:
        pr = self.base._choose_p_l1_seam(m, en, l1_prev, rng, allow_qo=allow_qo)
        tok = pr + m + en
        if tok in CLITIC_SET or not is_canon_a_clean(tok):
            return ""
        p2, m2, e2 = w9.canon_pme_split(tok, "CANON_A")
        if p2 != pr or m2 != m or e2 != en:
            return ""
        return pr

    def enc_abbrev_indep_clitic(
        self,
        abbr_para_lines: list[list[str]],
        e_bits: list[int],
        c_bits: list[int],
        seed: int,
    ) -> tuple[list[list[str]], int]:
        """
        Enc1: INDEP_CLITIC_ABBREV_RT.
        Emits [full_tok] if c_bit==0 or [full_tok, CLITIC_BY_FE[fe]] if c_bit==1 (for fe in CLITIC_BY_FE).
        Clitic depends ONLY on fine_end(full_tok) and independent c_bit — ZERO dependence on M_{t-1}.
        """
        rng = random.Random(seed)
        out: list[list[str]] = []
        ei = 0
        ci = 0
        ne = len(e_bits)
        nc = len(c_bits)
        for ln in abbr_para_lines:
            row: list[str] = []
            l1_prev = "START"
            for st in ln:
                eb = e_bits[ei % ne]
                ei += 1
                m, slot, stride = self.e1_s2ms[st]
                en = self.e1_e_ord[m][slot + stride * eb]
                cls = self.base.abbr_stem_cls[st]
                pr = self._choose_clean_p(m, en, l1_prev, rng, allow_qo=(cls == "G"))
                full_tok = pr + m + en
                assert full_tok not in CLITIC_SET
                row.append(full_tok)
                fe = w9.fine_end(full_tok)
                if fe in CLITIC_BY_FE:
                    cb = c_bits[ci % nc]
                    ci += 1
                    if cb == 1:
                        clit = CLITIC_BY_FE[fe]
                        row.append(clit)
                        l1_prev = f"{w9.fine_end(clit)}|{w12.bench_class(clit)}"
                    else:
                        l1_prev = f"{fe}|{w12.bench_class(full_tok)}"
                else:
                    l1_prev = f"{fe}|{w12.bench_class(full_tok)}"
            out.append(row)
        return out, ci

    def dec_abbrev_indep_clitic(
        self,
        para_lines: list[list[str]],
    ) -> tuple[list[list[str]], list[int], list[int]]:
        out: list[list[str]] = []
        ebits: list[int] = []
        cbits: list[int] = []
        for ln in para_lines:
            row: list[str] = []
            i = 0
            L = len(ln)
            while i < L:
                tok = ln[i]
                assert tok not in CLITIC_SET, f"Orphan clitic {tok}"
                _, m, en = w9.canon_pme_split(tok, "CANON_A")
                e_idx = self.e1_e_ord[m].index(en)
                stride = self.e1_stride[m]
                slot = e_idx % stride
                eb = e_idx // stride
                row.append(self.e1_ms2s[(m, slot)])
                ebits.append(eb)
                fe = w9.fine_end(tok)
                if fe in CLITIC_BY_FE:
                    if i + 1 < L and ln[i + 1] in CLITIC_SET:
                        assert ln[i + 1] == CLITIC_BY_FE[fe], f"Clitic mismatch {ln[i+1]} vs {CLITIC_BY_FE[fe]}"
                        cbits.append(1)
                        i += 2
                    else:
                        cbits.append(0)
                        i += 1
                else:
                    i += 1
            out.append(row)
        return out, ebits, cbits

    def enc_lossless_indep_clitic(
        self,
        raw_para_lines: list[list[str]],
        w2me: dict[str, tuple[str, str]],
        cls_map: dict[str, str],
        c_bits: list[int],
        seed: int,
    ) -> tuple[list[list[str]], int]:
        """
        Shared 100% LOSSLESS encoder for Enc2 (Latin) & Enc3 (best non-Latin):
        productive (M, E) + L1-seam P + E_{t-1}-only deterministic clitic.
        """
        rng = random.Random(seed)
        out: list[list[str]] = []
        ci = 0
        nc = len(c_bits)
        for ln in raw_para_lines:
            row: list[str] = []
            l1_prev = "START"
            for w in ln:
                m, en = w2me[w]
                pr = self._choose_clean_p(m, en, l1_prev, rng, allow_qo=(cls_map[w] == "G"))
                full_tok = pr + m + en
                assert full_tok not in CLITIC_SET
                row.append(full_tok)
                fe = w9.fine_end(full_tok)
                if fe in CLITIC_BY_FE:
                    cb = c_bits[ci % nc]
                    ci += 1
                    if cb == 1:
                        clit = CLITIC_BY_FE[fe]
                        row.append(clit)
                        l1_prev = f"{w9.fine_end(clit)}|{w12.bench_class(clit)}"
                    else:
                        l1_prev = f"{fe}|{w12.bench_class(full_tok)}"
                else:
                    l1_prev = f"{fe}|{w12.bench_class(full_tok)}"
            out.append(row)
        return out, ci

    def dec_lossless_indep_clitic(
        self,
        para_lines: list[list[str]],
        me2w: dict[tuple[str, str], str],
    ) -> tuple[list[list[str]], list[int]]:
        out: list[list[str]] = []
        cbits: list[int] = []
        for ln in para_lines:
            row: list[str] = []
            i = 0
            L = len(ln)
            while i < L:
                tok = ln[i]
                assert tok not in CLITIC_SET, f"Orphan clitic {tok}"
                _, m, en = w9.canon_pme_split(tok, "CANON_A")
                row.append(me2w[(m, en)])
                fe = w9.fine_end(tok)
                if fe in CLITIC_BY_FE:
                    if i + 1 < L and ln[i + 1] in CLITIC_SET:
                        assert ln[i + 1] == CLITIC_BY_FE[fe], f"Clitic mismatch {ln[i+1]} vs {CLITIC_BY_FE[fe]}"
                        cbits.append(1)
                        i += 2
                    else:
                        cbits.append(0)
                        i += 1
                else:
                    i += 1
            out.append(row)
        return out, cbits

    def _make_cbits(self, seed: int, n: int, p_one: float = 0.14) -> list[int]:
        """
        Generates an independent deterministic cleartext-derived bit stream (~14% ones,
        producing ~10% soft-space clitics across ~72% eligible endings, 0 dependence on M).
        """
        rng = random.Random(seed)
        return [1 if rng.random() < p_one else 0 for _ in range(n)]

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

        abbr_msgs = [
            make_para(self.base.abbrev_all_stream, (i * 53) % (len(self.base.abbrev_all_stream) - n_tok - 1))
            for i in range(n_msg)
        ]
        raw_lat_msgs = [
            make_para(self.base.all_lat_words, (i * 53) % (len(self.base.all_lat_words) - n_tok - 1))
            for i in range(n_msg)
        ]
        raw_nl_msgs = [
            make_para(self.nonlat_rt_stream, (i * 47) % (len(self.nonlat_rt_stream) - n_tok - 1))
            for i in range(n_msg)
        ]
        ebit_msgs = [
            [self.base._bit1_from_lat(self.base.all_lat_words[(i * 71 + k) % len(self.base.all_lat_words)]) for k in range(n_tok)]
            for i in range(n_msg)
        ]

        # Enc1: INDEP_CLITIC_ABBREV_RT
        ok1 = 0
        s1: list[str] = []
        for i, (p, ebs) in enumerate(zip(abbr_msgs, ebit_msgs)):
            bg_p = self.reorder_para_calibrated_bg(p, self.base.abbr_stem_cls, SEED + 100 + i)
            cbs = self._make_cbits(SEED + 200 + i, n_tok + 10, p_one=0.14)
            ct, used_c = self.enc_abbrev_indep_clitic(bg_p, ebs, cbs, SEED + 300 + i)
            if i == 0:
                s1 = [tok for ln in ct for tok in ln]
            for ln in ct:
                for tok in ln:
                    assert is_canon_a_clean(tok), f"CANON_A leak E1: {tok}"
            dp, deb, dcb = self.dec_abbrev_indep_clitic(ct)
            if dp == bg_p and deb == ebs and dcb == cbs[:used_c]:
                ok1 += 1
        assert ok1 == n_msg
        print(
            f"  {'INDEP_CLITIC_ABBREV_RT':<30}: {ok1}/{n_msg} EXACT RT | 0% CANON_A leak | "
            f"[LOSSY_ABBREV_BOUND on raw; RT on ~1,750 stems + 1-bit E + E-clitic] | sample={s1[:7]}"
        )

        # Enc2: INDEP_CLITIC_COMPOUND_LATIN_RT (100% LOSSLESS RAW 15th-c LATIN)
        ok2 = 0
        s2: list[str] = []
        for i, p in enumerate(raw_lat_msgs):
            bg_p = self.reorder_para_calibrated_bg(p, self.e2_cls, SEED + 400 + i)
            cbs = self._make_cbits(SEED + 500 + i, n_tok + 10, p_one=0.14)
            ct, used_c = self.enc_lossless_indep_clitic(bg_p, self.e2_w2me, self.e2_cls, cbs, SEED + 600 + i)
            if i == 0:
                s2 = [tok for ln in ct for tok in ln]
            for ln in ct:
                for tok in ln:
                    assert is_canon_a_clean(tok), f"CANON_A leak E2: {tok}"
            dp, dcb = self.dec_lossless_indep_clitic(ct, self.e2_me2w)
            if dp == bg_p and dcb == cbs[:used_c]:
                ok2 += 1
        assert ok2 == n_msg
        print(
            f"  {'INDEP_CLITIC_COMPOUND_LATIN_RT':<30}: {ok2}/{n_msg} EXACT RT | 0% CANON_A leak | "
            f"[100% LOSSLESS raw 15th-c Latin P+M+E + E-clitic] | sample={s2[:7]}"
        )

        # Enc3: INDEP_CLITIC_BEST_NONLATIN_RT (100% LOSSLESS RAW BEST NON-LATIN)
        ok3 = 0
        s3: list[str] = []
        for i, p in enumerate(raw_nl_msgs):
            bg_p = self.reorder_para_calibrated_bg(p, self.e3_cls, SEED + 700 + i)
            cbs = self._make_cbits(SEED + 800 + i, n_tok + 10, p_one=0.14)
            ct, used_c = self.enc_lossless_indep_clitic(bg_p, self.e3_w2me, self.e3_cls, cbs, SEED + 900 + i)
            if i == 0:
                s3 = [tok for ln in ct for tok in ln]
            for ln in ct:
                for tok in ln:
                    assert is_canon_a_clean(tok), f"CANON_A leak E3: {tok}"
            dp, dcb = self.dec_lossless_indep_clitic(ct, self.e3_me2w)
            if dp == bg_p and dcb == cbs[:used_c]:
                ok3 += 1
        assert ok3 == n_msg
        print(
            f"  {'INDEP_CLITIC_BEST_NONLATIN_RT':<30}: {ok3}/{n_msg} EXACT RT | 0% CANON_A leak | "
            f"[100% LOSSLESS raw {self.nonlat_name} ({self.nonlat_para_tag}) P+M+E + E-clitic] | sample={s3[:7]}"
        )

    def _shrink_para(self, para_lines: list[list[str]], keep_frac: float = 0.90) -> list[list[str]]:
        out: list[list[str]] = []
        for ln in para_lines:
            k = max(2, int(round(len(ln) * keep_frac))) if len(ln) >= 3 else len(ln)
            out.append(ln[:k])
        return out

    def generate_corpora(self) -> tuple[dict[str, dict[str, list[list[list[str]]]]], dict[str, dict[str, object]]]:
        corps: dict[str, dict[str, list[list[list[str]]]]] = {
            "INDEP_CLITIC_ABBREV_RT": {},
            "INDEP_CLITIC_COMPOUND_LATIN_RT": {},
            "INDEP_CLITIC_BEST_NONLATIN_RT": {},
        }
        sc1, sc2, sc3 = SEED + 10000, SEED + 20000, SEED + 30000
        for fol in sorted(self.b_by_fol):
            f1, f2, f3 = [], [], []
            for pi in range(len(self.b_by_fol[fol])):
                ap = self._shrink_para(self.base.abbr_prose_by_fol[fol][pi], keep_frac=0.90)
                rp = self._shrink_para(self.lat_prose_corp[fol][pi], keep_frac=0.90)
                b2 = self.base.bit2_by_fol[fol][pi]

                bg1 = self.reorder_para_calibrated_bg(ap, self.base.abbr_stem_cls, sc1 + 50000)
                cb1 = self._make_cbits(sc1 + 70000, sum(len(ln) for ln in bg1) + 10, p_one=0.14)
                c1, _ = self.enc_abbrev_indep_clitic(bg1, b2, cb1, sc1)
                f1.append(c1)

                bg2 = self.reorder_para_calibrated_bg(rp, self.e2_cls, sc2 + 50000)
                cb2 = self._make_cbits(sc2 + 70000, sum(len(ln) for ln in bg2) + 10, p_one=0.14)
                c2, _ = self.enc_lossless_indep_clitic(bg2, self.e2_w2me, self.e2_cls, cb2, sc2)
                f2.append(c2)

                sc1 += 1
                sc2 += 1

            for pi in range(len(self.nonlat_prose_corp[fol])):
                np_ = self._shrink_para(self.nonlat_prose_corp[fol][pi], keep_frac=0.90)
                bg3 = self.reorder_para_calibrated_bg(np_, self.e3_cls, sc3 + 50000)
                cb3 = self._make_cbits(sc3 + 70000, sum(len(ln) for ln in bg3) + 10, p_one=0.14)
                c3, _ = self.enc_lossless_indep_clitic(bg3, self.e3_w2me, self.e3_cls, cb3, sc3)
                f3.append(c3)
                sc3 += 1

            corps["INDEP_CLITIC_ABBREV_RT"][fol] = f1
            corps["INDEP_CLITIC_COMPOUND_LATIN_RT"][fol] = f2
            corps["INDEP_CLITIC_BEST_NONLATIN_RT"][fol] = f3

        stats: dict[str, dict[str, object]] = {}
        for nm, corp in corps.items():
            all_ws = [w for ps in corp.values() for p in ps for ln in p for w in ln]
            all_ms = {w9.core_canon(w) for w in all_ws}
            clit_pct = 100.0 * sum(1 for w in all_ws if w in CLITIC_SET) / max(1, len(all_ws))
            bare_pct = 100.0 * sum(1 for w in all_ws if w9.canon_pme_split(w, "CANON_A")[0] == "") / max(1, len(all_ws))
            aa_p, aba_p = w12.aa_aba_rates(corp)
            w2bg = w14.build_bg_map(corp, "broad")
            cnt_b = collections.Counter(w2bg[w] for w in all_ws)
            tot = max(1, len(all_ws))
            stats[nm] = {
                "tokens": len(all_ws),
                "vocab_types": len(set(all_ws)),
                "M_cores": len(all_ms),
                "bare_P_pct": round(bare_pct, 1),
                "clitic_pct": round(clit_pct, 1),
                "B/G/O": f"{100.0*cnt_b['B']/tot:.1f}/{100.0*cnt_b['G']/tot:.1f}/{100.0*cnt_b['O']/tot:.1f}",
                "AA_pct": round(aa_p, 2),
                "ABA_pct": round(aba_p, 2),
            }
        return corps, stats


def main() -> None:
    t0 = time.time()
    print("=== ASTROLAB LAB W17: HARD SEAM IN REGLUE_LRS, MULTILINGUAL BENCHMARK & INDEPENDENT-CLITIC WHEELS ===")
    w9.run_canonical_unit_tests()

    b_zl, meta_zl = w9.load_b_paras_and_meta("zl")
    b_it, meta_it = w9.load_b_paras_and_meta("it")
    lat_by_tr = w9.load_authentic_latin_by_treatise()
    lat_prose = w15.build_authentic_latin_prose_corpus(b_zl, meta_zl, lat_by_tr)

    reglue_lrs_zl, st_lz = w16.apply_reglue_counterfactual(b_zl, "REGLUE_LRS")
    reglue_lrs_it, st_li = w16.apply_reglue_counterfactual(b_it, "REGLUE_LRS")
    print(
        f"Loaded B_ZL={int(st_lz['n_orig'])}->REGLUE_LRS {int(st_lz['n_new'])} (-{st_lz['pct_reduced']:.1f}%), "
        f"B_IT={int(st_li['n_orig'])}->REGLUE_LRS {int(st_li['n_new'])} (-{st_li['pct_reduced']:.1f}%)",
        flush=True,
    )

    # ==================================================================================
    # PART 1A: HARD-SEAM 2x2 LENGTH MATRIX + IN-VOCAB / P-M-E + CLEAN ANCHORS
    # ==================================================================================
    dissect_reglue_lrs_2x2(reglue_lrs_zl, "REGLUE_LRS(CURRIER B ZL)")
    dissect_reglue_lrs_2x2(reglue_lrs_it, "REGLUE_LRS(CURRIER B IT)")
    test_reglue_invocab_and_morphology(b_zl, "CURRIER B ZL", n_null=100, seed=SEED + 10)
    test_reglue_invocab_and_morphology(b_it, "CURRIER B IT", n_null=100, seed=SEED + 20)
    audit_reglue_on_clean_anchors(b_zl, b_it)
    print(f"  [Part 1A finished at {time.time() - t0:.1f}s]", flush=True)

    # ==================================================================================
    # PART 1B: MULTILINGUAL HISTORICAL CLEARTEXT BENCHMARK
    # ==================================================================================
    _, best_nl_name, best_nl_path = run_part1b_multilingual_benchmark(
        b_zl, b_it, reglue_lrs_zl, reglue_lrs_it, lat_prose
    )
    print(f"  [Part 1B finished at {time.time() - t0:.1f}s | Selected Part 2.3 non-Latin: {best_nl_name}]", flush=True)

    # ==================================================================================
    # PART 2: 3 STRICTLY REVERSIBLE (200/200 RT, ZERO SAT) INDEPENDENT-CLITIC WHEELS
    # ==================================================================================
    lab = W17IndepCliticLab(b_zl, meta_zl, lat_by_tr, lat_prose, best_nl_name, best_nl_path)
    print(
        f"\nPart 2 Independent-Clitic Banks (0 homophones, 0 overlap with {sorted(CLITIC_SET)}):\n"
        f"  Clean cores: Bench={len(lab.b_cores)}, Gallows={len(lab.g_cores)}, Other={len(lab.o_cores)} | "
        f"Enc1 stems={len(lab.e1_s2ms)} | Enc2 raw Latin words={len(lab.e2_w2me)} | "
        f"Enc3 raw {best_nl_name} words={len(lab.e3_w2me)}",
        flush=True,
    )
    lab.verify_rt(n_msg=200)
    syn_models, syn_stats = lab.generate_corpora()
    for nm in ("INDEP_CLITIC_ABBREV_RT", "INDEP_CLITIC_COMPOUND_LATIN_RT", "INDEP_CLITIC_BEST_NONLATIN_RT"):
        print(f"  Generated {nm:<30}: {syn_stats[nm]}", flush=True)

    eval_corpora = (
        ("REAL_CURRIER_B_ZL", b_zl, meta_zl),
        ("REAL_CURRIER_B_IT", b_it, meta_it),
        ("REGLUE_LRS_ZL", reglue_lrs_zl, meta_zl),
        ("INDEP_CLITIC_ABBREV_RT", syn_models["INDEP_CLITIC_ABBREV_RT"], meta_zl),
        ("INDEP_CLITIC_COMPOUND_LATIN_RT", syn_models["INDEP_CLITIC_COMPOUND_LATIN_RT"], meta_zl),
        ("INDEP_CLITIC_BEST_NONLATIN_RT", syn_models["INDEP_CLITIC_BEST_NONLATIN_RT"], meta_zl),
    )

    print("\n=== SCORECARD 1: 13 SCALAR WALLS, CRYPTANALYTIC & RAW/CENTERED BG_r(L1..L6) ===", flush=True)
    for cname, corp, _ in eval_corpora:
        res_s = w12.compute_part1a_quick_metrics(corp, cname, n_perm_9w=3)
        for mode in ("strict", "broad"):
            w2c = w14.build_bg_map(corp, mode)
            bg = w15.eval_lag16_with_shuffle_null(corp, w2c, body_only=True, compressed_bg=False, n_rep=25, seed=SEED + 800)
            raw_s = ",".join(f"{bg[k]['r_raw']:+.3f}" for k in LAGS)
            cen_s = ",".join(f"{bg[k]['net_cen']:+.3f}" for k in LAGS)
            print(f"    -> {cname:<30} [{mode.upper():6s}] BG_raw(1..6)={raw_s} | BG_netCen(1..6)={cen_s}")
        grad_b = w15.positional_bg_gradient(corp, w14.build_bg_map(corp, "broad"))
        grad_s = "/".join(f"{x:.1f}%" for x in grad_b)
        print(
            f"    -> {cname:<30} | dH(P|M-1)={res_s['dh_pm']:+5.1f}mb | AA={res_s['aa']:.2f}% ABA={res_s['aba']:.2f}% | "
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
        n_p = 100 if cname.startswith("REGLUE_") else 150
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
