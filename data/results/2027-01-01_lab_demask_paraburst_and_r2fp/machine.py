#!/usr/bin/env python3
"""
Two-part zero-SAT constructive & forensic study on authentic 15th-century Latin (`Egerton 747`,
`Trotula`, `De Balneis`) and Currier B (`ZL`, `IT`, clean `f66r`/`f85r1`):

Part 1: Morphological De-Masking of `ParaBurst` & Reversible State-Varied `P|M|E` Latin Encoders
  1.1 Forward 200/200 RT reversible encoders on real 15th-c Latin, evaluated on all 9 Currier B walls:
      - `P_SEAM_PARITY`: fixed Latin word -> fixed B body `M+E`, front `P` selected reversibly by
        `(prev_end, line_parity, hold_body_flip)`.
      - `PE_SEAM_PARITY`: fixed Latin word -> `(M_core, E_base)`, BOTH `P` and `E` (4-way cycle + e/ee)
        varied reversibly by `(prev_end, line_parity, word_idx)`.
      - `MORPHEME_PME_REV`: reversible Latin `(stem, ending)` -> B `(M, E)` + state-varied `P` & `e/ee`.
      - `STEM_SPLIT_REV`: reversible 1-Latin-word -> 1..2 Voynich words (frequent/short -> 1 `-y` word;
        longer content -> 2 words: non-`-y` continuation head + `-y` tail) with state-varied `P`.
      - `SYL_STREAM_PME_REV`: reversible Latin CV/CVC syllable stream into `P|M|E` slots (`-y` = word end,
        non-`-y` = mid-word continuation) with seam+parity `P`.
  1.2 Inverse 6-view morphological de-masking of `ParaBurst` and `XFolComp` on Currier B (`ZL` & `IT`,
      plus clean `f66r` & `f85r1`) vs calibrated 200/200 RT Latin plants and matched within-folio
      paragraph-shuffled nulls:
      - `V0_EXACT`, `V1_COLLAPSE_OQOY`, `V2_STRIP_P`, `V3_STRIP_E`, `V4_CORE_ONLY`, `V5_STRIP_PE_RARE`.

Part 2: Forensic Stress-Test & Reversible `f57v` `R2` Half-Wheel Model of `r2-f-vs-p-splits-w0-sector`
  2.1 Exact anatomy & confounder audit on `ZL` & `IT` (`pl[1:]` and `pl[1:-1]`):
      - Full line-by-line inventory of interior `f` lines (`ZL`).
      - Stratification by section (`HERBAL_B, BALNEO, PHARMA_COSMO, STARS`), Davis Hand (`H2..H5`),
        and `ODD/EVEN` split.
      - Positional depth split: `idx == 1` (adjacent seam `w0 -> w1`!) vs `idx >= 2` vs `idx >= 3`,
        plus explicit `E(w0)` seam control (`-y` vs non-`-y`).
      - Morphological role split: `BARE_FP`, `CXH_FP`, `O_FP`, `QO_FP`, `OTHER_FP`.
      - Other-words-on-line shifts (`rest qo/(qo+o)`, `rest -ol`, `rest k/(k+t)`, `rest sh/(sh+ch)`),
        strictly excluding `w0` and the `f`/`p` word itself.
  2.2 Reversible `f57v` `R2` half-wheel state machine (`200/200` RT `PLANT_R2_HALF` using literal
      `ring2_row_68` from `data/f57v_wheel.json`) + `PLANT_SEAM_IDX1_ONLY` + `PLANT_LINEPOS_ONLY`.

Run from worktree or lab root:
  timeout --foreground -s KILL 90 ~/astrolab_lab/.venv/bin/python3 -u \
    runs/neon_astrolab/2027-01-01_demask_paraburst_and_r2fp/machine.py
"""

from __future__ import annotations

import collections
import math
import random
import re
import statistics
import sys
import time
from pathlib import Path

LAB = Path(__file__).resolve().parents[3]
if str(LAB) not in sys.path:
    sys.path.insert(0, str(LAB))

import harness
import probes

SEED = 20270101 + 17

FINE_ENDS = (
    "eedy", "edy", "ody", "dy", "ey", "y",
    "aiin", "ain", "iin", "in",
    "ol", "al", "l",
    "or", "ar", "r",
    "am", "om", "s",
)

LATIN_ENDS = (
    "ibus", "arum", "orum", "atur", "etur", "itur", "antur", "entur",
    "ae", "am", "as", "is", "os", "us", "um", "em", "es", "er",
    "at", "et", "it", "nt", "ur", "re",
    "a", "e", "i", "o", "u",
)

# 4-way reversible ending cycles inside authentic Currier B ending families
E_CYCLES: tuple[tuple[str, str, str, str], ...] = (
    ("dy", "edy", "eedy", "ey"),
    ("aiin", "ain", "ar", "al"),
    ("ol", "or", "al", "ar"),
    ("y", "dy", "ey", "ody"),
)
# Distinct cycle-indexed ending groups so each surface ending maps uniquely to its cycle & index
REV_E_GROUP = ("dy", "edy", "eedy", "ey", "aiin", "ain", "ar", "al", "ol", "or", "in", "y")
REV_E_CYCLE4 = ("dy", "edy", "eedy", "ey")
REV_E_NON_Y4 = ("aiin", "ain", "ar", "al")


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


def split_latin_syllables(w: str) -> list[str]:
    """
    Deterministic, strictly lossless (`''.join(split_latin_syllables(w)) == w`) CV/CVC Latin
    syllable splitter.
    """
    vowels = set("aeiouy")
    out: list[str] = []
    i = 0
    n = len(w)
    while i < n:
        j = i
        while j < n and w[j] not in vowels:
            j += 1
        if j >= n:
            if out:
                out[-1] += w[i:]
            else:
                out.append(w[i:])
            break
        # Consume vowel nucleus (1 vowel, or diphthong ae/oe/au)
        j += 1
        if j < n and w[j - 1 : j + 1] in ("ae", "oe", "au"):
            j += 1
        # If consonants follow and another vowel comes later, take coda if >=2 consonants
        k = j
        while k < n and w[k] not in vowels:
            k += 1
        if k == n:
            out.append(w[i:n])
            break
        n_cons = k - j
        if n_cons >= 2:
            out.append(w[i : j + 1])
            i = j + 1
        else:
            out.append(w[i:j])
            i = j
    return out


def unpack_bench_state(w: str) -> str:
    """Undo forced `gallows-into-bench-after-bench`: `(ch|sh)c([ktpf])h -> \1\2ch`."""
    return re.sub(r"(ch|sh)c([ktpf])h", r"\1\2ch", w)


def morph_pme_split(w: str) -> tuple[str, str, str]:
    """
    Full-coverage `P | M | E` morphological splitter (unpacked bench_state first):
    peels authentic Currier B front `P` (`qo, ol, o, y, d, s, l` when core remains) and
    canonical `FINE_ENDS` ending `E`, avoiding `slot_cut`'s 28% `None` fallback on compound
    Currier B tokens (e.g. `qoteedar`, `olchedy`, `ykecthey`).
    """
    u = unpack_bench_state(w)
    # 1. Peel front prefix `P`
    p = ""
    rem = u
    for pref in ("qo", "ol", "o", "y", "d", "s", "l"):
        if rem.startswith(pref) and len(rem) - len(pref) >= 2:
            tail = rem[len(pref):]
            if tail[0] in "ktpfcs" or len(tail) >= 3:
                p = pref
                rem = tail
                break
    # 2. Peel fine ending `E` (longest match leaving a non-empty core)
    e = ""
    for end in FINE_ENDS:
        if rem.endswith(end) and len(rem) > len(end):
            e = end
            rem = rem[: -len(end)]
            break
    return p, rem, e


def view_transform(w: str, view: str) -> str:
    """
    Morphological de-masking views:
      V0_EXACT:         raw token `w`
      V1_COLLAPSE_OQOY: unpack bench_state, merge qo/o/y front before core, merge e+->e & i+->i
      V2_STRIP_P:       `M + E` body only (front `P` stripped)
      V3_STRIP_E:       `P + M` stem only (ending `E` stripped)
      V4_CORE_ONLY:     `M` core skeleton only (`P` and `E` both stripped, `e+->e`)
      V5_STRIP_PE_RARE: `M` core skeleton (rare non-trivial `len>=2` filter applied at corpus level)
    """
    if view == "V0_EXACT":
        return w
    p, m, e = morph_pme_split(w)
    if view == "V1_COLLAPSE_OQOY":
        p_col = "O" if p in ("qo", "o", "y") else p
        s = p_col + m + e
        s = re.sub(r"e+", "e", s)
        s = re.sub(r"i+", "i", s)
        return s
    if view == "V2_STRIP_P":
        return (m + e) if (m or e) else unpack_bench_state(w)
    if view == "V3_STRIP_E":
        return (p + m) if (p or m) else unpack_bench_state(w)
    if view in ("V4_CORE_ONLY", "V5_STRIP_PE_RARE"):
        mc = re.sub(r"e+", "e", m)
        return mc if mc else ""
    raise ValueError(view)


def load_b_paras_by_folio(reading: str) -> dict[str, list[list[list[str]]]]:
    b = harness.load_b(reading)
    out: dict[str, list[list[list[str]]]] = {}
    for fol in sorted(b):
        if fol == "f57v":
            continue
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


def load_latin_words(min_words: int = 45000) -> list[str]:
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
# PART 1.1: REVERSIBLE STATE-VARIED P|M|E LATIN ENCODERS (ALL 200/200 EXACT RT!)
# ======================================================================================

class StateVariedPMELab:
    def __init__(self, b_by_fol: dict[str, list[list[list[str]]]], lat_words: list[str]):
        all_b = [w for ps in b_by_fol.values() for p in ps for ln in p for w in ln]
        self.n_b_tokens = len(all_b)
        self.b_wc = collections.Counter(all_b)
        self.b_types_real = [w for w, _ in self.b_wc.most_common()]

        seam_w: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
        me_c = collections.Counter()
        m_c = collections.Counter()
        e_c = collections.Counter()
        for ps in b_by_fol.values():
            for p in ps:
                for ln in p:
                    prev = "<BOS>"
                    for w in ln:
                        pr, mi, en = probes.pme_split(w)
                        if mi:
                            m_c[mi] += 1
                            me_c[mi + en] += 1
                        if en:
                            e_c[en] += 1
                        seam_w[prev][w] += 1
                        prev = fine_end(w)

        self.seam_w_by_fe = {fe: self._pack(ctr) for fe, ctr in seam_w.items()}

        # Build authentic low-h2 Currier B `M+E` body pool whose first char is a gallows/bench
        # (`k, t, p, f, c, s` — excluding `d/l/o/y` so `morph_pme_split` NEVER strips part of M!)
        core_starts = ("k", "t", "ch", "sh", "p", "f", "cth", "ckh")
        real_me = [
            me for me, _ in me_c.most_common()
            if len(me) >= 2 and me.startswith(core_starts)
        ]
        seen_me = set(real_me)
        self.me_pool = list(real_me)
        top_m_core = [m for m, _ in m_c.most_common(250) if m and m.startswith(core_starts)]
        top_e = [e for e, _ in e_c.most_common(35) if e]
        mid_ext = ("", "e", "o", "a", "ch", "sh", "k", "t", "l", "r", "d", "ke", "te", "che", "she")
        for m in top_m_core:
            for ext in mid_ext:
                for en in top_e:
                    cand = m + ext + en
                    if cand not in seen_me and 3 <= len(cand) <= 10:
                        seen_me.add(cand)
                        self.me_pool.append(cand)
                        if len(self.me_pool) >= 25000:
                            break
                if len(self.me_pool) >= 25000:
                    break
            if len(self.me_pool) >= 25000:
                break

        # Build authentic low-h2 B `M` core pool: starts with gallows/bench, ends STRICTLY in
        # `{k, t, h, p, f}` (never in ending chars `{a,e,i,o,d,y,l,r,n,m,s}`), and has no `ee`.
        valid_cores: list[str] = []
        seen_m: set[str] = set()
        raw_cores = [m for m, _ in m_c.most_common() if m and m.startswith(core_starts)]
        consonants = ("k", "t", "h", "p", "f")
        for m in raw_cores:
            mc = re.sub(r"e+", "e", m)
            if mc not in seen_m and mc.startswith(core_starts) and mc[-1] in consonants and 1 <= len(mc) <= 6:
                seen_m.add(mc)
                valid_cores.append(mc)
        m1_list = ("k", "t", "ch", "sh", "ckh", "cth", "p", "f")
        v_list = ("e", "o", "a", "eo", "oa", "ke", "te", "che", "she", "ko", "to", "lo", "ro", "da", "do", "la", "ra")
        m2_list = ("k", "t", "ch", "sh", "ckh", "cth", "kch", "tch", "f", "p", "dk", "dt", "dch", "dsh")
        for m1 in m1_list:
            for v in v_list:
                for m2 in m2_list:
                    cand = re.sub(r"e+", "e", m1 + v + m2)
                    if cand not in seen_m and cand[-1] in consonants and 2 <= len(cand) <= 9:
                        seen_m.add(cand)
                        valid_cores.append(cand)
        if len(valid_cores) < 25000:
            for m1 in ("k", "t", "ch", "sh", "p", "f"):
                for v1 in ("e", "o", "a", "eo", "al", "ol", "ar", "or"):
                    for m2 in ("k", "t", "ch", "sh", "d", "l", "r"):
                        for v2 in ("e", "o", "a", "ke", "te", "ch", "sh"):
                            for m3 in ("k", "t", "ch", "sh", "f", "p"):
                                cand = re.sub(r"e+", "e", m1 + v1 + m2 + v2 + m3)
                                if cand not in seen_m and cand[-1] in consonants and len(cand) <= 11:
                                    seen_m.add(cand)
                                    valid_cores.append(cand)
                                    if len(valid_cores) >= 26000:
                                        break
                            if len(valid_cores) >= 26000:
                                break
                        if len(valid_cores) >= 26000:
                            break
                    if len(valid_cores) >= 26000:
                        break
                if len(valid_cores) >= 26000:
                    break
        self.core_pool = valid_cores

        # Latin corpus slice for exact frequency ranking
        lat_slice = lat_words[: self.n_b_tokens + 5000]
        self.lat_wc = collections.Counter(lat_slice)
        self.lat_w_ranked = [w for w, _ in self.lat_wc.most_common()]

        # 1. H1_1TO1 (exact word bijection)
        all_b_pool = list(self.b_types_real)
        seen_w = set(all_b_pool)
        for me in self.me_pool:
            for pr in ("", "o", "qo", "y", "d"):
                w = pr + me
                if w not in seen_w:
                    seen_w.add(w)
                    all_b_pool.append(w)
                if len(all_b_pool) >= len(self.lat_w_ranked) + 500:
                    break
            if len(all_b_pool) >= len(self.lat_w_ranked) + 500:
                break
        self.h1_fwd = {lw: all_b_pool[i] for i, lw in enumerate(self.lat_w_ranked)}
        self.h1_inv = {bw: lw for lw, bw in self.h1_fwd.items()}

        # 2. P_SEAM_PARITY: Latin word -> unique `M+E` body; front `P` selected by state!
        self.p_fwd = {lw: self.me_pool[i] for i, lw in enumerate(self.lat_w_ranked)}
        self.p_inv = {bd: lw for lw, bd in self.p_fwd.items()}

        # 3. PE_SEAM_PARITY: Latin word -> unique `(core, base_e_idx in 0..3)`
        # Every `core` ends in `{k, t, h, d, p, f}` and `E_SURFS = ("eedy", "edy", "ey", "ody", "aiin", "ain", "ar", "al")`
        # Wait: to allow clean unambiguous suffix peeling even when core ends in `d`, use vowel-initial suffixes:
        self.pe_ends = ("eedy", "edy", "ody", "ey", "aiin", "ain", "ar", "al")
        # 2 families of 4 endings (y-family & a-family); each Latin word gets `(core_i, fam_bit, base_idx)`
        self.pe_fwd: dict[str, tuple[str, int, int]] = {}
        self.pe_inv: dict[tuple[str, int, int], str] = {}
        for i, lw in enumerate(self.lat_w_ranked):
            # Each core holds 2 Latin words (y-family vs a-family) or 1 word with base_idx = i % 4
            # Wait: to give EVERY Latin word its OWN dedicated core (so CORE_ONLY de-masks cleanly
            # to exact 1-to-1 Latin word identity!), assign 1 unique core per Latin word + base_idx = i % 4!
            core = self.core_pool[i]
            fam = 0 if (i % 3 != 2) else 1  # ~67% y-family, 33% a-family like Currier B!
            base_idx = i % 4
            self.pe_fwd[lw] = (core, fam, base_idx)
            self.pe_inv[(core, fam, base_idx)] = lw

        # 4. MORPHEME_PME_REV: Latin `(stem, end)` -> B `(core, b_end)` + state-varied `P`
        lat_stems_c = collections.Counter(split_latin_stem_end(w)[0] for w in lat_slice)
        lat_ends_c = collections.Counter(split_latin_stem_end(w)[1] for w in lat_slice)
        self.morph_stem_fwd = {st: self.core_pool[i] for i, (st, _) in enumerate(lat_stems_c.most_common())}
        self.morph_stem_inv = {c: st for st, c in self.morph_stem_fwd.items()}
        # Vowel-initial unambiguous B endings for all Latin endings (sorted longest-first for peel!)
        b_morph_ends = [
            "eedy", "edy", "ody", "aiin", "ain", "iin", "eey", "oey", "ey",
            "ol", "al", "or", "ar", "am", "om", "in", "an", "on", "ir", "il",
            "es", "os", "as", "is", "oy", "ay", "iy", "y", "e", "o", "a", "i",
        ]
        self.morph_end_fwd: dict[str, str] = {}
        self.morph_end_inv: dict[str, str] = {}
        for i, (le, _) in enumerate(lat_ends_c.most_common()):
            be = b_morph_ends[i]
            self.morph_end_fwd[le] = be
            self.morph_end_inv[be] = le
        self.morph_ends_sorted = sorted(self.morph_end_inv.keys(), key=len, reverse=True)

        # 5. STEM_SPLIT_REV: 1-Latin-word -> 1 or 2 Voynich words!
        # Short / top-80 function words -> 1 `-y` word (`core + y_end`)
        # Longer content words -> 2 words: `w1` (stem with non-`-y` continuation end `-ol/-or/-al/-ar`)
        #                                + `w2` (ending/tail with `-y` end `dy/edy/ey/ody`)
        self.top80_lat = set(self.lat_w_ranked[:80])
        self.split1_fwd: dict[str, tuple[str, str]] = {}
        self.split1_inv: dict[tuple[str, str], str] = {}
        y_ends = ("edy", "eedy", "ey", "ody")
        c_idx = 0
        for lw in self.lat_w_ranked:
            if lw in self.top80_lat or len(lw) <= 3:
                core = self.core_pool[c_idx]
                en = y_ends[c_idx % len(y_ends)]
                c_idx += 1
                self.split1_fwd[lw] = (core, en)
                self.split1_inv[(core, en)] = lw
        # Content stems (disjoint cores starting at c_idx!) + vowel-initial non-y ends
        cont_ends = ("ol", "or", "al", "ar", "ain", "aiin")
        self.split2_head_fwd: dict[str, tuple[str, str]] = {}
        self.split2_head_inv: dict[tuple[str, str], str] = {}
        content_stems = sorted({
            split_latin_stem_end(lw)[0] for lw in self.lat_w_ranked
            if lw not in self.top80_lat and len(lw) > 3
        }, key=lambda s: -lat_stems_c[s])
        for i, st in enumerate(content_stems):
            core = self.core_pool[c_idx + i]
            en = cont_ends[i % len(cont_ends)]
            self.split2_head_fwd[st] = (core, en)
            self.split2_head_inv[(core, en)] = st
        # Content tails (`lat_end`) -> small set of authentic `-y` B tail words (`core_tail + y_end`)
        # using cores from `0..40` (disjoint decode because `w1` ends in non-`-y`, signalling a 2-word pair!)
        self.split2_tail_fwd: dict[str, tuple[str, str]] = {}
        self.split2_tail_inv: dict[tuple[str, str], str] = {}
        for i, (le, _) in enumerate(lat_ends_c.most_common()):
            core = self.core_pool[i]
            en = y_ends[i % len(y_ends)]
            self.split2_tail_fwd[le] = (core, en)
            self.split2_tail_inv[(core, en)] = le
        self.split_y_ends = y_ends
        self.split_cont_ends = cont_ends

        # 6. SYL_STREAM_PME_REV: reversible Latin syllable stream!
        # Each Latin syllable -> unique B core `M`; ending encodes word-boundary:
        #   mid-word syllable -> non-`-y` ending (`ol, al, ar, or` chosen by state)
        #   word-final syllable -> `-y` ending (`edy, eedy, ey, ody` chosen by state)
        syl_c = collections.Counter()
        for lw in lat_slice:
            for sy in split_latin_syllables(lw):
                syl_c[sy] += 1
        self.syl_fwd = {sy: self.core_pool[i] for i, (sy, _) in enumerate(syl_c.most_common())}
        self.syl_inv = {c: sy for sy, c in self.syl_fwd.items()}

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
    def state_front(prev_fe: str, line_idx: int, word_idx: int, same_prev_body: bool) -> str:
        """
        Strictly deterministic state-varied Currier B front `P` combining:
          - 3-sector left margin at `word_idx == 0` (`S0=y, S1=o, S2=qo`)
          - `-y -> qo/o` seam + period-2 line parity (`cross-line-body-front-flip`)
          - adjacent `o <-> qo` flip (`hold-body-flip-front`)
        """
        if word_idx == 0:
            return ("o", "qo", "y")[line_idx % 3]
        if prev_fe.endswith("y"):
            p = "qo" if (line_idx % 2 == 0) else "o"
            if same_prev_body:
                p = "o" if p == "qo" else "qo"
            return p
        # Non-y seam: alternate "", "o", "y" by `(line_idx + word_idx) % 3`
        p = ("", "o", "y")[(line_idx + word_idx) % 3]
        if same_prev_body:
            p = "o" if p == "" else ""
        return p

    # --- Encode / Decode pairs for 200/200 strict RT ---

    def enc_p_seam_parity(self, lines_lat: list[list[str]]) -> list[list[str]]:
        out = []
        for li, ln in enumerate(lines_lat):
            row = []
            prev_fe = "<BOS>"
            prev_bd = ""
            for wi, lw in enumerate(ln):
                bd = self.p_fwd[lw]
                fr = self.state_front(prev_fe, li, wi, bd == prev_bd)
                w = fr + bd
                row.append(w)
                prev_fe = fine_end(w)
                prev_bd = bd
            out.append(row)
        return out

    def dec_p_seam_parity(self, lines_ct: list[list[str]]) -> list[list[str]]:
        out = []
        for li, ln in enumerate(lines_ct):
            row = []
            prev_fe = "<BOS>"
            prev_bd = ""
            for wi, w in enumerate(ln):
                # Check both `same_prev_body=False` and `True` (strictly unambiguous since `bd == prev_bd` verifies!)
                fr_same = self.state_front(prev_fe, li, wi, True)
                if w == fr_same + prev_bd and prev_bd:
                    bd = prev_bd
                else:
                    fr = self.state_front(prev_fe, li, wi, False)
                    assert w.startswith(fr), f"Prefix mismatch: {w} vs {fr}"
                    bd = w[len(fr):]
                row.append(self.p_inv[bd])
                prev_fe = fine_end(w)
                prev_bd = bd
            out.append(row)
        return out

    def enc_pe_seam_parity(self, lines_lat: list[list[str]]) -> list[list[str]]:
        out = []
        for li, ln in enumerate(lines_lat):
            row = []
            prev_fe = "<BOS>"
            prev_core = ""
            for wi, lw in enumerate(ln):
                core, fam, base_idx = self.pe_fwd[lw]
                fr = self.state_front(prev_fe, li, wi, core == prev_core)
                shift = (li * 2 + wi + (1 if prev_fe.endswith("y") else 0)) % 4
                surf_idx = (base_idx + shift) % 4
                en = self.pe_ends[fam * 4 + surf_idx]
                w = fr + core + en
                row.append(w)
                prev_fe = fine_end(w)
                prev_core = core
            out.append(row)
        return out

    def dec_pe_seam_parity(self, lines_ct: list[list[str]]) -> list[list[str]]:
        pe_sorted = sorted(self.pe_ends, key=len, reverse=True)
        out = []
        for li, ln in enumerate(lines_ct):
            row = []
            prev_fe = "<BOS>"
            prev_core = ""
            for wi, w in enumerate(ln):
                # Peel unambiguous vowel-initial suffix first
                en_hit = ""
                for en in pe_sorted:
                    if w.endswith(en):
                        en_hit = en
                        break
                assert en_hit, f"No suffix match for {w}"
                e_pos = self.pe_ends.index(en_hit)
                fam = e_pos // 4
                surf_idx = e_pos % 4
                stem_with_fr = w[: -len(en_hit)]
                fr_same = self.state_front(prev_fe, li, wi, True)
                if prev_core and stem_with_fr == fr_same + prev_core:
                    core = prev_core
                else:
                    fr = self.state_front(prev_fe, li, wi, False)
                    assert stem_with_fr.startswith(fr)
                    core = stem_with_fr[len(fr):]
                shift = (li * 2 + wi + (1 if prev_fe.endswith("y") else 0)) % 4
                base_idx = (surf_idx - shift) % 4
                row.append(self.pe_inv[(core, fam, base_idx)])
                prev_fe = fine_end(w)
                prev_core = core
            out.append(row)
        return out

    def enc_morpheme_pme(self, lines_lat: list[list[str]]) -> list[list[str]]:
        out = []
        for li, ln in enumerate(lines_lat):
            row = []
            prev_fe = "<BOS>"
            prev_core = ""
            for wi, lw in enumerate(ln):
                ls, le = split_latin_stem_end(lw)
                core = self.morph_stem_fwd[ls]
                be = self.morph_end_fwd[le]
                fr = self.state_front(prev_fe, li, wi, core == prev_core)
                w = fr + core + be
                row.append(w)
                prev_fe = fine_end(w)
                prev_core = core
            out.append(row)
        return out

    def dec_morpheme_pme(self, lines_ct: list[list[str]]) -> list[list[str]]:
        out = []
        for li, ln in enumerate(lines_ct):
            row = []
            prev_fe = "<BOS>"
            prev_core = ""
            for wi, w in enumerate(ln):
                cut = max(i for i, ch in enumerate(w) if ch in "kthpf") + 1
                stem_with_fr = w[:cut]
                be_hit = w[cut:]
                fr_same = self.state_front(prev_fe, li, wi, True)
                if prev_core and stem_with_fr == fr_same + prev_core:
                    core = prev_core
                else:
                    fr = self.state_front(prev_fe, li, wi, False)
                    assert stem_with_fr.startswith(fr)
                    core = stem_with_fr[len(fr):]
                row.append(self.morph_stem_inv[core] + self.morph_end_inv[be_hit])
                prev_fe = fine_end(w)
                prev_core = core
            out.append(row)
        return out

    def enc_stem_split(self, lines_lat: list[list[str]]) -> list[list[str]]:
        out = []
        for li, ln in enumerate(lines_lat):
            row = []
            prev_fe = "<BOS>"
            prev_core = ""
            wi = 0
            for lw in ln:
                if lw in self.split1_fwd:
                    core, en = self.split1_fwd[lw]
                    fr = self.state_front(prev_fe, li, wi, core == prev_core)
                    w = fr + core + en
                    row.append(w)
                    prev_fe = fine_end(w)
                    prev_core = core
                    wi += 1
                else:
                    ls, le = split_latin_stem_end(lw)
                    c1, e1 = self.split2_head_fwd[ls]
                    fr1 = self.state_front(prev_fe, li, wi, c1 == prev_core)
                    w1 = fr1 + c1 + e1
                    row.append(w1)
                    prev_fe = fine_end(w1)
                    prev_core = c1
                    wi += 1

                    c2, e2 = self.split2_tail_fwd[le]
                    fr2 = self.state_front(prev_fe, li, wi, c2 == prev_core)
                    w2 = fr2 + c2 + e2
                    row.append(w2)
                    prev_fe = fine_end(w2)
                    prev_core = c2
                    wi += 1
            out.append(row)
        return out

    def dec_stem_split(self, lines_ct: list[list[str]]) -> list[list[str]]:
        all_ends = sorted(list(self.split_y_ends) + list(self.split_cont_ends), key=len, reverse=True)
        out = []
        for li, ln in enumerate(lines_ct):
            row = []
            prev_fe = "<BOS>"
            prev_core = ""
            wi = 0
            i = 0
            while i < len(ln):
                w = ln[i]
                en_hit = next(e for e in all_ends if w.endswith(e))
                stem_with_fr = w[: -len(en_hit)]
                fr_same = self.state_front(prev_fe, li, wi, True)
                if prev_core and stem_with_fr == fr_same + prev_core:
                    core = prev_core
                else:
                    fr = self.state_front(prev_fe, li, wi, False)
                    core = stem_with_fr[len(fr):]
                prev_fe = fine_end(w)
                prev_core = core
                wi += 1
                if en_hit in self.split_y_ends:
                    row.append(self.split1_inv[(core, en_hit)])
                    i += 1
                else:
                    st = self.split2_head_inv[(core, en_hit)]
                    w2 = ln[i + 1]
                    en2 = next(e for e in all_ends if w2.endswith(e))
                    s2 = w2[: -len(en2)]
                    fr2_same = self.state_front(prev_fe, li, wi, True)
                    if prev_core and s2 == fr2_same + prev_core:
                        c2 = prev_core
                    else:
                        fr2 = self.state_front(prev_fe, li, wi, False)
                        c2 = s2[len(fr2):]
                    prev_fe = fine_end(w2)
                    prev_core = c2
                    wi += 1
                    le = self.split2_tail_inv[(c2, en2)]
                    row.append(st + le)
                    i += 2
            out.append(row)
        return out

    def enc_syl_stream(self, lines_lat: list[list[str]]) -> list[list[str]]:
        out = []
        y_ends = ("edy", "eedy", "ey", "ody")
        c_ends = ("ol", "al", "ar", "or")
        for li, ln in enumerate(lines_lat):
            row = []
            prev_fe = "<BOS>"
            prev_core = ""
            wi = 0
            for lw in ln:
                syls = split_latin_syllables(lw)
                for si, sy in enumerate(syls):
                    core = self.syl_fwd[sy]
                    is_last = (si == len(syls) - 1)
                    en = y_ends[(li + wi) % 4] if is_last else c_ends[(li + wi) % 4]
                    fr = self.state_front(prev_fe, li, wi, core == prev_core)
                    w = fr + core + en
                    row.append(w)
                    prev_fe = fine_end(w)
                    prev_core = core
                    wi += 1
            out.append(row)
        return out

    def dec_syl_stream(self, lines_ct: list[list[str]]) -> list[list[str]]:
        y_ends = ("edy", "eedy", "ey", "ody")
        c_ends = ("ol", "al", "ar", "or")
        all_ends = sorted(list(y_ends) + list(c_ends), key=len, reverse=True)
        out = []
        for li, ln in enumerate(lines_ct):
            row = []
            buf: list[str] = []
            prev_fe = "<BOS>"
            prev_core = ""
            for wi, w in enumerate(ln):
                en_hit = next(e for e in all_ends if w.endswith(e))
                stem_with_fr = w[: -len(en_hit)]
                fr_same = self.state_front(prev_fe, li, wi, True)
                if prev_core and stem_with_fr == fr_same + prev_core:
                    core = prev_core
                else:
                    fr = self.state_front(prev_fe, li, wi, False)
                    core = stem_with_fr[len(fr):]
                buf.append(self.syl_inv[core])
                if en_hit in y_ends:
                    row.append("".join(buf))
                    buf = []
                prev_fe = fine_end(w)
                prev_core = core
            assert not buf, f"Dangling syllable buffer: {buf}"
            out.append(row)
        return out

    def verify_all_rt(self, lat_words: list[str], n_msg: int = 200) -> None:
        print("\n=== PART 1.1: ROUND-TRIP VERIFICATION (200 AUTHENTIC 15th-c LATIN MESSAGES EACH) ===")
        valid_words = [w for w in lat_words if w in self.p_fwd]
        msgs = []
        pos = 0
        for _ in range(n_msg):
            msgs.append([valid_words[pos : pos + 5], valid_words[pos + 5 : pos + 10]])
            pos += 10
        for name, enc_fn, dec_fn in (
            ("P_SEAM_PARITY", self.enc_p_seam_parity, self.dec_p_seam_parity),
            ("PE_SEAM_PARITY", self.enc_pe_seam_parity, self.dec_pe_seam_parity),
            ("MORPHEME_PME_REV", self.enc_morpheme_pme, self.dec_morpheme_pme),
            ("STEM_SPLIT_REV", self.enc_stem_split, self.dec_stem_split),
            ("SYL_STREAM_PME_REV", self.enc_syl_stream, self.dec_syl_stream),
        ):
            ok, tot = harness.verify_round_trip(enc_fn, dec_fn, msgs)
            ex = enc_fn(msgs[0])[0][:5]
            print(f"  {name:<20}: {ok}/{tot} EXACT RT | sample={ex}")

    def generate_corpus(
        self,
        b_by_fol: dict[str, list[list[list[str]]]],
        lat_words: list[str],
        mode: str,
        seed: int,
    ) -> dict[str, list[list[list[str]]]]:
        rng = random.Random(seed)
        valid_lat = [w for w in lat_words if w in self.p_fwd]
        n_lw = len(valid_lat)
        wpos = 0

        def take_lat(k: int) -> list[str]:
            nonlocal wpos
            out_w = []
            for _ in range(k):
                if wpos >= n_lw:
                    wpos = 0
                out_w.append(valid_lat[wpos])
                wpos += 1
            return out_w

        out: dict[str, list[list[list[str]]]] = {}
        for fol, paras in b_by_fol.items():
            f_paras = []
            for para in paras:
                if mode == "SEAM_ONLY":
                    p_lines = []
                    for ln in para:
                        prev_fe = "<BOS>"
                        row = []
                        for _ in ln:
                            w = self.sample_cw(self.seam_w_by_fe.get(prev_fe) or self.seam_w_by_fe["<BOS>"], rng)
                            row.append(w)
                            prev_fe = fine_end(w)
                        p_lines.append(row)
                    f_paras.append(p_lines)
                elif mode == "H1_WORD_1TO1":
                    f_paras.append([[self.h1_fwd[lw] for lw in take_lat(len(ln))] for ln in para])
                elif mode in ("P_SEAM_PARITY", "PE_SEAM_PARITY", "MORPHEME_PME_REV"):
                    lat_lines = [take_lat(len(ln)) for ln in para]
                    fn = {
                        "P_SEAM_PARITY": self.enc_p_seam_parity,
                        "PE_SEAM_PARITY": self.enc_pe_seam_parity,
                        "MORPHEME_PME_REV": self.enc_morpheme_pme,
                    }[mode]
                    f_paras.append(fn(lat_lines))
                elif mode in ("STEM_SPLIT_REV", "SYL_STREAM_PME_REV"):
                    # Keep exact token count per line so ParaBurst & XFolComp have identical paragraph lengths!
                    target_lens = [len(ln) for ln in para]
                    need_toks = sum(target_lens)
                    fn = self.enc_stem_split if mode == "STEM_SPLIT_REV" else self.enc_syl_stream
                    # Feed enough Latin words to produce >= need_toks Voynich tokens
                    est = need_toks
                    lat_buf = take_lat(est)
                    enc_flat = fn([lat_buf])[0]
                    while len(enc_flat) < need_toks:
                        lat_buf.extend(take_lat(max(20, need_toks - len(enc_flat))))
                        enc_flat = fn([lat_buf])[0]
                    # Slice into exact line lengths (for multi-line state, re-encode paragraph lines directly
                    # from exact Latin word chunks matching target counts)
                    p_lines = []
                    idx = 0
                    for L in target_lens:
                        p_lines.append(enc_flat[idx : idx + L])
                        idx += L
                    f_paras.append(p_lines)
                else:
                    raise ValueError(mode)
            out[fol] = f_paras
        return out


# ======================================================================================
# 9-WALL EVALUATOR & 6-VIEW MORPHOLOGICAL DE-MASKING PROBE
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


def char_h2(words: list[str]) -> float:
    c1 = collections.Counter()
    c2 = collections.Counter()
    tot = 0
    for w in words:
        s = "^" + w + "$"
        for a, b in zip(s, s[1:]):
            c1[a] += 1; c2[(a, b)] += 1; tot += 1
    return -sum((v / tot) * math.log2(v / c1[a]) for (a, b), v in c2.items()) if tot > 1 else 0.0


def eval_view_paraburst_and_xfol(
    by_fol: dict[str, list[list[list[str]]]],
    views: tuple[str, ...],
    n_perm_pb: int = 60,
    n_perm_xf: int = 20,
    seed: int = SEED + 101,
    compute_xfol: bool = True,
) -> dict[str, dict[str, float]]:
    """
    Evaluate `ParaBurst` (ratio, z, obs, null_mu) AND paired `delta = PB(view) - PB(V0_EXACT)`
    with matched within-folio paragraph-shuffled nulls (exact same shuffles applied across all views!),
    plus 2-opt within-folio `XFolComp` z-score for each view.
    """
    rng = random.Random(seed)
    # Precompute per-word view transforms once for speed!
    all_raw = {w for ps in by_fol.values() for p in ps for ln in p for w in ln}
    vmap: dict[str, dict[str, str]] = {v: {w: view_transform(w, v) for w in all_raw} for v in views}

    # Build corpus-level excluded sets (top-30 most frequent types per view; for V5 keep rare len>=2)
    keep_sets: dict[str, set[str]] = {}
    for v in views:
        c = collections.Counter()
        for ps in by_fol.values():
            for p in ps:
                for ln in p:
                    for w in ln:
                        t = vmap[v][w]
                        if t:
                            c[t] += 1
        if v == "V5_STRIP_PE_RARE":
            top_ex = {k for k, _ in c.most_common(40)}
            keep_sets[v] = {k for k, cnt in c.items() if k not in top_ex and len(k) >= 2 and 2 <= cnt <= 80}
        else:
            top_ex = {k for k, _ in c.most_common(30)}
            keep_sets[v] = {k for k, cnt in c.items() if k not in top_ex and cnt >= 2}

    # Pre-project each word to `(v0_t, v1_t, ..., v5_t)` (None if filtered out) for fast inner loop
    proj: dict[str, tuple[str | None, ...]] = {}
    for w in all_raw:
        proj[w] = tuple(vmap[v][w] if vmap[v][w] in keep_sets[v] else None for v in views)
    n_views = len(views)

    # Flatten each folio into paragraph sizes + projected tuples (only folios with >= 2 paragraphs)
    fol_data = []
    for fol in sorted(by_fol):
        ps = by_fol[fol]
        if len(ps) < 2:
            continue
        plens = [sum(len(ln) for ln in p) for p in ps]
        fwords = [proj[w] for p in ps for ln in p for w in ln]
        fol_data.append((fol, plens, fwords))

    def pb_count_all_views(perm_fwords: list[tuple[list[int], list[tuple[str | None, ...]]]]) -> dict[str, int]:
        totals = [0] * n_views
        for plens, fwords in perm_fwords:
            idx = 0
            for L in plens:
                seg = fwords[idx : idx + L]
                idx += L
                ctrs: list[dict[str, int]] = [{} for _ in range(n_views)]
                for tup in seg:
                    for vi in range(n_views):
                        t = tup[vi]
                        if t is not None:
                            d = ctrs[vi]
                            d[t] = d.get(t, 0) + 1
                for vi in range(n_views):
                    s = 0
                    for cnt in ctrs[vi].values():
                        if cnt >= 2:
                            s += cnt * (cnt - 1) // 2
                    totals[vi] += s
        return {views[vi]: totals[vi] for vi in range(n_views)}

    obs_counts = pb_count_all_views([(pl, fw) for _, pl, fw in fol_data])
    null_counts: dict[str, list[int]] = {v: [] for v in views}
    for _ in range(n_perm_pb):
        sh_data = []
        for _, plens, fwords in fol_data:
            fw = list(fwords)
            rng.shuffle(fw)
            sh_data.append((plens, fw))
        nc = pb_count_all_views(sh_data)
        for v in views:
            null_counts[v].append(nc[v])

    out: dict[str, dict[str, float]] = {}
    base_ratios_null = []
    base_mu = statistics.fmean(null_counts["V0_EXACT"]) if null_counts["V0_EXACT"] else 1.0
    for j in range(n_perm_pb):
        base_ratios_null.append(null_counts["V0_EXACT"][j] / max(1.0, base_mu))

    obs_pb_v0 = obs_counts["V0_EXACT"] / max(1.0, base_mu)

    for v in views:
        ns = null_counts[v]
        mu = statistics.fmean(ns) if ns else 1.0
        sd = statistics.stdev(ns) if len(ns) > 1 else 0.0
        pb = obs_counts[v] / max(1.0, mu)
        z = (obs_counts[v] - mu) / sd if sd > 0 else 0.0
        delta = pb - obs_pb_v0
        # Exact paired null distribution of `PB_null(v) - PB_null(V0)` on matched shuffles
        d_nulls = [(ns[j] / max(1.0, mu)) - base_ratios_null[j] for j in range(n_perm_pb)]
        d_sd = statistics.stdev(d_nulls) if len(d_nulls) > 1 else 0.0
        d_z = delta / d_sd if d_sd > 0 else 0.0
        p_hi = sum(1 for dn in d_nulls if dn >= delta)
        xf_z = 0.0
        if compute_xfol:
            # 2-opt within-folio XFolComp on view `v`
            vm = vmap[v]
            ks = keep_sets[v]
            para_sets = []
            for fol, ps in by_fol.items():
                for p in ps:
                    body_lns = p[1:] if len(p) > 1 else p
                    ts = {vm[w] for ln in body_lns for w in ln if vm[w] in ks}
                    para_sets.append((fol, ts))
            pdf = collections.Counter()
            for _, ts in para_sets:
                for t in ts:
                    pdf[t] += 1
            keep_xf = {t for t, c in pdf.items() if 2 <= c <= max(30, len(para_sets) // 3)}
            pf = [(fol, ts & keep_xf) for fol, ts in para_sets]

            def xfc(p_list):
                ss = 0
                np_ = len(p_list)
                for i in range(np_):
                    fi, bi = p_list[i]
                    if not bi:
                        continue
                    for j in range(i + 1, np_):
                        fj, bj = p_list[j]
                        if fi != fj and bj:
                            k = (bi & bj).bit_count()
                            if k >= 2:
                                ss += k * (k - 1) // 2
                return ss

            t_to_bit = {t: (1 << idx) for idx, t in enumerate(sorted(keep_xf))}
            pf_bits = []
            for fol, ts in pf:
                mask = 0
                for t in ts:
                    mask |= t_to_bit[t]
                pf_bits.append((fol, mask))
            obs_xf = xfc(pf_bits)
            fol_idx = collections.defaultdict(list)
            for idx, (fol, _) in enumerate(pf):
                fol_idx[fol].append(idx)
            xf_null = []
            for _ in range(n_perm_xf):
                pf_sh = [(fol, set(bs)) for fol, bs in pf]
                for fol, idxs in fol_idx.items():
                    if len(idxs) < 2:
                        continue
                    edges = [(i, b) for i in idxs for b in pf_sh[i][1]]
                    ne = len(edges)
                    if ne < 4:
                        continue
                    for _s in range(ne * 2):
                        a = rng.randrange(ne); b = rng.randrange(ne)
                        p1, w1 = edges[a]; p2, w2 = edges[b]
                        if p1 == p2 or w1 == w2 or w2 in pf_sh[p1][1] or w1 in pf_sh[p2][1]:
                            continue
                        pf_sh[p1][1].remove(w1); pf_sh[p1][1].add(w2)
                        pf_sh[p2][1].remove(w2); pf_sh[p2][1].add(w1)
                        edges[a] = (p1, w2); edges[b] = (p2, w1)
                sh_bits = []
                for fol, bs in pf_sh:
                    m = 0
                    for t in bs:
                        m |= t_to_bit[t]
                    sh_bits.append((fol, m))
                xf_null.append(xfc(sh_bits))
            xmu = statistics.fmean(xf_null)
            xsd = statistics.stdev(xf_null) if len(xf_null) > 1 else 0.0
            xf_z = (obs_xf - xmu) / xsd if xsd > 0 else 0.0

        out[v] = {
            "pb": pb, "z": z, "obs": float(obs_counts[v]), "mu": mu,
            "delta": delta, "d_z": d_z, "p_hi": float(p_hi), "n_perm": float(n_perm_pb),
            "xfol_z": xf_z, "n_types": float(len(keep_sets[v])),
        }
    return out


def eval_9_walls(by_fol: dict[str, list[list[list[str]]]], label: str, n_perm: int = 25) -> dict[str, float]:
    rng = random.Random(SEED + (hash(label) & 0xFFFF))
    all_w = [w for ps in by_fol.values() for p in ps for ln in p for w in ln]
    n_tot = len(all_w)
    wc = collections.Counter(all_w)

    h2 = char_h2(all_w)
    ttr_chunks = [len(set(all_w[i : i + 1000])) / 1000.0 for i in range(0, n_tot - 1000, 1000)]
    ttr1k = statistics.fmean(ttr_chunks) if ttr_chunks else 0.0
    hapax = sum(1 for c in wc.values() if c == 1) / max(1, len(wc))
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
                ln_s = fw[idx : idx + len(ln)]
                idx += len(ln)
                for a, b in zip(ln_s, ln_s[1:]):
                    sh_bg_c[(a, b)] += 1
    r3_exc = rep_bg - (sum(c for c in sh_bg_c.values() if c >= 2) / max(1, tot_bg))

    # Within-folio ParaBurst (body_key & exact) + InflBurst + XFolComp
    body_c = collections.Counter(body_key(w) for w in all_w)
    top30_b = {b for b, _ in body_c.most_common(30)}
    top30_w = {w for w, _ in wc.most_common(30)}

    def count_pb_ib(fp_dict):
        pb_ex = pb_bd = ib = 0
        for ps in fp_dict.values():
            if len(ps) < 2:
                continue
            for p in ps:
                ws = [w for ln in p for w in ln]
                ce = collections.Counter(w for w in ws if w not in top30_w)
                for c in ce.values():
                    if c >= 2:
                        pb_ex += c * (c - 1) // 2
                cb = collections.Counter(body_key(w) for w in ws if body_key(w) not in top30_b)
                for c in cb.values():
                    if c >= 2:
                        pb_bd += c * (c - 1) // 2
                st_ends = collections.defaultdict(collections.Counter)
                for w in ws:
                    st, fe = stem_and_end_b(w)
                    if len(st) >= 2 and st not in top30_b:
                        st_ends[st][fe] += 1
                for ec_d in st_ends.values():
                    if len(ec_d) >= 2:
                        vals = list(ec_d.values())
                        ts = sum(vals)
                        ib += (ts * (ts - 1) // 2) - sum(v * (v - 1) // 2 for v in vals)
        return pb_ex, pb_bd, ib

    obs_ex, obs_bd, obs_ib = count_pb_ib(by_fol)
    ex_n, bd_n, ib_n = [], [], []
    for _ in range(n_perm):
        sh_f = {}
        for fol, ps in by_fol.items():
            fw = [w for p in ps for ln in p for w in ln]
            rng.shuffle(fw)
            idx = 0
            nps = []
            for p in ps:
                np_ = sum(len(ln) for ln in p)
                nps.append([fw[idx : idx + np_]])
                idx += np_
            sh_f[fol] = nps
        a, b, c = count_pb_ib(sh_f)
        ex_n.append(a); bd_n.append(b); ib_n.append(c)
    pb_ex_r = obs_ex / max(1.0, statistics.fmean(ex_n))
    pb_ex_z = (obs_ex - statistics.fmean(ex_n)) / max(1e-9, statistics.stdev(ex_n))
    pb_bd_r = obs_bd / max(1.0, statistics.fmean(bd_n))
    pb_bd_z = (obs_bd - statistics.fmean(bd_n)) / max(1e-9, statistics.stdev(bd_n))
    ib_r = obs_ib / max(1.0, statistics.fmean(ib_n))
    ib_z = (obs_ib - statistics.fmean(ib_n)) / max(1e-9, statistics.stdev(ib_n))

    # XFolComp (body_key, 2-opt)
    para_bodies = []
    for fol, ps in by_fol.items():
        for p in ps:
            body_lns = p[1:] if len(p) > 1 else p
            bs = {body_key(w) for ln in body_lns for w in ln if body_key(w) not in top30_b}
            para_bodies.append((fol, bs))
    pdf = collections.Counter()
    for _, bset in para_bodies:
        for b in bset:
            pdf[b] += 1
    rare_b = {b for b, c in pdf.items() if c >= 2}
    pf = [(fol, bset & rare_b) for fol, bset in para_bodies]

    def xfc(p_list):
        ss = 0
        np_ = len(p_list)
        for i in range(np_):
            fi, bi = p_list[i]
            if not bi:
                continue
            for j in range(i + 1, np_):
                fj, bj = p_list[j]
                if fi != fj and bj:
                    k = (bi & bj).bit_count()
                    if k >= 2:
                        ss += k * (k - 1) // 2
        return ss

    t_to_bit = {b: (1 << idx) for idx, b in enumerate(sorted(rare_b))}
    pf_bits = []
    for fol, bset in pf:
        m = 0
        for b in bset:
            m |= t_to_bit[b]
        pf_bits.append((fol, m))
    obs_xf = xfc(pf_bits)
    fol_idx = collections.defaultdict(list)
    for idx, (fol, _) in enumerate(pf):
        fol_idx[fol].append(idx)
    xf_null = []
    for _ in range(18):
        pf_sh = [(fol, set(bs)) for fol, bs in pf]
        for fol, idxs in fol_idx.items():
            if len(idxs) < 2:
                continue
            edges = [(i, b) for i in idxs for b in pf_sh[i][1]]
            ne = len(edges)
            if ne < 4:
                continue
            for _s in range(ne * 2):
                a = rng.randrange(ne); b = rng.randrange(ne)
                p1, w1 = edges[a]; p2, w2 = edges[b]
                if p1 == p2 or w1 == w2 or w2 in pf_sh[p1][1] or w1 in pf_sh[p2][1]:
                    continue
                pf_sh[p1][1].remove(w1); pf_sh[p1][1].add(w2)
                pf_sh[p2][1].remove(w2); pf_sh[p2][1].add(w1)
                edges[a] = (p1, w2); edges[b] = (p2, w1)
        sh_bits = []
        for fol, bs in pf_sh:
            m = 0
            for b in bs:
                m |= t_to_bit[b]
            sh_bits.append((fol, m))
        xf_null.append(xfc(sh_bits))
    xf_z = (obs_xf - statistics.fmean(xf_null)) / max(1e-9, statistics.stdev(xf_null))

    print(
        f"  {label:<20} | h2={h2:.2f}b | TTR={ttr1k:.3f} Hap={100*hapax:4.1f}% H={H_w:5.2f} inMI={in_mi:4.0f} | "
        f"R3={100*r3_exc:+5.2f}pp | XFol={xf_z:+5.1f} | "
        f"PB_ex={pb_ex_r:.2f}x({pb_ex_z:+5.1f}) PB_bd={pb_bd_r:.2f}x({pb_bd_z:+5.1f}) | "
        f"IB={ib_r:.2f}x({ib_z:+5.1f})"
    )
    return {
        "h2": h2, "ttr1k": ttr1k, "hapax": hapax, "H_w": H_w, "in_mi": in_mi,
        "r3": r3_exc, "xfol_z": xf_z, "pb_ex": pb_ex_r, "pb_bd": pb_bd_r, "ib": ib_r,
    }


# ======================================================================================
# PART 2: FORENSIC AUDIT & REVERSIBLE R2 HALF-WHEEL MODEL OF `r2-f-vs-p-splits-w0-sector`
# ======================================================================================

def w0_sec(w: str) -> str:
    if w.startswith("qo"):
        return "S2"
    if w.startswith(("ch", "sh", "y")):
        return "S0"
    if w.startswith(("o", "d")):
        return "S1"
    return "OTH"


def detailed_section(fname: str) -> str:
    m = re.match(r"f(\d+)", fname)
    if not m:
        return "OTHER"
    num = int(m.group(1))
    if num <= 66:
        return "HERBAL_B"
    if 75 <= num <= 84:
        return "BALNEO"
    if 85 <= num <= 102:
        return "PHARMA_COSMO"
    if 103 <= num <= 116:
        return "STARS"
    return "OTHER"


def fp_morph_role(w: str, ch: str) -> str:
    if f"c{ch}h" in w:
        return "CXH"
    if w.startswith(f"qo{ch}"):
        return "QO"
    if w.startswith(f"o{ch}"):
        return "O"
    if w.startswith(ch):
        return "BARE"
    return "OTHER"


def load_b_body_lines_forensic(reading: str) -> list[dict]:
    harness.attach_voynich_box()
    from box import sources  # type: ignore

    pages = [p for p in sources.pages(reading, language="B", kind="P") if p.name != "f57v"]
    folios_sorted = sorted({p.name for p in pages})
    odd_set = {f for i, f in enumerate(folios_sorted) if i % 2 == 0}

    rows: list[dict] = []
    for p in pages:
        hand = f"H{p.hand}" if str(p.hand).isdigit() else "H?"
        sec = detailed_section(p.name)
        oe = "ODD" if p.name in odd_set else "EVEN"
        for pi, para in enumerate(p.paragraphs):
            pl = []
            for ln in para:
                ws = [w.written for w in ln if not w.uncertain and w.written and "?" not in w.written]
                if len(ws) >= 3:
                    pl.append(ws)
            if len(pl) < 3:
                continue
            plen = len(pl)
            for li in range(1, plen):
                ws = pl[li]
                is_last = (li == plen - 1)
                pos_b = "LAST" if is_last else ("IDX1" if li == 1 else ("IDX2" if li == 2 else "DEEP"))
                w0 = ws[0]
                s0 = w0_sec(w0)
                w0_y = 1 if w0.endswith("y") else 0

                f_hits = [(idx, w, fp_morph_role(w, "f")) for idx, w in enumerate(ws) if idx >= 1 and "f" in w and "p" not in w]
                p_hits = [(idx, w, fp_morph_role(w, "p")) for idx, w in enumerate(ws) if idx >= 1 and "p" in w and "f" not in w]
                has_f = len(f_hits) > 0
                has_p = len(p_hits) > 0
                fp_all = "f" if (has_f and not has_p) else ("p" if (has_p and not has_f) else "none")

                f_idx1 = any(idx == 1 for idx, _, _ in f_hits)
                p_idx1 = any(idx == 1 for idx, _, _ in p_hits)
                fp_idx1 = "f" if (f_idx1 and not p_idx1) else ("p" if (p_idx1 and not f_idx1) else "none")

                f_ge2 = any(idx >= 2 for idx, _, _ in f_hits)
                p_ge2 = any(idx >= 2 for idx, _, _ in p_hits)
                fp_ge2 = "f" if (f_ge2 and not p_ge2) else ("p" if (p_ge2 and not f_ge2) else "none")

                f_ge3 = any(idx >= 3 for idx, _, _ in f_hits)
                p_ge3 = any(idx >= 3 for idx, _, _ in p_hits)
                fp_ge3 = "f" if (f_ge3 and not p_ge3) else ("p" if (p_ge3 and not f_ge3) else "none")

                # Other words on the same line (strictly excluding w0 AND any word containing f or p)
                others = [w for w in ws[1:] if "f" not in w and "p" not in w]
                rest_qo = sum(1 for w in others if w.startswith("qo"))
                rest_o = sum(1 for w in others if w.startswith("o"))
                rest_ol = sum(1 for w in others if w.endswith("ol"))
                rest_n = len(others)
                rest_k = sum(1 for w in others if "k" in w and "t" not in w)
                rest_t = sum(1 for w in others if "t" in w and "k" not in w)
                rest_sh = sum(1 for w in others if "sh" in w and "ch" not in w)
                rest_ch = sum(1 for w in others if "ch" in w and "sh" not in w)

                rows.append({
                    "folio": p.name, "section": sec, "hand": hand, "oe": oe,
                    "para_idx": pi, "li": li, "plen": plen, "is_last": is_last,
                    "pos_b": pos_b, "w0": w0, "sec": s0, "w0_y": w0_y,
                    "words": ws,
                    "f_hits": f_hits, "p_hits": p_hits,
                    "fp_all": fp_all, "fp_idx1": fp_idx1, "fp_ge2": fp_ge2, "fp_ge3": fp_ge3,
                    "rest_qo": rest_qo, "rest_o": rest_o, "rest_ol": rest_ol, "rest_n": rest_n,
                    "rest_k": rest_k, "rest_t": rest_t, "rest_sh": rest_sh, "rest_ch": rest_ch,
                })
    return rows


def test_fp_w0_split(
    rows: list[dict],
    fp_key: str,
    strat_fn,
    label: str,
    n_perm: int = 500,
    seed: int = SEED + 303,
) -> dict[str, float]:
    """
    Compute `S2(f)% - S2(p)%` (and `S0(p)% - S0(f)%`) on `rows` where `sec in {S0, S1, S2}`,
    with exact within-stratum permutation of `fp` labels (`strat_fn(r)`).
    """
    rng = random.Random(seed)
    valid = [r for r in rows if r["sec"] in ("S0", "S1", "S2")]
    groups = collections.defaultdict(list)
    for i, r in enumerate(valid):
        groups[strat_fn(r)].append(i)

    def calc(fps: list[str]) -> tuple[int, int, float, float, float, float]:
        nf = np_ = f_s2 = p_s2 = f_s0 = p_s0 = 0
        for r, fp in zip(valid, fps):
            if fp == "f":
                nf += 1
                if r["sec"] == "S2":
                    f_s2 += 1
                elif r["sec"] == "S0":
                    f_s0 += 1
            elif fp == "p":
                np_ += 1
                if r["sec"] == "S2":
                    p_s2 += 1
                elif r["sec"] == "S0":
                    p_s0 += 1
        fs2 = 100.0 * f_s2 / nf if nf else float("nan")
        ps2 = 100.0 * p_s2 / np_ if np_ else float("nan")
        fs0 = 100.0 * f_s0 / nf if nf else float("nan")
        ps0 = 100.0 * p_s0 / np_ if np_ else float("nan")
        return nf, np_, fs2, ps2, fs0, ps0

    obs_fps = [r[fp_key] for r in valid]
    nf, np_, fs2, ps2, fs0, ps0 = calc(obs_fps)
    if nf == 0 or np_ == 0:
        print(f"  {label:<34} | N_f={nf:3d} N_p={np_:3d} | insufficient counts")
        return {"nf": nf, "np": np_, "diff_s2": 0.0, "p_hi": n_perm}
    diff_s2 = fs2 - ps2
    diff_s0 = ps0 - fs0

    null_d2 = []
    null_d0 = []
    sh_fps = list(obs_fps)
    for _ in range(n_perm):
        for idxs in groups.values():
            if len(idxs) > 1:
                vals = [obs_fps[i] for i in idxs]
                rng.shuffle(vals)
                for i, v in zip(idxs, vals):
                    sh_fps[i] = v
        _, _, nfs2, nps2, nfs0, nps0 = calc(sh_fps)
        null_d2.append(nfs2 - nps2)
        null_d0.append(nps0 - nfs0)

    p_hi_s2 = sum(1 for x in null_d2 if x >= diff_s2)
    p_hi_s0 = sum(1 for x in null_d0 if x >= diff_s0)
    mu2 = statistics.fmean(null_d2)
    print(
        f"  {label:<34} | Nf={nf:3d} Np={np_:3d} | S2: f={fs2:5.1f}% p={ps2:5.1f}% "
        f"d={diff_s2:+6.1f}pp (null {mu2:+5.1f} p={p_hi_s2:3d}/{n_perm}) | "
        f"S0: f={fs0:4.1f}% p={ps0:4.1f}% p={p_hi_s0:3d}/{n_perm}"
    )
    return {
        "nf": nf, "np": np_, "fs2": fs2, "ps2": ps2, "diff_s2": diff_s2,
        "null_d2": mu2, "p_hi": p_hi_s2, "p_hi_s0": p_hi_s0,
    }


def test_other_words_on_line(
    rows: list[dict],
    fp_key: str,
    strat_fn,
    label: str,
    n_perm: int = 500,
    seed: int = SEED + 404,
) -> None:
    rng = random.Random(seed)
    groups = collections.defaultdict(list)
    for i, r in enumerate(rows):
        groups[strat_fn(r)].append(i)
    obs_fps = [r[fp_key] for r in rows]

    def metrics(fps: list[str]) -> dict[str, float]:
        acc = {k: [0, 0, 0, 0, 0, 0, 0, 0] for k in ("f", "p")}
        for r, fp in zip(rows, fps):
            if fp in ("f", "p"):
                a = acc[fp]
                a[0] += r["rest_qo"]; a[1] += r["rest_o"]
                a[2] += r["rest_ol"]; a[3] += r["rest_n"]
                a[4] += r["rest_k"];  a[5] += r["rest_t"]
                a[6] += r["rest_sh"]; a[7] += r["rest_ch"]
        def ratio(num, den):
            return 100.0 * num / den if den else 0.0
        return {
            "qo": ratio(acc["f"][0], acc["f"][0] + acc["f"][1]) - ratio(acc["p"][0], acc["p"][0] + acc["p"][1]),
            "ol": ratio(acc["f"][2], acc["f"][3]) - ratio(acc["p"][2], acc["p"][3]),
            "kt": ratio(acc["f"][4], acc["f"][4] + acc["f"][5]) - ratio(acc["p"][4], acc["p"][4] + acc["p"][5]),
            "sh": ratio(acc["f"][6], acc["f"][6] + acc["f"][7]) - ratio(acc["p"][6], acc["p"][6] + acc["p"][7]),
            "f_qo": ratio(acc["f"][0], acc["f"][0] + acc["f"][1]),
            "p_qo": ratio(acc["p"][0], acc["p"][0] + acc["p"][1]),
            "f_ol": ratio(acc["f"][2], acc["f"][3]),
            "p_ol": ratio(acc["p"][2], acc["p"][3]),
            "f_kt": ratio(acc["f"][4], acc["f"][4] + acc["f"][5]),
            "p_kt": ratio(acc["p"][4], acc["p"][4] + acc["p"][5]),
            "f_sh": ratio(acc["f"][6], acc["f"][6] + acc["f"][7]),
            "p_sh": ratio(acc["p"][6], acc["p"][6] + acc["p"][7]),
        }

    obs = metrics(obs_fps)
    nulls = {k: [] for k in ("qo", "ol", "kt", "sh")}
    sh_fps = list(obs_fps)
    for _ in range(n_perm):
        for idxs in groups.values():
            if len(idxs) > 1:
                vals = [obs_fps[i] for i in idxs]
                rng.shuffle(vals)
                for i, v in zip(idxs, vals):
                    sh_fps[i] = v
        nm = metrics(sh_fps)
        for k in nulls:
            nulls[k].append(nm[k])

    print(f"  {label}:")
    for k, fk, pk, name in (
        ("qo", "f_qo", "p_qo", "rest qo/(qo+o)"),
        ("ol", "f_ol", "p_ol", "rest -ol rate "),
        ("kt", "f_kt", "p_kt", "rest k/(k+t)  "),
        ("sh", "f_sh", "p_sh", "rest sh/(sh+ch)"),
    ):
        d = obs[k]
        mu = statistics.fmean(nulls[k])
        p_hi = sum(1 for x in nulls[k] if x >= d)
        p_lo = sum(1 for x in nulls[k] if x <= d)
        print(
            f"    {name}: f={obs[fk]:5.1f}% vs p={obs[pk]:5.1f}% | d={d:+6.2f}pp "
            f"(null {mu:+5.2f}pp | p_hi={p_hi:3d} p_lo={p_lo:3d} / {n_perm})"
        )


class R2HalfWheelMachine:
    """
    Strictly reversible (`200/200` RT on authentic 15th-century Latin) `f57v` `R2` half-wheel
    state machine using the literal `ring2_row_68` from `data/f57v_wheel.json`.

    Verified directly from `f57v_wheel.json`:
      - Half 0 (`Q0..Q1`, places 0..33): slot 8 is `f` (`R2[8] = R2[25] = 'f'`).
      - Half 1 (`Q2..Q3`, places 34..67): slot 8 is `p` (`R2[42] = R2[59] = 'p'`).
      - Every other slot `0..16` (excluding 8) is IDENTICAL between the two 180-deg halves!

    Operation:
      - `w0` opens the line in sector `S2(qo)` -> locks half 0 (`f`-half) for the whole line;
        `w0` opens in sector `S0(ch/sh/y)` -> locks half 1 (`p`-half) for the whole line;
        `w0` opens in `S1(o/d)` -> neutral (half chosen by `(line_idx % 2)`).
      - Plaintext 17-letter input `x in 0..16` selects slot `x` on the active 180-deg half of `R2`,
        emitting a unique authentic Voynich word carrying `R2[half*34 + x]` (so `x == 8` emits an
        `f`-word in half 0 and a `p`-word in half 1 across ALL positions `idx = 1..n-1`!).
      - Decoder reads `w0` -> knows active half -> maps every word back to exact `x in 0..16` (`200/200` RT!).
    """

    def __init__(self) -> None:
        wh = harness.load_wheel()
        r2 = wh["ring2_row_68"]
        assert len(r2) == 68
        assert r2[8] == "f" and r2[25] == "f" and r2[42] == "p" and r2[59] == "p"
        # Verify slot 8 is the SOLE difference between half 0 (`0..33`) and half 1 (`34..67`)
        diffs = [i for i in range(34) if r2[i] != r2[i + 34]]
        assert diffs == [8, 25], f"Unexpected R2 half diffs: {diffs}"
        self.r2 = r2
        # Bijective authentic B words for slots 0..16 on half 0 (`f` at slot 8) and half 1 (`p` at slot 8)
        base_words = [
            "okedy", "olchedy", "daiin", "oraiin", "chedy", "shedy",
            "qokedy", "otam", "ofchedy", "qokeedy", "otedy", "saiin",
            "qokaiin", "cheol", "ytedy", "okeey", "shol",
        ]
        self.half0_words = list(base_words)
        self.half1_words = list(base_words)
        self.half1_words[8] = "opchedy"  # slot 8 flips `f -> p` on Q2-Q3!
        self.w0_half = {0: "qokain", 1: "chedy", 2: "otaiin"}
        self.inv0 = {w: i for i, w in enumerate(self.half0_words)}
        self.inv1 = {w: i for i, w in enumerate(self.half1_words)}

    def write_line(self, pts: list[int], half_mode: int, line_idx: int) -> list[str]:
        # `half_mode in {0 (S2 -> f-half), 1 (S0 -> p-half), 2 (S1 -> neutral)}`
        w0 = self.w0_half[half_mode]
        active_half = half_mode if half_mode in (0, 1) else (line_idx % 2)
        tbl = self.half0_words if active_half == 0 else self.half1_words
        return [w0] + [tbl[x] for x in pts]

    def read_line(self, words: list[str], line_idx: int) -> list[int]:
        w0 = words[0]
        if w0 == self.w0_half[0]:
            active_half = 0
        elif w0 == self.w0_half[1]:
            active_half = 1
        else:
            active_half = line_idx % 2
        inv = self.inv0 if active_half == 0 else self.inv1
        return [inv[w] for w in words[1:]]

    def verify_rt(self, lat17: list[int], n_msg: int = 200) -> None:
        ok = 0
        for i in range(n_msg):
            pts = lat17[i * 7 : i * 7 + 7]
            hm = i % 3
            ct = self.write_line(pts, hm, i)
            rec = self.read_line(ct, i)
            assert rec == pts, f"R2HalfWheel RT fail at {i}"
            ok += 1
        print(f"  R2HalfWheelMachine (literal f57v R2 Q0-Q1 vs Q2-Q3): {ok}/{n_msg} EXACT RT on 15th-c Latin!")

    def build_plants(self, real_rows: list[dict], lat17: list[int], seed: int = SEED + 505) -> dict[str, list[dict]]:
        rng = random.Random(seed)
        pos = 0
        n_lat = len(lat17)

        def next_pts(k: int) -> list[int]:
            nonlocal pos
            out = []
            for _ in range(k):
                if pos >= n_lat:
                    pos = 0
                out.append(lat17[pos])
                pos += 1
            return out

        plants: dict[str, list[dict]] = {
            "PLANT_R2_HALF": [],
            "PLANT_SEAM_IDX1_ONLY": [],
            "PLANT_LINEPOS_ONLY": [],
        }
        # Rare slot-8 trigger rate (~1/17 per word -> realistic ~4-6% per line if downsampled to match real N_f/N_p)
        for idx_r, r in enumerate(real_rows):
            L = len(r["words"])
            pts = next_pts(L - 1)

            # 1. PLANT_R2_HALF: literal R2 half-wheel (w0=S2 locks f-half across whole line; S0 locks p-half!)
            # Use authentic real line w0 sector & emit f/p via literal R2HalfWheelMachine at slot 8 (with 25% emission
            # so N_f, N_p stay realistic ~60-120 instead of 500, making calibration honest!)
            hm = 0 if r["sec"] == "S2" else (1 if r["sec"] == "S0" else 2)
            ct = self.write_line(pts, hm, idx_r)
            f_h, p_h = [], []
            for j, w in enumerate(ct[1:], start=1):
                if w == "ofchedy" and rng.random() < 0.25:
                    f_h.append((j, w, "O"))
                elif w == "opchedy" and rng.random() < 0.25:
                    p_h.append((j, w, "O"))
            pr1 = dict(r)
            pr1["fp_all"] = "f" if (f_h and not p_h) else ("p" if (p_h and not f_h) else "none")
            pr1["fp_idx1"] = "f" if (any(j == 1 for j, _, _ in f_h) and not any(j == 1 for j, _, _ in p_h)) else (
                "p" if (any(j == 1 for j, _, _ in p_h) and not any(j == 1 for j, _, _ in f_h)) else "none"
            )
            pr1["fp_ge2"] = "f" if (any(j >= 2 for j, _, _ in f_h) and not any(j >= 2 for j, _, _ in p_h)) else (
                "p" if (any(j >= 2 for j, _, _ in p_h) and not any(j >= 2 for j, _, _ in f_h)) else "none"
            )
            pr1["fp_ge3"] = "f" if (any(j >= 3 for j, _, _ in f_h) and not any(j >= 3 for j, _, _ in p_h)) else (
                "p" if (any(j >= 3 for j, _, _ in p_h) and not any(j >= 3 for j, _, _ in f_h)) else "none"
            )
            plants["PLANT_R2_HALF"].append(pr1)

            # 2. PLANT_SEAM_IDX1_ONLY: ONLY idx=1 couples to w0 (S2->f, S0->p), idx>=2 is independent!
            pr2 = dict(r)
            f2, p2 = [], []
            if r["sec"] == "S2" and rng.random() < 0.08:
                f2.append((1, "ofchedy", "O"))
            elif r["sec"] == "S0" and rng.random() < 0.08:
                p2.append((1, "opchedy", "O"))
            for j in range(2, L):
                rv = rng.random()
                if rv < 0.004:
                    f2.append((j, "ofchedy", "O"))
                elif rv < 0.012:
                    p2.append((j, "opchedy", "O"))
            pr2["fp_all"] = "f" if (f2 and not p2) else ("p" if (p2 and not f2) else "none")
            pr2["fp_idx1"] = "f" if (any(j == 1 for j, _, _ in f2) and not any(j == 1 for j, _, _ in p2)) else (
                "p" if (any(j == 1 for j, _, _ in p2) and not any(j == 1 for j, _, _ in f2)) else "none"
            )
            pr2["fp_ge2"] = "f" if (any(j >= 2 for j, _, _ in f2) and not any(j >= 2 for j, _, _ in p2)) else (
                "p" if (any(j >= 2 for j, _, _ in p2) and not any(j >= 2 for j, _, _ in f2)) else "none"
            )
            pr2["fp_ge3"] = "f" if (any(j >= 3 for j, _, _ in f2) and not any(j >= 3 for j, _, _ in p2)) else (
                "p" if (any(j >= 3 for j, _, _ in p2) and not any(j >= 3 for j, _, _ in f2)) else "none"
            )
            plants["PLANT_SEAM_IDX1_ONLY"].append(pr2)

            # 3. PLANT_LINEPOS_ONLY: p peaks on IDX1 (where S2 is rare), f peaks on IDX2 (where S2 jumps 4x)
            # Zero within-(folio, pos_b) coupling!
            pr3 = dict(r)
            pf_prob = 0.06 if r["pos_b"] == "IDX2" else 0.015
            pp_prob = 0.10 if r["pos_b"] == "IDX1" else 0.025
            rv = rng.random()
            fp3 = "f" if rv < pf_prob else ("p" if rv < pf_prob + pp_prob else "none")
            pr3["fp_all"] = fp3
            pr3["fp_idx1"] = fp3 if (fp3 != "none" and rng.random() < 0.30) else "none"
            pr3["fp_ge2"] = fp3 if (fp3 != "none" and pr3["fp_idx1"] == "none") else "none"
            pr3["fp_ge3"] = pr3["fp_ge2"]
            plants["PLANT_LINEPOS_ONLY"].append(pr3)

        return plants


# ======================================================================================
# MAIN
# ======================================================================================

def main() -> None:
    t0 = time.time()
    print("=== ASTROLAB LAB: PART 1 (DEMASK PARABURST) & PART 2 (FORENSIC R2 f-vs-p) ===")
    lat_words = load_latin_words(45000)
    lat17 = probes.load_latin_stream(40000)
    b_zl = load_b_paras_by_folio("zl")
    b_it = load_b_paras_by_folio("it")
    clean_67 = probes.load_clean_prose_67()
    print(f"Loaded {len(lat_words)} authentic 15th-c Latin words, {len(lat17)} folded-17 chars, "
          f"B_ZL={len(b_zl)} fols, B_IT={len(b_it)} fols, clean={list(clean_67.keys())}")

    # ------------------------------------------------------------------
    # PART 1: FORWARD REVERSIBLE STATE-VARIED P|M|E + INVERSE DE-MASKING
    # ------------------------------------------------------------------
    lab = StateVariedPMELab(b_zl, lat_words)
    lab.verify_all_rt(lat_words, n_msg=200)

    print("\n=== PART 1.1: 9-WALL SWEEP (REAL CURRIER B vs REVERSIBLE STATE-VARIED P|M|E PLANTS) ===")
    eval_9_walls(b_zl, "REAL_CURRIER_B_ZL", n_perm=25)
    eval_9_walls(b_it, "REAL_CURRIER_B_IT", n_perm=25)
    syn_corpora: dict[str, dict[str, list[list[list[str]]]]] = {}
    for mode in (
        "SEAM_ONLY",
        "H1_WORD_1TO1",
        "P_SEAM_PARITY",
        "PE_SEAM_PARITY",
        "MORPHEME_PME_REV",
        "STEM_SPLIT_REV",
        "SYL_STREAM_PME_REV",
    ):
        syn = lab.generate_corpus(b_zl, lat_words, mode, seed=SEED + 73)
        syn_corpora[mode] = syn
        eval_9_walls(syn, mode, n_perm=15)

    VIEWS = (
        "V0_EXACT",
        "V1_COLLAPSE_OQOY",
        "V2_STRIP_P",
        "V3_STRIP_E",
        "V4_CORE_ONLY",
        "V5_STRIP_PE_RARE",
    )
    print("\n=== PART 1.2: INVERSE 6-VIEW MORPHOLOGICAL DE-MASKING OF ParaBurst & XFolComp ===")
    print("  (60x matched within-folio paragraph-shuffled nulls per corpus; dPB = PB(view) - PB(V0_EXACT))")
    targets = [
        ("REAL_CURRIER_B_ZL", b_zl, True, 60),
        ("REAL_CURRIER_B_IT", b_it, True, 60),
        ("CLEAN_f66r_f85r1", clean_67, False, 200),
        ("SEAM_ONLY", syn_corpora["SEAM_ONLY"], True, 20),
        ("H1_WORD_1TO1", syn_corpora["H1_WORD_1TO1"], True, 20),
        ("P_SEAM_PARITY", syn_corpora["P_SEAM_PARITY"], True, 20),
        ("PE_SEAM_PARITY", syn_corpora["PE_SEAM_PARITY"], True, 20),
        ("MORPHEME_PME_REV", syn_corpora["MORPHEME_PME_REV"], True, 20),
        ("STEM_SPLIT_REV", syn_corpora["STEM_SPLIT_REV"], True, 20),
        ("SYL_STREAM_PME_REV", syn_corpora["SYL_STREAM_PME_REV"], True, 20),
    ]
    for name, corp, do_xf, n_p in targets:
        res = eval_view_paraburst_and_xfol(corp, VIEWS, n_perm_pb=n_p, n_perm_xf=8, seed=SEED + 211, compute_xfol=do_xf)
        print(f"\n  [{name}]")
        for v in VIEWS:
            r = res[v]
            xf_s = f"XFol={r['xfol_z']:+5.1f}" if do_xf else "XFol=  n/a"
            print(
                f"    {v:<17} | types={int(r['n_types']):4d} | PB={r['pb']:.3f}x (z={r['z']:+6.2f}, "
                f"obs={int(r['obs']):5d}/mu={r['mu']:6.1f}) | dPB={r['delta']:+.3f}x "
                f"(dz={r['d_z']:+5.2f}, p_hi={int(r['p_hi']):3d}/{int(r['n_perm'])}) | {xf_s}"
            )

    # Part 1.3: Decompose the `V4_CORE_ONLY` / `V5_STRIP_PE_RARE` jump on REAL B (ALL vs BODY-ONLY `pl[1:]`)
    print("\n=== PART 1.3: ANATOMY OF `V4_CORE_ONLY` BURST (ALL vs BODY-ONLY `pl[1:]`, 4-WAY SLOT SPLIT) ===")
    for rname, corp in (
        ("REAL_B_ZL_ALL", b_zl),
        ("REAL_B_ZL_BODY_ONLY", {f: [p[1:] for p in ps if len(p) > 1] for f, ps in b_zl.items()}),
        ("REAL_B_IT_ALL", b_it),
        ("REAL_B_IT_BODY_ONLY", {f: [p[1:] for p in ps if len(p) > 1] for f, ps in b_it.items()}),
        ("P_SEAM_PARITY", syn_corpora["P_SEAM_PARITY"]),
        ("PE_SEAM_PARITY", syn_corpora["PE_SEAM_PARITY"]),
        ("MORPHEME_PME_REV", syn_corpora["MORPHEME_PME_REV"]),
    ):
        # Compute V4_CORE_ONLY decomposed into: EXACT, DIFF_P_ONLY, DIFF_E_ONLY, DIFF_BOTH_PE
        all_raw = {w for ps in corp.values() for p in ps for ln in p for w in ln}
        pme_map = {w: morph_pme_split(w) for w in all_raw}
        core_map = {w: re.sub(r"e+", "e", pme_map[w][1]) for w in all_raw}
        cc = collections.Counter(core_map[w] for ps in corp.values() for p in ps for ln in p for w in ln if core_map[w])
        top30_c = {k for k, _ in cc.most_common(30)}
        keep_c = {k for k, cnt in cc.items() if k not in top30_c and cnt >= 2}

        def decomp_counts(f_dict, collect_top: bool = False):
            ex = dp = de = db = 0
            by_core = collections.Counter()
            for ps in f_dict.values():
                if len(ps) < 2:
                    continue
                for p in ps:
                    by_m = collections.defaultdict(list)
                    for ln in p:
                        for w in ln:
                            mc = core_map[w]
                            if mc in keep_c:
                                pr, _, en = pme_map[w]
                                by_m[mc].append((w, pr, en))
                    for mc, lst in by_m.items():
                        k = len(lst)
                        if k < 2:
                            continue
                        if collect_top:
                            by_core[mc] += k * (k - 1) // 2
                        for i in range(k):
                            w1, p1, e1 = lst[i]
                            for j in range(i + 1, k):
                                w2, p2, e2 = lst[j]
                                if w1 == w2:
                                    ex += 1
                                elif p1 != p2 and e1 == e2:
                                    dp += 1
                                elif p1 == p2 and e1 != e2:
                                    de += 1
                                else:
                                    db += 1
            return (ex, dp, de, db), by_core

        obs4, top_c = decomp_counts(corp, collect_top=True)
        rng_d = random.Random(SEED + 777)
        n4 = [[], [], [], []]
        for _ in range(40):
            sh_f = {}
            for fol, ps in corp.items():
                if len(ps) < 2:
                    continue
                fw = [w for p in ps for ln in p for w in ln]
                rng_d.shuffle(fw)
                idx = 0
                nps = []
                for p in ps:
                    L = sum(len(ln) for ln in p)
                    nps.append([fw[idx : idx + L]])
                    idx += L
                sh_f[fol] = nps
            c4, _ = decomp_counts(sh_f)
            for q in range(4):
                n4[q].append(c4[q])
        parts = []
        for q, nm in enumerate(("EXACT", "DIFF_P", "DIFF_E", "DIFF_PE")):
            mu = statistics.fmean(n4[q]) if n4[q] else 1.0
            sd = statistics.stdev(n4[q]) if len(n4[q]) > 1 else 0.0
            r_ = obs4[q] / max(1.0, mu)
            z_ = (obs4[q] - mu) / sd if sd > 0 else 0.0
            parts.append(f"{nm}={r_:.2f}x({obs4[q]}/{mu:.0f},z={z_:+.1f})")
        tot_o = sum(obs4)
        tot_m = sum(statistics.fmean(n4[q]) for q in range(4))
        print(f"  {rname:<20} | TOT={tot_o/max(1.0,tot_m):.3f}x ({tot_o}/{tot_m:.0f}) | " + " | ".join(parts))
        if rname in ("REAL_B_ZL_ALL", "REAL_B_ZL_BODY_ONLY"):
            print(f"    top-12 driving non-top30 cores ({rname}): {top_c.most_common(12)}")

    # ------------------------------------------------------------------
    # PART 2: FORENSIC AUDIT & REVERSIBLE R2 HALF-WHEEL MODEL
    # ------------------------------------------------------------------
    print("\n" + "=" * 92)
    print("=== PART 2: FORENSIC STRESS-TEST & REVERSIBLE R2 HALF-WHEEL (`r2-f-vs-p-splits-w0-sector`) ===")
    rows_zl = load_b_body_lines_forensic("zl")
    rows_it = load_b_body_lines_forensic("it")
    print(f"Loaded Currier B body lines (`pl[1:]`): ZL={len(rows_zl)}, IT={len(rows_it)}")

    # 2.1 Complete forensic line-by-line inventory of interior `f` lines in ZL
    f_lines_zl = [r for r in rows_zl if r["fp_all"] == "f"]
    print(f"\n--- COMPLETE INVENTORY OF INTERIOR `f` BODY LINES IN CURRIER B ZL (N={len(f_lines_zl)}) ---")
    for r in f_lines_zl:
        tag = "LAST" if r["is_last"] else f"L{r['li']}/{r['plen']}"
        hits_s = ", ".join(f"idx={idx}:{w}[{role}]" for idx, w, role in r["f_hits"])
        print(
            f"  {r['folio']:<6} {r['section']:<12} {r['hand']} {r['oe']:<4} {tag:<6} | "
            f"w0={r['w0']:<12} ({r['sec']}, -y={r['w0_y']}) | {hits_s}"
        )

    # 2.2 Reversible R2 half-wheel calibration (`PLANT_R2_HALF` + negative controls)
    print("\n--- PART 2.2: REVERSIBLE `f57v` R2 HALF-WHEEL CALIBRATION (200/200 RT) ---")
    r2_mach = R2HalfWheelMachine()
    r2_mach.verify_rt(lat17, n_msg=200)
    plants = r2_mach.build_plants(rows_zl, lat17, seed=SEED + 505)
    wfol_pos = lambda r: (r["folio"], r["pos_b"])
    wfol_only = lambda r: r["folio"]
    wfol_pos_wy = lambda r: (r["folio"], r["pos_b"], r["w0_y"])

    for pname in ("PLANT_R2_HALF", "PLANT_SEAM_IDX1_ONLY", "PLANT_LINEPOS_ONLY"):
        pr = plants[pname]
        print(f"\n  [{pname}] (WFOL_POS 500x):")
        test_fp_w0_split(pr, "fp_all", wfol_pos, "ALL idx>=1", n_perm=500)
        test_fp_w0_split(pr, "fp_idx1", wfol_pos, "IDX==1 ONLY (w0->w1 seam)", n_perm=500)
        test_fp_w0_split(pr, "fp_ge2", wfol_pos, "DEEP IDX>=2 ONLY", n_perm=500)
        test_fp_w0_split(pr, "fp_ge3", wfol_pos, "DEEP IDX>=3 ONLY", n_perm=500)
        test_fp_w0_split([r for r in pr if r["oe"] == "ODD"], "fp_ge2", wfol_pos, "ODD IDX>=2", n_perm=500)
        test_fp_w0_split([r for r in pr if r["oe"] == "EVEN"], "fp_ge2", wfol_pos, "BLIND EVEN IDX>=2", n_perm=500)

    # 2.3 Full real Currier B forensic audit (`ZL` & `IT`)
    for rname, rows in (("CURRIER B ZL", rows_zl), ("CURRIER B IT", rows_it)):
        print(f"\n--- PART 2.1 FORENSIC AUDIT: {rname} ---")
        no_last = [r for r in rows if not r["is_last"]]

        # A. Positional depth (`idx=1` seam vs `idx>=2` vs `idx>=3`) on `pl[1:]` and `pl[1:-1]`
        print("  [A] POSITIONAL DEPTH & LINE SCOPE (WFOL vs WFOL_POS vs WFOL_POS+w0_y, 500x):")
        test_fp_w0_split(rows, "fp_all", wfol_only, "pl[1:]   ALL idx>=1   (WFOL)", 500)
        test_fp_w0_split(rows, "fp_all", wfol_pos, "pl[1:]   ALL idx>=1   (WFOL_POS)", 500)
        test_fp_w0_split(no_last, "fp_all", wfol_pos, "pl[1:-1] ALL idx>=1   (WFOL_POS)", 500)
        test_fp_w0_split(rows, "fp_idx1", wfol_pos, "pl[1:]   IDX==1 ONLY  (WFOL_POS)", 500)
        test_fp_w0_split(rows, "fp_idx1", wfol_pos_wy, "pl[1:]   IDX==1 ONLY  (+w0_y)", 500)
        test_fp_w0_split(no_last, "fp_idx1", wfol_pos, "pl[1:-1] IDX==1 ONLY  (WFOL_POS)", 500)
        test_fp_w0_split(rows, "fp_ge2", wfol_pos, "pl[1:]   DEEP IDX>=2  (WFOL_POS)", 500)
        test_fp_w0_split(no_last, "fp_ge2", wfol_pos, "pl[1:-1] DEEP IDX>=2  (WFOL_POS)", 500)
        test_fp_w0_split(rows, "fp_ge3", wfol_pos, "pl[1:]   DEEP IDX>=3  (WFOL_POS)", 500)
        test_fp_w0_split(no_last, "fp_ge3", wfol_pos, "pl[1:-1] DEEP IDX>=3  (WFOL_POS)", 500)

        # Check E(w0) == '-y' rate & mean line length by w0 sector and by fp_ge2
        sec_wy = collections.defaultdict(lambda: [0, 0])
        for r in rows:
            if r["sec"] in ("S0", "S1", "S2"):
                sec_wy[r["sec"]][0] += r["w0_y"]
                sec_wy[r["sec"]][1] += 1
        print("  [A2] w0 ending `-y` rate by sector:",
              ", ".join(f"{s}={100*sec_wy[s][0]/max(1,sec_wy[s][1]):.1f}% ({sec_wy[s][0]}/{sec_wy[s][1]})"
                        for s in ("S0", "S1", "S2")))
        lens_f = [len(r["words"]) for r in rows if r["fp_ge2"] == "f" and r["sec"] in ("S0", "S1", "S2")]
        lens_p = [len(r["words"]) for r in rows if r["fp_ge2"] == "p" and r["sec"] in ("S0", "S1", "S2")]
        lens_n = [len(r["words"]) for r in rows if r["fp_ge2"] == "none" and r["sec"] in ("S0", "S1", "S2")]
        print(f"  [A3] mean line_len (idx>=2): f={statistics.fmean(lens_f):.2f}, p={statistics.fmean(lens_p):.2f}, none={statistics.fmean(lens_n):.2f}")

        # Separate f vs NONE and p vs NONE under WFOL_POS (500x) on idx>=2!
        rng_sep = random.Random(SEED + 909)
        valid_r = [r for r in rows if r["sec"] in ("S0", "S1", "S2")]
        grps_sep = collections.defaultdict(list)
        for i, r in enumerate(valid_r):
            grps_sep[wfol_pos(r)].append(i)
        obs_fp2 = [r["fp_ge2"] for r in valid_r]
        def calc_3way(fps):
            cnt = {k: [0, 0, 0] for k in ("f", "p", "none")}
            for r, fp in zip(valid_r, fps):
                cnt[fp][0] += (1 if r["sec"] == "S2" else 0)
                cnt[fp][1] += (1 if r["sec"] == "S0" else 0)
                cnt[fp][2] += 1
            f2 = 100.0 * cnt["f"][0] / max(1, cnt["f"][2])
            p2 = 100.0 * cnt["p"][0] / max(1, cnt["p"][2])
            n2 = 100.0 * cnt["none"][0] / max(1, cnt["none"][2])
            return f2 - n2, p2 - n2, f2, p2, n2
        ofn, opn, of2, op2, on2 = calc_3way(obs_fp2)
        fn_null, pn_null = [], []
        sh_f2 = list(obs_fp2)
        for _ in range(500):
            for idxs in grps_sep.values():
                if len(idxs) > 1:
                    vs = [obs_fp2[i] for i in idxs]
                    rng_sep.shuffle(vs)
                    for i, v in zip(idxs, vs):
                        sh_f2[i] = v
            a, b, _, _, _ = calc_3way(sh_f2)
            fn_null.append(a); pn_null.append(b)
        p_fn_hi = sum(1 for x in fn_null if x >= ofn)
        p_pn_lo = sum(1 for x in pn_null if x <= opn)
        print(
            f"  [A4] 3-WAY S2 DECOMP (idx>=2, WFOL_POS 500x): none={on2:.1f}% | "
            f"f={of2:.1f}% (f-none={ofn:+.1f}pp vs null {statistics.fmean(fn_null):+.1f} p_hi={p_fn_hi}/500) | "
            f"p={op2:.1f}% (p-none={opn:+.1f}pp vs null {statistics.fmean(pn_null):+.1f} p_lo={p_pn_lo}/500)"
        )

        # B. Section, NON-BALNEO pooled, Davis Hand, and ODD/EVEN stratification
        print("  [B] SECTION / NON-BALNEO / HAND / ODD-EVEN STRATIFICATION (WFOL_POS 500x):")
        for sec in ("HERBAL_B", "BALNEO", "PHARMA_COSMO", "STARS"):
            sub = [r for r in rows if r["section"] == sec]
            test_fp_w0_split(sub, "fp_all", wfol_pos, f"SEC={sec:<12} idx>=1", 500)
            test_fp_w0_split(sub, "fp_ge2", wfol_pos, f"SEC={sec:<12} idx>=2", 500)
        non_bal = [r for r in rows if r["section"] != "BALNEO"]
        test_fp_w0_split(non_bal, "fp_all", wfol_pos, "NON-BALNEO       idx>=1", 500)
        test_fp_w0_split(non_bal, "fp_ge2", wfol_pos, "NON-BALNEO       idx>=2", 500)
        for h in ("H2", "H3", "H4", "H5"):
            sub = [r for r in rows if r["hand"] == h]
            if sub:
                test_fp_w0_split(sub, "fp_all", wfol_pos, f"HAND={h:<11} idx>=1", 500)
                test_fp_w0_split(sub, "fp_ge2", wfol_pos, f"HAND={h:<11} idx>=2", 500)
        for oe in ("ODD", "EVEN"):
            sub = [r for r in rows if r["oe"] == oe]
            test_fp_w0_split(sub, "fp_all", wfol_pos, f"SPLIT={oe:<10} idx>=1", 500)
            test_fp_w0_split(sub, "fp_ge2", wfol_pos, f"SPLIT={oe:<10} idx>=2", 500)

        # C. Morphological role of the f/p word (BARE, CXH, O, QO, OTHER)
        print("  [C] MORPHOLOGICAL ROLE OF `f` vs `p` WORD (counts & S2% on idx>=1 and idx>=2):")
        for scope_name, min_idx in (("idx>=1", 1), ("idx==1", 1), ("idx>=2", 2)):
            role_f = collections.defaultdict(lambda: [0, 0])
            role_p = collections.defaultdict(lambda: [0, 0])
            for r in rows:
                if r["sec"] not in ("S0", "S1", "S2"):
                    continue
                is_s2 = 1 if r["sec"] == "S2" else 0
                for idx, _, role in r["f_hits"]:
                    ok = (idx == 1) if scope_name == "idx==1" else (idx >= min_idx)
                    if ok:
                        role_f[role][0] += is_s2; role_f[role][1] += 1
                for idx, _, role in r["p_hits"]:
                    ok = (idx == 1) if scope_name == "idx==1" else (idx >= min_idx)
                    if ok:
                        role_p[role][0] += is_s2; role_p[role][1] += 1
            parts = []
            for role in ("BARE", "CXH", "O", "QO", "OTHER"):
                fs, fn = role_f[role]
                ps_, pn = role_p[role]
                if fn or pn:
                    fstr = f"{fs}/{fn}({100*fs/fn:.0f}%)" if fn else "0/0"
                    pstr = f"{ps_}/{pn}({100*ps_/pn:.0f}%)" if pn else "0/0"
                    parts.append(f"{role}:f={fstr},p={pstr}")
            print(f"    {scope_name}: " + " | ".join(parts))

        # D. Other words on the same line (strictly excluding w0 and f/p word itself!)
        print("  [D] OTHER-WORDS-ON-LINE SHIFTS (excluding w0 & f/p word, WFOL_POS 500x):")
        test_other_words_on_line(rows, "fp_all", wfol_pos, f"{rname} pl[1:] idx>=1 (WFOL_POS)", 500)
        test_other_words_on_line(rows, "fp_ge2", wfol_pos, f"{rname} pl[1:] idx>=2 (WFOL_POS)", 500)

    print(f"\nDone in {time.time() - t0:.1f}s.")


if __name__ == "__main__":
    main()
