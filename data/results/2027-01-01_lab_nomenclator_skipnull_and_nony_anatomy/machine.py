#!/usr/bin/env python3
"""
Formal `ADJ (gap=0)` vs `BRIDGED (gap>=1)` skip-null falsification of the open cell
`fifteenth-century-nomenclator-homophones-plus-nulls` AND forensic 2x2 anatomy of the
`+31.1 / +20.1 mbit` directly-adjacent `non-y -> non-y` signal in Currier B (`ZL` & `IT`):

  Part 1 — Skip-Null Snap-Back Test (`ADJ gap=0` vs `BRIDGED gap>=1`, `40x` within-folio kept-word shuffle):
    - Calibrates on 3 authentic 15th-century Latin (`Egerton 747`, `Trotula`, `De Balneis`)
      nomenclator plants (`200/200` exact cleartext RT each, `35%` strictly disjoint skippable nulls):
        1. `PLANT_NULL_TOP80` (nulls = top-80 frequent B words)
        2. `PLANT_NULL_ENDY`  (nulls = `-y` ending B words; content = non-`-y` B words)
        3. `PLANT_NULL_F57V`  (nulls = literal drawn `f57v` words; content = non-`f57v` B words)
    - Evaluates all 12 natural candidate null classes (`top-40/80/150`, `len<=3`, `end -y`, `end -n/-m`,
      `end -l/-r`, `front qo-`, `front ch-/sh-`, `front o-`, `literal f57v words`, `literal f57v bodies`)
      on `REAL_CURRIER_B_ZL`, `REAL_CURRIER_B_IT`, and `SEAM_ONLY` on BOTH `d1|fe` CMI and `R3` bigram excess.

  Part 2 — Forensic 2x2 Anatomy of Directly-Adjacent (`gap=0`) `d1|fe` in Currier B (`ZL` & `IT`):
    - Measures `d1|fe` CMI (`40x` within-folio shuffle, diff-body) across all 4 quadrants:
      `(-y -> -y)`, `(-y -> non-y)`, `(non-y -> -y)`, `(non-y -> non-y)`.
    - Ablation ladder on `(non-y -> non-y)`: drop `len<=3`, drop top-10 connectors (`ol/al/ar/or/aiin/daiin/...`),
      drop top-20 repeated bigrams, restrict to long words (`len>=5` both), and split by Hand 2 vs Hand 3.
    - Prints the top-15 highest-PMI `(w1, w2)` pairs driving `(non-y -> non-y)` on real Currier B.

Run from lab root with canonical venv:
  timeout --foreground -s KILL 90 ~/astrolab_lab/.venv/bin/python3 -u runs/neon_astrolab/2027-01-01_nomenclator_skipnull_and_nony_anatomy/machine.py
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

LAB = Path(__file__).resolve().parents[3]
if str(LAB) not in sys.path:
    sys.path.insert(0, str(LAB))

import harness
import probes

SEED = 20270101

FINE_ENDS = (
    "eedy", "edy", "ody", "dy", "ey", "y",
    "aiin", "ain", "iin", "in",
    "ol", "al", "l",
    "or", "ar", "r",
    "am", "s",
)


def fine_end(w: str) -> str:
    for e in FINE_ENDS:
        if w.endswith(e):
            return e
    return "oth"


def body_key(w: str) -> str:
    for p in ("qo", "ol", "ok", "ot", "o", "y", "d", "s", "l"):
        if w.startswith(p) and len(w) - len(p) >= 3:
            return w[len(p):]
    return w


def cmi_bits(triples: list[tuple]) -> float:
    n = len(triples)
    if n < 2:
        return 0.0
    cz = collections.Counter()
    cxz = collections.Counter()
    cyz = collections.Counter()
    cxyz = collections.Counter()
    for x, y, z in triples:
        cz[z] += 1
        cxz[(x, z)] += 1
        cyz[(y, z)] += 1
        cxyz[(x, y, z)] += 1
    inv = 1.0 / n
    return sum(
        (c * inv) * math.log2((c * cz[z]) / (cxz[(x, z)] * cyz[(y, z)]))
        for (x, y, z), c in cxyz.items()
    )


def load_b_lines_and_hands(reading: str) -> tuple[dict[str, list[list[str]]], dict[str, int]]:
    b = harness.load_b(reading)
    by_fol: dict[str, list[list[str]]] = {}
    hands: dict[str, int] = {}
    for fol in sorted(b):
        lns = []
        hand_val = -1
        for para in b[fol]:
            for pl in para:
                if hand_val < 0 and hasattr(pl, "hand"):
                    hand_val = pl.hand
                ws = [w for w in pl.words if w and "?" not in w]
                if ws:
                    lns.append(ws)
        if lns:
            by_fol[fol] = lns
            hands[fol] = hand_val
    return by_fol, hands


def load_latin_words(min_words: int = 35000) -> list[str]:
    words: list[str] = []
    for name in (
        "latin_herbarium_egerton747.txt",
        "latin_trotula.txt",
        "latin_viterbo_de_balneis.txt",
    ):
        txt = (probes.PERIOD_DIR / name).read_text(encoding="utf-8", errors="ignore").lower()
        words.extend(re.findall(r"[a-z]{2,}", txt))
        if len(words) >= min_words:
            break
    return words


def pack_ctr(ctr: dict[str, int]) -> tuple[list[str], list[int]]:
    ks = list(ctr.keys())
    cw = []
    tot = 0
    for k in ks:
        tot += max(1, int(ctr[k]))
        cw.append(tot)
    return ks, cw


def sample_cw(packed: tuple[list[str], list[int]], rng: random.Random) -> str:
    xs, cw = packed
    r = rng.randrange(cw[-1])
    lo, hi = 0, len(cw) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if cw[mid] > r:
            hi = mid
        else:
            lo = mid + 1
    return xs[lo]


# ======================================================================================
# CALIBRATED 200/200 RT LATIN NOMENCLATOR PLANTS (FOR ANY NULL CLASS!)
# ======================================================================================

def build_nomenclator_plant(
    b_fol_lns: dict[str, list[list[str]]],
    lat_words: list[str],
    null_pred,
    null_rate: float,
    seed: int,
    max_k: int = 4,
) -> tuple[dict[str, list[list[str]]], int]:
    """
    Build a 100%-reversible (`200/200` RT) 15th-c Latin nomenclator whose skippable null words
    are strictly `{w : null_pred(w)}` (seam-conditioned) and content words are strictly disjoint
    `{w : not null_pred(w)}` (homophonic `K<=max_k` on authentic 15th-c Latin!).
    """
    rng = random.Random(seed)
    all_b = [w for lns in b_fol_lns.values() for ln in lns for w in ln]
    b_wc = collections.Counter(all_b)
    b_types = [w for w, _ in b_wc.most_common()]

    seam_w: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    seam_f: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    p_c, m_c, e_c = collections.Counter(), collections.Counter(), collections.Counter()
    for lns in b_fol_lns.values():
        for ln in lns:
            prev = "<BOS>"
            for w in ln:
                pr, mi, en = probes.pme_split(w)
                p_c[pr] += 1
                if mi:
                    m_c[mi] += 1
                if en:
                    e_c[en] += 1
                seam_w[prev][w] += 1
                seam_f[prev][pr] += 1
                prev = fine_end(w)

    null_pool_words = [w for w in b_types if null_pred(w)]
    assert null_pool_words, "Empty null pool!"
    null_seam: dict[str, tuple[list[str], list[int]]] = {}
    for fe, ctr in seam_w.items():
        sub = {w: c for w, c in ctr.items() if null_pred(w)}
        if not sub:
            sub = {w: b_wc[w] for w in null_pool_words[:40]}
        null_seam[fe] = pack_ctr(sub)

    fe_front_prob = {
        fe: {k: v / (sum(ctr.values()) or 1) for k, v in ctr.items()}
        for fe, ctr in seam_f.items()
    }

    # Content pool: strictly `not null_pred(w)` (real B words + unobserved real `P+M+E` combos)
    content_pool = [w for w in b_types if not null_pred(w)]
    seen_c = set(content_pool)
    top_p = [k for k, _ in p_c.most_common(12)]
    top_m = [k for k, _ in m_c.most_common(120)]
    top_e = [k for k, _ in e_c.most_common(25)]
    for mi in top_m:
        for en in top_e:
            for pr in top_p:
                cand = pr + mi + en
                if cand not in seen_c and 3 <= len(cand) <= 10 and not null_pred(cand):
                    seen_c.add(cand)
                    content_pool.append(cand)
                    if len(content_pool) >= 30000:
                        break
            if len(content_pool) >= 30000:
                break
        if len(content_pool) >= 30000:
            break

    lat_slice = lat_words[: len(all_b) + 2000]
    lat_wc = collections.Counter(lat_slice)
    lat_ranked = [w for w, _ in lat_wc.most_common()]
    ks = [1 if lat_wc[w] <= 2 else (min(2, max_k) if lat_wc[w] <= 6 else (min(4, max_k) if lat_wc[w] <= 20 else max_k)) for w in lat_ranked]
    fwd: dict[str, list[str]] = {w: [] for w in lat_ranked}
    inv: dict[str, str] = {}
    pi = 0
    for layer in range(max_k):
        for lw, ki in zip(lat_ranked, ks):
            if layer < ki:
                bw = content_pool[pi]
                pi += 1
                fwd[lw].append(bw)
                inv[bw] = lw

    def pick_seam(cands: list[str], prev_fe: str) -> str:
        if len(cands) == 1:
            return cands[0]
        fp = fe_front_prob.get(prev_fe, {})
        wts = [max(0.02, fp.get(probes.pme_split(w)[0], 0.02)) for w in cands]
        r = rng.random() * sum(wts)
        acc = 0.0
        for w, wt in zip(cands, wts):
            acc += wt
            if acc >= r:
                return w
        return cands[-1]

    # Verify 200/200 exact cleartext RT!
    rt_ok = 0
    pos = 0
    for _ in range(200):
        chunk = [w for w in lat_words[pos:pos + 8] if w in fwd]
        pos += 8
        prev = "<BOS>"
        ct = []
        for lw in chunk:
            while rng.random() < null_rate and len(ct) < 22:
                nw = sample_cw(null_seam.get(prev) or null_seam["<BOS>"], rng)
                ct.append(nw)
                prev = fine_end(nw)
            w = pick_seam(fwd[lw], prev)
            ct.append(w)
            prev = fine_end(w)
        dec = [inv[w] for w in ct if not null_pred(w)]
        assert dec == chunk
        rt_ok += 1

    # Generate full planted corpus matching Currier B line shapes
    out: dict[str, list[list[str]]] = {}
    wpos = 0
    n_lw = len(lat_words)
    for fol, lns in b_fol_lns.items():
        olns = []
        for ln in lns:
            prev = "<BOS>"
            row = []
            for _ in ln:
                if rng.random() < null_rate:
                    w = sample_cw(null_seam.get(prev) or null_seam["<BOS>"], rng)
                else:
                    lw = lat_words[wpos % n_lw]
                    wpos += 1
                    while lw not in fwd:
                        lw = lat_words[wpos % n_lw]
                        wpos += 1
                    w = pick_seam(fwd[lw], prev)
                row.append(w)
                prev = fine_end(w)
            olns.append(row)
        out[fol] = olns
    return out, rt_ok


def build_seam_only(b_fol_lns: dict[str, list[list[str]]], seed: int) -> dict[str, list[list[str]]]:
    rng = random.Random(seed)
    seam_w: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    for lns in b_fol_lns.values():
        for ln in lns:
            prev = "<BOS>"
            for w in ln:
                seam_w[prev][w] += 1
                prev = fine_end(w)
    packed = {fe: pack_ctr(ctr) for fe, ctr in seam_w.items()}
    out = {}
    for fol, lns in b_fol_lns.items():
        olns = []
        for ln in lns:
            prev = "<BOS>"
            row = []
            for _ in ln:
                w = sample_cw(packed.get(prev) or packed["<BOS>"], rng)
                row.append(w)
                prev = fine_end(w)
            olns.append(row)
        out[fol] = olns
    return out


# ======================================================================================
# PART 1: ADJ (gap=0) vs BRIDGED (gap>=1) SKIP-NULL EVALUATOR
# ======================================================================================

def eval_adj_vs_bridged(
    fol_lns: dict[str, list[list[str]]],
    skip_pred,
    n_perm: int = 35,
    seed: int = SEED,
) -> dict[str, float]:
    rng = random.Random(seed)
    # Build M17 on kept words
    c = collections.Counter()
    tot_all = 0
    tot_skip = 0
    for lns in fol_lns.values():
        for ln in lns:
            for w in ln:
                tot_all += 1
                if skip_pred(w):
                    tot_skip += 1
                else:
                    _, m, _ = probes.pme_split(w)
                    c[(m, probes.e_cls(w))] += 1
    m17 = {k: i for i, (k, _) in enumerate(c.most_common(16))}

    def extract(flns):
        adj_t, br_t = [], []
        adj_bg, br_bg = collections.Counter(), collections.Counter()
        for lns in flns.values():
            for ln in lns:
                prev_k = None
                gap = 0
                for w in ln:
                    if skip_pred(w):
                        if prev_k is not None:
                            gap += 1
                    else:
                        cur = (m17.get((probes.pme_split(w)[1], probes.e_cls(w)), 16), fine_end(w), body_key(w), w)
                        if prev_k is not None:
                            if gap == 0:
                                adj_bg[(prev_k[3], cur[3])] += 1
                                if prev_k[2] != cur[2]:
                                    adj_t.append((prev_k[0], cur[0], prev_k[1]))
                            else:
                                br_bg[(prev_k[3], cur[3])] += 1
                                if prev_k[2] != cur[2]:
                                    br_t.append((prev_k[0], cur[0], prev_k[1]))
                        prev_k = cur
                        gap = 0
        r3_a = sum(v for v in adj_bg.values() if v >= 2) / max(1, sum(adj_bg.values()))
        r3_b = sum(v for v in br_bg.values() if v >= 2) / max(1, sum(br_bg.values()))
        return 1000.0 * cmi_bits(adj_t), 1000.0 * cmi_bits(br_t), 100.0 * r3_a, 100.0 * r3_b, len(adj_t), len(br_t)

    oa, ob, ora, orb, na_cnt, nb_cnt = extract(fol_lns)
    na, nb, nra, nrb = [], [], [], []
    for _ in range(n_perm):
        sh = {}
        for fol, lns in fol_lns.items():
            kept = [w for ln in lns for w in ln if not skip_pred(w)]
            rng.shuffle(kept)
            ki = 0
            nlns = []
            for ln in lns:
                row = []
                for w in ln:
                    if skip_pred(w):
                        row.append(w)
                    else:
                        row.append(kept[ki])
                        ki += 1
                nlns.append(row)
            sh[fol] = nlns
        sa, sb, sra, srb, _, _ = extract(sh)
        na.append(sa); nb.append(sb); nra.append(sra); nrb.append(srb)

    da = oa - statistics.fmean(na)
    za = da / statistics.stdev(na) if statistics.stdev(na) > 0 else 0.0
    db = ob - statistics.fmean(nb)
    zb = db / statistics.stdev(nb) if statistics.stdev(nb) > 0 else 0.0
    dra = ora - statistics.fmean(nra)
    drb = orb - statistics.fmean(nrb)
    p_b = sum(1 for v in nb if v >= ob)
    return {
        "skip_pct": 100.0 * tot_skip / max(1, tot_all),
        "adj_d1": da, "adj_z": za, "adj_r3": dra, "n_adj": na_cnt,
        "br_d1": db, "br_z": zb, "br_r3": drb, "n_br": nb_cnt, "br_p": p_b, "n_perm": n_perm,
    }


# ======================================================================================
# PART 2: FORENSIC 2x2 ANATOMY OF DIRECTLY-ADJACENT (`gap=0`) `d1|fe` IN CURRIER B
# ======================================================================================

def eval_pair_subset(
    fol_lns: dict[str, list[list[str]]],
    pair_pred,
    label: str,
    n_perm: int = 35,
    seed: int = SEED + 200,
) -> None:
    rng = random.Random(seed + (hash(label) & 0xFFFF))
    c = collections.Counter()
    for lns in fol_lns.values():
        for ln in lns:
            for w in ln:
                _, m, _ = probes.pme_split(w)
                c[(m, probes.e_cls(w))] += 1
    m17 = {k: i for i, (k, _) in enumerate(c.most_common(16))}

    def extract(flns):
        tri = []
        bg = collections.Counter()
        for lns in flns.values():
            for ln in lns:
                for w1, w2 in zip(ln, ln[1:]):
                    if pair_pred(w1, w2):
                        bg[(w1, w2)] += 1
                        if body_key(w1) != body_key(w2):
                            m1 = m17.get((probes.pme_split(w1)[1], probes.e_cls(w1)), 16)
                            m2 = m17.get((probes.pme_split(w2)[1], probes.e_cls(w2)), 16)
                            tri.append((m1, m2, fine_end(w1)))
        r3 = 100.0 * sum(v for v in bg.values() if v >= 2) / max(1, sum(bg.values()))
        return 1000.0 * cmi_bits(tri), r3, len(tri)

    obs_d1, obs_r3, n_p = extract(fol_lns)
    nd1, nr3 = [], []
    for _ in range(n_perm):
        sh = {}
        for fol, lns in fol_lns.items():
            fw = [w for ln in lns for w in ln]
            rng.shuffle(fw)
            idx = 0
            nlns = []
            for ln in lns:
                nlns.append(fw[idx:idx + len(ln)])
                idx += len(ln)
            sh[fol] = nlns
        a, b, _ = extract(sh)
        nd1.append(a); nr3.append(b)
    d_exc = obs_d1 - statistics.fmean(nd1)
    d_z = d_exc / statistics.stdev(nd1) if statistics.stdev(nd1) > 0 else 0.0
    r_exc = obs_r3 - statistics.fmean(nr3)
    print(f"  {label:<36} (n={n_p:5d}) | d1|fe={d_exc:+6.1f} mbit (z={d_z:+5.1f}) | R3={r_exc:+5.2f}pp")


def print_top_nony_drivers(fol_lns: dict[str, list[list[str]]], label: str) -> None:
    c1 = collections.Counter()
    c2 = collections.Counter()
    bg = collections.Counter()
    tot = 0
    for lns in fol_lns.values():
        for ln in lns:
            for w1, w2 in zip(ln, ln[1:]):
                if not w1.endswith("y") and not w2.endswith("y") and body_key(w1) != body_key(w2):
                    c1[w1] += 1; c2[w2] += 1; bg[(w1, w2)] += 1; tot += 1
    scored = []
    for (w1, w2), cnt in bg.items():
        if cnt >= 4:
            pmi = math.log2((cnt * tot) / (c1[w1] * c2[w2]))
            scored.append((cnt * pmi, cnt, pmi, w1, w2))
    scored.sort(reverse=True)
    print(f"\n  Top-15 PMI*count drivers of `(non-y -> non-y)` in {label} (diff-body, count>=4):")
    for sc, cnt, pmi, w1, w2 in scored[:15]:
        print(f"    {w1:<12} {w2:<12} | count={cnt:3d} | PMI={pmi:+5.2f} b | contrib={sc:6.1f}")


def main() -> None:
    b_zl, hands_zl = load_b_lines_and_hands("zl")
    b_it, hands_it = load_b_lines_and_hands("it")
    lat_w = load_latin_words(35000)
    seam = build_seam_only(b_zl, SEED + 1)

    wh = json.loads((LAB / "data" / "f57v_wheel.json").read_text(encoding="utf-8"))
    f57v_words = frozenset(
        it["text"] for items in wh["rings"].values() for it in items
        if not it["text"].startswith("@") and it["text"] not in ("v", "x", "vs", "vo")
    )
    f57v_bodies = frozenset(body_key(w) for w in f57v_words if len(w) >= 2)

    zl_all = [w for lns in b_zl.values() for ln in lns for w in ln]
    top40 = frozenset(w for w, _ in collections.Counter(zl_all).most_common(40))
    top80 = frozenset(w for w, _ in collections.Counter(zl_all).most_common(80))
    top150 = frozenset(w for w, _ in collections.Counter(zl_all).most_common(150))

    print("=== PART 1A: 3 CALIBRATED 15th-c LATIN NOMENCLATOR PLANTS (200/200 RT, 35% TRUE SKIPPABLE NULLS) ===")
    for pname, pred in (
        ("PLANT_NULL_TOP80", lambda w: w in top80),
        ("PLANT_NULL_ENDY", lambda w: w.endswith("y")),
        ("PLANT_NULL_F57V", lambda w: w in f57v_words),
    ):
        corp, rt_ok = build_nomenclator_plant(b_zl, lat_w, pred, null_rate=0.35, seed=SEED + (hash(pname) & 0xFFFF))
        r = eval_adj_vs_bridged(corp, pred, n_perm=35, seed=SEED + 10)
        print(
            f"  {pname:<18} (RT={rt_ok}/200, skip={r['skip_pct']:4.1f}%) | "
            f"ADJ={r['adj_d1']:+5.1f} (z={r['adj_z']:+5.1f}, R3={r['adj_r3']:+5.2f}pp) | "
            f"BRIDGED={r['br_d1']:+5.1f} (z={r['br_z']:+5.1f}, p={r['br_p']:2d}/35, R3={r['br_r3']:+5.2f}pp)"
        )

    print("\n=== PART 1B: ALL 12 NATURAL CANDIDATE NULL CLASSES ON REAL CURRIER B (ZL & IT) vs SEAM_ONLY ===")
    classes = [
        ("top-40 words", lambda w: w in top40),
        ("top-80 words", lambda w: w in top80),
        ("top-150 words", lambda w: w in top150),
        ("short len<=3", lambda w: len(w) <= 3),
        ("end -y", lambda w: w.endswith("y")),
        ("end -n/-m", lambda w: w.endswith(("n", "m"))),
        ("end -l/-r", lambda w: w.endswith(("l", "r"))),
        ("front qo-", lambda w: w.startswith("qo")),
        ("front ch-/sh-", lambda w: w.startswith(("ch", "sh"))),
        ("front o- (non-qo)", lambda w: w.startswith("o")),
        ("literal f57v words", lambda w: w in f57v_words),
        ("literal f57v bodies", lambda w: body_key(w) in f57v_bodies),
    ]
    print(f"  {'Skip class':<20} | {'ZL BRIDGED (skip%, d1, z, p, R3)':<36} | {'IT BRIDGED (skip%, d1, z, p, R3)':<36} | {'SEAM BRIDGED':<18}")
    print("  " + "-" * 118)
    for cname, pred in classes:
        rz = eval_adj_vs_bridged(b_zl, pred, n_perm=30, seed=SEED + 20)
        ri = eval_adj_vs_bridged(b_it, pred, n_perm=30, seed=SEED + 20)
        rs = eval_adj_vs_bridged(seam, pred, n_perm=20, seed=SEED + 20)
        print(
            f"  {cname:<20} | {rz['skip_pct']:4.1f}% {rz['br_d1']:+5.1f} (z={rz['br_z']:+4.1f} p={rz['br_p']:2d}/30) R3={rz['br_r3']:+5.2f} | "
            f"{ri['skip_pct']:4.1f}% {ri['br_d1']:+5.1f} (z={ri['br_z']:+4.1f} p={ri['br_p']:2d}/30) R3={ri['br_r3']:+5.2f} | "
            f"{rs['br_d1']:+5.1f} (z={rs['br_z']:+4.1f})"
        )

    print("\n=== PART 2: FORENSIC 2x2 ANATOMY OF DIRECTLY-ADJACENT (`gap=0`) `d1|fe` IN CURRIER B ===")
    top10_nony = frozenset(w for w, _ in collections.Counter(w for w in zl_all if not w.endswith("y")).most_common(10))
    print(f"  Top-10 non-y words in ZL: {sorted(top10_nony)}")
    for reading_name, flns, hands in (("ZL", b_zl, hands_zl), ("IT", b_it, hands_it)):
        print(f"\n  --- Currier B ({reading_name}) ---")
        # Find top-20 repeated non-y bigrams in this reading
        bg_ny = collections.Counter(
            (w1, w2) for lns in flns.values() for ln in lns for w1, w2 in zip(ln, ln[1:])
            if not w1.endswith("y") and not w2.endswith("y") and body_key(w1) != body_key(w2)
        )
        top20_bg = frozenset(p for p, _ in bg_ny.most_common(20))

        eval_pair_subset(flns, lambda a, b: True, f"{reading_name} ALL adjacent pairs")
        eval_pair_subset(flns, lambda a, b: a.endswith("y") and b.endswith("y"), f"{reading_name} Q1: (-y -> -y)")
        eval_pair_subset(flns, lambda a, b: a.endswith("y") and not b.endswith("y"), f"{reading_name} Q2: (-y -> non-y)")
        eval_pair_subset(flns, lambda a, b: not a.endswith("y") and b.endswith("y"), f"{reading_name} Q3: (non-y -> -y)")
        eval_pair_subset(flns, lambda a, b: not a.endswith("y") and not b.endswith("y"), f"{reading_name} Q4: (non-y -> non-y) FULL")
        eval_pair_subset(flns, lambda a, b: not a.endswith("y") and not b.endswith("y") and len(a) >= 4 and len(b) >= 4, f"{reading_name} Q4 drop len<=3")
        eval_pair_subset(flns, lambda a, b: not a.endswith("y") and not b.endswith("y") and a not in top10_nony and b not in top10_nony, f"{reading_name} Q4 drop top-10 non-y")
        eval_pair_subset(flns, lambda a, b: not a.endswith("y") and not b.endswith("y") and (a, b) not in top20_bg, f"{reading_name} Q4 drop top-20 bigrams")
        eval_pair_subset(flns, lambda a, b: not a.endswith("y") and not b.endswith("y") and len(a) >= 5 and len(b) >= 5, f"{reading_name} Q4 BOTH len>=5")
        h2_flns = {f: lns for f, lns in flns.items() if hands.get(f) == 2}
        h3_flns = {f: lns for f, lns in flns.items() if hands.get(f) == 3}
        eval_pair_subset(h2_flns, lambda a, b: not a.endswith("y") and not b.endswith("y"), f"{reading_name} Q4 Hand 2 only")
        eval_pair_subset(h3_flns, lambda a, b: not a.endswith("y") and not b.endswith("y"), f"{reading_name} Q4 Hand 3 only")

    print_top_nony_drivers(b_zl, "CURRIER_B_ZL")
    print_top_nony_drivers(b_it, "CURRIER_B_IT")


if __name__ == "__main__":
    main()
