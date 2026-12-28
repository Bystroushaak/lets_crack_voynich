#!/usr/bin/env python3
"""
M142: Paragraph Opening (`+1..+5`) & Closing (`-5..-1`) Cadence in Currier B (`ZL` + `IT`)
vs 5 Authentic 15th-Century Medical / Recipe Corpora (`Trotula`, `Viterbo`, `Aldobrandino`,
`Bartholomaus`, `Old Czech Gynaecology`).

Questions answered:
  1. Does Currier B have a mirrored OPENING ramp (`+1..+5`) beyond `w0` (`+1`), once matched
     strictly by `(folio, col)`?
  2. Does the 4-word two-stage CLOSING cadence (`M141`: `-4..-2` short coreless `ol/al`, `-1`
     longer `ch/sh`/`-m`/`ol/al` final word) differ between short paragraphs (`<=3` lines,
     recipes) vs long paragraphs (`>=5` lines, prose)?
  3. What exact words, prefixes, endings, and `(-2, -1)` coarse morphological templates are
     enriched at `-4..-1` and `+1..+3`? Does opening type (`+1`) pair with closing type (`-1`)?
  4. Direct side-by-side comparison against 5 real medieval medical/recipe books: do authentic
     medieval recipes show B's exact signature (`len` dip at `-3` -> jump `+0.5` char at `-1`,
     diversity `TTR100` JUMPING UP `+8 sigma` at `-1`, monotonic drop of top prefix across `-4..-1`)?
"""

from __future__ import annotations

import math
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
if str(LAB) not in sys.path:
    sys.path.insert(0, str(LAB))
import harness
import probes


def end4(w: str) -> int:
    c = w[-1]
    if c == "y":
        return 0
    if c in ("n", "m"):
        return 1
    if c in ("l", "r"):
        return 2
    return 3


def has_bench(w: str) -> int:
    return 1 if ("ch" in w or "sh" in w) else 0


def has_core(w: str) -> int:
    _, m, _ = probes.pme_split(w)
    return 1 if any(g in m for g in ("k", "t", "p", "f", "ch", "sh")) else 0


def is_q(w: str) -> int:
    return 1 if w.startswith("q") else 0


def is_pf(w: str) -> int:
    return 1 if ("p" in w or "f" in w) else 0


def is_ol_al(w: str) -> int:
    return 1 if w.startswith(("ol", "al", "or", "ar")) else 0


def is_m_end(w: str) -> int:
    return 1 if w.endswith("m") else 0


def coarse_morph(w: str) -> str:
    if is_m_end(w):
        return "END_M"
    if is_q(w):
        return "Q_PREF"
    if is_ol_al(w):
        return "OL_AL"
    if has_bench(w):
        return "BENCH"
    if not has_core(w):
        return "CORELESS"
    return "OTHER_CORE"


def load_b_paras(reading: str) -> dict[str, list[list[list[str]]]]:
    raw = harness.load_b(reading, min_words=1)
    return {
        fn: [[list(ln.words) for ln in par if ln.words] for par in ps]
        for fn, ps in raw.items()
    }


def ttr_k(words: list[str], k: int = 100, rng: random.Random | None = None) -> float:
    if len(words) < k:
        return 100.0 * len(set(words)) / max(1, len(words))
    r = rng or random.Random(142)
    vals = [100.0 * len(set(r.sample(words, k))) / k for _ in range(30)]
    return sum(vals) / len(vals)


# ---------------------------------------------------------------------------
# PART 1: Mirrored Opening Ramp (`+1..+5` vs col-matched BODY_LINE null!)
# ---------------------------------------------------------------------------

def eval_opening_ramp(name: str, folios: dict[str, list[list[list[str]]]], n_null: int = 100, seed: int = 1421) -> None:
    """
    Compare words `+1, +2, +3, +4, +5` of `FIRST_LINE` of each paragraph against `100x`
    exact `(folio, col)`-matched `BODY_LINE` words (`li >= 1`, `li < len(par)-1`)!
    """
    rng = random.Random(seed)
    body_fc: dict[tuple[str, int], list[str]] = defaultdict(list)
    body_c: dict[int, list[str]] = defaultdict(list)
    open_by_k: dict[int, list[tuple[str, str]]] = defaultdict(list)

    for fn, paras in folios.items():
        for par in paras:
            if not par:
                continue
            ln0 = par[0]
            for ci in range(min(5, len(ln0))):
                open_by_k[ci + 1].append((fn, ln0[ci]))
            for li in range(1, max(1, len(par) - 1)):
                ln = par[li]
                for ci in range(min(5, len(ln))):
                    body_fc[(fn, ci)].append(ln[ci])
                    body_c[ci].append(ln[ci])

    feats = [
        ("q%", lambda ws: 100.0 * sum(is_q(w) for w in ws) / len(ws)),
        ("p/f%", lambda ws: 100.0 * sum(is_pf(w) for w in ws) / len(ws)),
        ("ol/al%", lambda ws: 100.0 * sum(is_ol_al(w) for w in ws) / len(ws)),
        ("core%", lambda ws: 100.0 * sum(has_core(w) for w in ws) / len(ws)),
        ("ch/sh%", lambda ws: 100.0 * sum(has_bench(w) for w in ws) / len(ws)),
        ("len", lambda ws: sum(len(w) for w in ws) / len(ws)),
        ("TTR100", lambda ws: ttr_k(ws, 100)),
    ]

    print(f"\n=== {name}: OPENING RAMP `+1..+5` (`FIRST_LINE` vs `100x` `(folio, col)`-matched `BODY_LINE`) ===")
    hdr = f"{'Pos':<4} {'N':>4} | " + " | ".join(f"{fnm:>12}" for fnm, _ in feats)
    print(hdr)
    print("-" * len(hdr))
    for k in (1, 2, 3, 4, 5):
        sub = open_by_k[k]
        ci = k - 1
        obs_ws = [w for _, w in sub]
        null_draws = [
            [rng.choice(body_fc.get((fn, ci)) or body_c[ci]) for fn, _ in sub]
            for _ in range(n_null)
        ]
        cols = []
        for fnm, ffn in feats:
            ov = ffn(obs_ws)
            nvs = [ffn(nw) for nw in null_draws]
            mu = sum(nvs) / len(nvs)
            sd = math.sqrt(sum((x - mu) ** 2 for x in nvs) / max(1, len(nvs) - 1))
            z = (ov - mu) / max(1e-9, sd)
            cols.append(f"{ov:5.1f}({z:+4.1f})")
        print(f"+{k:<3} {len(sub):4d} | " + " | ".join(f"{c:>12}" for c in cols))


# ---------------------------------------------------------------------------
# PART 2: Short vs Long Paragraphs, Top Enriched Closing Words/Templates, Open<->Close Pairing
# ---------------------------------------------------------------------------

def eval_closing_anatomy(name: str, folios: dict[str, list[list[list[str]]]], n_null: int = 100, seed: int = 1422) -> None:
    rng = random.Random(seed)
    # Build interior pool (folio, prev_end4, prev_bench)
    by_f_ctx: dict[tuple[str, int, int], list[str]] = defaultdict(list)
    by_ctx: dict[tuple[int, int], list[str]] = defaultdict(list)
    int_words: list[str] = []
    int_bigrams: Counter[tuple[str, str]] = Counter()
    int_words_c: Counter[str] = Counter()

    for fn, paras in folios.items():
        for par in paras:
            flat = [(li, ci, len(ln), w) for li, ln in enumerate(par) for ci, w in enumerate(ln)]
            n_par = len(flat)
            for idx, (li, ci, llen, w) in enumerate(flat):
                if n_par - idx <= 5 or ci < 2 or ci == llen - 1:
                    continue
                pw = par[li][ci - 1]
                ctx = (end4(pw), has_bench(pw))
                by_f_ctx[(fn, ctx[0], ctx[1])].append(w)
                by_ctx[ctx].append(w)
                int_words.append(w)
                int_words_c[w] += 1
                if ci >= 3:
                    int_bigrams[(coarse_morph(par[li][ci - 1]), coarse_morph(w))] += 1

    # 2A. Short (<=3 lines) vs Long (>=5 lines) paragraph closing ramp on `LAST_LINE (col >= 2)`
    print(f"\n=== {name}: CLOSING CADENCE BY PARAGRAPH LENGTH (`SHORT <=3 ln` vs `LONG >=5 ln`, `col >= 2`) ===")
    print(f"{'Group':<12} {'Pos':<4} {'N':>4} | {'q% (z)':>12} | {'ol/al% (z)':>12} | {'core% (z)':>12} | {'-m% (z)':>12} | {'len (z)':>12} | {'TTR100 (z)':>12}")
    print("-" * 108)
    for glbl, pred in (("SHORT_1-3", lambda p: len(p) <= 3), ("LONG_5+", lambda p: len(p) >= 5)):
        for k in (3, 2, 1):
            sub = []
            for fn, paras in folios.items():
                for par in paras:
                    if not par or not pred(par):
                        continue
                    ln = par[-1]
                    ci = len(ln) - k
                    if ci >= 2:
                        pw = ln[ci - 1]
                        sub.append((fn, (end4(pw), has_bench(pw)), ln[ci]))
            if len(sub) < 20:
                continue
            obs_ws = [w for _, _, w in sub]
            nd = [
                [rng.choice(by_f_ctx.get((fn, ctx[0], ctx[1])) or by_ctx[ctx]) for fn, ctx, _ in sub]
                for _ in range(n_null)
            ]
            cols = []
            for ffn in (
                lambda ws: 100.0 * sum(is_q(w) for w in ws) / len(ws),
                lambda ws: 100.0 * sum(is_ol_al(w) for w in ws) / len(ws),
                lambda ws: 100.0 * sum(has_core(w) for w in ws) / len(ws),
                lambda ws: 100.0 * sum(is_m_end(w) for w in ws) / len(ws),
                lambda ws: sum(len(w) for w in ws) / len(ws),
                lambda ws: ttr_k(ws, min(100, len(ws))),
            ):
                ov = ffn(obs_ws)
                nvs = [ffn(nw) for nw in nd]
                mu = sum(nvs) / len(nvs)
                sd = math.sqrt(sum((x - mu) ** 2 for x in nvs) / max(1, len(nvs) - 1))
                z = (ov - mu) / max(1e-9, sd)
                cols.append(f"{ov:5.1f}({z:+4.1f})")
            print(f"{glbl:<12} -{k:<3} {len(sub):4d} | " + " | ".join(f"{c:>12}" for c in cols))

    # 2B. Top enriched concrete words at `-3`, `-2`, `-1` AND top `(-2, -1)` coarse templates
    print(f"\n=== {name}: TOP ENRICHED WORDS AT `-3, -2, -1` & TOP `(-2, -1)` MORPH TEMPLATES ===")
    tot_int = sum(int_words_c.values())
    for k in (3, 2, 1):
        ws = [
            par[-1][len(par[-1]) - k]
            for paras in folios.values() for par in paras
            if par and len(par[-1]) - k >= 2
        ]
        c_k = Counter(ws)
        nk = len(ws)
        scored = []
        for w, v in c_k.items():
            if v < 4:
                continue
            exp = nk * (int_words_c[w] + 0.5) / (tot_int + 1.0)
            lift = v / max(0.2, exp)
            z = (v - exp) / math.sqrt(max(1.0, exp))
            scored.append((z, w, v, exp, lift))
        scored.sort(key=lambda x: -x[0])
        top_s = ", ".join(f"{w}({v}/{ex:.1f}, {lf:.1f}x)" for _, w, v, ex, lf in scored[:7])
        print(f"  pos -{k} (N={nk:3d}) top enriched: {top_s}")

    # Coarse `(-2, -1)` templates vs interior bigrams
    bg_end: Counter[tuple[str, str]] = Counter()
    for paras in folios.values():
        for par in paras:
            if par and len(par[-1]) >= 4:
                bg_end[(coarse_morph(par[-1][-2]), coarse_morph(par[-1][-1]))] += 1
    tot_be = sum(bg_end.values())
    tot_bi = sum(int_bigrams.values())
    t_scored = []
    for pair, v in bg_end.items():
        if v < 5:
            continue
        exp = tot_be * (int_bigrams[pair] + 0.5) / (tot_bi + 1.0)
        z = (v - exp) / math.sqrt(max(1.0, exp))
        t_scored.append((z, pair, v, exp))
    t_scored.sort(key=lambda x: -x[0])
    print("  Top enriched (-2 -> -1) templates: " + ", ".join(f"{a}->{b}({v}/{ex:.1f}, z={z:+.1f})" for z, (a, b), v, ex in t_scored[:6]))

    # 2C. Opening (`+1`) <-> Closing (`-1`) pairing beyond folio!
    oc_pairs: list[tuple[str, str, str]] = []
    for fn, paras in folios.items():
        for par in paras:
            if len(par) >= 2 and par[0] and par[-1]:
                o_cls = "PF" if is_pf(par[0][0]) else ("KT" if any(g in par[0][0] for g in ("k", "t")) else "OTHER")
                c_cls = coarse_morph(par[-1][-1])
                oc_pairs.append((fn, o_cls, c_cls))

    def calc_mi(ps: list[tuple[str, str, str]]) -> float:
        n = len(ps)
        ca = Counter(x[1] for x in ps); cb = Counter(x[2] for x in ps); cab = Counter((x[1], x[2]) for x in ps)
        return 1000.0 * sum((v / n) * math.log2((v / n) / ((ca[a] / n) * (cb[b] / n))) for (a, b), v in cab.items())

    obs_mi = calc_mi(oc_pairs)
    by_fn: dict[str, list[int]] = defaultdict(list)
    for i, (fn, _, _) in enumerate(oc_pairs):
        by_fn[fn].append(i)
    null_mis = []
    for _ in range(n_null):
        sh = list(oc_pairs)
        for idxs in by_fn.values():
            cs = [oc_pairs[i][2] for i in idxs]
            rng.shuffle(cs)
            for i, nc in zip(idxs, cs):
                sh[i] = (oc_pairs[i][0], oc_pairs[i][1], nc)
        null_mis.append(calc_mi(sh))
    mu = sum(null_mis) / len(null_mis)
    sd = math.sqrt(sum((x - mu) ** 2 for x in null_mis) / max(1, len(null_mis) - 1))
    z_oc = (obs_mi - mu) / max(1e-9, sd)
    p_oc = sum(1 for x in null_mis if x >= obs_mi)
    print(f"  Opening(+1) <-> Closing(-1) within-folio MI: {obs_mi:.1f} vs {mu:.1f} mbit (z={z_oc:+.2f}, p={p_oc}/{n_null})")


# ---------------------------------------------------------------------------
# PART 3: Direct Comparison with 5 Real 15th-Century Medical / Recipe Books
# ---------------------------------------------------------------------------

MEDIEVAL_BOOKS = [
    ("LAT_TROTULA", "latin_trotula.txt"),
    ("LAT_VITERBO", "latin_viterbo_de_balneis.txt"),
    ("ITA_ALDOBR", "italianmed_aldobrandino_libro_cura_malattie.txt"),
    ("GER_BARTHOL", "mhg_bartholomaus_m1.txt"),
    ("CS_ZENSKE", "oldczech_zenske_lekarstvi_sbirka_pojednani.txt"),
]


def load_medieval_paragraphs(fname: str, min_words: int = 12, max_paras: int = 500) -> list[list[str]]:
    txt = (probes.PERIOD_DIR / fname).read_text(encoding="utf-8", errors="ignore")
    # Split on blank lines; if few blank lines, split on sentence/section breaks `\n` with >= min_words
    blocks = [b.strip() for b in re.split(r"\n\s*\n", txt) if b.strip()]
    paras: list[list[str]] = []
    for b in blocks:
        ws = [w.lower() for w in re.findall(r"[a-zA-Z\u00c0-\u024f]+", b)]
        if len(ws) >= min_words:
            paras.append(ws)
    if len(paras) < 40:
        # Fallback: split on single newlines or period-ended chunks of ~35-55 words
        paras = []
        for ln in txt.splitlines():
            ws = [w.lower() for w in re.findall(r"[a-zA-Z\u00c0-\u024f]+", ln)]
            if len(ws) >= min_words:
                paras.append(ws)
    return paras[:max_paras]


def eval_medieval_book(label: str, paras: list[list[str]], n_null: int = 80, seed: int = 1425) -> None:
    """
    Evaluate the EXACT same opening (`+1, +2`) and closing (`-4, -3, -2, -1`) metrics on real
    medieval medical/recipe paragraphs against `80x` interior-window null of the SAME book:
      - `len`    : mean word length (does it dip at `-3/-2` and jump UP at `-1` like B?)
      - `func%`  : top-15 frequent function/short words (analog of `ol/al/or/ar`)
      - `topCh%` : top word-initial letter (analog of `q-` — does it drop monotonically `-4..-1`?)
      - `TTR100` : type-token diversity per 100 tokens (does `-1` jump UP `+8 sigma` like B, or DROP?)
    """
    rng = random.Random(seed)
    all_w = [w for p in paras for w in p]
    wc = Counter(all_w)
    top_func = {w for w, _ in wc.most_common(15)}
    top_init = Counter(w[0] for w in all_w).most_common(1)[0][0]

    # Interior pool: words at index `>= 5` and `<= len(p) - 6`
    interior = [w for p in paras for w in p[5:-5]]
    if len(interior) < 200:
        interior = [w for p in paras for w in p[2:-2]]

    positions = [("+1", 0), ("+2", 1), ("-4", -4), ("-3", -3), ("-2", -2), ("-1", -1)]
    row_strs = []
    n_p = len(paras)
    for plbl, idx in positions:
        ws = [p[idx] for p in paras if len(p) >= 10]
        nd = [rng.choices(interior, k=len(ws)) for _ in range(n_null)]
        def zp(fn):
            ov = fn(ws)
            nvs = [fn(nw) for nw in nd]
            mu = sum(nvs) / len(nvs)
            sd = math.sqrt(sum((x - mu) ** 2 for x in nvs) / max(1, len(nvs) - 1))
            return ov, (ov - mu) / max(1e-9, sd)

        l_v, l_z = zp(lambda x: sum(len(w) for w in x) / len(x))
        f_v, f_z = zp(lambda x: 100.0 * sum(1 for w in x if w in top_func) / len(x))
        i_v, i_z = zp(lambda x: 100.0 * sum(1 for w in x if w[0] == top_init) / len(x))
        t_v, t_z = zp(lambda x: ttr_k(x, min(100, len(x))))
        row_strs.append(
            f"  {label:<12} (P={n_p:3d}, init='{top_init}') {plbl:<3} | "
            f"len={l_v:4.2f}({l_z:+5.1f}) | func={f_v:4.1f}%({f_z:+5.1f}) | "
            f"init={i_v:4.1f}%({i_z:+5.1f}) | TTR={t_v:4.1f}({t_z:+5.1f})"
        )
    for s in row_strs:
        print(s)


def main() -> None:
    print("=" * 108)
    print("M142: PARAGRAPH OPENING (`+1..+5`) & CLOSING (`-5..-1`) CADENCE — CURRIER B vs 5 MEDIEVAL RECIPE BOOKS")
    print("=" * 108)

    zl = load_b_paras("zl")
    it = load_b_paras("it")

    eval_opening_ramp("REAL_B_ZL", zl, n_null=100, seed=1421)
    eval_opening_ramp("REAL_B_IT", it, n_null=100, seed=1422)

    eval_closing_anatomy("REAL_B_ZL", zl, n_null=100, seed=1423)
    eval_closing_anatomy("REAL_B_IT", it, n_null=100, seed=1424)

    print("\n=== PART 3: CURRIER B (`ZL`) vs 5 AUTHENTIC 15TH-CENTURY MEDICAL / RECIPE BOOKS ===")
    # Run the EXACT SAME paragraph-level function on Currier B (`ZL`) paragraphs for 1:1 comparison!
    b_paras = [[w for ln in par for w in ln] for paras in zl.values() for par in paras if sum(len(ln) for ln in par) >= 12]
    eval_medieval_book("CURRIER_B", b_paras, n_null=80, seed=1425)
    print("-" * 108)
    for idx, (lbl, fn) in enumerate(MEDIEVAL_BOOKS):
        ps = load_medieval_paragraphs(fn)
        if len(ps) >= 20:
            eval_medieval_book(lbl, ps, n_null=80, seed=1430 + idx)
            print("-" * 108)


if __name__ == "__main__":
    main()
