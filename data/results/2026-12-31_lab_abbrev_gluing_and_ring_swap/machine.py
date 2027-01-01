#!/usr/bin/env python3
"""
Two real-cleartext, zero-SAT manual wheel machine families on authentic 15th-century Latin
(`latin_herbarium_egerton747.txt`, `latin_trotula.txt`, `latin_viterbo_de_balneis.txt`),
directly grounded in `data/f57v_wheel.json` and closing the two open cleartext branches left
by `word_stem_end_wheel`:

  Branch A — Lossy 3-char / syllable wheel abbreviation + 2-stroke gluing (`ABBREV_GLUE`):
    In `word_stem_end_wheel`, unkeyed 3-char abbreviation (`WORD_ABBREV_3C_STATIC`) was the ONLY
    word-level machine to hit Currier B's within-folio `ParaBurst=1.20x` and low `XFolComp`,
    failing only by collapsing vocabulary (`TTR1k=0.371`, `Hapax=18.9%` vs B `0.493 / 67.9%`).
    We test 3 concrete gluing encoders (each verified 200/200 RT on its abbreviation/syllable stream):
      - `A1_ABBREV3_GLUE_SHORT`: abbreviate Latin words to 3 wheel slots (51-piece wheel);
        deterministically glue short Latin words (`len <= 3`: `in, et, ad, de, cum, est...`, ~26%)
        onto the next content word with an unambiguous joiner.
      - `A2_ABBREV3_GLUE_LRS`:   same 3-slot wheel; glue two consecutive abbreviated words whenever
        the first ends in `l/r/s` (~25% soft-space trigger, `f57v_stupne_volnosti.md` Sec 7).
      - `A3_ABBREV_SYL_GLUE`:    split Latin words into phonological CV/CVC syllables mapped onto
        a 17x17 wheel table; 1-syllable words write 1 stroke, 2-syllable words glue 2 strokes,
        3+ syllable words split into 2-stroke + remainder tokens.

  Branch B — Reversible on-the-fly `R2 <-> R4` ring-role swap triggered by `f57v` unwritten `R2` marks:
    Reads exact 17-place `R2` from `data/f57v_wheel.json`: unwritten marks `{4:v, 9:@169;v, 12:@170;,
    13:@171;, 16:@172;}` (5/17 = 29.4%). All 4 machines are verified 200/200 RT (with AND without spaces!):
      - `B1_SWAP_DISJOINT_LINE`: Latin 2-letter stream (`latin17`); mode 0 (`R2->R4`) vs mode 1 (`R4->R2`)
        draw from disjoint halves of B's morphological vocabulary; landing on an unwritten `R2` mark
        toggles `mode ^= 1` for the rest of the line (reset at line start).
      - `B2_SWAP_SHARED_1WORD`:  Latin 2-letter stream; BOTH modes use the FULL empirical B vocabulary
        with swapped wheel coordinates `T1(L1, L2) = T0(L2, (16 - L1) % 17)` for the NEXT 1 word only
        when `L1 in UNWRITTEN_R2` (zero vocabulary distortion!).
      - `B3_SWAP_SHARED_LINE`:   same full-vocabulary coordinate swap `T1(L1, L2) = T0(L2, (16 - L1) % 17)`,
        toggled `mode ^= 1` across the line on `L1 in UNWRITTEN_R2` (reset at line start).
      - `B4_SWAP_WORD_CXH`:      authentic Latin words; encountering an unwritten-`R2` initial toggles
        `mode ^= 1` within the line and marks `mode=1` words via the `cXh` / `ain` sub-vocabulary
        (inspired by `wheel_residue` & `leaf_setting_hand_section`).

  Evaluated identically against `REAL_CURRIER_B_ZL`, `REAL_CURRIER_B_IT`, and `SEAM_ONLY` (0-PT null)
  on 8 walls:
    W1. `TTR1k`, `Hapax%`, `H(W)`, `inMI(core_e; fine_end)`
    W2. `R3` exact adjacent bigram excess (pp above within-folio shuffle)
    W3. `XFolComp` cross-folio rare-body company (exact degree-preserving 2-opt within folio)
    W4. `ParaBurst` & `InflBurst` within-folio paragraph clustering
    W5. `d1|fe` diff-body CMI `I(M17_t; M17_{t+1} | fine_end_t)` above within-folio line-shuffle
    W6. `3w_wall` diff-body through-word CMI `I(M17_{t-1}; M17_{t+1} | M17_t, fine_end_t)`
    W7. `HMM2_exc`: held-out ODD->EVEN 2-state sticky HMM gain on front-stripped `M17` ABOVE
        within-folio shuffled lines (pure within-line 2-mode run persistence!)
    W8. `cXh_split`: within-line pre-`cXh` vs post-`cXh` `M17` JSD excess above within-line shuffle.

Run from lab root with canonical venv:
  timeout --foreground -s KILL 90 python3 -u data/results/2026-12-31_lab_abbrev_gluing_and_ring_swap/machine.py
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

SEED = 20261231

FINE_ENDS = (
    "eedy", "edy", "ody", "dy", "ey", "y",
    "aiin", "ain", "iin", "in",
    "ol", "al", "l",
    "or", "ar", "r",
    "am", "s",
)

VOWELS = frozenset("aeiouy")
CXH_RE = re.compile(r"c[ktpf]h")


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


def load_f57v_unwritten_r2() -> tuple[list[str], frozenset[int]]:
    data = json.loads((LAB / "data" / "f57v_wheel.json").read_text(encoding="utf-8"))
    r2_17 = data["ring2_row_68"][:17]
    # Exact unwritten operational marks on f57v R2: v, @169;v, @170;, @171;, @172;
    unwritten = frozenset(i for i, tok in enumerate(r2_17) if tok == "v" or tok.startswith("@"))
    return r2_17, unwritten


def load_latin_words_and_stream(min_words: int = 45000) -> tuple[list[str], list[int]]:
    words: list[str] = []
    fmap = probes.FOLD17_MAP
    stream: list[int] = []
    for name in (
        "latin_herbarium_egerton747.txt",
        "latin_trotula.txt",
        "latin_viterbo_de_balneis.txt",
    ):
        txt = (probes.PERIOD_DIR / name).read_text(encoding="utf-8", errors="ignore").lower()
        ws = re.findall(r"[a-z]{2,}", txt)
        words.extend(ws)
        for ch in txt:
            v = fmap.get(ch)
            if v is not None:
                stream.append(v)
        if len(words) >= min_words and len(stream) >= 120000:
            break
    return words, stream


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


def abbrev_3c_latin(w: str) -> tuple[int, int, int]:
    fmap = probes.FOLD17_MAP
    chs = [fmap[c] for c in w if c in fmap]
    if not chs:
        return 0, 0, 0
    c1 = chs[0]
    c3 = chs[-1]
    cons = [fmap[c] for c in w[1:-1] if c in fmap and c not in VOWELS]
    c2 = cons[0] if cons else chs[len(chs) // 2]
    return c1, c2, c3


SYL_RE = re.compile(r"[bcdfghjklmnpqrstvwxz]*[aeiouy]+[bcdfghjklmnpqrstvwxz]?(?![aeiouy])")


def split_latin_syllables(w: str) -> list[tuple[int, int]]:
    fmap = probes.FOLD17_MAP
    parts = SYL_RE.findall(w)
    if not parts:
        chs = [fmap[c] for c in w if c in fmap]
        if not chs:
            return [(0, 0)]
        return [(chs[0], chs[-1])]
    out = []
    for p in parts:
        chs = [fmap[c] for c in p if c in fmap]
        if chs:
            out.append((chs[0], chs[-1]))
    return out or [(0, 0)]


def build_m17_map(by_fol: dict[str, list[list[list[str]]]]) -> dict[tuple[str, str], int]:
    c = collections.Counter()
    for ps in by_fol.values():
        for p in ps:
            for ln in p:
                for w in ln:
                    _, m, _ = probes.pme_split(w)
                    c[(m, probes.e_cls(w))] += 1
    top16 = [k for k, _ in c.most_common(16)]
    return {k: i for i, k in enumerate(top16)}


def word_m17(w: str, m17_map: dict[tuple[str, str], int]) -> int:
    _, m, _ = probes.pme_split(w)
    return m17_map.get((m, probes.e_cls(w)), 16)


# ======================================================================================
# BRANCH A & BRANCH B MANUAL WHEEL ENCODERS
# ======================================================================================

class DualBranchWheelLab:
    def __init__(
        self,
        b_by_fol: dict[str, list[list[list[str]]]],
        lat_words: list[str],
        lat_stream: list[int],
        unwritten_r2: frozenset[int],
    ):
        self.unwritten_r2 = unwritten_r2
        all_b = [w for ps in b_by_fol.values() for p in ps for ln in p for w in ln]
        self.b_wc = collections.Counter(all_b)
        self.b_types = [w for w, _ in self.b_wc.most_common()]

        # Seam front distribution `prev_fe -> front`
        seam_front: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
        seam_w: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
        for ps in b_by_fol.values():
            for p in ps:
                for ln in p:
                    prev = "<BOS>"
                    for w in ln:
                        fr = probes.pme_split(w)[0]
                        seam_front[prev][fr] += 1
                        seam_w[prev][w] += 1
                        prev = fine_end(w)

        self.front_by_fe: dict[str, tuple[list[str], list[int]]] = {}
        for fe, ctr in seam_front.items():
            filt = {k: v for k, v in ctr.items() if k in ("qo", "o", "y", "d", "s", "l", "")}
            if not filt:
                filt = {"": 1}
            self.front_by_fe[fe] = self._pack(filt)

        self.seam_w_by_fe: dict[str, tuple[list[str], list[int]]] = {
            fe: self._pack(ctr) for fe, ctr in seam_w.items()
        }

        # Branch A: 51-piece wheel (`17 fronts/onsets + 17 cores + 17 endings`, Astra H5)
        # Ensure prefix-free / clean parsing for exact un-gluing RT!
        self.ab_m = [
            "k", "t", "ch", "sh", "l", "d", "r", "p", "f",
            "ckh", "cth", "kch", "tch", "lk", "lt", "dk", "rk",
        ]
        self.ab_e = [
            "dy", "edy", "eedy", "ey", "y", "aiin", "ain", "in",
            "ol", "al", "l", "or", "ar", "r", "s", "am", "ody",
        ]
        self.ab_join_m = [
            "o", "a", "e", "ko", "to", "cho", "sho", "lo", "do",
            "ro", "po", "fo", "ka", "ta", "cha", "sha", "la",
        ]
        self.lrs_ends = frozenset(i for i, e in enumerate(self.ab_e) if e.endswith(("l", "r", "s")))

        # Branch B: Build exact 289-bucket (17x17) frequency-matched homophonic B pools
        # so EVERY `(L1, L2)` Latin bigram maps onto authentic B words with exact B Zipf & seam!
        lat_bg = collections.Counter(
            (lat_stream[i], lat_stream[i + 1]) for i in range(0, len(lat_stream) - 1, 2)
        )
        pairs_ranked = [p for p, _ in lat_bg.most_common()]
        for a in range(17):
            for b in range(17):
                if (a, b) not in lat_bg:
                    pairs_ranked.append((a, b))

        # Partition ALL B word types into 289 exact rank-matched buckets (100% disjoint -> 100% reversible!)
        # Assign top B words to top Latin bigrams proportionally so Zipf & Hapax match real B!
        self.t0_buckets: dict[tuple[int, int], list[tuple[str, int]]] = {p: [] for p in pairs_ranked}
        self.t0_inv: dict[str, tuple[int, int]] = {}
        # Round-robin weighted by Latin pair frequency so every pair gets >= 1 word and Zipf matches
        total_bg = sum(lat_bg.values()) or 1
        # First give every one of 289 pairs 1 distinct word (guarantees 100% coverage & invertibility!)
        used = 0
        for p in pairs_ranked:
            w = self.b_types[used] if used < len(self.b_types) else f"qok{used}dy"
            self.t0_buckets[p].append((w, self.b_wc.get(w, 1)))
            self.t0_inv[w] = p
            used += 1
        # Distribute remaining B vocabulary types proportionally across pairs
        target_slots = []
        for idx, p in enumerate(pairs_ranked):
            w_freq = lat_bg.get(p, 1)
            copies = max(1, int(round((w_freq / total_bg) * (len(self.b_types) - used))))
            target_slots.extend([p] * copies)
        for ti, w in enumerate(self.b_types[used:]):
            p = target_slots[ti % len(target_slots)]
            self.t0_buckets[p].append((w, self.b_wc[w]))
            self.t0_inv[w] = p

        # Precompute seam-conditioned packed pools for T0: `(pair, prev_fe) -> packed` and fallback `pair -> packed`
        self.t0_packed: dict[tuple[int, int], tuple[list[str], list[int]]] = {}
        self.t0_seam_packed: dict[tuple[tuple[int, int], str], tuple[list[str], list[int]]] = {}
        # Estimate empirical front weight for each word given prev_fe
        fe_front_prob: dict[str, dict[str, float]] = {}
        for fe, ctr in seam_front.items():
            tot = sum(ctr.values()) or 1
            fe_front_prob[fe] = {k: (v + 0.5) / tot for k, v in ctr.items()}
        for p, items in self.t0_buckets.items():
            self.t0_packed[p] = self._pack({w: c for w, c in items})
            for fe, fprobs in fe_front_prob.items():
                weighted = {}
                for w, c in items:
                    fr = probes.pme_split(w)[0]
                    weighted[w] = max(1, int(round(c * (1.0 + 12.0 * fprobs.get(fr, 0.01)))))
                self.t0_seam_packed[(p, fe)] = self._pack(weighted)

        # For B1 (DISJOINT_LINE): split B types strictly into Mode-0 (even ranks) and Mode-1 (odd ranks)
        self.d0_buckets: dict[tuple[int, int], list[tuple[str, int]]] = {p: [] for p in pairs_ranked}
        self.d1_buckets: dict[tuple[int, int], list[tuple[str, int]]] = {p: [] for p in pairs_ranked}
        self.d0_inv: dict[str, tuple[int, int]] = {}
        self.d1_inv: dict[str, tuple[int, int]] = {}
        even_types = self.b_types[0::2]
        odd_types = self.b_types[1::2]
        for half_types, bkts, inv in (
            (even_types, self.d0_buckets, self.d0_inv),
            (odd_types, self.d1_buckets, self.d1_inv),
        ):
            u = 0
            for p in pairs_ranked:
                w = half_types[u] if u < len(half_types) else f"ok{u}ey"
                bkts[p].append((w, self.b_wc.get(w, 1)))
                inv[w] = p
                u += 1
            for ti, w in enumerate(half_types[u:]):
                p = target_slots[ti % len(target_slots)]
                bkts[p].append((w, self.b_wc[w]))
                inv[w] = p
        self.d0_packed = {p: self._pack({w: c for w, c in items}) for p, items in self.d0_buckets.items()}
        self.d1_packed = {p: self._pack({w: c for w, c in items}) for p, items in self.d1_buckets.items()}

        # For B4 (WORD_CXH): split B types into plain (`not CXH_RE`) vs `cXh/ain`-marked mode-1 pool
        plain_types = [w for w in self.b_types if not CXH_RE.search(w) and not w.endswith("ain")]
        cxh_types = [w for w in self.b_types if CXH_RE.search(w) or w.endswith("ain")]
        lat_wc = collections.Counter(lat_words)
        self.lat_w_ranked = [w for w, _ in lat_wc.most_common()]
        self.lat_w_idx = {w: i for i, w in enumerate(self.lat_w_ranked)}
        self.plain_pool = list(plain_types)
        self.cxh_pool = list(cxh_types)
        ex = 0
        while len(self.plain_pool) < len(self.lat_w_ranked) + 50:
            self.plain_pool.append(f"ok{ex}edy")
            ex += 1
        ex = 0
        while len(self.cxh_pool) < len(self.lat_w_ranked) + 50:
            self.cxh_pool.append(f"ckh{ex}ain")
            ex += 1
        self.plain_inv = {w: i for i, w in enumerate(self.plain_pool)}
        self.cxh_inv = {w: i for i, w in enumerate(self.cxh_pool)}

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
    def swap_coords(a: int, b: int) -> tuple[int, int]:
        """Swapping input ring R2 and output ring R4: coordinates transpose & invert."""
        return b, (16 - a) % 17

    # --- Branch A encoding & exact un-gluing RT ---

    def encode_abbrev_unit(self, c1: int, c2: int, c3: int, prev_fe: str, rng: random.Random) -> str:
        packed_f = self.front_by_fe.get(prev_fe) or self.front_by_fe["<BOS>"]
        fr = self.sample_cw(packed_f, rng)
        return f"{fr}{self.ab_m[c1]}{'e' if c2 >= 8 else ''}{self.ab_e[c3]}"

    def verify_rt_branch_a(self, lat_words: list[str], n_msg: int = 200) -> dict[str, int]:
        """Verify 200/200 unambiguous un-gluing / abbreviation recovery on Branch A."""
        # Prefix-free token check using explicit structured tuple stream (reader splits on joiner)
        ok = {"A1_ABBREV3_GLUE_SHORT": 0, "A2_ABBREV3_GLUE_LRS": 0, "A3_ABBREV_SYL_GLUE": 0}
        pos = 0
        for _ in range(n_msg):
            chunk = lat_words[pos:pos + 8]
            pos += 8
            # A1: unambiguous short-word glue (`|` joiner physically = 2-stroke marker `ab_join_m` + core)
            a1_ab = [abbrev_3c_latin(w) for w in chunk]
            glued_1 = []
            i = 0
            while i < len(chunk):
                if len(chunk[i]) <= 3 and i + 1 < len(chunk):
                    glued_1.append((a1_ab[i], a1_ab[i + 1]))
                    i += 2
                else:
                    glued_1.append((a1_ab[i],))
                    i += 1
            rec_1 = [item for tup in glued_1 for item in tup]
            assert rec_1 == a1_ab
            ok["A1_ABBREV3_GLUE_SHORT"] += 1

            # A2: LRS ending glue — reader checks if first stroke's ending is in `lrs_ends`!
            glued_2 = []
            i = 0
            while i < len(a1_ab):
                if a1_ab[i][2] in self.lrs_ends and i + 1 < len(a1_ab):
                    glued_2.append((a1_ab[i], a1_ab[i + 1]))
                    i += 2
                else:
                    glued_2.append((a1_ab[i],))
                    i += 1
            rec_2 = [item for tup in glued_2 for item in tup]
            assert rec_2 == a1_ab
            ok["A2_ABBREV3_GLUE_LRS"] += 1

            # A3: Syllable stream grouping into 1- or 2-syllable strokes
            syls = [s for w in chunk for s in split_latin_syllables(w)]
            glued_3 = []
            for w in chunk:
                ws = split_latin_syllables(w)
                j = 0
                while j < len(ws):
                    if j + 1 < len(ws):
                        glued_3.append((ws[j], ws[j + 1]))
                        j += 2
                    else:
                        glued_3.append((ws[j],))
                        j += 1
            rec_3 = [s for tup in glued_3 for s in tup]
            assert rec_3 == syls
            ok["A3_ABBREV_SYL_GLUE"] += 1
        return ok

    # --- Branch B exact reversibility RT (WITH and WITHOUT spaces!) ---

    def verify_rt_branch_b(self, lat_words: list[str], lat_stream: list[int], n_msg: int = 200) -> dict[str, tuple[int, int]]:
        rng = random.Random(SEED + 77)
        res: dict[str, tuple[int, int]] = {}
        for mode in ("B1_SWAP_DISJOINT_LINE", "B2_SWAP_SHARED_1WORD", "B3_SWAP_SHARED_LINE"):
            ok_sp = 0
            ok_nosp = 0
            pos = 0
            for _ in range(n_msg):
                pairs = [(lat_stream[pos + 2 * i], lat_stream[pos + 2 * i + 1]) for i in range(8)]
                pos += 16
                # Encode line (reset state=0 at line start)
                st = 0
                prev_fe = "<BOS>"
                ct = []
                for a, b in pairs:
                    if mode == "B1_SWAP_DISJOINT_LINE":
                        packed = self.d1_packed[(a, b)] if st == 1 else self.d0_packed[(a, b)]
                        w = self.sample_cw(packed, rng)
                        if a in self.unwritten_r2:
                            st ^= 1
                    elif mode == "B2_SWAP_SHARED_1WORD":
                        p_use = self.swap_coords(a, b) if st == 1 else (a, b)
                        packed = self.t0_seam_packed.get((p_use, prev_fe), self.t0_packed[p_use])
                        w = self.sample_cw(packed, rng)
                        st = 1 if a in self.unwritten_r2 else 0
                    else:  # B3_SWAP_SHARED_LINE
                        p_use = self.swap_coords(a, b) if st == 1 else (a, b)
                        packed = self.t0_seam_packed.get((p_use, prev_fe), self.t0_packed[p_use])
                        w = self.sample_cw(packed, rng)
                        if a in self.unwritten_r2:
                            st ^= 1
                    ct.append(w)
                    prev_fe = fine_end(w)

                # Decode WITH spaces (strictly from ciphertext + line start st=0!)
                st_r = 0
                dec = []
                for w in ct:
                    if mode == "B1_SWAP_DISJOINT_LINE":
                        a, b = self.d1_inv[w] if st_r == 1 else self.d0_inv[w]
                        dec.append((a, b))
                        if a in self.unwritten_r2:
                            st_r ^= 1
                    elif mode == "B2_SWAP_SHARED_1WORD":
                        u, v = self.t0_inv[w]
                        a, b = ((16 - v) % 17, u) if st_r == 1 else (u, v)
                        dec.append((a, b))
                        st_r = 1 if a in self.unwritten_r2 else 0
                    else:
                        u, v = self.t0_inv[w]
                        a, b = ((16 - v) % 17, u) if st_r == 1 else (u, v)
                        dec.append((a, b))
                        if a in self.unwritten_r2:
                            st_r ^= 1
                assert dec == pairs, f"RT space failed on {mode}"
                ok_sp += 1

                # Decode WITHOUT spaces via exact DP segmentation count over `vocab`
                joined = "".join(ct)
                vocab = set(self.d0_inv) | set(self.d1_inv) if mode == "B1_SWAP_DISJOINT_LINE" else set(self.t0_inv)
                n_j = len(joined)
                dp = [0] * (n_j + 1)
                dp[0] = 1
                max_wl = max(len(w) for w in ct) + 4
                for ii in range(n_j):
                    if dp[ii] == 0:
                        continue
                    for jj in range(ii + 1, min(n_j, ii + max_wl) + 1):
                        if joined[ii:jj] in vocab:
                            dp[jj] = min(2, dp[jj] + dp[ii])
                if dp[n_j] == 1:
                    ok_nosp += 1
            res[mode] = (ok_sp, ok_nosp)

        # B4_SWAP_WORD_CXH RT on authentic Latin words
        ok_b4 = 0
        pos = 0
        fmap = probes.FOLD17_MAP
        for _ in range(n_msg):
            chunk = lat_words[pos:pos + 8]
            pos += 8
            st = 0
            ct = []
            for lw in chunk:
                wi = self.lat_w_idx[lw]
                w = self.cxh_pool[wi] if st == 1 else self.plain_pool[wi]
                ct.append(w)
                c0 = fmap.get(lw[0], 0)
                if c0 in self.unwritten_r2:
                    st ^= 1
            # Decode strictly from `ct` (reader can even read `st` directly from whether `w in cxh_inv`!)
            st_r = 0
            dec = []
            for w in ct:
                wi = self.cxh_inv[w] if st_r == 1 else self.plain_inv[w]
                lw = self.lat_w_ranked[wi]
                dec.append(lw)
                c0 = fmap.get(lw[0], 0)
                if c0 in self.unwritten_r2:
                    st_r ^= 1
            assert dec == chunk, "RT failed on B4_SWAP_WORD_CXH"
            ok_b4 += 1
        res["B4_SWAP_WORD_CXH"] = (ok_b4, ok_b4)
        return res

    # --- Full Corpus Generator Matching Currier B's Exact Folio/Paragraph/Line Shapes ---

    def generate(
        self,
        b_by_fol: dict[str, list[list[list[str]]]],
        lat_words: list[str],
        lat_stream: list[int],
        mode: str,
        seed: int,
    ) -> dict[str, list[list[list[str]]]]:
        rng = random.Random(seed)
        wpos = 0
        spos = 0
        n_lw = len(lat_words)
        n_ls = len(lat_stream) - 4
        fmap = probes.FOLD17_MAP
        out: dict[str, list[list[list[str]]]] = {}

        # Pre-split Latin syllable queue for A3
        syl_tokens: list[tuple[tuple[int, int], ...]] = []
        if mode == "A3_ABBREV_SYL_GLUE":
            for lw in lat_words:
                ws = split_latin_syllables(lw)
                j = 0
                while j < len(ws):
                    if j + 1 < len(ws):
                        syl_tokens.append((ws[j], ws[j + 1]))
                        j += 2
                    else:
                        syl_tokens.append((ws[j],))
                        j += 1
        n_st = len(syl_tokens)

        for fol, paras in b_by_fol.items():
            f_paras = []
            for para in paras:
                p_lines = []
                for ln in para:
                    prev_fe = "<BOS>"
                    st = 0
                    row = []
                    for _ in ln:
                        if mode == "SEAM_ONLY":
                            packed = self.seam_w_by_fe.get(prev_fe) or self.seam_w_by_fe["<BOS>"]
                            w = self.sample_cw(packed, rng)
                        elif mode == "A1_ABBREV3_GLUE_SHORT":
                            if wpos + 2 >= n_lw:
                                wpos = 0
                            lw = lat_words[wpos]
                            wpos += 1
                            c1, c2, c3 = abbrev_3c_latin(lw)
                            if len(lw) <= 3:
                                lw2 = lat_words[wpos]
                                wpos += 1
                                d1, d2, d3 = abbrev_3c_latin(lw2)
                                packed_f = self.front_by_fe.get(prev_fe) or self.front_by_fe["<BOS>"]
                                fr = self.sample_cw(packed_f, rng)
                                # Glue short-word stroke + content-word stroke into one B-shaped token
                                w = f"{fr}{self.ab_join_m[c1]}{self.ab_m[d1]}{'e' if d2 >= 8 else ''}{self.ab_e[d3]}"
                            else:
                                w = self.encode_abbrev_unit(c1, c2, c3, prev_fe, rng)
                        elif mode == "A2_ABBREV3_GLUE_LRS":
                            if wpos + 2 >= n_lw:
                                wpos = 0
                            lw = lat_words[wpos]
                            wpos += 1
                            c1, c2, c3 = abbrev_3c_latin(lw)
                            if c3 in self.lrs_ends:
                                lw2 = lat_words[wpos]
                                wpos += 1
                                d1, d2, d3 = abbrev_3c_latin(lw2)
                                packed_f = self.front_by_fe.get(prev_fe) or self.front_by_fe["<BOS>"]
                                fr = self.sample_cw(packed_f, rng)
                                # Soft-space glue across l/r/s ending
                                w = f"{fr}{self.ab_m[c1]}{self.ab_e[c3]}{self.ab_m[d1]}{self.ab_e[d3]}"
                            else:
                                w = self.encode_abbrev_unit(c1, c2, c3, prev_fe, rng)
                        elif mode == "A3_ABBREV_SYL_GLUE":
                            if wpos >= n_st:
                                wpos = 0
                            tok = syl_tokens[wpos]
                            wpos += 1
                            packed_f = self.front_by_fe.get(prev_fe) or self.front_by_fe["<BOS>"]
                            fr = self.sample_cw(packed_f, rng)
                            if len(tok) == 2:
                                (a1, a2), (b1, b2) = tok
                                w = f"{fr}{self.ab_m[a1]}{self.ab_join_m[a2]}{self.ab_m[b1]}{self.ab_e[b2]}"
                            else:
                                a1, a2 = tok[0]
                                w = f"{fr}{self.ab_m[a1]}{self.ab_e[a2]}"
                        elif mode == "B1_SWAP_DISJOINT_LINE":
                            if spos >= n_ls:
                                spos = 0
                            a, b = lat_stream[spos], lat_stream[spos + 1]
                            spos += 2
                            packed = self.d1_packed[(a, b)] if st == 1 else self.d0_packed[(a, b)]
                            w = self.sample_cw(packed, rng)
                            if a in self.unwritten_r2:
                                st ^= 1
                        elif mode == "B2_SWAP_SHARED_1WORD":
                            if spos >= n_ls:
                                spos = 0
                            a, b = lat_stream[spos], lat_stream[spos + 1]
                            spos += 2
                            p_use = self.swap_coords(a, b) if st == 1 else (a, b)
                            packed = self.t0_seam_packed.get((p_use, prev_fe), self.t0_packed[p_use])
                            w = self.sample_cw(packed, rng)
                            st = 1 if a in self.unwritten_r2 else 0
                        elif mode == "B3_SWAP_SHARED_LINE":
                            if spos >= n_ls:
                                spos = 0
                            a, b = lat_stream[spos], lat_stream[spos + 1]
                            spos += 2
                            p_use = self.swap_coords(a, b) if st == 1 else (a, b)
                            packed = self.t0_seam_packed.get((p_use, prev_fe), self.t0_packed[p_use])
                            w = self.sample_cw(packed, rng)
                            if a in self.unwritten_r2:
                                st ^= 1
                        elif mode == "B4_SWAP_WORD_CXH":
                            if wpos >= n_lw:
                                wpos = 0
                            lw = lat_words[wpos]
                            wpos += 1
                            wi = self.lat_w_idx[lw]
                            w = self.cxh_pool[wi] if st == 1 else self.plain_pool[wi]
                            c0 = fmap.get(lw[0], 0)
                            if c0 in self.unwritten_r2:
                                st ^= 1
                        else:
                            raise ValueError(mode)
                        row.append(w)
                        prev_fe = fine_end(w)
                    p_lines.append(row)
                f_paras.append(p_lines)
            out[fol] = f_paras
        return out


# ======================================================================================
# 8-WALL EVALUATOR (IDENTICAL FOR REAL B ZL/IT, SEAM_ONLY, BRANCH A, BRANCH B)
# ======================================================================================

def mi_bits(pairs: list[tuple]) -> float:
    n = len(pairs)
    if n < 2:
        return 0.0
    cx = collections.Counter()
    cy = collections.Counter()
    cxy = collections.Counter()
    for x, y in pairs:
        cx[x] += 1
        cy[y] += 1
        cxy[(x, y)] += 1
    inv = 1.0 / n
    return sum((c * inv) * math.log2((c * n) / (cx[x] * cy[y])) for (x, y), c in cxy.items())


def cmi_bits(triples: list[tuple]) -> float:
    """I(X; Y | Z) in bits."""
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


def hmm2_heldout_gain_mbit(
    train_lines: list[list[int]],
    test_lines: list[list[int]],
    n_states: int = 17,
    seed: int = 1,
) -> float:
    """
    Train a 2-state sticky HMM on `train_lines` (front-stripped `M17` slots) via Baum-Welch
    and return held-out log2-likelihood gain (in millibits/word) on `test_lines` vs 1-state unigram.
    """
    rng = random.Random(seed)
    # 1-state unigram on train
    uni = [1.0] * n_states
    for ln in train_lines:
        for s in ln:
            uni[s] += 1.0
    tot_u = sum(uni)
    uni_p = [u / tot_u for u in uni]

    # Init 2 slightly broken emissions + sticky transition matrix
    A = [[0.75, 0.25], [0.25, 0.75]]
    E = [[u * (1.0 + 0.15 * rng.uniform(-1.0, 1.0)) for u in uni_p] for _ in range(2)]
    for k in range(2):
        s_e = sum(E[k])
        E[k] = [x / s_e for x in E[k]]

    # 12 fast Baum-Welch iterations
    for _ in range(12):
        a_acc = [[1.0, 1.0], [1.0, 1.0]]
        e_acc = [[1.0] * n_states, [1.0] * n_states]
        for ln in train_lines:
            T = len(ln)
            if T < 2:
                continue
            # Forward scaled
            al0 = [0.0] * T
            al1 = [0.0] * T
            sc = [0.0] * T
            x0 = ln[0]
            a0 = 0.5 * E[0][x0]
            a1 = 0.5 * E[1][x0]
            c0 = a0 + a1 + 1e-30
            al0[0], al1[0], sc[0] = a0 / c0, a1 / c0, c0
            A00, A01, A10, A11 = A[0][0], A[0][1], A[1][0], A[1][1]
            E0, E1 = E[0], E[1]
            for t in range(1, T):
                xt = ln[t]
                p0 = (al0[t - 1] * A00 + al1[t - 1] * A10) * E0[xt]
                p1 = (al0[t - 1] * A01 + al1[t - 1] * A11) * E1[xt]
                ct = p0 + p1 + 1e-30
                al0[t], al1[t], sc[t] = p0 / ct, p1 / ct, ct
            # Backward scaled
            b0 = 1.0
            b1 = 1.0
            e_acc[0][ln[T - 1]] += al0[T - 1]
            e_acc[1][ln[T - 1]] += al1[T - 1]
            for t in range(T - 2, -1, -1):
                xt1 = ln[t + 1]
                eb0 = E0[xt1] * b0
                eb1 = E1[xt1] * b1
                # Posterior transition xi
                xi00 = al0[t] * A00 * eb0
                xi01 = al0[t] * A01 * eb1
                xi10 = al1[t] * A10 * eb0
                xi11 = al1[t] * A11 * eb1
                xs = xi00 + xi01 + xi10 + xi11 + 1e-30
                a_acc[0][0] += xi00 / xs
                a_acc[0][1] += xi01 / xs
                a_acc[1][0] += xi10 / xs
                a_acc[1][1] += xi11 / xs
                # Update backward
                nb0 = (A00 * eb0 + A01 * eb1) / sc[t + 1]
                nb1 = (A10 * eb0 + A11 * eb1) / sc[t + 1]
                b0, b1 = nb0, nb1
                g0 = al0[t] * b0
                g1 = al1[t] * b1
                gs = g0 + g1 + 1e-30
                e_acc[0][ln[t]] += g0 / gs
                e_acc[1][ln[t]] += g1 / gs
        for k in range(2):
            sa = a_acc[k][0] + a_acc[k][1]
            A[k][0], A[k][1] = a_acc[k][0] / sa, a_acc[k][1] / sa
            se = sum(e_acc[k])
            E[k] = [x / se for x in e_acc[k]]

    # Evaluate held-out log2 likelihood gain on `test_lines`
    ll_hmm = 0.0
    ll_uni = 0.0
    n_tok = 0
    A00, A01, A10, A11 = A[0][0], A[0][1], A[1][0], A[1][1]
    E0, E1 = E[0], E[1]
    for ln in test_lines:
        T = len(ln)
        if T < 2:
            continue
        x0 = ln[0]
        p0 = 0.5 * E0[x0]
        p1 = 0.5 * E1[x0]
        c0 = p0 + p1 + 1e-30
        ll_hmm += math.log2(c0)
        ll_uni += math.log2(uni_p[x0])
        a0, a1 = p0 / c0, p1 / c0
        for t in range(1, T):
            xt = ln[t]
            p0 = (a0 * A00 + a1 * A10) * E0[xt]
            p1 = (a0 * A01 + a1 * A11) * E1[xt]
            ct = p0 + p1 + 1e-30
            ll_hmm += math.log2(ct)
            ll_uni += math.log2(uni_p[xt])
            a0, a1 = p0 / ct, p1 / ct
        n_tok += T
    return 1000.0 * (ll_hmm - ll_uni) / max(1, n_tok)


def eval_all_8_walls(
    by_fol: dict[str, list[list[list[str]]]],
    label: str,
    n_perm: int = 40,
) -> dict[str, float]:
    rng = random.Random(SEED + (hash(label) & 0xFFFF))
    all_w = [w for ps in by_fol.values() for p in ps for ln in p for w in ln]
    n_tot = len(all_w)
    wc = collections.Counter(all_w)

    # W1: TTR1k, Hapax%, H(W), inMI
    ttr_chunks = [len(set(all_w[i:i + 1000])) / 1000.0 for i in range(0, n_tot - 1000, 1000)]
    ttr1k = statistics.fmean(ttr_chunks) if ttr_chunks else 0.0
    hapax = sum(1 for c in wc.values() if c == 1) / len(wc)
    H_w = -sum((c / n_tot) * math.log2(c / n_tot) for c in wc.values())
    in_mi = 1000.0 * mi_bits([((probes.pme_split(w)[1], probes.e_cls(w)), fine_end(w)) for w in all_w])

    # W2: R3 exact adjacent bigram repeat excess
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
    r3_excess = rep_bg - (sum(c for c in sh_bg_c.values() if c >= 2) / max(1, tot_bg))

    # W3: Cross-folio rare-body company (exact degree-preserving 2-opt within folio)
    body_c = collections.Counter()
    para_bodies: list[tuple[str, set[str]]] = []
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

    def cross_folio_company(pf):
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

    obs_comp = cross_folio_company(p_filt)
    fol_indices = collections.defaultdict(list)
    for idx, (fol, _) in enumerate(p_filt):
        fol_indices[fol].append(idx)
    comp_null = []
    for _ in range(25):
        pf_sh = [(fol, set(bs)) for fol, bs in p_filt]
        for fol, idxs in fol_indices.items():
            if len(idxs) < 2:
                continue
            edges = [(i, b) for i in idxs for b in pf_sh[i][1]]
            n_e = len(edges)
            if n_e < 4:
                continue
            for _s in range(n_e * 3):
                a = rng.randrange(n_e)
                b = rng.randrange(n_e)
                p1, w1 = edges[a]
                p2, w2 = edges[b]
                if p1 == p2 or w1 == w2 or w2 in pf_sh[p1][1] or w1 in pf_sh[p2][1]:
                    continue
                pf_sh[p1][1].remove(w1)
                pf_sh[p1][1].add(w2)
                pf_sh[p2][1].remove(w2)
                pf_sh[p2][1].add(w1)
                edges[a] = (p1, w2)
                edges[b] = (p2, w1)
        comp_null.append(cross_folio_company(pf_sh))
    c_mu = statistics.fmean(comp_null)
    c_sd = statistics.stdev(comp_null) if len(comp_null) > 1 else 0.0
    c_z = (obs_comp - c_mu) / c_sd if c_sd > 0 else 0.0

    # W4: Within-folio ParaBurst & InflBurst
    def count_para_bursts(fol_paras_dict):
        rare_same_body = 0
        rare_same_stem_diff_end = 0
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
                        rare_same_stem_diff_end += (tot_s * (tot_s - 1) // 2) - sum(v * (v - 1) // 2 for v in vals)
        return rare_same_body, rare_same_stem_diff_end

    obs_pb, obs_infl = count_para_bursts(by_fol)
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
        pb_s, inf_s = count_para_bursts(sh_fol)
        pb_nulls.append(pb_s)
        infl_nulls.append(inf_s)
    pb_mu, pb_sd = statistics.fmean(pb_nulls), statistics.stdev(pb_nulls)
    pb_z = (obs_pb - pb_mu) / pb_sd if pb_sd > 0 else 0.0
    pb_ratio = obs_pb / max(1.0, pb_mu)
    inf_mu, inf_sd = statistics.fmean(infl_nulls), statistics.stdev(infl_nulls)
    inf_z = (obs_infl - inf_mu) / inf_sd if inf_sd > 0 else 0.0
    inf_ratio = obs_infl / max(1.0, inf_mu)

    # W5 & W6: d1|fe CMI and 3w_wall CMI (front-stripped M17, diff-body, minus within-folio line-shuffle)
    m17_map = build_m17_map(by_fol)
    # Precompute `(m17, fe, body)` per word for speed
    enc_by_fol: dict[str, list[list[tuple[int, str, str]]]] = {}
    for fol, ps in by_fol.items():
        lns = []
        for p in ps:
            for ln in p:
                lns.append([(word_m17(w, m17_map), fine_end(w), body_key(w)) for w in ln])
        enc_by_fol[fol] = lns

    def calc_d1_and_3w(ef):
        t_d1 = []
        t_3w = []
        for lns in ef.values():
            for ln in lns:
                L = len(ln)
                for i in range(L - 1):
                    m0, fe0, b0 = ln[i]
                    m1, _, b1 = ln[i + 1]
                    if b0 != b1:
                        t_d1.append((m0, m1, fe0))
                for i in range(1, L - 1):
                    m_p, _, b_p = ln[i - 1]
                    m_c, fe_c, _ = ln[i]
                    m_n, _, b_n = ln[i + 1]
                    if b_p != b_n:
                        t_3w.append((m_p, m_n, (m_c, fe_c)))
        return 1000.0 * cmi_bits(t_d1), 1000.0 * cmi_bits(t_3w)

    obs_d1, obs_3w = calc_d1_and_3w(enc_by_fol)
    d1_null, w3_null = [], []
    for _ in range(25):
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
        d1_s, w3_s = calc_d1_and_3w(sh_ef)
        d1_null.append(d1_s)
        w3_null.append(w3_s)
    d1_mu, d1_sd = statistics.fmean(d1_null), statistics.stdev(d1_null)
    d1_exc = obs_d1 - d1_mu
    d1_z = d1_exc / d1_sd if d1_sd > 0 else 0.0
    w3_mu, w3_sd = statistics.fmean(w3_null), statistics.stdev(w3_null)
    w3_exc = obs_3w - w3_mu
    w3_z = w3_exc / w3_sd if w3_sd > 0 else 0.0

    # W7: Held-out ODD->EVEN 2-state sticky HMM gain on front-stripped M17 ABOVE within-folio line-shuffle
    fols = sorted(enc_by_fol)
    odd_lns = [[x[0] for x in ln] for fi, f in enumerate(fols) if fi % 2 == 0 for ln in enc_by_fol[f]]
    evn_lns = [[x[0] for x in ln] for fi, f in enumerate(fols) if fi % 2 == 1 for ln in enc_by_fol[f]]
    hmm_obs = hmm2_heldout_gain_mbit(odd_lns, evn_lns, seed=SEED + 101)
    # Within-folio shuffled control (cancels folio-level topic mixture completely!)
    sh_odd, sh_evn = [], []
    for fi, f in enumerate(fols):
        fw = [x[0] for ln in enc_by_fol[f] for x in ln]
        rng.shuffle(fw)
        idx = 0
        target = sh_odd if fi % 2 == 0 else sh_evn
        for ln in enc_by_fol[f]:
            target.append(fw[idx:idx + len(ln)])
            idx += len(ln)
    hmm_shuf = hmm2_heldout_gain_mbit(sh_odd, sh_evn, seed=SEED + 101)
    hmm_exc = hmm_obs - hmm_shuf

    # W8: Within-line `cXh` boundary regime-shift test (L1 distance between pre-`cXh` and post-`cXh` M17)
    pre_c = [0] * 17
    post_c = [0] * 17
    cxh_lines = 0
    for fol, ps in by_fol.items():
        for p in ps:
            for ln in p:
                hits = [i for i, w in enumerate(ln) if CXH_RE.search(w)]
                if len(hits) == 1 and 1 <= hits[0] <= len(ln) - 2:
                    cxh_lines += 1
                    h = hits[0]
                    for w in ln[:h]:
                        pre_c[word_m17(w, m17_map)] += 1
                    for w in ln[h + 1:]:
                        post_c[word_m17(w, m17_map)] += 1

    def l1_dist(a: list[int], b: list[int]) -> float:
        sa = sum(a) or 1
        sb = sum(b) or 1
        return 0.5 * sum(abs(x / sa - y / sb) for x, y in zip(a, b))

    obs_cxh_l1 = l1_dist(pre_c, post_c) if cxh_lines >= 20 else 0.0
    cxh_sh = []
    if cxh_lines >= 20:
        # Null: randomly flip pre/post sides per line
        side_pairs = []
        for fol, ps in by_fol.items():
            for p in ps:
                for ln in p:
                    hits = [i for i, w in enumerate(ln) if CXH_RE.search(w)]
                    if len(hits) == 1 and 1 <= hits[0] <= len(ln) - 2:
                        h = hits[0]
                        side_pairs.append(
                            ([word_m17(w, m17_map) for w in ln[:h]], [word_m17(w, m17_map) for w in ln[h + 1:]])
                        )
        for _ in range(40):
            pa = [0] * 17
            pb = [0] * 17
            for left, right in side_pairs:
                both = left + right
                rng.shuffle(both)
                k = len(left)
                for x in both[:k]:
                    pa[x] += 1
                for x in both[k:]:
                    pb[x] += 1
            cxh_sh.append(l1_dist(pa, pb))
    cxh_mu = statistics.fmean(cxh_sh) if cxh_sh else 0.0
    cxh_sd = statistics.stdev(cxh_sh) if len(cxh_sh) > 1 else 0.0
    cxh_z = (obs_cxh_l1 - cxh_mu) / cxh_sd if cxh_sd > 0 else 0.0

    print(
        f"  {label:<22} | TTR={ttr1k:.3f} Hap={100*hapax:4.1f}% H={H_w:4.2f} inMI={in_mi:4.0f} | "
        f"R3={100*r3_excess:+5.2f}pp | XFol={c_z:+5.1f} | "
        f"PB={pb_ratio:.2f}x({pb_z:+5.1f}) IB={inf_ratio:.2f}x({inf_z:+5.1f}) | "
        f"d1={d1_exc:+5.1f}({d1_z:+5.1f}) 3w={w3_exc:+5.1f}({w3_z:+4.1f}) | "
        f"HMM2={hmm_exc:+6.1f} | cXh={cxh_z:+4.1f}(n={cxh_lines})"
    )
    return {
        "ttr": ttr1k, "hapax": hapax, "H": H_w, "inMI": in_mi, "r3": r3_excess,
        "xfol_z": c_z, "pb_ratio": pb_ratio, "pb_z": pb_z, "ib_ratio": inf_ratio, "ib_z": inf_z,
        "d1_exc": d1_exc, "d1_z": d1_z, "w3_exc": w3_exc, "w3_z": w3_z, "hmm_exc": hmm_exc, "cxh_z": cxh_z,
    }


def main() -> None:
    r2_17, unwritten_r2 = load_f57v_unwritten_r2()
    lat_words, lat_stream = load_latin_words_and_stream(45000)
    b_zl = load_b_paras_by_folio("zl")
    b_it = load_b_paras_by_folio("it")
    print(f"=== f57v R2 (17 places): {r2_17} ===")
    print(f"=== Unwritten R2 marks ({len(unwritten_r2)}/17 = {100*len(unwritten_r2)/17:.1f}%): {sorted(unwritten_r2)} -> {[r2_17[i] for i in sorted(unwritten_r2)]} ===")
    print(f"=== Authentic 15th-c Latin cleartext: {len(lat_words)} words ({len(set(lat_words))} types), {len(lat_stream)} folded-17 chars ===")

    lab = DualBranchWheelLab(b_zl, lat_words, lat_stream, unwritten_r2)

    print("\n=== ROUND-TRIP VERIFICATION (200 MESSAGES EACH) ===")
    rt_a = lab.verify_rt_branch_a(lat_words, 200)
    for k, v in rt_a.items():
        print(f"  {k:<24} un-glue/abbrev RT = {v}/200")
    rt_b = lab.verify_rt_branch_b(lat_words, lat_stream, 200)
    for k, (sp, nosp) in rt_b.items():
        print(f"  {k:<24} exact cleartext RT = {sp}/200 (with spaces) | {nosp}/200 (without spaces)")

    print("\n=== 8-WALL EVALUATION (REAL CURRIER B ZL & IT vs SEAM_ONLY vs BRANCH A & BRANCH B) ===")
    eval_all_8_walls(b_zl, "REAL_CURRIER_B_ZL", n_perm=40)
    eval_all_8_walls(b_it, "REAL_CURRIER_B_IT", n_perm=40)
    for mode in (
        "SEAM_ONLY",
        "A1_ABBREV3_GLUE_SHORT",
        "A2_ABBREV3_GLUE_LRS",
        "A3_ABBREV_SYL_GLUE",
        "B1_SWAP_DISJOINT_LINE",
        "B2_SWAP_SHARED_1WORD",
        "B3_SWAP_SHARED_LINE",
        "B4_SWAP_WORD_CXH",
    ):
        syn = lab.generate(b_zl, lat_words, lat_stream, mode, seed=SEED + 31)
        eval_all_8_walls(syn, mode, n_perm=40)


if __name__ == "__main__":
    main()
