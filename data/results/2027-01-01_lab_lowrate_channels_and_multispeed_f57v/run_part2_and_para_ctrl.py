#!/usr/bin/env python3
"""
Fast (~15s) completion of:
  1. Within-paragraph shuffled control for Part 1's `KT_EE_Q4`, `BIN_CH_SH`, `BIN_AIN_AIIN` vs `PLANT_1BIT/2BIT`
     (separating paragraph-level color from real low-rate cleartext!)
  2. Part 2: Multi-speed concentric gear ratios (`G1`, `G2`, `G3`) on literal drawn `f57v` (`12|3|4`, `SLICE`)
     with `PLANT_GEAR_G1` (`200/200` RT) vs `15x WIDTH_PRESERVED` & `15x KIND_STRATIFIED` dealt nulls.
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

SEED = 20270101 + 400


def eval_within_para_ctrl(fol_streams: dict[str, list[list[int]]], alpha_size: int, label: str, n_perm: int = 25) -> None:
    """Shuffle strictly WITHIN EACH PARAGRAPH (removes paragraph color drift, preserves true cleartext stream!)."""
    rng = random.Random(SEED + (hash(label) & 0xFFFF))
    orders = (2, 4, 6) if alpha_size == 2 else (2, 3, 4)
    obs_g = M.ngram_odd_even_gain(fol_streams, alpha_size, orders=orders)
    obs_l2 = M.lag_mi_mbit(fol_streams, 2)
    obs_l4 = M.lag_mi_mbit(fol_streams, 4)
    obs_hi = obs_g[orders[1]] - obs_g[orders[0]]
    obs_hi2 = obs_g[orders[2]] - obs_g[orders[0]]

    nhi, nhi2, nl2, nl4 = [], [], [], []
    for _ in range(n_perm):
        sh = {}
        for fol, seqs in fol_streams.items():
            nseqs = []
            for s in seqs:
                cp = list(s)
                rng.shuffle(cp)
                nseqs.append(cp)
            sh[fol] = nseqs
        gs = M.ngram_odd_even_gain(sh, alpha_size, orders=orders)
        nhi.append(gs[orders[1]] - gs[orders[0]])
        nhi2.append(gs[orders[2]] - gs[orders[0]])
        nl2.append(M.lag_mi_mbit(sh, 2))
        nl4.append(M.lag_mi_mbit(sh, 4))

    def fmt(obs, xs):
        mu, sd = statistics.fmean(xs), statistics.stdev(xs)
        d = obs - mu
        return d, (d / sd if sd > 0 else 0.0)

    k0, k1, k2 = orders
    dhi, zhi = fmt(obs_hi, nhi)
    dhi2, zhi2 = fmt(obs_hi2, nhi2)
    dl2, zl2 = fmt(obs_l2, nl2)
    dl4, zl4 = fmt(obs_l4, nl4)
    print(
        f"  {label:<24} [w-PARA shuf] | d(k{k1}-k{k0})={dhi:+5.1f}({zhi:+4.1f}) "
        f"d(k{k2}-k{k0})={dhi2:+5.1f}({zhi2:+4.1f}) | L2={dl2:+5.1f}({zl2:+4.1f}) L4={dl4:+5.1f}({zl4:+4.1f})"
    )


def run_fast_part2(b_zl) -> None:
    print("\n=== PART 2 (FAST): MULTI-SPEED CONCENTRIC GEARS ON LITERAL DRAWN f57v (`12|3|4`, `SLICE`) ===")
    rings = M.load_drawn_wheel()
    clean_events = []
    pid = 0
    lid = 0
    for fol in ("f66r", "f85r1"):
        for para in b_zl[fol]:
            for ln in para:
                for wi, w in enumerate(ln):
                    clean_events.append((pid, lid, wi, w))
                lid += 1
            pid += 1

    def eval_gears(events, label: str, n_null: int = 15):
        uniq = sorted({w for _, _, _, w in events})
        wb = {w: (1 << i) for i, w in enumerate(uniq)}
        by_left: dict[str, list[tuple[str, int]]] = collections.defaultdict(list)
        for w, bit in wb.items():
            for i in range(len(w) + 1):
                by_left[w[:i]].append((w[i:], bit))
        by_left_keys = frozenset(by_left.keys())
        ev_bits = [(p, l, wi, wb[w], w.endswith("y")) for p, l, wi, w in events]

        def build_24x24(rcfg):
            dt = {r: M.build_deg_table(rcfg[r]) for r in (1, 2, 3, 4)}
            wat = {r: [rcfg[r][dt[r][d]]["written"] for d in range(360)] for r in (1, 2, 3, 4)}
            r2_mids = [int(round(it["mid"])) % 360 for it in rcfg[2]]
            lcache, rcache, tcache = {}, {}, {}

            def tmask(w1, w2, w3, w4):
                k = (w1, w2, w3, w4)
                m = tcache.get(k)
                if m is not None:
                    return m
                lf = lcache.get((w1, w2))
                if lf is None:
                    p2 = ("", w2) if w2 else ("",)
                    lf = [x for x in {a + b for a in M.pref4(w1) for b in p2} if x in by_left_keys]
                    lcache[(w1, w2)] = lf
                rt = rcache.get((w3, w4))
                if rt is None:
                    rt = frozenset(c + d for c in M.sub4(w3) for d in M.suff4(w4))
                    rcache[(w3, w4)] = rt
                m = 0
                for L in lf:
                    for R, bit in by_left[L]:
                        if R in rt:
                            m |= bit
                tcache[k] = m
                return m

            tbl = [[0] * 24 for _ in range(24)]
            for i3 in range(24):
                a3 = i3 * 15
                for i4 in range(24):
                    a4 = i4 * 15
                    md = 0
                    for phi in r2_mids:
                        md |= tmask(wat[1][phi], wat[2][phi], wat[3][(phi - a3) % 360], wat[4][(phi - a4) % 360])
                    tbl[i3][i4] = md
            return tbl

        fast_steps = (1, 2, 4, 6, 18, 22)
        slow_steps = (0, 1, 2, 3, 6)
        # Pre-extract arrays for tight Python speed
        n_ev = len(ev_bits)
        ev_p = [x[0] for x in ev_bits]
        ev_l = [x[1] for x in ev_bits]
        ev_b = [x[3] for x in ev_bits]
        # Precompute cumulative `-y` count before each word for G3
        y_pref = []
        yc = 0
        for x in ev_bits:
            y_pref.append(yc)
            if x[4]:
                yc += 1

        def best_schedules(tbl):
            # Coarse init phase step=3 (8x8=64) + exact local refinement +-2 around top-2!
            def score_g1(o3, o4, sw, sl):
                sc = 0
                for t in range(n_ev):
                    if tbl[(o3 + ev_l[t] * sl) % 24][(o4 + t * sw) % 24] & ev_b[t]:
                        sc += 1
                return sc

            def score_g2(o3, o4, sw, sl):
                sc = 0
                for t in range(n_ev):
                    if tbl[(o3 + t * sw) % 24][(o4 + ev_l[t] * sl) % 24] & ev_b[t]:
                        sc += 1
                return sc

            def score_g3(o3, o4, sw, sp):
                sc = 0
                for t in range(n_ev):
                    if tbl[(o3 + ev_p[t] * sp) % 24][(o4 + y_pref[t] * sw) % 24] & ev_b[t]:
                        sc += 1
                return sc

            def optimize(score_fn):
                top = []
                for sw in fast_steps:
                    for sl in slow_steps:
                        for o3 in range(0, 24, 3):
                            for o4 in range(0, 24, 3):
                                top.append((score_fn(o3, o4, sw, sl), o3, o4, sw, sl))
                top.sort(reverse=True)
                best = top[0]
                for _, c3, c4, sw, sl in top[:3]:
                    for d3 in (-1, 0, 1):
                        for d4 in (-1, 0, 1):
                            o3, o4 = (c3 + d3) % 24, (c4 + d4) % 24
                            sc = score_fn(o3, o4, sw, sl)
                            if sc > best[0]:
                                best = (sc, o3, o4, sw, sl)
                return best[0], (best[1] * 15, best[2] * 15, best[3] * 15, best[4] * 15)

            return optimize(score_g1), optimize(score_g2), optimize(score_g3)

        obs1, obs2, obs3 = best_schedules(build_24x24(rings))
        rng = random.Random(SEED + 900 + (hash(label) & 0xFFFF))
        w1, w2, w3, k1, k2, k3 = [], [], [], [], [], []
        for _ in range(n_null):
            drw = {r: M.deal_preserve_width(rings[r], rng) for r in (1, 2, 3, 4)}
            drk = {r: M.deal_kind_stratified(rings[r], rng) for r in (1, 2, 3, 4)}
            a, b, c = best_schedules(build_24x24(drw))
            w1.append(a[0]); w2.append(b[0]); w3.append(c[0])
            a, b, c = best_schedules(build_24x24(drk))
            k1.append(a[0]); k2.append(b[0]); k3.append(c[0])

        def fmt(obs, xs):
            mu, sd = statistics.fmean(xs), statistics.stdev(xs)
            p = sum(1 for v in xs if v >= obs)
            z = (obs - mu) / sd if sd > 0 else 0.0
            return f"{obs:3d}/{len(events)} ({100*obs/len(events):4.1f}%) vs {mu:5.1f}+-{sd:4.1f} (z={z:+4.1f}, p={p:2d}/{len(xs)})"

        print(f"  [{label}]")
        print(f"    G1 (R4/word + R3/line)  best={obs1[1]} | W: {fmt(obs1[0], w1)} | K: {fmt(obs1[0], k1)}")
        print(f"    G2 (R3/word + R4/line)  best={obs2[1]} | W: {fmt(obs2[0], w2)} | K: {fmt(obs2[0], k2)}")
        print(f"    G3 (-y ratchet + R3/pa) best={obs3[1]} | W: {fmt(obs3[0], w3)} | K: {fmt(obs3[0], k3)}")

    # Calibrated 200/200 RT plant on literal drawn `f57v` `12|3|4`: o3=90, o4=135, sw=+30/w, sl=+45/l
    dt = {r: M.build_deg_table(rings[r]) for r in (1, 2, 3, 4)}
    wat = {r: [rings[r][dt[r][d]]["written"] for d in range(360)] for r in (1, 2, 3, 4)}
    r2_mids = [int(round(it["mid"])) % 360 for it in rings[2]]
    lat17 = probes.load_latin_stream()

    def build_st17(a3, a4):
        used, fwd, inv = set(), [""] * 17, {}
        for L in range(17):
            chosen = None
            for q in range(4):
                phi = r2_mids[q * 17 + L]
                cands = sorted(
                    {a + b + c + d for a in M.pref4(wat[1][phi]) for b in ("", wat[2][phi]) for c in M.sub4(wat[3][(phi - a3) % 360]) for d in M.suff4(wat[4][(phi - a4) % 360]) if 4 <= len(a + b + c + d) <= 7},
                    key=lambda s: (abs(len(s) - 5), s),
                )
                for cand in cands:
                    if cand not in used:
                        chosen = cand; break
                if chosen:
                    break
            assert chosen is not None
            used.add(chosen); fwd[L] = chosen; inv[chosen] = L
        return fwd, inv

    st_cache = {}
    o3_t, o4_t, sw_t, sl_t = 90, 135, 30, 45
    plant_events = []
    pos = 0
    for t, (p_i, l_i, wi, _) in enumerate(clean_events):
        st = ((o3_t + l_i * sl_t) % 360, (o4_t + t * sw_t) % 360)
        if st not in st_cache:
            st_cache[st] = build_st17(*st)
        plant_events.append((p_i, l_i, wi, st_cache[st][0][lat17[pos]]))
        pos += 1
    eval_gears(plant_events, "PLANT_GEAR_G1_(90,135,+30/w,+45/l)", n_null=15)
    eval_gears(clean_events, "REAL_f66r_f85r1", n_null=15)


def main():
    b_zl = M.load_b_paras("zl")
    b_it = M.load_b_paras("it")
    lat16 = [min(15, c) for c in probes.load_latin_stream()]

    print("\n=== PART 1B: WITHIN-PARAGRAPH SHUFFLE CONTROL (CANCELS PARAGRAPH COLOR DRIFT) ===")
    # Reconstruct 1b direct plant streams & real B channels
    def make_1d():
        out, pos = {}, 0
        for fol, paras in b_zl.items():
            seqs = []
            for p in paras:
                plen = sum(len(ln) for ln in p)
                n_ch = (plen + 3) // 4 + 1
                seqs.append([(lat16[(pos + k) % len(lat16)] >> s) & 1 for k in range(n_ch) for s in (3, 2, 1, 0)][:plen])
                pos += n_ch
            out[fol] = seqs
        return out

    def extract(by_fol, fn):
        out = {}
        for fol, paras in by_fol.items():
            seqs = [[v for ln in p for w in ln if (v := fn(w)) is not None] for p in paras]
            seqs = [s for s in seqs if len(s) >= 6]
            if seqs:
                out[fol] = seqs
        return out

    eval_within_para_ctrl(make_1d(), 2, "PLANT_1BIT_DIRECT")
    for rname, corp in (("ZL", b_zl), ("IT", b_it)):
        eval_within_para_ctrl(extract(corp, lambda w: None if ("k" in w) == ("t" in w) else ((0 if "k" in w else 2) | (1 if "ee" in w else 0))), 4, f"{rname}_KT_EE_Q4")
        eval_within_para_ctrl(extract(corp, lambda w: None if ("ch" in w) == ("sh" in w) else (0 if "ch" in w else 1)), 2, f"{rname}_BIN_CH_SH")
        eval_within_para_ctrl(extract(corp, lambda w: 1 if w.endswith("aiin") else (0 if w.endswith("ain") else None)), 2, f"{rname}_BIN_AIN_AIIN")

    run_fast_part2(b_zl)


if __name__ == "__main__":
    main()
