#!/usr/bin/env python3
"""
Continuation of fable_astrolab's `reach_of_17` (TABLE.toml cell `row-by-last-sign`):
Instead of 25 separate rows (327 cells, one per individual last sign), test whether ONLY
`K = 2, 3, 4` classes of the last sign written (carried across the space, i.e., `34, 51, 68`
cells = the exact size of a 2-, 3-, or 4-pointer wheel with 17 inputs!) can write:
  1. All 637 clean prose words (`f66r` + `f85r1`, same units & folding as `table_size`/`reach_of_17`),
  2. Cross-page blind transfer (`f85r1 -> f66r` and `f66r -> f85r1`),
  3. One single `Kx17` table trained on `f66r+f85r1` evaluated on ALL Currier B prose (`ZL` & `IT`),
  4. Strict within-line word-order shuffle null (`SHUFFLED_LINE`, 4 draws) to test whether carrying
     the last sign across the space beats shuffled word order when rows are tight (`K=2..4`),
  5. Exact reversible round-trip `read(write(msg)) == msg` (both WITH spaces and WITHOUT spaces),
  6. Calibrated `PLANT_K4_CLASSES` (637 words written by a hidden 4-class `4x17` table: must recover
     637/637 under `K=4` carried, stay far below under `1x17`, `no-carry`, and `SHUFFLED_LINE`).

Run from lab root:
  timeout --foreground -s KILL 90 python3 -u data/results/2026-12-30_lab_last_sign_classes_4x17/machine.py
"""

from __future__ import annotations

import collections
import importlib.util
import random
import sys
from pathlib import Path

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
if str(LAB) not in sys.path:
    sys.path.insert(0, str(LAB))

TABLE_SIZE_PATH = LAB / "runs/fable_astrolab/2026-12-30_table_size/machine.py"
REACH_PATH = LAB / "runs/fable_astrolab/2026-12-30_reach_of_17/machine.py"

INPUTS = 17
LEAST = 1
MOST = 4
SEED = 20261230
LINE_START = "^"


def load_mod(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


SEAM_ENDS = frozenset({"aiin", "aiir", "al", "ar", "am", "l", "r", "s", "m", "n"})
VOWEL_BENCH = frozenset({"o", "e", "a", "i", "ch", "sh"})
# Second K=4 partition: separates line-start + word-final classes (`^`, `y`, `aiin/al/ar/am/l/r/s`, `interior`)
K4_SPACE_SPLIT = frozenset({"o", "e", "a", "i", "ch", "sh", "k", "t", "p", "f", "d", "q"})


def class_map_for(kind: str):
    if kind == "K1_SINGLE":
        return lambda s: "0"
    if kind == "K2_Y_VS_REST":
        return lambda s: "Y" if s == "y" else "R"
    if kind == "K3_Y_END_INT":
        return lambda s: "Y" if s == "y" else ("E" if s in SEAM_ENDS else "I")
    if kind in ("K4_Y_END_VB_GAL", "K4_NOCARRY_Y_END_VB_GAL"):
        return lambda s: (
            "Y" if s == "y"
            else ("E" if s in SEAM_ENDS else ("V" if s in VOWEL_BENCH else "G"))
        )
    if kind == "K4_START_Y_END_INT":
        return lambda s: (
            "S" if s == LINE_START
            else ("Y" if s == "y" else ("E" if s in SEAM_ENDS else "I"))
        )
    raise ValueError(kind)


def make_rule(cmap, carry_across_space: bool = True):
    def rule(before: str, cut: tuple[tuple[str, ...], ...]) -> list[str]:
        first_ctx = cmap(before) if carry_across_space else "START"
        return [first_ctx, *(cmap(piece[-1]) for piece in cut[:-1])]
    return rule


def check_reversible_both_ways(size, reach, found: frozenset, rule, cmap, carry: bool = True, n_msg: int = 200) -> tuple[int, int, int, int]:
    by_row: dict[str, list[tuple[str, ...]]] = collections.defaultdict(list)
    for r, p in sorted(found):
        by_row[r].append(p)

    rng = random.Random(SEED + 7)
    ok_sp = uniq_sp = ok_nosp = uniq_nosp = 0
    for _ in range(n_msg):
        before = LINE_START
        words = []
        true_cuts = []
        for _w in range(3):
            cut = []
            ctx = cmap(before) if carry else "START"
            L = rng.randint(1, 3)
            for _step in range(L):
                pool = by_row.get(ctx)
                if not pool:
                    break
                pc = rng.choice(pool)
                cut.append(pc)
                ctx = cmap(pc[-1])
            if not cut:
                break
            w = tuple(u for pc in cut for u in pc)
            words.append(w)
            true_cuts.append(tuple(cut))
            before = w[-1]

        b = LINE_START
        all_hit = True
        all_uniq = True
        for w, tc in zip(words, true_cuts):
            ways = reach.readings(size, b, w, found, rule, LEAST, MOST)
            if tc not in ways:
                all_hit = False
            if len(ways) != 1:
                all_uniq = False
            b = w[-1]
        assert all_hit, "Round-trip failed with spaces!"
        ok_sp += 1
        if all_uniq:
            uniq_sp += 1

        if carry:
            flat = tuple(u for w in words for u in w)
            n_u = len(flat)
            memo: dict[tuple[int, str], int] = {}

            def count_flat(pos: int, ctx_r: str) -> int:
                if pos == n_u:
                    return 1
                key = (pos, ctx_r)
                if key in memo:
                    return memo[key]
                tot = 0
                for pc in by_row.get(ctx_r, ()):
                    lp = len(pc)
                    if pos + lp <= n_u and flat[pos:pos + lp] == pc:
                        tot += count_flat(pos + lp, cmap(pc[-1]))
                        if tot >= 2:
                            break
                memo[key] = tot
                return tot

            nf = count_flat(0, cmap(LINE_START))
            if nf >= 1:
                ok_nosp += 1
            if nf == 1:
                uniq_nosp += 1

    return ok_sp, uniq_sp, ok_nosp, uniq_nosp


def build_planted_k4(size, lines: list, runs: frozenset, seed: int = 99) -> list[list[tuple[str, tuple[str, ...]]]]:
    """
    Generate 637 synthetic words (exact line shapes of `lines`) from a genuine hidden 4-class `4x17`
    table of 1..2-unit wheel pieces with class-disjoint rows so cross-space carry REALLY matters.
    Returns list of lines of `(before, word_units)`.
    """
    rng = random.Random(seed)
    cmap = class_map_for("K4_Y_END_VB_GAL")
    short_runs = sorted(p for p in runs if 1 <= len(p) <= 2)
    by_end_cls: dict[str, list[tuple[str, ...]]] = collections.defaultdict(list)
    for p in short_runs:
        by_end_cls[cmap(p[-1])].append(p)
    for lst in by_end_cls.values():
        rng.shuffle(lst)

    rows: dict[str, list[tuple[str, ...]]] = {c: [] for c in ("Y", "E", "V", "G")}
    for c in ("Y", "E", "V", "G"):
        for ec in ("Y", "E", "V", "G"):
            rows[c].extend(by_end_cls[ec][:4])
            by_end_cls[ec] = by_end_cls[ec][4:]
    rem = [p for lst in by_end_cls.values() for p in lst]
    rng.shuffle(rem)
    for c in ("Y", "E", "V", "G"):
        while len(rows[c]) < INPUTS and rem:
            rows[c].append(rem.pop())

    syn_rows = []
    for _loc, orig_ws in lines:
        before = LINE_START
        row = []
        for _w in orig_ws:
            cut = []
            ctx = cmap(before)
            for _step in range(rng.randint(2, 3)):
                pc = rng.choice(rows[ctx])
                cut.append(pc)
                ctx = cmap(pc[-1])
            w_u = tuple(u for pc in cut for u in pc)
            row.append((before, w_u))
            before = w_u[-1]
        syn_rows.append(row)
    return syn_rows


def ctx_counter_from_unit_lines(unit_lines: list[list[tuple[str, ...]]]) -> collections.Counter:
    c = collections.Counter()
    for ws in unit_lines:
        b = LINE_START
        for w in ws:
            c[(b, w)] += 1
            b = w[-1]
    return c


def main() -> None:
    size = load_mod(TABLE_SIZE_PATH, "fable_table_size")
    reach = load_mod(REACH_PATH, "fable_reach_of_17")

    clean_f66 = list(size.clean_lines("f66r"))
    clean_f85 = list(size.clean_lines("f85r1"))
    clean_all = clean_f66 + clean_f85
    texts_all = reach.in_context(size, clean_all)
    texts_f66 = reach.in_context(size, clean_f66)
    texts_f85 = reach.in_context(size, clean_f85)
    n_all = sum(texts_all.values())
    runs = size.wheel_runs(size.wheel_rings())
    short_runs = frozenset(p for p in runs if 1 <= len(p) <= 2)

    print("=== 1. CALIBRATED PLANT CHECK (`PLANT_K4_CLASSES`: hidden 4x17 carried last-sign-class machine) ===")
    plant_ctx_lines = build_planted_k4(size, clean_all, runs, seed=99)
    plant_unit_lines = [[w for _, w in row] for row in plant_ctx_lines]
    plant_texts = ctx_counter_from_unit_lines(plant_unit_lines)
    n_pl = sum(plant_texts.values())
    rng = random.Random(SEED)
    plant_shuf = ctx_counter_from_unit_lines([rng.sample(ws, len(ws)) for ws in plant_unit_lines])

    for tag, kind, carry, target in (
        ("K4_CARRIED on PLANT", "K4_Y_END_VB_GAL", True, plant_texts),
        ("K4_CARRIED on PLANT_SHUFFLED_LINE", "K4_Y_END_VB_GAL", True, plant_shuf),
        ("K4_NOCARRY on PLANT", "K4_Y_END_VB_GAL", False, plant_texts),
        ("K1_SINGLE  on PLANT", "K1_SINGLE", True, plant_texts),
    ):
        cmap = class_map_for(kind)
        rl = make_rule(cmap, carry_across_space=carry)
        found, bound = size.most_written(reach.problem_of(size, target, 2, 4, rl, short_runs), INPUTS, 4.0)
        back = reach.written(size, target, found, rl, 2, 4)
        print("  %-36s: %3d..%3d / %d" % (tag, back, bound, n_pl))

    print("\n=== 2. REAL CLEAN PROSE f66r+f85r1 (%d words, 68 lines): K=1..4 CLASSES x 17 ===" % n_all)
    saved_tables = {}
    for kind, carry in (
        ("K1_SINGLE", True),
        ("K2_Y_VS_REST", True),
        ("K3_Y_END_INT", True),
        ("K4_Y_END_VB_GAL", True),
        ("K4_START_Y_END_INT", True),
        ("K4_NOCARRY_Y_END_VB_GAL", False),
    ):
        cmap = class_map_for(kind)
        rl = make_rule(cmap, carry_across_space=carry)
        found, bound = size.most_written(reach.problem_of(size, texts_all, LEAST, MOST, rl), INPUTS, 4.0)
        back = reach.written(size, texts_all, found, rl, LEAST, MOST)
        ok_sp, uniq_sp, ok_ns, uniq_ns = check_reversible_both_ways(size, reach, found, rl, cmap, carry=carry, n_msg=200)
        saved_tables[(kind, carry)] = (found, rl, cmap)
        print(
            "  %-24s (cells=%2d): %3d..%3d / %d | RT_sp=%d/200 (uniq=%3d) | RT_nosp=%d/200 (uniq=%3d)"
            % (kind, len(found), back, bound, n_all, ok_sp, uniq_sp, ok_ns, uniq_ns)
        )

    print("\n=== 3. WITHIN-LINE WORD-ORDER SHUFFLE NULL (4 DRAWS) FOR K=2, 3, 4 CARRIED ===")
    for kind in ("K2_Y_VS_REST", "K3_Y_END_INT", "K4_Y_END_VB_GAL"):
        cmap = class_map_for(kind)
        rl = make_rule(cmap, carry_across_space=True)
        obs_found, _, _ = saved_tables[(kind, True)]
        obs_back = reach.written(size, texts_all, obs_found, rl, LEAST, MOST)
        sh_backs = []
        sh_bounds = []
        for d in range(3):
            srng = random.Random(SEED + 100 + d)
            mixed = reach.in_context(size, [(loc, srng.sample(ws, len(ws))) for loc, ws in clean_all])
            sf, sb = size.most_written(reach.problem_of(size, mixed, LEAST, MOST, rl), INPUTS, 2.5)
            sh_backs.append(reach.written(size, mixed, sf, rl, LEAST, MOST))
            sh_bounds.append(sb)
        print(
            "  %-18s: REAL=%3d | SHUF_LINE found=%d..%d (mean=%.1f), bounds=%d..%d | beat_real=%d/3"
            % (kind, obs_back, min(sh_backs), max(sh_backs), sum(sh_backs) / 3.0, min(sh_bounds), max(sh_bounds), sum(b >= obs_back for b in sh_bounds))
        )

    print("\n=== 4. CROSS-PAGE BLIND TRANSFER (`f85r1 -> f66r`, `f66r -> f85r1`) & ONE TABLE FOR ALL B (ZL & IT) ===")
    b_zl_lines = size.corpus_lines("zl")
    b_it_lines = size.corpus_lines("it")
    b_zl_texts = reach.in_context(size, b_zl_lines)
    b_it_texts = reach.in_context(size, b_it_lines)
    n_bzl = sum(b_zl_texts.values())
    n_bit = sum(b_it_texts.values())
    srng = random.Random(SEED + 555)
    b_zl_shuf = reach.in_context(size, [(loc, srng.sample(ws, len(ws))) for loc, ws in b_zl_lines])

    for kind, carry in (
        ("K2_Y_VS_REST", True),
        ("K3_Y_END_INT", True),
        ("K4_Y_END_VB_GAL", True),
        ("K4_NOCARRY_Y_END_VB_GAL", False),
    ):
        cmap = class_map_for(kind)
        rl = make_rule(cmap, carry_across_space=carry)
        f_f85, _ = size.most_written(reach.problem_of(size, texts_f85, LEAST, MOST, rl), INPUTS, 2.0)
        f_f66, _ = size.most_written(reach.problem_of(size, texts_f66, LEAST, MOST, rl), INPUTS, 2.0)
        tr_85_66 = reach.written(size, texts_f66, f_f85, rl, LEAST, MOST)
        tr_66_85 = reach.written(size, texts_f85, f_f66, rl, LEAST, MOST)
        full_found, _, _ = saved_tables[(kind, carry)]
        cov_zl = reach.written(size, b_zl_texts, full_found, rl, LEAST, MOST)
        cov_zl_sh = reach.written(size, b_zl_shuf, full_found, rl, LEAST, MOST)
        cov_it = reach.written(size, b_it_texts, full_found, rl, LEAST, MOST)
        print(
            "  %-24s: f85->f66=%3d/%d (%.1f%%) | f66->f85=%3d/%d (%.1f%%) | ALL_B_ZL=%.1f%% (shuf=%.1f%%) | ALL_B_IT=%.1f%%"
            % (
                kind,
                tr_85_66, sum(texts_f66.values()), 100 * tr_85_66 / sum(texts_f66.values()),
                tr_66_85, sum(texts_f85.values()), 100 * tr_66_85 / sum(texts_f85.values()),
                100 * cov_zl / n_bzl, 100 * cov_zl_sh / n_bzl, 100 * cov_it / n_bit,
            )
        )

    print("\n=== 5. CONCRETE BREAKING PLACES ON CLEAN PAGES (WHERE K=4 CARRIED FAILS) ===")
    f4, rl4, _ = saved_tables[("K4_Y_END_VB_GAL", True)]
    missed = []
    for locus, ws in clean_all:
        b = LINE_START
        bad = []
        for w in ws:
            units = size.units_of(w, True)
            if not reach.reads(size, b, units, f4, rl4, LEAST, MOST):
                bad.append((b, w))
            b = units[-1]
        if bad:
            missed.append((locus, len(bad), len(ws), bad))
    missed.sort(key=lambda x: -x[1])
    print("  Lines with >=1 missed word under K4_Y_END_VB_GAL: %d / %d" % (len(missed), len(clean_all)))
    for locus, nb, nw, bad in missed[:10]:
        bstr = ", ".join(f"after `{b}`: `{w}`" for b, w in bad)
        print("    %-9s (%d/%d missed): %s" % (locus, nb, nw, bstr))

    print("\n=== 6. LEARNED 4x17 TABLE ROWS (`K4_Y_END_VB_GAL`, 68 CELLS) ===")
    by_r = collections.defaultdict(list)
    for r, p in sorted(f4):
        by_r[r].append("".join(p))
    for r in ("Y", "E", "V", "G"):
        print("  row %-2s (%2d): %s" % (r, len(by_r[r]), " ".join(by_r[r])))


if __name__ == "__main__":
    main()
