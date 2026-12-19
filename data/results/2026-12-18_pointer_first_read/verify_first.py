"""
Test every distinct entry rule on all one- to three-slot words.

Classify a setting by the ordinary arm and by the applicable guarded
half turns. Check this reduction independently on all 1156 settings.
Then replay Latin and shuffled five-word messages with and without
the starting arm. This is a reversibility check at a known key.

Run from data/ with PYTHONPATH=../scripts
python results/2026-12-18_pointer_first_read/verify_first.py
"""

from __future__ import annotations

import csv
import argparse

from box import sources
from pathlib import Path
from first_read import HERE
from first_read import Hand
from first_read import emit
from first_read import take
from first_read import RULES
from first_read import Route
from first_read import Slots
from first_read import THREE
from first_read import after
from first_read import write
from first_read import choose
from first_read import decode
from itertools import product
from collections import Counter
from first_read import ordinary
from first_read import proposal
from box.plaintext import latin17
from box.control.streams import rng
from collections import defaultdict
from collections.abc import Iterator


def normal(h: Hand) -> int:
    if h.phase == 9:
        return 4
    if h.phase == 12:
        return h.p % 4 + 1
    if h.phase == 14:
        return (h.p - 2) % 4 + 1
    return h.p


def categorise(h: Hand) -> tuple[int, int]:
    tag = {(2, 16): 2, (4, 8): 4}.get((h.p, h.slot), 0)
    return normal(h), tag


def target(key: tuple[int, int], xs: Slots) -> int:
    b, tag = key
    if xs[0] == 10:
        return 3 if xs[:3] == (10, 12, 9) or xs == (10, 16) else 1
    if xs[0] == 13:
        return 1
    if tag == 2 and xs[0] == 12:
        return 4
    if tag == 4 and xs[0] in (1, 15):
        return 2
    return b


def check_classes() -> dict[tuple[int, int], Hand]:
    classes = {}
    samples = [(x,) for x in range(1, 18)] + [(10, 16), (10, 12, 9), (10, 16, 5), (10, 12, 9, 8)]
    for p, x, v in product(range(1, 5), range(1, 18), range(17)):
        h = Hand(p, x, v)
        key = categorise(h)
        classes[key] = h
        assert normal(h) == ordinary(h)
        for xs in samples:
            assert target(key, xs) == proposal(h, xs)
    return classes


def exhaustive() -> list[str]:
    classes = check_classes()
    log = [f"4 arms x 17 slots x 17 follower positions, {len(classes)} entry cases.", str(sorted(classes))]
    for n in range(1, 4):
        counts = Counter()
        for key, h in sorted(classes.items()):
            for xs in product(range(1, 18), repeat=n):
                assert proposal(h, xs) == target(key, xs)
                for rule in RULES:
                    p = choose(h, xs, rule)
                    w = emit(p, xs, THREE)
                    assert take(h, w, rule) == (p, xs)
                    counts[rule] += 1
                    if rule == "optional":
                        b = normal(h)
                        assert take(h, emit(b, xs, THREE), rule) == (b, xs)

        assert set(counts.values()) == {len(classes) * 17**n}
        log.append(f"{n} contacts, {counts['exact']} cases recovered for each of {len(counts)} rules.")
    return log


def plaintext() -> Iterator[Slots]:
    for row in sources.corpora.words("latin", tokenizer="model", only=latin17.PLANT_TEXT):
        for word in row:
            xs = tuple(v + 1 for v in latin17.fold(word))
            if xs:
                yield xs


def events(r: Route, v: int) -> Counter:
    c = Counter()
    h = after(r.starts[0], r.inputs[0], v)
    for p, xs in zip(r.starts[1:], r.inputs[1:], strict=True):
        b = normal(h)
        a = target(categorise(h), xs)
        assert p in (a, b)
        c.update(gaps=1, proposed=int(a != b), moved=int(p != b), stayed=int(b != a and p == b))
        h = after(p, xs, h.phase)
    assert h == r.end
    return c


def control() -> list[dict]:
    tallies = defaultdict(Counter)
    stream = plaintext()
    for i in range(1000):
        random = rng(601, "first", i)
        start = random.randint(1, 4)
        v = random.randrange(17)
        words = tuple(next(stream) for _ in range(5))
        for label in ("Latin", "shuffled"):
            if label == "shuffled":
                pile = list(sum(words, ()))
                random.shuffle(pile)
                seq = iter(pile)
                words = tuple(tuple(next(seq) for _ in group) for group in words)

            for rule in RULES:
                r = write(words, start, v, rule)
                assert decode(r.words, start, v, rule) == r
                modes = [decode(r.words, a, v, rule) for a in range(1, 5)]
                distinct = {result.inputs for result in modes if result}
                counts = tallies[label, rule]
                counts.update(
                    known_start=1,
                    unique_inputs_free_start=int(len(distinct) == 1),
                    unique_start=int(modes.count(None) == 3),
                )
                counts.update(events(r, v))

    return [dict(src=src, rule=rule, **v) for (src, rule), v in tallies.items()]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    lines = exhaustive()
    lines.append(f"1000 groups of 5 words of {latin17.PLANT_TEXT}, alphabet {latin17.LETTERS17}.")
    data = control()
    with (args.out / "plant.tsv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(data[0]), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(data)
    (args.out / "checks.txt").write_text("\n".join(lines) + "\n")
    print(*lines, sep="\n")


if __name__ == "__main__":
    main()
