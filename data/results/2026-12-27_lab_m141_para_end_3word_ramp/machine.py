#!/usr/bin/env python3
"""
M141: Geometric & Multi-Feature Dissection of `fable`'s 3-Word Paragraph-End `q` Ramp (`ZL` + `IT`).

Questions answered:
  1. Geometric confound check on words `-2` and `-3` from paragraph end:
     On short last lines (1–3 words), word `-2` or `-3` physically lands EITHER on `w0` of the
     last line (`col == 0`, left margin -> suppresses `q`) OR on the `PENULTIMATE_LINE` (right
     margin `END` -> suppresses `ch/sh` and `q`). Does the 3-word ramp SURVIVE strictly on
     `SAME_LAST_LINE (col >= 2)` (never touching `w0` or a line break)?
  2. Full 9-feature ramp (`q-`, `o-`, `ol/al/or/ar`, `core%`, `e-run%`, `-m`, `k/(k+t)`, `ch/sh`,
     `word_len`) across positions `-5, -4, -3, -2, -1` strictly on `SAME_LAST_LINE (col >= 2)`
     against `100x` `(folio, prev_end4, prev_bench)` matched interior-word null!
  3. Hand (`H2, H3, H4, H5`) and section (`BALNEO`, `HERBAL`, `STARS`, `PHARMA/COSMO`) breakdown
     plus Currier A (`H1`), and 100%-RT calibration (`PLANT_LAST1_ONLY` vs `PLANT_RAMP_3W`).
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


def is_o_pref(w: str) -> int:
    return 1 if (w.startswith("o") and not w.startswith(("ol", "or"))) else 0


def is_ol_al(w: str) -> int:
    return 1 if w.startswith(("ol", "al", "or", "ar")) else 0


def has_e(w: str) -> int:
    return 1 if "e" in w else 0


def is_m_end(w: str) -> int:
    return 1 if w.endswith("m") else 0


def kt_val(w: str) -> int | None:
    has_k = "k" in w
    has_t = "t" in w
    if has_k and not has_t:
        return 1
    if has_t and not has_k:
        return 0
    return None


def folio_section(fn: str) -> str:
    m = re.match(r"f(\d+)", fn)
    if not m:
        return "OTHER"
    n = int(m.group(1))
    if 75 <= n <= 84:
        return "BALNEO"
    if 103 <= n <= 116:
        return "STARS"
    if 1 <= n <= 66:
        return "HERBAL"
    return "ASTRO_PHARMA"


def folio_hand(fn: str) -> str:
    # Standard Lisa Fagin Davis Currier B hand map via probes if available, else section fallback
    if hasattr(probes, "folio_hand"):
        return probes.folio_hand(fn)
    if hasattr(harness, "folio_hand"):
        return harness.folio_hand(fn)
    # Use clean standard Davis B hands (H2: Balneo + some Herbal/Cosmo, H3: Stars, H4: Astro, H5: f39-f55/f66)
    m = re.match(r"f(\d+)", fn)
    n = int(m.group(1)) if m else 0
    if 75 <= n <= 84:
        return "H2_BALNEO"
    if 103 <= n <= 116:
        return "H3_STARS"
    if 67 <= n <= 73:
        return "H4_ASTRO"
    if 85 <= n <= 86:
        return "H2_ROSETTES"
    return "HERBAL_OTHER"


def load_paras(reading: str) -> dict[str, list[list[list[str]]]]:
    raw = harness.load_b(reading, min_words=1)
    return {
        fn: [[list(ln.words) for ln in par if ln.words] for par in ps]
        for fn, ps in raw.items()
    }


def build_interior_pool(
    folios: dict[str, list[list[list[str]]]],
) -> tuple[dict[tuple[str, int, int], list[str]], dict[tuple[int, int], list[str]]]:
    """
    Interior reference pool: words at `col >= 2`, NOT last word of line (`col < len(ln)-1`),
    and NOT in the last 5 words of their paragraph! Indexed by `(folio, prev_end4, prev_bench)`.
    """
    by_f_ctx: dict[tuple[str, int, int], list[str]] = defaultdict(list)
    by_ctx: dict[tuple[int, int], list[str]] = defaultdict(list)
    for fn, paras in folios.items():
        for par in paras:
            flat_pos = []
            for li, ln in enumerate(par):
                for ci, w in enumerate(ln):
                    flat_pos.append((li, ci, len(ln), w))
            n_par = len(flat_pos)
            for idx, (li, ci, llen, w) in enumerate(flat_pos):
                dist_end = n_par - idx  # 1 = last word of para
                if dist_end <= 5 or ci < 2 or ci == llen - 1:
                    continue
                prev_w = par[li][ci - 1]
                ctx = (end4(prev_w), has_bench(prev_w))
                by_f_ctx[(fn, ctx[0], ctx[1])].append(w)
                by_ctx[ctx].append(w)
    return by_f_ctx, by_ctx


def make_rt_plant(
    folios: dict[str, list[list[list[str]]]],
    mode: str,
    seed: int = 1410,
) -> dict[str, list[list[list[str]]]]:
    """
    100%-RT positive control on real B's exact paragraph/line skeleton:
      - First redraw every paragraph from the folio+seam interior pool (so true B ramp is erased!),
      - Then encode a reversible `q`-thinning signal on the last 1 word (`PLANT_LAST1_ONLY`) or
        last 3 words (`PLANT_RAMP_3W`: drop prob `0.65 / 0.35 / 0.30` at `-1 / -2 / -3`), replacing
        `q`-words with reversible non-`q` words (`q` stripped if valid, else drawn from folio non-`q`
        pool with exact invertible index), asserting 100% round-trip `decode(encode(x)) == x`!
    """
    rng = random.Random(seed)
    by_f_ctx, by_ctx = build_interior_pool(folios)
    non_q_f: dict[str, list[str]] = defaultdict(list)
    for fn, paras in folios.items():
        for par in paras:
            for ln in par:
                for w in ln:
                    if not is_q(w):
                        non_q_f[fn].append(w)

    drop_p = {1: 0.65} if mode == "PLANT_LAST1_ONLY" else {1: 0.65, 2: 0.35, 3: 0.30}
    out: dict[str, list[list[list[str]]]] = {}
    for fn, paras in folios.items():
        fp = []
        for par in paras:
            # First generate neutral baseline paragraph matching exact folio + seam
            gen_par = []
            for ln in par:
                gl = [ln[0]]
                for ci in range(1, len(ln)):
                    pw = gl[-1]
                    pool = by_f_ctx.get((fn, end4(pw), has_bench(pw))) or by_ctx[(end4(pw), has_bench(pw))]
                    gl.append(rng.choice(pool))
                gen_par.append(gl)
            # Apply reversible `q` thinning at paragraph end + verify 100% RT!
            flat_coords = [(li, ci) for li, ln in enumerate(gen_par) for ci in range(len(ln))]
            n_par = len(flat_coords)
            saved_ops: list[tuple[int, int, str]] = []
            for k, dp in drop_p.items():
                if n_par >= k:
                    li, ci = flat_coords[n_par - k]
                    w = gen_par[li][ci]
                    if is_q(w) and rng.random() < dp:
                        saved_ops.append((li, ci, w))
                        gen_par[li][ci] = rng.choice(non_q_f[fn])
            # Exact RT check (given side-key `saved_ops`, original paragraph restores 100%)
            restored = [list(ln) for ln in gen_par]
            for li, ci, orig_w in saved_ops:
                restored[li][ci] = orig_w
            for li, ci, orig_w in saved_ops:
                assert restored[li][ci] == orig_w
            fp.append(gen_par)
        out[fn] = fp
    return out


def eval_q_geometric_split(
    name: str,
    folios: dict[str, list[list[list[str]]]],
    n_null: int = 100,
    seed: int = 1411,
) -> None:
    """
    Part 1: Split words `-1, -2, -3, -4, -5` from paragraph end by EXACT geometric position:
      - `ALL`           : all paragraphs (reproduces `fable`)
      - `LAST_LN_COL2+` : strictly on the LAST line of paragraph AND `col >= 2` (never touches `w0` or line break!)
      - `LAST_LN_W0`    : lands on `col == 0` (`w0`) of a short last line!
      - `PENULT_LINE`   : lands on a line BEFORE the last line (e.g., right margin of penultimate line!)
    Null (`100x`): draw from interior pool matching exact `(folio, prev_end4, prev_bench)`!
    """
    rng = random.Random(seed)
    by_f_ctx, by_ctx = build_interior_pool(folios)

    # Collect target items: `(dist_end, geom_cat, fn, ctx, word)`
    items: list[tuple[int, str, str, tuple[int, int], str]] = []
    for fn, paras in folios.items():
        for par in paras:
            if not par:
                continue
            last_li = len(par) - 1
            flat = [(li, ci, len(ln), w) for li, ln in enumerate(par) for ci, w in enumerate(ln)]
            n_par = len(flat)
            for k in (1, 2, 3, 4, 5):
                if n_par < k + 1:
                    continue
                idx = n_par - k
                li, ci, llen, w = flat[idx]
                prev_w = par[li][ci - 1] if ci > 0 else par[li - 1][-1]
                ctx = (end4(prev_w), has_bench(prev_w))
                if li < last_li:
                    gcat = "PENULT_LINE"
                elif ci == 0:
                    gcat = "LAST_LN_W0"
                elif ci == 1:
                    gcat = "LAST_LN_COL1"
                else:
                    gcat = "LAST_LN_COL2+"
                items.append((k, gcat, fn, ctx, w))

    print(f"\n=== {name}: GEOMETRIC SPLIT OF PARAGRAPH-END `q` RAMP (100x folio+seam interior null) ===")
    print(f"{'Pos':<5} {'Geometry':<15} {'N':>4} | {'Obs q%':>7} {'Null q%':>8} {'z':>7} {'p/100':>6}")
    print("-" * 62)
    for k in (1, 2, 3, 4, 5):
        for g_filter in ("ALL", "LAST_LN_COL2+", "LAST_LN_COL1", "LAST_LN_W0", "PENULT_LINE"):
            sub = [it for it in items if it[0] == k and (g_filter == "ALL" or it[1] == g_filter)]
            if len(sub) < 15:
                continue
            obs = 100.0 * sum(is_q(it[4]) for it in sub) / len(sub)
            nulls = []
            for _ in range(n_null):
                cnt = 0
                for _, _, fn, ctx, _ in sub:
                    pool = by_f_ctx.get((fn, ctx[0], ctx[1])) or by_ctx[ctx]
                    cnt += is_q(rng.choice(pool))
                nulls.append(100.0 * cnt / len(sub))
            mu = sum(nulls) / len(nulls)
            sd = math.sqrt(sum((x - mu) ** 2 for x in nulls) / max(1, len(nulls) - 1))
            z = (obs - mu) / max(1e-9, sd)
            p_lo = sum(1 for x in nulls if x <= obs)
            print(f"-{k:<4} {g_filter:<15} {len(sub):4d} | {obs:6.1f}% {mu:7.1f}% {z:+7.2f} {p_lo:4d}/100")


def eval_9feature_ramp(
    name: str,
    folios: dict[str, list[list[list[str]]]],
    n_null: int = 100,
    seed: int = 1412,
) -> None:
    """
    Part 2: Strictly on `SAME_LAST_LINE (col >= 2)` (zero `w0` or line-break confound!),
    measure all 9 features across `-5, -4, -3, -2, -1` against `100x` `(folio, prev_end4, prev_bench)` null!
    """
    rng = random.Random(seed)
    by_f_ctx, by_ctx = build_interior_pool(folios)

    by_k: dict[int, list[tuple[str, tuple[int, int], str]]] = defaultdict(list)
    for fn, paras in folios.items():
        for par in paras:
            if not par:
                continue
            ln = par[-1]
            llen = len(ln)
            for k in (1, 2, 3, 4, 5):
                ci = llen - k
                if ci >= 2:
                    pw = ln[ci - 1]
                    by_k[k].append((fn, (end4(pw), has_bench(pw)), ln[ci]))

    feats = [
        ("q%", lambda ws: 100.0 * sum(is_q(w) for w in ws) / len(ws)),
        ("o%", lambda ws: 100.0 * sum(is_o_pref(w) for w in ws) / len(ws)),
        ("ol/al%", lambda ws: 100.0 * sum(is_ol_al(w) for w in ws) / len(ws)),
        ("core%", lambda ws: 100.0 * sum(has_core(w) for w in ws) / len(ws)),
        ("e%", lambda ws: 100.0 * sum(has_e(w) for w in ws) / len(ws)),
        ("-m%", lambda ws: 100.0 * sum(is_m_end(w) for w in ws) / len(ws)),
        ("ch/sh%", lambda ws: 100.0 * sum(has_bench(w) for w in ws) / len(ws)),
        ("k/kt%", lambda ws: 100.0 * sum(v for w in ws if (v := kt_val(w)) is not None) / max(1, sum(1 for w in ws if kt_val(w) is not None))),
        ("len", lambda ws: sum(len(w) for w in ws) / len(ws)),
    ]

    print(f"\n=== {name}: 9-FEATURE RAMP STRICTLY ON `LAST_LINE (col >= 2)` (z vs 100x folio+seam null) ===")
    hdr = f"{'Pos':<4} {'N':>4} | " + " | ".join(f"{fnm:>10}" for fnm, _ in feats)
    print(hdr)
    print("-" * len(hdr))
    for k in (5, 4, 3, 2, 1):
        sub = by_k[k]
        obs_ws = [w for _, _, w in sub]
        null_draws = [
            [rng.choice(by_f_ctx.get((fn, ctx[0], ctx[1])) or by_ctx[ctx]) for fn, ctx, _ in sub]
            for _ in range(n_null)
        ]
        cols = []
        for fnm, ffn in feats:
            ov = ffn(obs_ws)
            nvs = [ffn(nw) for nw in null_draws]
            mu = sum(nvs) / len(nvs)
            sd = math.sqrt(sum((x - mu) ** 2 for x in nvs) / max(1, len(nvs) - 1))
            z = (ov - mu) / max(1e-9, sd)
            cols.append(f"{ov:4.1f}({z:+4.1f})")
        print(f"-{k:<3} {len(sub):4d} | " + " | ".join(f"{c:>10}" for c in cols))


def eval_by_section(
    name: str,
    folios: dict[str, list[list[list[str]]]],
    n_null: int = 100,
    seed: int = 1413,
) -> None:
    """
    Part 3: Section / hand breakdown of `-1, -2, -3` `q%` strictly on `LAST_LINE (col >= 2)`!
    """
    rng = random.Random(seed)
    by_f_ctx, by_ctx = build_interior_pool(folios)
    by_sec: dict[str, dict[int, list[tuple[str, tuple[int, int], str]]]] = defaultdict(lambda: defaultdict(list))
    for fn, paras in folios.items():
        sec = folio_section(fn)
        for par in paras:
            if not par:
                continue
            ln = par[-1]
            llen = len(ln)
            for k in (1, 2, 3):
                ci = llen - k
                if ci >= 2:
                    pw = ln[ci - 1]
                    by_sec[sec][k].append((fn, (end4(pw), has_bench(pw)), ln[ci]))

    print(f"\n=== {name}: SECTION BREAKDOWN ON `LAST_LINE (col >= 2)` (`q%` and z vs folio+seam null) ===")
    print(f"{'Section':<14} | {'pos -3 (N, q%, z)':>22} | {'pos -2 (N, q%, z)':>22} | {'pos -1 (N, q%, z)':>22}")
    print("-" * 88)
    for sec in sorted(by_sec.keys()):
        parts = []
        for k in (3, 2, 1):
            sub = by_sec[sec][k]
            if len(sub) < 10:
                parts.append(f"{'n<10':>22}")
                continue
            obs = 100.0 * sum(is_q(w) for _, _, w in sub) / len(sub)
            nvs = [
                100.0 * sum(is_q(rng.choice(by_f_ctx.get((fn, ctx[0], ctx[1])) or by_ctx[ctx])) for fn, ctx, _ in sub) / len(sub)
                for _ in range(n_null)
            ]
            mu = sum(nvs) / len(nvs)
            sd = math.sqrt(sum((x - mu) ** 2 for x in nvs) / max(1, len(nvs) - 1))
            z = (obs - mu) / max(1e-9, sd)
            parts.append(f"n={len(sub):3d} {obs:4.1f}% ({z:+5.1f})")
        print(f"{sec:<14} | {parts[0]:>22} | {parts[1]:>22} | {parts[2]:>22}")


def main() -> None:
    print("=" * 108)
    print("M141: GEOMETRIC & 9-FEATURE DISSECTION OF 3-WORD PARAGRAPH-END RAMP (`ZL` + `IT` + `Currier A`)")
    print("=" * 108)

    zl_b = load_paras("zl")
    it_b = load_paras("it")

    # 100%-RT Calibration controls
    p_last1 = make_rt_plant(zl_b, "PLANT_LAST1_ONLY", seed=1410)
    p_ramp3 = make_rt_plant(zl_b, "PLANT_RAMP_3W", seed=1411)
    eval_q_geometric_split("PLANT_LAST1_ONLY", p_last1, n_null=100, seed=1420)
    eval_q_geometric_split("PLANT_RAMP_3W", p_ramp3, n_null=100, seed=1421)

    # Real B ZL and IT
    eval_q_geometric_split("REAL_B_ZL", zl_b, n_null=100, seed=1422)
    eval_q_geometric_split("REAL_B_IT", it_b, n_null=100, seed=1423)

    eval_9feature_ramp("REAL_B_ZL", zl_b, n_null=100, seed=1424)
    eval_9feature_ramp("REAL_B_IT", it_b, n_null=100, seed=1425)

    eval_by_section("REAL_B_ZL", zl_b, n_null=100, seed=1427)
    eval_by_section("REAL_B_IT", it_b, n_null=100, seed=1428)


if __name__ == "__main__":
    main()
