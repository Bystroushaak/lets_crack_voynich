"""
Check the reversible two-input ending against active spaces alone.

See ending_plan.md. Use the same initial-matched draws as stress.py.
Re-encode every admitted recorded path, including every initial arm.

Run from data/ with PYTHONPATH=../scripts
python results/2026-12-18_pointer_join/tail_score.py
"""

from __future__ import annotations

import argparse

from tails import Hand
from joined import HERE
from tails import RULES
from tails import TAILS
from tails import Words
from pathlib import Path
from stress import groups
from tails import explain
from stress import shuffle
from join_score import Line
from join_score import save
from joined import readings
from tails import read_form
from join_score import CASES
from tails import read_words
from tails import write_form
from itertools import product
from tails import write_words
from join_score import outside
from collections import Counter
from tails import ordinary_form
from join_score import paragraphs
from verify_first import plaintext
from box.control.streams import rng
from collections import defaultdict


def plants() -> list[dict]:
    counts = defaultdict(Counter)
    for p, s, v in product(range(1, 5), range(1, 18), range(17)):
        h = Hand(p, s, v)
        for t, xs in TAILS.items():
            f = ordinary_form(h, xs)
            assert f.text == t and f.start == (3 if t == "dy" else 1)

    for p, v, a, b in product(range(1, 5), range(17), range(1, 18), range(1, 18)):
        for t, ys in TAILS.items():
            h = Hand(p, 0, v)
            f = write_form(h, (a, b) + ys, t)
            assert read_form(h, f.text, t) == f
            counts["forced", t].update(words=1, used=int(bool(f.cut)))

    data = plaintext()
    for i in range(1000):
        draw = rng(601, "first", i)
        h = Hand(draw.randint(1, 4), 0, draw.randrange(17))
        words = tuple(next(data) for _ in range(5))
        pile = list(sum(words, ()))
        draw.shuffle(pile)
        it = iter(pile)
        moved = tuple(tuple(next(it) for _ in w) for w in words)
        forced = tuple((w if len(w) >= 2 else w + w) + draw.choice(tuple(TAILS.values())) for w in words)
        for name, gs in (("Latin", words), ("shuffled", moved), ("long_forced", forced)):
            for rule in RULES:
                route = write_words(gs, h, rule)
                ws = tuple(f.text for f in route)
                assert read_words(ws, h, rule) == route
                counts[name, rule].update(words=len(gs), used=sum(bool(f.cut) for f in route), messages=1)
    return [dict(text=t, rule=k, **c) for (t, k), c in counts.items()]


def read_count(ws: Words, rule: str) -> int:
    return sum(read_words(ws, Hand(p, 0, 0), rule) is not None for p in range(1, 5))


def possible(w: str) -> bool:
    return bool(readings(w) or (w[-2:] in TAILS and len(w) > 2 and any(len(xs) >= 2 for _, xs in readings(w[:-2]))))


def controls(src: str, docs: dict[str, Line], draws: int) -> list[dict]:
    totals = defaultdict(Counter)
    for loc, line in docs.items():
        ws = line.words
        if not outside(loc) or len(ws) < 2 or not all(map(possible, ws)):
            continue

        for mode, fixed in (("shuffle", False), ("initials", True)):
            buckets = groups(line, fixed)
            for k in range(draws + 1):
                order = shuffle(ws, buckets, loc, k, mode) if k else ws
                for rule in RULES:
                    n = read_count(order, rule)
                    totals[mode, k, rule].update(
                        admitted=int(n > 0), unique=int(n == 1), long_unique=int(n == 1 and len(ws) >= 4)
                    )

    return [dict(src=src, mode=m, seed=k, rule=r, **v) for (m, k, r), v in totals.items()]


def examples() -> list[dict]:
    return [
        {"loc": loc, "variant": tag, "rule": rule, "n": read_count(tuple(text.split()), rule), "words": text}
        for loc, good, bad in CASES
        for tag, text in (("original", good), ("moved", bad))
        for rule in RULES
    ]


def paths(ws: Words, rule: str) -> dict:
    reached = defaultdict(list)
    for i in range(len(ws)):
        for p in range(1, 5):
            h = Hand(p, 0, 0)
            route = ()
            for j in range(i, len(ws)):
                f = read_form(h, ws[j], rule)
                if f is None:
                    break
                assert write_form(h, f.xs, rule, stay=rule == "optional" and not f.cut) == f
                route += (f,)
                reached[i, j + 1].append(route)
                h = f.end

    return reached


def inspect(src: str, docs: dict[str, Line]) -> tuple[list[dict], list[dict]]:
    sums = defaultdict(Counter)
    lines = []
    tested = Counter()
    for loc, line in docs.items():
        if not outside(loc):
            continue

        ws = line.words
        n = len(ws)
        tested.update(word=n, all=n * (n - 1) // 2, lines=int(n > 1))
        old = paths(ws, "plain")
        for rule in RULES:
            new = paths(ws, rule) if rule != "plain" else old
            for i, j in sorted(set(old) | set(new)):
                a = old.get((i, j), [])
                b = new.get((i, j), [])
                stats = {
                    "admitted": int(bool(b)),
                    "unique": int(len(b) == 1),
                    "gain": int(not a),
                    "loss": int(not b),
                    "new_unique": int(len(b) == 1 and len(a) != 1),
                    "lost_unique": int(len(a) == 1 and len(b) != 1),
                    "changed": int(len(a) == len(b) == 1 and a != b),
                }
                for kind in (("word",) if j == i + 1 else ("all", "lines") if j - i == n else ("all",)):
                    sums[kind, rule].update(stats)

                if j - i == n and n > 1:
                    for rt in b:
                        lines.append(
                            {
                                "src": src,
                                "rule": rule,
                                "loc": loc,
                                "n": n,
                                "start": rt[0].start,
                                "prior": len(a),
                                "count": len(b),
                                "words": explain(rt),
                                "cuts": sum(bool(f.cut) for f in rt),
                                "inputs": " / ".join(" ".join(map(str, f.xs)) for f in rt),
                                "phase": rt[-1].end.phase,
                            }
                        )

    return [dict(src=src, rule=r, subset=s, tested=tested[s], **c) for (s, r), c in sums.items()], lines


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE)
    parser.add_argument("--draws", type=int, default=199)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    save(args.out / "tail_plant.tsv", plants())
    save(args.out / "tail_examples.tsv", examples())
    counts, lines, ctrl = [], [], []
    for s in ("zl", "it"):
        docs = paragraphs(s)
        report, hits = inspect(s, docs)
        counts.extend(report)
        lines.extend(hits)
        print(s, [r for r in report if r["subset"] == "lines"], flush=True)
        checks = controls(s, docs, args.draws)
        for r in checks:
            if not r["seed"]:
                match = next(x for x in report if x["rule"] == r["rule"] and x["subset"] == "lines")
                assert (match["admitted"], match["unique"]) == (r["admitted"], r["unique"])
        ctrl.extend(checks)

    save(args.out / "tails.tsv", counts)
    save(args.out / "tail_lines.tsv", lines)
    save(args.out / "tail_controls.tsv", ctrl)


if __name__ == "__main__":
    main()
