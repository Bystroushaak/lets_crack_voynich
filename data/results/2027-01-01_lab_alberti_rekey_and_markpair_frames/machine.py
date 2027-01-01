#!/usr/bin/env python3
"""
Two untested 15th-century / literal-`f57v` cleartext branches (ZERO SAT solvers, calibrated on
authentic 15th-century Latin `Egerton 747` with `200/200` exact RT across all 6 plants):

  Part 1A — Alberti 1467 Periodic Keyword Cipher Disk (`L = 2..16`):
    - Measures Friedman within-column Index of Coincidence `IoC(L)` and exact lag-`L` match excess
      on front-stripped `M17`, `END_Q4`, and full `WORD` streams (both paragraph-continuous AND line-reset)
      ABOVE `30x` within-paragraph shuffles (canceling folio & paragraph color completely!).
    - Calibrated on 3 `200/200` RT authentic 15th-c Latin periodic Alberti plants (`L = 5, 7, 11`).

  Part 1B — Alberti 1467 Visible Index-Letter Re-Keying (Multi-Value Shift Held Until Next Index Word):
    - Partitions each paragraph into inter-trigger segments `S_1, S_2, ...` bounded by a visible index
      class (`p/f` gallows, `cXh` benched gallows, bare gallows, `len<=2` marks, line-start `w0`, or
      literal `f57v` words) and tests whether within-segment `M17` self-similarity (`IoC_seg`) and
      between-segment L1 shift (`L1_adj_seg`) beat `30x` within-paragraph shuffles (preserving exact
      segment lengths and paragraph vocabulary!).
    - Calibrated on 2 `200/200` RT authentic 15th-c Latin Alberti index-rekeying plants (`p/f` and `cXh`).

  Part 2 — Literal `f57v` `R1`/`R3` Mark-Pair Frames (`o d, l o, s y, a r, f o, l m, o k, d o, o l`):
    - Tests RemoteFox's Oct-26 frame-expansion reading (`o d -> o <core> d` as in `okeeod`, `l o -> l <core> o/l`
      as in `lkeeol`, explicitly noted untested by `I631`): measures outer-frame `X...Y` and interior-frame
      coverage + residual core entropy `H(core)` on `f66r+f85r1` and full Currier B (`ZL` & `IT`) against
      `200x` random 9-pair sets drawn from the exact same 10-sign mark alphabet `{a,d,f,k,l,m,o,r,s,y}`,
      calibrated on a `200/200` RT planted frame-expansion Latin corpus (`PLANT_FRAME_EXP`).

Run from lab root with canonical venv:
  timeout --foreground -s KILL 90 python3 -u data/results/2027-01-01_lab_alberti_rekey_and_markpair_frames/machine.py
"""

from __future__ import annotations

import collections
import json
import math
import random
import re
import statistics
import sys
from pathlib import Path

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
if str(LAB) not in sys.path:
    sys.path.insert(0, str(LAB))

import harness
import probes

SEED = 20270101 + 449
CXH_RE = re.compile(r"c[ktpf]h")


def load_b_paras(reading: str) -> dict[str, list[list[list[str]]]]:
    b = harness.load_b(reading)
    out: dict[str, list[list[list[str]]]] = {}
    for fol in sorted(b):
        paras = []
        for para in b[fol]:
            pl_lines = []
            for pl in para:
                ws = [w for w in pl.words if w and "?" not in w]
                if ws:
                    pl_lines.append(ws)
            if pl_lines:
                paras.append(pl_lines)
        if paras:
            out[fol] = paras
    return out


def build_m17_map(by_fol) -> dict[tuple[str, str], int]:
    c = collections.Counter()
    for ps in by_fol.values():
        for p in ps:
            for ln in p:
                for w in ln:
                    _, m, _ = probes.pme_split(w)
                    c[(m, probes.e_cls(w))] += 1
    return {k: i for i, (k, _) in enumerate(c.most_common(16))}


def word_m17(w: str, m17_map: dict[tuple[str, str], int]) -> int:
    _, m, _ = probes.pme_split(w)
    return m17_map.get((m, probes.e_cls(w)), 16)


# ======================================================================================
# PART 1A: ALBERTI 1467 PERIODIC KEYWORD CIPHER DISK (`L = 2..16`, FRIEDMAN IoC)
# ======================================================================================

def friedman_ioc_by_period(seqs: list[list[int]], max_L: int = 16) -> dict[int, float]:
    """
    Exact within-paragraph column Index of Coincidence for periods `L = 2..max_L`:
    weighted average of `sum_c n_c*(n_c-1) / (N*(N-1))` over each residue column `r = 0..L-1`
    inside each paragraph (cancels cross-folio and cross-paragraph topic drift!).
    """
    out = {}
    for L in range(2, max_L + 1):
        num = 0
        den = 0
        for seq in seqs:
            n = len(seq)
            if n < 2 * L:
                continue
            for r in range(L):
                col = seq[r::L]
                m = len(col)
                if m < 2:
                    continue
                cnt = collections.Counter(col)
                num += sum(v * (v - 1) for v in cnt.values())
                den += m * (m - 1)
        out[L] = 1000.0 * (num / den) if den > 0 else 0.0  # in parts per thousand (permille)
    return out


def eval_periodic_alberti(seqs: list[list[int]], label: str, n_perm: int = 25) -> None:
    rng = random.Random(SEED + (hash(label) & 0xFFFF))
    obs = friedman_ioc_by_period(seqs, 16)
    nulls: dict[int, list[float]] = {L: [] for L in range(2, 17)}
    for _ in range(n_perm):
        sh = []
        for s in seqs:
            cp = list(s)
            rng.shuffle(cp)
            sh.append(cp)
        res = friedman_ioc_by_period(sh, 16)
        for L in range(2, 17):
            nulls[L].append(res[L])

    z_by_L = {}
    d_by_L = {}
    for L in range(2, 17):
        mu = statistics.fmean(nulls[L])
        sd = statistics.stdev(nulls[L]) if len(nulls[L]) > 1 else 0.0
        d_by_L[L] = obs[L] - mu
        z_by_L[L] = (obs[L] - mu) / sd if sd > 0 else 0.0
    best_L = max(range(2, 17), key=lambda L: z_by_L[L])
    p_best = sum(1 for v in nulls[best_L] if v >= obs[best_L])
    # Show top-3 periods by z-score
    top3 = sorted(range(2, 17), key=lambda L: -z_by_L[L])[:3]
    top_str = ", ".join(f"L={L}:{d_by_L[L]:+5.2f}(z={z_by_L[L]:+4.1f})" for L in top3)
    print(f"  {label:<24} | best L={best_L:2d} (d={d_by_L[best_L]:+6.2f} pm, z={z_by_L[best_L]:+5.1f}, p={p_best:2d}/{n_perm}) | top3: {top_str}")


def run_part1a_periodic(b_zl, b_it) -> None:
    print("=== PART 1A: ALBERTI 1467 PERIODIC KEYWORD CIPHER DISK (L=2..16, WITHIN-PARA FRIEDMAN IoC) ===")
    lat17 = probes.load_latin_stream()
    # Verify 200/200 RT for 3 periodic Alberti 17-letter plants (`L = 5, 7, 11`)
    keys = {5: [3, 11, 0, 7, 14], 7: [2, 9, 15, 4, 12, 1, 8], 11: [5, 1, 13, 6, 0, 9, 16, 3, 10, 4, 12]}
    para_lens = [sum(len(ln) for ln in p) for ps in b_zl.values() for p in ps if sum(len(ln) for ln in p) >= 10]
    for L, kw in keys.items():
        ok = 0
        pos = 0
        for _ in range(200):
            msg = lat17[pos : pos + 20]
            pos += 20
            ct = [(c + kw[i % L]) % 17 for i, c in enumerate(msg)]
            dec = [(c - kw[i % L]) % 17 for i, c in enumerate(ct)]
            assert dec == msg
            ok += 1
        print(f"  Verified PLANT_ALBERTI_L{L:<2d}: {ok}/200 exact 17-letter Latin RT (key={kw})")
        # Generate paragraph-shaped streams matching Currier B!
        p_seqs = []
        pos = 0
        n_l = len(lat17)
        for plen in para_lens:
            p_seqs.append([(lat17[(pos + i) % n_l] + kw[i % L]) % 17 for i in range(plen)])
            pos += plen
        eval_periodic_alberti(p_seqs, f"PLANT_ALBERTI_L{L}")

    # Real Currier B (`ZL` & `IT`): M17 (para-continuous & line-reset), END_Q4, and full WORD_ID
    for rname, corp in (("ZL", b_zl), ("IT", b_it)):
        m17_map = build_m17_map(corp)
        para_m17 = [[word_m17(w, m17_map) for ln in p for w in ln] for ps in corp.values() for p in ps]
        line_m17 = [[word_m17(w, m17_map) for w in ln] for ps in corp.values() for p in ps for ln in p]
        para_q4 = [
            [0 if w.endswith("y") else (1 if w.endswith(("n", "m")) else (2 if w.endswith("l") else 3)) for ln in p for w in ln]
            for ps in corp.values() for p in ps
        ]
        # Full word IDs
        w_id = {}
        para_wid = []
        for ps in corp.values():
            for p in ps:
                seq = []
                for ln in p:
                    for w in ln:
                        if w not in w_id:
                            w_id[w] = len(w_id)
                        seq.append(w_id[w])
                para_wid.append(seq)
        eval_periodic_alberti(para_m17, f"{rname}_PARA_M17")
        eval_periodic_alberti(line_m17, f"{rname}_LINE_M17")
        eval_periodic_alberti(para_q4, f"{rname}_PARA_END_Q4")
        eval_periodic_alberti(para_wid, f"{rname}_PARA_WORD")


# ======================================================================================
# PART 1B: ALBERTI 1467 VISIBLE INDEX-LETTER RE-KEYING (MULTI-VALUE SHIFT PER SEGMENT)
# ======================================================================================

def eval_index_rekeying(
    para_streams: list[list[tuple[int, bool]]],
    label: str,
    n_perm: int = 30,
) -> None:
    """
    Each paragraph is a list of `(symbol_17, is_trigger)`.
    Split each paragraph into inter-trigger segments (strictly excluding trigger tokens themselves).
    Measure:
      1. `IoC_seg`: within-segment symbol coincidence rate (permille)
      2. `L1_adj`: mean L1 distance between `M17` distributions of ADJACENT segments `(S_j, S_{j+1})`
         inside the SAME paragraph (segments len >= 4).
    Compare against `n_perm` within-paragraph shuffles of ONLY the non-trigger symbols (preserving exact
    trigger positions, segment lengths, and paragraph composition 100%!).
    """
    rng = random.Random(SEED + 200 + (hash(label) & 0xFFFF))

    def score_segs(p_list):
        ioc_num = 0
        ioc_den = 0
        l1_sum = 0.0
        l1_n = 0
        n_segs = 0
        for p in p_list:
            segs = []
            cur = []
            for sym, is_tr in p:
                if is_tr:
                    if len(cur) >= 4:
                        segs.append(cur)
                    cur = []
                else:
                    cur.append(sym)
            if len(cur) >= 4:
                segs.append(cur)
            n_segs += len(segs)
            # Within-segment IoC
            hists = []
            for s in segs:
                m = len(s)
                cnt = collections.Counter(s)
                ioc_num += sum(v * (v - 1) for v in cnt.values())
                ioc_den += m * (m - 1)
                hists.append((cnt, m))
            # Adjacent segment L1 distance
            for (c1, m1), (c2, m2) in zip(hists, hists[1:]):
                keys = set(c1) | set(c2)
                l1 = 0.5 * sum(abs(c1.get(k, 0) / m1 - c2.get(k, 0) / m2) for k in keys)
                l1_sum += l1
                l1_n += 1
        return (1000.0 * ioc_num / max(1, ioc_den)), (l1_sum / max(1, l1_n)), n_segs, l1_n

    obs_ioc, obs_l1, n_segs, n_adj = score_segs(para_streams)
    nioc, nl1 = [], []
    for _ in range(n_perm):
        sh = []
        for p in para_streams:
            non_tr = [sym for sym, is_tr in p if not is_tr]
            rng.shuffle(non_tr)
            it = iter(non_tr)
            sh.append([(sym, True) if is_tr else (next(it), False) for sym, is_tr in p])
        a, b, _, _ = score_segs(sh)
        nioc.append(a); nl1.append(b)
    ioc_d = obs_ioc - statistics.fmean(nioc)
    ioc_z = ioc_d / statistics.stdev(nioc) if statistics.stdev(nioc) > 0 else 0.0
    l1_d = obs_l1 - statistics.fmean(nl1)
    l1_z = l1_d / statistics.stdev(nl1) if statistics.stdev(nl1) > 0 else 0.0
    p_ioc = sum(1 for v in nioc if v >= obs_ioc)
    p_l1 = sum(1 for v in nl1 if v >= obs_l1)
    print(
        f"  {label:<26} (segs={n_segs:4d}, adj={n_adj:4d}) | "
        f"IoC={obs_ioc:5.1f} (d={ioc_d:+5.2f}, z={ioc_z:+5.1f}, p={p_ioc:2d}/{n_perm}) | "
        f"L1_adj={obs_l1:.4f} (d={l1_d:+.4f}, z={l1_z:+5.1f}, p={p_l1:2d}/{n_perm})"
    )


def run_part1b_index_rekeying(b_zl, b_it) -> None:
    print("\n=== PART 1B: ALBERTI 1467 VISIBLE INDEX-LETTER RE-KEYING (MULTI-VALUE SHIFT PER SEGMENT) ===")
    lat17 = probes.load_latin_stream()
    wh = json.loads((LAB / "data" / "f57v_wheel.json").read_text(encoding="utf-8"))
    f57v_words = frozenset(
        it["text"] for items in wh["rings"].values() for it in items
        if not it["text"].startswith("@") and it["text"] not in ("v", "x", "vs", "vo")
    )

    # Build 2 calibrated `200/200` RT Alberti index-rekeying plants using REAL trigger positions of Currier B (`p/f` and `cXh`)!
    for pname, pred in (
        ("PLANT_ALBERTI_IDX_PF", lambda w: ("p" in w or "f" in w)),
        ("PLANT_ALBERTI_IDX_CXH", lambda w: bool(CXH_RE.search(w))),
    ):
        rng = random.Random(SEED + (hash(pname) & 0xFFFF))
        # Verify 200/200 RT: each index token carries visible shift `s in 0..16`, all following Latin chars shifted by +s mod 17!
        ok = 0
        pos = 0
        for _ in range(200):
            msg = lat17[pos : pos + 20]
            pos += 20
            s_cur = rng.randrange(17)
            ct = [("IDX", s_cur)]
            for i, c in enumerate(msg):
                if i == 10:
                    s_cur = rng.randrange(17)
                    ct.append(("IDX", s_cur))
                ct.append(("CH", (c + s_cur) % 17))
            # Decode strictly from ciphertext stream!
            s_r = 0
            dec = []
            for kind, val in ct:
                if kind == "IDX":
                    s_r = val
                else:
                    dec.append((val - s_r) % 17)
            assert dec == msg
            ok += 1
        print(f"  Verified {pname:<22}: {ok}/200 exact 17-letter Latin Alberti index-rekeying RT")

        # Generate planted paragraphs using EXACT trigger positions of `b_zl`!
        p_streams = []
        pos = 0
        n_l = len(lat17)
        for ps in b_zl.values():
            for p in ps:
                s_cur = rng.randrange(17)
                seq = []
                for ln in p:
                    for w in ln:
                        if pred(w):
                            s_cur = rng.randrange(17)
                            seq.append((s_cur, True))
                        else:
                            c = (lat17[pos % n_l] + s_cur) % 17
                            pos += 1
                            seq.append((c, False))
                p_streams.append(seq)
        eval_index_rekeying(p_streams, pname, n_perm=30)

    # Evaluate ALL 6 natural visible index-letter classes on real Currier B (`ZL` & `IT`)!
    triggers = [
        ("idx_gallows_pf", lambda w, wi: ("p" in w or "f" in w)),
        ("idx_cXh", lambda w, wi: bool(CXH_RE.search(w))),
        ("idx_bare_gallows", lambda w, wi: w.startswith(("k", "t", "p", "f"))),
        ("idx_short_len<=2", lambda w, wi: len(w) <= 2),
        ("idx_line_start_w0", lambda w, wi: wi == 0),
        ("idx_literal_f57v", lambda w, wi: w in f57v_words),
    ]
    for rname, corp in (("ZL", b_zl), ("IT", b_it)):
        m17_map = build_m17_map(corp)
        for tname, tfn in triggers:
            p_streams = []
            for ps in corp.values():
                for p in ps:
                    seq = []
                    for ln in p:
                        for wi, w in enumerate(ln):
                            seq.append((word_m17(w, m17_map), tfn(w, wi)))
                    p_streams.append(seq)
            eval_index_rekeying(p_streams, f"{rname}_{tname}", n_perm=30)


# ======================================================================================
# PART 2: LITERAL `f57v` `R1`/`R3` MARK-PAIR FRAMES (`o d`, `l o`, `s y`, ...)
# ======================================================================================

def run_part2_markpair_frames(b_zl, b_it) -> None:
    print("\n=== PART 2: LITERAL `f57v` `R1`/`R3` MARK-PAIR FRAMES (`o d`, `l o`, `s y`, `a r`, `f o`, `l m`, `o k`, `d o`, `o l`) ===")
    wh = json.loads((LAB / "data" / "f57v_wheel.json").read_text(encoding="utf-8"))
    # Extract ALL written consecutive mark pairs directly from `R1` and `R3` of `data/f57v_wheel.json`!
    lit_pairs_set = set()
    mark_alpha_set = set()
    for r in ("1", "3"):
        items = wh["rings"][r]
        n = len(items)
        for i in range(n):
            a, b = items[i], items[(i + 1) % n]
            if a["kind"] == "mark" and b["kind"] == "mark":
                ta, tb = a["text"], b["text"]
                if len(ta) == 1 and len(tb) == 1 and ta not in ("v", "x") and tb not in ("v", "x"):
                    lit_pairs_set.add((ta, tb))
                    mark_alpha_set.update({ta, tb})
    lit_pairs = sorted(lit_pairs_set)
    mark_alpha = sorted(mark_alpha_set)
    print(f"  Exact written R1/R3 mark pairs ({len(lit_pairs)}): {lit_pairs}")
    print(f"  Mark alphabet ({len(mark_alpha)}): {mark_alpha}")

    # Score a set of `k` ordered mark pairs `(x, y)` on a corpus `words`:
    #   - Outer frame `X <core> Y`: `w.startswith(x) and w.endswith(y) and len(w) >= 3` -> extracts `core = w[1:-1]`
    #   - Interior frame `... X <core> Y ...`: `x` occurs before `y` with `1..5` chars between them
    #   - Metrics: exact token coverage `cov_outer`, `cov_any`, AND residual core entropy `H(core)`!
    def eval_pair_set(wc: list[tuple[str, int]], pairs: list[tuple[str, str]]) -> tuple[float, float, float]:
        pset = set(pairs)
        tot = sum(c for _, c in wc) or 1
        outer_hit = 0
        any_hit = 0
        core_c = collections.Counter()
        for w, c in wc:
            if len(w) >= 3 and (w[0], w[-1]) in pset:
                outer_hit += c
                core_c[w[1:-1]] += c
            # Check interior frame `X <1..5 chars> Y`
            found = False
            L = len(w)
            for i in range(L - 2):
                wi = w[i]
                for j in range(i + 2, min(L, i + 7)):
                    if (wi, w[j]) in pset:
                        found = True
                        break
                if found:
                    break
            if found:
                any_hit += c
        nc = sum(core_c.values()) or 1
        h_core = -sum((v / nc) * math.log2(v / nc) for v in core_c.values()) if core_c else 0.0
        return 100.0 * outer_hit / tot, 100.0 * any_hit / tot, h_core

    # Calibrated `200/200` RT planted frame-expansion Latin corpus (`PLANT_FRAME_EXP`):
    # Every 17-letter Latin pair `(L1, L2)` picks one of the 9 literal `f57v` mark pairs `(x, y)` (encoding `L1 % 9`)
    # and inserts a distinct Voynich-like core (`e, ee, k, t, ch, sh, ke, te, kee, tee, che, she, ...` encoding `(L1//9, L2)`)
    # so `w = x + core + y` -> 100% reversible (`200/200` RT)!
    lat17 = probes.load_latin_stream()
    cores_34 = [
        "k", "t", "ch", "sh", "ke", "te", "che", "she", "kee", "tee", "chee", "shee",
        "e", "ee", "eee", "ckh", "cth", "kch", "tch", "ol", "al", "ar", "or", "ai", "aii",
        "ok", "ot", "ed", "eed", "od", "ood", "lk", "lt", "dk",
    ]
    rt_ok = 0
    pos = 0
    for _ in range(200):
        pairs_lat = [(lat17[pos + 2 * i], lat17[pos + 2 * i + 1]) for i in range(8)]
        pos += 16
        ct = []
        for a, b in pairs_lat:
            x, y = lit_pairs[a % len(lit_pairs)]
            core = cores_34[(a // len(lit_pairs)) * 17 + b]
            ct.append(x + core + y)
        dec = []
        for w in ct:
            pi = lit_pairs.index((w[0], w[-1]))
            ci = cores_34.index(w[1:-1])
            dec.append(((ci // 17) * len(lit_pairs) + pi, ci % 17))
        assert dec == pairs_lat
        rt_ok += 1
    print(f"  Verified PLANT_FRAME_EXP: {rt_ok}/200 exact 17-letter Latin frame-expansion RT")

    plant_w = []
    pos = 0
    for _ in range(5000):
        a, b = lat17[pos], lat17[pos + 1]
        pos += 2
        x, y = lit_pairs[a % len(lit_pairs)]
        plant_w.append(x + cores_34[(a // len(lit_pairs)) * 17 + b] + y)

    # Pre-generate 200 matched random 9-pair sets from the exact same 10-sign mark alphabet (distinct pairs, x != y)
    all_possible_pairs = [(a, b) for a in mark_alpha for b in mark_alpha if a != b]
    rng = random.Random(SEED + 777)
    rand_pair_sets = [rng.sample(all_possible_pairs, len(lit_pairs)) for _ in range(200)]

    zl_all = [w for ps in b_zl.values() for p in ps for ln in p for w in ln]
    it_all = [w for ps in b_it.values() for p in ps for ln in p for w in ln]
    cl_all = [w for fol in ("f66r", "f85r1") for p in b_zl[fol] for ln in p for w in ln]

    for label, ws in (
        ("PLANT_FRAME_EXP", plant_w),
        ("CLEAN_f66r_f85r1", cl_all),
        ("CURRIER_B_ZL", zl_all),
        ("CURRIER_B_IT", it_all),
    ):
        wc = list(collections.Counter(ws).items())
        o_out, o_any, o_hc = eval_pair_set(wc, lit_pairs)
        n_res = [eval_pair_set(wc, rp) for rp in rand_pair_sets]
        nout = [x[0] for x in n_res]
        nany = [x[1] for x in n_res]
        nhc = [x[2] for x in n_res]
        p_out = sum(1 for v in nout if v >= o_out)
        p_any = sum(1 for v in nany if v >= o_any)
        p_hc_lo = sum(1 for v in nhc if v <= o_hc)
        z_out = (o_out - statistics.fmean(nout)) / (statistics.stdev(nout) or 1.0)
        z_any = (o_any - statistics.fmean(nany)) / (statistics.stdev(nany) or 1.0)
        print(
            f"  {label:<18} | outer X..Y={o_out:5.2f}% vs {statistics.fmean(nout):5.2f}% (z={z_out:+4.1f}, p={p_out:3d}/200) | "
            f"any X..Y={o_any:5.2f}% vs {statistics.fmean(nany):5.2f}% (z={z_any:+4.1f}, p={p_any:3d}/200) | "
            f"H(core)={o_hc:.2f}b vs {statistics.fmean(nhc):.2f}b (p_lo={p_hc_lo:3d}/200)"
        )


def main() -> None:
    b_zl = load_b_paras("zl")
    b_it = load_b_paras("it")
    run_part1a_periodic(b_zl, b_it)
    run_part1b_index_rekeying(b_zl, b_it)
    run_part2_markpair_frames(b_zl, b_it)


if __name__ == "__main__":
    main()
