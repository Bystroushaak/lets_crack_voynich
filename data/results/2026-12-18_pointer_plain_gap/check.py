"""Independent forward and inverse checks for the I597 gap experiment."""

from __future__ import annotations

from box import sources
from motion import emit
from motion import read
from motion import Words
from motion import Reading
from itertools import product
from collections import Counter
from box.plaintext import latin17
from box.control.streams import rng
from collections import defaultdict
from collections.abc import Iterator


def main() -> None:
    print("Prediction: inverse recovers every emitting route, including shuffled letters.")
    print("Prediction: a different letter string with the same full end state exists within three contacts.")
    shapes = [
        (1, 3, 4, 3, 4, 3, 3, 2),
        (3, 4, 6),
        (3, 2, 4),
        (2, 1, 2, 3),
    ]
    plant(shapes)
    short_check()
    repeated_example()
    pending_lookahead()


def plain_letters() -> Iterator[int]:
    """Take successive letters of the existing project Latin plant. No fitted key."""
    for line in sources.corpora.words("latin", tokenizer="model", only=latin17.PLANT_TEXT):
        for word in line:
            for index in latin17.fold(word):
                yield index + 1


def plant(shapes: list[tuple[int, ...]]) -> None:
    print("Latin control", latin17.PLANT_TEXT, latin17.LETTERS17, "includes the contact counts of f54v.4 and f57r.5")
    text = plain_letters()
    tallies = Counter()
    for trial in range(500):
        rand = rng(597, "plain", trial)
        sizes = shapes[trial % len(shapes)]
        slots = [next(text) for _ in range(sum(sizes))]
        start = rand.randrange(1, 5)
        phase = rand.randrange(17)
        gaps = "".join(rand.choice("AC") for _ in sizes[1:])
        for label in ("Latin", "shuffled"):
            if label == "shuffled":
                rand.shuffle(slots)

            seq = iter(slots)
            groups = tuple(tuple(next(seq) for _ in range(n)) for n in sizes)
            words, end = emit(start, groups, gaps, phase)
            paths = tuple(read(words, phase, start))
            assert Reading(start, groups, gaps, end) in paths
            assert len(paths) == len(set(paths))
            for route in paths:
                assert emit(start, route.groups, route.gaps, phase) == (words, route.end)

            tallies[label, "recovered"] += 1
            tallies[label, "unique input"] += len({r.letters for r in paths}) == 1
            tallies[label, "unique input given actions"] += len({r.letters for r in paths if r.gaps == gaps}) == 1

    for key, n in sorted(tallies.items()):
        print(*key, n)


def short_check() -> None:
    for size in (1, 2, 3):
        lengths = (1,) * size
        total = ambiguities = distinct = same_count = 0
        for arm in range(1, 5):
            by_text: dict[Words, set[Reading]] = defaultdict(set)
            for letters in product(range(1, 18), repeat=size):
                groups = tuple((x,) for x in letters)
                for actions in product("AC", repeat=size - 1):
                    gaps = "".join(actions)
                    words, end = emit(arm, groups, gaps)
                    by_text[words].add(Reading(arm, groups, gaps, end))
                    total += 1

            for words, paths in by_text.items():
                inverse = [r for r in read(words, start=arm) if r.lengths == lengths]
                assert len(inverse) == len(paths) and set(inverse) == paths
                by_end = defaultdict(list)
                for p in paths:
                    by_end[p.end].append(p)

                for variants in by_end.values():
                    if len(variants) < 2:
                        continue

                    ambiguities += 1
                    distinct += len({p.letters for p in variants}) > 1
                    same_count += any(
                        a.letters != b.letters and a.gaps.count("A") == b.gaps.count("A")
                        for a in variants
                        for b in variants
                    )

        print(
            size,
            "contacts",
            total,
            "traces, repeated keys",
            ambiguities,
            "different inputs",
            distinct,
            "also same active count",
            same_count,
        )
        assert bool(distinct) == (size == 3)


def repeated_example() -> None:
    first = ((14,), (7,), (13,))
    second = ((14,), (14,), (13,))
    words, state = emit(1, first, "AA")
    assert words == ("t", "l", "ch") and state == (1, 13, 0)
    assert emit(1, second, "CA") == (words, state)
    for x in range(1, 18):
        assert emit(1, first + ((x,),), "AAC") == emit(1, second + ((x,),), "CAC")
        assert emit(1, first + ((x,),), "AAA") == emit(1, second + ((x,),), "CAA")

    assert emit(1, first + second, "AAACA") == emit(1, second + first, "CAAAA") == (words + words, state)
    print("Same count and same slot histogram", " ".join(words + words), state)


def pending_lookahead() -> None:
    for prefix in ((10, 16, 2), (10, 12, 9), (10, 12, 1), (10, 16)):
        groups = ((4,),) + tuple((i,) for i in prefix)
        for gaps in ("A" + "C" * (len(prefix) - 1), "A" * len(prefix)):
            words, end = emit(2, groups, gaps)
            assert Reading(2, groups, gaps, end) in set(read(words))
    print("Lookahead across visible gaps passed.")


if __name__ == "__main__":
    main()
