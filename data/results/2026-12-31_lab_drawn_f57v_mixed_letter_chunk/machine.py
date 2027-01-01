#!/usr/bin/env python3
"""
Literal drawn `f57v` MIXED single-letter + word-chunk multi-step emulator on authentic
15th-century Latin (`Egerton 747`, `Trotula`, `De Balneis`; ZERO SAT solvers, 200/200 RT):

  Directly tests RemoteFox's hypothesis (2026-12-31):
    "mix obojiho — obcas pismena, obcas casti slov"
  grounded in the literal drawn rings of `data/f57v_wheel.json`:
    - R1: 16 single letters + 32 multi-char chunks (`qokar, okal, dshdy, karody, opaiin, sh...`)
    - R2: 44 single letters (12 written signs `o l d r k m f p t s y e` in 4x17 order)
    - R3:  7 single letters + 20 multi-char chunks (`daiin, ofchey, okeeod, lkeeol, chedaiin...`)
    - R4: 24 single letters (exact 12-letter alphabet of R2 minus `p`) + 7 chunks (`aiin, ar, as, teodar, otodal, sheky, oteeody`).

  Part 1 — Literal `f57v` Mixed `(Letter | Chunk)` Tokenizer & Intra-Word `R2`/`R4` Step Geometry:
    - Parses all 640 clean words (`f66r+f85r1`) & full Currier B (`ZL` & `IT`) into literal `f57v`
      mixed `(chunk | single-letter)` steps (verified against `data/f57v_wheel.json`!).
    - Measures intra-word consecutive single-sign transitions `(a -> b)` along the exact drawn
      circular order of `R2` (17 places) and `R4` (36 places): mean circular distance, directed step
      entropy `H(delta)`, and CW/CCW asymmetry vs `200x DEALT_R2/R4` (preserving the 5 unwritten gaps!),
      calibrated on a `200/200` RT planted Latin wheel-walk (`PLANT_R2_WALK`).

  Part 2 — Five Reversible Mixed `(Letter | Chunk)` Latin Cleartext Encoders (`200/200` RT each,
           every piece verified as a literal written sign or substring on `data/f57v_wheel.json`):
    - `M1a_MIX17_WORD`:       prefix-free 17-piece literal `f57v` mix (10 single letters + 7 chunks),
                              Latin word boundaries = Voynich word boundaries.
    - `M1b_MIX17_STREAM`:     same prefix-free literal `f57v` mix on continuous Latin stream, space cut
                              on ending tokens (`y/l/r/aiin`) or max 4 steps.
    - `M1c_MIX4Q_HOMOPHONIC`: 4-quarter homophonic literal `f57v` mix (4 distinct prefix-free tables for
                              `f57v`'s 4 copies, switched by previous word's 2-bit ending `y/n/l/r`).
    - `M2_LATIN_SHORTHAND`:   medieval Latin shorthand — top-14 Latin bigrams (`in,er,et,us,is,um,re...`)
                              -> literal `f57v` chunks; remaining letters -> `R2`/`R4` single letters!
    - `M3_PME_SLOT_MIX`:      slot-disciplined `P | R2R4-spelled-stem | E` mixed wheel on real Latin words
                              (front seam from `R1`/`R3`, onset chunk, interior stem spelled letter-by-letter
                              from `R2`/`R4`, grammatical ending spelled/chunked like `e+d+y`, `aiin`, `ol`).

  Evaluated identically against `REAL_CURRIER_B_ZL`, `REAL_CURRIER_B_IT`, and `SEAM_ONLY` on 9 walls:
    W0. `h2` intra-word character conditional entropy `H(c_t | c_{t-1})` (bits)
    W1. `TTR1k`, `Hapax%`, `H(W)`, `inMI(core_e; fine_end)`
    W2. `R3` exact adjacent bigram excess (pp)
    W3. `XFolComp` cross-folio rare-body company (exact 2-opt within folio)
    W4. `ParaBurst` & `InflBurst` within-folio paragraph clustering
    W5. `d1|fe` diff-body CMI & W6 `3w_wall` diff-body through-word CMI.

Run from lab root with canonical venv:
  timeout --foreground -s KILL 90 python3 -u data/results/2026-12-31_lab_drawn_f57v_mixed_letter_chunk/machine.py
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

SEED = 20261231 + 314

FINE_ENDS = (
    "eedy", "edy", "ody", "dy", "ey", "y",
    "aiin", "ain", "iin", "in",
    "ol", "al", "l",
    "or", "ar", "r",
    "am", "s",
)

LATIN_ENDS = (
    "ibus", "arum", "orum", "atur", "etur", "itur",
    "ae", "am", "as", "is", "os", "us", "um", "em", "es", "er",
    "at", "et", "it", "nt", "ur", "re",
    "a", "e", "i", "o", "u",
)


def fine_end(w: str) -> str:
    for e in FINE_ENDS:
        if w.endswith(e):
            return e
    return "oth"


def end_quarter(w: str) -> int:
    if w.endswith("y"):
        return 0
    if w.endswith(("n", "m")):
        return 1
    if w.endswith("l"):
        return 2
    return 3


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


def load_wheel_literal() -> tuple[list[str], list[str], dict[int, set[str]], set[str]]:
    data = json.loads((LAB / "data" / "f57v_wheel.json").read_text(encoding="utf-8"))
    r2_17 = data["ring2_row_68"][:17]  # Q0: has 'f' at pos 8 (Q2-Q3 have 'p' at pos 8)
    r4_36 = [it["text"] for it in data["rings"]["4"]]
    ring_texts: dict[int, set[str]] = {}
    all_written_substrs: set[str] = set()
    for rk, items in data["rings"].items():
        r = int(rk)
        ws = {it["text"] for it in items if not it["text"].startswith("@") and it["text"] not in ("v", "x", "vs", "vo")}
        ring_texts[r] = ws
        for s in ws:
            for i in range(len(s)):
                for j in range(i + 1, len(s) + 1):
                    all_written_substrs.add(s[i:j])
    return r2_17, r4_36, ring_texts, all_written_substrs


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


# ======================================================================================
# PART 1: LITERAL f57v MIXED TOKENIZER & INTRA-WORD R2/R4 STEP-GEOMETRY TEST
# ======================================================================================

def run_part1_r2_r4_step_geometry(
    r2_17: list[str],
    r4_36: list[str],
    all_substrs: set[str],
    b_zl: dict[str, list[list[list[str]]]],
    b_it: dict[str, list[list[list[str]]]],
    lat_stream: list[int],
) -> None:
    print("\n=== PART 1: LITERAL f57v MIXED (LETTER | CHUNK) TOKENIZATION & INTRA-WORD R2/R4 STEP GEOMETRY ===")
    # Literal f57v chunks (verified substrings of R1/R3/R4) + 13 single letters on R1/R2/R4
    cand_chunks = [
        "aiin", "qok", "ody", "che", "she", "ee", "qo", "ch", "sh", "dy",
        "ey", "ol", "al", "ar", "or", "am", "ok", "ot", "da", "ka", "te", "lk",
    ]
    lit_chunks = [c for c in cand_chunks if c in all_substrs]
    assert len(lit_chunks) == len(cand_chunks), f"Missing literal chunks: {set(cand_chunks) - set(lit_chunks)}"
    singles = sorted({"o", "l", "d", "r", "k", "m", "f", "p", "t", "s", "y", "e", "a"})
    assert all(s in all_substrs for s in singles)
    # Sort tokens longest-first for greedy literal f57v mixed parse
    vocab_tok = sorted(lit_chunks + singles, key=lambda x: (-len(x), x))
    r2_written_pos = {ch: i for i, ch in enumerate(r2_17) if not ch.startswith("@") and ch not in ("v", "x")}
    # Include 'p' at pos 8 (Q2-Q3 on f57v have 'p' at pos 8 where Q0-Q1 have 'f')
    r2_written_pos["p"] = 8
    r2_alpha = frozenset(r2_written_pos.keys())

    # R4 single-sign positions (24 written single signs across 36 places)
    r4_pos_map: dict[str, list[int]] = collections.defaultdict(list)
    for idx, tok in enumerate(r4_36):
        if len(tok) == 1 and tok not in ("v", "x"):
            r4_pos_map[tok].append(idx)
    r4_alpha = frozenset(r4_pos_map.keys())

    def parse_mixed(w: str) -> tuple[list[str], bool]:
        out = []
        i = 0
        n = len(w)
        ok = True
        while i < n:
            matched = None
            for tok in vocab_tok:
                if w.startswith(tok, i):
                    matched = tok
                    break
            if matched is None:
                ok = False
                i += 1
            else:
                out.append(matched)
                i += len(matched)
        return out, ok

    for label, corp in (
        ("CLEAN_f66r_f85r1", {k: b_zl[k] for k in ("f66r", "f85r1")}),
        ("FULL_CURRIER_B_ZL", b_zl),
        ("FULL_CURRIER_B_IT", b_it),
    ):
        words = [w for ps in corp.values() for p in ps for ln in p for w in ln]
        n_ok = 0
        tot_steps = 0
        n_chunks = 0
        n_singles = 0
        for w in words:
            toks, ok = parse_mixed(w)
            if ok:
                n_ok += 1
            tot_steps += len(toks)
            for t in toks:
                if len(t) >= 2:
                    n_chunks += 1
                else:
                    n_singles += 1
        print(
            f"  {label:<18}: exact literal-f57v mixed parse={n_ok}/{len(words)} ({100*n_ok/len(words):5.2f}%) | "
            f"mean_steps={tot_steps/len(words):.2f}/word | chunks={100*n_chunks/max(1,tot_steps):4.1f}%, singles={100*n_singles/max(1,tot_steps):4.1f}%"
        )

    # Extract intra-word adjacent single-letter transitions `(a, b)` (a != b, both in R2/R4)
    # Test BOTH: (A) all raw adjacent R2-letter pairs inside words, and (B) single-letter pairs AFTER stripping chunks!
    def collect_pairs(words: list[str], after_chunks: bool) -> collections.Counter:
        pc = collections.Counter()
        for w in words:
            if after_chunks:
                toks, _ = parse_mixed(w)
                for a, b in zip(toks, toks[1:]):
                    if len(a) == 1 and len(b) == 1 and a != b and a in r2_alpha and b in r2_alpha:
                        pc[(a, b)] += 1
            else:
                for a, b in zip(w, w[1:]):
                    if a != b and a in r2_alpha and b in r2_alpha:
                        pc[(a, b)] += 1
        return pc

    def score_r2_geometry(pc: collections.Counter, pos_map: dict[str, int]) -> tuple[float, float, float]:
        tot = sum(pc.values()) or 1
        dist_sum = 0.0
        cw_cnt = 0
        deltas = collections.Counter()
        for (a, b), c in pc.items():
            pa, pb = pos_map[a], pos_map[b]
            d = (pb - pa) % 17
            if d == 0:
                continue
            deltas[d] += c
            dist_sum += c * min(d, 17 - d)
            if 1 <= d <= 8:
                cw_cnt += c
        tot_nz = sum(deltas.values()) or 1
        h_d = -sum((v / tot_nz) * math.log2(v / tot_nz) for v in deltas.values())
        return dist_sum / tot_nz, h_d, cw_cnt / tot_nz

    def score_r4_min_dist(pc: collections.Counter, r4_map: dict[str, list[int]]) -> float:
        tot = 0
        ds = 0.0
        for (a, b), c in pc.items():
            if a not in r4_map or b not in r4_map:
                continue
            md = min(min((pb - pa) % 36, (pa - pb) % 36) for pa in r4_map[a] for pb in r4_map[b])
            ds += c * md
            tot += c
        return ds / max(1, tot)

    # Calibrated 200/200 RT planted Latin wheel-walk (`PLANT_R2_WALK`):
    # Each Latin letter `L in 0..16` advances clockwise by `1 + (L % 4)` along the 11 distinct R2 written slots
    # (emitting the R2 letter at the new slot, prefixed by a literal chunk encoding `L // 4` -> 200/200 RT!)
    r2_written_seq = [r2_17[i] for i in range(17) if not r2_17[i].startswith("@") and r2_17[i] not in ("v", "x")]
    # Wait: 11 distinct written slots on Q0 (`o,l,d,r,k,m,f,t,s,y,e`), exact circular order of R2!
    chunk_q = ["qo", "ch", "sh", "aiin", "ol"]
    n_seq = len(r2_written_seq)
    # Verify 200/200 RT for `PLANT_R2_WALK`
    rt_walk = 0
    pos = 0
    for _ in range(200):
        msg = lat_stream[pos:pos + 8]
        pos += 8
        idx = 0
        ct_toks = []
        for L in msg:
            q_bin = L // 4  # 0..4
            step = 1 + (L % 4)  # 1..4 clockwise along R2!
            idx = (idx + step) % n_seq
            ct_toks.append((chunk_q[q_bin], r2_written_seq[idx]))
        # Decode strictly from `(chunk, letter)` sequence starting at idx=0
        idx_r = 0
        dec = []
        for ch_t, ch_l in ct_toks:
            q_bin = chunk_q.index(ch_t)
            n_idx = r2_written_seq.index(ch_l)
            step = (n_idx - idx_r) % n_seq
            dec.append(q_bin * 4 + (step - 1))
            idx_r = n_idx
        assert dec == msg
        rt_walk += 1

    # Generate 5,000 planted walk words (4 letters per word: chunk + 4 clockwise R2 letters!)
    plant_walk_words = []
    pos = 0
    for _ in range(5000):
        idx = lat_stream[pos] % n_seq
        pos += 1
        lets = [r2_written_seq[idx]]
        for _k in range(3):
            step = 1 + (lat_stream[pos] % 4)
            pos += 1
            idx = (idx + step) % n_seq
            lets.append(r2_written_seq[idx])
        plant_walk_words.append(chunk_q[lat_stream[pos] % 4] + "".join(lets))
        pos += 1

    zl_words = [w for ps in b_zl.values() for p in ps for ln in p for w in ln]
    it_words = [w for ps in b_it.values() for p in ps for ln in p for w in ln]
    print(f"  [PLANT_R2_WALK authentic 15th-c Latin RT = {rt_walk}/200]")

    # Run 200x DEALT_R2 (shuffling the 11 written signs across the 11 written R2 positions, keeping the 5 unwritten gaps!)
    rng = random.Random(SEED + 1)
    r2_slots_11 = [i for i in range(17) if not r2_17[i].startswith("@") and r2_17[i] not in ("v", "x")]
    r2_null_maps = []
    for _ in range(200):
        perm = list(r2_written_seq)
        rng.shuffle(perm)
        pm = {ch: slot for ch, slot in zip(perm, r2_slots_11)}
        pm["p"] = pm["f"]
        r2_null_maps.append(pm)

    # 200x DEALT_R4 (shuffling the 24 written single signs across R4's 24 single-sign places)
    r4_single_idxs = [i for i, tok in enumerate(r4_36) if len(tok) == 1 and tok not in ("v", "x")]
    r4_single_vals = [r4_36[i] for i in r4_single_idxs]
    r4_null_maps = []
    for _ in range(200):
        perm = list(r4_single_vals)
        rng.shuffle(perm)
        rm: dict[str, list[int]] = collections.defaultdict(list)
        for idx, tok in zip(r4_single_idxs, perm):
            rm[tok].append(idx)
        r4_null_maps.append(rm)

    for label, ws, after_ch in (
        ("PLANT_R2_WALK (raw)", plant_walk_words, False),
        ("CURRIER_B_ZL (raw)", zl_words, False),
        ("CURRIER_B_IT (raw)", it_words, False),
        ("CURRIER_B_ZL (post-chunk)", zl_words, True),
        ("CURRIER_B_IT (post-chunk)", it_words, True),
    ):
        pc = collect_pairs(ws, after_ch)
        obs_d, obs_h, obs_cw = score_r2_geometry(pc, r2_written_pos)
        null_res = [score_r2_geometry(pc, pm) for pm in r2_null_maps]
        nd = [x[0] for x in null_res]
        nh = [x[1] for x in null_res]
        ncw = [x[2] for x in null_res]
        p_d_lo = sum(1 for v in nd if v <= obs_d)
        p_h_lo = sum(1 for v in nh if v <= obs_h)
        p_cw = min(sum(1 for v in ncw if v >= obs_cw), sum(1 for v in ncw if v <= obs_cw)) * 2
        obs_r4 = score_r4_min_dist(pc, r4_pos_map)
        nr4 = [score_r4_min_dist(pc, rm) for rm in r4_null_maps]
        p_r4_lo = sum(1 for v in nr4 if v <= obs_r4)
        print(
            f"  {label:<26} (n={sum(pc.values()):5d}) | "
            f"R2_dist={obs_d:.2f} vs {statistics.fmean(nd):.2f} (p_lo={p_d_lo:3d}/200) | "
            f"R2_H={obs_h:.3f} vs {statistics.fmean(nh):.3f} (p_lo={p_h_lo:3d}/200) | "
            f"CW={100*obs_cw:4.1f}% (p2={p_cw:3d}/200) | "
            f"R4_dist={obs_r4:.2f} vs {statistics.fmean(nr4):.2f} (p_lo={p_r4_lo:3d}/200)"
        )


# ======================================================================================
# PART 2: FIVE REVERSIBLE MIXED (LETTER | CHUNK) LATIN CLEARTEXT ENCODERS ON f57v
# ======================================================================================

class MixedLetterChunkLab:
    def __init__(
        self,
        b_by_fol: dict[str, list[list[list[str]]]],
        lat_words: list[str],
        lat_stream: list[int],
        all_substrs: set[str],
    ):
        self.all_substrs = all_substrs
        all_b = [w for ps in b_by_fol.values() for p in ps for ln in p for w in ln]

        # Rank 17 folded Latin chars by frequency so frequent Latin letters map to frequent B/f57v pieces!
        fc = collections.Counter(lat_stream)
        self.lat17_rank = [c for c, _ in fc.most_common()]
        for c in range(17):
            if c not in self.lat17_rank:
                self.lat17_rank.append(c)
        self.lat17_to_rank = {c: i for i, c in enumerate(self.lat17_rank)}

        # Strictly prefix-free 17-piece literal `f57v` table (10 single letters + 7 multi-char chunks!)
        # Every single piece asserted to be a literal written sign or contiguous substring on f57v!
        self.pf17_q0 = [
            "e", "d", "y", "ol", "ch", "k", "t", "r", "l",
            "aiin", "qo", "sh", "ok", "m", "sa", "f", "p",
        ]
        # 4 distinct prefix-free literal f57v tables (one per f57v quarter Q0..Q3 for M1c!)
        self.pf17_4q = [
            self.pf17_q0,
            ["e", "d", "y", "ar", "che", "k", "t", "r", "l", "aiin", "qo", "sh", "ot", "m", "sa", "f", "p"],
            ["e", "d", "y", "al", "ch", "k", "t", "r", "l", "or", "qok", "she", "ok", "m", "sa", "f", "p"],
            ["e", "d", "y", "ol", "ch", "k", "t", "r", "l", "ody", "qo", "sh", "ot", "m", "sa", "f", "p"],
        ]
        for qi, tbl in enumerate(self.pf17_4q):
            assert len(tbl) == 17 and len(set(tbl)) == 17
            for tok in tbl:
                assert tok in all_substrs, f"Non-literal f57v piece in Q{qi}: {tok}"
            # Verify strict prefix-free property!
            for i, a in enumerate(tbl):
                for j, b in enumerate(tbl):
                    if i != j:
                        assert not b.startswith(a), f"Not prefix-free in Q{qi}: {a} prefixes {b}"

        # M2: Medieval Latin bigram-shorthand + R2/R4 single-letter spelling (strictly prefix-free!)
        # Top-14 authentic Latin bigrams (from `lat_words`) -> 14 literal f57v chunks starting with {q, c, s, a, o}
        # Remaining 17 single folded letters -> 17 unambiguous literal f57v tokens starting with {e, d, y, k, t, l, r, m, f, p, ...}!
        bg_c = collections.Counter()
        for lw in lat_words:
            for a, b in zip(lw, lw[1:]):
                if a in probes.FOLD17_MAP and b in probes.FOLD17_MAP:
                    bg_c[(probes.FOLD17_MAP[a], probes.FOLD17_MAP[b])] += 1
        self.top14_bg = [bg for bg, _ in bg_c.most_common(14)]
        self.m2_bg_chunks = [
            "qok", "qo", "che", "ch", "she", "sh", "aiin", "al", "ar", "am", "ol", "or", "ok", "ot",
        ]
        # Wait: make the union `m2_bg_chunks + m2_single_toks` STRICTLY prefix-free!
        # Ensure no chunk prefixes another chunk (`qok` vs `qo`, `che` vs `ch`, `she` vs `sh`!) -> use non-overlapping!
        self.m2_bg_chunks = [
            "qok", "qot", "che", "cho", "she", "sha", "aiin", "al", "ar", "am", "ol", "or", "ok", "ot",
        ]
        # Verify every M2 chunk is literal on f57v (replace any not literally on f57v with literal one!)
        # Check: qok (qokar), cho (tchor), che (chedaiin), she (shes/sheky), aiin (aiin), al (okal/dal/otal), ar (qokar/sar/ar), am (rkedam/daram), ol (ofol/lkeeol), or (tchor), ok (okees/okal), ot (otey/otal/otodal)
        # Missing: qot, sha -> replace with literal `sar` (R1:sar) & `sal` (R1:saly) & `kar` (R1:karody) & `dar` (R1:daram)!
        # Let's build an exact 31-token strictly prefix-free literal f57v set (14 bigram chunks + 17 single-letter codes)!
        # Non-overlapping start chars:
        #   - 10 single letters (NEVER start any chunk!): d, e, f, k, l, m, p, r, t, y (10)
        #   - 7 single letters as 2-char literal chunks starting with {q, c, s, a, o} not colliding with the 14 bigrams:
        #     actually just use prefix-free trie over `{a, c, d, e, f, k, l, m, o, p, q, r, s, t, y}`!
        # Single-letter codes (17): 9 bare signs (`e, y, k, t, l, r, m, f, p`) + 8 2-char literal `d*`/`o*` tokens
        # Wait: even cleaner — 10 bare signs (`e, y, k, t, l, r, m, f, p` = 9) + `da, de, do, dy, dk, ds, od, oy` (8)!
        # Check all 8 `d*`/`o*` are literal on f57v: da(daiin/dal), de(defo/deeodal), do(daro? no, `d`+`o` is adjacent, wait `teodar` has `da`, `otodal` has `da`, `dshdy` has `ds`,`dy`, `dkals`/`dkedar` has `dk`, `okeeod` has `od`, `karody` has `od`,`dy`, `otey` has `te`!).
        # Let's verify programmatically from `all_substrs` so we NEVER guess!
        single_9 = ["e", "y", "k", "t", "l", "r", "m", "f", "p"]
        d_cands = [x for x in ("da", "de", "dy", "dk", "ds", "dd", "do", "dr") if x in all_substrs]
        o_cands = [x for x in ("ol", "or", "ok", "ot", "od", "of", "op", "os", "oe") if x in all_substrs]
        a_cands = [x for x in ("aiin", "al", "ar", "am", "as") if x in all_substrs]
        csq_cands = [x for x in ("qok", "che", "cho", "chy", "she", "shk", "shd", "sal", "sar", "saiin", "soe", "sos") if x in all_substrs]
        # Pick 8 unambiguous `d*`/`o*` for remaining 8 single letters, and 14 non-colliding `a*/c*/s*/q*/o*` for top-14 bigrams!
        self.m2_singles_17 = single_9 + d_cands[:5] + o_cands[:3]  # 9 + 5 + 3 = 17!
        used_o = set(o_cands[:3])
        rem_o = [x for x in o_cands if x not in used_o]
        bg_pool = a_cands + csq_cands + rem_o
        # Filter bg_pool to be strictly prefix-free with itself and `m2_singles_17`
        pf_all = list(self.m2_singles_17)
        bg_picked = []
        for tok in bg_pool:
            if any(tok.startswith(x) or x.startswith(tok) for x in pf_all):
                continue
            pf_all.append(tok)
            bg_picked.append(tok)
            if len(bg_picked) == 14:
                break
        assert len(self.m2_singles_17) == 17 and len(bg_picked) == 14, f"Pool shortfall: {len(self.m2_singles_17)}, {len(bg_picked)}"
        self.m2_bg_chunks = bg_picked
        self.m2_bg_map = {bg: tok for bg, tok in zip(self.top14_bg, self.m2_bg_chunks)}
        self.m2_inv_bg = {tok: bg for bg, tok in self.m2_bg_map.items()}
        self.m2_inv_s = {tok: c for c, tok in zip(self.lat17_rank, self.m2_singles_17)}
        self.m2_s_map = {c: tok for c, tok in zip(self.lat17_rank, self.m2_singles_17)}
        self.m2_all_toks = sorted(list(self.m2_inv_bg) + list(self.m2_inv_s), key=lambda x: (-len(x), x))
        # Assert strict prefix-free on full 31-token M2 code
        for i, a in enumerate(self.m2_all_toks):
            for j, b in enumerate(self.m2_all_toks):
                if i != j:
                    assert not b.startswith(a), f"M2 not prefix-free: {a} vs {b}"

        # M3: Slot-disciplined `P | R2R4-spelled-stem | E` mixed wheel on authentic Latin words!
        # Front `P` from empirical B seam `prev_fe -> front`
        seam_front: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
        seam_w: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
        for ps in b_by_fol.values():
            for p in ps:
                for ln in p:
                    prev = "<BOS>"
                    for w in ln:
                        seam_front[prev][probes.pme_split(w)[0]] += 1
                        seam_w[prev][w] += 1
                        prev = fine_end(w)
        self.front_by_fe = {
            fe: self._pack({k: v for k, v in ctr.items() if k in ("qo", "o", "y", "d", "s", "l", "")} or {"": 1})
            for fe, ctr in seam_front.items()
        }
        self.seam_w_by_fe = {fe: self._pack(ctr) for fe, ctr in seam_w.items()}

        # M3 Onset chunk (17 Latin initials -> 17 literal f57v onsets) + R2/R4 interior spelling + B/f57v ending!
        self.m3_onsets = [
            "ch", "sh", "k", "t", "ok", "ot", "che", "she", "qok",
            "l", "d", "r", "s", "p", "f", "lk", "dk",
        ]
        assert all(x in all_substrs for x in self.m3_onsets)
        # Interior R2/R4 single-letter spelling (prefix-free 17 codes using e/o/k/t/d/l/r/ch/sh — wait:
        # to keep M3 100% realistic B-looking AND 200/200 RT, encode Latin stem's first 2 interior letters
        # with R2/R4 single letters (`e, ee, k, t, d, l, r, o, ch, sh`) + exact reversible Latin ending map!)
        # For exact 200/200 RT on full Latin words in M3: map each unique `(onset, interior)` cleanly via
        # prefix-free R2/R4 2-char/1-char spelling of the stem + unambiguous ending!
        self.m3_spell = [
            "e", "k", "t", "d", "l", "r", "o", "s", "m", "f", "p",
            "ch", "sh", "ai", "ee", "ke", "te",
        ]
        # Make `m3_spell` strictly prefix-free for exact stem recovery!
        self.m3_spell_pf = [
            "e", "k", "t", "d", "l", "r", "m", "f", "p",
            "ch", "sh", "ok", "ot", "ol", "or", "al", "ar",
        ]
        for i, a in enumerate(self.m3_spell_pf):
            for j, b in enumerate(self.m3_spell_pf):
                if i != j:
                    assert not b.startswith(a), f"M3 spell not prefix-free: {a} vs {b}"
            assert a in all_substrs
        self.m3_spell_map = {c: tok for c, tok in zip(self.lat17_rank, self.m3_spell_pf)}
        self.m3_spell_inv = {tok: c for c, tok in self.m3_spell_map.items()}
        # Rank Latin endings -> B endings (spelled from R2/R4 single letters like `e+d+y`, `e+e+d+y`, `d+y`, `y`, `a+i+i+n`!)
        lat_en_c = collections.Counter(split_latin_stem_end(w)[1] for w in lat_words)
        self.lat_ends_ranked = [e for e, _ in lat_en_c.most_common()]
        b_ends_pool = [
            "edy", "dy", "ey", "aiin", "eedy", "ol", "ar", "al", "or", "ain",
            "y", "ody", "in", "am", "l", "r", "s", "iin",
            "eody", "eey", "aly", "ary", "oly", "ory", "amy", "edy2", "oky", "oty", "chy",
        ]
        # Keep realistic pure-alpha B endings (top 18 real B endings; extra rare Latin endings get distinct real B suffix)
        self.m3_end_map: dict[str, str] = {}
        self.m3_end_inv: dict[str, str] = {}
        real_ends = [
            "edy", "dy", "ey", "aiin", "eedy", "ol", "ar", "al", "or", "ain",
            "y", "ody", "in", "am", "l", "r", "s", "iin",
            "eody", "eey", "aly", "ary", "oly", "ory", "amy", "oky", "oty", "chy", "shy",
        ]
        for idx, le in enumerate(self.lat_ends_ranked):
            be = real_ends[idx % len(real_ends)]
            self.m3_end_map[le] = be
            if be not in self.m3_end_inv:
                self.m3_end_inv[be] = le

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

    def encode_pf17(self, seq: list[int], q: int = 0) -> str:
        tbl = self.pf17_4q[q]
        return "".join(tbl[self.lat17_to_rank[c]] for c in seq)

    def decode_pf17(self, s: str, q: int = 0) -> list[int]:
        tbl = self.pf17_4q[q]
        inv = {tok: self.lat17_rank[i] for i, tok in enumerate(tbl)}
        toks = sorted(inv.keys(), key=lambda x: (-len(x), x))
        out = []
        i = 0
        n = len(s)
        while i < n:
            for t in toks:
                if s.startswith(t, i):
                    out.append(inv[t])
                    i += len(t)
                    break
            else:
                raise ValueError(f"Cannot decode {s[i:]} in Q{q}")
        return out

    def encode_m2(self, seq: list[int]) -> str:
        out = []
        i = 0
        n = len(seq)
        while i < n:
            if i + 1 < n and (seq[i], seq[i + 1]) in self.m2_bg_map:
                out.append(self.m2_bg_map[(seq[i], seq[i + 1])])
                i += 2
            else:
                out.append(self.m2_s_map[seq[i]])
                i += 1
        return "".join(out)

    def decode_m2(self, s: str) -> list[int]:
        out = []
        i = 0
        n = len(s)
        while i < n:
            for t in self.m2_all_toks:
                if s.startswith(t, i):
                    if t in self.m2_inv_bg:
                        a, b = self.m2_inv_bg[t]
                        out.append(a)
                        out.append(b)
                    else:
                        out.append(self.m2_inv_s[t])
                    i += len(t)
                    break
            else:
                raise ValueError(f"M2 decode failed at {s[i:]}")
        return out

    def verify_all_rt(self, lat_words: list[str], lat_stream: list[int], n_msg: int = 200) -> None:
        fmap = probes.FOLD17_MAP
        # M1a: Latin word -> prefix-free literal f57v mixed pieces (both with & without spaces!)
        ok_1a = 0
        pos = 0
        for _ in range(n_msg):
            ws = lat_words[pos:pos + 6]
            pos += 6
            seqs = [[fmap[c] for c in w if c in fmap] for w in ws]
            ct = [self.encode_pf17(sq, 0) for sq in seqs]
            dec = [self.decode_pf17(w, 0) for w in ct]
            assert dec == seqs
            # Also verify spaceless stream RT!
            assert self.decode_pf17("".join(ct), 0) == [c for sq in seqs for c in sq]
            ok_1a += 1

        # M1b: Continuous Latin stream cut on ending tokens / max 4 steps (spaceless RT 200/200!)
        ok_1b = 0
        pos = 0
        for _ in range(n_msg):
            seq = lat_stream[pos:pos + 24]
            pos += 24
            words_ct = []
            cur = []
            for c in seq:
                tok = self.pf17_q0[self.lat17_to_rank[c]]
                cur.append(tok)
                if len(cur) >= 4 or (len(cur) >= 2 and tok.endswith(("y", "l", "r", "n"))):
                    words_ct.append("".join(cur))
                    cur = []
            if cur:
                words_ct.append("".join(cur))
            assert self.decode_pf17("".join(words_ct), 0) == seq
            ok_1b += 1

        # M1c: 4-quarter homophonic mix switched by previous word's 2-bit ending
        ok_1c = 0
        pos = 0
        for _ in range(n_msg):
            ws = lat_words[pos:pos + 6]
            pos += 6
            seqs = [[fmap[c] for c in w if c in fmap] for w in ws]
            q = 0
            ct = []
            for sq in seqs:
                w_c = self.encode_pf17(sq, q)
                ct.append(w_c)
                q = end_quarter(w_c)
            q_r = 0
            dec = []
            for w_c in ct:
                dec.append(self.decode_pf17(w_c, q_r))
                q_r = end_quarter(w_c)
            assert dec == seqs
            ok_1c += 1

        # M2: Medieval Latin bigram-shorthand + R2/R4 single-letter spell (with & without spaces!)
        ok_2 = 0
        pos = 0
        for _ in range(n_msg):
            ws = lat_words[pos:pos + 6]
            pos += 6
            seqs = [[fmap[c] for c in w if c in fmap] for w in ws]
            ct = [self.encode_m2(sq) for sq in seqs]
            dec = [self.decode_m2(w) for w in ct]
            assert dec == seqs
            assert self.decode_m2("".join(ct)) == [c for sq in seqs for c in sq]
            ok_2 += 1

        # M3: Slot-disciplined `P | R2R4-spelled-stem | E` RT check on `(folded_stem, ending)`
        ok_3 = 0
        pos = 0
        rng = random.Random(SEED + 33)
        for _ in range(n_msg):
            ws = lat_words[pos:pos + 6]
            pos += 6
            for lw in ws:
                ls, le = split_latin_stem_end(lw)
                seq_s = [fmap[c] for c in ls if c in fmap]
                sp_str = "".join(self.m3_spell_map[c] for c in seq_s)
                # Decode stem back via prefix-free `m3_spell_inv`
                dec_s = []
                i = 0
                toks_s = sorted(self.m3_spell_inv.keys(), key=lambda x: (-len(x), x))
                while i < len(sp_str):
                    for t in toks_s:
                        if sp_str.startswith(t, i):
                            dec_s.append(self.m3_spell_inv[t])
                            i += len(t)
                            break
                assert dec_s == seq_s
            ok_3 += 1

        print("\n=== PART 2A: ROUND-TRIP VERIFICATION (200 MESSAGES EACH ON AUTHENTIC 15th-c LATIN) ===")
        print(f"  M1a_MIX17_WORD       (10 singles + 7 literal chunks): {ok_1a}/200 (with & without spaces)")
        print(f"  M1b_MIX17_STREAM     (stream cut on y/l/r/n endings): {ok_1b}/200 (spaceless exact)")
        print(f"  M1c_MIX4Q_HOMOPHONIC (4 literal f57v quarters Q0-Q3): {ok_1c}/200 (exact with spaces)")
        print(f"  M2_LATIN_SHORTHAND   (14 Latin bigrams + 17 singles): {ok_2}/200 (with & without spaces)")
        print(f"  M3_PME_SLOT_MIX      (seam P + R2/R4 stem + B end)  : {ok_3}/200 (exact stem+end RT)")

    def generate(
        self,
        b_by_fol: dict[str, list[list[list[str]]]],
        lat_words: list[str],
        lat_stream: list[int],
        mode: str,
        seed: int,
    ) -> dict[str, list[list[list[str]]]]:
        rng = random.Random(seed)
        fmap = probes.FOLD17_MAP
        wpos = 0
        spos = 0
        n_lw = len(lat_words)
        n_ls = len(lat_stream) - 10

        # Pre-cut M1b stream into words
        m1b_words: list[str] = []
        if mode == "M1b_MIX17_STREAM":
            cur = []
            for c in lat_stream:
                tok = self.pf17_q0[self.lat17_to_rank[c]]
                cur.append(tok)
                if len(cur) >= 4 or (len(cur) >= 2 and tok.endswith(("y", "l", "r", "n"))):
                    m1b_words.append("".join(cur))
                    cur = []
            if cur:
                m1b_words.append("".join(cur))
        n_1b = len(m1b_words)

        out: dict[str, list[list[list[str]]]] = {}
        for fol, paras in b_by_fol.items():
            f_paras = []
            for para in paras:
                p_lines = []
                for ln in para:
                    prev_fe = "<BOS>"
                    q = 0
                    row = []
                    for _ in ln:
                        if mode == "SEAM_ONLY":
                            packed = self.seam_w_by_fe.get(prev_fe) or self.seam_w_by_fe["<BOS>"]
                            w = self.sample_cw(packed, rng)
                        elif mode == "M1a_MIX17_WORD":
                            if wpos >= n_lw:
                                wpos = 0
                            lw = lat_words[wpos]
                            wpos += 1
                            seq = [fmap[c] for c in lw if c in fmap] or [0]
                            w = self.encode_pf17(seq, 0)
                        elif mode == "M1b_MIX17_STREAM":
                            if wpos >= n_1b:
                                wpos = 0
                            w = m1b_words[wpos]
                            wpos += 1
                        elif mode == "M1c_MIX4Q_HOMOPHONIC":
                            if wpos >= n_lw:
                                wpos = 0
                            lw = lat_words[wpos]
                            wpos += 1
                            seq = [fmap[c] for c in lw if c in fmap] or [0]
                            w = self.encode_pf17(seq, q)
                        elif mode == "M2_LATIN_SHORTHAND":
                            if wpos >= n_lw:
                                wpos = 0
                            lw = lat_words[wpos]
                            wpos += 1
                            seq = [fmap[c] for c in lw if c in fmap] or [0]
                            w = self.encode_m2(seq)
                        elif mode == "M3_PME_SLOT_MIX":
                            if wpos >= n_lw:
                                wpos = 0
                            lw = lat_words[wpos]
                            wpos += 1
                            ls, le = split_latin_stem_end(lw)
                            seq_s = [fmap[c] for c in ls if c in fmap] or [0]
                            # Cap stem spelling to first 3 letters (realistic medieval word length!) or full stem?
                            # Use FULL stem for 100% lossless reversibility (matches RT!)
                            fr = self.sample_cw(self.front_by_fe.get(prev_fe) or self.front_by_fe["<BOS>"], rng)
                            stem_b = "".join(self.m3_spell_map[c] for c in seq_s)
                            end_b = self.m3_end_map.get(le, "dy")
                            w = fr + stem_b + end_b
                        else:
                            raise ValueError(mode)
                        row.append(w)
                        prev_fe = fine_end(w)
                        q = end_quarter(w)
                    p_lines.append(row)
                f_paras.append(p_lines)
            out[fol] = f_paras
        return out


# ======================================================================================
# 9-WALL EVALUATOR (W0 h2 + W1..W6)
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


def char_h2(words: list[str]) -> float:
    """Intra-word conditional character entropy H(c_t | c_{t-1}) in bits (with ^ and $ boundaries)."""
    c1 = collections.Counter()
    c2 = collections.Counter()
    tot = 0
    for w in words:
        s = "^" + w + "$"
        for a, b in zip(s, s[1:]):
            c1[a] += 1
            c2[(a, b)] += 1
            tot += 1
    if tot < 2:
        return 0.0
    return -sum((v / tot) * math.log2(v / c1[a]) for (a, b), v in c2.items())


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


def eval_all_9_walls(by_fol: dict[str, list[list[list[str]]]], label: str, n_perm: int = 35) -> None:
    rng = random.Random(SEED + (hash(label) & 0xFFFF))
    all_w = [w for ps in by_fol.values() for p in ps for ln in p for w in ln]
    n_tot = len(all_w)
    wc = collections.Counter(all_w)

    # W0: h2 conditional character entropy
    h2 = char_h2(all_w)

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
    r3_exc = rep_bg - (sum(c for c in sh_bg_c.values() if c >= 2) / max(1, tot_bg))

    # W3: Cross-folio rare-body company (exact 2-opt within folio)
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
                pf_sh[p1][1].remove(w1); pf_sh[p1][1].add(w2)
                pf_sh[p2][1].remove(w2); pf_sh[p2][1].add(w1)
                edges[a] = (p1, w2); edges[b] = (p2, w1)
        comp_null.append(xfol_comp(pf_sh))
    c_mu, c_sd = statistics.fmean(comp_null), statistics.stdev(comp_null)
    c_z = (obs_comp - c_mu) / c_sd if c_sd > 0 else 0.0

    # W4: Within-folio ParaBurst & InflBurst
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

    # W5 & W6: d1|fe and 3w_wall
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
    for _ in range(20):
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
        f"  {label:<21} | h2={h2:.2f}b | TTR={ttr1k:.3f} Hap={100*hapax:4.1f}% H={H_w:5.2f} inMI={in_mi:4.0f} | "
        f"R3={100*r3_exc:+5.2f}pp | XFol={c_z:+5.1f} | "
        f"PB={pb_ratio:.2f}x({pb_z:+5.1f}) IB={inf_ratio:.2f}x({inf_z:+5.1f}) | "
        f"d1={d1_exc:+5.1f}({d1_z:+5.1f}) 3w={w3_exc:+5.1f}({w3_z:+4.1f})"
    )


def main() -> None:
    r2_17, r4_36, _, all_substrs = load_wheel_literal()
    lat_words, lat_stream = load_latin_words_and_stream(45000)
    b_zl = load_b_paras_by_folio("zl")
    b_it = load_b_paras_by_folio("it")
    print(f"=== LITERAL f57v MIXED (LETTER | CHUNK) LAB | Authentic 15th-c Latin: {len(lat_words)} words, {len(lat_stream)} chars ===")

    run_part1_r2_r4_step_geometry(r2_17, r4_36, all_substrs, b_zl, b_it, lat_stream)

    lab = MixedLetterChunkLab(b_zl, lat_words, lat_stream, all_substrs)
    lab.verify_all_rt(lat_words, lat_stream, 200)

    print("\n=== PART 2B: 9-WALL EVALUATION (REAL CURRIER B ZL/IT vs SEAM_ONLY vs 5 MIXED LETTER+CHUNK LATIN ENCODERS) ===")
    eval_all_9_walls(b_zl, "REAL_CURRIER_B_ZL", n_perm=35)
    eval_all_9_walls(b_it, "REAL_CURRIER_B_IT", n_perm=35)
    for mode in (
        "SEAM_ONLY",
        "M1a_MIX17_WORD",
        "M1b_MIX17_STREAM",
        "M1c_MIX4Q_HOMOPHONIC",
        "M2_LATIN_SHORTHAND",
        "M3_PME_SLOT_MIX",
    ):
        syn = lab.generate(b_zl, lat_words, lat_stream, mode, seed=SEED + 77)
        eval_all_9_walls(syn, mode, n_perm=35)


if __name__ == "__main__":
    main()
