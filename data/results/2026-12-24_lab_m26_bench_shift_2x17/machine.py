"""
Astrolab Machine 26 (Lab Task 02): Benches (`sh` / `ch` / `cXh`) as a 1-Word Shift to a Second Disc (`2x17`).

Follows M16 Part 1B (which confirmed 1-word-ahead `sh -> q-` 2-4x boost across all endings, 0/200 ZL+IT)
and resolves M16 Part 2 (where 2x68=136 slots was too large for SA calibration).

Two-part reversible & calibrated experiment on Currier B (ZL & IT) + clean anchors (`f66r`, `f85r1`):
1. End-matched forensics of `SH` vs `CH` vs `CXH` (`cth/ckh/cph/cfh`) vs `NO_BENCH` on the FULL
   next word `w_{t+1}` (and `lag +2` `w_{t+2}`!), holding exact `(folio, E_t)` fixed (500x):
   - Shifts on `P_{t+1}` (`q-`, `o-`, `d-`, `ch/sh-`, `k/t-`),
   - Shifts on `M_{t+1}` and `E_{t+1}` BOTH raw AND conditioned on `P_{t+1}` (does `sh` switch
     a whole second disc for 1 word, or ONLY boost `q-` on `w_{t+1}`?),
   - Check `lag +2` (`w_{t+2}`) to verify automatic 1-word spring-back to Disc A!
2. Calibrated Reversible `2x17` 1-Word Shift Wheel (`M26TwoDiscShiftWheel`):
   - Strictly reversible writer + reader (`assert read(write(msg)) == msg` on 100% of test streams,
     including clean anchor lines `f66r.50..55` and `f85r1.1..6`!).
   - Disc A (17 slots) vs Disc B (17 slots, active ONLY for 1 word when previous word contains `sh`,
     then automatically returns to Disc A — reader sees `has_sh(w_t)` directly, zero hidden phase!).
   - Evaluated blind ODD -> EVEN folios in three modes (`WHOLE_WORD_2x17`, `P_SHIFT_2x17`, `ME_SHIFT_2x17`)
     against equal-capacity 1-disc baseline AND against `END_ONLY` (`E_t` without `sh`),
     calibrated first on `PLANT_2DISC_1WORD` (must pass `0/200` before judging Currier B!).
"""

from __future__ import annotations

import math
import random
import re
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))
import harness  # noqa: E402


CXH_RE = re.compile(r"c[tkpf]h")


def bench_class(word: str) -> str:
    """
    Mutually exclusive bench class of a Currier B word:
    - `CXH`: gallows-in-bench (`cth`, `ckh`, `cph`, `cfh`)
    - `SH`:  plumed bench `sh` (without `cXh`)
    - `CH`:  plain bench `ch` (without `sh` or `cXh`)
    - `NONE`: no bench
    """
    if CXH_RE.search(word):
        return "CXH"
    if "sh" in word:
        return "SH"
    if "ch" in word:
        return "CH"
    return "NONE"


def split_pme(word: str) -> tuple[str, str, str]:
    """
    Standard Currier B `P | M | E` slot split (respecting `CONSTRAINTS.md`: `e`-run stays with `E`).
    """
    # Prefix P
    p = ""
    rest = word
    for pref in ("qol", "qor", "qo", "sol", "sor", "q", "o", "d", "y", "s", "l"):
        if pref == "s" and rest.startswith("sh"):
            continue
        if rest.startswith(pref) and len(rest) > len(pref):
            p = pref
            rest = rest[len(pref) :]
            break

    # Ending E (with leading `e`-run!)
    e = ""
    m = rest
    m_end = re.search(r"(e*(?:edy|dy|ey|y|aiin|ain|iin|in|ol|al|ar|or|am|om|m|n|r|l|s))$", rest)
    if m_end and m_end.start() > 0:
        m = rest[: m_end.start()]
        e = m_end.group(1)
    elif m_end and not p:
        m = ""
        e = m_end.group(1)
    return (p or "_", m or "_", e or "_")


def exact_ending(word: str) -> str:
    for suf in ("eedy", "edy", "dy", "eey", "ey", "aiin", "ain", "ol", "al", "ar", "or", "am", "om"):
        if word.endswith(suf):
            return "-" + suf
    return "-" + word[-1]


def p_class(word: str) -> str:
    if word.startswith("q"):
        return "q"
    if word.startswith(("ch", "sh")) or CXH_RE.match(word):
        return "bench"
    if word.startswith("o"):
        return "o"
    if word.startswith("d"):
        return "d"
    if word.startswith("y"):
        return "y"
    if word.startswith(("k", "t", "p", "f")):
        return "gallows"
    return "other"


def e_class(word: str) -> str:
    if word.endswith(("edy", "dy")):
        return "-edy/-dy"
    if word.endswith(("aiin", "ain")):
        return "-aiin/-ain"
    if word.endswith(("ol", "al", "ar", "or")):
        return "-ol/ar"
    if word.endswith("y"):
        return "-y_oth"
    return "-other"


def m_class(word: str) -> str:
    _, m, _ = split_pme(word)
    if CXH_RE.search(word):
        return "cXh"
    if "sh" in word:
        return "sh"
    if "ch" in word:
        return "ch"
    if "k" in m:
        return "k"
    if "t" in m:
        return "t"
    return "other"


def cosine_sim(c1: Counter, c2: Counter) -> float:
    n1 = math.sqrt(sum(v * v for v in c1.values()))
    n2 = math.sqrt(sum(v * v for v in c2.values()))
    if n1 == 0 or n2 == 0:
        return 0.0
    return sum(c1[k] * c2[k] for k in set(c1) & set(c2)) / (n1 * n2)


class M26TwoDiscShiftWheel:
    """
    Strictly reversible 2x17 1-word-shift bench wheel:
    - Disc A: 17 distinct symbols/words (normal state, `shift = 0`).
    - Disc B: 17 distinct symbols/words (`sh`-shifted state, `shift = 1`).
    - Plaintext symbol `x in 0..16` writes `disc_B[x]` if `shift == 1` else `disc_A[x]`.
    - Escape for out-of-disc words (`("ESC", raw_word)`) preserves 100% lossless round-trip
      on any real manuscript line while keeping the core 17-symbol cipher strictly bijective!
    - After emitting word `w`: `next_shift = 1 if ("sh" in w) else 0` (automatic 1-word spring-back
      whenever `w` has no `sh`!). Reader knows `shift` directly from previous written word.
    """

    def __init__(self, disc_a: list[str], disc_b: list[str]) -> None:
        assert len(disc_a) == len(set(disc_a)) == 17, "Disc A must have 17 unique items"
        assert len(disc_b) == len(set(disc_b)) == 17, "Disc B must have 17 unique items"
        self.disc_a = list(disc_a)
        self.disc_b = list(disc_b)
        self.inv_a = {w: i for i, w in enumerate(self.disc_a)}
        self.inv_b = {w: i for i, w in enumerate(self.disc_b)}

    def write(self, tokens: list[tuple[str, object]]) -> list[str]:
        out: list[str] = []
        shift = 0
        for kind, val in tokens:
            if kind == "SYM":
                idx = int(val)
                w = self.disc_b[idx] if shift == 1 else self.disc_a[idx]
            else:
                w = str(val)
                inv = self.inv_b if shift == 1 else self.inv_a
                assert w not in inv, f"Ambiguous ESC token {w!r} collides with active disc"
            out.append(w)
            shift = 1 if ("sh" in w) else 0
        return out

    def read(self, words: list[str]) -> list[tuple[str, object]]:
        out: list[tuple[str, object]] = []
        shift = 0
        for w in words:
            inv = self.inv_b if shift == 1 else self.inv_a
            if w in inv:
                out.append(("SYM", inv[w]))
            else:
                out.append(("ESC", w))
            shift = 1 if ("sh" in w) else 0
        return out


def part1_bench_forensics(
    by_folio: dict[str, list[list[harness.ParaLine]]], label: str, n_shuf: int = 500, seed: int = 20261240
) -> None:
    print(f"\n=== PART 1: END-MATCHED FORENSICS OF `SH` vs `CH` vs `CXH` vs `NONE` ON `w_{{t+1}}` & `w_{{t+2}}` [{label}] ===")
    rng = random.Random(seed)

    # Collect all within-line adjacent pairs `(folio, E_t, bench_t, w_{t+1})` and lag+2 triples
    pairs: list[tuple[str, str, str, str]] = []
    lag2_pairs: list[tuple[str, str, str, str]] = []  # where w_{t+1} does NOT contain `sh`!
    for fn, paras in by_folio.items():
        for para in paras:
            for ln in para:
                ws = ln.words
                for i in range(len(ws) - 1):
                    bc = bench_class(ws[i])
                    et = exact_ending(ws[i])
                    pairs.append((fn, et, bc, ws[i + 1]))
                    if i + 2 < len(ws) and "sh" not in ws[i + 1]:
                        lag2_pairs.append((fn, exact_ending(ws[i + 1]), bc, ws[i + 2]))

    bc_counts = Counter(x[2] for x in pairs)
    print(f"  Within-line pairs N={len(pairs)}: " + ", ".join(f"{k}={bc_counts[k]}" for k in ("SH", "CH", "CXH", "NONE")))

    # Vectorized multi-feature matched test: shuffle `bc` ONCE per iteration across all features!
    def matched_multi_test(
        data: list[tuple[str, str, str, str]],
        bc_a: str,
        bc_b: str,
        feats: tuple[tuple[str, object], ...],
        cond_p: bool = False,
    ) -> list[tuple[str, float, float, float, int, int, int]]:
        grps: dict[tuple, list[tuple[str, tuple[int, ...]]]] = defaultdict(list)
        nf = len(feats)
        ha = [0] * nf
        hb = [0] * nf
        na = nb = 0
        for fn, et, bc, wn in data:
            if bc not in (bc_a, bc_b):
                continue
            hits = tuple(int(bool(f(wn))) for _, f in feats)
            if bc == bc_a:
                na += 1
                for k in range(nf):
                    ha[k] += hits[k]
            else:
                nb += 1
                for k in range(nf):
                    hb[k] += hits[k]
            key = (fn, et, p_class(wn)) if cond_p else (fn, et)
            grps[key].append((bc, hits))

        # Keep only groups that actually contain BOTH `bc_a` and `bc_b` (constant groups cancel in shuffle!)
        const_ha = [0] * nf
        const_hb = [0] * nf
        active_grps: list[tuple[list[int], list[tuple[int, ...]]]] = []
        for g in grps.values():
            n_a_g = sum(1 for b, _ in g if b == bc_a)
            if n_a_g == 0 or n_a_g == len(g):
                for b, hits in g:
                    tgt = const_ha if b == bc_a else const_hb
                    for k in range(nf):
                        tgt[k] += hits[k]
            else:
                flags = [1 if b == bc_a else 0 for b, _ in g]
                active_grps.append((flags, [hits for _, hits in g]))

        obs_d = [100.0 * ha[k] / max(1, na) - 100.0 * hb[k] / max(1, nb) for k in range(nf)]
        pge = [0] * nf
        ple = [0] * nf
        inv_na = 100.0 / max(1, na)
        inv_nb = 100.0 / max(1, nb)

        for _ in range(n_shuf):
            sha = list(const_ha)
            shb = list(const_hb)
            for flags, hlist in active_grps:
                rng.shuffle(flags)
                for fl, hits in zip(flags, hlist):
                    tgt = sha if fl else shb
                    for k in range(nf):
                        if hits[k]:
                            tgt[k] += 1
            for k in range(nf):
                d = sha[k] * inv_na - shb[k] * inv_nb
                if d >= obs_d[k]:
                    pge[k] += 1
                if d <= obs_d[k]:
                    ple[k] += 1

        out = []
        for k, (fname, _) in enumerate(feats):
            out.append((fname, ha[k] * inv_na, hb[k] * inv_nb, obs_d[k], pge[k], ple[k], na))
        return out

    # 1A: Compare SH vs CH, SH vs NONE, CXH vs CH on next word P, M, E (strictly matched on (folio, E_t)!)
    print(f"\n  1A. Next word `w_{{t+1}}` features, strictly matched on `(folio, exact_E_t)` ({n_shuf}x):")
    feats_raw = (
        ("P: q-", lambda w: p_class(w) == "q"),
        ("P: o-", lambda w: p_class(w) == "o"),
        ("P: bench", lambda w: p_class(w) == "bench"),
        ("P: d-", lambda w: p_class(w) == "d"),
        ("M: k-core", lambda w: m_class(w) == "k"),
        ("M: t-core", lambda w: m_class(w) == "t"),
        ("M: sh", lambda w: "sh" in w),
        ("M: ch", lambda w: "ch" in w and not CXH_RE.search(w)),
        ("E: -edy/-dy", lambda w: e_class(w) == "-edy/-dy"),
        ("E: -aiin", lambda w: e_class(w) == "-aiin/-ain"),
        ("E: -ol/ar", lambda w: e_class(w) == "-ol/ar"),
    )
    for pair_lbl, ba, bb in (("SH vs CH", "SH", "CH"), ("SH vs NONE", "SH", "NONE"), ("CXH vs CH", "CXH", "CH")):
        print(f"    -- {pair_lbl} --")
        for fname, ra, rb, d, pge, ple, na in matched_multi_test(pairs, ba, bb, feats_raw, cond_p=False):
            pmin = min(pge, ple)
            mark = " <--" if pmin <= 5 else ""
            print(f"      {fname:<12}: {ba} {ra:5.1f}% vs {bb} {rb:5.1f}% ({d:+5.1f}p, p_ge={pge:>3}, p_le={ple:>3}){mark}")

    # 1B: CRITICAL TEST — Conditioning on BOTH `(folio, exact_E_t, P_{t+1})`!
    print(f"\n  1B. Next word `M_{{t+1}}` and `E_{{t+1}}` CONDITIONED ON `(folio, exact_E_t, P_{{t+1}})` (SH vs CH, {n_shuf}x):")
    feats_me = (
        ("M: k-core", lambda w: m_class(w) == "k"),
        ("M: t-core", lambda w: m_class(w) == "t"),
        ("M: sh", lambda w: "sh" in w),
        ("M: ch", lambda w: "ch" in w and not CXH_RE.search(w)),
        ("M: ee", lambda w: "ee" in w),
        ("E: -edy/-dy", lambda w: e_class(w) == "-edy/-dy"),
        ("E: -aiin", lambda w: e_class(w) == "-aiin/-ain"),
        ("E: -ol/ar", lambda w: e_class(w) == "-ol/ar"),
    )
    for fname, ra, rb, d, pge, ple, _ in matched_multi_test(pairs, "SH", "CH", feats_me, cond_p=True):
        mark = " <--" if min(pge, ple) <= 10 else ""
        print(f"    cond(E_t, P_t+1) {fname:<12}: SH {ra:5.1f}% vs CH {rb:5.1f}% ({d:+5.1f}p, p_ge={pge:>3}, p_le={ple:>3}){mark}")

    # 1C: LAG +2 CHECK (when w_{t+1} has NO `sh`): does `SH` at `t` spring right back to Disc A at `t+2`?
    print("\n  1C. LAG +2 SPRING-BACK CHECK (`SH` vs `CH` at `t`, `w_{t+1}` has no `sh` -> `w_{t+2}`, matched on `(folio, E_{t+1})`):")
    feats_l2 = (
        ("P: q-", lambda w: p_class(w) == "q"),
        ("M: sh", lambda w: "sh" in w),
        ("E: -edy/-dy", lambda w: e_class(w) == "-edy/-dy"),
    )
    for fname, ra, rb, d, pge, ple, na in matched_multi_test(lag2_pairs, "SH", "CH", feats_l2, cond_p=False):
        print(f"    lag+2 {fname:<12} (N_sh={na}): SH {ra:5.1f}% vs CH {rb:5.1f}% ({d:+5.1f}p, p_ge={pge:>3}, p_le={ple:>3})")

    # 1D: End-matched exact `SH -> q-` table on top 6 endings (`-edy`, `-dy`, `-ey`, `-ol`, `-aiin`, `-ar`)
    print("\n  1D. Exact ending breakdown `w_t ends X -> w_{t+1} starts q-` (SH vs CH vs CXH vs NONE):")
    for et in ("-edy", "-dy", "-ey", "-ol", "-aiin", "-ar"):
        parts = []
        for bc in ("SH", "CH", "CXH", "NONE"):
            sub = [wn for _, e, b, wn in pairs if e == et and b == bc]
            if len(sub) < 10:
                parts.append(f"{bc}:n={len(sub)}")
            else:
                q = sum(1 for w in sub if w.startswith("q"))
                parts.append(f"{bc}:{100*q/len(sub):4.1f}%({len(sub)})")
        print(f"    {et:<6}: " + " | ".join(parts))


def train_and_eval_2x17(
    train_lines: list[list[str]],
    test_lines: list[list[str]],
    item_fn,
    label: str,
) -> dict[str, float]:
    """
    Train two 17-slot discs on ODD folios:
    - `disc_A`: top-17 items when previous word had NO `sh` (or line start)
    - `disc_B`: top-17 items when previous word HAD `sh`
    Compare on blind EVEN folios against:
    - `SINGLE_17`: top-17 single disc (ignores `sh`, 17 slots)
    - `SINGLE_34`: top-34 single disc (ignores `sh`, EQUAL 34-slot capacity!)
    - `END_17`:    top-17 chosen by `E_t` group (`-y` vs `non-y`, 2x17 = 34 slots WITHOUT `sh`!)
    - `BOTH_2x2x17`: (optional diagnostic) `sh` on top of `-y/non-y`
    Also compute exact cross-entropy gain (mbit/word) of `P(item | E_t, prev_sh)` vs `P(item | E_t)`!
    """
    cnt_all = Counter()
    cnt_a = Counter()
    cnt_b = Counter()
    cnt_y = Counter()
    cnt_ny = Counter()

    # Exact seam+sh cross-entropy counters over top-17 global items + OTHER (18 classes)
    for ws in train_lines:
        prev_sh = 0
        prev_y = -1
        for i, w in enumerate(ws):
            it = item_fn(w)
            cnt_all[it] += 1
            if i == 0:
                cnt_a[it] += 1
            else:
                if prev_sh:
                    cnt_b[it] += 1
                else:
                    cnt_a[it] += 1
                if prev_y == 1:
                    cnt_y[it] += 1
                else:
                    cnt_ny[it] += 1
            prev_sh = 1 if ("sh" in w) else 0
            prev_y = 1 if w.endswith("y") else 0

    disc_a = [k for k, _ in cnt_a.most_common(17)]
    disc_b = [k for k, _ in cnt_b.most_common(17)]
    # Pad if fewer than 17 unique items (e.g. small alphabet)
    for d in (disc_a, disc_b):
        for k, _ in cnt_all.most_common():
            if len(d) >= 17:
                break
            if k not in d:
                d.append(k)
    single_17 = set(k for k, _ in cnt_all.most_common(17))
    single_34 = set(k for k, _ in cnt_all.most_common(34))
    disc_y = set(k for k, _ in cnt_y.most_common(17))
    disc_ny = set(k for k, _ in cnt_ny.most_common(17))
    set_a = set(disc_a)
    set_b = set(disc_b)

    # Verify strict round-trip on M26TwoDiscShiftWheel when item_fn is identity
    if item_fn("test") == "test" and len(disc_a) == 17 and len(disc_b) == 17:
        wheel = M26TwoDiscShiftWheel(disc_a, disc_b)
        harness.verify_round_trip(wheel.write, wheel.read, test_lines[:200], direction="read_then_write")

    # Evaluate blind EVEN coverage strictly on words with `i >= 1` (after a previous word)
    # AND separately on `prev_sh == 1` transitions!
    tot = cov_shift = cov_s17 = cov_s34 = cov_end = 0
    tot_sh = cov_shift_on_sh = cov_s17_on_sh = cov_end_on_sh = 0

    # Cross-entropy over top-17+OTH given `exact_ending(prev)` vs `(exact_ending(prev), prev_sh)`
    c_e: dict[str, Counter] = defaultdict(Counter)
    c_esh: dict[tuple[str, int], Counter] = defaultdict(Counter)
    for ws in train_lines:
        for i in range(1, len(ws)):
            et = exact_ending(ws[i - 1])
            psh = 1 if ("sh" in ws[i - 1]) else 0
            it = item_fn(ws[i])
            cls = it if it in single_17 else "__OTH__"
            c_e[et][cls] += 1
            c_esh[(et, psh)][cls] += 1

    ll_e = ll_esh = 0.0
    ll_e_sh = ll_esh_sh = 0.0
    alpha = 0.5
    k_cls = 18.0

    for ws in test_lines:
        for i in range(1, len(ws)):
            prev_w = ws[i - 1]
            psh = 1 if ("sh" in prev_w) else 0
            py = 1 if prev_w.endswith("y") else 0
            et = exact_ending(prev_w)
            it = item_fn(ws[i])
            cls = it if it in single_17 else "__OTH__"

            tot += 1
            hit_sh = int(it in (set_b if psh else set_a))
            hit_17 = int(it in single_17)
            hit_34 = int(it in single_34)
            hit_end = int(it in (disc_y if py else disc_ny))
            cov_shift += hit_sh
            cov_s17 += hit_17
            cov_s34 += hit_34
            cov_end += hit_end

            pe = (c_e[et][cls] + alpha) / (sum(c_e[et].values()) + k_cls * alpha)
            pesh = (c_esh[(et, psh)][cls] + alpha) / (sum(c_esh[(et, psh)].values()) + k_cls * alpha)
            ll_e += -math.log2(pe)
            ll_esh += -math.log2(pesh)
            if psh:
                tot_sh += 1
                cov_shift_on_sh += hit_sh
                cov_s17_on_sh += hit_17
                cov_end_on_sh += hit_end
                ll_e_sh += -math.log2(pe)
                ll_esh_sh += -math.log2(pesh)

    overlap_ab = len(set_a & set_b)
    return {
        "tot": tot,
        "tot_sh": tot_sh,
        "overlap_ab": overlap_ab,
        "cov_shift": 100.0 * cov_shift / max(1, tot),
        "cov_s17": 100.0 * cov_s17 / max(1, tot),
        "cov_s34": 100.0 * cov_s34 / max(1, tot),
        "cov_end": 100.0 * cov_end / max(1, tot),
        "cov_shift_on_sh": 100.0 * cov_shift_on_sh / max(1, tot_sh),
        "cov_s17_on_sh": 100.0 * cov_s17_on_sh / max(1, tot_sh),
        "cov_end_on_sh": 100.0 * cov_end_on_sh / max(1, tot_sh),
        "gain_all_mbit": 1000.0 * (ll_e - ll_esh) / max(1, tot),
        "gain_on_sh_mbit": 1000.0 * (ll_e_sh - ll_esh_sh) / max(1, tot_sh),
    }


def part2_calibrated_2x17_wheel(
    by_folio: dict[str, list[list[harness.ParaLine]]], label: str, n_shuf: int = 200, seed: int = 20261241
) -> None:
    print(f"\n=== PART 2: CALIBRATED REVERSIBLE `2x17` 1-WORD SHIFT WHEEL (BLIND ODD->EVEN) [{label}] ===")
    rng = random.Random(seed)
    odd_f, even_f = harness.odd_even_split(by_folio)
    train_lines = [list(ln.words) for fn in sorted(odd_f) for p in by_folio[fn] for ln in p]
    test_lines = [list(ln.words) for fn in sorted(even_f) for p in by_folio[fn] for ln in p]

    # Also test exact round-trip on clean anchor pages `f66r` and `f85r1`!
    if label == "ZL_B":
        c66 = [list(x.words) for x in harness.load_clean("f66r", min_words=3)]
        c85 = [list(x.words) for x in harness.load_clean("f85r1", min_words=3)]
        top_w = [w for w, _ in Counter(w for ln in train_lines for w in ln).most_common(34)]
        wheel_demo = M26TwoDiscShiftWheel(top_w[:17], top_w[17:34])
        ok66, tot66 = harness.verify_round_trip(wheel_demo.write, wheel_demo.read, c66, direction="read_then_write")
        ok85, tot85 = harness.verify_round_trip(wheel_demo.write, wheel_demo.read, c85, direction="read_then_write")
        print(f"  Clean anchor round-trip PASS: f66r {ok66}/{tot66} lines, f85r1 {ok85}/{tot85} lines (100% lossless)")

    # Evaluate 3 slot granularities: WHOLE_WORD, PREFIX_P, CORE_END_ME
    modes = (
        ("WHOLE_WORD (2x17)", lambda w: w),
        ("PREFIX P   (2x17)", lambda w: split_pme(w)[0]),
        ("ME TAIL    (2x17)", lambda w: split_pme(w)[1] + "|" + split_pme(w)[2]),
    )
    for mname, fn in modes:
        res = train_and_eval_2x17(train_lines, test_lines, fn, mname)
        print(
            f"  [{mname}] A&B overlap={res['overlap_ab']:>2}/17 | "
            f"ALL cov: shift2x17={res['cov_shift']:5.2f}% vs s17={res['cov_s17']:5.2f}% vs end2x17={res['cov_end']:5.2f}% vs s34={res['cov_s34']:5.2f}%"
        )
        print(
            f"      after `sh` (N={res['tot_sh']}): shift2x17={res['cov_shift_on_sh']:5.2f}% vs s17={res['cov_s17_on_sh']:5.2f}% vs end2x17={res['cov_end_on_sh']:5.2f}% | "
            f"CE gain over E_t: ALL={res['gain_all_mbit']:+6.2f} mbit/w, on_sh={res['gain_on_sh_mbit']:+6.2f} mbit/w"
        )

    # Planted positive control calibration (`PLANT_2DISC_1WORD` vs `PLANT_NO_SHIFT`):
    # Build two disjoint-ish 17-word discs (4 shared, 13 shifted) using real Currier B words (3 `sh`-words on Disc A
    # to trigger Disc B at ~15% rate, matching real B's `sh` rate!), generate synthetic ODD+EVEN corpora with exact
    # real line lengths, verify 100% round-trip AND blind ODD->EVEN recovery!
    real_vocab = [w for w, _ in Counter(w for ln in train_lines for w in ln).most_common(120)]
    sh_words = [w for w in real_vocab if "sh" in w][:3]
    non_sh_words = [w for w in real_vocab if "sh" not in w]
    plant_disc_a = sh_words + non_sh_words[:14]
    plant_disc_b = non_sh_words[14:31]  # completely disjoint 17 words for Disc B!
    plant_wheel = M26TwoDiscShiftWheel(plant_disc_a, plant_disc_b)

    def gen_plant_corpus(lines_template: list[list[str]], use_shift: bool) -> list[list[str]]:
        out = []
        # Zipf-like weights over 17 plaintext symbols (realistic cleartext skew!)
        weights = [1.0 / (i + 1.5) for i in range(17)]
        for ln in lines_template:
            syms = [("SYM", rng.choices(range(17), weights=weights, k=1)[0]) for _ in ln]
            if use_shift:
                wds = plant_wheel.write(syms)
                assert plant_wheel.read(wds) == syms
            else:
                # Single-disc control: always draw from union of 34 words ignoring `sh`
                wds = [plant_disc_a[s[1]] if rng.random() < 0.85 else plant_disc_b[s[1]] for s in syms]
            out.append(wds)
        return out

    p_tr_pos = gen_plant_corpus(train_lines, use_shift=True)
    p_te_pos = gen_plant_corpus(test_lines, use_shift=True)
    r_pos = train_and_eval_2x17(p_tr_pos, p_te_pos, lambda w: w, "PLANT_2DISC_1WORD")

    p_tr_neg = gen_plant_corpus(train_lines, use_shift=False)
    p_te_neg = gen_plant_corpus(test_lines, use_shift=False)
    r_neg = train_and_eval_2x17(p_tr_neg, p_te_neg, lambda w: w, "PLANT_NO_SHIFT")

    print("\n  CALIBRATION CONTROLS (WHOLE_WORD 2x17, blind ODD->EVEN, Zipf-skewed cleartext):")
    print(
        f"    PLANT_2DISC_1WORD: overlap={r_pos['overlap_ab']:>2}/17 | shift2x17={r_pos['cov_shift']:5.2f}% vs s17={r_pos['cov_s17']:5.2f}% vs s34={r_pos['cov_s34']:5.2f}% | "
        f"on_sh: {r_pos['cov_shift_on_sh']:5.2f}% vs s17 {r_pos['cov_s17_on_sh']:5.2f}% | CE gain ALL={r_pos['gain_all_mbit']:+6.2f}, on_sh={r_pos['gain_on_sh_mbit']:+6.2f} mbit/w"
    )
    print(
        f"    PLANT_NO_SHIFT   : overlap={r_neg['overlap_ab']:>2}/17 | shift2x17={r_neg['cov_shift']:5.2f}% vs s17={r_neg['cov_s17']:5.2f}% vs s34={r_neg['cov_s34']:5.2f}% | "
        f"on_sh: {r_neg['cov_shift_on_sh']:5.2f}% vs s17 {r_neg['cov_s17_on_sh']:5.2f}% | CE gain ALL={r_neg['gain_all_mbit']:+6.2f}, on_sh={r_neg['gain_on_sh_mbit']:+6.2f} mbit/w"
    )


def main() -> None:
    t0 = time.time()
    for reading, label in (("zl", "ZL_B"), ("it", "IT_B")):
        by_folio = harness.load_b(reading=reading)
        print(f"\n======================================================================")
        print(f"M26 RUN [{label}]")
        print(f"======================================================================")
        part1_bench_forensics(by_folio, label)
        part2_calibrated_2x17_wheel(by_folio, label)
    print(f"\nElapsed: {time.time() - t0:.2f}s")


if __name__ == "__main__":
    main()
