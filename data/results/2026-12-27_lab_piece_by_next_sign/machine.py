"""
Test the TABLE.toml cell `piece-by-next-sign` (pointer 3, input 1: o->q, k->qo, else qok)
on clean anchors f66r/f85r1, planted texts from Frame.write, and Currier B (ZL + IT)
against plain qok/qo/q, o->q only, all 110 pairs of next-sign triggers, and dealt tables.
"""

from __future__ import annotations

import random
import statistics
from collections import Counter
from dataclasses import replace
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(ROOT))

import harness
import table

SEED = 20261227
POINTERS = 4
INPUTS = 17


def verify_round_trip(frame: table.Frame, rng: random.Random, n_msg: int = 200) -> tuple[int, int]:
    unique = 0
    for _ in range(n_msg):
        groups = [tuple(rng.randint(1, INPUTS) for _ in range(rng.randint(1, 3))) for _ in range(3)]
        start = rng.randint(1, POINTERS)
        words = table.text_of(frame.write(start, groups)).split()
        ways, found = frame.read(words)
        assert ways >= 1
        assert table.text_of(frame.write(*found)).split() == words
        if ways == 1:
            assert found == (start, groups)
            unique += 1
    return n_msg, unique


def load_prose_words(edition: str) -> Counter[str]:
    data = harness.load_b(edition)
    counts: Counter[str] = Counter()
    for paragraphs in data.values():
        for para in paragraphs:
            for line in para:
                for w in line.words:
                    if w and w.isalpha():
                        counts[w] += 1
    return counts


def writable_counts(frame: table.Frame, word_counts: Counter[str], subset: list[str] | None = None) -> tuple[int, int]:
    keys = subset if subset is not None else list(word_counts.keys())
    toks = 0
    types = 0
    for w in keys:
        if frame.read([w])[0] > 0:
            types += 1
            toks += word_counts[w]
    return toks, types


def make_plant_q_words(frame: table.Frame, rng: random.Random, n_words: int = 600) -> Counter[str]:
    counts: Counter[str] = Counter()
    for _ in range(n_words):
        length = rng.randint(2, 4)
        grp = (1,) + tuple(rng.randint(1, INPUTS) for _ in range(length - 1))
        w = table.text_of(frame.write(3, [grp]))
        counts[w] += 1
    return counts


def dealt_table_frame(base: table.Frame, rng: random.Random) -> table.Frame:
    """
    Permute all pieces within each column (input 1..17) across the 4 pointers, keeping P3:1 = qok
    fixed so piece-by-next-sign still applies at the same cell with the same piece inventory.
    """
    cols = [[base.pieces[p][i] for p in range(POINTERS)] for i in range(INPUTS)]
    # Column 0 has P3:1 = qok; permute the other 3 pointers in col 0, and all 4 in cols 1..16
    other0 = [cols[0][0], cols[0][1], cols[0][3]]
    rng.shuffle(other0)
    cols[0] = [other0[0], other0[1], cols[0][2], other0[2]]
    for i in range(1, INPUTS):
        rng.shuffle(cols[i])
    rows = tuple(tuple(cols[i][p] for i in range(INPUTS)) for p in range(POINTERS))
    return replace(base, pieces=rows)


def with_p31(frame: table.Frame, piece: str) -> table.Frame:
    rows = list(frame.pieces)
    row3 = list(rows[2])
    row3[0] = piece
    rows[2] = tuple(row3)
    return replace(frame, pieces=tuple(rows), chosen=(), otherwise=piece)


def main() -> None:
    rng = random.Random(SEED)
    tbl = table.loaded_table()
    f_on = table.Frame.from_table(tbl)

    variants = {
        "ON (o->q, k->qo, qok)": f_on,
        "o->q only (else qok) ": replace(f_on, chosen=(("o", "q"),), otherwise="qok"),
        "k->qo only (else qok)": replace(f_on, chosen=(("k", "qo"),), otherwise="qok"),
        "plain qok            ": with_p31(f_on, "qok"),
        "plain qo             ": with_p31(f_on, "qo"),
        "plain q              ": with_p31(f_on, "q"),
    }

    print("=== 1. ROUND-TRIP VERIFICATION ===")
    for name, fr in variants.items():
        n_msg, uniq = verify_round_trip(fr, rng, 200)
        print(f"  {name}: {n_msg}/{n_msg} round-trip OK ({uniq} unique)")

    print("\n=== 2. CLEAN PAGES (f66r + f85r1) ANCHOR BREAKDOWN ===")
    clean_words: list[tuple[str, str]] = []
    for page in ("f66r", "f85r1"):
        for line in harness.load_clean(page):
            if len(line.words) < 3:
                continue
            for w in table.readings_of(line.raw_text)[0]:
                clean_words.append((line.locus, w))
    clean_counts = Counter(w for _, w in clean_words)
    clean_q_types = [w for w in clean_counts if "q" in w]

    for name, fr in variants.items():
        toks, types = writable_counts(fr, clean_counts)
        q_toks, q_types = writable_counts(fr, clean_counts, clean_q_types)
        print(f"  {name}: all={toks}/{len(clean_words)} ({types} types), q-words={q_toks}/{sum(clean_counts[w] for w in clean_q_types)} ({q_types}/{len(clean_q_types)} types)")

    # Check if `k->qo` branch adds ANY word over `o->q only` on clean pages or Currier B
    f_o_only = variants["o->q only (else qok) "]
    f_qok = variants["plain qok            "]
    f_q = variants["plain q              "]
    clean_need_o = sorted(set((loc, w) for loc, w in clean_words if f_o_only.read([w])[0] > 0 and f_qok.read([w])[0] == 0))
    clean_need_k = sorted(set((loc, w) for loc, w in clean_words if f_on.read([w])[0] > 0 and f_o_only.read([w])[0] == 0))
    clean_need_qok = sorted(set((loc, w) for loc, w in clean_words if f_on.read([w])[0] > 0 and f_q.read([w])[0] == 0))
    clean_refute = sorted(set((loc, w) for loc, w in clean_words if f_on.read([w])[0] == 0 and f_q.read([w])[0] > 0))
    print(f"  Need o->q (vs plain qok): {len(clean_need_o)} loci, e.g. {clean_need_o[:8]}")
    print(f"  Need k->qo (vs o->q only): {len(clean_need_k)} loci: {clean_need_k}")
    print(f"  Need qok else (vs plain q): {len(clean_need_qok)} loci, e.g. {clean_need_qok[:8]}")
    print(f"  Plain q writes but ON forbids: {clean_refute}")

    print("\n=== 3. PLANT CALIBRATION (600 words from P3:1 under piece-by-next-sign) ===")
    plant_counts = make_plant_q_words(f_on, rng, 600)
    p2_firsts = sorted({piece[0] for piece in f_on.pieces[1]})
    plant_keys = list(plant_counts.keys())
    plant_on_tok, _ = writable_counts(f_on, plant_counts, plant_keys)
    plant_qok_tok, _ = writable_counts(f_qok, plant_counts, plant_keys)
    plant_q_tok, _ = writable_counts(f_q, plant_counts, plant_keys)
    plant_better = 0
    plant_equal = 0
    for c1 in p2_firsts:
        for c2 in p2_firsts:
            if c1 == c2:
                continue
            fr = replace(f_on, chosen=((c1, "q"), (c2, "qo")), otherwise="qok")
            tok, _ = writable_counts(fr, plant_counts, plant_keys)
            if tok > plant_on_tok:
                plant_better += 1
            elif tok == plant_on_tok:
                plant_equal += 1
    print(f"  PLANT_PBNS: ON={plant_on_tok}/600, plain_qok={plant_qok_tok}/600, plain_q={plant_q_tok}/600")
    print(f"  PLANT_PBNS vs 110 (c1->q, c2->qo) pairs: better={plant_better}, equal={plant_equal} (incl. self)")

    print("\n=== 4. CURRIER B (ZL & IT, PROSE P*): VARIANTS & ALL 110 (c1->q, c2->qo) PAIRS ===")
    for edition in ("zl", "it"):
        counts = load_prose_words(edition)
        q_keys = [w for w in counts if "q" in w]
        q_total = sum(counts[w] for w in q_keys)
        print(f"  --- Currier B ({edition.upper()}), q-tokens={q_total}, q-types={len(q_keys)} ---")
        for name, fr in variants.items():
            tok, typ = writable_counts(fr, counts, q_keys)
            print(f"    {name}: q-tokens={tok}/{q_total} ({100*tok/q_total:.2f}%), q-types={typ}/{len(q_keys)}")

        # Exact words that require k->qo over o->q only
        need_k = [(w, counts[w]) for w in q_keys if f_on.read([w])[0] > 0 and f_o_only.read([w])[0] == 0]
        print(f"    Words needing k->qo over o->q only: {len(need_k)} types ({sum(c for _, c in need_k)} tokens): {sorted(need_k, key=lambda x: -x[1])[:8]}")

        # All 110 pairs
        on_tok, on_typ = writable_counts(f_on, counts, q_keys)
        scores = []
        for c1 in p2_firsts:
            for c2 in p2_firsts:
                if c1 == c2:
                    continue
                fr = replace(f_on, chosen=((c1, "q"), (c2, "qo")), otherwise="qok")
                tok, typ = writable_counts(fr, counts, q_keys)
                scores.append((tok, typ, c1, c2))
        scores.sort(reverse=True)
        better_tok = sum(1 for tok, _, _, _ in scores if tok > on_tok)
        equal_tok = sum(1 for tok, _, _, _ in scores if tok == on_tok)
        print(f"    All 110 pairs vs (o,k) tok={on_tok}: strictly better={better_tok}, equal={equal_tok}")
        print(f"    Top 5 pairs by q-tokens: {[(c1, c2, tok, typ) for tok, typ, c1, c2 in scores[:5]]}")

    print("\n=== 5. DEALT TABLE NULL (100 permutations of columns, P3:1=qok fixed) on ZL ===")
    zl_counts = load_prose_words("zl")
    zl_q_keys = [w for w in zl_counts if "q" in w]
    real_gain_vs_qok = writable_counts(f_on, zl_counts, zl_q_keys)[0] - writable_counts(f_qok, zl_counts, zl_q_keys)[0]
    real_gain_vs_q = writable_counts(f_on, zl_counts, zl_q_keys)[0] - writable_counts(f_q, zl_counts, zl_q_keys)[0]
    dealt_gains_qok = []
    dealt_gains_q = []
    for _ in range(100):
        df = dealt_table_frame(f_on, rng)
        df_qok = with_p31(df, "qok")
        df_q = with_p31(df, "q")
        t_on = writable_counts(df, zl_counts, zl_q_keys)[0]
        t_qok = writable_counts(df_qok, zl_counts, zl_q_keys)[0]
        t_q = writable_counts(df_q, zl_counts, zl_q_keys)[0]
        dealt_gains_qok.append(t_on - t_qok)
        dealt_gains_q.append(t_on - t_q)
    print(f"  Gain ON - plain_qok: real={real_gain_vs_qok:+d}, dealt={statistics.mean(dealt_gains_qok):+.1f}±{statistics.stdev(dealt_gains_qok):.1f}, ge={sum(g >= real_gain_vs_qok for g in dealt_gains_qok)}/100")
    print(f"  Gain ON - plain_q  : real={real_gain_vs_q:+d}, dealt={statistics.mean(dealt_gains_q):+.1f}±{statistics.stdev(dealt_gains_q):.1f}, ge={sum(g >= real_gain_vs_q for g in dealt_gains_q)}/100")


if __name__ == "__main__":
    main()
