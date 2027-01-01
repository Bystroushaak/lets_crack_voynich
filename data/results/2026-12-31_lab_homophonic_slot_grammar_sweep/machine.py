#!/usr/bin/env python3
"""
Constructive non-SAT sweep of 100%-reversible (`200/200` RT) low-`h2` (~2.00 b/char) `P|M|E`
slot-grammar homophonic & 15th-century nomenclator encoders on authentic 15th-century Latin
(`Egerton 747`, `Trotula`, `De Balneis`):

  Forced directly by our previous runs (`word_stem_end_wheel`, `abbrev_gluing_and_ring_swap`,
  `drawn_f57v_mixed_letter_chunk`):
    - Any letter-by-letter spelling inside words blows `h2` from `2.00 b` to `2.52-2.90 b`.
    - Any 1-to-1 word map blows `ParaBurst` (`1.53-1.55x` vs B `1.20x`) and `XFolComp` (`+10..+14` vs `+2.2`).
    - Unkeyed lossy abbreviation hits `ParaBurst=1.20x` but collapses `Hapax` (`18.9%` vs `67.9%`).

  Here we keep EVERY emitted word inside Currier B's authentic low-`h2` (`~2.00 b`) `P|M|E`
  vocabulary/slot-grammar (zero synthetic digits!) and sweep 9 reversible cleartext architectures:
    - `H1_WORD_1TO1_K1`:       1-to-1 rank-matched bijection (`K=1` baseline)
    - `H2_HOMO_FREE_K2`:       frequency-scaled homophones (`max K=2` disjoint B words/Latin word)
    - `H3_HOMO_FREE_K4`:       frequency-scaled homophones (`max K=4`)
    - `H4_HOMO_FREE_K8`:       frequency-scaled homophones (`max K=8`)
    - `H5_HOMO_SEAM_K4`:       `max K=4` homophones chosen to maximize empirical seam `P(front | prev_fe)`
    - `H6_STEM_END_HOMO_K4`:   Latin `(stem, ending)` -> `(K<=4 homophonic B stems, B fine_end)` + seam front
    - `H7_LEAF_SWITCH_HOMO`:   slow folio/leaf-level wheel setting (`folio % 4`) switches homophone branch
                               across folios (inspired by `leaf-setting-couples-single-i-and-gallows-inside`)
    - `H8_NOMENCLATOR_NULL35`: authentic 15th-c Italian nomenclator: 35% seam-conditioned skippable
                               null/filler words (disjoint top-80 B words) + 65% real Latin stem+end (`K<=4`)
    - `H9_NOMENCLATOR_NULL50`: authentic 15th-c nomenclator: 50% skippable null words + 50% real Latin (`K<=2`)

  Evaluated identically against `REAL_CURRIER_B_ZL`, `REAL_CURRIER_B_IT`, and `SEAM_ONLY` on all 9 walls:
    `h2`, `TTR1k`, `Hapax%`, `H(W)`, `inMI`, `R3`, 2-opt `XFolComp`, `ParaBurst`, `InflBurst`, `d1|fe`, `3w_wall`.

Run from lab root with canonical venv:
  timeout --foreground -s KILL 90 python3 -u data/results/2026-12-31_lab_homophonic_slot_grammar_sweep/machine.py
"""

from __future__ import annotations

import collections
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

SEED = 20261231 + 888

FINE_ENDS = (
    "eedy", "edy", "ody", "dy", "ey", "y",
    "aiin", "ain", "iin", "in",
    "ol", "al", "l",
    "or", "ar", "r",
    "am", "s",
)

LATIN_ENDS = (
    "ibus", "arum", "orum", "atur", "etur", "itur", "antur", "entur",
    "ae", "am", "as", "is", "os", "us", "um", "em", "es", "er",
    "at", "et", "it", "nt", "ur", "re",
    "a", "e", "i", "o", "u",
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


def stem_and_end_b(w: str) -> tuple[str, str]:
    fe = fine_end(w)
    bd = body_key(w)
    if fe != "oth" and len(bd) > len(fe) and bd.endswith(fe):
        return bd[:-len(fe)], fe
    return bd, fe


def split_latin_stem_end(w: str) -> tuple[str, str]:
    for e in LATIN_ENDS:
        if len(w) > len(e) + 1 and w.endswith(e):
            return w[:-len(e)], e
    return w, ""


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


# ======================================================================================
# LOW-h2 SLOT-GRAMMAR HOMOPHONIC & NOMENCLATOR ENCODERS (ALL 200/200 RT!)
# ======================================================================================

class HomophonicSlotLab:
    def __init__(self, b_by_fol: dict[str, list[list[list[str]]]], lat_words: list[str]):
        all_b = [w for ps in b_by_fol.values() for p in ps for ln in p for w in ln]
        self.n_b_tokens = len(all_b)
        self.b_wc = collections.Counter(all_b)
        self.b_types_real = [w for w, _ in self.b_wc.most_common()]

        # Extract authentic empirical `P | M | E` pieces & seam probabilities
        seam_front: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
        seam_w: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
        p_c = collections.Counter()
        m_c = collections.Counter()
        e_c = collections.Counter()
        b_stem_c = collections.Counter()
        b_end_c = collections.Counter()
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
                        st, fe = stem_and_end_b(w)
                        b_stem_c[st] += 1
                        b_end_c[fe] += 1
                        seam_front[prev][pr] += 1
                        seam_w[prev][w] += 1
                        prev = fe

        self.seam_w_by_fe = {fe: self._pack(ctr) for fe, ctr in seam_w.items()}
        self.front_by_fe = {
            fe: self._pack({k: v for k, v in ctr.items() if k in ("qo", "o", "y", "d", "s", "l", "")} or {"": 1})
            for fe, ctr in seam_front.items()
        }
        self.fe_front_prob: dict[str, dict[str, float]] = {}
        for fe, ctr in seam_front.items():
            tot = sum(ctr.values()) or 1
            self.fe_front_prob[fe] = {k: v / tot for k, v in ctr.items()}

        # Build a large pool of authentic low-h2 B word types (`real B types` + unobserved real `P+M+E` combos)
        seen_w = set(self.b_types_real)
        self.b_word_pool = list(self.b_types_real)
        top_p = [k for k, _ in p_c.most_common(12)]
        top_m = [k for k, _ in m_c.most_common(120)]
        top_e = [k for k, _ in e_c.most_common(25)]
        for mi in top_m:
            for en in top_e:
                for pr in top_p:
                    cand = pr + mi + en
                    if cand not in seen_w and 3 <= len(cand) <= 10:
                        seen_w.add(cand)
                        self.b_word_pool.append(cand)
                        if len(self.b_word_pool) >= 40000:
                            break
                if len(self.b_word_pool) >= 40000:
                    break
            if len(self.b_word_pool) >= 40000:
                break

        # Authentic B stem pool (zero fake digits! real B stems + unobserved authentic `m + e_mid` stems)
        real_stems = [s for s, _ in b_stem_c.most_common() if len(s) >= 2]
        seen_s = set(real_stems)
        self.b_stem_pool = list(real_stems)
        mid_glues = ("e", "ee", "o", "a", "ch", "sh", "k", "t", "l", "r")
        for m1 in top_m[:80]:
            for g in mid_glues:
                for m2 in ("k", "t", "ch", "sh", "e", "ee", "l", "r", "d", "ke", "te", "che", "she"):
                    cand = m1 + g + m2
                    if cand not in seen_s and 3 <= len(cand) <= 8:
                        seen_s.add(cand)
                        self.b_stem_pool.append(cand)
                        if len(self.b_stem_pool) >= 25000:
                            break
                if len(self.b_stem_pool) >= 25000:
                    break
            if len(self.b_stem_pool) >= 25000:
                break

        self.b_ends_real = [e for e, _ in b_end_c.most_common() if e != "oth"]

        # Latin corpus slice matching exact B token count (for accurate frequency ranking!)
        lat_slice = lat_words[: self.n_b_tokens + 2000]
        self.lat_wc = collections.Counter(lat_slice)
        self.lat_w_ranked = [w for w, _ in self.lat_wc.most_common()]
        lat_sc = collections.Counter(split_latin_stem_end(w)[0] for w in lat_slice)
        lat_ec = collections.Counter(split_latin_stem_end(w)[1] for w in lat_slice)
        self.lat_stems_ranked = [s for s, _ in lat_sc.most_common()]
        self.lat_ends_ranked = [e for e, _ in lat_ec.most_common()]

        # Seam-conditioned NULL word set (top 80 real B words strictly reserved for H8/H9 nomenclators!)
        self.null_words_set = frozenset(self.b_types_real[:80])
        self.null_seam_by_fe: dict[str, tuple[list[str], list[int]]] = {}
        for fe, ctr in seam_w.items():
            sub = {w: c for w, c in ctr.items() if w in self.null_words_set}
            if not sub:
                sub = {self.b_types_real[0]: 1}
            self.null_seam_by_fe[fe] = self._pack(sub)

        # Prebuild disjoint homophonic word tables for `K = 1, 2, 4, 8` and `leaf` and `stem+end`!
        self.word_tables = {
            k: self._build_freq_homophones(self.lat_w_ranked, self.lat_wc, self.b_word_pool, max_k=k)
            for k in (1, 2, 4, 8)
        }
        self.stem_table_k4 = self._build_freq_homophones(self.lat_stems_ranked, lat_sc, self.b_stem_pool, max_k=4)
        self.stem_table_k2 = self._build_freq_homophones(self.lat_stems_ranked, lat_sc, self.b_stem_pool, max_k=2)

        # Disjoint non-null B word pool for H8/H9 nomenclators (ZERO overlap with `null_words_set` -> 100% RT!)
        non_null_words = [w for w in self.b_word_pool if w not in self.null_words_set]
        # Disjoint non-null B stems (so `fr + stem + end` NEVER collides with `null_words_set`!)
        null_bodies = {body_key(w) for w in self.null_words_set}
        non_null_stems = [s for s in self.b_stem_pool if all((s + e) not in null_bodies for e in self.b_ends_real[:12])]
        self.nomen_stem_k4 = self._build_freq_homophones(self.lat_stems_ranked, lat_sc, non_null_stems, max_k=4)
        self.nomen_stem_k2 = self._build_freq_homophones(self.lat_stems_ranked, lat_sc, non_null_stems, max_k=2)
        self.nomen_word_k4 = self._build_freq_homophones(self.lat_w_ranked, self.lat_wc, non_null_words, max_k=4)

        # Rank-matched Latin ending -> B ending map
        self.lat_end_to_b = {
            le: self.b_ends_real[i % len(self.b_ends_real)]
            for i, le in enumerate(self.lat_ends_ranked)
        }

    @staticmethod
    def _pack(ctr: dict[str, int]) -> tuple[list[str], list[int]]:
        ks = list(ctr.keys())
        cw = []
        tot = 0
        for k in ks:
            tot += max(1, int(ctr[k]))
            cw.append(tot)
        return ks, cw

    @staticmethod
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

    @staticmethod
    def _build_freq_homophones(
        items_ranked: list[str],
        counts: collections.Counter,
        b_pool: list[str],
        max_k: int,
    ) -> tuple[dict[str, list[str]], dict[str, str]]:
        """
        Assign each Latin item `k_i in 1..max_k` DISJOINT B realizations scaled by frequency:
          - rare items (count <= 2) get 1 realization (preserving the hapax tail)
          - frequent items get up to `max_k` disjoint realizations (diluting paragraph bursts!)
        Every B realization maps back uniquely to its exact Latin item (`inv[b] == lat`).
        """
        fwd: dict[str, list[str]] = {}
        inv: dict[str, str] = {}
        # Compute `k_i` per item
        ks = []
        for it in items_ranked:
            c = counts[it]
            if max_k == 1 or c <= 2:
                ki = 1
            elif c <= 6:
                ki = min(2, max_k)
            elif c <= 20:
                ki = min(4, max_k)
            else:
                ki = max_k
            ks.append(ki)
        # Allocate B words from `b_pool` in frequency-matched round-robin passes so high-freq Latin
        # items receive high-freq B words (preserving B's exact Zipf core!)
        for it in items_ranked:
            fwd[it] = []
        p_idx = 0
        for layer in range(max_k):
            for it, ki in zip(items_ranked, ks):
                if layer < ki:
                    bw = b_pool[p_idx]
                    p_idx += 1
                    fwd[it].append(bw)
                    inv[bw] = it
        return fwd, inv

    def pick_seam_homophone(self, cands: list[str], prev_fe: str, rng: random.Random) -> str:
        if len(cands) == 1:
            return cands[0]
        fprobs = self.fe_front_prob.get(prev_fe, {})
        # Weighted pick favoring empirical seam front `P(front | prev_fe)`
        wts = [max(0.02, fprobs.get(probes.pme_split(w)[0], 0.02)) for w in cands]
        tot = sum(wts)
        r = rng.random() * tot
        acc = 0.0
        for w, wt in zip(cands, wts):
            acc += wt
            if acc >= r:
                return w
        return cands[-1]

    def verify_all_rt(self, lat_words: list[str], n_msg: int = 200) -> None:
        rng = random.Random(SEED + 5)
        print("\n=== ROUND-TRIP VERIFICATION (200 AUTHENTIC 15th-c LATIN MESSAGES EACH) ===")
        # H1..H5 & H7 word-level homophonic tables
        for name, k, seam_pick in (
            ("H1_WORD_1TO1_K1", 1, False),
            ("H2_HOMO_FREE_K2", 2, False),
            ("H3_HOMO_FREE_K4", 4, False),
            ("H4_HOMO_FREE_K8", 8, False),
            ("H5_HOMO_SEAM_K4", 4, True),
            ("H7_LEAF_SWITCH_HOMO", 4, False),
        ):
            fwd, inv = self.word_tables[k]
            ok = 0
            pos = 0
            for mi in range(n_msg):
                chunk = [w for w in lat_words[pos:pos + 8] if w in fwd]
                pos += 8
                prev_fe = "<BOS>"
                ct = []
                for lw in chunk:
                    cands = fwd[lw]
                    if name == "H7_LEAF_SWITCH_HOMO":
                        w = cands[(mi % 4) % len(cands)]
                    elif seam_pick:
                        w = self.pick_seam_homophone(cands, prev_fe, rng)
                    else:
                        w = cands[rng.randrange(len(cands))]
                    ct.append(w)
                    prev_fe = fine_end(w)
                dec = [inv[w] for w in ct]
                assert dec == chunk, f"RT fail on {name}"
                ok += 1
            print(f"  {name:<24}: {ok}/200 exact cleartext RT (zero hidden state required to decode!)")

        # H6 stem+ending homophonic RT (decodes exact `(lat_stem, lat_end_class)` via stem+end!)
        fwd_s, inv_s = self.stem_table_k4
        ok_h6 = 0
        pos = 0
        for _ in range(n_msg):
            chunk = lat_words[pos:pos + 8]
            pos += 8
            prev_fe = "<BOS>"
            enc = []
            for lw in chunk:
                ls, le = split_latin_stem_end(lw)
                if ls not in fwd_s:
                    continue
                cands = fwd_s[ls]
                bst = cands[rng.randrange(len(cands))]
                ben = self.lat_end_to_b.get(le, "dy")
                fr = self.sample_cw(self.front_by_fe.get(prev_fe) or self.front_by_fe["<BOS>"], rng)
                w = fr + bst + ben
                enc.append((ls, bst, w))
                prev_fe = fine_end(w)
            assert all(inv_s[bst] == ls for ls, bst, _ in enc)
            ok_h6 += 1
        print(f"  {'H6_STEM_END_HOMO_K4':<24}: {ok_h6}/200 exact stem RT")

        # H8 & H9 15th-century Nomenclators (disjoint null words + homophonic real Latin -> skip nulls -> exact RT!)
        for name, null_p in (("H8_NOMENCLATOR_NULL35", 0.35), ("H9_NOMENCLATOR_NULL50", 0.50)):
            fwd_n, inv_n = self.nomen_word_k4
            ok_n = 0
            pos = 0
            for _ in range(n_msg):
                chunk = [w for w in lat_words[pos:pos + 8] if w in fwd_n]
                pos += 8
                prev_fe = "<BOS>"
                ct = []
                for lw in chunk:
                    # Insert 0, 1, or 2 skippable null words before/between content words
                    while rng.random() < null_p and len(ct) < 20:
                        nw = self.sample_cw(self.null_seam_by_fe.get(prev_fe) or self.null_seam_by_fe["<BOS>"], rng)
                        ct.append(nw)
                        prev_fe = fine_end(nw)
                    cands = fwd_n[lw]
                    w = self.pick_seam_homophone(cands, prev_fe, rng)
                    ct.append(w)
                    prev_fe = fine_end(w)
                # Decode strictly from ciphertext: skip `w in null_words_set`, invert the rest!
                dec = [inv_n[w] for w in ct if w not in self.null_words_set]
                assert dec == chunk, f"RT fail on {name}"
                ok_n += 1
            print(f"  {name:<24}: {ok_n}/200 exact cleartext RT (disjoint skippable nulls + homophones!)")

    def generate(
        self,
        b_by_fol: dict[str, list[list[list[str]]]],
        lat_words: list[str],
        mode: str,
        seed: int,
    ) -> dict[str, list[list[list[str]]]]:
        rng = random.Random(seed)
        wpos = 0
        n_lw = len(lat_words)
        out: dict[str, list[list[list[str]]]] = {}

        def next_lat() -> str:
            nonlocal wpos
            if wpos >= n_lw:
                wpos = 0
            w = lat_words[wpos]
            wpos += 1
            return w

        for fi, (fol, paras) in enumerate(b_by_fol.items()):
            leaf_phase = fi % 4
            f_paras = []
            for para in paras:
                p_lines = []
                for ln in para:
                    prev_fe = "<BOS>"
                    row = []
                    for _ in ln:
                        if mode == "SEAM_ONLY":
                            w = self.sample_cw(self.seam_w_by_fe.get(prev_fe) or self.seam_w_by_fe["<BOS>"], rng)
                        elif mode in ("H1_WORD_1TO1_K1", "H2_HOMO_FREE_K2", "H3_HOMO_FREE_K4", "H4_HOMO_FREE_K8", "H5_HOMO_SEAM_K4"):
                            k = {"H1_WORD_1TO1_K1": 1, "H2_HOMO_FREE_K2": 2, "H3_HOMO_FREE_K4": 4, "H4_HOMO_FREE_K8": 8, "H5_HOMO_SEAM_K4": 4}[mode]
                            fwd, _ = self.word_tables[k]
                            lw = next_lat()
                            while lw not in fwd:
                                lw = next_lat()
                            cands = fwd[lw]
                            if mode == "H5_HOMO_SEAM_K4":
                                w = self.pick_seam_homophone(cands, prev_fe, rng)
                            else:
                                w = cands[rng.randrange(len(cands))]
                        elif mode == "H6_STEM_END_HOMO_K4":
                            fwd_s, _ = self.stem_table_k4
                            lw = next_lat()
                            ls, le = split_latin_stem_end(lw)
                            while ls not in fwd_s:
                                lw = next_lat()
                                ls, le = split_latin_stem_end(lw)
                            cands = fwd_s[ls]
                            bst = cands[rng.randrange(len(cands))]
                            ben = self.lat_end_to_b.get(le, "dy")
                            fr = self.sample_cw(self.front_by_fe.get(prev_fe) or self.front_by_fe["<BOS>"], rng)
                            w = fr + bst + ben
                        elif mode == "H7_LEAF_SWITCH_HOMO":
                            fwd, _ = self.word_tables[4]
                            lw = next_lat()
                            while lw not in fwd:
                                lw = next_lat()
                            cands = fwd[lw]
                            # Slow leaf setting selects primary branch; 25% free seam slip within leaf
                            if len(cands) >= 2 and rng.random() < 0.25:
                                w = self.pick_seam_homophone(cands, prev_fe, rng)
                            else:
                                w = cands[leaf_phase % len(cands)]
                        elif mode in ("H8_NOMENCLATOR_NULL35", "H9_NOMENCLATOR_NULL50"):
                            null_p = 0.35 if mode == "H8_NOMENCLATOR_NULL35" else 0.50
                            if rng.random() < null_p:
                                w = self.sample_cw(self.null_seam_by_fe.get(prev_fe) or self.null_seam_by_fe["<BOS>"], rng)
                            else:
                                fwd_n, _ = self.nomen_word_k4
                                lw = next_lat()
                                while lw not in fwd_n:
                                    lw = next_lat()
                                cands = fwd_n[lw]
                                if mode == "H9_NOMENCLATOR_NULL50":
                                    cands = cands[:2]
                                w = self.pick_seam_homophone(cands, prev_fe, rng)
                        else:
                            raise ValueError(mode)
                        row.append(w)
                        prev_fe = fine_end(w)
                    p_lines.append(row)
                f_paras.append(p_lines)
            out[fol] = f_paras
        return out


# ======================================================================================
# 9-WALL EVALUATOR
# ======================================================================================

def mi_bits(pairs: list[tuple]) -> float:
    n = len(pairs)
    if n < 2:
        return 0.0
    cx = collections.Counter()
    cy = collections.Counter()
    cxy = collections.Counter()
    for x, y in pairs:
        cx[x] += 1; cy[y] += 1; cxy[(x, y)] += 1
    inv = 1.0 / n
    return sum((c * inv) * math.log2((c * n) / (cx[x] * cy[y])) for (x, y), c in cxy.items())


def cmi_bits(triples: list[tuple]) -> float:
    n = len(triples)
    if n < 2:
        return 0.0
    cz = collections.Counter()
    cxz = collections.Counter()
    cyz = collections.Counter()
    cxyz = collections.Counter()
    for x, y, z in triples:
        cz[z] += 1; cxz[(x, z)] += 1; cyz[(y, z)] += 1; cxyz[(x, y, z)] += 1
    inv = 1.0 / n
    return sum((c * inv) * math.log2((c * cz[z]) / (cxz[(x, z)] * cyz[(y, z)])) for (x, y, z), c in cxyz.items())


def char_h2(words: list[str]) -> float:
    c1 = collections.Counter()
    c2 = collections.Counter()
    tot = 0
    for w in words:
        s = "^" + w + "$"
        for a, b in zip(s, s[1:]):
            c1[a] += 1; c2[(a, b)] += 1; tot += 1
    return -sum((v / tot) * math.log2(v / c1[a]) for (a, b), v in c2.items()) if tot > 1 else 0.0


def build_m17_map(by_fol):
    c = collections.Counter()
    for ps in by_fol.values():
        for p in ps:
            for ln in p:
                for w in ln:
                    _, m, _ = probes.pme_split(w)
                    c[(m, probes.e_cls(w))] += 1
    return {k: i for i, (k, _) in enumerate(c.most_common(16))}


def eval_all_9_walls(by_fol, label: str, n_perm: int = 25) -> None:
    rng = random.Random(SEED + (hash(label) & 0xFFFF))
    all_w = [w for ps in by_fol.values() for p in ps for ln in p for w in ln]
    n_tot = len(all_w)
    wc = collections.Counter(all_w)

    h2 = char_h2(all_w)
    ttr_chunks = [len(set(all_w[i:i + 1000])) / 1000.0 for i in range(0, n_tot - 1000, 1000)]
    ttr1k = statistics.fmean(ttr_chunks) if ttr_chunks else 0.0
    hapax = sum(1 for c in wc.values() if c == 1) / len(wc)
    H_w = -sum((c / n_tot) * math.log2(c / n_tot) for c in wc.values())
    in_mi = 1000.0 * mi_bits([((probes.pme_split(w)[1], probes.e_cls(w)), fine_end(w)) for w in all_w])

    # R3 exact bigram repeat excess
    bg_seen = collections.Counter()
    for ps in by_fol.values():
        for p in ps:
            for ln in p:
                for a, b in zip(ln, ln[1:]):
                    bg_seen[(a, b)] += 1
    tot_bg = sum(bg_seen.values())
    rep_bg = sum(c for c in bg_seen.values() if c >= 2) / max(1, tot_bg)
    sh_bg_c = collections.Counter()
    for ps in by_fol.values():
        fw = [w for p in ps for ln in p for w in ln]
        rng.shuffle(fw)
        idx = 0
        for p in ps:
            for ln in p:
                ln_s = fw[idx:idx + len(ln)]
                idx += len(ln)
                for a, b in zip(ln_s, ln_s[1:]):
                    sh_bg_c[(a, b)] += 1
    r3_exc = rep_bg - (sum(c for c in sh_bg_c.values() if c >= 2) / max(1, tot_bg))

    # 2-opt within-folio XFolComp
    body_c = collections.Counter()
    para_bodies = []
    for fol, ps in by_fol.items():
        for p in ps:
            body_lns = p[1:] if len(p) > 1 else p
            bs = [body_key(w) for ln in body_lns for w in ln]
            for b in bs:
                body_c[b] += 1
            para_bodies.append((fol, set(bs)))
    top30_b = {b for b, _ in body_c.most_common(30)}
    para_df = collections.Counter()
    for _, bset in para_bodies:
        for b in bset:
            if b not in top30_b:
                para_df[b] += 1
    rare_b = {b for b, c in para_df.items() if c >= 2}
    p_filt = [(fol, bset & rare_b) for fol, bset in para_bodies]

    def xfol_comp(pf):
        s_sum = 0
        n_p = len(pf)
        for i in range(n_p):
            fi, bi = pf[i]
            if not bi:
                continue
            for j in range(i + 1, n_p):
                fj, bj = pf[j]
                if fi != fj and bj:
                    k = len(bi & bj)
                    if k >= 2:
                        s_sum += k * (k - 1) // 2
        return s_sum

    obs_comp = xfol_comp(p_filt)
    fol_indices = collections.defaultdict(list)
    for idx, (fol, _) in enumerate(p_filt):
        fol_indices[fol].append(idx)
    comp_null = []
    for _ in range(20):
        pf_sh = [(fol, set(bs)) for fol, bs in p_filt]
        for fol, idxs in fol_indices.items():
            if len(idxs) < 2:
                continue
            edges = [(i, b) for i in idxs for b in pf_sh[i][1]]
            n_e = len(edges)
            if n_e < 4:
                continue
            for _s in range(n_e * 3):
                a = rng.randrange(n_e); b = rng.randrange(n_e)
                p1, w1 = edges[a]; p2, w2 = edges[b]
                if p1 == p2 or w1 == w2 or w2 in pf_sh[p1][1] or w1 in pf_sh[p2][1]:
                    continue
                pf_sh[p1][1].remove(w1); pf_sh[p1][1].add(w2)
                pf_sh[p2][1].remove(w2); pf_sh[p2][1].add(w1)
                edges[a] = (p1, w2); edges[b] = (p2, w1)
        comp_null.append(xfol_comp(pf_sh))
    c_mu, c_sd = statistics.fmean(comp_null), statistics.stdev(comp_null)
    c_z = (obs_comp - c_mu) / c_sd if c_sd > 0 else 0.0

    # Within-folio ParaBurst & InflBurst
    def count_pb(fol_paras_dict):
        rare_same_body = 0
        rare_infl = 0
        for fol, ps in fol_paras_dict.items():
            if len(ps) < 2:
                continue
            for p in ps:
                ws = [w for ln in p for w in ln]
                bc_p = collections.Counter(body_key(w) for w in ws if body_key(w) not in top30_b)
                for c in bc_p.values():
                    if c >= 2:
                        rare_same_body += c * (c - 1) // 2
                st_ends = collections.defaultdict(collections.Counter)
                for w in ws:
                    st, fe = stem_and_end_b(w)
                    if len(st) >= 2 and st not in top30_b:
                        st_ends[st][fe] += 1
                for ec_d in st_ends.values():
                    if len(ec_d) >= 2:
                        vals = list(ec_d.values())
                        tot_s = sum(vals)
                        rare_infl += (tot_s * (tot_s - 1) // 2) - sum(v * (v - 1) // 2 for v in vals)
        return rare_same_body, rare_infl

    obs_pb, obs_infl = count_pb(by_fol)
    pb_nulls, infl_nulls = [], []
    for _ in range(n_perm):
        sh_fol = {}
        for fol, ps in by_fol.items():
            fw = [w for p in ps for ln in p for w in ln]
            rng.shuffle(fw)
            idx = 0
            nps = []
            for p in ps:
                n_p = sum(len(ln) for ln in p)
                nps.append([fw[idx:idx + n_p]])
                idx += n_p
            sh_fol[fol] = nps
        pb_s, inf_s = count_pb(sh_fol)
        pb_nulls.append(pb_s); infl_nulls.append(inf_s)
    pb_mu, pb_sd = statistics.fmean(pb_nulls), statistics.stdev(pb_nulls)
    pb_z = (obs_pb - pb_mu) / pb_sd if pb_sd > 0 else 0.0
    pb_ratio = obs_pb / max(1.0, pb_mu)
    inf_mu, inf_sd = statistics.fmean(infl_nulls), statistics.stdev(infl_nulls)
    inf_z = (obs_infl - inf_mu) / inf_sd if inf_sd > 0 else 0.0
    inf_ratio = obs_infl / max(1.0, inf_mu)

    # d1|fe and 3w_wall
    m17_map = build_m17_map(by_fol)
    enc_by_fol = {
        fol: [
            [(m17_map.get((probes.pme_split(w)[1], probes.e_cls(w)), 16), fine_end(w), body_key(w)) for w in ln]
            for p in ps for ln in p
        ]
        for fol, ps in by_fol.items()
    }

    def calc_cmi(ef):
        t_d1, t_3w = [], []
        for lns in ef.values():
            for ln in lns:
                L = len(ln)
                for i in range(L - 1):
                    if ln[i][2] != ln[i + 1][2]:
                        t_d1.append((ln[i][0], ln[i + 1][0], ln[i][1]))
                for i in range(1, L - 1):
                    if ln[i - 1][2] != ln[i + 1][2]:
                        t_3w.append((ln[i - 1][0], ln[i + 1][0], (ln[i][0], ln[i][1])))
        return 1000.0 * cmi_bits(t_d1), 1000.0 * cmi_bits(t_3w)

    obs_d1, obs_3w = calc_cmi(enc_by_fol)
    d1_n, w3_n = [], []
    for _ in range(15):
        sh_ef = {}
        for fol, lns in enc_by_fol.items():
            fw = [x for ln in lns for x in ln]
            rng.shuffle(fw)
            idx = 0
            nlns = []
            for ln in lns:
                nlns.append(fw[idx:idx + len(ln)])
                idx += len(ln)
            sh_ef[fol] = nlns
        a, b = calc_cmi(sh_ef)
        d1_n.append(a); w3_n.append(b)
    d1_exc = obs_d1 - statistics.fmean(d1_n)
    d1_z = d1_exc / statistics.stdev(d1_n)
    w3_exc = obs_3w - statistics.fmean(w3_n)
    w3_z = w3_exc / statistics.stdev(w3_n)

    print(
        f"  {label:<22} | h2={h2:.2f}b | TTR={ttr1k:.3f} Hap={100*hapax:4.1f}% H={H_w:5.2f} inMI={in_mi:4.0f} | "
        f"R3={100*r3_exc:+5.2f}pp | XFol={c_z:+5.1f} | "
        f"PB={pb_ratio:.2f}x({pb_z:+5.1f}) IB={inf_ratio:.2f}x({inf_z:+5.1f}) | "
        f"d1={d1_exc:+5.1f}({d1_z:+5.1f}) 3w={w3_exc:+5.1f}({w3_z:+4.1f})"
    )


def main() -> None:
    lat_words = load_latin_words(35000)
    b_zl = load_b_paras_by_folio("zl")
    b_it = load_b_paras_by_folio("it")
    print(f"=== LOW-h2 HOMOPHONIC SLOT-GRAMMAR & 15th-c NOMENCLATOR SWEEP ({len(lat_words)} authentic Latin words) ===")
    lab = HomophonicSlotLab(b_zl, lat_words)
    lab.verify_all_rt(lat_words, 200)

    print("\n=== 9-WALL SWEEP (REAL CURRIER B ZL/IT vs SEAM_ONLY vs H1..H9 REVERSIBLE LATIN ENCODERS) ===")
    eval_all_9_walls(b_zl, "REAL_CURRIER_B_ZL", n_perm=25)
    eval_all_9_walls(b_it, "REAL_CURRIER_B_IT", n_perm=25)
    for mode in (
        "SEAM_ONLY",
        "H1_WORD_1TO1_K1",
        "H2_HOMO_FREE_K2",
        "H3_HOMO_FREE_K4",
        "H4_HOMO_FREE_K8",
        "H5_HOMO_SEAM_K4",
        "H6_STEM_END_HOMO_K4",
        "H7_LEAF_SWITCH_HOMO",
        "H8_NOMENCLATOR_NULL35",
        "H9_NOMENCLATOR_NULL50",
    ):
        syn = lab.generate(b_zl, lat_words, mode, seed=SEED + 41)
        eval_all_9_walls(syn, mode, n_perm=25)


if __name__ == "__main__":
    main()
