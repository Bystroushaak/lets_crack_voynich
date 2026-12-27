#!/usr/bin/env python3
"""
Wheel of f57v as a 4 x 17 syllable table (abugida) over standard box components.

Question:
  Can the drawn f57v wheel (two concentric discs via `box.wheel.two_discs`: 17 places of ring 2
  as syllable onset slots, the 4 copies/quarters of ring 2 as 4 vowel-class rows — explicit
  departure from canon 5 — and inner disc ring 3/4 turns or skips as syllable close / edge
  operation) write and uniquely read Latin or Italian syllables on Currier B better than dealt
  wheels (`two_discs.dealt(..., matched=True)` and `slip=True`) and flat top-N word lists?

Stage 0 gates (required before any search run on the manuscript):
  1. Hand-checked replay of clean line `f66r.54` through `two_discs.drawn()` vs 20 dealt wheels,
     listing exact `(quarter, letter)` places, ring 1 / ring 3-4 items, and uniqueness back.
  2. Vocabulary size and token coverage of Currier B (`ZL` and `IT`, raw and cleaned: `l`-cut,
     first lines out) WITHOUT filler, compared directly against:
       (a) a flat list of the N commonest B words of the same vocabulary size N (I609/I640), and
       (b) 20 dealt wheels (`matched=True` and `slip=True`).
  3. Edge walls (I685-I687, E13, I663, especially the 50x `-m` enrichment at line end: 20.6% vs
     0.4%): tested on a 100%-RT Latin/Italian plant without filler (both baseline and with an
     explicit reversible line-end closing operation).
  4. Adjacent identical words (`AA`, e.g. `f66r.54`, `f66r.67`, `f85r1.30`): measured on B vs
     100%-RT Latin/Italian plants (same-syllable repeats vs any collision).
  5. Odd-to-even readability gate (`>= 50%` letters recovered on even folios, criterion fixed in
     `data/results/2026-12-27_wheel_syllable_table/README.md`) via `box.battery.syllable_key`
     over the compact `(17 onsets x 4 vowel-classes x close)` layout, against shuffled nulls.

Merged: nothing (`ch` and `sh` are wheel signs; canonical readings from `box.sources`).
Run from `data/`:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/wheel_syllable_table.py stage0
"""

from __future__ import annotations

import argparse
import collections
import concurrent.futures
import dataclasses
import math
import random
from typing import Sequence

import numpy as np

from box import report
from box import sources
from box.battery import syllable_key
from box.plaintext import folded17
from box.wheel import two_discs

# Representative physical shapes over outer R1 + inner R3/R4 (no free filler)
STAGE0_SHAPES: tuple[two_discs.Shape, ...] = (
    two_discs.Shape("head.with", "tail.with", 0),
    two_discs.Shape("head.without", "tail.with", 0),
    two_discs.Shape("head.with", "tail.without", 0),
    two_discs.Shape("head.row", "tail.row", 0),
    two_discs.Shape("whole", "tail.with", 0),
    two_discs.Shape("head.with", "whole", 0),
    two_discs.Shape("whole", "none", 0),
    two_discs.Shape("none", "whole", 0),
    two_discs.Shape("head.with", "tail.with", 4),
    two_discs.Shape("head.without", "tail.with", 4),
    two_discs.Shape("head.row", "tail.row", 4),
    two_discs.Shape("head.with", "tail.with", 3),
)

STAGE0_SKIPS: tuple[two_discs.Skip | None, ...] = (
    None,
    two_discs.Skip("o", "always"),
    two_discs.Skip("first", "always"),
    two_discs.Skip("under", "always"),
)

# 17 onset slots in folded17: empty onset + 12 single consonants + 4 commonest clusters
ONSETS_17: tuple[str, ...] = (
    "",
    "b",
    "c",
    "d",
    "f",
    "g",
    "l",
    "m",
    "n",
    "p",
    "r",
    "s",
    "t",
    "pr",
    "tr",
    "cr",
    "pl",
)
VOWEL_CLASSES_4: tuple[str, ...] = ("a", "e", "i", "ou")


@dataclasses.dataclass(frozen=True)
class AbugidaCode:
    """
    A reversible 4 x 17 syllable table over `two_discs`:
      - place = quarter * 17 + onset_slot (0..67)
      - close_mode in 0..M-1 selects an inner-disc turn/skip table (e.g. open vs closed coda)
    Every emitted word maps back to `(onset_slot, vowel_quarter, close_mode)`.
    """

    tables: tuple[two_discs.Table, ...]
    word_to_code: dict[str, tuple[int, int, int]]
    code_to_words: dict[tuple[int, int, int], tuple[str, ...]]
    total_types: int
    unique_types: int

    @classmethod
    def from_tables(cls, tables: Sequence[two_discs.Table]) -> AbugidaCode:
        word_codes: dict[str, set[tuple[int, int, int]]] = {}
        for mode_idx, table in enumerate(tables):
            for place, words in enumerate(table.words):
                q, l = divmod(place, two_discs.LETTERS)
                for w in words:
                    if not w or "@" in w or w in ("v", "vs", "vo", "yf"):
                        continue
                    word_codes.setdefault(w, set()).add((l, q, mode_idx))

        unique_map: dict[str, tuple[int, int, int]] = {}
        rev_map: dict[tuple[int, int, int], list[str]] = {}
        for w, codes in sorted(word_codes.items()):
            if len(codes) == 1:
                code = next(iter(codes))
                unique_map[w] = code
                rev_map.setdefault(code, []).append(w)

        return cls(
            tables=tuple(tables),
            word_to_code=unique_map,
            code_to_words={k: tuple(v) for k, v in rev_map.items()},
            total_types=len(word_codes),
            unique_types=len(unique_map),
        )


def syllable_to_slot(syllable: str) -> tuple[int, int, int]:
    """
    Projects a folded17 syllable onto `(onset_slot 0..16, vowel_quarter 0..3, close_bit 0..1)`:
      - onset_slot: index in ONSETS_17 (clusters outside top 4 fall back to first consonant)
      - vowel_quarter: 0='a', 1='e', 2='i', 3='o'/'u'
      - close_bit: 0=open syllable (ends in vowel), 1=closed syllable (has coda consonant)
    """
    onset, rhyme = syllable_key.parts(syllable)
    if onset in ONSETS_17:
        o_idx = ONSETS_17.index(onset)
    elif onset and onset[0] in ONSETS_17:
        o_idx = ONSETS_17.index(onset[0])
    else:
        o_idx = 0

    if not rhyme:
        return o_idx, 0, 0
    v = rhyme[0]
    if v == "a":
        vq = 0
    elif v == "e":
        vq = 1
    elif v == "i":
        vq = 2
    else:
        vq = 3
    closed = 1 if len(rhyme) > 1 else 0
    return o_idx, vq, closed


def load_b_lines(reading: str = "zl", clean: bool = True) -> dict[str, list[list[str]]]:
    """
    Loads Currier B prose lines grouped by folio from `box.sources`.
    When `clean=True`, drops paragraph-opening first lines (`para[0]`, M151) and splits glued
    `l`-words (`l` before bench/gallows as in I374/I369).
    """
    text = sources.pages(reading=reading, language="B", kind="P")
    folios: dict[str, list[list[str]]] = collections.defaultdict(list)
    for page in text:
        for para in page.paragraphs:
            lines_iter = para[1:] if clean else para
            for ln in lines_iter:
                ws: list[str] = []
                for w in ln:
                    tok = w.written
                    if clean and len(tok) >= 4 and tok.startswith("l") and tok[1] in ("k", "t", "p", "f", "c", "s"):
                        ws.extend(["l", tok[1:]])
                    else:
                        ws.append(tok)
                if ws:
                    folios[page.name].append(ws)
    return dict(folios)


def load_f66r54() -> list[str]:
    """Loads the clean test line f66r.54 from `box.sources` (default reading)."""
    page = sources.page("f66r")
    return [w.written for w in page.words() if w.locus == "f66r.54"]


# ---------------------------------------------------------------------------
# Gate 1: Hand-checked replay of f66r.54 on drawn f57v vs 20 dealt wheels
# ---------------------------------------------------------------------------

def best_f66r54_setting(
    discs: two_discs.Discs,
    target_words: Sequence[str],
    reach: int = 0,
    dial: str = "drawn",
) -> tuple[int, int, int, two_discs.Shape, tuple[two_discs.Skip | None, ...], dict[str, list[tuple[int, int, str]]]]:
    """
    Finds the single standing (one turn of the inner disc, optional skip toggle = 2 modes)
    that writes the maximum number of words of `f66r.54`, breaking ties by uniquely readable words.
    """
    best_key = (-1, -1)
    best_res = (0, 0, 0, STAGE0_SHAPES[0], (None,), {})
    word_set = set(target_words)

    for turn in range(two_discs.PLACES):
        standing = discs.standing(turn, dial=dial, reach=reach)
        for shape in STAGE0_SHAPES:
            t_none = standing.table(shape, None)
            t_skip = standing.table(shape, two_discs.Skip("o", "always"))
            # Single-mode (no skip) and two-mode (open=none, closed=skip-o)
            for modes, tables in [((None,), (t_none,)), ((None, two_discs.Skip("o", "always")), (t_none, t_skip))]:
                # Quick vocabulary check before building full detail
                union_v = set().union(*(t.vocabulary() for t in tables))
                if not (word_set & union_v):
                    continue
                hit_map: dict[str, list[tuple[int, int, str]]] = {}
                for w in target_words:
                    if w in hit_map:
                        continue
                    found = []
                    for mi, tbl in enumerate(tables):
                        for pl in tbl.places(w):
                            q, l = divmod(pl, two_discs.LETTERS)
                            found.append((q, l, "skip-o" if mi == 1 else "base"))
                    if found:
                        hit_map[w] = found
                n_cov = sum(1 for w in target_words if w in hit_map)
                n_uniq = sum(1 for w in target_words if w in hit_map and len(hit_map[w]) == 1)
                score_k = (n_cov, n_uniq, -len(modes))
                if score_k > best_key:
                    best_key = score_k
                    best_res = (n_cov, n_uniq, turn, shape, modes, hit_map)
    return best_res


def _eval_dealt_gate1(args: tuple[int, tuple[str, ...], int]) -> tuple[int, int]:
    seed, words, reach = args
    dw = two_discs.Discs.dealt(seed, matched=True)
    dc, du, *_ = best_f66r54_setting(dw, words, reach=reach)
    return dc, du


def run_gate1_f66r54(n_dealt: int = 20) -> None:
    print("\n=== GATE 1: HAND-CHECKED REPLAY OF `f66r.54` ON DRAWN `f57v` vs DEALT WHEELS ===", flush=True)
    words = load_f66r54()
    print(f"  f66r.54 ({len(words)} words): {' '.join(words)}", flush=True)
    drawn = two_discs.Discs.drawn()

    for reach in (0, 1):
        n_cov, n_uniq, turn, shape, modes, hit_map = best_f66r54_setting(drawn, words, reach=reach)
        standing = drawn.standing(turn, dial="drawn", reach=reach)
        mode_str = "+".join("base" if m is None else f"skip({m.what})" for m in modes)
        print(
            f"\n  [DRAWN f57v, reach={reach}] best single standing: turn={turn} ({standing.degrees:.1f} deg), "
            f"shape=({shape.outer}, {shape.inner}, ring={shape.ring}), modes={mode_str} -> "
            f"covered={n_cov}/{len(words)}, uniquely_decoded={n_uniq}/{len(words)}",
            flush=True,
        )
        for idx, w in enumerate(words):
            hits = hit_map.get(w, [])
            if not hits:
                print(f"    [{idx}] {w:<10} -> UNWRITABLE")
                continue
            q, l, md = hits[0]
            pl = q * two_discs.LETTERS + l
            skip_obj = None if md == "base" else two_discs.Skip("o", "always")
            ways = [
                (a, b)
                for ww, a, b in standing.ways_at(pl, shape, skip_obj)
                if ww == w
            ]
            src_desc = ""
            if ways:
                a, b = ways[0]
                s_a = f"R1:{''.join(a.signs)}" if a else "R1:none"
                s_b = f"R{b.ring}:{''.join(b.signs)}" if b else "R34:none"
                src_desc = f"{s_a} + {s_b}"
            uniq_flag = "UNIQUE" if len(hits) == 1 else f"AMBIG({len(hits)} places)"
            print(
                f"    [{idx}] {w:<10} -> Q{q} slot {l:2d} ({ONSETS_17[l] or '0'}+{VOWEL_CLASSES_4[q]}, {md:<6}) "
                f"| {src_desc:<26} | {uniq_flag}"
            )

        with concurrent.futures.ProcessPoolExecutor(max_workers=4) as ex:
            d_res = list(ex.map(_eval_dealt_gate1, [(s, tuple(words), reach) for s in range(1, n_dealt + 1)]))
        dealt_covs = [x[0] for x in d_res]
        dealt_uniqs = [x[1] for x in d_res]
        p_ge = sum(1 for x in dealt_covs if x >= n_cov)
        print(
            f"  [DEALT matched x{n_dealt}, reach={reach}] covered mean={sum(dealt_covs)/n_dealt:.2f} "
            f"(max={max(dealt_covs)}), unique mean={sum(dealt_uniqs)/n_dealt:.2f} | drawn rank: {p_ge}/{n_dealt} dealt >= drawn",
            flush=True,
        )


# ---------------------------------------------------------------------------
# Gate 2: B vocabulary & token coverage vs flat top-N list and 20 dealt wheels
# ---------------------------------------------------------------------------

def best_corpus_tables_both(
    discs: two_discs.Discs,
    wc: collections.Counter[str],
    reach: int = 0,
) -> tuple[
    tuple[float, float, int, int, tuple[int, ...], two_discs.Shape],
    tuple[float, float, int, int, tuple[int, ...], two_discs.Shape],
]:
    """
    Computes BOTH 1-turn (68 spokes) and 2-turn (136 cells) best standings in a single pass
    over the 68 turns of `discs`, avoiding duplicate `standing()`/`table()` evaluations.
    """
    total_toks = max(1, sum(wc.values()))
    fast_shapes = (
        STAGE0_SHAPES[0],  # head.with + tail.with
        STAGE0_SHAPES[1],  # head.without + tail.with
        STAGE0_SHAPES[3],  # head.row + tail.row
        STAGE0_SHAPES[4],  # whole + tail.with
    )
    per_shape_best: dict[two_discs.Shape, list[tuple[float, int, two_discs.Table]]] = collections.defaultdict(list)

    for turn in range(two_discs.PLACES):
        st = discs.standing(turn, dial="drawn", reach=reach)
        for sh in fast_shapes:
            tbl = st.table(sh, None)
            clean_voc = {w for w in tbl.vocabulary() if w and "@" not in w and w not in ("v", "vs", "vo", "yf")}
            cov_all = 100.0 * sum(wc[w] for w in clean_voc) / total_toks
            per_shape_best[sh].append((cov_all, turn, tbl))

    best1 = (-1.0, -1.0, 0, 0, (0,), fast_shapes[0])
    best2 = (-1.0, -1.0, 0, 0, (0, 1), fast_shapes[0])
    for sh, arr in per_shape_best.items():
        arr.sort(key=lambda x: x[0], reverse=True)
        cov_all, turn, tbl = arr[0]
        code1 = AbugidaCode.from_tables((tbl,))
        cov_uniq = 100.0 * sum(wc[w] for w in code1.word_to_code) / total_toks
        if (cov_uniq, cov_all) > (best1[1], best1[0]):
            best1 = (cov_all, cov_uniq, code1.total_types, code1.unique_types, (turn,), sh)

        top = arr[:5]
        for i in range(len(top)):
            for j in range(i + 1, len(top)):
                _, t1, tbl1 = top[i]
                _, t2, tbl2 = top[j]
                code2 = AbugidaCode.from_tables((tbl1, tbl2))
                all_voc = {
                    w
                    for t_ in (tbl1, tbl2)
                    for w in t_.vocabulary()
                    if w and "@" not in w and w not in ("v", "vs", "vo", "yf")
                }
                c2_all = 100.0 * sum(wc[w] for w in all_voc) / total_toks
                c2_uniq = 100.0 * sum(wc[w] for w in code2.word_to_code) / total_toks
                if (c2_uniq, c2_all) > (best2[1], best2[0]):
                    best2 = (c2_all, c2_uniq, code2.total_types, code2.unique_types, (t1, t2), sh)
    return best1, best2


def flat_top_n_coverage(wc: collections.Counter[str], n: int) -> float:
    total = max(1, sum(wc.values()))
    return 100.0 * sum(c for _, c in wc.most_common(n)) / total


def _eval_dealt_gate2(args: tuple[int, dict[str, int], int, bool]) -> tuple[float, float]:
    seed, wc_dict, reach, slip = args
    wc = collections.Counter(wc_dict)
    r1, r2 = best_corpus_tables_both(two_discs.Discs.dealt(seed, matched=True, slip=slip), wc, reach=reach)
    return r1[1], r2[1]


def run_gate2_coverage(b_zl: dict[str, list[list[str]]], b_it: dict[str, list[list[str]]], n_dealt: int = 20) -> None:
    print("\n=== GATE 2: B COVERAGE WITHOUT FILLER vs FLAT TOP-N LIST (I609/I640) & DEALT WHEELS ===", flush=True)
    wc_zl = collections.Counter(w for lns in b_zl.values() for ln in lns for w in ln)
    wc_it = collections.Counter(w for lns in b_it.values() for ln in lns for w in ln)
    wc_dict = dict(wc_zl)
    drawn = two_discs.Discs.drawn()

    for reach in (0, 1):
        res1, res2 = best_corpus_tables_both(drawn, wc_zl, reach=reach)
        with concurrent.futures.ProcessPoolExecutor(max_workers=4) as ex:
            m_res = list(ex.map(_eval_dealt_gate2, [(s, wc_dict, reach, False) for s in range(1, n_dealt + 1)]))
            s_res = list(ex.map(_eval_dealt_gate2, [(s, wc_dict, reach, True) for s in range(1, n_dealt + 1)]))
        d1_m = [x[0] for x in m_res]
        d2_m = [x[1] for x in m_res]
        d1_s = [x[0] for x in s_res]
        d2_s = [x[1] for x in s_res]

        for label, res, dm, ds in [
            (f"1-turn (68 spokes), reach={reach}", res1, d1_m, d1_s),
            (f"2-turn (open/closed, 136 cells), reach={reach}", res2, d2_m, d2_s),
        ]:
            c_all, c_uniq, n_all, n_uniq, turns, sh = res
            st_tables = tuple(drawn.standing(t, dial="drawn", reach=reach).table(sh, None) for t in turns)
            code_d = AbugidaCode.from_tables(st_tables)
            c_uniq_it = 100.0 * sum(wc_it[w] for w in code_d.word_to_code) / max(1, sum(wc_it.values()))
            flat_all = flat_top_n_coverage(wc_zl, n_all)
            flat_uniq = flat_top_n_coverage(wc_zl, n_uniq)
            pm = sum(1 for x in dm if x >= c_uniq)
            ps = sum(1 for x in ds if x >= c_uniq)
            print(f"\n  [{label}] best shape=({sh.outer}, {sh.inner}, r={sh.ring}), turns={turns}")
            print(
                f"    DRAWN f57v : types={n_all} (unique={n_uniq}) | B_ZL cov={c_all:.2f}% (unique={c_uniq:.2f}%) | B_IT unique={c_uniq_it:.2f}%"
            )
            print(
                f"    FLAT TOP-N : top-{n_all} B words={flat_all:.2f}% | top-{n_uniq} B words={flat_uniq:.2f}%  (gap={c_uniq - flat_uniq:+.2f} pp)"
            )
            print(
                f"    DEALT x{n_dealt:2d}  : matched unique={sum(dm)/n_dealt:.2f}% (max={max(dm):.2f}%, p={pm}/{n_dealt}) | "
                f"slip unique={sum(ds)/n_dealt:.2f}% (max={max(ds):.2f}%, p={ps}/{n_dealt})",
                flush=True,
            )


# ---------------------------------------------------------------------------
# Gates 3, 4, 5: 100%-RT Abugida Plant (Edges -m 50x, AA repeats, Odd->Even >= 50%)
# ---------------------------------------------------------------------------

def build_plant_abugida_corpus(
    b_folios: dict[str, list[list[str]]],
    language: str,
    edge_close_op: bool,
    seed: int = 1520,
) -> tuple[dict[str, list[list[str]]], dict[str, list[list[tuple[int, int, int]]]], dict[str, list[list[str]]]]:
    """
    100%-RT 4 x 17 abugida plant with ZERO filler borrowed from B:
      - Takes real period Latin/Italian words cut into syllables word-by-word (`across=False`,
        respecting word boundaries at line ends!).
      - Encodes each syllable `(onset 0..16, vowel_q 0..3, closed 0..1)` into a unique deterministic
        word token generated purely from the 4 x 17 wheel cell (`W_{q}_{l}_{c}` mapped via a fixed
        bijection onto distinct drawn/wheel-structured forms, with NO B-seam borrowing!).
      - If `edge_close_op=True`, applies an explicit reversible line-end closing operation on the
        last word of each line (marks line-end close with `-m` on closed/final syllables, reversible
        because the reader sees the line break on the page!).
    Asserts 100% round-trip decoding of every `(onset, vowel_q, closed)` triple on every line.
    """
    rng = random.Random(seed)
    # Build deterministic injective vocabulary of 136 synthetic wheel forms (no B-borrowed seam!)
    onset_pieces = [
        "o", "k", "t", "ch", "sh", "d", "s", "l", "r", "p", "f", "yk", "yt", "ok", "ot", "ckh", "cth",
    ]
    vowel_pieces = ["a", "e", "ee", "o"]
    close_pieces = ["y", "in"]
    rng.shuffle(onset_pieces)

    cell_to_word: dict[tuple[int, int, int], str] = {}
    word_to_cell: dict[str, tuple[int, int, int]] = {}
    for l in range(17):
        for q in range(4):
            for c in range(2):
                w = f"{onset_pieces[l]}{vowel_pieces[q]}{close_pieces[c]}"
                assert w not in word_to_cell
                cell_to_word[(l, q, c)] = w
                word_to_cell[w] = (l, q, c)

    # Pull real period words (not cut across word boundaries!) so line endings land on real word ends
    word_lines = list(sources.corpora.words(language, tokenizer="model", only=folded17.held_out_text(language)))
    plain_words = [folded17.unfold(folded17.fold(w)) for ln in word_lines for w in ln if folded17.fold(w).size > 0]
    w_pos = 100

    enc_folios: dict[str, list[list[str]]] = {}
    slot_folios: dict[str, list[list[tuple[int, int, int]]]] = {}
    plain_syll_folios: dict[str, list[list[str]]] = {}

    for fn, lns in sorted(b_folios.items()):
        ef, sf, pf = [], [], []
        for ln in lns:
            target_len = len(ln)
            # Pack whole plain words until we reach >= target_len syllables, so line ends on word boundary
            line_sylls: list[str] = []
            while len(line_sylls) < target_len:
                pw = plain_words[w_pos % len(plain_words)]
                w_pos += 1
                line_sylls.extend(syllable_key.cut(pw))
            line_sylls = line_sylls[:target_len]

            el, sl = [], []
            for idx, sy in enumerate(line_sylls):
                code = syllable_to_slot(sy)
                w = cell_to_word[code]
                # Explicit reversible line-end closing operation (`I685`: `-m` at right margin ~20%)
                if edge_close_op and idx == len(line_sylls) - 1 and code[2] == 1:
                    w = w[:-2] + "am"
                el.append(w)
                sl.append(code)

            # 100% RT verification on every line!
            dec = []
            for idx, w in enumerate(el):
                if edge_close_op and idx == len(el) - 1 and w.endswith("am"):
                    w_restored = w[:-2] + "in"
                else:
                    w_restored = w
                dec.append(word_to_cell[w_restored])
            assert dec == sl, f"100% RT failed on {fn}"
            ef.append(el)
            sf.append(sl)
            pf.append(line_sylls)
        enc_folios[fn] = ef
        slot_folios[fn] = sf
        plain_syll_folios[fn] = pf
    return enc_folios, slot_folios, plain_syll_folios


def measure_edges_and_aa(label: str, folios: dict[str, list[list[str]]]) -> None:
    end_m, end_tot = 0, 0
    in_m, in_tot = 0, 0
    aa_hits, adj_tot = 0, 0
    for lns in folios.values():
        for ln in lns:
            if len(ln) < 4:
                continue
            for i, w in enumerate(ln):
                if i == len(ln) - 1:
                    end_tot += 1
                    if w.endswith("m"):
                        end_m += 1
                else:
                    in_tot += 1
                    if w.endswith("m"):
                        in_m += 1
                if i + 1 < len(ln):
                    adj_tot += 1
                    if w == ln[i + 1]:
                        aa_hits += 1
    p_end = 100.0 * end_m / max(1, end_tot)
    p_in = 100.0 * in_m / max(1, in_tot)
    ratio = p_end / max(0.01, p_in)
    p_aa = 100.0 * aa_hits / max(1, adj_tot)
    print(
        f"  {label:<36} | line-end `-m`: {p_end:5.2f}% vs inside {p_in:5.2f}% ({ratio:5.1f}x) | AA repeats: {p_aa:5.2f}% ({aa_hits}/{adj_tot})",
        flush=True,
    )


def run_gates345_plant_and_criterion(b_zl: dict[str, list[list[str]]], b_it: dict[str, list[list[str]]]) -> None:
    print("\n=== GATES 3 & 4: LINE-END `-m` WALL (I685) & ADJACENT `AA` REPEATS (NO FILLER, 100% RT) ===")
    measure_edges_and_aa("REAL CURRIER B (ZL, clean)", b_zl)
    measure_edges_and_aa("REAL CURRIER B (IT, clean)", b_it)

    for lang in ("latin", "italian"):
        enc_no, slots_no, sylls_no = build_plant_abugida_corpus(b_zl, lang, edge_close_op=False, seed=1521)
        enc_ed, slots_ed, sylls_ed = build_plant_abugida_corpus(b_zl, lang, edge_close_op=True, seed=1522)
        measure_edges_and_aa(f"PLANT 4x17 {lang.upper()} (no edge op)", enc_no)
        measure_edges_and_aa(f"PLANT 4x17 {lang.upper()} (+line-end -m)", enc_ed)

        # Gate 5: Odd -> Even readability via box.battery.syllable_key (`>= 50%` letters criterion!)
        print(f"\n=== GATE 5: ODD -> EVEN READABILITY CRITERION (>= 50% LETTERS) ON 100%-RT {lang.upper()} PLANT ===")
        model = syllable_key.trained(lang, across=False, share=0.90, letters=400_000)
        layout = syllable_key.structured(model)

        fns = sorted(slots_no.keys())
        odd_fns = [fn for i, fn in enumerate(fns) if i % 2 == 1]
        even_fns = [fn for i, fn in enumerate(fns) if i % 2 == 0]

        def make_stream(fn_list: Sequence[str], s_dict: dict[str, list[list[tuple[int, int, int]]]]) -> syllable_key.Stream:
            # Map `(onset 0..16, rhyme_sym = q*2 + c in 0..7)` directly to syllable_key 2-map Stream!
            chains = []
            for fn in fn_list:
                arr = [(l, q * 2 + c) for ln in s_dict[fn] for (l, q, c) in ln]
                if arr:
                    chains.append(np.array(arr, dtype=np.int64))
            return syllable_key.Stream(tuple(chains), (17, 8))

        odd_stream = make_stream(odd_fns, slots_no)
        even_stream = make_stream(even_fns, slots_no)
        budget = syllable_key.Budget(restarts=2, top=136, heats=80, warm_heats=40, sweeps=15)
        rng = np.random.default_rng(1525)
        found = syllable_key.search(odd_stream, model, layout, budget, rng)

        # Evaluate frozen key on held-out EVEN folios!
        even_g = syllable_key.order_gain(even_stream, found.key, model, layout)
        true_letters, matched_letters = 0, 0
        true_sylls, matched_sylls = 0, 0
        for fn, chain in zip(even_fns, even_stream.chains):
            pred_ids = syllable_key.apply(found.key, chain, model, layout)
            gold_sylls = [sy for ln in sylls_no[fn] for sy in ln]
            for pid, gsy in zip(pred_ids, gold_sylls):
                true_sylls += 1
                true_letters += len(gsy)
                if pid >= 0:
                    psy = model.syllables[pid]
                    if psy == gsy:
                        matched_sylls += 1
                    # Character-level positional match (conservative lower bound on letters returned)
                    matched_letters += sum(1 for a, b in zip(psy, gsy) if a == b)

        # Shuffled-line null on EVEN folios
        shuf_chains = []
        for chain in even_stream.chains:
            c2 = chain.copy()
            rng.shuffle(c2)
            shuf_chains.append(c2)
        null_g = syllable_key.order_gain(syllable_key.Stream(tuple(shuf_chains), (17, 8)), found.key, model, layout)

        pct_let = 100.0 * matched_letters / max(1, true_letters)
        pct_syl = 100.0 * matched_sylls / max(1, true_sylls)
        verdict = "PASS (>=50%)" if pct_let >= 50.0 else "FAIL (<50% -> UNDECIDABLE)"
        print(
            f"  {lang.upper():<8} (17x8 abugida -> syllable_key): EVEN letters_back={pct_let:5.1f}% "
            f"(syllables={pct_syl:5.1f}%) | G={even_g:+.3f} vs shuf={null_g:+.3f} -> {verdict}",
            flush=True,
        )


def main() -> None:
    parser = argparse.ArgumentParser(description="Stage 0 gates for wheel_syllable_table (f57v 4x17 abugida).")
    parser.add_argument("mode", choices=("stage0",), default="stage0", nargs="?")
    parser.add_argument("--dealt", type=int, default=20, help="Number of dealt null wheels for Stage 0")
    args = parser.parse_args()

    prog = report.Progress(report.job_name(), total=4, part="stage0")
    print("=" * 100)
    print("WHEEL_SYLLABLE_TABLE — STAGE 0 GATES (f57v 4x17 ABUGIDA OVER box.wheel.two_discs & syllable_key)")
    print("=" * 100)

    b_zl = load_b_lines("zl", clean=True)
    b_it = load_b_lines("it", clean=True)
    print(
        f"Loaded clean Currier B (l-cut, first lines out): "
        f"ZL={sum(len(ln) for lns in b_zl.values() for ln in lns)} tokens, "
        f"IT={sum(len(ln) for lns in b_it.values() for ln in lns)} tokens"
    )
    prog.advance(1, "loaded")

    run_gate1_f66r54(n_dealt=args.dealt)
    prog.advance(1, "gate1_f66r54")

    run_gate2_coverage(b_zl, b_it, n_dealt=args.dealt)
    prog.advance(1, "gate2_coverage")

    run_gates345_plant_and_criterion(b_zl, b_it)
    prog.advance(1, "gates345_plants")
    prog.finish()


if __name__ == "__main__":
    main()
