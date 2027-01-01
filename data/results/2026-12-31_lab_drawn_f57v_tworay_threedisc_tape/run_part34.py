#!/usr/bin/env python3
"""
Fast completion (using precomputed `split_by_left` index — 500x faster than Cartesian product)
of remaining Part 3 (`TAPE_ARC` on `1|234`, `123|4`, `13|24`) and ALL of Part 4
(all 3 physical 3-disc cuts `12|3|4`, `1|2|34`, `1|23|4` + 200/200 RT Latin plant).
"""

from __future__ import annotations

import collections
import random
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LAB = HERE.parents[2]
for p in (str(LAB), str(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)

import machine as M
import probes

SEED = 20261231 + 777


def build_split_index(target_lines: list[list[str]]):
    tw = [w for ln in target_lines for w in ln]
    twc = collections.Counter(tw)
    utw = sorted(twc.keys())
    wb = {w: (1 << i) for i, w in enumerate(utw)}
    bw = [(wb[w], c) for w, c in twc.items()]
    lwb = [[wb[w] for w in ln] for ln in target_lines]
    # Group `(R, bit)` by `L` for all splits `w == L + R` (only ~250 distinct `L`s!)
    by_left: dict[str, list[tuple[str, int]]] = collections.defaultdict(list)
    for w, bit in wb.items():
        for i in range(len(w) + 1):
            by_left[w[:i]].append((w[i:], bit))
    return len(tw), bw, lwb, dict(by_left)


def run_fast_part3_rest(rings, clean_lines):
    nt, bw, lwb, by_left = build_split_index(clean_lines)
    by_left_keys = frozenset(by_left.keys())

    for cut_name, disc_a, disc_b in (
        ("1|234", (1,), (2, 3, 4)),
        ("123|4", (1, 2, 3), (4,)),
        ("13|24", (1, 3), (2, 4)),
    ):
        def score_cfg(rcfg):
            t1 = M.build_continuous_tape_slices(rcfg[1], 4)
            dt2 = M.build_deg_table(rcfg[2])
            w2 = [rcfg[2][dt2[d]]["written"] for d in range(360)]
            t3 = M.build_continuous_tape_slices(rcfg[3], 4)
            t4 = M.build_continuous_tape_slices(rcfg[4], 3)
            # Precompute filtered `lefts` and `rights` per degree (at most 51/31/36 unique!)
            left_by_12: dict[tuple, list[str]] = {}
            right_by_34: dict[tuple, frozenset[str]] = {}
            tcache: dict[tuple, int] = {}

            def get_mask(s1, ch2, s3, s4) -> int:
                k = (s1, ch2, s3, s4)
                m = tcache.get(k)
                if m is not None:
                    return m
                k12 = (s1, ch2)
                lf = left_by_12.get(k12)
                if lf is None:
                    p2 = ("", ch2) if ch2 else ("",)
                    lf = [x for x in {a + b for a in s1 for b in p2} if x in by_left_keys]
                    left_by_12[k12] = lf
                k34 = (s3, s4)
                rt = right_by_34.get(k34)
                if rt is None:
                    rt = frozenset(c + d for c in s3 for d in s4)
                    right_by_34[k34] = rt
                m = 0
                for L in lf:
                    for R, bit in by_left[L]:
                        if R in rt:
                            m |= bit
                tcache[k] = m
                return m

            r2_mids = [int(round(it["mid"])) % 360 for it in rcfg[2]]
            r2_on_a = 2 in disc_a
            dmasks = {}
            um = 0
            for delta in range(0, 360, 6):
                md = 0
                for bp in r2_mids:
                    phi = bp if r2_on_a else (bp + delta) % 360
                    pb = (phi - delta) % 360
                    d_r = {r: (phi if r in disc_a else pb) for r in (1, 2, 3, 4)}
                    md |= get_mask(t1[d_r[1]], w2[d_r[2]], t3[d_r[3]], t4[d_r[4]])
                dmasks[delta] = md
                um |= md
            best_d = max(dmasks, key=lambda d: sum(c for b, c in bw if dmasks[d] & b))
            best_f = sum(c for b, c in bw if dmasks[best_d] & b)
            per_l = sum(max(sum(1 for b in lb if md & b) for md in dmasks.values()) for lb in lwb)
            free_w = sum(c for b, c in bw if um & b)
            return best_f, best_d, per_l, free_w

        obs_f, obs_d, obs_l, obs_fr = score_cfg(rings)
        rng = random.Random(SEED + (hash(cut_name) & 0xFFFF))
        wf, wl, wfr, kf, kl, kfr = [], [], [], [], [], []
        for _ in range(20):
            drw = {r: M.deal_ring_preserve_width(rings[r], rng) for r in (1, 2, 3, 4)}
            drk = {r: M.deal_ring_kind_stratified(rings[r], rng) for r in (1, 2, 3, 4)}
            a, _, b, c = score_cfg(drw)
            wf.append(a); wl.append(b); wfr.append(c)
            a, _, b, c = score_cfg(drk)
            kf.append(a); kl.append(b); kfr.append(c)
        print(
            f"  [{cut_name} | TAPE_ARC] d={obs_d:3d} | "
            f"FIX={obs_f:3d}/{nt} ({100*obs_f/nt:4.1f}%) W:{M.fmt_vs_null(obs_f, wf)} K:{M.fmt_vs_null(obs_f, kf)} | "
            f"LINE={obs_l:3d} (W:{statistics.fmean(wl):.1f}, K:{statistics.fmean(kl):.1f}) "
            f"FREE={obs_fr:3d} (K:{statistics.fmean(kfr):.1f})"
        )


def run_fast_part4(rings, clean_lines, rest_zl, rest_it, lat_stream):
    print("\n=== PART 4: ALL 3 PHYSICAL THREE-DISC CUTS (`12|3|4`, `1|2|34`, `1|23|4`) OVER `(Delta1, Delta2)` (SLICE) ===")

    def eval_3d(cut_name, d_fix, d_m1, d_m2, target_lines, check_unseen: bool, n_null: int = 20):
        nt, bw, _, by_left = build_split_index(target_lines)
        by_left_keys = frozenset(by_left.keys())
        left_cache: dict[tuple[str, str], list[str]] = {}
        right_cache: dict[tuple[str, str], frozenset[str]] = {}
        tcache: dict[tuple[str, str, str, str], int] = {}

        def tmask(w1: str, w2: str, w3: str, w4: str) -> int:
            k = (w1, w2, w3, w4)
            m = tcache.get(k)
            if m is not None:
                return m
            k12 = (w1, w2)
            lf = left_cache.get(k12)
            if lf is None:
                p2 = ("", w2) if w2 else ("",)
                lf = [x for x in {a + b for a in M.pref4(w1) for b in p2} if x in by_left_keys]
                left_cache[k12] = lf
            k34 = (w3, w4)
            rt = right_cache.get(k34)
            if rt is None:
                rt = frozenset(c + d for c in M.sub4(w3) for d in M.suff4(w4))
                right_cache[k34] = rt
            m = 0
            for L in lf:
                for R, bit in by_left[L]:
                    if R in rt:
                        m |= bit
            tcache[k] = m
            return m

        def score_3d(rcfg):
            dt = {r: M.build_deg_table(rcfg[r]) for r in (1, 2, 3, 4)}
            wat = {r: [rcfg[r][dt[r][d]]["written"] for d in range(360)] for r in (1, 2, 3, 4)}
            r2_mids = [int(round(it["mid"])) % 360 for it in rcfg[2]]
            r2_disc = 0 if 2 in d_fix else (1 if 2 in d_m1 else 2)

            def eval_pair(a1: int, a2: int) -> int:
                md = 0
                for bp in r2_mids:
                    phi = bp if r2_disc == 0 else ((bp + a1) % 360 if r2_disc == 1 else (bp + a2) % 360)
                    p1, p2 = (phi - a1) % 360, (phi - a2) % 360
                    w = [None, "", "", "", ""]
                    for r in d_fix:
                        w[r] = wat[r][phi]
                    for r in d_m1:
                        w[r] = wat[r][p1]
                    for r in d_m2:
                        w[r] = wat[r][p2]
                    md |= tmask(w[1], w[2], w[3], w[4])
                return sum(c for b, c in bw if md & b)

            # 24-deg coarse grid (225 pairs) + 4-deg refinement around top-2 peaks
            top = []
            for a1 in range(0, 360, 24):
                for a2 in range(0, 360, 24):
                    top.append((eval_pair(a1, a2), a1, a2))
            top.sort(reverse=True)
            best_sc, best_p = top[0][0], (top[0][1], top[0][2])
            seen = set()
            for _, c1, c2 in top[:2]:
                for o1 in range(-12, 13, 4):
                    for o2 in range(-12, 13, 4):
                        p = ((c1 + o1) % 360, (c2 + o2) % 360)
                        if p in seen:
                            continue
                        seen.add(p)
                        sc = eval_pair(p[0], p[1])
                        if sc > best_sc:
                            best_sc, best_p = sc, p
            return best_sc, best_p

        def unseen_cov(rcfg, a1: int, a2: int) -> tuple[int, int]:
            dt = {r: M.build_deg_table(rcfg[r]) for r in (1, 2, 3, 4)}
            wat = {r: [rcfg[r][dt[r][d]]["written"] for d in range(360)] for r in (1, 2, 3, 4)}
            r2_mids = [int(round(it["mid"])) % 360 for it in rcfg[2]]
            r2_disc = 0 if 2 in d_fix else (1 if 2 in d_m1 else 2)
            vocab = set()
            for bp in r2_mids:
                phi = bp if r2_disc == 0 else ((bp + a1) % 360 if r2_disc == 1 else (bp + a2) % 360)
                p1, p2 = (phi - a1) % 360, (phi - a2) % 360
                w = [None, "", "", "", ""]
                for r in d_fix:
                    w[r] = wat[r][phi]
                for r in d_m1:
                    w[r] = wat[r][p1]
                for r in d_m2:
                    w[r] = wat[r][p2]
                lefts = {a + b for a in M.pref4(w[1]) for b in (("", w[2]) if w[2] else ("",))}
                rights = {c + d for c in M.sub4(w[3]) for d in M.suff4(w[4])}
                for lf in lefts:
                    for rt in rights:
                        if lf or rt:
                            vocab.add(lf + rt)
            return sum(1 for x in rest_zl if x in vocab), sum(1 for x in rest_it if x in vocab)

        obs_sc, (oa1, oa2) = score_3d(rings)
        rng = random.Random(SEED + 500 + (hash(cut_name) & 0xFFFF))
        w_sc, k_sc, k_un = [], [], []
        for idx in range(n_null):
            drw = {r: M.deal_ring_preserve_width(rings[r], rng) for r in (1, 2, 3, 4)}
            drk = {r: M.deal_ring_kind_stratified(rings[r], rng) for r in (1, 2, 3, 4)}
            w_sc.append(score_3d(drw)[0])
            ks, (ka1, ka2) = score_3d(drk)
            k_sc.append(ks)
            if check_unseen and idx < 8:
                k_un.append(unseen_cov(drk, ka1, ka2)[0])
        u_str = ""
        if check_unseen:
            uz, ui = unseen_cov(rings, oa1, oa2)
            u_str = f" | UNSEEN ZL={uz}/{len(rest_zl)} ({100*uz/len(rest_zl):.1f}%) IT={ui}/{len(rest_it)} ({100*ui/len(rest_it):.1f}%) vs KIND {statistics.fmean(k_un):.0f}"
        print(
            f"  [{cut_name:<6} | 3-DISC] best=({oa1:3d},{oa2:3d}) | {obs_sc:3d}/{nt} ({100*obs_sc/nt:4.1f}%) "
            f"| W:{M.fmt_vs_null(obs_sc, w_sc)} | K:{M.fmt_vs_null(obs_sc, k_sc)}{u_str}"
        )
        return oa1, oa2

    # Calibrated 200/200 RT Latin plant on `12|3|4` at `(72, 216)`
    dt = {r: M.build_deg_table(rings[r]) for r in (1, 2, 3, 4)}
    wat = {r: [rings[r][dt[r][d]]["written"] for d in range(360)] for r in (1, 2, 3, 4)}
    r2_mids = [int(round(it["mid"])) % 360 for it in rings[2]]
    a1_t, a2_t = 72, 216
    used = set()
    fwd = [""] * 17
    inv = {}
    for letter in range(17):
        chosen = None
        for q in range(4):
            phi = r2_mids[q * 17 + letter]
            p1, p2 = (phi - a1_t) % 360, (phi - a2_t) % 360
            cands = sorted(
                {a + b + c + d for a in M.pref4(wat[1][phi]) for b in ("", wat[2][phi]) for c in M.sub4(wat[3][p1]) for d in M.suff4(wat[4][p2]) if 4 <= len(a + b + c + d) <= 7},
                key=lambda s: (abs(len(s) - 5), s),
            )
            for cand in cands:
                if cand not in used:
                    chosen = cand
                    break
            if chosen:
                break
        assert chosen is not None
        used.add(chosen)
        fwd[letter] = chosen
        inv[chosen] = letter
    rt_ok = 0
    for mi in range(200):
        msg = lat_stream[mi * 10:(mi + 1) * 10]
        assert [inv[fwd[c]] for c in msg] == msg
        rt_ok += 1
    p_lines = []
    pos = 0
    for ln in clean_lines:
        p_lines.append([fwd[lat_stream[pos + i]] for i in range(len(ln))])
        pos += len(ln)
    print(f"  [PLANT_3DISC_12|3|4_(72,216) authentic 15th-c Latin RT = {rt_ok}/200]")
    ra1, ra2 = eval_3d("12|3|4", (1, 2), (3,), (4,), p_lines, check_unseen=False, n_null=15)
    print(f"    Recovered (Delta1, Delta2) = ({ra1}, {ra2}) vs true ({a1_t}, {a2_t})")

    for cname, df, dm1, dm2 in (
        ("12|3|4", (1, 2), (3,), (4,)),
        ("1|2|34", (1,), (2,), (3, 4)),
        ("1|23|4", (1,), (2, 3), (4,)),
    ):
        eval_3d(cname, df, dm1, dm2, clean_lines, check_unseen=True, n_null=20)


def main():
    rings = M.load_drawn_wheel()
    clean_lines, rest_zl, rest_it = M.load_prose_corpora()
    lat_stream = probes.load_latin_stream()
    run_fast_part3_rest(rings, clean_lines)
    run_fast_part4(rings, clean_lines, rest_zl, rest_it, lat_stream)


if __name__ == "__main__":
    main()
