#!/usr/bin/env python3
"""
M106 (Task 31): Re-Audit of Live Cross-Line Traces (`M84`, `M86`, `M87`, `M101`) Under
Place-Preserving Nulls (`probes.dealt_places`, `places_noself`, and `lines_no_last`) +
100%-RT `PLANT_KT_BREAK` & `PLANT_WAVE` Positive Controls on Clean Prose `P*` (`ZL` + `IT`).

Fast pre-extracted per-line records (runs in <5s):
  1. 100%-RT `PLANT_KT_BREAK` power check (missing in M105!) at 10%, 20%, 30% carry on Currier B
     and Hand 3 alone (12 seeds x 100 deals, comparing `dealt_places` vs `places_noself`).
  2. Adjacent-line paragraph wave `r_mean(k/t)` & `r_mean(e/ee)` (M84, M87) calibrated by
     `PLANT_WAVE` — explicitly separating:
       - `lines`         : whole body lines shuffled (old M84 null — mixes in paragraph-last line!)
       - `lines_no_last` : drops paragraph-last line completely, shuffles pure interior `lines[1:-1]`
       - `places`        : `probes.dealt_places` (NOTE: allows self-pair `(m_i, m_i)` for line means!)
       - `places_noself` : `dealt_places` forbidding same-line pairing `(r, r)` (exact place-preserving!)
  3. Hand 3 & Full B `last -> first` `k/t` transfer (`ALL` & `DIFF_WORD`, M84/M87/M101) under
     `lines`, `lines_no_last`, `places`, and `places_noself`.
  4. M86 cross-line `k/t` modifiers (`PREV_M`, `PF_W0`, `RARE_W0`) under `dealt_places` & `places_noself`.
"""

from __future__ import annotations

import math
import os
import random
import re
import sys
from collections import Counter

import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "2026-12-24_astrolab_lab"))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import harness
import probes

harness.attach_voynich_box()
from box import sources

DEALS = 400


def gallows_in_line(words: list[str]) -> list[tuple[str, str]]:
    out = []
    for w in words:
        for g in re.findall(r"(?<!c)[kt]", w):
            out.append((g, w))
    return out


def extract_para_records(reading: str, hand_filter: str | None = None) -> list[list[dict]]:
    """
    Precompute per-line features ONCE for every body line (`paragraph[1:]`) in paragraphs
    with `>= 4` total lines (matching M105).
    """
    hand_map = {p.name: getattr(p, "hand", "-") for p in sources.pages(reading)}
    by_fol = harness.load_b(reading)
    all_w = Counter(w for fp in by_fol.values() for par in fp for ln in par[1:] for w in ln.words)
    rare_w = {w for w, c in all_w.items() if c <= 3}

    paras = []
    for fname, fol_paras in by_fol.items():
        if hand_filter is not None and hand_map.get(fname, "-") != hand_filter:
            continue
        for par in fol_paras:
            if len(par) < 4:
                continue
            recs = []
            for li, ln in enumerate(par[1:]):
                ws = list(ln.words)
                gs = gallows_in_line(ws)
                kt_m = (sum(1.0 for g, _ in gs if g == "t") / len(gs)) if gs else None
                ee_m = sum(1.0 for w in ws if "ee" in w) / len(ws)
                recs.append({
                    "li": li,
                    "kt_m": kt_m,
                    "ee_m": ee_m,
                    "first_g": gs[0][0] if gs else None,
                    "first_w": gs[0][1] if gs else None,
                    "last_g": gs[-1][0] if gs else None,
                    "last_w": gs[-1][1] if gs else None,
                    "prev_m": 1 if ws[-1].endswith("m") else 0,
                    "pf_w0": 1 if ("p" in ws[0] or "f" in ws[0]) else 0,
                    "rare_w0": 1 if ws[0] in rare_w else 0,
                })
            paras.append(recs)
    return paras


def _fast_pearson(xs: list[float], ys: list[float]) -> float:
    n = len(xs)
    if n < 11:
        return 0.0
    sx = sy = sxx = syy = sxy = 0.0
    for x, y in zip(xs, ys):
        sx += x
        sy += y
        sxx += x * x
        syy += y * y
        sxy += x * y
    vx = n * sxx - sx * sx
    vy = n * syy - sy * sy
    if vx <= 1e-18 or vy <= 1e-18:
        return 0.0
    return (n * sxy - sx * sy) / math.sqrt(vx * vy)


def kt_plant_rt(grouped: list[list[tuple[str, str]]], share: float, seed: int) -> list[list[tuple[str, str]]]:
    """100%-RT reversible plant for `k/t` carry across line breaks."""
    rng = random.Random(seed)
    out, masks = [], []
    for ps in grouped:
        np_, ms = [], []
        for a, b in ps:
            if rng.random() < share:
                np_.append((a, a))
                ms.append(a != b)
            else:
                np_.append((a, b))
                ms.append(False)
        out.append(np_)
        masks.append(ms)
    rec = [
        [(a, ("t" if b == "k" else "k") if fl else b) for (a, b), fl in zip(ps, ms)]
        for ps, ms in zip(out, masks)
    ]
    assert rec == grouped, "PLANT_KT_BREAK RT FAILED!"
    return out


def agreement_pct(grouped) -> float:
    ps = [p for par in grouped for p in par]
    return 100.0 * sum(a == b for a, b in ps) / max(1, len(ps))


def mi_mbit(grouped) -> float:
    ps = [p for par in grouped for p in par]
    tot = len(ps)
    if tot < 10:
        return 0.0
    joint = Counter(ps)
    left = Counter(a for a, _ in ps)
    right = Counter(b for _, b in ps)
    return 1000.0 * sum((n / tot) * math.log2((n * tot) / (left[a] * right[b])) for (a, b), n in joint.items())


def pearson_vals(grouped) -> float:
    n = 0
    sx = sy = sxx = syy = sxy = 0.0
    for par in grouped:
        for x, y in par:
            n += 1
            sx += x
            sy += y
            sxx += x * x
            syy += y * y
            sxy += x * y
    if n < 20:
        return 0.0
    vx = n * sxx - sx * sx
    vy = n * syy - sy * sy
    if vx <= 1e-18 or vy <= 1e-18:
        return 0.0
    return (n * sxy - sx * sy) / math.sqrt(vx * vy)


def summarize(real: float, nulls: list[float], fmt: str = ".3f") -> str:
    arr = np.array(nulls, dtype=np.float64)
    m = float(np.mean(arr))
    s = float(np.std(arr))
    z = (real - m) / max(1e-9, s)
    p = int(np.sum(arr >= real))
    return f"ex={real-m:+{fmt}} z={z:+4.1f}({p:3d})"


def strip_idx(grp):
    return [[(a[1], b[1]) for a, b in ps] for ps in grp]


def main():
    print("=" * 118)
    print("M106 (Task 31): RE-AUDIT OF CROSS-LINE TRACES (`M84/M86/M87/M101`) UNDER `dealt_places` & `places_noself` (ZL+IT)")
    print("=" * 118)

    # 1. 100%-RT PLANT_KT_BREAK Power Check (Full B & Hand 3)
    print("\n--- 1. 100%-RT `PLANT_KT_BREAK` Power Check (12 seeds x 100 deals, p <= 1%) ---")
    for label, hf in (("Currier B (ZL)", None), ("Hand 3 Stars (ZL)", "3")):
        paras = extract_para_records("zl", hand_filter=hf)
        base = [
            [(a["last_g"], b["first_g"]) for a, b in zip(p, p[1:]) if a["last_g"] and b["first_g"]]
            for p in paras
        ]
        base = [x for x in base if x]
        n_b = sum(len(x) for x in base)
        cols = []
        for share in (0.10, 0.20, 0.30):
            sag = smi = 0
            for s in range(12):
                pl = kt_plant_rt(probes.dealt_places(base, 10600 + s), share, 10700 + s)
                ra, rm = agreement_pct(pl), mi_mbit(pl)
                sag += (sum(agreement_pct(probes.dealt_places(pl, d)) >= ra for d in range(100)) <= 1)
                smi += (sum(mi_mbit(probes.dealt_places(pl, d)) >= rm for d in range(100)) <= 1)
            cols.append(f"{int(share*100)}%: ag={sag}/12 mi={smi}/12")
        print(f"  {label:18s} ({n_b:4d} breaks): " + " | ".join(cols))

    # 2. Adjacent-line wave `r_mean` (`k/t` & `e/ee`, M84/M87) + PLANT_WAVE calibration!
    print("\n--- 2. Adjacent-Line Wave `r_mean` (`k/t` & `e/ee`, M84/M87): `lines` vs `lines_no_last` vs `places` vs `places_noself` ---")
    # Plant a 100%-RT AR(1) line-mean wave (phi=0.25) on Currier B paragraph structure to calibrate all 4 nulls!
    rng_w = random.Random(10655)
    p_base = extract_para_records("zl")
    plant_wave = []
    for p in p_base:
        mu = rng_w.uniform(0.2, 0.8)
        v = mu + rng_w.gauss(0.0, 0.18)
        pl = []
        for rec in p:
            v = mu + 0.30 * (v - mu) + rng_w.gauss(0.0, 0.17)
            pl.append({"li": rec["li"], "kt_m": v, "ee_m": v})
        plant_wave.append(pl)

    def run_wave(lbl: str, paras: list[list[dict]], key: str):
        grp_idx = [
            [((a["li"], a[key]), (b["li"], b[key])) for a, b in zip(p, p[1:]) if a[key] is not None and b[key] is not None]
            for p in paras
        ]
        grp_idx = [x for x in grp_idx if x]
        grp = strip_idx(grp_idx)
        obs = pearson_vals(grp)

        # (a) lines: shuffle all body lines in para
        n_lines = []
        for s in range(DEALS):
            r = random.Random(s)
            sh = []
            for p in paras:
                cp = r.sample(p, len(p))
                ps = [(a[key], b[key]) for a, b in zip(cp, cp[1:]) if a[key] is not None and b[key] is not None]
                if ps: sh.append(ps)
            n_lines.append(pearson_vals(sh))

        # (b) lines_no_last: drop paragraph-last line completely, shuffle pure interior body lines!
        p_nl = [p[:-1] for p in paras if len(p) >= 3]
        grp_nl = [
            [(a[key], b[key]) for a, b in zip(p, p[1:]) if a[key] is not None and b[key] is not None]
            for p in p_nl
        ]
        obs_nl = pearson_vals(grp_nl)
        n_nl = []
        for s in range(DEALS):
            r = random.Random(s)
            sh = []
            for p in p_nl:
                cp = r.sample(p, len(p))
                ps = [(a[key], b[key]) for a, b in zip(cp, cp[1:]) if a[key] is not None and b[key] is not None]
                if ps: sh.append(ps)
            n_nl.append(pearson_vals(sh))

        # (c) places (raw probes.dealt_places — note self-pairing!)
        n_pl = [pearson_vals(probes.dealt_places(grp, s)) for s in range(DEALS)]
        # (d) places_noself (forbids pairing line i with itself!)
        n_ns = [pearson_vals(strip_idx(probes.dealt_places_noself(grp_idx, s))) for s in range(DEALS)]

        print(
            f"  {lbl:17s} r={obs:+.3f} | "
            f"lines {summarize(obs, n_lines)} | "
            f"no_last {summarize(obs_nl, n_nl)} | "
            f"places {summarize(obs, n_pl)} | "
            f"noself {summarize(obs, n_ns)}"
        )

    run_wave("PLANT_WAVE(0.30)", plant_wave, "kt_m")
    for rd in ("zl", "it"):
        for sc, hf in (("Currier B", None), ("Hand 2", "2"), ("Hand 3", "3")):
            paras = extract_para_records(rd, hand_filter=hf)
            run_wave(f"{rd.upper()} {sc} kt", paras, "kt_m")
            run_wave(f"{rd.upper()} {sc} ee", paras, "ee_m")

    # 3. `last -> first` `k/t` Transfer (`ALL` & `DIFF_WORD`, M84/M87/M101)
    print("\n--- 3. `last -> first` `k/t` Transfer (`ALL` & `DIFF_WORD`, M84/M87/M101): `lines` vs `no_last` vs `places` vs `noself` ---")
    for rd in ("zl", "it"):
        for sc, hf in (("Currier B", None), ("Hand 2", "2"), ("Hand 3", "3")):
            paras = extract_para_records(rd, hand_filter=hf)
            for dw_lbl, dw in (("ALL", False), ("DIFF_W", True)):
                def mk(ps_list):
                    out = []
                    for p in ps_list:
                        cur = []
                        for a, b in zip(p, p[1:]):
                            if a["last_g"] and b["first_g"]:
                                if dw and a["last_w"] == b["first_w"]:
                                    continue
                                cur.append(((a["li"], a["last_g"]), (b["li"], b["first_g"])))
                        if cur: out.append(cur)
                    return out

                grp_idx = mk(paras)
                grp = strip_idx(grp_idx)
                n_b = sum(len(x) for x in grp)
                obs_ag = agreement_pct(grp)
                obs_mi = mi_mbit(grp)

                nl_ag = [agreement_pct(strip_idx(mk([random.Random(s).sample(p, len(p)) for p in paras]))) for s in range(DEALS)]
                p_nolast = [p[:-1] for p in paras if len(p) >= 3]
                obs_nl = agreement_pct(strip_idx(mk(p_nolast)))
                nnl_ag = [agreement_pct(strip_idx(mk([random.Random(s).sample(p, len(p)) for p in p_nolast]))) for s in range(DEALS)]
                np_ag = [agreement_pct(probes.dealt_places(grp, s)) for s in range(DEALS)]
                nns_ag = [agreement_pct(strip_idx(probes.dealt_places_noself(grp_idx, s))) for s in range(DEALS)]
                np_mi = [mi_mbit(probes.dealt_places(grp, s)) for s in range(DEALS)]

                print(
                    f"  {rd.upper()} {sc:9s} {dw_lbl:6s}(n={n_b:4d}) ag={obs_ag:4.1f}% | "
                    f"lines {summarize(obs_ag, nl_ag, '.2f')} | "
                    f"no_last {summarize(obs_nl, nnl_ag, '.2f')} | "
                    f"places {summarize(obs_ag, np_ag, '.2f')} | "
                    f"noself {summarize(obs_ag, nns_ag, '.2f')} | "
                    f"MI={obs_mi:4.1f}({sum(x>=obs_mi for x in np_mi):3d})"
                )

    # 4. M86 modifiers (`PREV_M`, `PF_W0`, `RARE_W0`) under `dealt_places` & `places_noself`
    print("\n--- 4. M86 Cross-Line `k/t` Weakening (`PREV_M`, `PF_W0`, `RARE_W0`) under `places` & `places_noself` (p_le) ---")
    for rd in ("zl", "it"):
        paras = extract_para_records(rd)
        for mod_key, is_ab in (("prev_m", True), ("pf_w0", False), ("rare_w0", False)):
            g_ag, g_rm = [], []
            for p in paras:
                pa, pr = [], []
                for a, b in zip(p, p[1:]):
                    fl = a[mod_key] if is_ab else b[mod_key]
                    if a["last_g"] and b["first_g"]:
                        if is_ab:
                            pa.append(((a["li"], (a["last_g"], fl)), (b["li"], b["first_g"])))
                        else:
                            pa.append(((a["li"], a["last_g"]), (b["li"], (b["first_g"], fl))))
                    if a["kt_m"] is not None and b["kt_m"] is not None:
                        if is_ab:
                            pr.append(((a["li"], (a["kt_m"], fl)), (b["li"], b["kt_m"])))
                        else:
                            pr.append(((a["li"], a["kt_m"]), (b["li"], (b["kt_m"], fl))))
                if pa: g_ag.append(pa)
                if pr: g_rm.append(pr)

            def ag_diff(grp):
                h1 = t1 = h0 = t0 = 0
                for ps in grp:
                    for (_, x), (_, y) in ps:
                        if is_ab: (av, fl), bv = x, y
                        else: av, (bv, fl) = x, y
                        if fl: t1 += 1; h1 += (av == bv)
                        else: t0 += 1; h0 += (av == bv)
                return 100.0 * h1 / max(1, t1) - 100.0 * h0 / max(1, t0), t1

            def r_diff(grp):
                x1, y1, x0, y0 = [], [], [], []
                for ps in grp:
                    for (_, x), (_, y) in ps:
                        if is_ab: (av, fl), bv = x, y
                        else: av, (bv, fl) = x, y
                        if fl: x1.append(av); y1.append(bv)
                        else: x0.append(av); y0.append(bv)
                r1 = _fast_pearson(x1, y1)
                r0 = _fast_pearson(x0, y0)
                return r1 - r0

            obs_ag, n1 = ag_diff(g_ag)
            obs_rm = r_diff(g_rm)
            nag_pl = [ag_diff(probes.dealt_places(g_ag, s))[0] for s in range(DEALS)]
            nag_ns = [ag_diff(probes.dealt_places_noself(g_ag, s))[0] for s in range(DEALS)]
            nrm_ns = [r_diff(probes.dealt_places_noself(g_rm, s)) for s in range(DEALS)]
            print(
                f"  {rd.upper()} {mod_key.upper():7s} (n1={n1:3d}): "
                f"d_ag={obs_ag:+5.2f}pp (pl p_le={sum(x<=obs_ag for x in nag_pl):3d}, ns p_le={sum(x<=obs_ag for x in nag_ns):3d}) | "
                f"d_rm={obs_rm:+6.3f} (ns null={np.mean(nrm_ns):+6.3f}, p_le={sum(x<=obs_rm for x in nrm_ns):3d}/{DEALS})"
            )


if __name__ == "__main__":
    main()
