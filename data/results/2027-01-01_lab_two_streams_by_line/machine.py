#!/usr/bin/env python3
"""
Two streams taken in turn line by line, each with its own memory (`TwoStreamsByLine`), Currier B.

Inscriptions: none. This is a program of the hand; the wheel is not in the model.

Question
    The hand takes two sources in turn, line by line. Each source stays where it stopped until its
    turn comes again. A word that returns on a line of the same source then comes out in the same
    form; on a line of the other source it comes out as that other source stands, unrelated.
    Known (`line_parity_settings`): a returning core keeps its form 2, 4, 6 lines away and is as
    unrelated as in another paragraph 1, 3, 5 lines away; there is no table of two dresses.
    Not measured: (1) do two memories say the form on unseen leaves better than one, (2) where is
    the parity counted from (line of the page or line of the paragraph), (3) does only the form
    alternate or also which cores stand on the line, (4) how deep is the memory.

Decomposition (imported, not mine)
    `canon_pme_split(word, "CANON_A")` of neon_astrolab
    (`data/results/2027-01-01_lab_canon_sh_and_zipf_stream/machine.py`): atomic signs, `ch` and
    `sh` are never cut and stay in the core, a gallows inside a second bench is unpacked first
    (`chckhdy` -> `chkchdy`, the forced cell `gallows-into-bench-after-bench`). Nothing else is
    merged. Words with a sign outside a to z are left out and keep their place. The basic result is
    also computed with no decomposition, on whole words.

Machines (same code, `read(write(x)) == x` on every paragraph)
    `TwoStreamsByLine`: two registers, the line number in the paragraph picks the register; for
    every core a register holds the form (front P, ending E) it wrote last. The writer writes a
    core either in the form of its register (mark `=`) or in a new form, and stores the form.
    `OneStream`: one register for the paragraph. `NoMemory`: nothing is kept.
    Whole words: the register is the set of words the stream has written in the paragraph; the
    writer repeats one of them or writes a new word.

Measure
    Bits per form of a returning core on unseen leaves: learn on the odd leaves and judge the even
    ones, and the other way round. A returning core is one already written in the paragraph (the
    same tokens for all three machines). Every machine says the form F of core c as
    `alpha * [F is the form in the register] + (1 - alpha) * q(F | c)`, and `q(F | c)` alone where
    its register has no entry; `q` (counts with a prior of 2 on the overall share of the form) and
    `alpha` (one number per machine) come from the other half of the leaves. Whole words:
    `alpha * [word in the register] / size of the register + (1 - alpha) * share of the word`,
    judged on every word. Main number: `one - two`, bits of OneStream minus bits of
    TwoStreamsByLine (positive = two memories say more), beside it `none - two`.
    Tokens: interior words (not the first, not the last word of a line) of every line of a
    paragraph except its first line; they are judged and they feed the registers. The first line
    and the edge words are left out of the main view and counted apart (`feed all`). No line is
    dropped before the distance is counted. Main view (fixed here, before the first run on the
    text): all cores, every multiplicity on the line (`ALL`); beside it the cores outside the five
    most frequent (`N5`), the view of the last run. In this split the five most frequent cores are
    `k`, `ch`, `t`, `sh`, `d`, so the `sh` words that carried the last run are inside `ALL` only.
    Pairs (same code for form and content): two tokens of the same core on two lines of one
    paragraph. Form = share of pairs in exactly the same form, even line distances (2, 4, 6) minus
    odd ones (1, 3, 5), core once on either line. Content = share of even distances among the
    pairs (core, line, line) 1 to 6 lines apart: do lines of the same parity share cores.
    Where the parity is counted from: pairs of the same core in two paragraphs of one page, split
    by the parity of the distance in lines of the page and by the parity of the difference of the
    line numbers inside the paragraphs.

Null (same code)
    The lines of every paragraph except the first line dealt into each other's places, whole
    lines, 200 times. Keeps the words of the paragraph, every seam inside a line and the first
    line; removes the order of lines. Outside reference for the pairs: the same core in another
    paragraph of the same leaf, intervals from 1,000 resamplings of leaves.

Control (planted on the words of B, same paragraphs, lines dealt first; strength = share of
returning tokens that obey: 1.0, 0.5, 0.25; five texts each)
    (a) two registers by line, (b) one register (plain inertia of the form), (c) two interleaved
    texts: a word is copied whole from the earlier lines of the same parity, so the content
    alternates too. The machine is usable when it tells (a) from (b): `one - two` above zero and
    reached by at most 1 of 100 dealings for (a), never so for (b) and the unplanted base
    (checked on planted texts before the first run on the text).
    `Form against content` is usable when the content share sees (c) and leaves (a) alone.
    What a test does not separate is reported as not evaluable.

Prediction of the theory, written before the first run on the text
    1. Main view (`ALL`): `one - two` above zero in all four cells (judge even, judge odd; ZL,
       IT) and reached by at most 10 of 200 dealings in at least three of them; `none - two` above
       zero in all four. The same on `N5`.
    2. Where both registers hold the core in different forms, the returning token wears the form
       of its own stream more often than the form of the other stream; the other stream's form is
       right no more often than the outside reference.
    3. Form, not content: the form contrast is above the null, the content share is inside it.
    4. Depth: the same form holds above the outside reference at 2, 4 and 6 lines.
    The theory does not say where the parity is counted from; free running predicts the parity of
    the page line across a paragraph break, a restart predicts the parity inside the paragraph.
    What refutes it: the machine usable and `one - two` not above zero in any of the four cells,
    on `ALL` and on `N5`. Then the even-distance hold of the last run belongs to one half of the
    leaves or to the pair statistic, not to two memories. Above zero on one half of the leaves
    only, or on one of the two views only = not decided.
    My own guess before the run: two registers beat no memory everywhere; against one register
    they win on the odd leaves and tie or lose on the even leaves, because the last run had the
    three-line pattern A B A 9 times against A B B 7 times and the even leaves at 35 and 89 of
    200. The parity will not cross the paragraph break.

Added after the first run on the text (post hoc; stage `posthoc`, said so in the output)
    The first run refuted prediction 1 and showed the even-distance hold of the last run at a
    third of its size. The last run differed in three things: the split (`morph_pme_split`, which
    cuts `sh` into `s` + `h`, with runs of `e` in the core as one), the lines (interior lines
    only, the last line of a paragraph left out) and so the five most frequent cores. Stage
    `posthoc` runs the same pairs and the same machines with either split on either set of lines,
    and lists the cores that carry the difference.

Run from the repository root or a worktree:
    timeout -s KILL 1500 python3 -B \\
        data/results/2027-01-01_lab_two_streams_by_line/machine.py --stage plants
    timeout -s KILL 1500 python3 -B \\
        data/results/2027-01-01_lab_two_streams_by_line/machine.py --stage text
    timeout -s KILL 1500 python3 -B \\
        data/results/2027-01-01_lab_two_streams_by_line/machine.py --stage posthoc
"""

from __future__ import annotations

import re
import sys
import time
import random
import argparse
import functools
import collections
import numpy as np
import importlib.util
from pathlib import Path
from dataclasses import field
from dataclasses import dataclass

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
if str(LAB) not in sys.path:
    sys.path.insert(0, str(LAB))

import harness

SEED = 20270104
MAX_LAG = 8
KAPPA = 2.0
AS_BEFORE = "="
STRENGTHS = (1.0, 0.5, 0.25)
ALPHAS = np.linspace(0.0, 0.98, 50)
HALVES = ("EVEN", "ODD")
CASES = ("own only", "other only", "both, same form", "both, two forms")
SPLITTER_PATH = LAB.parent / "2027-01-01_lab_canon_sh_and_zipf_stream/machine.py"
TIERS = ("ALL", "N5")
PLACES = {"f111v": range(13, 19), "f116r": range(18, 23)}
DISTANCES = (
    ("odd 1,3,5", (1, 3, 5)),
    ("even 2,4,6", (2, 4, 6)),
    ("L=2", (2,)),
    ("L=4", (4,)),
    ("L=6", (6,)),
    ("L=8", (8,)),
    ("7+", tuple(range(7, 60))),
)


def main() -> None:
    args = parse_args()
    started = time.time()
    if args.stage == "posthoc":
        for reading in ("zl", "it"):
            compare_splits(reading, args.draws)
        print(f"\nelapsed {time.time() - started:.0f} s")
        return

    texts = {reading: build_text(reading.upper(), load_b_pages(reading)) for reading in ("zl", "it")}
    describe(texts)
    for text in texts.values():
        check_round_trip(text)

    if args.stage in ("plants", "all"):
        run_gate(load_b_pages("zl"), args.plant_draws, args.plant_texts)

    if args.stage in ("text", "all"):
        for text in texts.values():
            judge_machines(text, args.draws)
            judge_pairs(text, args.draws)
        for reading in ("zl", "it"):
            control = build_text(f"Currier A {reading.upper()}", load_a_pages(reading))
            judge_machines(control, args.draws, control=True)
        show_places()
        show_clean_pages(texts["zl"])

    print(f"\nelapsed {time.time() - started:.0f} s")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    parser.add_argument("--stage", choices=("plants", "text", "all", "posthoc"), default="all")
    parser.add_argument("--draws", type=int, default=200, help="dealings of lines per null on the text")
    parser.add_argument("--plant-draws", type=int, default=100, help="dealings of lines per planted text")
    parser.add_argument("--plant-texts", type=int, default=5, help="planted texts per kind and strength")
    return parser.parse_args()


def load_b_pages(reading: str) -> list[Page]:
    by_folio = harness.load_b(reading, min_words=1)
    codex = NEON.load_codex_meta()
    broken = broken_loci(reading, "B")
    pages = []
    for folio in sorted(by_folio):
        paragraphs = [[(line.locus, line.words, line.locus in broken) for line in para] for para in by_folio[folio]]
        pages.append(Page(folio, codex.get(folio, {}).get("hand", "H-"), paragraphs))
    return pages


def load_a_pages(reading: str) -> list[Page]:
    pages = []
    for page in box_sources().pages(reading, language="A", kind="P"):
        paragraphs = []
        for para in page.paragraphs:
            lines = [(line[0].locus, tuple(word.written for word in line), False) for line in para if line]
            if lines:
                paragraphs.append(lines)
        if paragraphs:
            pages.append(Page(page.name, f"H{page.hand}", paragraphs))
    return sorted(pages, key=lambda page: page.name)


def broken_loci(reading: str, language: str) -> set[str]:
    """
    Lines that a drawing cuts into parts.
    """
    loci = set()
    for page in box_sources().pages(reading, language=language, kind="P"):
        loci.update(word.locus for word in page.words() if word.part > 1)
    return loci


@functools.cache
def box_sources():
    harness.attach_voynich_box()
    from box import sources

    return sources


def build_text(label: str, pages: list[Page], splitter=None, interior_lines: bool = False) -> Text:
    """
    Lay the pages out as columns of paragraphs, lines and tokens.

    Args:
        splitter: Word to (front, core, ending); `split` (CANON_A) when not given.
        interior_lines: Leave the last line of a paragraph out of the main tokens as well (the last run did).
    """
    odd, _ = harness.odd_even_split({page.name: None for page in pages})
    text = Text(label=label, interior_lines=interior_lines)
    for page in pages:
        folio_id = len(text.folio_names)
        text.folio_names.append(page.name)
        text.folio_hand.append(page.hand)
        text.folio_half.append(1 if page.name in odd else 0)
        for para in page.paragraphs:
            para_id = len(text.para_folio)
            text.para_folio.append(folio_id)
            for position, (locus, words, broken) in enumerate(para):
                line_id = len(text.line_para)
                text.line_para.append(para_id)
                text.line_pos.append(position)
                text.line_last.append(position == len(para) - 1)
                text.line_page.append(int(re.search(r"\.(\d+)", locus).group(1)))
                text.line_broken.append(broken)
                text.line_locus.append(locus)
                add_tokens(text, line_id, words, splitter or split)

    return text.frozen()


def add_tokens(text: Text, line_id: int, words: tuple[str, ...], splitter) -> None:
    for index, word in enumerate(words):
        if not re.fullmatch(r"[a-z]+", word):
            continue

        front, core, end = splitter(word)
        text.tok_line.append(line_id)
        text.tok_edge.append(index == 0 or index == len(words) - 1)
        text.fronts.append(front)
        text.cores.append(core)
        text.ends.append(end)


@functools.cache
def split(word: str) -> tuple[str, str, str]:
    return NEON.canon_pme_split(word, "CANON_A")


@functools.cache
def split_of_last_run(word: str) -> tuple[str, str, str]:
    """
    Split as `line_parity_settings` did: `sh` cut into `s` + `h`, runs of `e` in the core as one.

    The uncollapsed middle rides in the front, so `same form` stays `the same word` as it was there.
    """
    front, middle, end = NEON.old_buggy_pme_split(word)
    return f"{front}:{middle}", re.sub(r"e+", "e", middle), end


def compare_splits(reading: str, draws: int) -> None:
    """
    Post hoc: the pairs and the machines with the split and the lines of the last run against this run's.
    """
    print(f"\n== 7. POST HOC, {reading.upper()}: the split and the lines of the last run against this run ==")
    print("  pairs: core once on either line; even = 2, 4, 6 lines apart, odd = 1, 3, 5; N5 = outside its own top five")
    pages = load_b_pages(reading)
    identity = None
    for split_name, splitter in (("split of the last run (s|h)", split_of_last_run), ("CANON_A (sh whole)", split)):
        for interior in (True, False):
            lines = "interior lines" if interior else "all lines after the first"
            text = build_text(reading.upper(), pages, splitter, interior)
            view = make_view(text, "core")
            identity = np.arange(len(text.line_para))
            print(
                f"  -- {split_name}, {lines}; five most frequent cores {[view.key_names[key] for key in view.top5]} --"
            )
            pairs = Pairs.within(text, view)
            across = Pairs.across(text, view)
            against = pair_null(text, pairs, draws)
            found, null, _ = machine_null(text, draws, [Setup("core", "core")], subsets_of=tier_subsets)
            for tier in TIERS:
                inside, outside = pairs.pick(tier, "once"), across.pick(tier, "once")
                print(f"    {tier} form, even minus odd {against['form ' + tier].describe(draws)}")
                print(f"    {tier} odd  {against_outside(text, pairs, across, inside, outside, (1, 3, 5))}")
                print(f"    {tier} even {against_outside(text, pairs, across, inside, outside, (2, 4, 6))}")
                print_machine_rows(tier, found["core"][tier], null["core"][tier], draws)
            chosen = pairs.pick("ALL", "once")
            distance = pairs.distance(text, identity, chosen)
            rows = collections.defaultdict(lambda: np.zeros(4, int))
            for key, apart, exact in zip(
                pairs.key[chosen].tolist(), distance.tolist(), pairs.exact[chosen].astype(int).tolist()
            ):
                if 1 <= apart <= 6:
                    rows[view.key_names[key]] += (
                        apart % 2 == 0,
                        apart % 2 == 0 and exact,
                        apart % 2,
                        apart % 2 and exact,
                    )
            shown = ", ".join(
                f"`{core}` even {row[1]} of {row[0]} odd {row[3]} of {row[2]}"
                for core, row in sorted(rows.items(), key=lambda item: -item[1][0] - item[1][2])[:10]
            )
            print(f"    same form per core: {shown}")


def describe(texts: dict[str, Text]) -> None:
    print("== 0. Text ==")
    for text in texts.values():
        view = make_view(text, "core")
        top = [view.key_names[key] for key in view.top5]
        print(
            f"  {text.label}: {len(text.folio_names)} leaves, {len(text.para_folio)} paragraphs, "
            f"{len(text.line_para)} lines, {len(text.tok_line)} words, {int(text.main.sum())} interior words of "
            f"lines after the first, {view.n_keys} cores; five most frequent cores {top}"
        )


def check_round_trip(text: Text) -> None:
    """
    Read every paragraph with each machine, write the message again and read it back.
    """
    print(f"\n== 1. {text.label}: read(write(x)) == x ==")
    paragraphs = collections.defaultdict(lambda: collections.defaultdict(list))
    for token in range(len(text.tok_line)):
        line = int(text.tok_line[token])
        paragraphs[int(text.line_para[line])][line].append(text.word(token))

    for machine in (TwoStreamsByLine(), OneStream(), NoMemory()):
        good = 0
        marks = 0
        words = 0
        for lines in paragraphs.values():
            written = [lines[line] for line in sorted(lines)]
            message = machine.read(written)
            good += int(machine.write(message) == written and machine.read(machine.write(message)) == message)
            marks += sum(mark == AS_BEFORE for line in message for _, mark in line)
            words += sum(len(line) for line in message)
        print(
            f"  {type(machine).__name__:16s} round trip {good} of {len(paragraphs)} paragraphs, "
            f"mark `as before` on {marks} of {words} words"
        )
        if good != len(paragraphs):
            raise ValueError("the machine does not read back what it writes")

    try:
        TwoStreamsByLine().write([[("k", ("o", "edy"))], [], [("k", ("o", "edy"))]])
    except ValueError as error:
        print(f"  a message that spells out the form held by the register is refused: {error}")


def run_gate(pages: list[Page], draws: int, n_texts: int) -> None:
    print(
        f"\n== 2. Planted texts on the words of ZL (lines dealt first), {n_texts} texts each, {draws} dealings each =="
    )
    print("  one-two = bits of OneStream minus bits of TwoStreamsByLine; ALL = all cores, N5 = outside the top five")
    print("  sees two streams = one-two above zero and reached by at most 1 % of the dealings (per half of leaves)")
    print("  form = same form at even minus odd line distances; content = share of even distances among shared cores")
    rows = [("base", 0.0)] + [(kind, strength) for kind in ("a", "b", "c") for strength in STRENGTHS]
    for kind, strength in rows:
        seen = collections.Counter()
        values = collections.defaultdict(list)
        for index in range(n_texts):
            seed = SEED + 1000 * index + int(100 * strength) + ord(kind[0])
            text = build_text("plant", plant(pages, kind, strength, seed))
            found, null, _ = machine_null(text, draws, [Setup("core", "core")], subsets_of=tier_subsets)
            for tier in TIERS:
                for half in (0, 1):
                    gain = found["core"][tier][half, 1] - found["core"][tier][half, 2]
                    gains = null["core"][tier][:, half, 1] - null["core"][tier][:, half, 2]
                    values[tier].append(gain)
                    values[tier + " null"].append(gains.mean())
                    seen[tier] += int(gain > 0 and (gains >= gain).sum() <= draws // 100)
            against = pair_null(text, Pairs.within(text, make_view(text, "core")), draws)
            for name, result in against.items():
                values[name].append(result.found - result.null.mean())
                seen[name] += int(result.reached <= draws // 100)
        machine = " | ".join(
            f"{tier} one-two {spread(values[tier])} (null mean {spread(values[tier + ' null'])}), "
            f"sees two streams in {seen[tier]} of {2 * n_texts}"
            for tier in TIERS
        )
        pairs = " | ".join(
            f"{name} over null {spread(values[name])}, seen in {seen[name]} of {n_texts}" for name in against
        )
        print(f"  ({kind}) strength {strength:4.2f} | {machine}\n      {pairs}")


def spread(values: list[float]) -> str:
    return f"{min(values):+.3f} to {max(values):+.3f}"


def plant(pages: list[Page], kind: str, strength: float, seed: int) -> list[Page]:
    """
    Deal the lines of every paragraph, then let returning words obey a planted memory.

    Args:
        kind: `base` nothing, `a` two registers by line, `b` one register, `c` a whole word copied from the
            earlier lines of the same parity.
        strength: Share of returning tokens that obey.
    """
    rng = random.Random(seed)
    planted = []
    for page in pages:
        paragraphs = []
        for para in page.paragraphs:
            rest = list(para[1:])
            rng.shuffle(rest)
            registers = ({}, {})
            memory = ([], [])
            lines = [para[0]]
            for position, (_, words, _) in enumerate(rest, start=1):
                locus, _, broken = para[position]
                stream = position % 2 if kind in ("a", "c") else 0
                words = list(words)
                for index in range(1, len(words) - 1):
                    if not re.fullmatch(r"[a-z]+", words[index]):
                        continue

                    if kind == "c" and memory[stream] and rng.random() < strength:
                        words[index] = rng.choice(memory[stream])
                    front, core, end = split(words[index])
                    held = registers[stream].get(core)
                    if kind in ("a", "b") and held and rng.random() < strength:
                        front, end = held
                        words[index] = front + core + end
                    registers[stream][core] = (front, end)
                    memory[stream].append(words[index])
                lines.append((locus, tuple(words), broken))
            paragraphs.append(lines)
        planted.append(Page(page.name, page.hand, paragraphs))
    return planted


def judge_machines(text: Text, draws: int, control: bool = False) -> None:
    print(f"\n== 3. {text.label}: bits per form of a returning core on unseen leaves, {draws} dealings of lines ==")
    print(
        "  judge X = learnt on the other half of the leaves; one-two and none-two: text (null mean +- sd, reached by)"
    )
    setups = [Setup("core", "core")]
    if not control:
        setups += [
            Setup("body", "body"),
            Setup("word", "word"),
            Setup("core, feed all", "core", feed="all"),
            Setup("page memory, page parity", "core", scope="page", rule="page"),
            Setup("page memory, paragraph parity", "core", scope="page", rule="paragraph"),
        ]
    found, null, extras = machine_null(text, draws, setups, subsets_of=control_subsets if control else all_subsets)
    for setup in setups:
        print(f"  -- {setup.name} --")
        for subset, table in found[setup.name].items():
            print_machine_rows(subset, table, null[setup.name][subset], draws)

    for tier in TIERS:
        print(f"  -- {tier}, core not yet on this line: which register is right --")
        cases, null_cases = extras[("cases", tier)]
        for index, case in enumerate(CASES):
            n, own, other = cases[index]
            mean = null_cases[:, index].mean(axis=0)
            print(
                f"    {case:18s} {int(n):5d} tokens | own stream right {int(own):4d} | other stream right "
                f"{int(other):4d} | dealt lines: {mean[0]:.1f} tokens, own {mean[1]:.1f}, other {mean[2]:.1f}"
            )
        gap = cases[3, 1] - cases[3, 2]
        reached = (null_cases[:, 3, 1] - null_cases[:, 3, 2] >= gap).sum()
        print(f"    two forms: own minus other {int(gap):+d}, reached by {reached} of {draws} dealings")

        print(f"  -- {tier}, depth: register right by its age in lines (own stream even, other stream odd ages) --")
        depth, null_depth = extras[("depth", tier)]
        mean = null_depth.mean(axis=0)
        for age in range(1, MAX_LAG + 1):
            who = "own  " if age % 2 == 0 else "other"
            tail = "+" if age >= MAX_LAG - 1 else " "
            rate = depth[age, 1] / max(depth[age, 0], 1)
            base = mean[age, 1] / max(mean[age, 0], 1e-9)
            above = (null_depth[:, age, 1] / np.maximum(null_depth[:, age, 0], 1) >= rate).sum()
            print(
                f"    {who} {age}{tail} lines: {int(depth[age, 1]):4d} of {int(depth[age, 0]):4d} = {rate:.3f} "
                f"| dealt lines {base:.3f}, reached by {above} of {draws}"
            )

    if control:
        return

    print("  -- words: per core, own register right against the other stream's register right --")
    view = make_view(text, "core")
    regs = run_registers(text, view, np.arange(len(text.line_para)), Setup("core", "core"))
    fresh = text.main & (regs.r1 >= 0) & ~((regs.r2 >= 0) & (regs.a2 == 0))
    rows = collections.defaultdict(lambda: np.zeros(4, int))
    for token in np.flatnonzero(fresh):
        rows[view.key_names[view.key[token]]] += (
            regs.r2[token] >= 0,
            regs.r2[token] == view.form[token],
            regs.ro[token] >= 0,
            regs.ro[token] == view.form[token],
        )
    for core, row in sorted(rows.items(), key=lambda item: -item[1][0] - item[1][2])[:18]:
        print(f"    core `{core}`: own register right {row[1]} of {row[0]}, other stream's right {row[3]} of {row[2]}")


def print_machine_rows(subset: str, table: np.ndarray, null: np.ndarray, draws: int) -> None:
    for half in (0, 1):
        none, one, two, n, alpha_one, alpha_two = table[half]
        if n < 30:
            continue

        cells = []
        for name, first in (("one-two", 1), ("none-two", 0)):
            gain = table[half, first] - two
            gains = null[:, half, first] - null[:, half, 2]
            cells.append(
                f"{name} {gain:+.3f} ({gains.mean():+.3f} +- {gains.std():.3f}, {(gains >= gain).sum()} of {draws})"
            )
        print(
            f"    {subset:22s} judge {HALVES[half]:4s} n={int(n):5d} | none {none:.3f} one {one:.3f} two {two:.3f} "
            f"| {cells[0]} | {cells[1]} | alpha one {alpha_one:.2f} two {alpha_two:.2f}"
        )


def machine_null(text: Text, draws: int, setups: list[Setup], subsets_of) -> tuple:
    """
    Run every setup on the text and on dealt lines.

    Returns:
        Bits per setup and subset on the text, the same per dealing, and the case and depth counts of the plain
        core setup on the text and per dealing.
    """
    views = {name: make_view(text, name) for name in {setup.view for setup in setups}}
    rng = np.random.default_rng(SEED)
    found = {}
    null = {setup.name: collections.defaultdict(list) for setup in setups}
    extras = {(kind, tier): [None, []] for kind in ("cases", "depth") for tier in TIERS}
    for draw in range(draws + 1):
        slots = np.arange(len(text.line_para)) if draw == 0 else reordered(text, rng)
        in_paragraph = None
        for setup in setups:
            view = views[setup.view]
            regs = run_registers(text, view, slots, setup)
            subsets = subsets_of(text, view, setup)
            returning = None
            if setup.scope == "page":
                returning = text.main & (regs.r1 >= 0)
                subsets = {f"{tier} on the page": view.subsets[tier] for tier in TIERS}
                subsets |= {f"{tier} across a break": view.subsets[tier] & ~in_paragraph for tier in TIERS}
            elif setup.name == "core":
                in_paragraph = regs.r1 >= 0
                for tier in TIERS:
                    counted = {
                        "cases": case_counts(text, view, regs, view.subsets[tier]),
                        "depth": depth_counts(text, view, regs, view.subsets[tier]),
                    }
                    for kind, value in counted.items():
                        if draw == 0:
                            extras[(kind, tier)][0] = value
                        else:
                            extras[(kind, tier)][1].append(value)

            table = evaluate(text, view, regs, subsets, returning)
            if draw == 0:
                found[setup.name] = table
                continue

            for subset, rows in table.items():
                null[setup.name][subset].append(rows)

    null = {name: {subset: np.array(rows) for subset, rows in tables.items()} for name, tables in null.items()}
    extras = {key: (value[0], np.array(value[1])) for key, value in extras.items()}
    return found, null, extras


def reordered(text: Text, rng: np.random.Generator) -> np.ndarray:
    """
    Deal the lines of every paragraph except its first line into each other's places.

    Returns:
        For every line the line whose place (position in the paragraph, number on the page) it takes.
    """
    movable = np.flatnonzero(text.line_pos > 0)
    shuffled = movable[np.lexsort((rng.random(len(movable)), text.line_para[movable]))]
    slots = np.arange(len(text.line_para))
    slots[shuffled] = movable
    return slots


def run_registers(text: Text, view: View, slots: np.ndarray, setup: Setup) -> Registers:
    """
    Write the text line by line and note for every token what the registers held just before it.
    """
    n = len(text.tok_line)
    r1, r2, ro = [-1] * n, [-1] * n, [-1] * n
    a1, a2, ao = [0] * n, [0] * n, [0] * n
    n1, n2 = [0] * n, [0] * n
    position = text.line_pos[slots].tolist()
    page = text.line_page[slots].tolist()
    unit = (text.line_para if setup.scope == "paragraph" else text.line_folio).tolist()
    clock = position if setup.rule == "paragraph" else page
    when = position if setup.scope == "paragraph" else page
    tokens = view.line_tokens[setup.feed]
    order = np.empty(len(slots), int)
    order[slots] = np.arange(len(slots))

    current = -1
    one = {}
    two = ({}, {})
    for line in order.tolist():
        if unit[line] != current:
            current = unit[line]
            one = {}
            two = ({}, {})

        now = when[line]
        own = two[clock[line] & 1]
        other = two[1 - (clock[line] & 1)]
        for token, key, form in tokens[line]:
            n1[token] = len(one)
            n2[token] = len(own)
            hit = one.get(key)
            if hit is not None:
                r1[token], a1[token] = hit[0], now - hit[1]
                hit = own.get(key)
                if hit is not None:
                    r2[token], a2[token] = hit[0], now - hit[1]
                hit = other.get(key)
                if hit is not None:
                    ro[token], ao[token] = hit[0], now - hit[1]
            entry = (form, now)
            one[key] = entry
            own[key] = entry

    return Registers(*(np.array(column) for column in (r1, a1, n1, r2, a2, n2, ro, ao)))


def evaluate(
    text: Text, view: View, regs: Registers, subsets: dict[str, np.ndarray], returning: np.ndarray | None = None
) -> dict[str, np.ndarray]:
    """
    Bits per judged token for NoMemory, OneStream and TwoStreamsByLine, either half judged in turn.

    Returns:
        Per subset a table (half, [none, one, two, tokens judged, alpha one, alpha two]).
    """
    hit_one = (regs.r1 == view.form).astype(float)
    hit_two = (regs.r2 == view.form).astype(float)
    has_one = regs.r1 >= 0
    has_two = regs.r2 >= 0
    if view.cache:
        hit_one = has_one / np.maximum(regs.n1, 1)
        hit_two = has_two / np.maximum(regs.n2, 1)
        has_one = regs.n1 > 0
        has_two = regs.n2 > 0
    if returning is None:
        returning = text.main if view.cache else text.main & (regs.r1 >= 0)

    tables = {}
    for subset, mask in subsets.items():
        rows = []
        for half in (0, 1):
            q = view.q[1 - half]
            train = mask & text.main & (text.tok_half != half)
            judged = mask & returning & (text.tok_half == half)
            row = [-np.log2(q[judged]).mean() if judged.any() else 0.0]
            alphas = []
            for hit, has in ((hit_one, has_one), (hit_two, has_two)):
                alpha = fit_alpha(hit[train & has], q[train & has])
                said = np.where(has, alpha * hit + (1 - alpha) * q, q)
                row.append(-np.log2(said[judged]).mean() if judged.any() else 0.0)
                alphas.append(alpha)
            rows.append(row + [judged.sum()] + alphas)
        tables[subset] = np.array(rows)
    return tables


def fit_alpha(hit: np.ndarray, q: np.ndarray) -> float:
    if len(hit) == 0:
        return 0.0

    likelihood = np.log(ALPHAS[None, :] * hit[:, None] + (1 - ALPHAS[None, :]) * q[:, None]).sum(axis=0)
    return float(ALPHAS[likelihood.argmax()])


def case_counts(text: Text, view: View, regs: Registers, tier: np.ndarray) -> np.ndarray:
    """
    Count, for returning tokens whose core is not yet on their line, which stream held the core and who was right.

    Returns:
        Per case of `CASES` the number of tokens, own register right, other stream's register right.
    """
    fresh = text.main & tier & (regs.r1 >= 0) & ~((regs.r2 >= 0) & (regs.a2 == 0))
    own = regs.r2 >= 0
    other = regs.ro >= 0
    same = regs.r2 == regs.ro
    masks = (own & ~other, ~own & other, own & other & same, own & other & ~same)
    rows = []
    for mask in masks:
        mask = mask & fresh
        rows.append((mask.sum(), (mask & (regs.r2 == view.form)).sum(), (mask & (regs.ro == view.form)).sum()))
    return np.array(rows, float)


def depth_counts(text: Text, view: View, regs: Registers, tier: np.ndarray) -> np.ndarray:
    """
    Count how often a register is right by its age in lines (own stream: even ages, other stream: odd ages).

    Returns:
        Per age 0..MAX_LAG the number of registers and how many were right; the own stream pools ages from
        MAX_LAG up, the other stream from MAX_LAG - 1 up.
    """
    fresh = text.main & tier & (regs.r1 >= 0) & ~((regs.r2 >= 0) & (regs.a2 == 0))
    table = np.zeros((MAX_LAG + 1, 2))
    for register, age, oldest in ((regs.r2, regs.a2, MAX_LAG), (regs.ro, regs.ao, MAX_LAG - 1)):
        held = fresh & (register >= 0)
        ages = np.minimum(age[held], oldest)
        table[:, 0] += np.bincount(ages, minlength=MAX_LAG + 1)
        table[:, 1] += np.bincount(ages, weights=register[held] == view.form[held], minlength=MAX_LAG + 1)
    return table


def tier_subsets(text: Text, view: View, setup: Setup) -> dict[str, np.ndarray]:
    return {tier: view.subsets[tier] for tier in TIERS}


def control_subsets(text: Text, view: View, setup: Setup) -> dict[str, np.ndarray]:
    return {name: view.subsets[name] for name in ("ALL", "N5", "ALL once on the line", "N5 once on the line")}


def all_subsets(text: Text, view: View, setup: Setup) -> dict[str, np.ndarray]:
    if setup.feed == "all" or setup.view != "core":
        return tier_subsets(text, view, setup)
    return view.subsets


def make_view(text: Text, name: str) -> View:
    """
    Say what counts as the same thing and what as its form.

    Args:
        name: `core` (form = front and ending), `body` (core with ending; form = front) or `word` (no form).
    """
    n = len(text.tok_line)
    if name == "core":
        keys, forms = text.cores, list(zip(text.fronts, text.ends))
    elif name == "body":
        keys, forms = [core + "|" + end for core, end in zip(text.cores, text.ends)], text.fronts
    else:
        keys, forms = [text.word(token) for token in range(n)], [""] * n

    key_ids = {key: index for index, key in enumerate(dict.fromkeys(keys))}
    form_ids = {form: index for index, form in enumerate(dict.fromkeys(forms))}
    view = View(
        name=name,
        cache=name == "word",
        key=np.array([key_ids[key] for key in keys]),
        form=np.array([form_ids[form] for form in forms]),
        key_names=list(key_ids),
        n_keys=len(key_ids),
    )

    for feed, mask in (("main", text.main), ("all", np.ones(n, bool))):
        lines = [[] for _ in text.line_para]
        for token in np.flatnonzero(mask).tolist():
            lines[text.tok_line[token]].append((token, int(view.key[token]), int(view.form[token])))
        view.line_tokens[feed] = lines

    view.q = [learn_q(text, view, half) for half in (0, 1)]
    view.top5 = [key for key, _ in collections.Counter(view.key[text.main].tolist()).most_common(5)]
    view.subsets = subsets_of_view(text, view)
    return view


def learn_q(text: Text, view: View, half: int) -> np.ndarray:
    """
    Give every token the share of its form among the tokens of its key on one half of the leaves.
    """
    train = text.main & (text.tok_half == half)
    key_counts = np.bincount(view.key[train], minlength=view.n_keys)
    if view.cache:
        return (key_counts[view.key] + 0.5) / (train.sum() + 0.5 * view.n_keys)

    n_forms = int(view.form.max()) + 1
    form_counts = np.bincount(view.form[train], minlength=n_forms)
    overall = (form_counts + 0.5) / (train.sum() + 0.5 * n_forms)
    joint = view.key * n_forms + view.form
    seen = collections.Counter(joint[train].tolist())
    joint_counts = np.array([seen.get(value, 0) for value in joint.tolist()])
    return (joint_counts + KAPPA * overall[view.form]) / (key_counts[view.key] + KAPPA)


def subsets_of_view(text: Text, view: View) -> dict[str, np.ndarray]:
    everything = np.ones(len(text.tok_line), bool)
    rare = ~np.isin(view.key, view.top5)
    on_line = collections.Counter()
    before = np.zeros(len(text.tok_line), int)
    for line in view.line_tokens["main"]:
        for token, key, _ in line:
            before[token] = on_line[(text.tok_line[token], key)]
            on_line[(text.tok_line[token], key)] += 1
    times = np.array([on_line[(line, key)] for line, key in zip(text.tok_line.tolist(), view.key.tolist())])
    view.once = times == 1

    section = np.array([NEON.detailed_section(name) for name in text.folio_names])[text.tok_folio]
    hand = np.array(text.folio_hand)[text.tok_folio]
    broken = text.line_broken[text.tok_line]
    subsets = {"ALL": everything, "N5": rare, "TOP5": ~rare}
    for tier, mask in (("ALL", everything), ("N5", rare)):
        subsets |= {
            f"{tier} once on the line": mask & (times == 1),
            f"{tier} first of several": mask & (times > 1) & (before == 0),
            f"{tier} later on the line": mask & (before > 0),
            f"{tier} STARS": mask & (section == "STARS"),
            f"{tier} BALNEO": mask & (section == "BALNEO"),
            f"{tier} REST": mask & (section != "STARS") & (section != "BALNEO"),
            f"{tier} H2": mask & (hand == "H2"),
            f"{tier} H3": mask & (hand == "H3"),
            f"{tier} line with a drawing": mask & broken,
            f"{tier} line, no drawing": mask & ~broken,
            f"{tier} not the last line": mask & ~text.line_last[text.tok_line],
        }
    return subsets


def judge_pairs(text: Text, draws: int) -> None:
    print(f"\n== 4. {text.label}: pairs of the same core, form against content, {draws} dealings of lines ==")
    view = make_view(text, "core")
    pairs = Pairs.within(text, view)
    against = pair_null(text, pairs, draws)
    identity = np.arange(len(text.line_para))
    for tier in TIERS:
        table = pairs.by_distance(text, identity, pairs.pick(tier, "once"))
        rates = " ".join(f"{hit / max(n, 1):.3f}" for n, hit in table[1:7])
        counts = " ".join(f"{int(n)}" for n, _ in table[1:7])
        print(f"  form {tier}: same form at L=1..6 {rates} (pairs {counts}); core once on either line")
        print(f"  form {tier}: even minus odd {against['form ' + tier].describe(draws)}")
    shared = pairs.shared_lines(text, identity)
    print(f"  content N5: pairs (core, line, line) at L=1..6 {' '.join(str(int(n)) for n in shared[1:7])}")
    print(f"  content N5: share of even distances {against['content N5'].describe(draws)}")
    words = pair_null(text, Pairs.within(text, make_view(text, "word")), draws)
    print(f"  content, whole words outside the five most frequent: {words['content N5'].describe(draws)}")

    print("  -- outside reference: the same core in another paragraph of the leaf (1,000 resamplings of leaves) --")
    across = Pairs.across(text, view)
    for tier in TIERS:
        outside = across.pick(tier, "once")
        print(
            f"    {tier} other paragraph of the leaf: same form {across.exact[outside].mean():.3f} "
            f"({len(outside)} pairs, core once on either line)"
        )
        for name, lags in DISTANCES:
            result = against_outside(text, pairs, across, pairs.pick(tier, "once"), outside, lags)
            print(f"    {tier} {name:10s} {result}")
    print("  -- how often the core stands on the two lines --")
    for tier in TIERS:
        for times in ("once", "mixed", "several"):
            inside, outside = pairs.pick(tier, times), across.pick(tier, times)
            odd = against_outside(text, pairs, across, inside, outside, (1, 3, 5))
            even = against_outside(text, pairs, across, inside, outside, (2, 4, 6))
            print(f"    {tier} {times:8s} odd {odd} | even {even}")

    print("  -- where the parity is counted from: the same core in two paragraphs of one page, once on either line --")
    cells = ("page even, para even", "page even, para odd", "page odd, para even", "page odd, para odd")
    contrasts = (
        ("page parity", (0, 1), (2, 3)),
        ("paragraph parity", (0, 2), (1, 3)),
        ("page against paragraph", (1,), (2,)),
    )
    for tier in TIERS:
        chosen = across.pick(tier, "once")
        rng = np.random.default_rng(SEED + 7)
        found = across.parity_cells(text, identity, chosen)
        null = np.array([across.parity_cells(text, reordered(text, rng), chosen) for _ in range(draws)])
        for row, reach in enumerate(("all distances", f"at most {MAX_LAG} lines apart")):
            shown = " | ".join(
                f"{name} {found[row, cell, 1] / max(found[row, cell, 0], 1):.3f} (n={int(found[row, cell, 0])})"
                for cell, name in enumerate(cells)
            )
            print(f"    {tier}, {reach}: {shown}")
            for name, plus, minus in contrasts:
                value = contrast(found[row], plus, minus)
                values = np.array([contrast(draw[row], plus, minus) for draw in null])
                print(
                    f"      {name}: same minus other {value:+.3f} (null {values.mean():+.3f} +- {values.std():.3f}, "
                    f"reached by {(values >= value).sum()} of {draws})"
                )


def contrast(cells: np.ndarray, plus: tuple[int, ...], minus: tuple[int, ...]) -> float:
    first = cells[list(plus)].sum(axis=0)
    second = cells[list(minus)].sum(axis=0)
    return first[1] / max(first[0], 1) - second[1] / max(second[0], 1)


def pair_null(text: Text, pairs: Pairs, draws: int) -> dict[str, Against]:
    """
    Compare the form contrast (per tier) and the content share of the text with dealt lines.
    """
    rng = np.random.default_rng(SEED + 3)
    chosen = {tier: pairs.pick(tier, "once") for tier in TIERS}

    def measure(slots: np.ndarray) -> list[float]:
        return [pairs.form_contrast(text, slots, chosen[tier]) for tier in TIERS] + [pairs.content_share(text, slots)]

    found = measure(np.arange(len(text.line_para)))
    null = np.array([measure(reordered(text, rng)) for _ in range(draws)])
    names = [f"form {tier}" for tier in TIERS] + ["content N5"]
    return {name: Against(found[index], null[:, index]) for index, name in enumerate(names)}


def against_outside(
    text: Text, pairs: Pairs, across: Pairs, inside: np.ndarray, outside: np.ndarray, lags: tuple[int, ...]
) -> str:
    """
    Same-form share of pairs at the given distances minus the share in other paragraphs of the leaf.
    """
    distance = pairs.distance(text, np.arange(len(text.line_para)), inside)
    inside = inside[np.isin(distance, lags)]
    n_folios = len(text.folio_names)
    inner = np.array(
        [np.bincount(pairs.folio[inside], weights=w, minlength=n_folios) for w in (None, pairs.exact[inside])]
    )
    outer = np.array(
        [np.bincount(across.folio[outside], weights=w, minlength=n_folios) for w in (None, across.exact[outside])]
    )
    rng = np.random.default_rng(SEED + 11)
    weights = rng.multinomial(n_folios, np.full(n_folios, 1 / n_folios), size=1000)
    gaps = (weights @ inner[1]) / np.maximum(weights @ inner[0], 1) - (weights @ outer[1]) / np.maximum(
        weights @ outer[0], 1
    )
    low, high = np.percentile(gaps, [2.5, 97.5])
    rate = inner[1].sum() / max(inner[0].sum(), 1)
    gap = rate - outer[1].sum() / max(outer[0].sum(), 1)
    return f"{rate:.3f} (n={int(inner[0].sum())}), minus outside {gap:+.3f} [{low:+.3f}, {high:+.3f}]"


def show_places() -> None:
    print("\n== 5. The places of the last run in both transcriptions (s = stream by line of the paragraph) ==")
    for reading in ("zl", "it"):
        for page in load_b_pages(reading):
            if page.name not in PLACES:
                continue

            for para in page.paragraphs:
                for position, (locus, words, _) in enumerate(para):
                    if int(locus.split(".")[1]) in PLACES[page.name]:
                        print(f"  {reading.upper()} {locus:9s} s{position % 2} {' '.join(words)}")


def show_clean_pages(zl: Text) -> None:
    """
    List, paragraph by paragraph, every core that returns on another line of the clean pages.
    """
    print("\n== 6. Clean pages (his reading): cores that return on another line of the paragraph ==")
    print("  line number with the stream (a = lines 1, 3, 5.. of the paragraph, b = lines 2, 4, 6..), then the word")
    view = make_view(zl, "core")
    frequent = {view.key_names[key] for key in view.top5}
    tally = np.zeros((2, 2), int)
    for page in ("f66r", "f85r1"):
        paragraphs = collections.defaultdict(list)
        for line in harness.load_clean(page):
            words = [re.sub(r"\{([^|}]*)\|[^}]*\}", r"\1", part) for word in line.words for part in word.split(",")]
            paragraphs[line.para_idx].append((line.locus, words))

        for para in paragraphs.values():
            if len(para) < 2 or max(len(words) for _, words in para) < 3:
                continue

            uses = collections.defaultdict(list)
            for position, (locus, words) in enumerate(para):
                for word in words:
                    if re.fullmatch(r"[a-z]+", word):
                        front, core, end = split(word)
                        uses[core].append((position, locus.split(".")[1], front + core + end, (front, end)))
            print(f"  {para[0][0]} to {para[-1][0]}")
            for core, places in sorted(uses.items(), key=lambda item: -len(item[1])):
                if len({position for position, *_ in places}) < 2:
                    continue

                shown = " ".join(f"{number}{'ab'[position % 2]}:{word}" for position, number, word, _ in places)
                print(f"    `{core}`{' (top five)' if core in frequent else ''}: {shown}")
                if core in frequent:
                    continue

                for first in range(len(places)):
                    for second in range(first + 1, len(places)):
                        gap = places[second][0] - places[first][0]
                        if gap > 0:
                            tally[gap % 2, int(places[first][3] == places[second][3])] += 1
    print(
        f"  pairs of tokens of a core outside the top five on two lines of a paragraph: even distance same form "
        f"{tally[0, 1]} of {tally[0].sum()}, odd distance same form {tally[1, 1]} of {tally[1].sum()}"
    )


def load_neon():
    spec = importlib.util.spec_from_file_location("neon_canon_split", SPLITTER_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class TwoStreamsByLine:
    """
    Writer and reader with one register of last forms per stream; the line number picks the stream.

    A message is, per line, a list of (core, mark); the mark is `AS_BEFORE` or a form (front, ending).
    """

    streams = 2

    def write(self, lines: list[list[tuple[str, str | tuple[str, str]]]]) -> list[list[str]]:
        registers = [{} for _ in range(self.streams)]
        text = []
        for number, line in enumerate(lines):
            register = registers[number % self.streams] if self.streams else {}
            words = []
            for core, mark in line:
                if mark == AS_BEFORE and core not in register:
                    raise ValueError(f"the register holds no form of `{core}` to repeat")
                if mark != AS_BEFORE and register.get(core) == mark:
                    raise ValueError(f"the form of `{core}` held by the register is written as the mark")

                form = register[core] if mark == AS_BEFORE else mark
                word = form[0] + core + form[1]
                if split(word) != (form[0], core, form[1]):
                    raise ValueError(f"`{word}` does not split back into {form[0]}|{core}|{form[1]}")

                if self.streams:
                    register[core] = form
                words.append(word)
            text.append(words)
        return text

    def read(self, lines: list[list[str]]) -> list[list[tuple[str, str | tuple[str, str]]]]:
        registers = [{} for _ in range(self.streams)]
        message = []
        for number, line in enumerate(lines):
            register = registers[number % self.streams] if self.streams else {}
            marks = []
            for word in line:
                front, core, end = split(word)
                form = (front, end)
                marks.append((core, AS_BEFORE if register.get(core) == form else form))
                if self.streams:
                    register[core] = form
            message.append(marks)
        return message


class OneStream(TwoStreamsByLine):
    streams = 1


class NoMemory(TwoStreamsByLine):
    streams = 0


@dataclass
class Page:
    name: str
    hand: str
    paragraphs: list[list[tuple[str, tuple[str, ...], bool]]]


@dataclass
class Setup:
    """
    One way to run the registers.

    Args:
        view: What counts as the same thing (`core`, `body`, `word`).
        feed: Which tokens write into the registers: `main` or `all` (with the first line and the edge words).
        scope: Where the registers are emptied: at the start of a `paragraph` or of a `page`.
        rule: What picks the stream: the line number in the `paragraph` or on the `page`.
    """

    name: str
    view: str
    feed: str = "main"
    scope: str = "paragraph"
    rule: str = "paragraph"


@dataclass
class Registers:
    """
    What the registers held just before every token: form (-1 = nothing), age in lines, size.

    `1` is the single register of OneStream, `2` the token's own stream, `o` the other stream.
    """

    r1: np.ndarray
    a1: np.ndarray
    n1: np.ndarray
    r2: np.ndarray
    a2: np.ndarray
    n2: np.ndarray
    ro: np.ndarray
    ao: np.ndarray


@dataclass
class View:
    name: str
    cache: bool
    key: np.ndarray
    form: np.ndarray
    key_names: list[str]
    n_keys: int
    line_tokens: dict[str, list[list[tuple[int, int, int]]]] = field(default_factory=dict)
    q: list[np.ndarray] = field(default_factory=list)
    top5: list[int] = field(default_factory=list)
    subsets: dict[str, np.ndarray] = field(default_factory=dict)
    once: np.ndarray | None = None


@dataclass
class Against:
    found: float
    null: np.ndarray

    @property
    def reached(self) -> int:
        return int((self.null >= self.found).sum())

    def describe(self, draws: int) -> str:
        return f"{self.found:+.3f} (null {self.null.mean():+.3f} +- {self.null.std():.3f}, reached by {self.reached} of {draws})"


@dataclass
class Pairs:
    """
    Pairs of main tokens with the same key on two different lines.
    """

    line_first: np.ndarray
    line_second: np.ndarray
    exact: np.ndarray
    rare: np.ndarray
    singles: np.ndarray
    folio: np.ndarray
    key: np.ndarray
    shared: np.ndarray

    @classmethod
    def within(cls, text: Text, view: View) -> Pairs:
        """
        Pair tokens of one paragraph.
        """
        return cls.build(text, view, text.tok_para, same_paragraph=True)

    @classmethod
    def across(cls, text: Text, view: View) -> Pairs:
        """
        Pair tokens of two paragraphs of one leaf.
        """
        return cls.build(text, view, text.tok_folio, same_paragraph=False)

    @classmethod
    def build(cls, text: Text, view: View, unit: np.ndarray, same_paragraph: bool) -> Pairs:
        groups = collections.defaultdict(list)
        for token in np.flatnonzero(text.main).tolist():
            groups[(unit[token], view.key[token])].append(token)

        first, second = [], []
        for tokens in groups.values():
            if len(tokens) < 2:
                continue

            tokens = np.array(tokens)
            left, right = np.triu_indices(len(tokens), k=1)
            first.append(tokens[left])
            second.append(tokens[right])
        first = np.concatenate(first)
        second = np.concatenate(second)
        keep = text.tok_line[first] != text.tok_line[second]
        if not same_paragraph:
            keep &= text.tok_para[first] != text.tok_para[second]
        first, second = first[keep], second[keep]
        rare = view.subsets["N5"][first]
        shared = np.stack([text.tok_line[first], text.tok_line[second], view.key[first]], axis=1)[rare]
        return cls(
            line_first=text.tok_line[first],
            line_second=text.tok_line[second],
            exact=(view.form[first] == view.form[second]).astype(float),
            rare=rare,
            singles=view.once[first].astype(int) + view.once[second].astype(int),
            folio=text.tok_folio[first],
            key=view.key[first],
            shared=np.unique(shared, axis=0),
        )

    def pick(self, tier: str, times: str) -> np.ndarray:
        """
        Choose pairs by tier (`ALL`, `N5`) and by whether the key stands once on both lines, one or neither.
        """
        wanted = self.singles == {"once": 2, "mixed": 1, "several": 0}[times]
        if tier == "N5":
            wanted &= self.rare
        return np.flatnonzero(wanted)

    def distance(self, text: Text, slots: np.ndarray, chosen: np.ndarray) -> np.ndarray:
        position = text.line_pos[slots]
        return np.abs(position[self.line_first[chosen]] - position[self.line_second[chosen]])

    def by_distance(self, text: Text, slots: np.ndarray, chosen: np.ndarray) -> np.ndarray:
        """
        Count pairs and same-form pairs per line distance 0..MAX_LAG (the last one pools the rest).
        """
        distance = np.minimum(self.distance(text, slots, chosen), MAX_LAG)
        return np.stack(
            [
                np.bincount(distance, minlength=MAX_LAG + 1),
                np.bincount(distance, weights=self.exact[chosen], minlength=MAX_LAG + 1),
            ],
            axis=1,
        )

    def form_contrast(self, text: Text, slots: np.ndarray, chosen: np.ndarray) -> float:
        table = self.by_distance(text, slots, chosen)
        even = table[[2, 4, 6]].sum(axis=0)
        odd = table[[1, 3, 5]].sum(axis=0)
        return even[1] / max(even[0], 1) - odd[1] / max(odd[0], 1)

    def shared_lines(self, text: Text, slots: np.ndarray) -> np.ndarray:
        """
        Count distinct (key, line, line) per line distance, keys outside the five most frequent.
        """
        position = text.line_pos[slots]
        distance = np.minimum(np.abs(position[self.shared[:, 0]] - position[self.shared[:, 1]]), MAX_LAG)
        return np.bincount(distance, minlength=MAX_LAG + 1)

    def content_share(self, text: Text, slots: np.ndarray) -> float:
        shared = self.shared_lines(text, slots)
        return shared[[2, 4, 6]].sum() / max(shared[1:7].sum(), 1)

    def parity_cells(self, text: Text, slots: np.ndarray, chosen: np.ndarray) -> np.ndarray:
        """
        Split pairs across paragraphs by the parity of the page distance and of the in-paragraph difference.

        Returns:
            Table (all distances / near, cell, [pairs, same form]); cells: page even and paragraph even, page even
            and paragraph odd, page odd and paragraph even, both odd.
        """
        page = text.line_page[slots]
        position = text.line_pos[slots]
        first, second = self.line_first[chosen], self.line_second[chosen]
        apart = np.abs(page[first] - page[second])
        cell = 2 * (apart % 2) + np.abs(position[first] - position[second]) % 2
        exact = self.exact[chosen]
        rows = []
        for near in (np.ones(len(chosen), bool), apart <= MAX_LAG):
            rows.append(
                np.stack(
                    [np.bincount(cell[near], minlength=4), np.bincount(cell[near], weights=exact[near], minlength=4)],
                    axis=1,
                )
            )
        return np.array(rows)


@dataclass
class Text:
    label: str
    interior_lines: bool = False
    folio_names: list[str] = field(default_factory=list)
    folio_hand: list[str] = field(default_factory=list)
    folio_half: list[int] = field(default_factory=list)
    para_folio: list[int] = field(default_factory=list)
    line_para: list[int] = field(default_factory=list)
    line_pos: list[int] = field(default_factory=list)
    line_last: list[bool] = field(default_factory=list)
    line_page: list[int] = field(default_factory=list)
    line_broken: list[bool] = field(default_factory=list)
    line_locus: list[str] = field(default_factory=list)
    tok_line: list[int] = field(default_factory=list)
    tok_edge: list[bool] = field(default_factory=list)
    fronts: list[str] = field(default_factory=list)
    cores: list[str] = field(default_factory=list)
    ends: list[str] = field(default_factory=list)

    def frozen(self) -> Text:
        """
        Turn the columns into arrays and derive what every token belongs to.
        """
        for name in (
            "folio_half",
            "para_folio",
            "line_para",
            "line_pos",
            "line_last",
            "line_page",
            "line_broken",
            "tok_line",
            "tok_edge",
        ):
            setattr(self, name, np.array(getattr(self, name)))
        self.line_folio = self.para_folio[self.line_para]
        self.tok_para = self.line_para[self.tok_line]
        self.tok_folio = self.line_folio[self.tok_line]
        self.tok_half = self.folio_half[self.tok_folio]
        self.main = ~self.tok_edge & (self.line_pos[self.tok_line] > 0)
        if self.interior_lines:
            self.main &= ~self.line_last[self.tok_line]
        return self

    def word(self, token: int) -> str:
        return self.fronts[token] + self.cores[token] + self.ends[token]


NEON = load_neon()

if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
