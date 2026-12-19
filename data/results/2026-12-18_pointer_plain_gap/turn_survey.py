"""
Does the directional rule preserve useful readings on fresh pages?

Count spans, complete lines, changes from I594, unique readings, and
input disagreements when the initial pointer is known. Exclude every
folio used in the five examples for the transfer comparison. Use the
same within-line shuffles as survey.py. Replay every manuscript route.

Run from data/ with PYTHONPATH=../scripts
python results/2026-12-18_pointer_plain_gap/turn_survey.py
"""

from __future__ import annotations

import re
import csv
import argparse

from motion import HERE
from motion import read
from motion import Words
from motion import Reading
from motion import combine
from motion import contacts

from survey import Line
from survey import save
from pathlib import Path
from survey import excerpts
from transfer import outside
from survey import paragraphs
from clockwise import POLICIES
from clockwise import read_turn
from collections import Counter
from survey import shuffle_line
from clockwise import write_turn
from collections import defaultdict
from collections.abc import Iterator


def folio(loc: str) -> int:
    return int(re.match(r"f(\d+)", loc)[1])


def examples() -> list[dict]:
    path = HERE.parent / "2026-12-18_pointer_constraints" / "witnesses.tsv"
    with path.open() as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def transfer(loc: str) -> bool:
    return outside(loc) and folio(loc) not in TRAINING


TRAINING = {54} | {folio(r["loc"]) for r in examples()}


def replay(words: Words, r: Reading, policy: str, phase: int = 0) -> None:
    rev = policy == "reverse"
    assert write_turn(r.start, r.groups, r.gaps, phase, rev) == (words, r.end)
    if "C" in r.gaps:
        blocks = tuple(combine(r.groups, r.gaps))
        merged, state = write_turn(r.start, blocks, "A" * (len(blocks) - 1), phase, rev)
        assert "".join(merged) == "".join(words) and state == r.end


def count(routes: list[Reading], reference: list[Reading]) -> dict:
    by_pointer = defaultdict(set)
    for r in routes:
        by_pointer[r.start].add(r.letters)

    return {
        "tested": 1,
        "readable": int(bool(routes)),
        "unique": int(len(routes) == 1),
        "unique_letters": int(bool(routes) and len({r.letters for r in routes}) == 1),
        "known_start_clash": int(any(len(g) > 1 for g in by_pointer.values())),
        "lift_needed": int(bool(routes) and all("C" in r.gaps for r in routes)),
        "gain": int(not reference and bool(routes)),
        "loss": int(bool(reference) and not routes),
        "unique_gained": int(len(reference) != 1 and len(routes) == 1),
        "unique_lost": int(len(reference) == 1 and len(routes) != 1),
        "changed_input": int(len(reference) == len(routes) == 1 and reference[0].letters != routes[0].letters),
        "changed_phase": int(len(reference) == len(routes) == 1 and reference[0].end.disc != routes[0].end.disc),
    }


def inspect(src: str, docs: dict[str, Line], seed: int | None) -> tuple[list[dict], list[dict]]:
    samples = defaultdict(Counter)
    changes = []
    for loc, line in docs.items():
        fresh = transfer(loc)
        if seed is not None:
            if not fresh:
                continue

            line = shuffle_line(line, loc, seed)

        for i, j, words in excerpts(line):
            full = i == 0 and j == len(line.words)
            labels = []
            if seed is None:
                labels.append("outside" if outside(loc) else "fitting")
                if folio(loc) == 54:
                    labels.append("folio54")

            if fresh:
                labels.append("transfer")
                if seed is None:
                    labels.append("odd" if folio(loc) % 2 else "even")

            if not all(parts_exist(words)):
                for label in labels:
                    for part in (
                        "all",
                        *(("lines",) if full else ()),
                        *(("pairs" if len(words) == 2 else "longer",) if seed is None else ()),
                    ):
                        for mechanism in (*POLICIES, "I592", "I594"):
                            samples[label, part, mechanism]["tested"] += 1
                continue

            reference = [p for p in read(words) if "C" not in p.gaps]
            base = [p for p in read(words, narrow=False) if "C" not in p.gaps]
            paths = {m: list(read_turn(words, m)) for m in POLICIES}

            if seed is None:
                assert set(paths["short"]) <= set(paths["whole"]) <= set(paths["free"])
                assert set(paths["fixed"]) <= set(paths["short"])
                for key, rs in paths.items():
                    assert len(rs) == len(set(rs))
                    for route in rs:
                        replay(words, route, key)

                short = paths["short"]
                if full and (reference or short or paths["whole"]):
                    changes.append(
                        {
                            "src": src,
                            "loc": loc,
                            "transfer": int(fresh),
                            "words": " ".join(words),
                            "I594": len(reference),
                            "short": len(short),
                            "whole": len(paths["whole"]),
                            "short_actions": "|".join(p.gaps for p in short),
                            "short_inputs": "|".join(p.show() for p in short),
                            "whole_actions": "|".join(p.gaps for p in paths["whole"]),
                        }
                    )

            paths.update(I592=base, I594=reference)
            for name, rs in paths.items():
                values = count(rs, reference)
                for label in labels:
                    samples[label, "all", name].update(values)
                    if full:
                        samples[label, "lines", name].update(values)

                    if seed is None:
                        samples[label, "pairs" if len(words) == 2 else "longer", name].update(values)

    report = [
        dict(src=src, order=seed if seed is not None else "recorded", scope=k, subset=t, policy=m, **c)
        for (k, t, m), c in sorted(samples.items())
    ]
    return report, changes


def parts_exist(words: Words) -> Iterator[bool]:
    for j, w in enumerate(words):
        yield bool(contacts(w, words[j + 1][0] if j + 1 < len(words) else ""))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE)
    parser.add_argument("--draws", type=int, default=9)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    stats, changes = [], []
    print("Omit besides the I594 exclusions", sorted(TRAINING))
    for src in ("zl", "it"):
        docs = paragraphs(src)
        for seed in (None, *range(1, args.draws + 1)):
            data, hits = inspect(src, docs, seed)
            stats.extend(data)
            changes.extend(hits)
            print(
                src,
                seed,
                [
                    (r["policy"], r["readable"], r["unique"])
                    for r in data
                    if r["scope"] == "transfer" and r["subset"] == "all"
                ],
                flush=True,
            )

    save(args.out / "turns.tsv", stats)
    save(args.out / "turn_lines.tsv", changes)


if __name__ == "__main__":
    main()
