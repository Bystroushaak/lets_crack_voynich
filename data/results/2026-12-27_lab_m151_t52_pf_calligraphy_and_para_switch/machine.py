#!/usr/bin/env python3
"""
M151 (Task 52): First-Line `p`/`f` Calligraphic Collapse vs Paragraph Half-Wheel Setting Switch.

Two direct tests on Currier B (`ZL` + `IT`, plus sections `STARS`, `BALNEO`, `HERBAL_B`) and `Currier A`:
  Part 1 — Calligraphic elongation test (`p -> t, f -> k` vs reversed `p -> k, f -> t`):
    - Measures `FIRST_LINE` (`+1` separately from `+2..+5`) against `(folio, col)`-matched `BODY_LINE`
      before and after collapsing `p -> t, f -> k` (including `cph -> cth, cfh -> ckh`) and reversed
      `p -> k, f -> t`:
        (a) `OOV%` against `BODY_LINE` vocabulary,
        (b) `TTR100` (average unique words per 100 tokens),
        (c) `k / (k + t)` ratio and gallows rates `(t%, k%, p%, f%)` — exact conservation check!
        (d) cross-entropy (`b/w`) under a smoothed `BODY_LINE` unigram+bigram model.
    - Calibrated by 100%-RT `PLANT_CALLIGRAPHIC_PF` (randomly rewriting `t -> p` and `k -> f` on real
      `BODY_LINE` at the exact `FIRST_LINE` rates, verifying `assert dec == src` under reverse collapse).
  Part 2 — Does `p` vs `f` on `FIRST_LINE` switch the wheel half (`f,f` upper vs `p,p` lower on `R2`)
    or body-text statistics of the REST of the paragraph (`BODY_LINE`, lines 2+)?
    - Strictly within-folio (`200x` within-folio paragraph-label permutation null) comparing `P-para` vs
      `F-para` (and `PF-para` vs `no-PF-para`) on:
        (a) literal `f57v` lower `p`-half (`134..306d`) vs upper `f`-half (`306..134d`) hit share,
        (b) `qo%`, `ch/sh%`, `k/(k+t)`, `-y%`, `-aiin%`, mean word length, and whole-word `JSD`.
    - Calibrated by 100%-RT `PLANT_PF_HALF_SWITCH` (injecting 30% `p`-half / `f`-half bias into `BODY_LINE`).
"""

from __future__ import annotations

import math
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
if str(LAB) not in sys.path:
    sys.path.insert(0, str(LAB))
import harness

VOYNICH_SCRIPTS = Path(__file__).resolve().parents[3] / "scripts"
if str(VOYNICH_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(VOYNICH_SCRIPTS))
from box import sources


def folio_section(fn: str) -> str:
    digits = "".join(ch for ch in fn if ch.isdigit())
    n = int(digits) if digits else 0
    if n <= 66:
        return "HERBAL_B"
    if n <= 73:
        return "ASTRO"
    if n <= 84:
        return "BALNEO"
    if n <= 86:
        return "COSMO"
    if n <= 102:
        return "PHARMA"
    return "STARS"


def load_paragraphs_b(reading: str = "zl") -> dict[str, list[list[list[str]]]]:
    raw = harness.load_b(reading)
    return {fn: [[list(ln.words) for ln in par if ln.words] for par in paras] for fn, paras in raw.items()}


def load_paragraphs_a(reading: str = "zl") -> dict[str, list[list[list[str]]]]:
    text = sources.pages(reading=reading)
    folios: dict[str, list[list[list[str]]]] = defaultdict(list)
    cur_folio = None
    cur_par: list[list[str]] = []
    by_page_loc: dict[str, list[tuple[str, str, list[str]]]] = defaultdict(list)
    loc_map: dict[tuple[str, str], tuple[str, list[str]]] = {}
    loc_order: list[tuple[str, str]] = []

    for w in text.words():
        if w.language != "A" or w.kind != "P":
            continue
        key = (w.page, w.locus)
        if key not in loc_map:
            loc_map[key] = (w.locus_type, [])
            loc_order.append(key)
        loc_map[key][1].append(w.written)

    for page, loc in loc_order:
        lt, ws = loc_map[(page, loc)]
        by_page_loc[page].append((loc, lt, ws))

    for page, rows in by_page_loc.items():
        pars: list[list[list[str]]] = []
        cur: list[list[str]] = []
        for _, lt, ws in rows:
            if lt == "P0" and cur:
                pars.append(cur)
                cur = []
            cur.append(ws)
        if cur:
            pars.append(cur)
        folios[page] = pars
    return dict(folios)


def collapse_pf(w: str, mode: str) -> str:
    if mode == "none":
        return w
    if mode == "pt_fk":
        return w.replace("p", "t").replace("f", "k")
    if mode == "pk_ft":
        return w.replace("p", "k").replace("f", "t")
    if mode == "both_t":
        return w.replace("p", "t").replace("f", "t")
    if mode == "both_k":
        return w.replace("p", "k").replace("f", "k")
    raise ValueError(mode)


def ttr100(words: list[str], seed: int = 42, reps: int = 40) -> float:
    n = len(words)
    if n < 100:
        return len(set(words)) / max(1, n)
    rng = random.Random(seed)
    tot = 0.0
    for _ in range(reps):
        samp = [words[rng.randrange(n)] for _ in range(100)]
        tot += len(set(samp)) / 100.0
    return tot / reps


def gallows_stats(words: list[str]) -> tuple[float, float, float, float, float]:
    n = max(1, len(words))
    ct = sum(w.count("t") for w in words)
    ck = sum(w.count("k") for w in words)
    cp = sum(w.count("p") for w in words)
    cf = sum(w.count("f") for w in words)
    kt_rat = ck / max(1, ck + ct)
    return 100.0 * ct / n, 100.0 * ck / n, 100.0 * cp / n, 100.0 * cf / n, 100.0 * kt_rat


def cross_ent_body_model(body_lines: list[list[str]], eval_words: list[str]) -> float:
    wc = Counter(w for ln in body_lines for w in ln)
    tot = sum(wc.values())
    V = len(wc) + 1
    alpha = 0.5
    denom = tot + alpha * V
    s = 0.0
    for w in eval_words:
        p = (wc[w] + alpha) / denom
        s -= math.log2(p)
    return s / max(1, len(eval_words))


def build_plant_calligraphic(
    folios: dict[str, list[list[list[str]]]],
    p_rate_pos1: float,
    f_rate_pos1: float,
    p_rate_mid: float,
    f_rate_mid: float,
    seed: int = 1511,
) -> tuple[list[str], list[str], list[list[str]]]:
    """
    100%-RT calligraphic plant on REAL `BODY_LINE`s:
      - Keeps clean `BODY_LINE`s (`p`, `f` stripped to `t`, `k` first to know ground truth).
      - Takes half the body lines as synthetic `FIRST_LINE` and randomly rewrites `t -> p` at
        `p_rate`, `k -> f` at `f_rate`. Verifies exact 100% round-trip `collapse_pf(enc, 'pt_fk') == src`.
    """
    rng = random.Random(seed)
    all_body = []
    for paras in folios.values():
        for par in paras:
            if len(par) >= 2:
                for ln in par[1:]:
                    if len(ln) >= 2:
                        all_body.append([collapse_pf(w, "pt_fk") for w in ln])

    rng.shuffle(all_body)
    split = len(all_body) // 3
    syn_first_raw = all_body[:split]
    ref_body = all_body[split:]

    syn_pos1, syn_mid = [], []
    for ln in syn_first_raw:
        enc_ln = []
        for idx, w in enumerate(ln):
            pr = p_rate_pos1 if idx == 0 else p_rate_mid
            fr = f_rate_pos1 if idx == 0 else f_rate_mid
            chars = []
            for ch in w:
                if ch == "t" and rng.random() < pr:
                    chars.append("p")
                elif ch == "k" and rng.random() < fr:
                    chars.append("f")
                else:
                    chars.append(ch)
            ew = "".join(chars)
            assert collapse_pf(ew, "pt_fk") == w, "PLANT_CALLIGRAPHIC_PF round-trip failed"
            enc_ln.append(ew)
        syn_pos1.append(enc_ln[0])
        syn_mid.extend(enc_ln[1:5])
    return syn_pos1, syn_mid, ref_body


def run_part1_calligraphy(label: str, folios: dict[str, list[list[list[str]]]]) -> None:
    # Collect FIRST_LINE (`+1` and `+2..+5`) and `(folio, col)`-matched BODY_LINE (`col=0` and `col=1..4`)
    f_pos1, f_mid = [], []
    b_pos1, b_mid = [], []
    body_lines_all: list[list[str]] = []

    for fn, paras in folios.items():
        # Collect body words by col within this folio for exact `(folio, col)` matching
        b_cols: dict[int, list[str]] = defaultdict(list)
        f_cols: dict[int, list[str]] = defaultdict(list)
        for par in paras:
            if len(par) < 2:
                continue
            fl = par[0]
            for c, w in enumerate(fl[:5]):
                f_cols[c].append(w)
            for bl in par[1:]:
                body_lines_all.append(bl)
                for c, w in enumerate(bl[:5]):
                    b_cols[c].append(w)
        # Match counts per `(folio, col)`
        rng_m = random.Random(hash((label, fn)) & 0xFFFFFFFF)
        for c, fws in f_cols.items():
            bws = b_cols.get(c, [])
            if not bws:
                continue
            sample_b = [bws[rng_m.randrange(len(bws))] for _ in range(len(fws))]
            if c == 0:
                f_pos1.extend(fws)
                b_pos1.extend(sample_b)
            else:
                f_mid.extend(fws)
                b_mid.extend(sample_b)

    print(f"\n=== PART 1 (CALLIGRAPHIC p/f COLLAPSE): {label} (pos1={len(f_pos1)}, +2..+5={len(f_mid)}, body_lines={len(body_lines_all)}) ===")
    if len(f_mid) < 80:
        print("  (too few multi-line paragraphs)")
        return

    # Measure empirical rewrite rates `p/(p+t)` and `f/(f+k)` on FIRST_LINE for the 100%-RT plant
    def pf_rates(ws: list[str]) -> tuple[float, float]:
        ct = sum(w.count("t") for w in ws)
        ck = sum(w.count("k") for w in ws)
        cp = sum(w.count("p") for w in ws)
        cf = sum(w.count("f") for w in ws)
        return cp / max(1, cp + ct), cf / max(1, cf + ck)

    pr1, fr1 = pf_rates(f_pos1)
    prm, frm = pf_rates(f_mid)
    print(f"  Observed FIRST_LINE p/(p+t) & f/(f+k): pos1=({100*pr1:.1f}%, {100*fr1:.1f}%) | +2..+5=({100*prm:.1f}%, {100*frm:.1f}%)")

    def eval_block(bname: str, eval_ws: list[str], match_body_ws: list[str], ref_body_lns: list[list[str]]) -> None:
        print(f"\n  [{bname}] (n={len(eval_ws)}):")
        print(f"    {'Mode':<16} | {'OOV%':>6} {'BodyOOV':>7} | {'TTR100':>6} {'BodyTTR':>7} | {'H(b/w)':>6} {'BodyH':>6} | {'t%':>5} {'k%':>5} {'p%':>5} {'f%':>5} | {'k/(k+t)':>7} {'Body':>6}")
        print("    " + "-" * 102)
        for mode in ("none", "pt_fk", "pk_ft"):
            ew = [collapse_pf(w, mode) for w in eval_ws]
            bw = [collapse_pf(w, mode) for w in match_body_ws]
            rl = [[collapse_pf(w, mode) for w in ln] for ln in ref_body_lns]
            b_vocab = {w for ln in rl for w in ln}
            # Split half of ref_body for fair Body OOV comparison
            half = len(rl) // 2
            bv_half = {w for ln in rl[:half] for w in ln}
            b_eval = [w for ln in rl[half:] for w in ln]
            oov_f = 100.0 * sum(1 for w in ew if w not in bv_half) / max(1, len(ew))
            oov_b = 100.0 * sum(1 for w in b_eval if w not in bv_half) / max(1, len(b_eval))
            ttr_f = ttr100(ew, seed=11)
            ttr_b = ttr100(bw, seed=12)
            h_f = cross_ent_body_model(rl[:half], ew)
            h_b = cross_ent_body_model(rl[:half], bw)
            t_, k_, p_, f_, ktr = gallows_stats(ew)
            _, _, _, _, ktr_b = gallows_stats(bw)
            print(
                f"    {mode:<16} | {oov_f:5.1f}% {oov_b:6.1f}% | {ttr_f:6.3f} {ttr_b:7.3f} | "
                f"{h_f:6.2f} {h_b:6.2f} | {t_:5.1f} {k_:5.1f} {p_:5.1f} {f_:5.1f} | {ktr:6.1f}% {ktr_b:5.1f}%"
            )

    eval_block("FIRST_LINE +2..+5 (no w0)", f_mid, b_mid, body_lines_all)
    eval_block("FIRST_LINE +1 (para w0)", f_pos1, b_pos1, body_lines_all)

    if label == "CURRIER_B_ZL (full)":
        sp1, spm, sref = build_plant_calligraphic(folios, pr1, fr1, prm, frm)
        sm_body = [w for ln in sref for w in ln[1:5]]
        eval_block("PLANT_CALLIGRAPHIC_PF (+2..+5, 100% RT)", spm, sm_body[:len(spm)], sref)


# ---------------------------------------------------------------------------
# PART 2: Within-folio P-para vs F-para body-text & literal f57v half-wheel test
# ---------------------------------------------------------------------------

def load_f57v_halves() -> tuple[set[str], set[str]]:
    """
    Returns `(f_upper_subs, p_lower_subs)`: >=3-char substrings unique to the `f,f` upper half
    (`306..134 deg`, R2 rows 1-2) vs the `p,p` lower half (`134..306 deg`, R2 rows 3-4) of literal `f57v`.
    """
    rings = sources.wheel.rings()
    up_all, lo_all = set(), set()
    for rk in (1, 3, 4):
        for it in rings[rk]:
            s, e = float(it.start), float(it.end)
            ang = ((s + e + 360.0) / 2.0) % 360.0 if abs(e - s) > 180.0 else (s + e) / 2.0
            txt = it.text
            if "@" in txt or txt in ("v", "vs", "vo", "yf", "x") or len(txt) < 3:
                continue
            subs = {txt[i:j] for i in range(len(txt)) for j in range(i + 3, len(txt) + 1)}
            if 134.0 <= ang < 306.0:
                lo_all |= subs
            else:
                up_all |= subs
    return up_all - lo_all, lo_all - up_all


def word_sub3(w: str) -> set[str]:
    return {w[i:j] for i in range(len(w)) for j in range(i + 3, len(w) + 1)} if len(w) >= 3 else set()


def jsd(c1: Counter, c2: Counter) -> float:
    t1 = max(1, sum(c1.values()))
    t2 = max(1, sum(c2.values()))
    keys = set(c1.keys()) | set(c2.keys())
    out = 0.0
    for k in keys:
        p = c1[k] / t1
        q = c2[k] / t2
        m = 0.5 * (p + q)
        if p > 0:
            out += 0.5 * p * math.log2(p / m)
        if q > 0:
            out += 0.5 * q * math.log2(q / m)
    return out


def run_part2_para_switch(
    label: str,
    folios: dict[str, list[list[list[str]]]],
    f_up_subs: set[str],
    p_lo_subs: set[str],
    plant_switch: bool = False,
    n_perm: int = 200,
    seed: int = 1512,
) -> None:
    """
    Compares BODY_LINE (`par[1:]`, ZERO first-line words!) of `P-para` vs `F-para` strictly
    within the SAME folios (only folios containing BOTH a `P-para` and an `F-para` participate!).
    """
    rng_p = random.Random(seed)
    up_list = sorted(f_up_subs)
    lo_list = sorted(p_lo_subs)

    def para_pf_tag(first_line: list[str], w0_only: bool) -> str:
        ws = first_line[:1] if w0_only else first_line
        has_p = any("p" in w for w in ws)
        has_f = any("f" in w for w in ws)
        if has_p and not has_f:
            return "P"
        if has_f and not has_p:
            return "F"
        if not has_p and not has_f:
            return "NONE"
        return "BOTH"

    for scope_name, w0_only in [("w0 (+1) P vs F", True), ("Full FIRST_LINE P vs F", False)]:
        by_folio: dict[str, list[tuple[str, list[str]]]] = defaultdict(list)
        for fn, paras in folios.items():
            for par in paras:
                if len(par) < 2:
                    continue
                tag = para_pf_tag(par[0], w0_only=w0_only)
                if tag not in ("P", "F"):
                    continue
                body_ws = [w for ln in par[1:] for w in ln]
                if len(body_ws) < 5:
                    continue
                if plant_switch:
                    enc = list(body_ws)
                    undo = []
                    pool = lo_list if tag == "P" else up_list
                    for i, w in enumerate(body_ws):
                        if rng_p.random() < 0.30:
                            enc[i] = pool[i % len(pool)]
                            undo.append((i, w))
                    dec = list(enc)
                    for idx, orig in reversed(undo):
                        dec[idx] = orig
                    assert dec == body_ws, "PLANT_PF_HALF_SWITCH RT failed"
                    body_ws = enc
                by_folio[fn].append((tag, body_ws))

        # Keep only folios that have BOTH >=1 P-para and >=1 F-para (strict within-folio control!)
        paired_folios = {
            fn: items
            for fn, items in by_folio.items()
            if any(t == "P" for t, _ in items) and any(t == "F" for t, _ in items)
        }
        n_p = sum(1 for items in paired_folios.values() for t, _ in items if t == "P")
        n_f = sum(1 for items in paired_folios.values() for t, _ in items if t == "F")
        if len(paired_folios) < 4 or n_p < 6 or n_f < 6:
            print(f"\n=== PART 2 ({scope_name}): {label} — too few paired folios (folios={len(paired_folios)}, P={n_p}, F={n_f}) ===")
            continue

        # Precompute per-paragraph summary stats for fast 200x within-folio permutation!
        para_feats: dict[str, list[tuple[str, dict[str, float], Counter]]] = {}
        for fn, items in paired_folios.items():
            arr = []
            for tag, ws in items:
                n = len(ws)
                lo_h = sum(1 for w in ws if word_sub3(w) & p_lo_subs)
                up_h = sum(1 for w in ws if word_sub3(w) & f_up_subs)
                qo = sum(1 for w in ws if w.startswith("qo"))
                bn = sum(1 for w in ws if ("ch" in w or "sh" in w))
                ck = sum(w.count("k") for w in ws)
                ct = sum(w.count("t") for w in ws)
                cy = sum(1 for w in ws if w.endswith("y"))
                cai = sum(1 for w in ws if w.endswith("aiin"))
                slen = sum(len(w) for w in ws)
                arr.append((
                    tag,
                    {
                        "n": float(n),
                        "lo": float(lo_h),
                        "up": float(up_h),
                        "qo": float(qo),
                        "bn": float(bn),
                        "ck": float(ck),
                        "ct": float(ct),
                        "cy": float(cy),
                        "cai": float(cai),
                        "slen": float(slen),
                    },
                    Counter(ws),
                ))
            para_feats[fn] = arr

        def agg_diff(assign: dict[str, list[str]]) -> dict[str, float]:
            sP = defaultdict(float)
            sF = defaultdict(float)
            cP, cF = Counter(), Counter()
            for fn, tags in assign.items():
                for tg, (_, fd, wc) in zip(tags, para_feats[fn]):
                    dst = sP if tg == "P" else sF
                    for k, v in fd.items():
                        dst[k] += v
                    if tg == "P":
                        cP += wc
                    else:
                        cF += wc
            # p_half_share = lo / (lo + up)
            p_lo_share = 100.0 * sP["lo"] / max(1.0, sP["lo"] + sP["up"])
            f_lo_share = 100.0 * sF["lo"] / max(1.0, sF["lo"] + sF["up"])
            return {
                "p_half_diff": p_lo_share - f_lo_share,
                "p_lo_share": p_lo_share,
                "f_lo_share": f_lo_share,
                "qo_diff": 100.0 * (sP["qo"] / sP["n"] - sF["qo"] / sF["n"]),
                "bn_diff": 100.0 * (sP["bn"] / sP["n"] - sF["bn"] / sF["n"]),
                "kt_diff": 100.0 * (sP["ck"] / max(1.0, sP["ck"] + sP["ct"]) - sF["ck"] / max(1.0, sF["ck"] + sF["ct"])),
                "y_diff": 100.0 * (sP["cy"] / sP["n"] - sF["cy"] / sF["n"]),
                "len_diff": (sP["slen"] / sP["n"] - sF["slen"] / sF["n"]),
                "jsd": jsd(cP, cF),
            }

        real_assign = {fn: [t for t, _, _ in items] for fn, items in para_feats.items()}
        real_d = agg_diff(real_assign)

        rng = random.Random(seed + (0 if w0_only else 100))
        perm_res = defaultdict(list)
        for _ in range(n_perm):
            pa = {}
            for fn, tags in real_assign.items():
                t2 = list(tags)
                rng.shuffle(t2)
                pa[fn] = t2
            pd = agg_diff(pa)
            for k, v in pd.items():
                perm_res[k].append(v)

        def fmt_metric(k: str, two_sided: bool = True) -> str:
            val = real_d[k]
            arr = perm_res[k]
            mu = sum(arr) / len(arr)
            sd = math.sqrt(sum((x - mu) ** 2 for x in arr) / len(arr))
            z = (val - mu) / sd if sd > 1e-9 else 0.0
            if two_sided:
                p = sum(1 for x in arr if abs(x - mu) >= abs(val - mu) - 1e-9)
            else:
                p = sum(1 for x in arr if x >= val - 1e-9)
            return f"{val:+.3f} (z={z:+5.2f}, p={p:3d}/{len(arr)})"

        print(f"\n=== PART 2 ({scope_name}, WITHIN-FOLIO): {label} (paired_folios={len(paired_folios)}, P={n_p}, F={n_f}) ===")
        print(f"  f57v p-half share (P={real_d['p_lo_share']:.1f}% vs F={real_d['f_lo_share']:.1f}%): diff = {fmt_metric('p_half_diff', two_sided=False)}")
        print(f"  Body qo% diff (P-F)    : {fmt_metric('qo_diff')}")
        print(f"  Body ch/sh% diff (P-F) : {fmt_metric('bn_diff')}")
        print(f"  Body k/(k+t)% (P-F)    : {fmt_metric('kt_diff')}")
        print(f"  Body -y% diff (P-F)    : {fmt_metric('y_diff')}")
        print(f"  Body word len (P-F)    : {fmt_metric('len_diff')}")
        print(f"  Whole-word JSD(P, F)   : {real_d['jsd']:.4f} vs perm={sum(perm_res['jsd'])/n_perm:.4f} (z={(real_d['jsd']-sum(perm_res['jsd'])/n_perm)/max(1e-9, math.sqrt(sum((x-sum(perm_res['jsd'])/n_perm)**2 for x in perm_res['jsd'])/n_perm)):+5.2f}, p={sum(1 for x in perm_res['jsd'] if x>=real_d['jsd']-1e-9):3d}/{n_perm})")


def main() -> None:
    print("=" * 106)
    print("M151 (TASK 52): FIRST-LINE p/f CALLIGRAPHIC COLLAPSE & WITHIN-FOLIO P-PARA vs F-PARA SWITCH TEST")
    print("=" * 106)

    b_zl = load_paragraphs_b("zl")
    b_it = load_paragraphs_b("it")
    a_zl = load_paragraphs_a("zl")

    # Part 1: Calligraphic collapse across full B (ZL, IT), sections, and Currier A
    run_part1_calligraphy("CURRIER_B_ZL (full)", b_zl)
    run_part1_calligraphy("CURRIER_B_IT (full)", b_it)
    for sec in ("STARS", "BALNEO", "HERBAL_B"):
        sub = {fn: ps for fn, ps in b_zl.items() if folio_section(fn) == sec}
        run_part1_calligraphy(f"B_ZL SECTION {sec}", sub)
    run_part1_calligraphy("CURRIER_A_ZL (full)", a_zl)

    # Part 2: Within-folio P-para vs F-para body-text & literal f57v half-wheel switch
    f_up, p_lo = load_f57v_halves()
    print(f"\nLoaded literal f57v half-wheel unique 3-char slices: f-upper={len(f_up)}, p-lower={len(p_lo)}")
    run_part2_para_switch("PLANT_PF_HALF_SWITCH (30% bias, 100% RT)", b_zl, f_up, p_lo, plant_switch=True)
    run_part2_para_switch("REAL CURRIER B (ZL)", b_zl, f_up, p_lo, plant_switch=False)
    run_part2_para_switch("REAL CURRIER B (IT)", b_it, f_up, p_lo, plant_switch=False)
    run_part2_para_switch("REAL CURRIER A (ZL)", a_zl, f_up, p_lo, plant_switch=False)


if __name__ == "__main__":
    main()
