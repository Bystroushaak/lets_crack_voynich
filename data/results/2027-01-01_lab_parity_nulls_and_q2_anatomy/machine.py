#!/usr/bin/env python3
"""
Positional / Parity Unmarked Nulls & Fixed 2-Word Pair Test on Authentic 15th-c Latin
(`Egerton 747`, `Trotula`, `De Balneis`; ZERO SAT solvers, `200/200` RT across all 4 plants)
+ Forensic Dissection of `Q2 (-y -> non-y)` (`+13.1 / +15.4 mbit`) in Currier B (`ZL` & `IT`):

  Closes the last remaining loophole from `2027-01-01_nomenclator_skipnull_and_nony_anatomy`:
    What if skippable nulls carry NO surface word/class marker, and instead sit at fixed
    positional/parity slots inside each line (every even word, every odd word, or every 3rd word),
    OR what if each cleartext unit is encoded as a fixed 2-word pair `(w_{2k}, w_{2k+1})`?

  Part 1 — 4 Calibrated `200/200` RT Authentic 15th-c Latin Plants vs Currier B (`ZL` & `IT`) & `SEAM_ONLY`:
    1. `PLANT_PARITY_EVEN_NULL`: even positions `0, 2, 4...` = unmarked seam nulls; odd `1, 3, 5...` = real Latin (`K<=2`)
    2. `PLANT_PARITY_ODD_NULL`:  odd positions `1, 3, 5...` = unmarked seam nulls; even `0, 2, 4...` = real Latin (`K<=2`)
    3. `PLANT_2WORD_PAIR`:       each Latin word -> fixed 2-word pair `(w_{2k}, w_{2k+1})` in authentic B vocab
    4. `PLANT_K3_POS0_NULL`:     every `i % 3 == 0` word = unmarked null; `i % 3 in {1, 2}` = real Latin (`K<=2`)

    Four strictly INTERIOR detectors (dropping `w0` and `w_last` so line margins NEVER confound parity!):
      - D1: Interior lag-2 `M17` CMI on EVEN slots (`2->4->6`) vs ODD slots (`1->3->5`)
      - D2: Interior `d=1` `M17` CMI & `R3` on `IN_PAIR (2k, 2k+1)` vs `ACROSS_PAIR (2k+1, 2k+2)`
      - D3: Interior within-folio `ParaBurst` on EVEN slots vs ODD slots
      - D4: Period-3 bridge across `i % 3 == 0` (`(3k-1) -> (3k+1)`) vs other lag-2 residues!

  Part 2 — Forensic Ablation & Top-15 PMI Anatomy of `Q2 (-y -> non-y)` in Currier B (`ZL` & `IT`):
    - Tests interior-only (`drop w0/w_last`), `drop len<=3`, `drop top-10 non-y`, `drop top-20 bigrams`,
      `BOTH len>=5`, exact `-y` ending breakdown (`-dy/-edy/-eedy/-ey/-ody/-y`), and top-15 PMI*count pairs.

Run from lab root with canonical venv:
  timeout --foreground -s KILL 90 ~/astrolab_lab/.venv/bin/python3 -u runs/neon_astrolab/2027-01-01_parity_nulls_and_q2_anatomy/machine.py
"""

from __future__ import annotations

import collections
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

SEED = 20270101 + 255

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


def load_b_paras_by_folio(reading: str) -> dict[str, list[list[list[str]]]]:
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
# CALIBRATED 200/200 RT POSITIONAL / PARITY / 2-WORD PAIR PLANTS
# ======================================================================================

class ParityPlantLab:
    def __init__(self, b_by_fol: dict[str, list[list[list[str]]]], lat_words: list[str]):
        all_b = [w for ps in b_by_fol.values() for p in ps for ln in p for w in ln]
        b_wc = collections.Counter(all_b)
        b_types = [w for w, _ in b_wc.most_common()]

        seam_w: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
        p_c, m_c, e_c = collections.Counter(), collections.Counter(), collections.Counter()
        for ps in b_by_fol.values():
            for p in ps:
                for ln in p:
                    prev = "<BOS>"
                    for w in ln:
                        pr, mi, en = probes.pme_split(w)
                        p_c[pr] += 1
                        if mi:
                            m_c[mi] += 1
                        if en:
                            e_c[en] += 1
                        seam_w[prev][w] += 1
                        prev = fine_end(w)
        self.seam_w = {fe: pack_ctr(ctr) for fe, ctr in seam_w.items()}

        # Authentic B word pool (zero synthetic digits)
        pool = list(b_types)
        seen = set(pool)
        for mi in [k for k, _ in m_c.most_common(120)]:
            for en in [k for k, _ in e_c.most_common(25)]:
                for pr in [k for k, _ in p_c.most_common(12)]:
                    cand = pr + mi + en
                    if cand not in seen and 3 <= len(cand) <= 10:
                        seen.add(cand)
                        pool.append(cand)
                        if len(pool) >= 30000:
                            break
                if len(pool) >= 30000:
                    break
            if len(pool) >= 30000:
                break
        self.b_pool = pool

        # K<=2 homophonic map for authentic Latin words (for EVEN_NULL, ODD_NULL, K3_NULL)
        lat_slice = lat_words[: len(all_b) + 2000]
        lat_wc = collections.Counter(lat_slice)
        lat_ranked = [w for w, _ in lat_wc.most_common()]
        self.fwd_k2: dict[str, list[str]] = {w: [] for w in lat_ranked}
        self.inv_k2: dict[str, str] = {}
        pi = 0
        for layer in range(2):
            for lw in lat_ranked:
                if layer == 0 or lat_wc[lw] >= 4:
                    bw = pool[pi]
                    pi += 1
                    self.fwd_k2[lw].append(bw)
                    self.inv_k2[bw] = lw

        # Fixed 2-word pair map (`lat_word -> (w_first, w_second)` inside top B types -> 100% injective!)
        # Use 120 frequent B words for `w_first` x 120 frequent B words for `w_second` = 14,400 distinct pairs!
        # Rank-match so frequent Latin words use frequent `(w1, w2)` pairs!
        w_core = b_types[:120]
        pair_list = []
        for s_sum in range(2 * len(w_core)):
            for i in range(min(len(w_core), s_sum + 1)):
                j = s_sum - i
                if j < len(w_core) and body_key(w_core[i]) != body_key(w_core[j]):
                    pair_list.append((w_core[i], w_core[j]))
        self.fwd_pair: dict[str, tuple[str, str]] = {}
        self.inv_pair: dict[tuple[str, str], str] = {}
        for lw, pr in zip(lat_ranked, pair_list):
            self.fwd_pair[lw] = pr
            self.inv_pair[pr] = lw

    def verify_rt(self, lat_words: list[str], n_msg: int = 200) -> None:
        rng = random.Random(SEED + 3)
        print("=== PART 1A: ROUND-TRIP VERIFICATION OF 4 POSITIONAL/PAIR LATIN PLANTS (200 MESSAGES EACH) ===")
        for mode in ("PLANT_PARITY_EVEN_NULL", "PLANT_PARITY_ODD_NULL", "PLANT_2WORD_PAIR", "PLANT_K3_POS0_NULL"):
            ok = 0
            pos = 0
            for _ in range(n_msg):
                chunk = [w for w in lat_words[pos:pos + 6] if w in self.fwd_k2 and w in self.fwd_pair]
                pos += 6
                prev = "<BOS>"
                ct = []
                if mode == "PLANT_PARITY_EVEN_NULL":
                    for lw in chunk:
                        nw = sample_cw(self.seam_w.get(prev) or self.seam_w["<BOS>"], rng)
                        cw = self.fwd_k2[lw][rng.randrange(len(self.fwd_k2[lw]))]
                        ct.extend([nw, cw])
                        prev = fine_end(cw)
                    dec = [self.inv_k2[ct[i]] for i in range(1, len(ct), 2)]
                elif mode == "PLANT_PARITY_ODD_NULL":
                    for lw in chunk:
                        cw = self.fwd_k2[lw][rng.randrange(len(self.fwd_k2[lw]))]
                        nw = sample_cw(self.seam_w.get(fine_end(cw)) or self.seam_w["<BOS>"], rng)
                        ct.extend([cw, nw])
                        prev = fine_end(nw)
                    dec = [self.inv_k2[ct[i]] for i in range(0, len(ct), 2)]
                elif mode == "PLANT_2WORD_PAIR":
                    for lw in chunk:
                        w1, w2 = self.fwd_pair[lw]
                        ct.extend([w1, w2])
                    dec = [self.inv_pair[(ct[i], ct[i + 1])] for i in range(0, len(ct), 2)]
                else:  # PLANT_K3_POS0_NULL
                    idx_w = 0
                    i_pos = 0
                    while idx_w < len(chunk):
                        if i_pos % 3 == 0:
                            nw = sample_cw(self.seam_w.get(prev) or self.seam_w["<BOS>"], rng)
                            ct.append(nw)
                            prev = fine_end(nw)
                        else:
                            lw = chunk[idx_w]; idx_w += 1
                            cw = self.fwd_k2[lw][rng.randrange(len(self.fwd_k2[lw]))]
                            ct.append(cw)
                            prev = fine_end(cw)
                        i_pos += 1
                    dec = [self.inv_k2[w] for i, w in enumerate(ct) if i % 3 != 0]
                assert dec == chunk
                ok += 1
            print(f"  {mode:<24}: {ok}/200 exact cleartext RT (authentic 15th-c Latin!)")

    def generate(self, b_by_fol, lat_words: list[str], mode: str, seed: int):
        rng = random.Random(seed)
        wpos = 0
        n_lw = len(lat_words)
        out = {}

        def next_lat():
            nonlocal wpos
            w = lat_words[wpos % n_lw]
            wpos += 1
            while w not in self.fwd_k2 or w not in self.fwd_pair:
                w = lat_words[wpos % n_lw]
                wpos += 1
            return w

        for fol, paras in b_by_fol.items():
            f_paras = []
            for para in paras:
                p_lines = []
                for ln in para:
                    prev = "<BOS>"
                    row = []
                    L = len(ln)
                    if mode == "SEAM_ONLY":
                        for _ in range(L):
                            w = sample_cw(self.seam_w.get(prev) or self.seam_w["<BOS>"], rng)
                            row.append(w); prev = fine_end(w)
                    elif mode == "PLANT_PARITY_EVEN_NULL":
                        for i in range(L):
                            if i % 2 == 0:
                                w = sample_cw(self.seam_w.get(prev) or self.seam_w["<BOS>"], rng)
                            else:
                                lw = next_lat()
                                w = self.fwd_k2[lw][rng.randrange(len(self.fwd_k2[lw]))]
                            row.append(w); prev = fine_end(w)
                    elif mode == "PLANT_PARITY_ODD_NULL":
                        for i in range(L):
                            if i % 2 == 1:
                                w = sample_cw(self.seam_w.get(prev) or self.seam_w["<BOS>"], rng)
                            else:
                                lw = next_lat()
                                w = self.fwd_k2[lw][rng.randrange(len(self.fwd_k2[lw]))]
                            row.append(w); prev = fine_end(w)
                    elif mode == "PLANT_2WORD_PAIR":
                        i = 0
                        while i < L:
                            lw = next_lat()
                            w1, w2 = self.fwd_pair[lw]
                            row.append(w1)
                            if i + 1 < L:
                                row.append(w2)
                            i += 2
                    elif mode == "PLANT_K3_POS0_NULL":
                        for i in range(L):
                            if i % 3 == 0:
                                w = sample_cw(self.seam_w.get(prev) or self.seam_w["<BOS>"], rng)
                            else:
                                lw = next_lat()
                                w = self.fwd_k2[lw][rng.randrange(len(self.fwd_k2[lw]))]
                            row.append(w); prev = fine_end(w)
                    p_lines.append(row)
                f_paras.append(p_lines)
            out[fol] = f_paras
        return out


# ======================================================================================
# PART 1B: 4 STRICTLY INTERIOR POSITIONAL / PARITY / PAIR DETECTORS
# ======================================================================================

def eval_parity_detectors(by_fol, label: str, n_perm: int = 25) -> None:
    rng = random.Random(SEED + (hash(label) & 0xFFFF))
    # Build M17 map
    c = collections.Counter()
    body_c = collections.Counter()
    for ps in by_fol.values():
        for p in ps:
            for ln in p:
                for w in ln:
                    _, m, _ = probes.pme_split(w)
                    c[(m, probes.e_cls(w))] += 1
                    body_c[body_key(w)] += 1
    m17 = {k: i for i, (k, _) in enumerate(c.most_common(16))}
    top30_b = {b for b, _ in body_c.most_common(30)}

    # Encode per folio -> list of paragraphs -> list of lines of `(m17, fe, body, w)`
    enc = {
        fol: [
            [[(m17.get((probes.pme_split(w)[1], probes.e_cls(w)), 16), fine_end(w), body_key(w), w) for w in ln] for ln in p]
            for p in ps
        ]
        for fol, ps in by_fol.items()
    }

    def calc_metrics(ef):
        lag2_ev, lag2_od = [], []
        d1_in, d1_ac = [], []
        k3_br0, k3_oth = [], []
        pb_ev, pb_od = 0, 0
        for ps in ef.values():
            for p in ps:
                # Interior EVEN vs ODD ParaBurst (drop w0 and w_last!)
                if len(ps) >= 2:
                    ce, co = collections.Counter(), collections.Counter()
                    for ln in p:
                        L = len(ln)
                        for i in range(1, L - 1):
                            bd = ln[i][2]
                            if bd not in top30_b:
                                if i % 2 == 0:
                                    ce[bd] += 1
                                else:
                                    co[bd] += 1
                    pb_ev += sum(v * (v - 1) // 2 for v in ce.values() if v >= 2)
                    pb_od += sum(v * (v - 1) // 2 for v in co.values() if v >= 2)
                for ln in p:
                    L = len(ln)
                    # D1: Interior lag-2 (`i >= 1` and `i+2 <= L-2`)
                    for i in range(1, L - 3):
                        if ln[i][2] != ln[i + 2][2]:
                            tr = (ln[i][0], ln[i + 2][0], ln[i][1])
                            if i % 2 == 0:
                                lag2_ev.append(tr)
                            else:
                                lag2_od.append(tr)
                            # D4: Period-3 bridge across `pos % 3 == 0` means `(i+1) % 3 == 0`, i.e., `i % 3 == 2`!
                            if i % 3 == 2:
                                k3_br0.append(tr)
                            else:
                                k3_oth.append(tr)
                    # D2: Interior `d=1` IN_PAIR `(2k, 2k+1)` (i even >= 2, i+1 <= L-2) vs ACROSS_PAIR (i odd >= 1, i+1 <= L-2)
                    for i in range(1, L - 2):
                        if ln[i][2] != ln[i + 1][2]:
                            tr = (ln[i][0], ln[i + 1][0], ln[i][1])
                            if i % 2 == 0:
                                d1_in.append(tr)
                            else:
                                d1_ac.append(tr)
        return (
            1000.0 * cmi_bits(lag2_ev),
            1000.0 * cmi_bits(lag2_od),
            1000.0 * cmi_bits(d1_in),
            1000.0 * cmi_bits(d1_ac),
            pb_ev,
            pb_od,
            1000.0 * cmi_bits(k3_br0),
            1000.0 * cmi_bits(k3_oth),
        )

    obs = calc_metrics(enc)
    nulls = [[] for _ in range(8)]
    for _ in range(n_perm):
        # Within-folio interior shuffle (keeps w0 and w_last untouched, shuffles all interior tokens within folio!)
        sh = {}
        for fol, ps in enc.items():
            inter = [ln[i] for p in ps for ln in p for i in range(1, len(ln) - 1)]
            rng.shuffle(inter)
            idx = 0
            nps = []
            for p in ps:
                nlns = []
                for ln in p:
                    L = len(ln)
                    if L <= 2:
                        nlns.append(list(ln))
                    else:
                        row = [ln[0]] + inter[idx:idx + L - 2] + [ln[-1]]
                        idx += L - 2
                        nlns.append(row)
                nps.append(nlns)
            sh[fol] = nps
        res = calc_metrics(sh)
        for k in range(8):
            nulls[k].append(res[k])

    def exc_z(k):
        mu = statistics.fmean(nulls[k])
        sd = statistics.stdev(nulls[k]) if len(nulls[k]) > 1 else 0.0
        d = obs[k] - mu
        z = d / sd if sd > 0 else 0.0
        return d, z

    l2e, l2ez = exc_z(0)
    l2o, l2oz = exc_z(1)
    d1i, d1iz = exc_z(2)
    d1a, d1az = exc_z(3)
    pbe_r = obs[4] / max(1.0, statistics.fmean(nulls[4]))
    pbo_r = obs[5] / max(1.0, statistics.fmean(nulls[5]))
    k3b, k3bz = exc_z(6)
    k3o, k3oz = exc_z(7)
    print(
        f"  {label:<22} | Lag2 EV={l2e:+5.1f}({l2ez:+4.1f}) OD={l2o:+5.1f}({l2oz:+4.1f}) | "
        f"d1 IN={d1i:+5.1f}({d1iz:+4.1f}) AC={d1a:+5.1f}({d1az:+4.1f}) | "
        f"PB EV={pbe_r:.2f}x OD={pbo_r:.2f}x | K3_br0={k3b:+5.1f}({k3bz:+4.1f}) oth={k3o:+5.1f}"
    )


# ======================================================================================
# PART 2: FORENSIC ABLATION & PMI ANATOMY OF `Q2 (-y -> non-y)`
# ======================================================================================

def dissect_q2(by_fol, label: str, n_perm: int = 25) -> None:
    rng = random.Random(SEED + 600 + (hash(label) & 0xFFFF))
    fol_lns = {fol: [ln for p in ps for ln in p] for fol, ps in by_fol.items()}
    all_w = [w for lns in fol_lns.values() for ln in lns for w in ln]
    c = collections.Counter()
    for w in all_w:
        _, m, _ = probes.pme_split(w)
        c[(m, probes.e_cls(w))] += 1
    m17 = {k: i for i, (k, _) in enumerate(c.most_common(16))}
    top10_nony = frozenset(w for w, _ in collections.Counter(w for w in all_w if not w.endswith("y")).most_common(10))
    bg_q2 = collections.Counter(
        (a, b) for lns in fol_lns.values() for ln in lns for a, b in zip(ln, ln[1:])
        if a.endswith("y") and not b.endswith("y") and body_key(a) != body_key(b)
    )
    top20_bg = frozenset(p for p, _ in bg_q2.most_common(20))

    def score_q2(name: str, pred, interior_only: bool = False):
        def ex(flns):
            tri = []
            bg = collections.Counter()
            for lns in flns.values():
                for ln in lns:
                    st = 1 if interior_only else 0
                    en = len(ln) - 2 if interior_only else len(ln) - 1
                    for i in range(st, max(st, en)):
                        a, b = ln[i], ln[i + 1]
                        if pred(a, b):
                            bg[(a, b)] += 1
                            if body_key(a) != body_key(b):
                                m1 = m17.get((probes.pme_split(a)[1], probes.e_cls(a)), 16)
                                m2 = m17.get((probes.pme_split(b)[1], probes.e_cls(b)), 16)
                                tri.append((m1, m2, fine_end(a)))
            r3 = 100.0 * sum(v for v in bg.values() if v >= 2) / max(1, sum(bg.values()))
            return 1000.0 * cmi_bits(tri), r3, len(tri)

        o_d1, o_r3, np = ex(fol_lns)
        nd, nr = [], []
        for _ in range(n_perm):
            sh = {}
            for fol, lns in fol_lns.items():
                fw = [w for ln in lns for w in ln]
                rng.shuffle(fw)
                idx = 0
                nl = []
                for ln in lns:
                    nl.append(fw[idx:idx + len(ln)])
                    idx += len(ln)
                sh[fol] = nl
            a, b, _ = ex(sh)
            nd.append(a); nr.append(b)
        de = o_d1 - statistics.fmean(nd)
        dz = de / statistics.stdev(nd) if statistics.stdev(nd) > 0 else 0.0
        re_ = o_r3 - statistics.fmean(nr)
        print(f"  {label} {name:<32} (n={np:4d}) | d1|fe={de:+6.1f} mbit (z={dz:+5.1f}) | R3={re_:+5.2f}pp")

    print(f"\n  --- Q2 (-y -> non-y) Ablation Ladder ({label}) ---")
    is_q2 = lambda a, b: a.endswith("y") and not b.endswith("y")
    score_q2("Q2 FULL", is_q2)
    score_q2("Q2 interior (drop w0 & w_last)", is_q2, interior_only=True)
    score_q2("Q2 drop len<=3", lambda a, b: is_q2(a, b) and len(a) >= 4 and len(b) >= 4)
    score_q2("Q2 drop top-10 non-y", lambda a, b: is_q2(a, b) and b not in top10_nony)
    score_q2("Q2 drop top-20 bigrams", lambda a, b: is_q2(a, b) and (a, b) not in top20_bg)
    score_q2("Q2 BOTH len>=5", lambda a, b: is_q2(a, b) and len(a) >= 5 and len(b) >= 5)
    score_q2("Q2 drop w2 ends in -m (right margin)", lambda a, b: is_q2(a, b) and not b.endswith("m"))
    score_q2("Q2 ONLY w1 ends in -dy/-edy/-eedy", lambda a, b: is_q2(a, b) and a.endswith("dy"))
    score_q2("Q2 ONLY w1 ends in -ey/bare -y", lambda a, b: is_q2(a, b) and not a.endswith("dy"))

    # Top-15 PMI*count drivers of Q2 (-y -> non-y)
    c1, c2 = collections.Counter(), collections.Counter()
    tot = 0
    for (a, b), cnt in bg_q2.items():
        c1[a] += cnt; c2[b] += cnt; tot += cnt
    scored = []
    for (a, b), cnt in bg_q2.items():
        if cnt >= 4:
            pmi = math.log2((cnt * tot) / (c1[a] * c2[b]))
            scored.append((cnt * pmi, cnt, pmi, a, b))
    scored.sort(reverse=True)
    print(f"  Top-15 PMI*count drivers of Q2 (-y -> non-y) in {label}:")
    for sc, cnt, pmi, a, b in scored[:15]:
        print(f"    {a:<12} {b:<12} | count={cnt:3d} | PMI={pmi:+5.2f} b | contrib={sc:6.1f}")


def main() -> None:
    b_zl = load_b_paras_by_folio("zl")
    b_it = load_b_paras_by_folio("it")
    lat_w = load_latin_words(35000)

    lab = ParityPlantLab(b_zl, lat_w)
    lab.verify_rt(lat_w, 200)

    print("\n=== PART 1B: INTERIOR PARITY / POSITIONAL-NULL & 2-WORD PAIR DETECTORS (ZL & IT vs 4 PLANTS & SEAM) ===")
    eval_parity_detectors(b_zl, "REAL_CURRIER_B_ZL", n_perm=25)
    eval_parity_detectors(b_it, "REAL_CURRIER_B_IT", n_perm=25)
    for mode in (
        "SEAM_ONLY",
        "PLANT_PARITY_EVEN_NULL",
        "PLANT_PARITY_ODD_NULL",
        "PLANT_2WORD_PAIR",
        "PLANT_K3_POS0_NULL",
    ):
        syn = lab.generate(b_zl, lat_w, mode, seed=SEED + 71)
        eval_parity_detectors(syn, mode, n_perm=25)

    print("\n=== PART 2: FORENSIC DISSECTION OF LAST SURVIVING QUADRANT `Q2 (-y -> non-y)` ===")
    dissect_q2(b_zl, "ZL", n_perm=25)
    dissect_q2(b_it, "IT", n_perm=25)


if __name__ == "__main__":
    main()
