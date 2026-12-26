"""
The last place of a line as a ledger: which endings go missing there, and are the words that stand there the same
words in another form, or other words?

Anchor (clean reading): f85r1 lines inside paragraphs end `chckhdy otam` (.2), `otchdy ols` (.4), `shody` (.13),
`olky` (.15), `qokchdy dy` (.20), `otchy okam` (.29), `otchdy otalom` (.30); the last lines of its paragraphs end
`shedy` (.6), `okedy` (.22), `ykchedy` (.25), `otchedy` (.35). Between the place before the last and the last
place of a line the share of `-edy`, `-ey` halves and `-dy`, `-y` without `e` rises (line_end_hand1, D16; never
tested). `margin_form` only tried `am` against cuts at `y` and `dy`, not against the whole `e` run.

Machine `MarginRule(inside, margin)`: the last word of a line that ends in `inside` may be written with `margin`
in its place (`edy -> dy`, `ey -> y`, `aiin -> am`, `l -> ly`), one flag a line; the reader puts `inside` back.
`read(write(x, flag)) == (x, flag)` and `write(*read(line)) == line`. A last word that has the margin form by
itself is read as rewritten: those lines are counted as collisions.

Count 1, places: share of each ending at the third place from the end, the place before the last, the last place
of lines inside paragraphs, and the last place of paragraphs.
Count 2, stems: last words of one margin form as a mixture (EM) of the stems each rule would leave, the stems
taken from words at places 2 to third from the end. `as it stands` is the rule that changes nothing; `own` is what
no rule explains. The same fit on the words at the place before the last is the reference of the same code.

Count 3, lengths: the last words dealt again from the words before the last of the same length; is the lack of
words with an `e` run only the lack of long words?

Plants: the words before the last, one group of rules applied to its donors with a set rate; the fit has to give
back the share of rewritten words. For count 3, the same deal with half of the words with a run left out.

Run from the repo root:
timeout -s KILL 90 python3 -B data/results/2026-12-26_lab_margin_ledger/machine.py --reading zl
(`--reading it`)
"""

from __future__ import annotations

import sys
import random
import argparse
import statistics
from pathlib import Path
from collections import Counter
from dataclasses import dataclass

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))

import harness

KINDS = (
    "aiin",
    "ain",
    "air",
    "am",
    "ar",
    "al",
    "om",
    "or",
    "ol",
    "ly",
    "ry",
    "eedy",
    "edy",
    "dy",
    "eey",
    "ey",
    "y",
)
OTHER = "other"
OWN = "own"
SAME = "as it stands"
FAMILY = ("aiin", "ain", "air", "ar", "al")
MIN_WORDS = 4
ROUNDS = 200
DRAWS = 40
PLANTS = 8
SHOWN = 8
RATES = (0.25, 0.5)
CLEAN = ("f85r1", "f66r")
WITH_RUN = ("eedy", "edy", "eey", "ey")
DEALS = 300
LENGTHS = (1, 2, 3, 4, 5, 6, 7)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--reading", default="zl", choices=("zl", "it"))
    args = parser.parse_args()

    show_anchors()
    rows = list(rows_of(args.reading))
    check_both_ways(rows, {word for row in rows for word in row.words[1:-1]})
    rng = random.Random(26)
    print(f"\n== Currier B {args.reading.upper()}")
    show_places(rows)
    show_lengths(rows, rng)
    show_stops(args.reading, rng)
    profiles = Profiles([word for row in rows for word in row.words[1:-2]])
    for form in FORMS:
        show_form(form, rows, profiles, rng)


def show_anchors() -> None:
    for folio in CLEAN:
        last = [str(line.words[-1]) for line in harness.load_clean(folio) if len(line.words) >= MIN_WORDS]
        kinds = Counter(kind_of(word) for word in last if word.isalpha())
        print(f"{folio}: last words by ending: " + ", ".join(f"{kind} {count}" for kind, count in kinds.most_common()))


def check_both_ways(rows: list[Row], inside: set[str]) -> None:
    for rule in (rule for form in FORMS for rule in form.rules if rule.inside != rule.margin):
        machine = MarginRule(rule)
        collisions = 0
        for row in rows:
            assert machine.write(*machine.read(row.words)) == row.words
            if rule.takes(row.words[-1]):
                for flag in (False, True):
                    assert machine.read(machine.write(row.words, flag)) == (row.words, flag)

            restored, used = machine.read(row.words)
            collisions += used and row.words[-1] in inside and restored[-1] in inside

        print(
            f"both ways: {rule.name:14s} {len(rows)}/{len(rows)} lines; {collisions} last words stand inside the lines in both forms"
        )


def show_places(rows: list[Row]) -> None:
    inner = [row.words for row in rows if not row.last]
    tails = [row.words for row in rows if row.last]
    columns = {
        "third from end": [words[-3] for words in inner],
        "before last": [words[-2] for words in inner],
        "last": [words[-1] for words in inner],
        "paragraph: before last": [words[-2] for words in tails],
        "paragraph: last": [words[-1] for words in tails],
    }
    print(
        f"  places, {len(inner)} lines inside paragraphs and {len(tails)} last lines of paragraphs; share in per cent:"
    )
    print(f"  {'ending':8s}" + "".join(f"{name:>24s}" for name in columns) + f"{'last - before last':>20s}")
    counted = {name: Counter(kind_of(word) for word in words) for name, words in columns.items()}
    for kind in (*KINDS, OTHER):
        shares = [100 * counted[name][kind] / len(words) for name, words in columns.items()]
        print(f"  -{kind:7s}" + "".join(f"{share:24.2f}" for share in shares) + f"{shares[2] - shares[1]:+20.2f}")


def show_lengths(rows: list[Row], rng: random.Random) -> None:
    """
    Is the lack of words with an `e` run at the last place only the lack of long words there? The last words are
    dealt again from the words before the last of the same length. Plant: the same deal with half of the words
    that have a run swapped for words of that length without one.
    """
    inner = [row.words for row in rows if not row.last]
    pools: dict[int, list[str]] = {}
    for words in inner:
        pools.setdefault(len(words[-2]), []).append(words[-2])

    plain = {length: [word for word in pool if not with_run(word)] for length, pool in pools.items()}
    last = [words[-1] for words in inner if plain.get(len(words[-1]))]
    places = {"third from end": -3, "before last": -2, "last": -1}
    print(
        "  length in signs: "
        + ", ".join(f"{name} {statistics.mean(len(words[at]) for words in inner):.2f}" for name, at in places.items())
        + f", last of a paragraph {statistics.mean(len(row.words[-1]) for row in rows if row.last):.2f}"
    )
    print("  by length of the word, share of last / before last words and share with an e run among them (per cent):")
    for length in LENGTHS:
        here = [word for word in last if len(word) == length]
        there = pools.get(length, [])
        print(
            f"    {length} signs: {100 * len(here) / len(last):5.1f} / {100 * len(there) / len(inner):5.1f} of words;"
            f" with a run {share_with_run(here):5.1f} / {share_with_run(there):5.1f}"
        )

    dealt = [share_with_run([rng.choice(pools[len(word)]) for word in last]) for _ in range(DEALS)]
    mean, spread = statistics.mean(dealt), statistics.pstdev(dealt)
    seen = share_with_run(last)
    print(
        f"  words with an e run at the last place: {seen:.2f} per cent of {len(last)}; same lengths dealt from the place"
        f" before the last: {mean:.2f} +- {spread:.2f}, z {(seen - mean) / spread:+.1f}"
    )
    found = []
    for _ in range(PLANTS):
        planted = [rng.choice(pools[len(word)]) for word in last]
        planted = [rng.choice(plain[len(word)]) if with_run(word) and rng.random() < 0.5 else word for word in planted]
        found.append((share_with_run(planted) - mean) / spread)

    print(f"  plant, half of the words with a run left out of the same deal: z {statistics.mean(found):+.1f}")


def show_stops(reading: str, rng: random.Random) -> None:
    """
    The three places where the writing stops, from `box.sources` (it keeps the piece of a line on each side of a
    drawing): the word before a drawing inside a line, the last word of a line, the last word of a paragraph.
    Share of words with an `e` run against words of the same length dealt from inside the lines; the plant is the
    same deal with half of the words with a run left out.
    """
    harness.attach_voynich_box()
    from box import sources

    stops: dict[str, list[str]] = {"before a drawing": [], "last of a line": [], "last of a paragraph": []}
    inside = []
    for page in sources.pages(reading=reading, kind="P"):
        if page.language != "B":
            continue

        for paragraph in page.paragraphs:
            for number, line in enumerate(paragraph):
                words = [word for word in line if word.written and word.written.isalpha()]
                pieces = [
                    [word.written for word in words if word.part == part] for part in sorted({w.part for w in words})
                ]
                if len(pieces) > 1:
                    stops["before a drawing"].extend(piece[-1] for piece in pieces[:-1] if len(piece) >= 2)
                elif pieces and len(pieces[0]) >= MIN_WORDS:
                    inside.extend(pieces[0][1:-1])
                    name = "last of a line" if number < len(paragraph) - 1 else "last of a paragraph"
                    stops[name].append(pieces[0][-1])

    pools: dict[int, list[str]] = {}
    for word in inside:
        pools.setdefault(len(word), []).append(word)

    plain = {length: [word for word in pool if not with_run(word)] for length, pool in pools.items()}
    print(
        f"  where the writing stops (box.sources); words with an e run inside the lines {share_with_run(inside):.1f} per cent"
    )
    for name, words in stops.items():
        words = [word for word in words if plain.get(len(word))]
        dealt = [share_with_run([rng.choice(pools[len(word)]) for word in words]) for _ in range(DEALS)]
        mean, spread = statistics.mean(dealt), statistics.pstdev(dealt)
        found = []
        for _ in range(PLANTS):
            planted = [rng.choice(pools[len(word)]) for word in words]
            planted = [rng.choice(plain[len(w)]) if with_run(w) and rng.random() < 0.5 else w for w in planted]
            found.append((share_with_run(planted) - mean) / spread)

        kinds = Counter(kind_of(word) for word in words)
        print(
            f"    {name:20s} {len(words):5d} words, {statistics.mean(len(word) for word in words):.2f} signs; with a run"
            f" {share_with_run(words):5.1f}, same lengths dealt {mean:5.1f} +- {spread:.1f}, z {(share_with_run(words) - mean) / spread:+5.1f}"
            f" (plant, half left out: z {statistics.mean(found):+.1f}); -am {100 * kinds['am'] / len(words):.1f},"
            f" -dy without e {100 * kinds['dy'] / len(words):.1f}, -ly -ry {100 * (kinds['ly'] + kinds['ry']) / len(words):.1f}"
        )

    common = Counter(stops["before a drawing"]).most_common(SHOWN + 4)
    print("    before a drawing, the most frequent: " + ", ".join(f"{word} {count}" for word, count in common))


def share_with_run(words: list[str]) -> float:
    return 100 * sum(with_run(word) for word in words) / len(words) if words else 0.0


def with_run(word: str) -> bool:
    return kind_of(word) in WITH_RUN


def show_form(form: Form, rows: list[Row], profiles: Profiles, rng: random.Random) -> None:
    inner = [row.words for row in rows if not row.last]
    margin = [words[-1] for words in inner if kind_of(words[-1]) in form.kinds]
    before = [words[-2] for words in inner if kind_of(words[-2]) in form.kinds]
    closing = [row.words[-1] for row in rows if row.last and kind_of(row.words[-1]) in form.kinds]
    names = [*form.groups, OWN]
    print(f"\n  last words in {form.name}: {len(margin)} at the margin ({100 * len(margin) / len(inner):.2f} per cent)")
    print(f"  {'':34s}" + "".join(f"{name:>20s}" for name in names))
    for label, words in (("margin", margin), ("place before the last", before), ("end of paragraph", closing)):
        if len(words) < 20:
            print(f"  {label:34s} only {len(words)} words")
            continue

        weights = grouped(fitted(words, form.rules, profiles), form)
        drawn = [grouped(fitted(rng.choices(words, k=len(words)), form.rules, profiles), form) for _ in range(DRAWS)]
        spread = {name: statistics.pstdev(again[name] for again in drawn) for name in names}
        print(
            f"  {label:34s}"
            + "".join(f"{weights[name]:14.3f}+-{spread[name]:.3f}" for name in names)
            + f"   ({len(words)})"
        )

    show_words(form, margin, profiles)
    show_plants(form, [words[-2] for words in inner], len(margin), profiles, rng)


def show_words(form: Form, margin: list[str], profiles: Profiles) -> None:
    print("  the most frequent of them, and how often each rule would write the word from the words inside the lines:")
    for word, count in Counter(margin).most_common(SHOWN):
        seen = ", ".join(
            f"{rule.name} {profiles.count(rule, word)}" for rule in form.rules if profiles.count(rule, word)
        )
        print(f"    {word:10s} {count:3d} | {seen or '-'}")


def show_plants(form: Form, base: list[str], size: int, profiles: Profiles, rng: random.Random) -> None:
    names = [*form.groups, OWN]
    rewriting = {
        group: [rule for rule in form.rules if rule.name in members and rule.inside != rule.margin]
        for group, members in form.groups.items()
    }
    rewriting = {group: rules for group, rules in rewriting.items() if rules}
    first = next(iter(rewriting))
    hands = [((group,), rate) for group in rewriting for rate in (RATES if form.standing else (1.0,))]
    if not form.standing:
        hands += [((first, group), 1.0) for group in rewriting if group != first]

    for hand, rate in hands:
        found, truth = [], []
        for _ in range(PLANTS):
            if form.standing:
                planted, rewritten = rewritten_at_rate(form, rewriting[hand[0]], base, rate, rng)
            else:
                planted, rewritten = drawn_from(form, [rewriting[group] for group in hand], base, size, rng)

            found.append(grouped(fitted(planted, form.rules, profiles), form))
            truth.append(rewritten / len(planted))

        label = " + ".join(hand) + (f" at {rate:.2f}" if form.standing else "")
        print(
            f"  plant {label:28s}"
            + "".join(f"{statistics.mean(weights[name] for weights in found):20.3f}" for name in names)
            + f"   rewritten share {statistics.mean(truth):.3f}"
        )


def rewritten_at_rate(
    form: Form, rules: list[Rule], base: list[str], rate: float, rng: random.Random
) -> tuple[list[str], int]:
    """
    The words of the form among the given words after the rules rewrote their donors with the given rate.
    """
    planted, rewritten = [], 0
    for word in base:
        takers = [rule for rule in rules if rule.takes(word)]
        if takers and rng.random() < rate:
            word = rng.choice(takers).written(word)
            rewritten += kind_of(word) in form.kinds

        if kind_of(word) in form.kinds:
            planted.append(word)

    return planted, rewritten


def drawn_from(
    form: Form, parts: list[list[Rule]], base: list[str], size: int, rng: random.Random
) -> tuple[list[str], int]:
    """
    As many words as stand at the margin, all rewritten, in equal shares from the donors of each part.
    """
    pools = []
    for rules in parts:
        written = [rule.written(word) for word in base for rule in rules if rule.takes(word)]
        pools.append([word for word in written if kind_of(word) in form.kinds])

    return [rng.choice(pools[number % len(pools)]) for number in range(size)], size


def grouped(weights: dict[str, float], form: Form) -> dict[str, float]:
    out = {group: sum(weights[name] for name in members) for group, members in form.groups.items()}
    out[OWN] = weights[OWN]
    return out


def fitted(words: list[str], rules: tuple[Rule, ...], profiles: Profiles) -> dict[str, float]:
    """
    Weights of the rules in the mixture of the words each rule would write that is nearest to the given words.
    """
    counts = Counter(words)
    total = sum(counts.values())
    names = [rule.name for rule in rules] + [OWN]
    weights = dict.fromkeys(names, 1 / len(names))
    floor = 1 / (10 * total)
    shares = {word: {rule.name: profiles.share(rule, word) for rule in rules} for word in counts}
    for _ in range(ROUNDS):
        gained = dict.fromkeys(names, 0.0)
        for word, count in counts.items():
            parts = {name: weights[name] * share for name, share in shares[word].items()}
            parts[OWN] = weights[OWN] * floor
            whole = sum(parts.values())
            for name, part in parts.items():
                gained[name] += count * part / whole

        weights = {name: gained[name] / total for name in names}

    return weights


def rows_of(reading: str):
    for _, paragraphs in sorted(harness.load_b(reading, min_words=1).items()):
        for paragraph in paragraphs:
            for number, line in enumerate(paragraph):
                words = [str(word) for word in line.words]
                if len(words) >= MIN_WORDS:
                    yield Row(words=words, last=number == len(paragraph) - 1)


def kind_of(word: str) -> str:
    for kind in KINDS:
        if word.endswith(kind):
            return kind

    return OTHER


@dataclass(frozen=True)
class Row:
    words: list[str]
    last: bool


@dataclass(frozen=True)
class Rule:
    """
    A word whose ending is one of `donors` is written with its last `inside` signs replaced by `margin`.
    """

    name: str
    donors: tuple[str, ...]
    inside: str
    margin: str

    def takes(self, word: str) -> bool:
        if kind_of(word) not in self.donors or not word.endswith(self.inside):
            return False

        return self.inside == self.margin or kind_of(self.written(word)) not in self.donors

    def written(self, word: str) -> str:
        return word[: len(word) - len(self.inside)] + self.margin


@dataclass(frozen=True)
class Form:
    """
    Last words of the given kinds, the rules that may have written them, and the rules summed into groups.
    `standing`: the words of these kinds are common inside the lines too, so `as it stands` is one of the rules.
    """

    name: str
    kinds: tuple[str, ...]
    rules: tuple[Rule, ...]
    groups: dict[str, tuple[str, ...]]
    standing: bool


def swap(inside: str, margin: str, donors: tuple[str, ...] | None = None) -> Rule:
    return Rule(f"{inside} -> {margin}", donors or (inside,), inside, margin)


def built(name: str, kinds: tuple[str, ...], groups: dict[str, tuple[Rule, ...]], standing: bool) -> Form:
    rules = tuple(member for members in groups.values() for member in members)
    named = {group: tuple(member.name for member in members) for group, members in groups.items()}
    return Form(name, kinds, rules, named, standing)


L_OR_R = ("ar", "al", "or", "ol", "air", OTHER)
ENDS_IN_Y = ("eedy", "edy", "dy", "eey", "ey", "y")
FORMS = (
    built(
        "-dy without e",
        ("dy",),
        {
            SAME: (Rule(SAME, ("dy",), "", ""),),
            "e left out": (swap("edy", "dy"), swap("eedy", "dy")),
            "dy added": (swap("l", "ldy", L_OR_R), swap("r", "rdy", L_OR_R)),
        },
        standing=True,
    ),
    built(
        "-y without e, d, l, r",
        ("y",),
        {
            SAME: (Rule(SAME, ("y",), "", ""),),
            "e or d left out": (swap("ey", "y"), swap("eey", "y"), swap("dy", "y"), swap("edy", "y")),
        },
        standing=True,
    ),
    built(
        "-ly, -ry",
        ("ly", "ry"),
        {
            "y added": (swap("l", "ly", L_OR_R), swap("r", "ry", L_OR_R)),
            "d as l, r": (swap("dy", "ly"), swap("dy", "ry")),
            "aiin as ary": (swap("aiin", "ary"),),
            "e run as al, ar": (swap("edy", "aly"), swap("edy", "ary"), swap("eedy", "aly"), swap("eey", "aly")),
        },
        standing=False,
    ),
    built(
        "other endings",
        (OTHER,),
        {
            SAME: (Rule(SAME, (OTHER,), "", ""),),
            "final y left out": (swap("y", "", ENDS_IN_Y),),
            "m for final y": (swap("y", "m", ENDS_IN_Y),),
        },
        standing=True,
    ),
    built(
        "-am",
        ("am",),
        {
            "a family": tuple(swap(kind, "am") for kind in FAMILY),
            "ol, or": (swap("ol", "am"), swap("or", "am")),
            "cut at y": (swap("y", "am"), swap("dy", "am")),
            "e run cut": (swap("edy", "am"), swap("eedy", "am"), swap("ey", "am"), swap("eey", "am")),
        },
        standing=False,
    ),
)


class Profiles:
    """
    For every rule, how often it would write each word, counted on the words inside the lines.
    """

    def __init__(self, inside: list[str]) -> None:
        self.inside = inside
        self.counted: dict[Rule, Counter] = {}

    def count(self, rule: Rule, word: str) -> int:
        if rule not in self.counted:
            self.counted[rule] = Counter(rule.written(donor) for donor in self.inside if rule.takes(donor))

        return self.counted[rule][word]

    def share(self, rule: Rule, word: str) -> float:
        total = sum(self.counted[rule].values()) if self.count(rule, word) else 0
        return self.counted[rule][word] / total if total else 0.0


class MarginRule:
    """
    The last word of a line may be written by the rule (one flag a line); the reader takes the margin form back.
    """

    def __init__(self, rule: Rule) -> None:
        self.rule = rule

    def write(self, words: list[str], used: bool) -> list[str]:
        if not used:
            return list(words)

        assert self.rule.takes(words[-1])
        return [*words[:-1], self.rule.written(words[-1])]

    def read(self, line: list[str]) -> tuple[list[str], bool]:
        last = line[-1]
        restored = last[: len(last) - len(self.rule.margin)] + self.rule.inside
        fits = last.endswith(self.rule.margin) and kind_of(last) not in self.rule.donors
        if not fits or not self.rule.takes(restored) or self.rule.written(restored) != last:
            return list(line), False

        return [*line[:-1], restored], True


if __name__ == "__main__":
    main()
