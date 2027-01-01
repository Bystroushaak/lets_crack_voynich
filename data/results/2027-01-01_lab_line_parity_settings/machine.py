#!/usr/bin/env python3
"""
Two settings alternating by line inside a paragraph (`TwoSettingsByLine`), Currier B prose.

Inscriptions: none. The table comes from the text; this is a program of the hand, the wheel is not
in the model.

Question
    The aid has two settings, A and B, and the hand alternates them line by line (A B A B, every
    paragraph carries its own phase). A word is a core and its dress (front P and ending E); which
    dress a core gets depends on the setting of the line. A core that returns on another line of the
    paragraph then wears the same dress an even number of lines away and another dress an odd number
    away. Known (neon_astrolab, `cross-line-body-front-flip`): the front of a returning rare body
    does that. Not measured before: (1) does the ending do the same, (2) the split of same-core pairs
    into SAME / DIFF_P / DIFF_E / DIFF_PE per line distance 1 to 6, (3) do P and E change on the
    same pairs.

Decomposition (imported, not mine)
    `morph_pme_split`, `FINE_ENDS`, `unpack_bench_state` and the `V4_CORE_ONLY` collapse of `e` runs
    from `data/results/2027-01-01_lab_core_lag_and_latin_fusion/machine.py`. Words are merged the
    way that splitter merges them: the gallows inside a second bench is unpacked first, runs of `e`
    inside the core are one `e`. Words with a sign outside a to z are left out but keep their place.

Measure
    Tokens: interior words (1..n-2) of interior lines (not the first, not the last) of a paragraph.
    The line distance L is the true distance of the lines in the paragraph (no line is dropped).
    A pair is two tokens with the same key on two lines of one paragraph; in the main view the key
    stands exactly once among the interior words of either line. Channels: P given core, E given
    core, P given core and E, E given core and P, the whole dress given core, the length of `e` runs
    given the rest of the word, `k` against `t` given the rest of the word. Per L = 1..6: the share
    of pairs whose value differs. Main number (fixed here): pooled share over L = 3, 5 minus pooled
    share over L = 2, 4, 6 (`odd-even`, free of L = 1), channel E given core, keys outside the five
    most frequent. Beside it L3 - L2 and the same with L = 1.

Null (same code)
    The interior lines of every paragraph in another order, whole lines, 200 times. Keeps the words
    of the paragraph, every seam inside a line and the first and last line; removes the order of
    lines. Three seeds for the main number.

Control (planted, on the words of B, same lines and paragraphs, lines reordered first)
    (a) only the front follows the setting, (b) only the ending, (c) front and ending together from
    one joint table, (ab) front and ending each from its table, each token obeying in P and in E
    independently. Strength = share of tokens that obey: 1.0, 0.5, 0.25; five texts each. The E test
    is usable when it leaves (a) and the unplanted base at zero and sees (b) and (c) at strength 0.5
    (at most 2 of 200 reorderings reach the text, in at least 4 of 5 texts).
    `Together`: covariance of `P differs` and `E differs` inside the odd and inside the even
    distances, on a base where the endings were first re-dealt among the tokens of a core (so the
    base carries no P-E tie of its own). The test is usable when (c) and (ab) do not overlap at
    strength 0.5. On the text it is one-sided: a covariance under the (c) plant of matching strength
    speaks against `together`; a high one does not confirm it, because a tie of P and E inside the
    word (known, m92) gives the same.
    Machine: `read(write(x)) == x` on 200 messages (middles of real paragraphs, random phase).

Prediction of the theory, written before the first run on the text
    1. E given core: odd-even above the null in ZL and IT (at most 10 of 200 reorderings reach it),
       L = 2 under the null and L = 3 above it, the same sign in both halves of the leaves.
    2. Four-way: SAME above the null at L = 2, 4, 6 and under it at L = 1, 3, 5; DIFF_PE the other
       way round.
    3. Period 2, not 3 or 4: the share at L = 2 is under the null (four copies of the row would put
       it above and the drop at L = 4).
    4. The table learnt on one half of the leaves says the dress of a returning core on the other
       half more often than on reordered lines, and at odd distances more often than `same again`.
    What refutes it: the E test usable and E given core odd-even reached by more than 10 of 200
    reorderings in ZL or in IT. Then the alternation is a matter of the front only.
    My own guess before the run: the front repeats neon's result at the level of cores; the ending
    shows at most a third of the front's contrast.

Added after the first run on the text (post hoc; every such block says so in the output)
    The first run passed prediction 1 and failed prediction 4, and the null of reordered lines is a
    mixture of odd and even distances: a text that only holds the dress at even distances sits
    above that null at odd distances without changing anything there. So:
    - Outside reference: the same share among pairs of the same key in other paragraphs of the same
      leaf, and in the same paragraph seven and more lines away; intervals from 1,000 resamplings of
      leaves. Two settings with one table put odd distances above the reference as far as even ones
      are under it. Planted control for this: (c) against `own` (either parity class of lines of a
      paragraph holds its own dress of a core, the two drawn independently of each other).
    - Who carries it: pairs split by whether the key stands once or more often on either line.
    - The held-out table also for keys outside the five most frequent, and on the planted texts.
    - Ending families (`y`, `n`, `l`, `r`, `m`): does the family alternate, or the form inside it.
    - Words: a core on three consecutive lines in the same word on the outer two.
    - Without any decomposition: how many pairs of the same whole word stand at each distance,
      and whether the hold at even distances sits on lines of one parity counted from the
      paragraph start.

Run from the repository root or a worktree (about one minute with `--stage all`):
    timeout -s KILL 1500 python3 -B \\
        data/results/2027-01-01_lab_line_parity_settings/machine.py --stage plants
    timeout -s KILL 1500 python3 -B \\
        data/results/2027-01-01_lab_line_parity_settings/machine.py --stage text
"""

from __future__ import annotations

import re
import sys
import time
import random
import argparse
import collections
import numpy as np
import importlib.util
from pathlib import Path
from dataclasses import field
from dataclasses import replace
from dataclasses import dataclass
from collections.abc import Callable
from collections.abc import Iterator

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
if str(LAB) not in sys.path:
    sys.path.insert(0, str(LAB))

import harness

SEED = 20270101
MAX_LAG = 8
ODD = (3, 5)
EVEN = (2, 4, 6)
TIERS = {"ALL": 0, "N5": 5, "N40": 40}
STRENGTHS = (1.0, 0.5, 0.25)
FOUR_WAY = ("EXACT", "E_RUN_ONLY", "DIFF_P", "DIFF_E", "DIFF_PE")
OUTSIDE = ("odd 1,3,5", "even 2,4,6", "same paragraph 7+", "other paragraph")
END_FAMILIES = {
    "y": ("eedy", "edy", "ody", "dy", "ey", "y"),
    "n": ("aiin", "ain", "iin", "in"),
    "l": ("ol", "al", "l"),
    "r": ("or", "ar", "r"),
    "m": ("am", "om"),
}
SPLITTER_PATH = LAB.parent / "2027-01-01_lab_core_lag_and_latin_fusion/machine.py"


def main() -> None:
    args = parse_args()
    started = time.time()
    texts = {reading: load_text(reading) for reading in ("zl", "it")}
    describe(texts)
    check_round_trip(texts["zl"])

    if args.stage in ("plants", "all"):
        run_gate(texts["zl"], args.draws, args.plant_texts)

    if args.stage in ("text", "all"):
        for reading in ("zl", "it"):
            judge_text(texts[reading], args.draws)
            judge_whole_words(texts[reading], args.draws)
        for reading in ("zl", "it"):
            judge_held_out(texts[reading], args.draws)
        show_clean_pages(texts["zl"])
        show_words(texts["zl"])

    print(f"\nelapsed {time.time() - started:.0f} s")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    parser.add_argument("--stage", choices=("plants", "text", "all"), default="all")
    parser.add_argument("--draws", type=int, default=200, help="reorderings of lines per null")
    parser.add_argument("--plant-texts", type=int, default=5, help="planted texts per kind and strength")
    return parser.parse_args()


def load_text(reading: str) -> Text:
    by_folio = harness.load_b(reading, min_words=1)
    _, meta = SPLITTER.load_b_paras_and_meta(reading)

    text = Text(label=reading.upper())
    for folio in sorted(by_folio):
        for para in by_folio[folio]:
            para_id = len(text.folio_of_para)
            text.folio_of_para.append(folio)
            text.meta_of_para.append(meta.get(folio, {"section": "OTHER", "hand": "H-", "oe": "ODD"}))
            for index, line in enumerate(para):
                line_id = len(text.para_of_line)
                inner = 0 < index < len(para) - 1
                text.para_of_line.append(para_id)
                text.pos_of_line.append(index)
                text.inner_line.append(inner)
                text.locus_of_line.append(line.locus)
                add_tokens(text, line_id, line.words, inner)

    return text.frozen()


def add_tokens(text: Text, line_id: int, words: tuple[str, ...], inner_line: bool) -> None:
    for index, word in enumerate(words):
        if not re.fullmatch(r"[a-z]+", word):
            continue

        front, middle, end = SPLITTER.morph_pme_split(word)
        text.tok_line.append(line_id)
        text.tok_inner.append(inner_line and 0 < index < len(words) - 1)
        text.fronts.append(front)
        text.middles.append(middle)
        text.ends.append(end)


def describe(texts: dict[str, Text]) -> None:
    print("== 0. Text ==")
    for text in texts.values():
        words = text.column("w")
        back = sum(1 for i in range(len(words)) if reads_back(text.fronts[i], text.middles[i], text.ends[i]))
        print(
            f"  {text.label}: {len(set(text.folio_of_para))} leaves, {len(text.folio_of_para)} paragraphs, "
            f"{len(text.pos_of_line)} lines ({int(text.inner_line.sum())} interior), {len(words)} words "
            f"({int(text.tok_inner.sum())} interior of interior lines), {len(set(text.column('c')))} cores; "
            f"P+M+E splits back to itself in {back} of {len(words)}"
        )


def check_round_trip(text: Text) -> None:
    """
    Write real paragraphs of middles with the machine and read them back.
    """
    print("\n== 1. Machine: read(write(x)) == x ==")
    machine = TwoSettingsByLine(learn_table(text, all_paragraphs(text)))
    two = sum(1 for first, second in machine.table.values() if first != second)
    print(f"  table learnt on {text.label}: {len(machine.table)} cores, {two} with two dresses")

    rng = random.Random(SEED)
    messages = list(writable_messages(text, machine))
    rng.shuffle(messages)
    messages = messages[:200]
    ok = 0
    with_phase = 0
    for lines in messages:
        phase = rng.randrange(2)
        middles, seen = machine.read(machine.write(lines, phase))
        if seen is None:
            same_text = machine.write(lines, 0) == machine.write(lines, 1)
            ok += int(middles == lines and same_text)
            continue

        with_phase += 1
        ok += int(middles == lines and seen == phase)

    print(f"  round trip {ok} of {len(messages)} messages (phase read back in {with_phase})")
    if ok != len(messages):
        raise ValueError("the machine does not read back what it writes")

    for core in ("t", "ted", "k", "kch"):
        if core in machine.table:
            first, second = machine.table[core]
            print(
                f"  core `{core}`: setting A `{first[0]}|{core}|{first[1]}`, setting B `{second[0]}|{core}|{second[1]}`"
            )


def all_paragraphs(text: Text) -> np.ndarray:
    return np.ones(len(text.folio_of_para), bool)


def writable_messages(text: Text, machine: TwoSettingsByLine) -> Iterator[list[list[str]]]:
    """
    Yield interior lines of paragraphs as lists of middles the machine can write in both settings.
    """
    by_line = collections.defaultdict(list)
    for i in np.flatnonzero(text.tok_inner):
        middle = text.middles[i]
        dresses = machine.table.get(collapse(middle))
        if dresses and all(reads_back(front, middle, end) for front, end in dresses):
            by_line[int(text.tok_line[i])].append(middle)

    by_para = collections.defaultdict(list)
    for line_id in sorted(by_line):
        by_para[int(text.para_of_line[line_id])].append(by_line[line_id])

    for lines in by_para.values():
        if len(lines) >= 2:
            yield lines


def learn_table(text: Text, para_mask: np.ndarray) -> dict[str, tuple[Dress, Dress]]:
    """
    Take the two most frequent dresses of every core; a core seen in one dress gets it twice.
    """
    seen = collections.defaultdict(collections.Counter)
    cores = text.column("c")
    for i in np.flatnonzero(text.tok_inner & para_mask[text.tok_para]):
        seen[cores[i]][(text.fronts[i], text.ends[i])] += 1

    table = {}
    for core, dresses in seen.items():
        ranked = [dress for dress, count in dresses.most_common(2) if count >= 2]
        if ranked:
            table[core] = (ranked[0], ranked[-1])
    return table


def run_gate(text: Text, draws: int, n_texts: int) -> None:
    print(
        f"\n== 2. Planted texts on the words of {text.label} (lines reordered first), {n_texts} texts each, {draws} reorderings =="
    )
    print("  odd-even = pooled share of differing pairs at L=3,5 minus at L=2,4,6, keys outside the five most frequent")
    print("  seen = texts where at most 2 of the reorderings reach the text")
    everything = all_paragraphs(text)
    rows = [("none", 0.0)] + [(kind, strength) for kind in ("a", "b", "c", "ab") for strength in STRENGTHS]
    for kind, strength in rows:
        found = {"E|core": [], "P|core": []}
        for index in range(n_texts):
            planted = plant(text, kind, strength, SEED + 1000 * index + 7, decoupled=False)
            for channel in (E_CORE, P_CORE):
                pairs = build_pairs(planted, channel, everything, "N5")
                result = against_reordered_lines(planted, pairs, draws, SEED + index)
                found[channel.name].append(result.stat("odd-even"))

        cells = " | ".join(gate_cell(name, stats, draws) for name, stats in found.items())
        print(f"  plant {kind:<4} strength {strength:4.2f} | {cells}")

    print("\n  Together: covariance of `P differs` and `E differs` inside odd (1,3,5) and even (2,4,6) distances,")
    print("  base with endings re-dealt among the tokens of a core; range over the texts")
    for kind, strength in [("none", 0.0)] + [(kind, strength) for strength in STRENGTHS for kind in ("c", "ab")]:
        values = []
        for index in range(n_texts):
            planted = plant(text, kind, strength, SEED + 1000 * index + 7, decoupled=True)
            pairs = build_pairs(planted, FOUR, everything, "N5")
            values.append(tie_inside_parity(lag_table(pairs, planted.pos_of_line, len(FOUR_WAY))))
        print(f"  plant {kind:<4} strength {strength:4.2f} | covariance {min(values):+.4f} to {max(values):+.4f}")

    print("\n  Post hoc controls (added after the first run on the text), one planted text each")
    print(
        "  outside reference, E given core, keys outside top 5: share of differing pairs, difference to other paragraphs of the leaf"
    )
    for kind, strength in (("none", 0.0), ("c", 1.0), ("c", 0.5), ("own", 1.0), ("own", 0.5)):
        planted = plant(text, kind, strength, SEED + 7, decoupled=False)
        print(f"  plant {kind:<4} strength {strength:4.2f} | {against_outside(planted, E_CORE, 1)}")

    print("  table learnt on the ODD leaves says the returning core on the EVEN leaves, keys outside top 5")
    for kind, strength in (("none", 0.0), ("c", 1.0), ("c", 0.5), ("own", 1.0)):
        planted = plant(text, kind, strength, SEED + 7, decoupled=False)
        halves = subsets(planted)
        for channel in (E_CORE, PE_CORE):
            line = held_out_line(planted, channel, halves["ODD"], halves["EVEN"], "N5", draws)
            print(f"  plant {kind:<4} strength {strength:4.2f} | {channel.name:<8} {line}")


def gate_cell(name: str, stats: list[Summary], draws: int) -> str:
    values = [s.obs for s in stats]
    reached = [s.p_hi for s in stats]
    seen = sum(1 for p in reached if p <= draws // 100)
    return (
        f"{name} odd-even {min(values):+.3f} to {max(values):+.3f}, "
        f"reached by {min(reached)} to {max(reached)} of {draws}, seen {seen} of {len(stats)}"
    )


def plant(text: Text, kind: str, strength: float, seed: int, decoupled: bool) -> Text:
    """
    Reorder the lines of every paragraph and dress the cores by the setting of their line.

    Args:
        text: The real text; its words, lines and paragraphs are kept.
        kind: `none`, `a` (front only), `b` (ending only), `c` (joint dress from one table), `ab`
            (front and ending, each token obeying in either independently), `own` (either parity
            class of lines of a paragraph holds its own dress of a core, drawn from the dresses the
            core wears in the text; no table across paragraphs).
        strength: Share of tokens that obey.
        seed: Seed of the reordering, the tables, the phases and the obeying tokens.
        decoupled: Re-deal the endings among the tokens of a core before planting.

    Returns:
        A text of the same shape with planted fronts and endings.
    """
    rng = random.Random(seed)
    base = replace(text, pos_of_line=reordered_positions(text, np.random.default_rng(seed)), cache={})
    fronts = list(base.fronts)
    ends = list(base.ends)
    if decoupled:
        ends = redealt_ends(base, rng)
    if kind == "none":
        return replace(base, fronts=fronts, ends=ends, cache={})

    cores = base.column("c")
    worn = dresses_worn(cores, fronts, ends)
    tables = planted_tables(worn, rng)
    phases = [rng.randrange(2) for _ in base.folio_of_para]
    held: dict[tuple[int, int, str], Dress] = {}
    for i, core in enumerate(cores):
        line_id = int(base.tok_line[i])
        para = int(base.para_of_line[line_id])
        setting = (int(base.pos_of_line[line_id]) + phases[para]) % 2
        if kind == "own":
            if (para, setting, core) not in held:
                dresses = sorted(worn[core])
                held[(para, setting, core)] = rng.choices(dresses, weights=[worn[core][d] for d in dresses])[0]
            front, end = held[(para, setting, core)]
        elif core in tables:
            front, end = tables[core][setting]
        else:
            continue

        obey_front = rng.random() < strength
        obey_end = rng.random() < strength if kind == "ab" else obey_front
        new_front = front if obey_front and kind != "b" else fronts[i]
        new_end = end if obey_end and kind != "a" else ends[i]
        if reads_back(new_front, base.middles[i], new_end):
            fronts[i] = new_front
            ends[i] = new_end

    return replace(base, fronts=fronts, ends=ends, cache={})


def reordered_positions(text: Text, rng: np.random.Generator) -> np.ndarray:
    """
    Put the interior lines of every paragraph in a random order; first and last lines stay.
    """
    inner = text.inner_index
    order = np.lexsort((rng.random(len(inner)), text.para_of_line[inner]))
    positions = text.pos_of_line.copy()
    positions[inner[order]] = text.pos_of_line[inner]
    return positions


def redealt_ends(text: Text, rng: random.Random) -> list[str]:
    by_core = collections.defaultdict(list)
    for i, core in enumerate(text.column("c")):
        by_core[core].append(i)

    ends = list(text.ends)
    for members in by_core.values():
        dealt = [text.ends[i] for i in members]
        rng.shuffle(dealt)
        for i, end in zip(members, dealt):
            if reads_back(text.fronts[i], text.middles[i], end):
                ends[i] = end
    return ends


def dresses_worn(cores: list[str], fronts: list[str], ends: list[str]) -> dict[str, collections.Counter]:
    worn = collections.defaultdict(collections.Counter)
    for core, front, end in zip(cores, fronts, ends):
        worn[core][(front, end)] += 1
    return worn


def planted_tables(worn: dict[str, collections.Counter], rng: random.Random) -> dict[str, tuple[Dress, Dress]]:
    """
    Give every core two dresses from the ones it wears in the text, differing in front and ending.
    """
    tables = {}
    for core in sorted(worn):
        dresses = sorted(worn[core])
        first = rng.choices(dresses, weights=[worn[core][d] for d in dresses])[0]
        others = [d for d in dresses if d[0] != first[0] and d[1] != first[1]]
        if others:
            second = rng.choices(others, weights=[worn[core][d] for d in others])[0]
            tables[core] = (first, second)
    return tables


def judge_text(text: Text, draws: int) -> None:
    label = text.label
    everything = all_paragraphs(text)
    print(f"\n== 3. {label}: returning cores by line distance, text against {draws} reorderings of lines ==")

    print(f"\n  3a. {label}, all of B, keys outside the five most frequent, key once per line")
    main = {}
    for channel in (P_CORE, E_CORE, PE_CORE, P_STRICT, E_STRICT):
        pairs = build_pairs(text, channel, everything, "N5")
        main[channel.name] = against_reordered_lines(text, pairs, draws, SEED)
        print_lag_rows(channel.name, main[channel.name])

    print(f"\n  3b. {label}, main number over three seeds (reached by k of {draws})")
    for channel in (P_CORE, E_CORE):
        pairs = build_pairs(text, channel, everything, "N5")
        reached = [against_reordered_lines(text, pairs, draws, SEED + 11 * k).stat("odd-even").p_hi for k in range(3)]
        print(f"    {channel.name:<10} odd-even {main[channel.name].stat('odd-even').obs:+.3f}, reached by {reached}")

    print(f"\n  3c. {label}, period: which distances hold (share at other distances minus share at multiples, L=2..8)")
    for channel in (P_CORE, E_CORE):
        result = main[channel.name]
        cells = [f"{name} {result.stat(name)}" for name in ("period2", "period3", "period4")]
        print(f"    {channel.name:<10} " + " | ".join(cells))
        print(f"    {'':<10} share at L=2 {result.stat('L2').low_text()} | at L=4 {result.stat('L4').low_text()}")

    print(f"\n  3d. {label}, four-way split of same-core pairs per distance (share of pairs, text / null mean)")
    four = against_reordered_lines(text, build_pairs(text, FOUR, everything, "N5"), draws, SEED, len(FOUR_WAY))
    print_four_way(four)
    print(
        f"    P differs and E differs inside odd and inside even distances: covariance {tie_inside_parity(four.obs):+.4f} "
        f"(all distances 1..6 pooled {tie_pooled(four.obs):+.4f})"
    )

    print(f"\n  3e. {label}, how rare the key is (ALL, outside top 5, outside top 40)")
    for channel in (P_CORE, E_CORE):
        for tier in TIERS:
            pairs = build_pairs(text, channel, everything, tier)
            print_compact(f"{channel.name} {tier}", against_reordered_lines(text, pairs, draws, SEED))

    print(f"\n  3f. {label}, sections, hands and halves of the leaves (keys outside top 5)")
    for name, mask in subsets(text).items():
        for channel in (P_CORE, E_CORE):
            pairs = build_pairs(text, channel, mask, "N5")
            print_compact(f"{name} {channel.name}", against_reordered_lines(text, pairs, draws, SEED))

    print(
        f"\n  3g. {label}, who carries it: how often the key stands on either line; and only neighbours (no line with the key between)"
    )
    for channel in (P_CORE, E_CORE):
        for lines in ("once", "once-multi", "multi-multi", "any"):
            pairs = build_pairs(text, channel, everything, "N5", lines)
            print_compact(f"{channel.name} {lines}", against_reordered_lines(text, pairs, draws, SEED))
        key_lines = build_key_lines(text, channel, everything, "N5")
        print_compact(f"{channel.name} neighbours", against_reordered_lines(text, key_lines, draws, SEED))

    print(f"\n  3h. {label}, other channels (keys outside top 5; for `rest` the rest of the word is the same)")
    for channel in (E_FAMILY, E_INSIDE, E_RUN, K_OR_T):
        pairs = build_pairs(text, channel, everything, "N5")
        print_compact(channel.name, against_reordered_lines(text, pairs, draws, SEED))

    print(
        f"\n  3i. {label}, POST HOC: outside reference (keys outside top 5, key once per line, 1,000 resamplings of leaves)"
    )
    for channel in (P_CORE, E_CORE, PE_CORE, P_STRICT, E_STRICT, E_RUN):
        print(f"    {channel.name:<10} differs | {against_outside(text, channel, 1)}")
    print(f"    {'4way':<8} EXACT   | {against_outside(text, FOUR, FOUR_WAY.index('EXACT'))}")
    print(f"    {'4way':<8} DIFF_PE | {against_outside(text, FOUR, FOUR_WAY.index('DIFF_PE'))}")


def judge_whole_words(text: Text, draws: int) -> None:
    """
    Count returns of a whole word by line distance, with no split into core and dress.
    """
    label = text.label
    everything = all_paragraphs(text)
    print(
        f"\n  3j. {label}, POST HOC, no decomposition: pairs of the same key by distance, text / null mean (key once per line)"
    )
    for channel, tier in ((WORD, "ALL"), (WORD, "N5"), (P_CORE, "N5")):
        result = against_reordered_lines(text, build_pairs(text, channel, everything, tier), draws, SEED)
        counts = " ".join(
            f"{int(result.obs[lag].sum())}/{result.null[:, lag].sum(axis=1).mean():.0f}" for lag in range(1, 7)
        )
        key = "word" if channel is WORD else "core"
        print(f"    same {key} {tier:<3} L1..6 {counts} | share of L=2,4,6 among L=2..6 {result.stat('even-returns')}")

    four = build_pairs(text, FOUR, everything, "N5")
    lag = np.abs(text.pos_of_line[four.line_a] - text.pos_of_line[four.line_b])
    exact = four.category == FOUR_WAY.index("EXACT")
    cells = []
    for parity, name in ((1, "second, fourth.. line"), (0, "third, fifth.. line")):
        chosen = np.isin(lag, EVEN) & (text.pos_of_line[four.line_a] % 2 == parity)
        cells.append(f"both on a {name} of the paragraph {int((exact & chosen).sum())} of {int(chosen.sum())}")
    print(f"    same core at an even distance, EXACT: {' | '.join(cells)}")


def subsets(text: Text) -> dict[str, np.ndarray]:
    meta = text.meta_of_para
    return {
        "STARS": np.array([m["section"] == "STARS" for m in meta]),
        "BALNEO": np.array([m["section"] == "BALNEO" for m in meta]),
        "REST": np.array([m["section"] not in ("STARS", "BALNEO") for m in meta]),
        "H2": np.array([m["hand"] == "H2" for m in meta]),
        "H3": np.array([m["hand"] == "H3" for m in meta]),
        "ODD": np.array([m["oe"] == "ODD" for m in meta]),
        "EVEN": np.array([m["oe"] == "EVEN" for m in meta]),
    }


def build_pairs(text: Text, channel: Channel, para_mask: np.ndarray, tier: str, lines: str = "once") -> Pairs:
    """
    Collect pairs of interior tokens with the same key on two lines of one paragraph.

    Args:
        text: The text.
        channel: What is held (key) and what is compared (value).
        para_mask: Paragraphs that take part.
        tier: Which keys are left out as too frequent (`TIERS`), counted over the whole text.
        lines: `once` = the key stands once among the interior words of either line (main view),
            `once-multi` = once on one line and more often on the other, `multi-multi`, `any`.

    Returns:
        The pairs with the lines of both tokens and the category of the pair.
    """
    keys, values, candidates = channel_tokens(text, channel)
    banned = frequent_keys(keys, candidates, tier)
    per_line = collections.Counter((int(text.tok_line[i]), keys[i]) for i in candidates)

    groups = collections.defaultdict(list)
    for i in candidates:
        para = int(text.tok_para[i])
        if para_mask[para] and keys[i] not in banned:
            groups[(para, keys[i])].append((i, int(text.tok_line[i]), per_line[(int(text.tok_line[i]), keys[i])] == 1))

    key_ids: dict[tuple, int] = {}
    value_ids: dict[tuple, int] = {}
    rows = []
    for (_, key), members in groups.items():
        key_id = key_ids.setdefault(key, len(key_ids))
        for a, (i, line_i, alone_i) in enumerate(members):
            for j, line_j, alone_j in members[a + 1 :]:
                if line_i == line_j or not wanted_pair(lines, alone_i, alone_j):
                    continue
                rows.append(
                    (
                        line_i,
                        line_j,
                        channel.category(values[i], values[j]),
                        key_id,
                        value_ids.setdefault(values[i], len(value_ids)),
                        value_ids.setdefault(values[j], len(value_ids)),
                    )
                )

    table = np.array(rows, dtype=np.int64).reshape(-1, 6)
    return Pairs(table[:, 0], table[:, 1], table[:, 2], table[:, 3], table[:, 4], table[:, 5], key_ids, value_ids)


def wanted_pair(lines: str, alone_first: bool, alone_second: bool) -> bool:
    if lines == "any":
        return True
    if lines == "once":
        return alone_first and alone_second
    if lines == "multi-multi":
        return not alone_first and not alone_second
    if lines == "once-multi":
        return alone_first != alone_second
    raise ValueError(lines)


def channel_tokens(text: Text, channel: Channel) -> tuple[list[tuple], list[tuple], list[int]]:
    keys = list(zip(*(text.column(name) for name in channel.key)))
    values = list(zip(*(text.column(name) for name in channel.value)))
    needed = text.column(channel.need) if channel.need else None
    candidates = [int(i) for i in np.flatnonzero(text.tok_inner) if needed is None or needed[i]]
    return keys, values, candidates


def frequent_keys(keys: list[tuple], candidates: list[int], tier: str) -> set[tuple]:
    counts = collections.Counter(keys[i] for i in candidates)
    return {key for key, _ in counts.most_common(TIERS[tier])}


def build_key_lines(text: Text, channel: Channel, para_mask: np.ndarray, tier: str) -> KeyLines:
    """
    List every interior line that holds a key in any word, for pairs with no such line between.

    A line is a member when the key stands once among its interior words; a line that holds the key
    only at an edge or several times just blocks the pair across it.
    """
    keys, values, candidates = channel_tokens(text, channel)
    banned = frequent_keys(keys, candidates, tier)
    needed = text.column(channel.need) if channel.need else None
    inner = set(candidates)

    lines: dict[tuple, list[int]] = collections.defaultdict(list)
    for i in range(len(keys)):
        line_id = int(text.tok_line[i])
        para = int(text.tok_para[i])
        if not text.inner_line[line_id] or not para_mask[para] or keys[i] in banned:
            continue
        if needed is not None and not needed[i]:
            continue
        lines[(para, keys[i], line_id)].append(i)

    group_ids: dict[tuple, int] = {}
    value_ids: dict[tuple, int] = {}
    rows = []
    for (para, key, line_id), members in lines.items():
        interior = [i for i in members if i in inner]
        value = value_ids.setdefault(values[interior[0]], len(value_ids)) if len(interior) == 1 else -1
        rows.append((group_ids.setdefault((para, key), len(group_ids)), line_id, value))

    table = np.array(rows, dtype=np.int64).reshape(-1, 3)
    return KeyLines(table[:, 0], table[:, 1], table[:, 2])


def against_reordered_lines(
    text: Text, pairs: Pairs | KeyLines, draws: int, seed: int, n_categories: int = 2
) -> Result:
    rng = np.random.default_rng(seed)
    obs = lag_table(pairs, text.pos_of_line, n_categories)
    null = np.stack([lag_table(pairs, reordered_positions(text, rng), n_categories) for _ in range(draws)])
    return Result(obs, null)


def lag_table(pairs: Pairs | KeyLines, positions: np.ndarray, n_categories: int) -> np.ndarray:
    """
    Count pairs by line distance (rows 0..MAX_LAG, row 0 unused) and category (columns).
    """
    if isinstance(pairs, KeyLines):
        lag, category = neighbours_without_key_between(pairs, positions)
    else:
        lag = np.abs(positions[pairs.line_a] - positions[pairs.line_b])
        category = pairs.category

    near = (lag >= 1) & (lag <= MAX_LAG)
    counts = np.bincount(lag[near] * n_categories + category[near], minlength=(MAX_LAG + 1) * n_categories)
    return counts.reshape(MAX_LAG + 1, n_categories)


def neighbours_without_key_between(key_lines: KeyLines, positions: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    place = positions[key_lines.line]
    order = np.lexsort((place, key_lines.group))
    group = key_lines.group[order]
    value = key_lines.value[order]
    place = place[order]
    paired = (group[1:] == group[:-1]) & (value[1:] >= 0) & (value[:-1] >= 0)
    lag = (place[1:] - place[:-1])[paired]
    category = (value[1:] != value[:-1])[paired].astype(np.int64)
    return lag, category


def tie_inside_parity(table: np.ndarray) -> float:
    """
    Covariance of `P differs` and `E differs`, inside odd and inside even distances, pair-weighted.
    """
    total = 0.0
    weight = 0
    for lags in ((1, 3, 5), (2, 4, 6)):
        rows = table[list(lags)].sum(axis=0)
        if rows.sum():
            total += rows.sum() * covariance_of_slots(rows)
            weight += rows.sum()
    return total / weight if weight else float("nan")


def tie_pooled(table: np.ndarray) -> float:
    return covariance_of_slots(table[1:7].sum(axis=0))


def covariance_of_slots(row: np.ndarray) -> float:
    n = row.sum()
    both = row[FOUR_WAY.index("DIFF_PE")]
    front = row[FOUR_WAY.index("DIFF_P")] + both
    end = row[FOUR_WAY.index("DIFF_E")] + both
    return both / n - (front / n) * (end / n)


def against_outside(text: Text, channel: Channel, hit: int, resamples: int = 1000) -> str:
    """
    Compare the share of a pair category at odd and at even distances with pairs outside the clock.

    Post hoc. The reference is the same key in another paragraph of the same leaf (and, beside it,
    in the same paragraph seven and more lines away). Leaves are resampled for the intervals.

    Args:
        text: The text.
        channel: Key and value of the pairs (key once per line, keys outside the five most frequent).
        hit: The category whose share is reported.
        resamples: Resamplings of leaves.

    Returns:
        One line: the four shares and the two differences to the other-paragraph reference.
    """
    counts = outside_counts(text, channel, hit)
    total = counts.sum(axis=0)
    shares = total[:, 1] / np.maximum(1, total[:, 0])
    rng = np.random.default_rng(SEED)
    picks = rng.integers(0, len(counts), size=(resamples, len(counts)))
    sums = counts[picks].sum(axis=1)
    drawn = sums[:, :, 1] / np.maximum(1, sums[:, :, 0])
    cells = [f"{name} {shares[k]:.3f} (n={int(total[k, 0])})" for k, name in enumerate(OUTSIDE)]
    gaps = []
    for k, name in ((0, "odd"), (1, "even")):
        low, high = np.percentile(drawn[:, k] - drawn[:, 3], [2.5, 97.5])
        gaps.append(f"{name} - other {shares[k] - shares[3]:+.3f} [{low:+.3f}, {high:+.3f}]")
    return " | ".join(cells) + " || " + " | ".join(gaps)


def outside_counts(text: Text, channel: Channel, hit: int) -> np.ndarray:
    """
    Count pairs and hits per leaf in the four classes of `OUTSIDE`.
    """
    keys, values, candidates = channel_tokens(text, channel)
    banned = frequent_keys(keys, candidates, "N5")
    per_line = collections.Counter((int(text.tok_line[i]), keys[i]) for i in candidates)
    leaves = {folio: k for k, folio in enumerate(sorted(set(text.folio_of_para)))}

    groups = collections.defaultdict(list)
    for i in candidates:
        line_id = int(text.tok_line[i])
        if keys[i] in banned or per_line[(line_id, keys[i])] != 1:
            continue
        para = int(text.tok_para[i])
        groups[(leaves[text.folio_of_para[para]], keys[i])].append((para, int(text.pos_of_line[line_id]), values[i]))

    counts = np.zeros((len(leaves), len(OUTSIDE), 2), dtype=np.int64)
    for (leaf, _), members in groups.items():
        for a, (para_a, place_a, value_a) in enumerate(members):
            for para_b, place_b, value_b in members[a + 1 :]:
                lag = abs(place_a - place_b)
                if para_a != para_b:
                    kind = 3
                elif lag >= 7:
                    kind = 2
                elif lag >= 1:
                    kind = 1 - lag % 2
                else:
                    continue
                counts[leaf, kind, 0] += 1
                counts[leaf, kind, 1] += int(channel.category(value_a, value_b) == hit)
    return counts


def judge_held_out(text: Text, draws: int) -> None:
    """
    Learn the two dresses of every core on one half of the leaves and say the returns on the other.
    """
    print(f"\n== 4. {text.label}: the table learnt on one half says the returning core on the other half ==")
    print("  the first token must wear one of the two values of its core; said: the same value at an even distance,")
    print("  the other value at an odd distance (L=1..6); `same again` = the first value said at every distance")
    print("  tier ALL as specified before the run; tier N5 (keys outside top 5) added post hoc")
    halves = subsets(text)
    for tier in ("ALL", "N5"):
        for channel in (P_CORE, E_CORE, PE_CORE):
            for learn, judge in (("ODD", "EVEN"), ("EVEN", "ODD")):
                line = held_out_line(text, channel, halves[learn], halves[judge], tier, draws)
                print(f"  {tier:<3} {channel.name:<8} learn {learn:<4} judge {judge:<4} | {line}")


def held_out_line(text: Text, channel: Channel, learn: np.ndarray, judge: np.ndarray, tier: str, draws: int) -> str:
    table = learn_values(text, channel, learn)
    pairs = build_pairs(text, channel, judge, tier)
    first, second = table_arrays(table, pairs)
    obs = said_right(pairs, first, second, text.pos_of_line)
    rng = np.random.default_rng(SEED)
    null = np.stack([said_right(pairs, first, second, reordered_positions(text, rng)) for _ in range(draws)])
    share = obs[1] / max(1, obs[0])
    null_share = null[:, 1] / np.maximum(1, null[:, 0])
    reached = int((null_share >= share - 1e-12).sum())
    return (
        f"returns judged {obs[0]}, said right {obs[1]} ({share:.3f}) against {null_share.mean():.3f} +- {null_share.std():.3f}, "
        f"reached by {reached} of {draws} | odd distances: other value {obs[3]} of {obs[2]}, same again {obs[4]} of {obs[2]} "
        f"(null other {null[:, 3].mean():.1f}, same {null[:, 4].mean():.1f} of {null[:, 2].mean():.1f})"
    )


def learn_values(text: Text, channel: Channel, para_mask: np.ndarray) -> dict[tuple, tuple[tuple, tuple]]:
    keys, values, candidates = channel_tokens(text, channel)
    seen = collections.defaultdict(collections.Counter)
    for i in candidates:
        if para_mask[int(text.tok_para[i])]:
            seen[keys[i]][values[i]] += 1

    table = {}
    for key, counts in seen.items():
        ranked = [value for value, count in counts.most_common(2) if count >= 2]
        if len(ranked) == 2:
            table[key] = (ranked[0], ranked[1])
    return table


def table_arrays(table: dict[tuple, tuple[tuple, tuple]], pairs: Pairs) -> tuple[np.ndarray, np.ndarray]:
    first = np.full(max(1, len(pairs.key_ids)), -1, dtype=np.int64)
    second = np.full(max(1, len(pairs.key_ids)), -1, dtype=np.int64)
    for key, key_id in pairs.key_ids.items():
        if key in table:
            first[key_id] = pairs.value_ids.get(table[key][0], -2)
            second[key_id] = pairs.value_ids.get(table[key][1], -2)
    return first, second


def said_right(pairs: Pairs, first: np.ndarray, second: np.ndarray, positions: np.ndarray) -> np.ndarray:
    """
    Count returns the table can judge and gets right.

    Returns:
        Judged, right, judged at odd distances, `other value` right there, `same again` right there.
    """
    place_a = positions[pairs.line_a]
    place_b = positions[pairs.line_b]
    lag = np.abs(place_a - place_b)
    earlier = np.where(place_a < place_b, pairs.value_a, pairs.value_b)
    later = np.where(place_a < place_b, pairs.value_b, pairs.value_a)
    dress_a = first[pairs.key]
    dress_b = second[pairs.key]
    judged = (lag >= 1) & (lag <= 6) & (dress_a != -1) & ((earlier == dress_a) | (earlier == dress_b))
    odd = lag % 2 == 1
    other = np.where(earlier == dress_a, dress_b, dress_a)
    right = judged & (later == np.where(odd, other, earlier))
    return np.array(
        [
            judged.sum(),
            right.sum(),
            (judged & odd).sum(),
            (right & odd).sum(),
            (judged & odd & (later == earlier)).sum(),
        ]
    )


def show_clean_pages(text: Text) -> None:
    """
    Show on the words of the two clean pages what a returning core wears, line by line.
    """
    frequent = frequent_cores(text)
    anchors = ("f85r1.2", "f85r1.3", "f85r1.4", "f85r1.5")
    print(
        f"\n== 5. Clean pages: returning cores on the words (interior words of interior lines; counts for cores outside {sorted(frequent)}) =="
    )
    for page in ("f85r1", "f66r"):
        by_para = collections.defaultdict(list)
        for line in harness.load_clean(page, min_words=2):
            by_para[line.para_idx].append(line)

        counts = collections.Counter()
        shown = set()
        for lines in by_para.values():
            seen = []
            for index, line in enumerate(lines[1:-1], start=1):
                for word in line.words[1:-1]:
                    if re.fullmatch(r"[a-z]+", word):
                        front, middle, end = SPLITTER.morph_pme_split(word)
                        seen.append((collapse(middle), index, line.locus, front, end, word))

            for a, first in enumerate(seen):
                for second in seen[a + 1 :]:
                    if first[0] != second[0] or first[1] == second[1]:
                        continue
                    lag = second[1] - first[1]
                    kind = ("same" if first[3] == second[3] else "P") + "/" + ("same" if first[4] == second[4] else "E")
                    if first[0] not in frequent:
                        counts[(lag % 2, kind)] += 1
                    row = f"  {first[2]} `{first[5]}` -> {second[2]} `{second[5]}`: core `{first[0]}`, {lag} lines apart, changed {kind}"
                    if first[0] == "t" and first[2] in anchors and second[2] in anchors and row not in shown:
                        shown.add(row)
                        print(row)

        for parity, name in ((1, "odd"), (0, "even")):
            cells = ", ".join(f"{kind} {counts[(parity, kind)]}" for kind in ("same/same", "P/same", "same/E", "P/E"))
            print(f"  {page}, {name} distances (front/ending): {cells}")


def frequent_cores(text: Text) -> set[str]:
    keys, _, candidates = channel_tokens(text, P_CORE)
    return {key[0] for key in frequent_keys(keys, candidates, "N5")}


def show_words(text: Text) -> None:
    """
    List cores standing once on each of three consecutive interior lines, by the pattern of words.

    Post hoc, an illustration and a count without a null: `A B A` is the same word on the outer two
    lines and another in the middle.
    """
    print(
        f"\n== 6. POST HOC, {text.label}: a core once on each of three consecutive interior lines (cores outside top 5) =="
    )
    keys, _, candidates = channel_tokens(text, P_CORE)
    banned = frequent_keys(keys, candidates, "N5")
    words = text.column("w")
    per_line = collections.defaultdict(list)
    for i in candidates:
        if keys[i] not in banned:
            per_line[(int(text.tok_line[i]), keys[i])].append(i)
    alone = {where: members[0] for where, members in per_line.items() if len(members) == 1}

    patterns = collections.Counter()
    examples = []
    for (line_id, key), first in sorted(alone.items()):
        second = alone.get((line_id + 1, key))
        third = alone.get((line_id + 2, key))
        if second is None or third is None or text.para_of_line[line_id] != text.para_of_line[line_id + 2]:
            continue
        a, b, c = words[first], words[second], words[third]
        pattern = (
            "A A A" if a == b == c else "A B A" if a == c else "A A B" if a == b else "A B B" if b == c else "A B C"
        )
        patterns[pattern] += 1
        if pattern == "A B A":
            examples.append(
                f"  {text.locus_of_line[line_id]} `{a}` | {text.locus_of_line[line_id + 1]} `{b}` | {text.locus_of_line[line_id + 2]} `{c}` (core `{key[0]}`)"
            )

    print(
        "  " + ", ".join(f"{pattern} {patterns[pattern]}" for pattern in ("A B A", "A A B", "A B B", "A A A", "A B C"))
    )
    for row in examples[:12]:
        print(row)


def print_lag_rows(name: str, result: Result) -> None:
    print(f"    {name}")
    for lag in range(1, 7):
        stat = result.stat(f"L{lag}")
        pairs = result.obs[lag].sum()
        print(
            f"      L={lag}: {pairs:5d} pairs (null {result.null[:, lag].sum(axis=1).mean():7.1f}) | differ {stat.obs:.3f} | "
            f"null {stat.mean:.3f} +- {stat.sd:.3f} | reached from above by {stat.p_hi:3d}, from below by {stat.p_lo:3d}"
        )
    print(
        f"      odd-even (3,5 - 2,4,6) {result.stat('odd-even')} | L3-L2 {result.stat('L3-L2')} | with L=1 {result.stat('odd-even+1')}"
    )


def print_compact(name: str, result: Result) -> None:
    shares = " ".join(f"{result.stat(f'L{lag}').obs:.2f}" for lag in range(1, 7))
    pairs = int(result.obs[1:7].sum())
    print(
        f"    {name:<28} {pairs:6d} pairs | L1..6 {shares} | odd-even {result.stat('odd-even')} | L3-L2 {result.stat('L3-L2')}"
    )


def print_four_way(result: Result) -> None:
    for index, name in enumerate(FOUR_WAY):
        cells = []
        for lag in range(1, 7):
            share = result.obs[lag, index] / max(1, result.obs[lag].sum())
            null = (result.null[:, lag, index] / np.maximum(1, result.null[:, lag].sum(axis=1))).mean()
            cells.append(f"{share:.3f}/{null:.3f}")
        contrast = result.summary(odd_minus_even_of(index))
        print(f"    {name:<11} L1..6 " + " ".join(cells) + f" | odd-even {contrast}")


def odd_minus_even_of(column: int) -> Callable[[np.ndarray], float]:
    return lambda table: share_of(table, ODD, column) - share_of(table, EVEN, column)


def share_of(table: np.ndarray, lags: tuple[int, ...], column: int = 1) -> float:
    rows = table[list(lags)]
    total = rows.sum()
    return rows[:, column].sum() / total if total else float("nan")


def collapse(middle: str) -> str:
    return re.sub(r"e+", "e", middle)


def end_family(end: str) -> str:
    for family, ends in END_FAMILIES.items():
        if end in ends:
            return family
    return end


def reads_back(front: str, middle: str, end: str) -> bool:
    return SPLITTER.morph_pme_split(front + middle + end) == (front, middle, end)


def load_splitter():
    spec = importlib.util.spec_from_file_location("neon_core_lag_and_latin_fusion", SPLITTER_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class TwoSettingsByLine:
    """
    The hand's program under test: one table, two settings, the setting changes with every line.
    """

    def __init__(self, table: dict[str, tuple[Dress, Dress]]) -> None:
        self.table = table

    def write(self, lines: list[list[str]], phase: int) -> list[list[str]]:
        """
        Dress the middles of a paragraph line by line.

        Args:
            lines: Middles (cores with their runs of `e`) of the lines of one paragraph.
            phase: Setting of the first line, 0 or 1.

        Returns:
            The written words, line by line.

        Raises:
            ValueError: When a written word would not split back into the same parts.
        """
        written = []
        for index, middles in enumerate(lines):
            setting = (index + phase) % 2
            words = []
            for middle in middles:
                front, end = self.table[collapse(middle)][setting]
                if not reads_back(front, middle, end):
                    raise ValueError(f"{front}|{middle}|{end} does not read back")
                words.append(front + middle + end)
            written.append(words)
        return written

    def read(self, lines: list[list[str]]) -> tuple[list[list[str]], int | None]:
        """
        Undress the words of a paragraph and tell the phase from the dresses.

        Returns:
            The middles line by line, and the phase (None when no core of the paragraph has two
            dresses).

        Raises:
            ValueError: When a word wears a dress its core does not have, or two lines disagree
                about the phase.
        """
        middles = []
        phases = set()
        for index, words in enumerate(lines):
            row = []
            for word in words:
                front, middle, end = SPLITTER.morph_pme_split(word)
                first, second = self.table[collapse(middle)]
                if (front, end) not in (first, second):
                    raise ValueError(f"{word} wears a dress outside the table")
                if first != second:
                    phases.add((index + int((front, end) == second)) % 2)
                row.append(middle)
            middles.append(row)

        if len(phases) > 1:
            raise ValueError("the lines of one paragraph disagree about the phase")
        return middles, (phases.pop() if phases else None)


@dataclass
class Text:
    label: str
    folio_of_para: list[str] = field(default_factory=list)
    meta_of_para: list[dict[str, str]] = field(default_factory=list)
    para_of_line: list[int] | np.ndarray = field(default_factory=list)
    pos_of_line: list[int] | np.ndarray = field(default_factory=list)
    inner_line: list[bool] | np.ndarray = field(default_factory=list)
    locus_of_line: list[str] = field(default_factory=list)
    tok_line: list[int] | np.ndarray = field(default_factory=list)
    tok_inner: list[bool] | np.ndarray = field(default_factory=list)
    fronts: list[str] = field(default_factory=list)
    middles: list[str] = field(default_factory=list)
    ends: list[str] = field(default_factory=list)
    tok_para: np.ndarray | None = None
    inner_index: np.ndarray | None = None
    cache: dict[str, list[str]] = field(default_factory=dict)

    def frozen(self) -> Text:
        self.para_of_line = np.array(self.para_of_line, dtype=np.int64)
        self.pos_of_line = np.array(self.pos_of_line, dtype=np.int64)
        self.inner_line = np.array(self.inner_line, dtype=bool)
        self.tok_line = np.array(self.tok_line, dtype=np.int64)
        self.tok_inner = np.array(self.tok_inner, dtype=bool)
        self.tok_para = self.para_of_line[self.tok_line]
        self.inner_index = np.flatnonzero(self.inner_line)
        return self

    def column(self, name: str) -> list[str]:
        """
        Give one view of every token: `p` front, `e` ending, `m` middle, `c` core, `f` family of the
        ending, `w` word, `x` word with runs of `e` as one, `has_e`, `K` word with `k` and `t`
        merged, `g` its `k`/`t`.
        """
        if name not in self.cache:
            self.cache[name] = self.computed(name)
        return self.cache[name]

    def computed(self, name: str) -> list[str]:
        if name == "p":
            return self.fronts
        if name == "e":
            return self.ends
        if name == "m":
            return self.middles
        if name == "c":
            return [collapse(middle) for middle in self.middles]
        if name == "f":
            return [end_family(end) for end in self.ends]
        if name == "w":
            return [front + middle + end for front, middle, end in zip(self.fronts, self.middles, self.ends)]
        if name == "x":
            return [collapse(word) for word in self.column("w")]
        if name == "has_e":
            return ["e" if "e" in word else "" for word in self.column("w")]
        if name == "K":
            return [re.sub(r"[kt]", "K", word) for word in self.column("w")]
        if name == "g":
            return ["".join(re.findall(r"[kt]", word)) for word in self.column("w")]
        raise ValueError(name)


@dataclass(frozen=True)
class Channel:
    name: str
    key: tuple[str, ...]
    value: tuple[str, ...]
    need: str = ""
    category: Callable[[tuple, tuple], int] = lambda first, second: int(first != second)


@dataclass
class Pairs:
    line_a: np.ndarray
    line_b: np.ndarray
    category: np.ndarray
    key: np.ndarray
    value_a: np.ndarray
    value_b: np.ndarray
    key_ids: dict[tuple, int]
    value_ids: dict[tuple, int]


@dataclass
class KeyLines:
    group: np.ndarray
    line: np.ndarray
    value: np.ndarray


@dataclass
class Summary:
    obs: float
    mean: float
    sd: float
    p_hi: int
    p_lo: int
    draws: int

    def __str__(self) -> str:
        return f"{self.obs:+.3f} (null {self.mean:+.3f} +- {self.sd:.3f}, reached by {self.p_hi} of {self.draws})"

    def low_text(self) -> str:
        return (
            f"{self.obs:.3f} (null {self.mean:.3f} +- {self.sd:.3f}, "
            f"from below {self.p_lo}, from above {self.p_hi} of {self.draws})"
        )


@dataclass
class Result:
    obs: np.ndarray
    null: np.ndarray

    def stat(self, name: str) -> Summary:
        return self.summary(STATS[name])

    def summary(self, function: Callable[[np.ndarray], float]) -> Summary:
        obs = function(self.obs)
        null = np.array([function(table) for table in self.null])
        return Summary(
            obs=obs,
            mean=float(np.nanmean(null)),
            sd=float(np.nanstd(null)),
            p_hi=int((null >= obs - 1e-12).sum()),
            p_lo=int((null <= obs + 1e-12).sum()),
            draws=len(null),
        )


def four_way(first: tuple, second: tuple) -> int:
    front_differs = first[0] != second[0]
    end_differs = first[1] != second[1]
    if front_differs and end_differs:
        return FOUR_WAY.index("DIFF_PE")
    if front_differs:
        return FOUR_WAY.index("DIFF_P")
    if end_differs:
        return FOUR_WAY.index("DIFF_E")
    return FOUR_WAY.index("EXACT" if first[2] == second[2] else "E_RUN_ONLY")


Dress = tuple[str, str]
SPLITTER = load_splitter()
P_CORE = Channel("P|core", ("c",), ("p",))
E_CORE = Channel("E|core", ("c",), ("e",))
PE_CORE = Channel("PE|core", ("c",), ("p", "e"))
P_STRICT = Channel("P|core+E", ("c", "e"), ("p",))
E_STRICT = Channel("E|core+P", ("c", "p"), ("e",))
E_FAMILY = Channel("E family|core", ("c",), ("f",))
E_INSIDE = Channel("E|core+E family", ("c", "f"), ("e",))
E_RUN = Channel("e-run|rest", ("x",), ("w",), need="has_e")
K_OR_T = Channel("k/t|rest", ("K",), ("g",), need="g")
WORD = Channel("word", ("w",), ("w",))
FOUR = Channel("4way|core", ("c",), ("p", "e", "m"), category=four_way)
STATS: dict[str, Callable[[np.ndarray], float]] = {
    **{f"L{lag}": (lambda table, lag=lag: share_of(table, (lag,))) for lag in range(1, MAX_LAG + 1)},
    "odd-even": lambda table: share_of(table, ODD) - share_of(table, EVEN),
    "odd-even+1": lambda table: share_of(table, (1, 3, 5)) - share_of(table, EVEN),
    "L3-L2": lambda table: share_of(table, (3,)) - share_of(table, (2,)),
    "period2": lambda table: share_of(table, (3, 5, 7)) - share_of(table, (2, 4, 6, 8)),
    "even-returns": lambda table: table[list(EVEN)].sum() / table[2:7].sum(),
    "period3": lambda table: share_of(table, (2, 4, 5, 7, 8)) - share_of(table, (3, 6)),
    "period4": lambda table: share_of(table, (2, 3, 5, 6, 7)) - share_of(table, (4, 8)),
}


if __name__ == "__main__":
    main()
