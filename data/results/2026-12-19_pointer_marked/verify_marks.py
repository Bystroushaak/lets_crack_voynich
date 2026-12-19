"""
Verify the extra mark, including genuine P4/16, and the blind control.

Run from data/ with PYTHONPATH=../scripts
python results/2026-12-19_pointer_marked/verify_marks.py
"""

from __future__ import annotations

import argparse

from marked import get
from marked import HERE
from marked import Hand
from marked import line
from marked import read
from marked import RULES
from marked import Route
from marked import after
from marked import check
from marked import usual
from marked import write
from marked import permit
from marked import literal

from mask import save
from mask import compare
from pathlib import Path
from q_copy import TABLE
from first_read import emit
from first_read import THREE
from first_read import choose
from itertools import product
from collections import Counter
from first_read import proposal
from itertools import combinations
from verify_first import plaintext
from box.control.streams import rng
from collections import defaultdict
from verify_first import check_classes


def local() -> list[str]:
    forms = {(p, x, w) for p, row in enumerate(TABLE, 1) for x, w in enumerate(row, 1) if w.startswith(("ch", "sh"))}
    assert forms == {(1, 13, "ch"), (2, 15, "ch"), (4, 12, "ch"), (4, 16, "sh")}
    count = 0
    for p, s, v in product(range(1, 5), range(1, 18), range(17)):
        h = Hand(p, s, v)
        assert proposal(h, (16,)) == usual(h)
        if usual(h) == 4:
            assert proposal(h, (12,)) == 4
        for w in ("ch", "chol", "chor", "chedy", "cheedy", "cheodal", "cheey", "cheol", "chdar", "cheeody"):
            a = literal(h, w)
            b = literal(h, "sh" + w[2:])
            assert bool(b) == bool(a and a[0] == usual(h) == 4)
            count += 1

    settings = list(check_classes().values()) + [Hand(p, 0, 0) for p in range(1, 5)]
    tests = 0
    for h in settings:
        b = usual(h)
        for k in range(3):
            for tail in product(range(1, 18), repeat=k):
                for x in (12, 13, 15, 16):
                    xs = (x,) + tail
                    p = choose(h, xs, "exact") if h.slot else h.p
                    w = emit(p, xs, THREE)
                    for rule in RULES:
                        new = "sh" + w[2:] if w.startswith("ch") and permit(b, p, rule) else w
                        assert get(h, new, rule) == (p, xs)
                        if rule in ("local", "optional"):
                            assert get(h, w, rule) == (p, xs)
                        tests += 1

    return [
        f"{count} P4 vacancy checks across all incoming settings.",
        f"{tests} short round trips across {len(settings)} entry cases, first slots 12, 13, 15, 16.",
    ]


def counts(r: Route, v: int) -> Counter:
    h = Hand(r.starts[0], 0, v)
    result = Counter()
    for w, p, xs in zip(r.words, r.starts, r.inputs, strict=True):
        if w.startswith("ch"):
            if usual(h) != p:
                result["moves"] += 1
            elif p == 4:
                result["occupied"] += 1
            else:
                result["stays"] += 1
        elif w.startswith("sh"):
            result["literal_sh"] += 1
        h = after(p, xs, h.phase)

    return result


def trials() -> list[dict]:
    data = plaintext()
    totals = defaultdict(Counter)
    for i in range(1000):
        draw = rng(601, "first", i)
        p, v = draw.randint(1, 4), draw.randrange(17)
        words = tuple(next(data) for _ in range(5))
        pile = list(sum(words, ()))
        draw.shuffle(pile)
        it = iter(pile)
        shuffled = tuple(tuple(next(it) for _ in group) for group in words)
        forced = tuple((draw.choice((12, 13, 15, 16)),) + group for group in words)
        for label, gs in (("Latin", words), ("shuffled", shuffled), ("forced", forced)):
            original = write(gs, p, v)
            events = counts(original, v)
            for mode in RULES:
                marked = line(original, v, mode)
                check(marked, v, mode)
                assert read(marked.words, p, v, mode) == marked
                assert marked._replace(words=original.words) == original
                changed = sum(a != b for a, b in zip(marked.words, original.words, strict=True))
                if mode == "move":
                    assert changed == events["moves"]
                if mode == "stay":
                    assert changed == events["stays"]

                counts_row = totals[label, mode]
                counts_row.update(messages=1, words=len(gs), changed=changed)
                counts_row.update(events)
                if mode not in ("optional", "local"):
                    continue

                options = [j for j, (a, b) in enumerate(zip(marked.words, original.words, strict=True)) if a != b]
                subset = frozenset(j for j in options if draw.randrange(2))
                partial = line(original, v, mode, subset)
                assert read(partial.words, p, v, mode) == partial

    return [{"text": label, "rule": mode, **v} for (label, mode), v in totals.items()]


def margins() -> str:
    tests = 0
    for n in range(1, 9):
        for m, h in product(range(n + 1), repeat=2):
            values = [sum(x < m for x in combo) for combo in combinations(range(n), h)]
            for k in set(values):
                marks = set(range(k)) | set(range(m, m + h - k))
                rows = [
                    {"form": "word", "loc": "page.1", "index": 2, "move": int(i < m), "mark": int(i in marks)}
                    for i in range(n)
                ]
                r = compare(rows, "page")
                assert r["sh_moves"] == k and r["min"] == min(values) and r["max"] == max(values)
                assert abs(r["p_high"] - sum(x >= k for x in values) / len(values)) < 1e-8
                assert abs(r["p_low"] - sum(x <= k for x in values) / len(values)) < 1e-8
                tests += 1

    return f"{tests} exact masked-assignment tails checked against all placements through 8 sites."


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    lines = local() + [margins()]
    save(args.out / "plant.tsv", trials())
    (args.out / "checks.txt").write_text("\n".join(lines) + "\n")
    print(*lines, sep="\n")


if __name__ == "__main__":
    main()
