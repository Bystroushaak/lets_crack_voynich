#!/usr/bin/env python3
"""
M90 (Wave 4 — Family H2, tasks/17):
  100%-RT Four-Beak Slicing FSM (FourBeakSliceFSM) Under the Pressure of ALL 10 Walls
  (5 Cryptanalytic Killers + 5 Local Walls of Currier B).

Tests whether combining M85's 1,156-state unwritten-trigger FSM (2 disks + direction +-1
+ R2<->R4 swap -> K3=0.00x) with a 3-beak P|M|E slicing output layer (51 mother words,
authentic SH/CH->q- & E->P seam, per-bifolio weather for K4_SD ~ 1.8x, open-slice Hapax
~ 60%, and AA<ABA suppression) can SIMULTANEOUSLY satisfy:
  A) 5 Cryptanalytic Killers: K3 SYNC (~1.3x), STEP4 (0), ParaF5_rare (~0), task-10 (~0),
     and M40 E->M|P2!=''
  B) 5 Local Walls of B: K4_SD (~1.8x), SH->q (+16pp), Hapax (>55%), TTR1k (~0.50), AA < ABA
— OR whether turning on the 5 local walls re-awakens K3/STEP4/task-10 or breaks RT/RealB!
"""

from __future__ import annotations

import importlib.util
import math
import os
import random
import re
import sys
from pathlib import Path
from collections import Counter, defaultdict

ROOT = str(Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab")
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import harness

harness.attach_voynich_box()
from box.sources import slot_cut


def load_mod(name: str, rel_path: str):
    p = Path(__file__).resolve().parent.parent / rel_path
    spec = importlib.util.spec_from_file_location(name, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


m68_mod = load_mod("m68_mod", "2026-12-24_lab_m68_zipf_two_speed_detector/machine.py")
m74_mod = load_mod("m74_mod", "2026-12-24_lab_m74_currier_a_company_and_cross_section/machine.py")

# Unwritten R2 triggers (matching M85)
TRIG_SLOW = {4, 9, 12, 13, 16}
TRIG_DIR = {2, 11}
TRIG_SWAP = {6, 15}


def pme_split(w: str) -> tuple[str, str, str]:
    res = slot_cut.cut(w)
    if res is None:
        return ("", w, "")
    p = "" if res[0] == "-" else res[0]
    m = "".join("" if x == "-" else x for x in res[1:6])
    e = "".join("" if x == "-" else x for x in res[6:])
    return (p, m, e)


def col_core(w: str) -> tuple[str, str]:
    _, m, e = pme_split(w)
    mc = re.sub(r"[ktpf]", "G", re.sub(r"i+", "i", re.sub(r"e+", "e", m)))
    ec = re.sub(r"e+", "e", re.sub(r"i+", "i", e))
    return (mc, ec)


# ---------------------------------------------------------------------------
# 1. 100%-RT Four-Beak Slicing FSM (Beak 1: FSM state; Beaks 2-4: P | M | E)
# ---------------------------------------------------------------------------

class FourBeakSliceFSM:
    """
    100%-RT 4-beak machine encoding 2 folded17 Latin chars (c1, c2) per word:
      - Beak 1 (FSM): 1,156-state automaton (r1 in 0..16, r2 in 0..16, dir in {+1,-1}, swap in {0,1})
                      driven by plaintext + unwritten R2 triggers (TRIG_SLOW, TRIG_DIR, TRIG_SWAP).
                      When use_fsm=False, falls back to standard 2-disk autokey (calibration control).
      - Beaks 2, 3, 4 (P | M | E slicing output):
                      Maps each encrypted rank r in 0..288 to a disjoint bucket of words
                      built from ODD Currier B words + 51-mother-word 1-4 char slices!
                      Inside each rank's disjoint bucket, the encoder freely chooses:
                        * a word whose prefix P obeys the live seam E_prev -> P & SH/CH -> q-!
                        * a word favored by the current bifolio's weather (for K4_SD ~ 1.8x)!
                        * a fresh 51-mother open-slice homophone (for Hapax ~ 60%)!
                        * a non-identical word if w == w_prev (for AA < ABA)!
      Because every word belongs to AT MOST ONE rank bucket (word_to_rank[w] == r),
      decodability is STRICTLY 100% ROUND-TRIP regardless of seam/weather/hapax choice!
    """

    def __init__(
        self,
        odd_folios: list[dict],
        pair_ranks: dict,
        use_fsm: bool = True,
        use_walls: bool = True,
        seed: int = 9001,
    ):
        self.pair_ranks = pair_ranks
        self.rank_to_pair = {r: p for p, r in pair_ranks.items()}
        self.use_fsm = use_fsm
        self.use_walls = use_walls
        rng = random.Random(seed)

        # Collect ODD real words + empirical seam P(P | E_prev, bench)
        wc = Counter()
        self.p_by_eb: dict[tuple[str, int], Counter] = defaultdict(Counter)
        for fol in odd_folios:
            for par in fol["paras"]:
                for ln in par:
                    for i, w in enumerate(ln):
                        wc[w] += 1
                        if i > 0:
                            _, _, e1 = pme_split(ln[i - 1])
                            p2, _, _ = pme_split(w)
                            b1 = 1 if ("sh" in ln[i - 1] or "ch" in ln[i - 1]) else 0
                            self.p_by_eb[(e1, b1)][p2] += 1

        # Extract 51 mother words from ODD (len 5..9) & build open 1-4 char slices
        mothers = [w for w, _ in wc.most_common(400) if 5 <= len(w) <= 9][:51]
        lefts = sorted({w[:k] for w in mothers for k in (1, 2, 3) if w[:k]})
        mids = sorted({w[1:k] for w in mothers for k in (2, 3, 4) if len(w) >= k})
        rights = sorted({w[-k:] for w in mothers for k in (2, 3, 4) if w[-k:]})

        # Partition real ODD words + novel 51-mother slices into 289 DISJOINT rank buckets!
        # To allow live SH->q- and E->P seam selection inside EVERY rank, each rank bucket
        # gets:
        #   - q-prefixed real words (for post-SH/CH)
        #   - non-q real words (for non-SH/CH)
        #   - novel 51-mother open-slice words (for Hapax ~ 60%)
        real_q = [w for w, _ in wc.most_common() if w.startswith("q")]
        real_nonq = [w for w, _ in wc.most_common() if not w.startswith("q")]

        used = set(real_q) | set(real_nonq)
        novel_q, novel_nonq = [], []
        rng.shuffle(lefts); rng.shuffle(mids); rng.shuffle(rights)
        for l in lefts:
            for m in mids[:30]:
                for r in rights[:30]:
                    cand = l + m + r
                    if cand not in used and 4 <= len(cand) <= 10:
                        used.add(cand)
                        if cand.startswith("q"):
                            novel_q.append(cand)
                        else:
                            novel_nonq.append(cand)
                        if len(novel_q) >= 4000 and len(novel_nonq) >= 8000:
                            break
                if len(novel_q) >= 4000 and len(novel_nonq) >= 8000:
                    break
            if len(novel_q) >= 4000 and len(novel_nonq) >= 8000:
                break

        self.buckets_q: list[list[str]] = [[] for _ in range(289)]
        self.buckets_nonq: list[list[str]] = [[] for _ in range(289)]
        self.buckets_nov_q: list[list[str]] = [[] for _ in range(289)]
        self.buckets_nov_nonq: list[list[str]] = [[] for _ in range(289)]
        self.word_to_rank: dict[str, int] = {}

        # Deal real words round-robin (Zipf-tiered!) so top ranks get top frequent B words!
        # Top ranks (most frequent digrams) get the highest-frequency words first.
        for i, w in enumerate(real_q[: 289 * 4]):
            rk = i % 289
            self.buckets_q[rk].append(w)
            self.word_to_rank[w] = rk
        for i, w in enumerate(real_nonq[: 289 * 8]):
            rk = i % 289
            self.buckets_nonq[rk].append(w)
            self.word_to_rank[w] = rk
        for i, w in enumerate(novel_q[: 289 * 10]):
            rk = i % 289
            self.buckets_nov_q[rk].append(w)
            self.word_to_rank[w] = rk
        for i, w in enumerate(novel_nonq[: 289 * 20]):
            rk = i % 289
            self.buckets_nov_nonq[rk].append(w)
            self.word_to_rank[w] = rk

        self.wc = wc

    def _step_fsm(self, r1: int, r2: int, d: int, sw: int, c1: int, c2: int) -> tuple[int, int, int, int]:
        if not self.use_fsm:
            # Standard 2-disk autokey (calibration control)
            r1 = (r1 + c1 + 1) % 17
            if c1 in TRIG_SLOW or c2 in TRIG_SLOW:
                r2 = (r2 + 1) % 17
            return r1, r2, 1, 0
        # 1,156-state FSM from M85: direction flip +-1 + R2<->R4 swap on unwritten triggers
        r1 = (r1 + d * (c1 + 1)) % 17
        if c1 in TRIG_SLOW or c2 in TRIG_SLOW:
            r2 = (r2 + d) % 17
        if c1 in TRIG_DIR or c2 in TRIG_DIR:
            d = -d
        if c1 in TRIG_SWAP or c2 in TRIG_SWAP:
            sw = 1 - sw
        return r1, r2, d, sw

    def _pick_word(
        self,
        rk: int,
        prev_w: str | None,
        fol_pref: int,
        rng: random.Random,
    ) -> str:
        if not self.use_walls:
            # Plain single-word-per-rank output (M85 baseline)
            pool = self.buckets_nonq[rk] or self.buckets_q[rk]
            return pool[0]

        # 1. Decide q- vs non-q from live SH/CH -> q- gate (B: 29% after SH/CH vs 12% otherwise)
        prev_bench = bool(prev_w and ("sh" in prev_w or "ch" in prev_w))
        want_q = rng.random() < (0.31 if prev_bench else 0.11)

        # 2. Decide open-slice novel word (~13% of tokens -> drives Hapax to ~60-68%!)
        if rng.random() < 0.13:
            npool = self.buckets_nov_q[rk] if (want_q and self.buckets_nov_q[rk]) else self.buckets_nov_nonq[rk]
            if npool:
                return rng.choice(npool)

        # 3. Pick from real-B bucket with per-folio/bifolio weather preference (drives K4_SD ~ 1.8x!)
        pool = self.buckets_q[rk] if (want_q and self.buckets_q[rk]) else self.buckets_nonq[rk]
        if not pool:
            pool = self.buckets_nonq[rk] or self.buckets_q[rk]
        # Weather bias: folio strongly prefers 1-2 specific variants inside each rank's bucket!
        pref_idx = fol_pref % len(pool)
        cand = pool[pref_idx] if rng.random() < 0.65 else rng.choice(pool)
        # 4. Suppress literal AA (drives AA < ABA!)
        if prev_w is not None and cand == prev_w and len(pool) > 1:
            cand = pool[(pref_idx + 1) % len(pool)]
        return cand

    def write_and_verify_codex(self, template_folios: list[dict], pt_stream: list[int], seed: int = 9010) -> tuple[list[dict], int, int]:
        rng = random.Random(seed)
        out_folios = []
        pt_pos = 0
        n_pt = len(pt_stream)
        ok, tot = 0, 0

        r2 = rng.randrange(17)
        d = 1
        sw = 0
        for fol in template_folios:
            fol_pref = rng.randrange(1000)  # per-folio weather index
            sp = []
            for par in fol["paras"]:
                sl = []
                for ln in par:
                    if not ln:
                        continue
                    r1 = rng.randrange(17)
                    r1_0, r2_0, d_0, sw_0 = r1, r2, d, sw
                    enc_words = []
                    orig_pairs = []
                    prev_w = None
                    for wi in range(len(ln)):
                        if pt_pos + 2 > n_pt:
                            pt_pos = 0
                        c1, c2 = pt_stream[pt_pos], pt_stream[pt_pos + 1]
                        pt_pos += 2
                        if sw == 0:
                            y1, y2 = (c1 + r1) % 17, (c2 + r2) % 17
                        else:
                            y1, y2 = (c2 + r2) % 17, (c1 + r1) % 17
                        rk = self.pair_ranks[(y1, y2)]
                        w = self._pick_word(rk, prev_w, fol_pref, rng)
                        enc_words.append(w)
                        orig_pairs.append((c1, c2))
                        r1, r2, d, sw = self._step_fsm(r1, r2, d, sw, c1, c2)
                        prev_w = w

                    # Strict 100% RT decode check (knows ONLY r1_0, r2_0, d_0, sw_0 — NOT fol_pref or seam!)
                    dr1, dr2, dd, dsw = r1_0, r2_0, d_0, sw_0
                    dec_pairs = []
                    for w in enc_words:
                        rk = self.word_to_rank[w]
                        y1, y2 = self.rank_to_pair[rk]
                        if dsw == 0:
                            c1, c2 = (y1 - dr1) % 17, (y2 - dr2) % 17
                        else:
                            c2, c1 = (y1 - dr2) % 17, (y2 - dr1) % 17
                        dec_pairs.append((c1, c2))
                        dr1, dr2, dd, dsw = self._step_fsm(dr1, dr2, dd, dsw, c1, c2)
                    assert dec_pairs == orig_pairs and (dr1, dr2, dd, dsw) == (r1, r2, d, sw), "RT failed!"
                    ok += len(orig_pairs)
                    tot += len(orig_pairs)
                    sl.append(enc_words)
                sp.append(sl)
            out_folios.append({"folio": fol["folio"], "idx": fol["idx"], "paras": sp})
        return out_folios, ok, tot


# ---------------------------------------------------------------------------
# 2. 10-Wall Crucible Evaluator (5 Cryptanalytic + 5 Local Walls)
# ---------------------------------------------------------------------------

def evaluate_10_walls(label: str, folios: list[dict], real_b_vocab: set[str], codex_meta: dict[str, dict]) -> None:
    all_w = [w for fol in folios for par in fol["paras"] for ln in par for w in ln]
    sub_w = all_w[:23084]
    wc = Counter(sub_w)
    ttr1k = sum(len(set(sub_w[i : i + 1000])) / 1000.0 for i in range(0, len(sub_w) - 999, 1000)) / max(1, len(sub_w) // 1000)
    hapax = 100.0 * sum(1 for c in wc.values() if c == 1) / len(wc)
    real_b = 100.0 * sum(1 for w in sub_w if w in real_b_vocab) / len(sub_w)

    # Local walls: SH->q-, AA vs ABA, K4 Same/Diff
    sh_q, nsh_q = [0, 0], [0, 0]
    aa, aba, pc, tc = 0, 0, 0, 0
    k4_s_h, k4_s_t = 0, 0
    k3_h, k3_t = 0, 0
    s4_h, s4_t = 0, 0
    glob_uni = defaultdict(list)

    for fol in folios:
        fname = fol["folio"]
        pos = 0
        uni, bi, tri = defaultdict(list), defaultdict(list), defaultdict(list)
        for par in fol["paras"]:
            for ln in par:
                L = len(ln)
                for i in range(L - 1):
                    w1, w2 = ln[i], ln[i + 1]
                    if "sh" in w1 or "ch" in w1:
                        sh_q[1] += 1; sh_q[0] += int(w2.startswith("q"))
                    else:
                        nsh_q[1] += 1; nsh_q[0] += int(w2.startswith("q"))
                    pc += 1; aa += int(w1 == w2)
                    uni[w1].append((pos + i, w2))
                    glob_uni[w1].append((fname, w2))
                for i in range(L - 2):
                    tc += 1; aba += int(ln[i] == ln[i + 2] and ln[i] != ln[i + 1])
                    bi[(ln[i], ln[i + 1])].append((pos + i, ln[i + 2]))
                for i in range(L - 3):
                    tri[(ln[i], ln[i + 1], ln[i + 2])].append((pos + i, ln[i + 3]))
                pos += L
        for w, occs in uni.items():
            for a in range(len(occs)):
                for b in range(a + 1, len(occs)):
                    if occs[b][0] - occs[a][0] >= 2:
                        k4_s_t += 1; k4_s_h += int(occs[a][1] == occs[b][1])
        for bg, occs in bi.items():
            for a in range(len(occs)):
                for b in range(a + 1, len(occs)):
                    if occs[b][0] - occs[a][0] >= 3:
                        k3_t += 1; k3_h += int(occs[a][1] == occs[b][1])
        for t3, occs in tri.items():
            for a in range(len(occs)):
                for b in range(a + 1, len(occs)):
                    if occs[b][0] - occs[a][0] >= 4:
                        s4_t += 1; s4_h += int(occs[a][1] == occs[b][1])

    rng = random.Random(9099)
    k4_d_h, k4_d_t = 0, 0
    for w, occs in glob_uni.items():
        if len(occs) < 2:
            continue
        for _ in range(min(30, len(occs))):
            a, b = rng.sample(range(len(occs)), 2)
            if occs[a][0] != occs[b][0]:
                k4_d_t += 1; k4_d_h += int(occs[a][1] == occs[b][1])

    k4_s = 100.0 * k4_s_h / max(1, k4_s_t)
    k4_d = 100.0 * k4_d_h / max(1, k4_d_t)
    k4_sd = k4_s / max(1e-6, k4_d)
    k3 = 100.0 * k3_h / max(1, k3_t)
    sync = k3 / max(1e-6, k4_s)
    sh_diff = 100.0 * sh_q[0] / max(1, sh_q[1]) - 100.0 * nsh_q[0] / max(1, nsh_q[1])

    # ParaF5_rare (>top15) on [COL] (first 83 folios)
    col_c = {w: col_core(w) for w in wc}
    top15 = set(k for k, _ in Counter(col_c[w] for w in sub_w).most_common(15))

    def f5_rare(c_paras):
        h, t = 0, 0
        for lines in c_paras:
            pc2 = Counter()
            for ln in lines:
                for i in range(len(ln) - 1):
                    a, b = ln[i], ln[i + 1]
                    if a != b and a not in top15 and b not in top15:
                        pc2[(a, b)] += 1
            for c in pc2.values():
                t += c; h += c if c >= 2 else 0
        return 100.0 * h / max(1, t)

    c_paras = [[[col_c.get(w, col_core(w)) for w in ln] for ln in par] for fol in folios[:83] for par in fol["paras"]]
    obs_f5 = f5_rare(c_paras)
    nf5 = []
    for _ in range(25):
        sp = []
        for lines in c_paras:
            flat = [x for ln in lines for x in ln]
            rng.shuffle(flat)
            ol, p0 = [], 0
            for ln in lines:
                ol.append(flat[p0 : p0 + len(ln)]); p0 += len(ln)
            sp.append(ol)
        nf5.append(f5_rare(sp))
    df5 = obs_f5 - sum(nf5) / len(nf5)

    # Task-10 company of rare words (BODY only, diff bifolios, rewired in Q) on first 83 folios
    t10_paras = []
    for fol in folios[:83]:
        f = fol["folio"].split("_")[0]
        m = codex_meta.get(f, {"Q": "?", "B": "?", "I": "?", "H": "?"})
        for par in fol["paras"]:
            t10_paras.append({"folio": f, "Q": m["Q"], "B": (m["Q"], m["B"]), "lines": par})
    z_t10, _, _, _ = m74_mod.run_company_test(t10_paras, lambda w: w, stratum_key="Q", n_perm=40, seed=9088)

    print(
        f"{label:<22s} | TTR={ttr1k:.2f} Hap={hapax:4.1f}% RealB={real_b:4.1f}% | "
        f"SH->q={sh_diff:+5.1f} AA/ABA={100*aa/max(1,pc):.2f}/{100*aba/max(1,tc):.2f}% | "
        f"K4_SD={k4_sd:4.2f}x ({k4_s:.2f}%) | K3={sync:4.2f}x ({k3_h}/{k3_t}) S4={s4_h}/{s4_t} | "
        f"PF5={df5:+.2f} T10={z_t10:+5.2f}"
    )


def main() -> None:
    print("=== M90 (Wave 4 — H2, tasks/17): 100%-RT Four-Beak Slicing FSM Under ALL 10 Walls ===")
    b_zl = m68_mod.load_b_structure("zl")
    b_it = m68_mod.load_b_structure("it")
    odd_zl = [fol for fol in b_zl if fol["idx"] % 2 == 1]
    real_b_vocab = set(w for fol in b_zl for par in fol["paras"] for ln in par for w in ln)
    codex_meta = m74_mod.load_codex_meta()

    pt_latin = m68_mod.load_latin_stream(120000)
    latin_digrams = [(pt_latin[i], pt_latin[i + 1]) for i in range(0, len(pt_latin) - 1, 2)]
    rng_sh = random.Random(9080)
    shuf_dg = list(latin_digrams)
    rng_sh.shuffle(shuf_dg)
    pt_shuf = [x for pair in shuf_dg for x in pair]

    dg_cnt = Counter(latin_digrams)
    all_pairs = [(a, b) for a in range(17) for b in range(17)]
    all_pairs.sort(key=lambda p: (-dg_cnt[p], p))
    ranks = {p: i for i, p in enumerate(all_pairs)}

    # Build 4 calibrated 100%-RT models (3x pooled seeds for K3/STEP4 power, 1st 83 folios for TTR/Hapax/T10)
    def build_3x(use_fsm: bool, use_walls: bool, pt: list[int], base_seed: int) -> list[dict]:
        out = []
        for sd in range(3):
            w = FourBeakSliceFSM(odd_zl, ranks, use_fsm=use_fsm, use_walls=use_walls, seed=base_seed + sd)
            fols, ok, tot = w.write_and_verify_codex(b_zl, pt[sd * 1000 : sd * 1000 + 60000], seed=base_seed + 50 + sd)
            assert ok == tot
            for f in fols:
                out.append({"folio": f"{f['folio']}_s{sd}", "idx": f["idx"], "paras": f["paras"]})
        return out

    f_null = build_3x(use_fsm=True, use_walls=True, pt=pt_shuf, base_seed=9010)
    f_base = build_3x(use_fsm=True, use_walls=False, pt=pt_latin, base_seed=9020)
    f_full = build_3x(use_fsm=True, use_walls=True, pt=pt_latin, base_seed=9030)
    f_2dsk = build_3x(use_fsm=False, use_walls=True, pt=pt_latin, base_seed=9040)
    print("RT 100% PASS on all 4 FourBeakSliceFSM models (3x pooled seeds = 69,252 decoded words each).\n")

    for name, fols in [
        ("FSM_NULL_SHUF (3x)", f_null),
        ("FSM_A_BASE_4BEAK (3x)", f_base),
        ("FSM_B_FULL_WALLS (3x)", f_full),
        ("FSM_C_2DISK_WALLS(3x)", f_2dsk),
        ("CURRIER_B_ZL", b_zl),
        ("CURRIER_B_IT", b_it),
    ]:
        evaluate_10_walls(name, fols, real_b_vocab, codex_meta)


if __name__ == "__main__":
    main()
