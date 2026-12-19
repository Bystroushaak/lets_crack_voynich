"""
Check the compulsory-q condition on eight ordinary marks using only the standard library.
Run python3 eight.py with out/eight_sites.tsv beside it. One step for ch, one for each e.
"""

import csv
import argparse
from pathlib import Path

LETTERS = "okeydtCl"
DEFAULT = Path(__file__).with_name("out") / "eight_sites.tsv"
HELD = ("f84v.13", "f114v.15")


def tokenise(phrase):
    text = phrase.replace(" ", "").replace("ch", "C")
    if not text.startswith("qo") or not set(text[1:]) <= set(LETTERS):
        raise ValueError(f"Outside the eight-mark test: {phrase}")
    return text


def instructions(words, depth):
    """Stop a reading just before the first mark with no assigned motion."""
    known = LETTERS[:depth]
    checks = set()
    for word in words:
        paths = []
        for n in ((1, 2, 3) if word.startswith("qok") else (1, 2)):
            path = []
            for c in word[n:]:
                if c not in known:
                    break
                path.append(known.index(c))
            if not path:
                break
            paths.append(tuple(path))
        else:
            if any(depth - 1 in p for p in paths):
                checks.add(tuple(paths))
    return sorted(checks, key=lambda t: (len(t), -sum(map(len, t)), t))


def fits(key, checks):
    for readings in checks:
        for path in readings:
            total = 0
            for i in path:
                total += key[i]
                if total >= 17:
                    total -= 17
                if total == 0:
                    break
            else:
                break
        else:
            return False
    return True


def search(words):
    # qoo forces a nonzero o, so choose the step of o as the unit.
    if not any(w.startswith("qoo") for w in words):
        raise ValueError("This sample does not itself justify setting o to 1.")
    rows = [(1,)]
    counts = [1]
    for depth in range(2, len(LETTERS) + 1):
        checks = instructions(words, depth)
        rows = [old + (j,) for old in rows for j in range(17) if j not in old and fits(old + (j,), checks)]
        counts.append(len(rows))
    return counts, rows


def trace(phrase, key):
    text = tokenise(phrase)
    values = dict(zip(LETTERS, key, strict=True))
    for cut in ("q", "qo", "qok"):
        if not text.startswith(cut):
            continue
        total = 0
        terms = []
        for c in text[len(cut) :]:
            total += values[c]
            terms.append(f"{'ch' if c=='C' else c}={total}")
            if total % 17 == 0:
                break
        yield cut, terms, total


def main(args):
    with args.file.open(encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle, delimiter="\t"))
    assert len(rows) == 1585
    training = {tokenise("".join(r["words"].split()[:3])) for r in rows if r["line"] not in HELD}
    counts, solutions = search(training)
    print("Different joined prefixes ignoring the two demonstration lines", len(training))
    print("Counts for o k e y d t ch l", *counts)
    assert solutions == [(1, 8, 7, 13, 0, 4, 14, 3)]
    rule = solutions[0]
    print("Shifts", *rule)
    for r in rows:
        if r["line"] not in HELD or len(r["words"].split()) != 4:
            continue
        print(r["line"], r["words"])
        for mark, trail, t in trace(r["words"], rule):
            assert trail and t % 17 == 0
            print(" ", mark, " ".join(trail))
    words = {tokenise(r["words"]) for r in rows}
    counts, solutions = search(words)
    assert len(words) == 453 and counts == [1, 15, 148, 1120, 3114, 2363, 137, 0] and not solutions
    print(len(words), "joined forms", *counts)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", type=Path, default=DEFAULT)
    main(parser.parse_args())
