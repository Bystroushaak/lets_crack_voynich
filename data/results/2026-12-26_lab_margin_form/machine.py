"""
Which ending inside the lines does `am` at the right margin stand for?

Anchor (clean reading): on f85r1 the lines end `otam` (.2), `otedam` (.3), `tdam` (.5), `oram` (.8), `opakam`
(.11), `dam` (.18), `dam lam` (.19), `okam` (.29), `olkam` (.32). Words in `-m` stand at the right margin (A32),
the lines they close are no longer than others, and the family of `a` endings weighs the same at the line end as
inside while `am` goes from 5 to 135 (A30). `closed_at_margin`: the word is not cut out of its own line. Left: the
hand writes the same word as inside a line and only its ending takes another form at the margin. Only the swap of
the last sign (`m` for `r`, `l`) was tried before (A28, A30, A31), never a whole ending (`am` for `aiin`).

Machine `MarginForm(form)`: the last word of a line that ends in `form` (say `aiin`) may be written with `am` in
its place, one flag per line; the reader puts `form` back. `read(write(x, flag)) == (x, flag)` and
`write(*read(line)) == line`.

Count 1, stems: the stem of every last word in `am` (the word without `am`) against the stems that each candidate
ending takes inside the lines (words that are neither first nor last in their line). A mixture of the candidates'
stem profiles is fitted to the stems of the margin words (EM); `own` is what no candidate explains.
Count 2, room at the margin: the share of words with each ending among last words of lines inside a paragraph,
among last words of paragraphs, and inside the lines. If `am` takes the place of an ending, that ending is missing
at the margin by about as much as `am` is added.

Plants: the last words in `am` replaced by words drawn from inside the lines that end in one candidate (half and
half in two; the whole `a` family in the shares it has inside the lines), their ending turned into `am`. The fit
has to give the weight back.

Run from the repo root:
timeout -s KILL 90 python3 -B data/results/2026-12-26_lab_margin_form/machine.py --reading zl
(`--reading it`; `--language A`)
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

CLOSING = "am"
FORMS = ("aiin", "ain", "air", "ar", "al", "y", "dy", "ol", "or")
OWN = "own"
FAMILY = ("aiin", "ain", "air", "ar", "al")
WHOLE = "family as inside"
DRAWS = 60
GROUPS = {
    "aiin, ain, air": ("aiin", "ain", "air"),
    "ar, al": ("ar", "al"),
    "the a family together": FAMILY,
    "or, ol": ("or", "ol"),
    "y, dy": ("y", "dy"),
    "own": (OWN,),
}
ROUNDS = 200
PLANTS = 8
MIXED = (("aiin", "ar"), ("ar", "al"), ("aiin", "y"))
SHOWN = 12
CLEAN = ("f85r1", "f66r")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--language", default="B", choices=("A", "B"))
    parser.add_argument("--reading", default="zl", choices=("zl", "it"))
    args = parser.parse_args()

    show_anchors()
    paragraphs = list(paragraphs_of(args.language, args.reading))
    check_both_ways(paragraphs)
    rng = random.Random(26)
    report(paragraphs, f"Currier {args.language} {args.reading.upper()}", rng)


def show_anchors() -> None:
    for folio in CLEAN:
        last = [str(line.words[-1]) for line in harness.load_clean(folio) if len(line.words) >= 3]
        print(f"{folio}: lines end in -m: " + " ".join(word for word in last if word.isalpha() and word.endswith("m")))


def check_both_ways(paragraphs: list[list[list[str]]]) -> None:
    lines = [line for paragraph in paragraphs for line in paragraph]
    for form in FORMS:
        machine = MarginForm(form)
        for line in lines:
            assert machine.write(*machine.read(line)) == line
            if line[-1].endswith(form):
                for flag in (False, True):
                    assert machine.read(machine.write(line, flag)) == (line, flag)

    print(f"both ways: MarginForm, {len(FORMS)} forms, {len(lines)}/{len(lines)} lines each")


def report(paragraphs: list[list[list[str]]], label: str, rng: random.Random) -> None:
    inside = [word for paragraph in paragraphs for line in paragraph for word in line[1:-1]]
    margin = [line[-1] for paragraph in paragraphs for line in paragraph[:-1]]
    closing = [line[-1] for paragraph in paragraphs if paragraph for line in paragraph[-1:]]
    profiles = profiles_of(inside)
    stems = [word[: -len(CLOSING)] for word in margin + closing if word.endswith(CLOSING)]

    print(
        f"\n== {label}: {len(inside)} words inside lines, {len(margin)} last words at the margin, {len(stems)} of all last words end in -{CLOSING}"
    )
    print("  room at the margin, share of words with the ending (per cent):")
    print(f"  {'ending':8s} {'inside':>8s} {'margin':>8s} {'end of paragraph':>18s}")
    for form in (CLOSING, *FORMS):
        shares = [100 * sum(word.endswith(form) for word in words) / len(words) for words in (inside, margin, closing)]
        print(f"  -{form:7s} {shares[0]:8.2f} {shares[1]:8.2f} {shares[2]:18.2f}")

    family = [
        100 * sum(word.endswith(("am", "aiin", "ain", "air")) for word in words) / len(words)
        for words in (inside, margin, closing)
    ]
    print(
        f"  -am, -aiin, -ain, -air together: inside {family[0]:.2f}, margin {family[1]:.2f}, end of paragraph {family[2]:.2f}"
    )

    weights = fitted(stems, profiles)
    print("  stems of the last words in -am as a mixture of what each ending takes inside the lines:")
    print("  " + ", ".join(f"{form} {weights[form]:.3f}" for form in (*FORMS, OWN)))
    drawn = [fitted(rng.choices(stems, k=len(stems)), profiles) for _ in range(DRAWS)]
    print(f"  by group, with the spread over {DRAWS} texts of the same margin words drawn again:")
    for name, members in GROUPS.items():
        again = [sum(weights[form] for form in members) for weights in drawn]
        print(f"    {name:22s} {sum(weights[form] for form in members):.3f} +- {statistics.pstdev(again):.3f}")

    print("  the most frequent margin words and the same stem inside the lines (count of each form):")
    for stem, count in Counter(stems).most_common(SHOWN):
        seen = ", ".join(
            f"{stem + form} {profiles[form].counts[stem]}" for form in FORMS if profiles[form].counts[stem]
        )
        print(f"    {stem + CLOSING:9s} {count:3d} | {seen or '-'}")

    show_plants(stems, inside, profiles, rng)


def show_plants(stems: list[str], inside: list[str], profiles: dict[str, Profile], rng: random.Random) -> None:
    print(
        f"  plants, {PLANTS} texts each: the margin words drawn from inside words of one ending; weight the fit gives back"
    )
    print(f"  {'drawn from':16s} " + " ".join(f"{form:>6s}" for form in (*FORMS, OWN)))
    sources = {form: [word[: -len(form)] for word in inside if word.endswith(form)] for form in FORMS}
    sources[WHOLE] = [stem for form in FAMILY for stem in sources[form]]
    hands = [(form,) for form in FORMS] + list(MIXED) + [(WHOLE,)]
    for hand in hands:
        found = []
        for _ in range(PLANTS):
            drawn = [rng.choice(sources[hand[number % len(hand)]]) for number in range(len(stems))]
            found.append(fitted(drawn, profiles))

        print(
            f"  {' + '.join(hand):16s} "
            + " ".join(f"{statistics.mean(weights[form] for weights in found):6.3f}" for form in (*FORMS, OWN))
        )


def fitted(stems: list[str], profiles: dict[str, Profile]) -> dict[str, float]:
    """
    Weights of the candidate endings in a mixture of their stem profiles that is nearest to the given stems.
    `own` takes the stems that no candidate ending has inside the lines.
    """
    counts = Counter(stems)
    total = sum(counts.values())
    names = [*FORMS, OWN]
    weights = dict.fromkeys(names, 1 / len(names))
    floor = 1 / (10 * total)
    for _ in range(ROUNDS):
        gained = dict.fromkeys(names, 0.0)
        for stem, count in counts.items():
            parts = {form: weights[form] * profiles[form].share(stem) for form in FORMS}
            parts[OWN] = weights[OWN] * floor
            whole = sum(parts.values())
            for name, part in parts.items():
                gained[name] += count * part / whole

        weights = {name: gained[name] / total for name in names}

    return weights


def profiles_of(inside: list[str]) -> dict[str, Profile]:
    out = {}
    for form in FORMS:
        counts = Counter(word[: -len(form)] for word in inside if word.endswith(form))
        out[form] = Profile(counts=counts, total=sum(counts.values()))

    return out


def paragraphs_of(language: str, reading: str):
    if language == "B":
        for _, paragraphs in sorted(harness.load_b(reading, min_words=3).items()):
            for paragraph in paragraphs:
                yield [list(line.words) for line in paragraph]

        return

    harness.attach_voynich_box()
    from box import sources

    for page in sources.pages(reading=reading, kind="P"):
        if page.language != language:
            continue

        for paragraph in page.paragraphs:
            lines = [[word.written for word in line if word.written and word.written.isalpha()] for line in paragraph]
            yield [line for line in lines if len(line) >= 3]


class MarginForm:
    """
    The last word of a line that ends in `form` may be written with `am` in place of the form (one flag a line).
    """

    def __init__(self, form: str) -> None:
        self.form = form

    def write(self, words: list[str], closed: bool) -> list[str]:
        if not closed:
            return list(words)

        assert words[-1].endswith(self.form)
        return [*words[:-1], words[-1][: -len(self.form)] + CLOSING]

    def read(self, line: list[str]) -> tuple[list[str], bool]:
        if not line[-1].endswith(CLOSING):
            return list(line), False

        return [*line[:-1], line[-1][: -len(CLOSING)] + self.form], True


@dataclass(frozen=True)
class Profile:
    """
    The stems one ending takes inside the lines.
    """

    counts: Counter
    total: int

    def share(self, stem: str) -> float:
        return self.counts[stem] / self.total if self.total else 0.0


if __name__ == "__main__":
    main()
