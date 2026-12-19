"""
Cross the guarded I599 half turns with a reversible P3/1 spelling.

Use frozen rules and the same recorded spans and shuffles as I597.
Check actual routes with the separate I599 writer in walk.py. An
unbroken gap is supplied only for the existing f107r.19 example.

Run from data/ with PYTHONPATH=../scripts
python results/2026-12-18_pointer_q_copy/joint.py
"""

from __future__ import annotations

import csv
import argparse
import importlib.util

from copy_score import HERE
from copy_score import Line
from copy_score import save
from copy_score import outside
from copy_score import examples
from copy_score import paragraphs
from copy_score import shuffle_line

from q_copy import arm
from q_copy import emit
from motion import State
from pathlib import Path
from q_copy import Words
from q_copy import entry
from q_copy import Groups
from motion import Reading
from q_copy import options
from types import ModuleType
from collections import Counter
from functools import lru_cache
from collections import defaultdict

MARKS = {(2, 16, 12), (4, 8, 15), (4, 8, 1)}
METHODS = (("I586", False), ("I586", True), ("three", False), ("three", True))
SISTER = HERE.parent / "2026-12-18_pointer_distance"


def reference(folder: Path) -> ModuleType:
    spec = importlib.util.spec_from_file_location("i599_walk", folder / "walk.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert module.CONTACTS == MARKS
    return module


@lru_cache(maxsize=40000)
def solve(words: Words, method: str, guarded: bool, phase: int = 0) -> tuple[Reading, ...]:
    """Carry the previous slot as well as the pointer and the follower."""
    if any("q" not in w and not options(w, method) for w in words):
        return ()

    paths = []

    def visit(i: int, start: int, groups: Groups, state: State) -> None:
        if i == len(words):
            paths.append(Reading(start, groups, "A" * (i - 1), state))
            return

        next_sign = words[i + 1][0] if i + 1 < len(words) else ""
        for a, xs in options(words[i], method, next_sign):
            if i:
                turn = guarded and (state.arm, state.slot, xs[0]) in MARKS
                wanted = arm(state.arm, 2) if turn else entry(state.arm, state.disc, xs)
                if a != wanted:
                    continue

            v = (state.disc + xs[-1] - xs[0]) % 17
            visit(i + 1, start or a, groups + (xs,), State(arm(a, len(xs) - 1), xs[-1], v))

    visit(0, 0, (), State(0, 0, phase))
    return tuple(paths)


def forward(ref: ModuleType, r: Reading, method: str, guarded: bool, phase: int = 0) -> Words:
    cells = ref.write(r.start, r.groups, phase, r.gaps, ref.CONTACTS if guarded else set())
    assert tuple(cells[-1][-1][:3]) == r.end
    if method == "I586":
        return tuple("".join(c[3] for c in row) for row in cells)
    return tuple(emit(row[0][0], xs, method) for row, xs in zip(cells, r.groups, strict=True))


def count(src: str, docs: dict[str, Line], ref: ModuleType, seed: int | None) -> list[dict]:
    results = defaultdict(Counter)
    tested = Counter()
    for loc, line in docs.items():
        if not outside(loc):
            continue

        if seed is not None:
            line = shuffle_line(line, loc, seed)

        for i in range(len(line.words) - 1):
            for j in range(i + 2, len(line.words) + 1):
                ws = line.words[i:j]
                subsets = ("all", "lines") if len(ws) == len(line.words) else ("all",)
                tested.update(subsets)
                if any("q" not in w and not options(w, "q") for w in ws):
                    continue

                paths = {m: solve(ws, *m) for m in METHODS}
                if seed is None:
                    for m, rs in paths.items():
                        for r in rs:
                            assert forward(ref, r, *m) == ws

                base = paths["I586", False]
                for (m, turn), rs in paths.items():
                    other = paths["I586", turn]
                    for sub in subsets:
                        results[m, turn, sub].update(
                            admitted=int(bool(rs)),
                            unique=int(len(rs) == 1),
                            known_start_clash=int(len({r.start for r in rs}) < len(rs)),
                            gained=int(not base and bool(rs)),
                            lost=int(bool(base) and not rs),
                            q_gain=int(not other and bool(rs)),
                            q_loss=int(bool(other) and not rs),
                            old_unique_changed=int(len(rs) == len(base) == 1 and rs[0].letters != base[0].letters),
                        )

    return [
        dict(
            src=src,
            order="recorded" if seed is None else seed,
            method=m,
            turn=int(t),
            subset=sub,
            tested=tested[sub],
            **c,
        )
        for (m, t, sub), c in sorted(results.items())
    ]


def checks(docs: dict[str, Line], ref: ModuleType) -> list[dict]:
    result = []
    texts = [(r["loc"], r["text"]) for r in examples(docs)]
    texts.extend([("f51v.7", "qokcheody cho"), ("f51v.7", "qokcheody chor"), ("f89r2.6", "qokcheody cheodal")])
    for name, text in texts:
        ws = tuple(text.split())
        for method, turn in METHODS:
            paths = solve(ws, method, turn)
            for r in paths:
                assert forward(ref, r, method, turn) == ws

            if ws[0] == "qokcheody" and turn and method == "three":
                assert len(paths) == 1 and paths[0].groups[0] == (1, 6, 13, 1, 8, 16)

            result.append(
                {
                    "loc": name,
                    "words": text,
                    "method": method,
                    "turn": int(turn),
                    "n": len(paths),
                    "start": paths[0].start if len(paths) == 1 else "",
                    "slots": paths[0].show() if len(paths) == 1 else "",
                    "phase": paths[0].end.disc if len(paths) == 1 else "",
                }
            )

    extra = Reading(2, tuple(ref.DEMO), "CAAAAAA", State(2, 16, 0))
    for method in ("I586", "three"):
        words = forward(ref, extra, method, True, 7)
        assert words == docs["f107r.19"].words[-8:]
        result.append(
            {
                "loc": "f107r.19",
                "words": " ".join(words),
                "method": method,
                "turn": 1,
                "n": "given",
                "start": 2,
                "slots": extra.show(),
                "phase": extra.end.disc,
            }
        )
    return result


def compare(rows: list[dict], folder: Path) -> None:
    with (folder / "spans.tsv").open() as stream:
        old = list(csv.DictReader(stream, delimiter="\t"))
    for src in ("zl", "it"):
        sub = [r for r in rows if r["src"] == src and r["order"] == "recorded" and r["method"] == "I586" and r["turn"]]
        for typ, field, other in (
            ("all", "admitted", "read"),
            ("all", "unique", "unique"),
            ("lines", "admitted", "full"),
        ):
            got = next(r[field] for r in sub if r["subset"] == typ)
            expected = sum(int(r[other]) for r in old if r["src"] == src and r["model"] == "guarded")
            assert got == expected, (src, typ, field, got, expected)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--i599", type=Path, default=SISTER, help="I599 folder containing walk.py and spans.tsv")
    parser.add_argument("--out", type=Path, default=HERE)
    parser.add_argument("--draws", type=int, default=9)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    ref = reference(args.i599)
    data = []
    for src in ("zl", "it"):
        docs = paragraphs(src)
        if src == "zl":
            save(args.out / "joint_examples.tsv", checks(docs, ref))

        for seed in (None, *range(1, args.draws + 1)):
            rows = count(src, docs, ref, seed)
            data.extend(rows)
            print(
                src,
                seed,
                [(r["method"], r["turn"], r["admitted"], r["unique"]) for r in rows if r["subset"] == "all"],
                flush=True,
            )

    compare(data, args.i599)
    save(args.out / "joint.tsv", data)


if __name__ == "__main__":
    main()
