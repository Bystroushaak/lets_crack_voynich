#!/usr/bin/env python3
"""
M99 (Task 25): Forensic Audit of the Post-Hoc `A B A` Whole-Word Return Trace from
`front_on_return` (`z = +3.9 / +3.7`, ~20 excess pairs in Currier B at lag +2).

Uses the EXACT `front | body` cut of `front_on_return` (`HIGH = c[ktpf]h|ch|sh|[ktpf]`)
and its 100%-RT `ByEarlier` codec (calibrated with `PLANT_ABA_25` & `PLANT_PARA_WEATHER`)
to dissect 5 decisive questions on `ZL` + `IT`:
  1. Confounder ladder on `lag = 1..4`:
     - N1_FOLIO_LASTCH       : replicates `front_on_return` exact null (within folio + body + prev_last_ch)
     - N2_FOLIO_LASTCH_BENCH : adds `prev_has_bench (sh/ch)` (M26 seam!)
     - N3_PARA_LASTCH_BENCH  : within SAME PARAGRAPH + body + prev_last_ch + prev_bench
  2. `DIFF_BODY` specificity control (`lag = 1..4`):
     - Does `same_front` ALSO jump at `lag +2` when `body_i != body_{i+2}` (paragraph qo-/o- weather),
       or ONLY when `body_i == body_{i+2}` (true whole-word `A B A` copy)?
  3. Vocabulary concentration:
     - Top-5 frequent bodies (`chedy, shedy, kedy, tedy, ol` etc.) vs RARE bodies (excl. top-10 bodies!)
     - Excluding short `-l/-r` words (`len <= 3`, M97)
  4. Cross-hand audit (`H2` Herbal/Bio B vs `H3` Stars B vs `H5` Herbal B vs `H1` Currier A)
  5. Concrete forensic inventory of the strongest `A B A` pairs in B and on `f66r` / `f85r1`.
"""

from __future__ import annotations

import importlib.util
import os
import random
import re
import sys
from pathlib import Path
from collections import Counter, defaultdict

import numpy as np

ROOT = str(Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab")
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import harness
import probes

harness.attach_voynich_box()
from box import sources

HIGH = re.compile(r"c[ktpf]h|ch|sh|[ktpf]")


def load_module(name: str, rel_path: str):
    p = Path(__file__).resolve().parent.parent / rel_path
    spec = importlib.util.spec_from_file_location(name, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


m87_mod = load_module("m87_mod", "2026-12-25_lab_m87_five_hands_live_traces/machine.py")


def cut_front_body(w: str) -> tuple[str, str]:
    """
    Exact `front | body` cut from `front_on_return`: cut before first gallows or bench.
    """
    m = HIGH.search(w)
    if not m:
        return ("", w)
    return (w[: m.start()], w[m.start() :])


def by_earlier_encode(words: list[str], reach: int = 2) -> list[tuple[str, str]]:
    """
    100%-RT `ByEarlier` codec from `front_on_return`: if word `i` shares its body AND front
    with word `i - reach`, emit `('=', body)` instead of `(front, body)`.
    """
    cuts = [cut_front_body(w) for w in words]
    out = []
    for i, (fr, bd) in enumerate(cuts):
        if i >= reach and cuts[i - reach][1] == bd and cuts[i - reach][0] == fr:
            out.append(("=", bd))
        else:
            out.append((fr, bd))
    return out


def by_earlier_decode(code: list[tuple[str, str]], reach: int = 2) -> list[str]:
    fronts: list[str] = []
    out: list[str] = []
    for i, (fr, bd) in enumerate(code):
        if fr == "=":
            real_fr = fronts[i - reach]
        else:
            real_fr = fr
        fronts.append(real_fr)
        out.append(real_fr + bd)
    return out


def verify_codec(folios: list[dict]) -> int:
    n_lines = 0
    for f in folios:
        for par in f["paras"]:
            for ln in par:
                for reach in (1, 2, 3, 4):
                    assert by_earlier_decode(by_earlier_encode(ln, reach), reach) == ln
                n_lines += 1
    return n_lines


def build_plant_aba_copy(folios: list[dict], share: float = 0.25, seed: int = 9901) -> list[dict]:
    """
    100%-RT Positive Control (`PLANT_ABA_25`):
    First deals fronts within `(folio, body, prev_last_ch, prev_bench)` so baseline is pure seam,
    then on `share=25%` of interior lag-2 same-body pairs copies the earlier front (verified RT!).
    """
    rng = random.Random(seed)
    out = []
    n_planted = 0
    for f in folios:
        # Collect body-line interior tokens `(par_i, ln_i, tok_i)` for within-folio seam deal
        by_key = defaultdict(list)
        slots = []
        for pi, par in enumerate(f["paras"]):
            for li, ln in enumerate(par):
                if li == 0:
                    continue
                for ti in range(1, len(ln)):
                    fr, bd = cut_front_body(ln[ti])
                    pw = ln[ti - 1]
                    key = (bd, pw[-1], "B" if ("sh" in pw or "ch" in pw) else "N")
                    by_key[key].append(fr)
                    slots.append((pi, li, ti, bd, key))
        for k in by_key:
            rng.shuffle(by_key[k])
        ptrs = defaultdict(int)
        new_paras = [[list(ln) for ln in par] for par in f["paras"]]
        for pi, li, ti, bd, key in slots:
            fr = by_key[key][ptrs[key]]
            ptrs[key] += 1
            new_paras[pi][li][ti] = fr + bd

        # Plant true lag-2 whole-word copy on `share` of same-body lag-2 pairs
        for pi, par in enumerate(new_paras):
            for li, ln in enumerate(par):
                if li == 0:
                    continue
                for ti in range(3, len(ln)):
                    f1, b1 = cut_front_body(ln[ti - 2])
                    f2, b2 = cut_front_body(ln[ti])
                    if b1 == b2 and rng.random() < share:
                        ln[ti] = f1 + b2
                        n_planted += 1
                assert by_earlier_decode(by_earlier_encode(ln, 2), 2) == ln
        out.append({"folio": f["folio"], "idx": f["idx"], "paras": new_paras})
    print(f"  [RT OK] PLANT_ABA_{int(share*100)}: 100.0% RT ({n_planted} lag-2 copies planted over dealt seam)")
    return out


def eval_same_body_front(
    folios: list[dict],
    null_mode: str,
    lag: int = 2,
    body_filter=None,
    diff_body: bool = False,
    n_perm: int = 200,
    seed: int = 9911,
) -> dict:
    """
    Fast pre-indexed `front_on_return` metric on paragraph BODY lines (`li >= 1`, `col >= 1`):
      - `N1_FOLIO_LASTCH`       : shuffle fronts within `(folio, body, prev_last_ch)`
      - `N2_FOLIO_LASTCH_BENCH` : shuffle fronts within `(folio, body, prev_last_ch, prev_bench)`
      - `N3a_PARA_LASTCH`       : shuffle fronts within `(folio, para_i, body, prev_last_ch)`
      - `N3_PARA_LASTCH_BENCH`  : shuffle fronts within `(folio, para_i, body, prev_last_ch, prev_bench)`
    """
    rng = random.Random(seed)
    fronts: list[str] = []
    buckets: dict[tuple, list[int]] = defaultdict(list)
    pair_indices: list[tuple[int, int]] = []

    for fi, f in enumerate(folios):
        for pi, par in enumerate(f["paras"]):
            uid = fi if null_mode in ("N1_FOLIO_LASTCH", "N2_FOLIO_LASTCH_BENCH") else (fi, pi)
            for li, ln in enumerate(par):
                if li == 0 or len(ln) <= lag + 1:
                    continue
                line_meta = []
                for ti in range(1, len(ln)):
                    w, pw = ln[ti], ln[ti - 1]
                    fr, bd = cut_front_body(w)
                    hh = bool(HIGH.search(w))
                    idx = len(fronts)
                    fronts.append(fr)
                    if null_mode in ("N1_FOLIO_LASTCH", "N3a_PARA_LASTCH"):
                        key = (uid, bd, pw[-1])
                    else:
                        key = (uid, bd, pw[-1], "B" if ("sh" in pw or "ch" in pw) else "N")
                    buckets[key].append(idx)
                    line_meta.append((idx, bd, w, hh))
                for i in range(len(line_meta) - lag):
                    i1, b1, w1, hh1 = line_meta[i]
                    i2, b2, w2, hh2 = line_meta[i + lag]
                    if diff_body:
                        if b1 == b2 or not hh1 or not hh2:
                            continue
                    else:
                        if b1 != b2:
                            continue
                        if body_filter is not None and not body_filter(b1, w1, w2):
                            continue
                    pair_indices.append((i1, i2))

    obs_t = len(pair_indices)
    obs_h = sum(1 for a, b in pair_indices if fronts[a] == fronts[b])
    if obs_t < 10:
        return {"hits": obs_h, "tot": obs_t, "null_m": 0.0, "null_s": 0.0, "z": 0.0, "p": n_perm}

    # Only shuffle buckets with >= 2 elements and touching at least one pair!
    active_idx = {x for ab in pair_indices for x in ab}
    shuf_buckets = [
        (idxs, [fronts[i] for i in idxs])
        for idxs in buckets.values()
        if len(idxs) >= 2 and any(i in active_idx for i in idxs)
    ]

    work = list(fronts)
    null_hs = []
    for _ in range(n_perm):
        for idxs, vals in shuf_buckets:
            rng.shuffle(vals)
            for idx, v in zip(idxs, vals):
                work[idx] = v
        nh = sum(1 for a, b in pair_indices if work[a] == work[b])
        null_hs.append(nh)

    m = float(np.mean(null_hs))
    s = float(np.std(null_hs))
    z = (obs_h - m) / max(1e-6, s)
    p = int(np.sum(np.array(null_hs) >= obs_h))
    return {"hits": obs_h, "tot": obs_t, "null_m": m, "null_s": s, "z": z, "p": p}


def forensic_aba_examples(folios: list[dict], label: str):
    """Print top A B A whole-word pairs where body has >=2 distinct attested fronts (non-trivial!)."""
    body_fronts = defaultdict(Counter)
    for f in folios:
        for par in f["paras"]:
            for li, ln in enumerate(par):
                if li == 0:
                    continue
                for w in ln[1:]:
                    fr, bd = cut_front_body(w)
                    body_fronts[bd][fr] += 1

    # Non-trivial bodies: have at least 2 fronts each appearing >= 5 times in B
    var_bodies = {bd for bd, fc in body_fronts.items() if sum(1 for c in fc.values() if c >= 5) >= 2}

    same_c = Counter()
    diff_c = Counter()
    triples = []
    for f in folios:
        for pi, par in enumerate(f["paras"]):
            for li, ln in enumerate(par):
                if li == 0:
                    continue
                for i in range(1, len(ln) - 2):
                    f1, b1 = cut_front_body(ln[i])
                    f2, b2 = cut_front_body(ln[i + 2])
                    if b1 == b2 and b1 in var_bodies:
                        if f1 == f2:
                            same_c[(ln[i], b1)] += 1
                            triples.append((f["folio"], pi, li, i, ln[i], ln[i + 1], ln[i + 2], b1, f1))
                        else:
                            diff_c[b1] += 1

    print(f"\n  [{label}] Lag-2 same-body pairs on VARIABLE-FRONT bodies (n_same={sum(same_c.values())}, n_diff={sum(diff_c.values())}):")
    print("    Top whole-word A B A repeats:", ", ".join(f"{w}({c})" for (w, _), c in same_c.most_common(12)))
    print("    Sample triples (A | B | A):")
    for row in triples[:10]:
        fn, pi, li, i, w1, wb, w2, bd, fr = row
        print(f"      {fn:6s} p{pi:02d}.L{li:02d}[{i}]: {w1:10s} | {wb:10s} | {w2:10s}   (front={fr!r}, body={bd!r})")


def main():
    print("=" * 116)
    print("M99 (Task 25): FORENSIC AUDIT OF POST-HOC `A B A` WHOLE-WORD RETURN (`front_on_return`, ZL + IT)")
    print("=" * 116)

    b_zl = probes.load_b_structure("zl")
    b_it = probes.load_b_structure("it")
    nl_zl = verify_codec(b_zl)
    nl_it = verify_codec(b_it)
    print(f"  [RT OK] ByEarlier codec 100.0% RT across {nl_zl} (ZL) / {nl_it} (IT) lines (lags 1..4)")

    plant25 = build_plant_aba_copy(b_zl, share=0.25, seed=9901)

    # 1. Confounder ladder at lag 2 (N1 -> N2 -> N3a -> N3)
    print("\n--- 1. Confounder Ladder on Lag 2 (`N1_Fol_Ch` -> `N2_Fol_Ch+B` -> `N3a_Par_Ch` -> `N3_Par_Ch+B`, 200x) ---")
    hdr1 = f"{'Corpus':13s} {'N':>4s} {'Hit':>4s} | {'N1_Fol_Ch':>17s} | {'N2_Fol_Ch+B':>17s} | {'N3a_Par_Ch':>17s} | {'N3_Par_Ch+B':>17s}"
    print(hdr1)
    print("-" * len(hdr1))
    for name, corp in (("PLANT_ABA_25", plant25), ("CURRIER_B_ZL", b_zl), ("CURRIER_B_IT", b_it)):
        r1 = eval_same_body_front(corp, "N1_FOLIO_LASTCH", lag=2, n_perm=200, seed=9911)
        r2 = eval_same_body_front(corp, "N2_FOLIO_LASTCH_BENCH", lag=2, n_perm=200, seed=9912)
        r3a = eval_same_body_front(corp, "N3a_PARA_LASTCH", lag=2, n_perm=200, seed=9914)
        r3 = eval_same_body_front(corp, "N3_PARA_LASTCH_BENCH", lag=2, n_perm=200, seed=9913)
        print(
            f"{name:13s} {r1['tot']:4d} {r1['hits']:4d} | "
            f"{r1['hits']-r1['null_m']:+5.1f} z={r1['z']:+4.1f}({r1['p']:2d}) | "
            f"{r2['hits']-r2['null_m']:+5.1f} z={r2['z']:+4.1f}({r2['p']:2d}) | "
            f"{r3a['hits']-r3a['null_m']:+5.1f} z={r3a['z']:+4.1f}({r3a['p']:2d}) | "
            f"{r3['hits']-r3['null_m']:+5.1f} z={r3['z']:+4.1f}({r3['p']:2d})"
        )

    # 2. DIFF_BODY Specificity Control (lag 1, 2, 3, 4) under N2 (folio) and N3 (para)
    print("\n--- 2. Specificity Control: `DIFF_BODY` pairs (`body_i != body_{i+lag}`) — Does Paragraph Prefix Weather Explain It? ---")
    hdr2 = f"{'Corpus / Null':22s} | {'Lag+1 (z, p)':>16s} | {'Lag+2 (z, p)':>16s} | {'Lag+3 (z, p)':>16s} | {'Lag+4 (z, p)':>16s}"
    print(hdr2)
    print("-" * len(hdr2))
    for name, corp in (("CURRIER_B_ZL", b_zl), ("CURRIER_B_IT", b_it)):
        for nm, short in (("N2_FOLIO_LASTCH_BENCH", "N2_Fol"), ("N3_PARA_LASTCH_BENCH", "N3_Par")):
            cells = []
            for lg in (1, 2, 3, 4):
                r = eval_same_body_front(corp, nm, lag=lg, diff_body=True, n_perm=100, seed=9920 + lg)
                cells.append(f"z={r['z']:+4.1f} ({r['p']:3d}/100)")
            print(f"{name+' '+short:22s} | {cells[0]:>16s} | {cells[1]:>16s} | {cells[2]:>16s} | {cells[3]:>16s}")

    # 3. Vocabulary Concentration: Top-5 bodies vs Non-Top-5 vs Non-Top-10 vs Len>=4 (excl. short -l/-r!)
    print("\n--- 3. Vocabulary Concentration at Lag+2 (`N2_Fol_Ch+B` & `N3_Par_Ch+B`, 200x perm) ---")
    for rd, corp in (("ZL", b_zl), ("IT", b_it)):
        bc = Counter(cut_front_body(w)[1] for f in corp for par in f["paras"] for li, ln in enumerate(par) if li >= 1 for w in ln[1:])
        top5 = {b for b, _ in bc.most_common(5)}
        top10 = {b for b, _ in bc.most_common(10)}
        print(f"  [{rd}] Top-5 bodies: {sorted(top5)} | Top-10: {sorted(top10)}")
        subsets = [
            ("ALL_BODIES",      None),
            ("TOP5_ONLY",       lambda b, w1, w2, t=top5: b in t),
            ("EXCL_TOP5",       lambda b, w1, w2, t=top5: b not in t),
            ("EXCL_TOP10",      lambda b, w1, w2, t=top10: b not in t),
            ("LONG_LEN>=4",     lambda b, w1, w2: len(w1) >= 4 and len(w2) >= 4),
            ("NON_EMPTY_FRONT", lambda b, w1, w2: cut_front_body(w1)[0] != "" or cut_front_body(w2)[0] != ""),
        ]
        for sname, fn in subsets:
            r2 = eval_same_body_front(corp, "N2_FOLIO_LASTCH_BENCH", lag=2, body_filter=fn, n_perm=200, seed=9931)
            r3 = eval_same_body_front(corp, "N3_PARA_LASTCH_BENCH", lag=2, body_filter=fn, n_perm=200, seed=9932)
            print(
                f"    {sname:16s} (n={r2['tot']:3d}, h={r2['hits']:3d}) | "
                f"N2_Fol: {r2['hits']-r2['null_m']:+5.1f} z={r2['z']:+4.1f} ({r2['p']:3d}/200) | "
                f"N3_Par: {r3['hits']-r3['null_m']:+5.1f} z={r3['z']:+4.1f} ({r3['p']:3d}/200)"
            )

    # 4. Cross-Hand Audit (H1 A, H2 Bio/Herbal B, H3 Stars B, H5 Herbal B)
    print("\n--- 4. Cross-Hand Audit at Lag+2 (`H1, H2, H3, H5`, `ZL` + `IT`, `N2_Fol_Ch+B` & `N3_Par_Ch+B`, 200x) ---")
    hands_zl = m87_mod.load_by_hand_with_breaks("zl")
    hands_it = m87_mod.load_by_hand_with_breaks("it")
    for rd, hdict in (("ZL", hands_zl), ("IT", hands_it)):
        for h in ("1", "2", "3", "5"):
            plain = m87_mod.to_plain(hdict[h])
            r2 = eval_same_body_front(plain, "N2_FOLIO_LASTCH_BENCH", lag=2, n_perm=200, seed=9940 + int(h))
            r3 = eval_same_body_front(plain, "N3_PARA_LASTCH_BENCH", lag=2, n_perm=200, seed=9950 + int(h))
            print(
                f"  H{h} ({rd}) (n={r2['tot']:3d}, h={r2['hits']:3d}) | "
                f"N2_Fol: {r2['hits']-r2['null_m']:+5.1f} z={r2['z']:+4.1f} ({r2['p']:3d}/200) | "
                f"N3_Par: {r3['hits']-r3['null_m']:+5.1f} z={r3['z']:+4.1f} ({r3['p']:3d}/200)"
            )

    forensic_aba_examples(b_zl, "CURRIER_B_ZL")
    forensic_aba_examples(b_it, "CURRIER_B_IT")


if __name__ == "__main__":
    main()
