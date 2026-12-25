#!/usr/bin/env python3
"""
M88 (Wave 4 — Family H5, tasks/20_lossy_abbreviated_cipher.md):
Lossy / Consonant-Skeleton (Medieval Abbreviaturae) Cipher Embedded Inside Live
Currier B Seam + Bifolio + Hapax Morphology (100% RT for the Consonant Skeleton).

Tests the strongest hybrid hypothesis remaining after M26-M87:
  What if the cipher does NOT encode every vowel/letter 1:1, but encodes ONLY the
  medieval consonant skeleton (abjad / 3-consonant word abbreviation) into the word
  CORE `M_col` (using 1-disk, 2-disk autokey, M85 FSM dir/swap, or stem codebook),
  while the prefix `P`, ending `E`, `E->P` seam, `SH->q` boost, bifolio weather,
  and edge-glued hapaxes are generated freely by the live ODD-trained Currier B
  morphological frame?

Evaluated on BOTH:
  (A) All 5 Local Currier B Walls (K4_SD, SH->q, Hapax%, TTR1k, AA/ABA)
  (B) Unmasked Core-Level Cryptanalysis (immune to P/E seam dressing!):
      - K3_W / STEP4_W (full words)
      - K3_M / STEP4_M (unmasked M_col core stream!)
      - ParaF5_rare[M_col] (within-paragraph rare core pairs)
      - Task10_XFol[M_col] (cross-folio rare core company z-score, 30x within-section rewire)
      - Core-level 2-gram MI I(M_t; M_{t+1} | folio) excess over within-folio shuffle.
"""

from __future__ import annotations

import importlib.util
import math
import os
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

ROOT = str(Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab")
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import harness

harness.attach_voynich_box()
from box import sources
from box.sources import slot_cut


def load_module(name: str, rel_path: str):
    p = Path(__file__).resolve().parent.parent / rel_path
    spec = importlib.util.spec_from_file_location(name, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


m68_mod = load_module("m68_mod", "2026-12-24_lab_m68_zipf_two_speed_detector/machine.py")
m70_mod = load_module("m70_mod", "2026-12-24_lab_m70_two_speed_cryptanalysis/machine.py")
m77_mod = load_module("m77_mod", "2026-12-24_lab_m77_enigma_depth_3_4_rings/machine.py")
m85_mod = load_module("m85_mod", "2026-12-25_lab_m85_unwritten_fsm_wheel/machine.py")

REPO = Path(__file__).resolve().parents[3]
PERIOD_DIR = REPO / "data" / "period"
CONS13_MAP = {
    "b": 0, "c": 1, "k": 1, "q": 1, "d": 2, "f": 3, "g": 4, "h": 4,
    "l": 5, "m": 6, "n": 7, "p": 8, "r": 9, "s": 10, "x": 10, "z": 10,
    "t": 11, "v": 12, "w": 12,
}


def load_latin_consonant_data(n_words: int = 30000):
    """Load medieval Latin texts -> (flat_cons13_stream, per_word_3cons_stems)."""
    cons_flat = []
    stems = []
    for name in (
        "latin_herbarium_egerton747.txt",
        "latin_trotula.txt",
        "latin_viterbo_de_balneis.txt",
    ):
        txt = (PERIOD_DIR / name).read_text(encoding="utf-8", errors="ignore").lower()
        for w in re.findall(r"[a-z]+", txt):
            cs = [CONS13_MAP[ch] for ch in w if ch in CONS13_MAP]
            if not cs:
                continue
            cons_flat.extend(cs)
            stems.append(tuple(cs[:3]))
            if len(stems) >= n_words:
                return cons_flat, stems
    return cons_flat, stems


def pme_split(w: str) -> tuple[str, str, str]:
    res = slot_cut.cut(w)
    if res is None:
        return ("", w, "")
    p = "" if res[0] == "-" else res[0]
    m = "".join("" if x == "-" else x for x in res[1:6])
    e = "".join("" if x == "-" else x for x in res[6:])
    return (p, m, e)


def core_m_col(w: str) -> str:
    _, m, _ = pme_split(w)
    return re.sub(r"e+", "e", re.sub(r"i+", "i", re.sub(r"[ktpf]", "G", m)))


# ---------------------------------------------------------------------------
# Live Currier B Seam + Bifolio + Hapax Frame Trained Strictly on ODD Folios
# ---------------------------------------------------------------------------

class LiveBSeamFrame:
    """
    Learns authentic ODD Currier B P+E seam & bifolio morphological dressing given a
    target core class `m_col` (so the cipher controls ONLY `m_col`, while P, E, SH->q,
    bifolio knobs, and rare word gluing match authentic Currier B!).
    """

    def __init__(self, odd_folios: list[dict], seed: int = 8801):
        self.rng = random.Random(seed)
        # Collect real B words indexed by m_col and by (prev_seam_tag, m_col)
        self.words_by_m: dict[str, Counter] = defaultdict(Counter)
        self.words_by_tag_m: dict[tuple[str, str], Counter] = defaultdict(Counter)
        self.m_counts = Counter()
        self.all_words = Counter()

        for f in odd_folios:
            for par in f["paras"]:
                for ln in par:
                    for i, w in enumerate(ln):
                        mc = core_m_col(w)
                        if not mc:
                            continue
                        self.m_counts[mc] += 1
                        self.all_words[w] += 1
                        self.words_by_m[mc][w] += 1
                        tag = self._prev_tag(ln[i - 1]) if i > 0 else "START"
                        self.words_by_tag_m[(tag, mc)][w] += 1

        # Top 169 distinct m_col cores (13 x 13 grid!) for 100%-RT consonant-digram encoding!
        # (Pad with valid rare m_col if < 169)
        top_m = [m for m, _ in self.m_counts.most_common(169)]
        self.cores_169 = top_m
        self.core_to_idx = {m: i for i, m in enumerate(top_m)}

        # Precompute weighted word pools for fast sampling per (tag, m_col)
        self.pool_m: dict[str, tuple[list[str], list[float]]] = {}
        self.pool_tm: dict[tuple[str, str], tuple[list[str], list[float]]] = {}
        for mc in self.cores_169:
            items = list(self.words_by_m[mc].items())
            self.pool_m[mc] = ([k for k, _ in items], [float(v) for _, v in items])
        for (tag, mc), cnt in self.words_by_tag_m.items():
            if mc in self.core_to_idx and sum(cnt.values()) >= 3:
                items = list(cnt.items())
                self.pool_tm[(tag, mc)] = ([k for k, _ in items], [float(v) for _, v in items])

        # Also keep short glue words (len <= 3) to simulate authentic edge-glued hapaxes without
        # breaking core_m_col decoding? Note: gluing changes core_m_col, so to keep 100% RT on
        # core_m_col we pick rare authentic B words inside words_by_m[mc] (preserving exact mc!)
        self.rare_by_m: dict[str, list[str]] = {}
        for mc in self.cores_169:
            rws = [w for w, c in self.words_by_m[mc].items() if c == 1]
            self.rare_by_m[mc] = rws

    @staticmethod
    def _prev_tag(prev_w: str) -> str:
        if not prev_w:
            return "START"
        if "sh" in prev_w or "ch" in prev_w:
            return "BCH"
        if prev_w[-1] in ("y", "n", "l", "r", "m"):
            return prev_w[-1]
        return "O"

    def dress_core(self, mc: str, prev_w: str, folio_q_bias: float, folio_ai_bias: float, rng: random.Random) -> str:
        """
        Choose an authentic real Currier B word whose EXACT `core_m_col(w) == mc`
        (guaranteeing 100.0% round-trip recovery of `mc`!), respecting:
          - 1-step seam (SH/CH -> q-, -y -> q-, START -> non-q)
          - folio-level weather bias (q- & -aiin/-edy knobs)
          - AA avoidance against prev_w!
        """
        tag = self._prev_tag(prev_w)
        if (tag, mc) in self.pool_tm:
            ws, wt = self.pool_tm[(tag, mc)]
        else:
            ws, wt = self.pool_m[mc]
        # Apply gentle folio weather & AA avoidance
        adj_w = []
        for w, base in zip(ws, wt):
            mult = 1.0
            if w == prev_w:
                mult *= 0.25
            if w.startswith("q"):
                mult *= folio_q_bias
                if tag == "BCH":
                    mult *= 2.0
                elif tag == "START":
                    mult *= 0.35
            if w.endswith("aiin") or w.endswith("ain"):
                mult *= folio_ai_bias
            adj_w.append(base * mult)
        tot = sum(adj_w)
        r = rng.random() * tot
        acc = 0.0
        for w, a in zip(ws, adj_w):
            acc += a
            if acc >= r:
                return w
        return ws[-1]


# ---------------------------------------------------------------------------
# 4 Consonant-Skeleton Cipher Modes (All 100% RT for the Consonant Skeleton!)
# ---------------------------------------------------------------------------

class M88AbbreviatedSkeletonCipher:
    """
    100%-RT consonant-skeleton encoder into Currier B `M_col` cores (13 x 13 = 169 grid)
    dressed by LiveBSeamFrame (preserving authentic P/E seam, SH->q, folio weather):
      - ABJ_1_STATIC_1C : 1 consonant (0..12) -> Zipf-ranked core class (mod 13), static
      - ABJ_2_AUTO_2C   : consonant digram (c1, c2) in 13x13 -> 2-disk autokey on 169 cores
      - ABJ_3_FSM_2C    : consonant digram (c1, c2) -> M85-style FSM (2 disks + dir toggle
                          + ring swap = 676 states) on 169 cores!
      - ABJ_4_STEM_CB   : 3-consonant word stem -> fixed codebook core in 169 cores!
      - ABJ_NULL_0PT    : matched 0-plaintext random consonant digrams through ABJ_3_FSM_2C.
    """

    def __init__(self, frame: LiveBSeamFrame, digram_ranks: dict[tuple[int, int], int], stem_ranks: dict[tuple, int], mode: str, seed: int = 8810):
        self.frame = frame
        self.mode = mode
        self.pair_to_rank = dict(digram_ranks)
        self.rank_to_pair = {r: p for p, r in self.pair_to_rank.items()}
        self.stem_to_idx = {st: (r % len(frame.cores_169)) for st, r in stem_ranks.items()}
        self.n_cores = len(frame.cores_169)  # up to 169

        rng = random.Random(seed)
        # 13x13 permutations inside Zipf bands for 2-disk & FSM modes
        self.n_tiers = self.n_cores // 13
        self.pa, self.pa_inv = self._make_perms(13, 13, rng)
        self.pb, self.pb_inv = self._make_perms(13, 13, rng)
        self.pd, self.pd_inv = self._make_perms(13, 13, rng)

    @staticmethod
    def _make_perms(nt: int, sz: int, rng: random.Random):
        fwd, inv = [], []
        for _ in range(nt):
            p = list(range(sz)); rng.shuffle(p)
            ip = [0] * sz
            for i, v in enumerate(p): ip[v] = i
            fwd.append(p); inv.append(ip)
        return fwd, inv

    def _enc_rank(self, r: int, st: tuple[int, int, int, int]) -> int:
        s0, s1, d_dir, swap = st
        tier, slot = divmod(r, 13)
        if tier >= self.n_tiers:
            tier = self.n_tiers - 1
        fl = (0 if d_dir == 1 else 1) + 2 * swap
        if swap == 0:
            x = self.pa[(s0 + tier) % 13][(slot + s0) % 13]
            x = self.pb[(s1 + fl) % 13][x]
        else:
            x = self.pd[(s1 + tier) % 13][(slot + s1) % 13]
            x = self.pa[(s0 + fl) % 13][x]
        return tier * 13 + x

    def _dec_idx(self, idx: int, st: tuple[int, int, int, int]) -> int:
        s0, s1, d_dir, swap = st
        tier, x = divmod(idx, 13)
        fl = (0 if d_dir == 1 else 1) + 2 * swap
        if swap == 0:
            x = self.pb_inv[(s1 + fl) % 13][x]
            slot = (self.pa_inv[(s0 + tier) % 13][x] - s0) % 13
        else:
            x = self.pa_inv[(s0 + fl) % 13][x]
            slot = (self.pd_inv[(s1 + tier) % 13][x] - s1) % 13
        return tier * 13 + slot

    def _step(self, st: tuple[int, int, int, int], u: tuple[int, int]) -> tuple[int, int, int, int]:
        s0, s1, d_dir, swap = st
        c1, c2 = u
        if self.mode == "ABJ_2_AUTO_2C":
            ns0 = (s0 + c1 + 1) % 13
            ns1 = (s1 + (1 if c2 in (3, 4, 8, 12) else 0)) % 13
            return (ns0, ns1, 1, 0)
        if self.mode in ("ABJ_3_FSM_2C", "ABJ_NULL_0PT"):
            if c1 in (3, 8):
                d_dir = -d_dir
            if c2 in (4, 12):
                swap ^= 1
            if swap == 0:
                ns0 = (s0 + d_dir * (c1 + 1)) % 13
                ns1 = (s1 + d_dir * (1 if c2 in (3, 4, 8, 12) else 0)) % 13
            else:
                ns1 = (s1 + d_dir * (c1 + 1)) % 13
                ns0 = (s0 + d_dir * (1 if c2 in (3, 4, 8, 12) else 0)) % 13
            return (ns0, ns1, d_dir, swap)
        return st

    def encode_and_verify_corpus(
        self,
        b_struct: list[dict],
        cons_stream: list[int],
        stems: list[tuple],
        seed: int = 8820,
    ) -> list[dict]:
        rng = random.Random(seed)
        pairs = [(cons_stream[2 * i], cons_stream[2 * i + 1]) for i in range(len(cons_stream) // 2)]
        ptr = 0
        out = []

        for f in b_struct:
            fidx = f["idx"]
            # Authentic folio-level weather knobs (matching M54/M75!)
            fq = math.exp(rng.gauss(0, 0.35))
            fai = math.exp(rng.gauss(0, 0.35))
            st = ((fidx * 5 + 2) % 13, (fidx * 7 + 3) % 13, 1, 0)
            st_init = st

            out_paras = []
            true_seq = []
            for par in f["paras"]:
                ol = []
                for ln in par:
                    prev_w = ""
                    ws = []
                    for _ in ln:
                        if self.mode == "ABJ_1_STATIC_1C":
                            c = cons_stream[ptr]; ptr += 1
                            # Pick tier randomly (Zipf-weighted 0..min(5, n_tiers-1)) -> core idx = tier*13 + c
                            # Decoding `core_idx % 13 == c` is 100% RT!
                            tier = min(self.n_tiers - 1, int(rng.expovariate(0.75)))
                            c_idx = tier * 13 + c
                            true_seq.append(c)
                        elif self.mode == "ABJ_4_STEM_CB":
                            sm = stems[ptr]; ptr += 1
                            c_idx = self.stem_to_idx.get(sm, hash(sm) % self.n_cores)
                            true_seq.append(c_idx)
                        else:
                            u = pairs[ptr]; ptr += 1
                            r = self.pair_to_rank[u]
                            if r >= self.n_tiers * 13:
                                r = r % (self.n_tiers * 13)
                            c_idx = self._enc_rank(r, st)
                            true_seq.append(self.rank_to_pair[r])
                            st = self._step(st, u)
                        mc = self.frame.cores_169[c_idx]
                        w = self.frame.dress_core(mc, prev_w, fq, fai, rng)
                        ws.append(w)
                        prev_w = w
                    ol.append(ws)
                out_paras.append(ol)

            # Assert 100% RT decode directly from the generated surface B words!
            st_d = st_init
            dec_seq = []
            for par in out_paras:
                for ln in par:
                    for w in ln:
                        mc = core_m_col(w)
                        c_idx = self.frame.core_to_idx[mc]
                        if self.mode == "ABJ_1_STATIC_1C":
                            dec_seq.append(c_idx % 13)
                        elif self.mode == "ABJ_4_STEM_CB":
                            dec_seq.append(c_idx)
                        else:
                            r_d = self._dec_idx(c_idx, st_d)
                            u_d = self.rank_to_pair[r_d]
                            dec_seq.append(u_d)
                            st_d = self._step(st_d, u_d)
            assert dec_seq == true_seq, f"100% RT FAILED in {self.mode} on {f['folio']}"
            out.append({"folio": f["folio"], "idx": fidx, "paras": out_paras})
        print(f"  [RT OK] {self.mode:18s}: {ptr:5d} consonant units decoded from surface B words (100.0% RT)")
        return out


# ---------------------------------------------------------------------------
# Unmasked Core-Level Cryptanalytic Probes (Immune to P/E Seam Dressing!)
# ---------------------------------------------------------------------------

def to_mcol_folios(folios: list[dict]) -> list[dict]:
    """Strip P and E completely, keeping ONLY the unmasked M_col core stream."""
    return [
        {
            "folio": f["folio"],
            "idx": f["idx"],
            "paras": [[[core_m_col(w) or "_" for w in ln] for ln in par] for par in f["paras"]],
        }
        for f in folios
    ]


def eval_para_f5_rare_mcol(m_folios: list[dict], n_perm: int = 30, seed: int = 8851) -> tuple[float, int]:
    """Within-paragraph rare-core distinct bigram repeat excess (excluding top-15 cores)."""
    all_m = [m for f in m_folios for par in f["paras"] for ln in par for m in ln]
    top15 = {m for m, _ in Counter(all_m).most_common(15)}
    paras = [[m for ln in par for m in ln] for f in m_folios for par in f["paras"]]
    paras = [p for p in paras if len(p) >= 20]

    def f5_rate(plist) -> float:
        h = t = 0
        for st in plist:
            bgs = [(a, b) for a, b in zip(st, st[1:]) if a != b and a not in top15 and b not in top15]
            if len(bgs) < 4:
                continue
            c = Counter(bgs)
            h += sum(v for v in c.values() if v >= 2)
            t += len(bgs)
        return 100.0 * h / max(1, t)

    obs = f5_rate(paras)
    rng = random.Random(seed)
    nulls = []
    for _ in range(n_perm):
        sh = []
        for st in paras:
            s2 = list(st); rng.shuffle(s2); sh.append(s2)
        nulls.append(f5_rate(sh))
    return obs - float(np.mean(nulls)), int(np.sum(np.array(nulls) >= obs))


def eval_task10_xfol_mcol(m_folios: list[dict], n_perm: int = 30, seed: int = 8861) -> float:
    """
    Cross-folio company of rare M_col cores (df in 4..20 folios) on BODY lines only:
    z-score of rare-pair co-occurrence across different folios vs 30x folio-size-preserving rewire.
    """
    fol_sets = []
    for f in m_folios:
        s = set(m for par in f["paras"] for ln in par[1:] for m in ln)
        if s:
            fol_sets.append(s)
    df = Counter(m for s in fol_sets for m in s)
    rare = {m for m, c in df.items() if 4 <= c <= 20}
    r_lists = [sorted(s & rare) for s in fol_sets]

    def pair_reappear(slist) -> float:
        pc = Counter()
        for s in slist:
            for i in range(len(s)):
                a = s[i]
                for j in range(i + 1, len(s)):
                    pc[(a, s[j])] += 1
        return sum(v * (v - 1) // 2 for v in pc.values()) / max(1, sum(pc.values()))

    obs = pair_reappear(r_lists)
    # Build incidence edges (folio_idx, item) and swap-rewire
    edges = [(fi, m) for fi, s in enumerate(r_lists) for m in s]
    rng = random.Random(seed)
    nulls = []
    for _ in range(n_perm):
        # Random permutation of item labels preserving df and approx folio size
        ms = [m for _, m in edges]
        rng.shuffle(ms)
        by_f = defaultdict(set)
        for (fi, _), m2 in zip(edges, ms):
            by_f[fi].add(m2)
        nulls.append(pair_reappear([sorted(v) for v in by_f.values()]))
    na = np.array(nulls)
    sd = max(1e-6, float(np.std(na)))
    return (obs - float(np.mean(na))) / sd


def eval_core_bigram_mi(m_folios: list[dict], n_perm: int = 25, seed: int = 8871) -> tuple[float, int]:
    """Within-line M_t -> M_{t+1} MI excess (mbit) over within-folio shuffle."""
    fol_lines = [[[m for m in ln] for par in f["paras"] for ln in par] for f in m_folios]

    def mi_val(fls) -> float:
        pairs = [(a, b) for lns in fls for ln in lns for a, b in zip(ln, ln[1:])]
        n = len(pairs)
        cxy = Counter(pairs); cx = Counter(a for a, _ in pairs); cy = Counter(b for _, b in pairs)
        return 1000.0 * sum((c / n) * math.log2((c * n) / (cx[a] * cy[b])) for (a, b), c in cxy.items()) if n else 0.0

    obs = mi_val(fol_lines)
    rng = random.Random(seed)
    nulls = []
    for _ in range(n_perm):
        sh = []
        for lns in fol_lines:
            flat = [m for ln in lns for m in ln]
            rng.shuffle(flat)
            pos = 0
            sl = []
            for ln in lns:
                sl.append(flat[pos : pos + len(ln)])
                pos += len(ln)
            sh.append(sl)
        nulls.append(mi_val(sh))
    return obs - float(np.mean(nulls)), int(np.sum(np.array(nulls) >= obs))


def main():
    print("=" * 118)
    print("M88 (Wave 4 — Family H5): Lossy / Consonant-Skeleton (Abbreviaturae) Cipher Inside Live Currier B Seam Frame")
    print("=" * 118)

    b_zl = m68_mod.load_b_structure("zl")
    b_it = m68_mod.load_b_structure("it")
    odd_zl = [f for f in b_zl if f["idx"] % 2 == 1]
    frame = LiveBSeamFrame(odd_zl, seed=8801)
    print(f"  [FRAME] ODD Currier B frame initialized with {len(frame.cores_169)} distinct M_col cores (13x{len(frame.cores_169)//13} grid)")

    cons_flat, stems = load_latin_consonant_data(30000)
    pairs = [(cons_flat[2 * i], cons_flat[2 * i + 1]) for i in range(len(cons_flat) // 2)]
    pc = Counter(pairs)
    all_p = [(a, b) for a in range(13) for b in range(13)]
    all_p.sort(key=lambda p: (-pc[p], p))
    digram_ranks = {p: i for i, p in enumerate(all_p)}

    sc = Counter(stems)
    stem_ranks = {st: i for i, (st, _) in enumerate(sc.most_common())}

    rng_n = random.Random(8899)
    shuf_cons = list(cons_flat)
    rng_n.shuffle(shuf_cons)

    print("\n--- 1. Round-Trip Verification (100% RT Consonant-Skeleton Recovery from Surface B Words) ---")
    corpora = [
        ("ABJ_1_STATIC_1C", M88AbbreviatedSkeletonCipher(frame, digram_ranks, stem_ranks, "ABJ_1_STATIC_1C", 8811).encode_and_verify_corpus(b_zl, cons_flat, stems, 8821)),
        ("ABJ_2_AUTO_2C",   M88AbbreviatedSkeletonCipher(frame, digram_ranks, stem_ranks, "ABJ_2_AUTO_2C",   8812).encode_and_verify_corpus(b_zl, cons_flat, stems, 8822)),
        ("ABJ_3_FSM_2C",    M88AbbreviatedSkeletonCipher(frame, digram_ranks, stem_ranks, "ABJ_3_FSM_2C",    8813).encode_and_verify_corpus(b_zl, cons_flat, stems, 8823)),
        ("ABJ_4_STEM_CB",   M88AbbreviatedSkeletonCipher(frame, digram_ranks, stem_ranks, "ABJ_4_STEM_CB",   8814).encode_and_verify_corpus(b_zl, cons_flat, stems, 8824)),
        ("ABJ_NULL_0PT",    M88AbbreviatedSkeletonCipher(frame, digram_ranks, stem_ranks, "ABJ_NULL_0PT",    8813).encode_and_verify_corpus(b_zl, shuf_cons, stems, 8825)),
        ("M66_0PT_CODEX",   m77_mod.build_m66_codex_as_folios(8866)),
        ("CURRIER_B_ZL",    b_zl),
        ("CURRIER_B_IT",    b_it),
    ]

    print("\n--- 2. Local Currier B Walls vs Unmasked M_col Core Cryptanalysis ---")
    hdr = (
        f"{'Corpus':16s} | {'K4_SD':>5s} {'SH->q':>6s} {'Hap%':>5s} {'TTR1k':>5s} {'AA/ABA':>10s} | "
        f"{'K3_W':>5s} {'S4W':>5s} | {'K3_M':>5s} {'S4M':>6s} | {'PF5_M':>6s} {'p':>4s} | {'T10_M':>6s} | {'MI_M(mbit)':>11s}"
    )
    print(hdr)
    print("-" * len(hdr))
    for name, corp in corpora:
        lw = m85_mod.eval_local_walls(corp)
        rk_w = m77_mod.eval_k3_and_step4(corp)
        mcorp = to_mcol_folios(corp)
        rk_m = m77_mod.eval_k3_and_step4(mcorp)
        pf5, pf5_p = eval_para_f5_rare_mcol(mcorp, n_perm=30, seed=8851)
        t10 = eval_task10_xfol_mcol(mcorp, n_perm=30, seed=8861)
        mim, mim_p = eval_core_bigram_mi(mcorp, n_perm=25, seed=8871)
        aa = f"{lw['aa']:.2f}/{lw['aba']:.2f}"
        s4w = f"{rk_w['s4_h']}/{rk_w['s4_t']}"
        s4m = f"{rk_m['s4_h']}/{rk_m['s4_t']}"
        print(
            f"{name:16s} | {lw['k4_sd']:4.2f}x {lw['sh_q']:+5.1f}p {lw['hap']:4.1f}% {lw['ttr']:.3f} {aa:>10s} | "
            f"{rk_w['sync']:4.2f}x {s4w:>5s} | {rk_m['sync']:4.2f}x {s4m:>6s} | {pf5:+5.2f} {pf5_p:2d}/30 | "
            f"{t10:+5.2f}z | {mim:+6.1f}({mim_p:2d})"
        )


if __name__ == "__main__":
    main()
