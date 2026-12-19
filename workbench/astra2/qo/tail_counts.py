"""Look for a repeated ordinary ending with independently variable marker lengths."""

import numpy as np
from common import write
from common import output
from common import latin17
from patterns import blocks
from patterns import squares
from itertools import product
from itertools import pairwise
from patterns import references
from return_reader import decks
from return_reader import plain
from dataclasses import dataclass
from collections import defaultdict
from return_reader import read_text


@dataclass(frozen=True)
class Case:
    label: str
    width: int
    distance_a: tuple = (5, 6)
    distance_b: tuple = (4, 5)
    repeat_e: bool = False
    distinct: bool = True


CASES = (
    Case("ordinary", 3, repeat_e=True),
    Case("ordinary_allow_equal", 3, repeat_e=True, distinct=False),
    Case("last3", 3),
    Case("last2", 2),
    Case("last1", 1),
    Case("three_fused", 3, (4, 5), (4, 5)),
    Case("two_fused", 2, (3, 4), (3, 4)),
    Case("one_fused", 1, (2, 3), (2, 3)),
    Case("any_three", 3, tuple(range(3, 9)), tuple(range(3, 9)), distinct=False),
    Case("any_two", 2, tuple(range(2, 9)), tuple(range(2, 9)), distinct=False),
)
TEMPLATES = ("AABBA", "AAA", "BBB", "AA", "BB", "AABB")


def specs(case, pattern, skip):
    kept = [i for i in range(len(pattern)) if i != skip]
    gaps = []
    for i, j in pairwise(kept):
        lengths = [case.distance_a if char == "A" else case.distance_b for char in pattern[i + 1 : j + 1]]
        gaps.append(sorted({sum(seq) for seq in product(*lengths)}))
    return [case.repeat_e and pattern[i] == "A" for i in kept], gaps


class Scan:
    def __init__(self, data, width):
        self.data = data
        self.width = width
        self.pieces = blocks(data, width)
        self.n = len(self.pieces)
        letters = np.frombuffer(data, dtype=np.uint8)
        self.distinct = np.ones(self.n, dtype=bool)
        for i in range(width):
            for j in range(i):
                self.distinct &= letters[i : i + self.n] != letters[j : j + self.n]

        self.double = np.zeros(self.n, dtype=bool)
        self.double[1:] = letters[: self.n - 1] == letters[1 : self.n]
        self.equal = {}

    def matching(self, d):
        if d not in self.equal:
            self.equal[d] = self.pieces[d:] == self.pieces[:-d]
        return self.equal[d]

    def starts(self, case, pattern, skip=None):
        twice, jumps = specs(case, pattern, skip)
        ok = self.double.copy() if twice[-1] else np.ones(self.n, dtype=bool)
        for needs_double, lengths in reversed(list(zip(twice, jumps))):
            prev = np.zeros(self.n, dtype=bool)
            for d in lengths:
                prev[:-d] |= self.matching(d) & ok[d:]
            if needs_double:
                prev &= self.double
            ok = prev

        if case.distinct:
            ok &= self.distinct
        return np.flatnonzero(ok)


def slow(data, case, pattern, skip=None):
    double, gaps = specs(case, pattern, skip)
    result = []
    for i in range(len(data) - case.width + 1):
        block = data[i : i + case.width]
        if case.distinct and len(set(block)) < case.width:
            continue
        if double[0] and (i == 0 or data[i - 1] != block[0]):
            continue
        possible = {i}
        for repeat, steps in zip(double[1:], gaps):
            possible = {
                j + d
                for j, d in product(possible, steps)
                if data.startswith(block, j + d) and (not repeat or data[j + d - 1] == block[0])
            }
        if possible:
            result.append(i)
    return result


def check():
    rng = np.random.default_rng(108766)
    for n in range(1, 21):
        data = rng.integers(0, 1 + n % 6, 25 + n, dtype=np.uint8).tobytes()
        for case in CASES:
            scanner = Scan(data, case.width)
            for pattern, skip in (("AA", None), ("AABBA", None), ("AABBA", n % 5)):
                fast = scanner.starts(case, pattern, skip)
                assert slow(data, case, pattern, skip) == fast.tolist()

    for template in ("AABBA", "AAA", "BBB"):
        ciphertext = "".join("qokeedy" if x == "A" else "qokedy" for x in template)
        path = read_text(decks()[33], 2, 2, ciphertext, "direct")
        assert path
        data = bytes(latin17.fold(plain(path)))
        assert Scan(data, 3).starts(CASES[0], template)[0] == 1 + int(template[0] == "A")

    print("Three actual wheel plants and 600 direct scans passed", flush=True)


def first_four(name, data):
    hits = np.flatnonzero(squares(data, 6)[: len(data) - 21] & squares(data, 5)[12:])
    for i in map(int, hits):
        x, y = data[i : i + 6], data[i + 12 : i + 17]
        assert data.startswith(x + x + y + y, i)
        letters = latin17.LETTERS17
        yield {
            "book": name,
            "offset": i,
            "x": "".join(letters[j] for j in x),
            "y": "".join(letters[j] for j in y),
            "fifth": "".join(letters[j] for j in data[i + 22 : i + 27]),
        }


def book_summary(name, mode, data):
    by_width = {w: Scan(data, w) for w in (1, 2, 3)}
    for case in CASES:
        scanner = by_width[case.width]
        counts = {}
        for template in TEMPLATES:
            hits = scanner.starts(case, template)
            counts[template] = len(hits)
        if case.label == "ordinary":
            for i in range(5):
                counts[f"skip{i+1}"] = len(scanner.starts(case, "AABBA", i))

        yield dict(book=name, mode=mode, reading=case.label, **counts)


def run(directory):
    check()
    rng = np.random.default_rng(77538)
    table, examples = [], []
    sums = defaultdict(lambda: defaultdict(int))
    for book, data in references():
        examples.extend(first_four(book, data))
        perm = rng.permutation(np.frombuffer(data, dtype=np.uint8)).tobytes()
        for mode, value in (("source", data), ("shuffled", perm)):
            for row in book_summary(book, mode, value):
                table.append(row)
                for k, count in row.items():
                    if isinstance(count, int):
                        sums[mode, row["reading"]][k] += count

    write(directory / "near_miss.tsv", examples)
    write(directory / "variable_by_book.tsv", table)
    write(directory / "variable.tsv", [dict(mode=m, reading=r, **values) for (m, r), values in sums.items()])


if __name__ == "__main__":
    run(output(__doc__))
