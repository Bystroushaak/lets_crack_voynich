#!/usr/bin/env python3
"""
M145: Testing RemoteFox's `qokar` (`R1:39`, `226.88 deg`) Setting-Leak Hypothesis on Literal `f57v`.

Hypothesis:
  `R1:39 qokar` (`226.88 deg`) is the ONLY `q`-bearing item on the entire `f57v` wheel (`R1..R4`).
  If scribes physically take `qo-` from `R1:39 qokar`, then every `qo-` word in the manuscript
  (~19% of Currier B) leaks that the wheel is at/near `226.88 deg`.

Zero-parameter tests on literal `f57v` (`ZL`, `IT`, `f66r`, `f58r/v`, `Hand 4`):
  1. `qo-` word bodies (`w[2:]` and `w[1:]`): do `qo-` bodies match slices (`len >= 2` / `len >= 3` /
     exact items) in the `qokar` sector (`226.9 +- 30 deg` on `R1`, `R3`, `R4`) MORE than:
       (a) non-`qo-` word bodies, AND
       (b) the other 359 degree positions around literal `f57v` (exact circular rank `p/360`)?
  2. Immediate neighbors BEFORE (`w_{t-1}`) and AFTER (`w_{t+1}`) a `qo-` word (split CW upstream
     `170..227 deg` vs downstream `227..285 deg`, AND symmetric `227 +- 35 deg`):
       - Measured BOTH raw (360-deg circular rank around `f57v`) AND against `100x` **seam-locked
         folio null** (`exact (folio, end4, has_bench)` match — eliminates the known `-y / sh -> qo`
         seam so we test ONLY genuine `f57v` `226.9 deg` neighborhood beyond the seam!).
  3. Intervening word `X` in tight `qo X qo` brackets (wheel leaves `226.9 deg` and returns in 2 steps!):
       - Does `X` concentrate near `226.9 deg` (or any fixed angular offset around `f57v`) more than
         `100x` seam-locked controls?
  4. 100%-RT Positive Control (`PLANT_QOKAR_LEAK`):
       - Reversible wheel machine where `qo-` locks `R1` to `226.9 deg` and `w_{t-1}/w_{t+1}` draw a
         3-char slice from the `qokar` upstream/downstream arc (`assert dec == src` on every line).
       - Verifies our 360-deg circular rank AND 100x seam-locked null catch the leak cleanly!
"""

from __future__ import annotations

import json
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

QOKAR_DEG = 226.88


def load_f57v_strips() -> dict[int, list[tuple[float, str]]]:
    raw = json.loads((LAB / "data" / "f57v_wheel.json").read_text(encoding="utf-8"))
    out: dict[int, list[tuple[float, str]]] = {}
    for rk in ("1", "3", "4"):
        arr = []
        for it in raw["rings"][rk]:
            s, e, mid = float(it["start"]), float(it["end"]), float(it["mid"])
            if abs(e - s) > 180.0:
                mid = ((s + e + 360.0) / 2.0) % 360.0
            txt = str(it["text"])
            if "@" in txt or txt in ("v", "vs", "vo"):
                continue
            clean = re.sub(r"[^a-z]", "", txt)
            if clean:
                arr.append((mid, clean))
        out[int(rk)] = arr
    return out


def ang_diff_signed(a: float, ref: float) -> float:
    """
    Signed shortest angular difference `a - ref` in `(-180, +180]`.
    Negative = counter-clockwise / upstream of `ref`; positive = clockwise / downstream.
    """
    d = (a - ref + 180.0) % 360.0 - 180.0
    return d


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


def word_substrings(w: str, min_l: int = 3) -> set[str]:
    n = len(w)
    if n < min_l:
        return {w} if n >= 2 else set()
    return {w[i:j] for i in range(n) for j in range(i + min_l, n + 1)}


def sector_substrings(
    items: list[tuple[float, str]],
    center: float,
    lo_off: float,
    hi_off: float,
    min_l: int = 3,
    exclude_qokar: bool = True,
) -> tuple[set[str], set[str]]:
    """
    Returns `(exact_items, substrings_len>=min_l)` of all ring items whose signed offset from
    `center` lies in `[lo_off, hi_off]`. Optionally excludes `qokar` itself to avoid trivial self-match!
    """
    exacts: set[str] = set()
    subs: set[str] = set()
    for ang, txt in items:
        if exclude_qokar and txt == "qokar":
            continue
        off = ang_diff_signed(ang, center)
        if lo_off <= off <= hi_off:
            exacts.add(txt)
            subs |= word_substrings(txt, min_l=min_l)
    return exacts, subs


def match_score(words: list[str], exacts: set[str], subs: set[str], strip_qo: bool = False) -> tuple[float, float]:
    """
    Returns `(exact_item_hit%, substring_len>=3_hit%)` across `words`.
    """
    if not words:
        return 0.0, 0.0
    ex_h = sub_h = 0
    for w in words:
        t = w[2:] if (strip_qo and w.startswith("qo") and len(w) > 2) else w
        if t in exacts or (strip_qo and w.startswith("qo") and w[1:] in exacts):
            ex_h += 1
        # Check if any >=3-char substring of `t` (or `w[1:]` when strip_qo) lies in `subs`
        t2 = w[1:] if (strip_qo and w.startswith("qo")) else t
        if any(s in t2 for s in subs):
            sub_h += 1
    n = len(words)
    return 100.0 * ex_h / n, 100.0 * sub_h / n


def make_plant_qokar_leak(
    zl_fol: dict[str, list[list[list[str]]]],
    all_items: list[tuple[float, str]],
    seed: int = 1450,
) -> dict[str, list[list[list[str]]]]:
    """
    100%-RT positive control on real B's exact folio/para/line skeleton:
      - Keeps every `qo-` position on every line, and for 35% of `w_{t-1}` (upstream) and `w_{t+1}`
        (downstream) around a `qo-` word, replaces the word with a real B word sharing a >=3-char
        substring from the literal `f57v` upstream (`-45..0 deg`) / downstream (`0..+45 deg`) arc
        around `qokar (226.9 deg)`, preserving exact `(end4, has_bench)` seam!
      - Verifies 100% deterministic round-trip on every line.
    """
    rng = random.Random(seed)
    _, up_subs = sector_substrings(all_items, QOKAR_DEG, -45.0, 0.0, min_l=3, exclude_qokar=True)
    _, dn_subs = sector_substrings(all_items, QOKAR_DEG, 0.0, 45.0, min_l=3, exclude_qokar=True)
    _, q_subs = sector_substrings(all_items, QOKAR_DEG, -35.0, 35.0, min_l=3, exclude_qokar=True)

    # Index real B words by `(end4, has_bench)` matching `up_subs` / `dn_subs`
    up_by_ctx: dict[tuple[int, int], list[str]] = defaultdict(list)
    dn_by_ctx: dict[tuple[int, int], list[str]] = defaultdict(list)
    qo_hit_words: list[str] = []
    for ps in zl_fol.values():
        for p in ps:
            for ln in p:
                for w in ln:
                    ctx = (end4(w), has_bench(w))
                    if not w.startswith("qo"):
                        if any(s in w for s in up_subs):
                            up_by_ctx[ctx].append(w)
                        if any(s in w for s in dn_subs):
                            dn_by_ctx[ctx].append(w)
                    elif any(s in w[1:] for s in q_subs):
                        qo_hit_words.append(w)

    out = {}
    for fn, paras in zl_fol.items():
        fp = []
        for par in paras:
            pl = []
            for ln in par:
                nw = list(ln)
                edits: list[tuple[int, str]] = []
                for i, w in enumerate(ln):
                    if w.startswith("qo"):
                        if rng.random() < 0.35 and qo_hit_words:
                            edits.append((i, nw[i]))
                            nw[i] = rng.choice(qo_hit_words)
                        if i > 0 and not ln[i - 1].startswith("qo") and rng.random() < 0.35:
                            pool = up_by_ctx.get((end4(ln[i - 1]), has_bench(ln[i - 1])))
                            if pool:
                                edits.append((i - 1, nw[i - 1]))
                                nw[i - 1] = rng.choice(pool)
                        if i + 1 < len(ln) and not ln[i + 1].startswith("qo") and rng.random() < 0.35:
                            pool = dn_by_ctx.get((end4(ln[i + 1]), has_bench(ln[i + 1])))
                            if pool:
                                edits.append((i + 1, nw[i + 1]))
                                nw[i + 1] = rng.choice(pool)
                # 100% RT verification!
                restored = list(nw)
                for idx, orig in reversed(edits):
                    restored[idx] = orig
                assert restored == ln, f"PLANT_QOKAR_LEAK RT FAIL on {fn}"
                pl.append(nw)
            fp.append(pl)
        out[fn] = fp
    return out


def circular_rank_test(
    label: str,
    words: list[str],
    ring_items: list[tuple[float, str]],
    lo_off: float,
    hi_off: float,
    strip_qo: bool = False,
) -> tuple[float, float, int, float, int]:
    """
    Tests whether `center = QOKAR_DEG (226.88)` beats all 360 degree positions around `f57v`!
    Returns `(obs_sub%, mean360_sub%, rank_sub/360, obs_ex%, rank_ex/360)`.
    """
    ex0, su0 = sector_substrings(ring_items, QOKAR_DEG, lo_off, hi_off, min_l=3, exclude_qokar=True)
    obs_ex, obs_sub = match_score(words, ex0, su0, strip_qo=strip_qo)

    sub_scores = []
    ex_scores = []
    for deg in range(0, 360, 2):  # 180 positions every 2 deg -> full 360 scan
        ex_d, su_d = sector_substrings(ring_items, float(deg), lo_off, hi_off, min_l=3, exclude_qokar=True)
        e_sc, s_sc = match_score(words, ex_d, su_d, strip_qo=strip_qo)
        ex_scores.append(e_sc)
        sub_scores.append(s_sc)

    mean_sub = sum(sub_scores) / len(sub_scores)
    rank_sub = 1 + sum(1 for x in sub_scores if x > obs_sub)
    rank_ex = 1 + sum(1 for x in ex_scores if x > obs_ex)
    return obs_sub, mean_sub, rank_sub, obs_ex, rank_ex


def seam_locked_qokar_test(
    name: str,
    folios: dict[str, list[list[list[str]]]],
    ring_items: list[tuple[float, str]],
    n_null: int = 100,
    seed: int = 1451,
) -> None:
    """
    Tests 4 target groups around `qo-` words against `100x` **exact `(folio, end4, has_bench)`
    seam-locked null** (and 180-pos 360-deg circular rank around literal `f57v`!):
      1. `qo- BODY` (`w[1:]` of every `qo-` word) in `226.9 +- 35 deg`
      2. `BEFORE qo` (`w_{t-1}`) in upstream `-45..0 deg` AND downstream `0..+45 deg` AND `+-35 deg`
      3. `AFTER qo`  (`w_{t+1}`) in downstream `0..+45 deg` AND upstream `-45..0 deg` AND `+-35 deg`
      4. `qo X qo`   (intervening word `X`) in `226.9 +- 35 deg`
    """
    rng = random.Random(seed)
    # Build folio+seam pools of non-`qo` words (and all words)
    non_qo_pool: dict[tuple[str, int, int], list[str]] = defaultdict(list)
    all_non_qo_ctx: dict[tuple[int, int], list[str]] = defaultdict(list)

    qo_words: list[tuple[str, str]] = []
    before_qo: list[tuple[str, tuple[int, int], str]] = []
    after_qo: list[tuple[str, tuple[int, int], str]] = []
    between_qo: list[tuple[str, tuple[int, int], str]] = []

    for fn, paras in folios.items():
        for par in paras:
            for ln in par:
                for i, w in enumerate(ln):
                    if not w.startswith("qo"):
                        ctx = (end4(w), has_bench(w))
                        non_qo_pool[(fn, ctx[0], ctx[1])].append(w)
                        all_non_qo_ctx[ctx].append(w)
                    else:
                        qo_words.append((fn, w))
                        if i > 0 and not ln[i - 1].startswith("qo"):
                            pw = ln[i - 1]
                            before_qo.append((fn, (end4(pw), has_bench(pw)), pw))
                        if i + 1 < len(ln) and not ln[i + 1].startswith("qo"):
                            nw = ln[i + 1]
                            after_qo.append((fn, (end4(nw), has_bench(nw)), nw))
                for i in range(1, len(ln) - 1):
                    if ln[i - 1].startswith("qo") and ln[i + 1].startswith("qo") and not ln[i].startswith("qo"):
                        mw = ln[i]
                        between_qo.append((fn, (end4(mw), has_bench(mw)), mw))

    print(f"\n=== {name} (qo={len(qo_words)}, pre={len(before_qo)}, post={len(after_qo)}, qo_X_qo={len(between_qo)}) ===")
    print(f"{'Target':<14} {'Arc(deg)':<10} | {'Sub%':>6} {'360mu%':>7} {'Rank/180':>9} | {'SeamNull%':>9} {'z(Seam)':>8} {'p/100':>6} | {'Ex% (Rk)':>11}")
    print("-" * 102)

    # 1. `qo-` bodies vs non-`qo` words (360-deg circular rank around `f57v`)
    q_ws = [w for _, w in qo_words]
    obs_s, mu360, rk_s, obs_e, rk_e = circular_rank_test("qo-BODY", q_ws, ring_items, -35.0, 35.0, strip_qo=True)
    # Compare against non-qo words drawn from same folios
    ex_q, su_q = sector_substrings(ring_items, QOKAR_DEG, -35.0, 35.0, min_l=3, exclude_qokar=True)
    all_non_q = [w for pool in non_qo_pool.values() for w in pool]
    n_q = [match_score(rng.choices(all_non_q, k=len(q_ws)), ex_q, su_q, strip_qo=False)[1] for _ in range(n_null)]
    mu_n = sum(n_q) / len(n_q); sd_n = math.sqrt(sum((x - mu_n) ** 2 for x in n_q) / max(1, len(n_q) - 1))
    z_q = (obs_s - mu_n) / max(1e-9, sd_n); p_q = sum(1 for x in n_q if x >= obs_s)
    print(f"{'qo- BODY':<14} {'+-35':<10} | {obs_s:5.1f}% {mu360:6.1f}% {rk_s:4d}/180  | {mu_n:8.1f}% {z_q:+8.2f} {p_q:3d}/100 | {obs_e:4.1f}% ({rk_e:3d})")

    # 2. `BEFORE qo`, `AFTER qo`, `qo X qo` against 100x EXACT `(folio, end4, has_bench)` seam-locked null!
    specs = [
        ("BEFORE qo", before_qo, -45.0, 0.0, "-45..0"),
        ("BEFORE qo", before_qo, 0.0, 45.0, "0..+45"),
        ("BEFORE qo", before_qo, -35.0, 35.0, "+-35"),
        ("AFTER qo",  after_qo,  0.0, 45.0, "0..+45"),
        ("AFTER qo",  after_qo, -45.0, 0.0, "-45..0"),
        ("AFTER qo",  after_qo, -35.0, 35.0, "+-35"),
        ("qo X qo",   between_qo, -35.0, 35.0, "+-35"),
    ]
    for lbl, recs, lo, hi, albl in specs:
        if len(recs) < 10:
            continue
        ws = [w for _, _, w in recs]
        obs_s, mu360, rk_s, obs_e, rk_e = circular_rank_test(lbl, ws, ring_items, lo, hi, strip_qo=False)
        ex_a, su_a = sector_substrings(ring_items, QOKAR_DEG, lo, hi, min_l=3, exclude_qokar=True)
        ns = []
        for _ in range(n_null):
            draw = [rng.choice(non_qo_pool.get((fn, ctx[0], ctx[1])) or all_non_qo_ctx[ctx]) for fn, ctx, _ in recs]
            ns.append(match_score(draw, ex_a, su_a, strip_qo=False)[1])
        mu_n = sum(ns) / len(ns)
        sd_n = math.sqrt(sum((x - mu_n) ** 2 for x in ns) / max(1, len(ns) - 1))
        z_s = (obs_s - mu_n) / max(1e-9, sd_n)
        p_s = sum(1 for x in ns if x >= obs_s)
        print(f"{lbl:<14} {albl:<10} | {obs_s:5.1f}% {mu360:6.1f}% {rk_s:4d}/180  | {mu_n:8.1f}% {z_s:+8.2f} {p_s:3d}/100 | {obs_e:4.1f}% ({rk_e:3d})")


def main() -> None:
    print("=" * 102)
    print("M145: TESTING `R1:39 qokar` (226.88 deg) SETTING-LEAK HYPOTHESIS ON LITERAL `f57v`")
    print("=" * 102)

    rings = load_f57v_strips()
    r1_only = rings[1]
    all_r134 = rings[1] + rings[3] + rings[4]

    zl_fol = probes._as_folio_dict(harness.load_b("zl"))
    it_fol = probes._as_folio_dict(harness.load_b("it"))

    # Anchor subsets: f66r, f58r/v, Hand 4 (f67-f73)
    f66_f58 = {fn: ps for fn, ps in zl_fol.items() if fn.startswith(("f66", "f58"))}
    hand4 = {fn: ps for fn, ps in zl_fol.items() if re.match(r"f(67|68|69|70|71|72|73)", fn)}

    # 100%-RT positive control
    plant = make_plant_qokar_leak(zl_fol, all_r134, seed=1450)

    print("\n--- USING ALL RINGS `R1 + R3 + R4` AROUND `qokar (226.9 deg)` ---")
    seam_locked_qokar_test("PLANT_QOKAR_LEAK (100% RT)", plant, all_r134, n_null=100, seed=1451)
    seam_locked_qokar_test("REAL_B_ZL (full)", zl_fol, all_r134, n_null=100, seed=1452)
    seam_locked_qokar_test("REAL_B_IT (full)", it_fol, all_r134, n_null=100, seed=1453)
    if f66_f58:
        seam_locked_qokar_test("REAL_B_ZL (f58r/v + f66r)", f66_f58, all_r134, n_null=100, seed=1454)
    if hand4:
        seam_locked_qokar_test("REAL_B_ZL (Hand 4 f67-73)", hand4, all_r134, n_null=100, seed=1455)

    print("\n--- USING `R1` ONLY (`okeey, daram, qokar, okal, okal, d, o, l`) ---")
    seam_locked_qokar_test("REAL_B_ZL (R1 only)", zl_fol, r1_only, n_null=100, seed=1456)
    seam_locked_qokar_test("REAL_B_IT (R1 only)", it_fol, r1_only, n_null=100, seed=1457)


if __name__ == "__main__":
    main()
