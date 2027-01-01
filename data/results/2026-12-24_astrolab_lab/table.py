"""
The table of operations as a small machine.

TABLE.toml holds what the hand must do on the wheel for the odd places of the manuscript to make sense: the pieces
under four pointers for seventeen inputs, the operations around them and the places that force or refute them.
This file runs the table. It writes input groups, reads words back, and shows every place of the table against
the current cells, so that a run can show which place its cell makes writable and that no other place breaks.

Run from the lab root:
    python3 table.py board
    python3 table.py read "lokar qokar okar okol ol"
    python3 table.py write "7 3 / 1 16 12" --start 3
"""

from __future__ import annotations

import re
import sys
import random
import tomllib
import argparse
import functools
import itertools
from pathlib import Path
from collections import Counter
from dataclasses import dataclass

import harness

TABLE = Path(__file__).resolve().parent / "TABLE.toml"
STATUSES = ("forced", "proposed_force", "proposed_exclude", "open", "excluded")
ACTIVE_STATUSES = ("forced", "proposed_force", "proposed_exclude", "open")
KINDS = ("operation", "signature")
POINTERS = 4
INPUTS = 17
EXECUTED = ("next-pointer", "piece-by-next-sign")
FIXING = "pointer-before-inputs"
PASSING = "pass-without-copying"
HOLDING = "hold-across-space"
SEED = 20261227
MESSAGES = 200
CHOICE = re.compile(r"\{([^}]*)\}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    board_cmd = commands.add_parser("board", help="active places and cells (pass --all to include excluded)")
    board_cmd.add_argument("--all", action="store_true", help="include excluded cells in full output")
    digest_cmd = commands.add_parser("digest", help="generate compact TABLE_DIGEST.md from TABLE.toml")
    digest_cmd.add_argument("--out", default="", help="output path (defaults to TABLE_DIGEST.md beside TABLE.toml)")
    reading = commands.add_parser("read", help="read words back into input groups")
    reading.add_argument("words")
    writing = commands.add_parser("write", help="write input groups, / between words")
    writing.add_argument("groups")
    writing.add_argument("--start", type=int, default=4)
    args = parser.parse_args()

    table = loaded_table()
    frame = Frame.from_table(table)
    if args.command == "board":
        show_board(table, frame, show_all=args.all)
    elif args.command == "digest":
        out_path = Path(args.out) if args.out else TABLE.parent / "TABLE_DIGEST.md"
        write_digest(table, out_path)
    elif args.command == "read":
        show_reading(frame, args.words.split())
    else:
        groups = [tuple(int(number) for number in group.split()) for group in args.groups.split("/")]
        print(text_of(frame.write(args.start, groups)))


def show_board(table: dict, frame: Frame, show_all: bool = False) -> None:
    operations = table["operation"]
    counts = Counter(operation["status"] for operation in operations)
    print(f"Frame: {table['frame']['name']} ({table['frame']['status']}); pieces {table['pieces']['status']}")
    print(f"Operations: {len(operations)}; " + ", ".join(f"{status} {counts[status]}" for status in STATUSES if counts[status] or status in ("forced", "open", "excluded")))
    check_both_ways(frame)

    print(f"\nPlaces: {len(table['place'])}")
    for place in table["place"]:
        show_place(place, operations, frame, show_all=show_all)

    shown_ops = operations if show_all else [op for op in operations if op["status"] != "excluded"]
    order = {status: idx for idx, status in enumerate(STATUSES)}
    shown_ops = sorted(shown_ops, key=lambda op: order[op["status"]])

    print(f"\nOperations ({'all' if show_all else 'active only'})")
    for operation in shown_ops:
        where = ", ".join(operation.get("places", [])) or operation.get("anchor", "")
        shown = operation.get("run") or operation.get("origin", "")
        runs = "runs here" if operation["id"] in EXECUTED else ""
        kind_tag = "[sig] " if operation.get("kind") == "signature" else ""
        print(f"  {operation['status']:<16} {kind_tag}{operation['id']:<28} {runs:<10} {where[:48]:<48} {shown[:50]}")
        print(f"                   when {operation['when']}: {operation['do']}")
    if not show_all and counts["excluded"]:
        print(f"\n  ... ({counts['excluded']} excluded cells hidden; pass --all to list all {len(operations)})")


def write_digest(table: dict, out_path: Path) -> None:
    """
    Write a compact markdown digest of TABLE.toml so agents can read active cells without loading 130+ KB.
    """
    operations = table["operation"]
    counts = Counter(op["status"] for op in operations)
    lines = [
        "# TABLE.toml Digest (auto-generated)",
        "",
        f"Total: **{len(operations)}** cells — "
        + ", ".join(f"{s}: **{counts[s]}**" for s in STATUSES if counts[s] or s in ("forced", "open", "excluded")),
        "",
    ]

    def _emit_section(title: str, items: list[dict]) -> None:
        if not items:
            return
        lines.append(f"## {title} ({len(items)})")
        for op in items:
            places = ", ".join(op.get("places", [])) or op.get("anchor", "")
            verified = f" *(verified by {op['verified_by']})*" if op.get("verified_by") else ""
            lines.append(f"- **`{op['id']}`** [{places}]{verified}: when *{op['when']}* -> {op['do']}")
        lines.append("")

    _emit_section("Forced", [op for op in operations if op["status"] == "forced"])
    _emit_section(
        "Proposed (waiting for peer review)",
        [op for op in operations if op["status"] in ("proposed_force", "proposed_exclude")],
    )
    _emit_section(
        "Open — Hand Operations",
        [op for op in operations if op["status"] == "open" and op.get("kind", "operation") == "operation"],
    )
    _emit_section(
        "Open — Text Signatures (candidates for CONSTRAINTS.md)",
        [op for op in operations if op["status"] == "open" and op.get("kind") == "signature"],
    )

    excluded_ids = [op["id"] for op in operations if op["status"] == "excluded"]
    if excluded_ids:
        lines.append(f"## Excluded ({len(excluded_ids)})")
        lines.append(", ".join(f"`{oid}`" for oid in excluded_ids))
        lines.append("")

    out_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {out_path} ({out_path.stat().st_size / 1024:.1f} KB)")


def check_both_ways(frame: Frame) -> None:
    """
    Whatever the frame writes it must read back. How often it reads back one message only is shown, not asserted:
    two messages with the same writing are the known weak side of this frame.
    """
    rng = random.Random(SEED)
    unique = 0
    for _ in range(MESSAGES):
        groups = [tuple(rng.randint(1, INPUTS) for _ in range(rng.randint(1, 3))) for _ in range(3)]
        start = rng.randint(1, POINTERS)
        words = text_of(frame.write(start, groups)).split()
        ways, found = frame.read(words)
        assert ways >= 1
        assert text_of(frame.write(*found)).split() == words
        if ways == 1:
            assert found == (start, groups)
            unique += 1

    print(f"Both ways: {MESSAGES} random messages written and read back; {unique} have one reading only")


def show_place(place: dict, operations: list[dict], frame: Frame, show_all: bool = False) -> None:
    best = max(readings_of(place["words"]), key=lambda words: (frame.read(words)[0] > 0, alone(frame, words)))
    ways, _ = frame.read(best)
    missing = [word for word in best if not frame.read([word])[0]]
    matching = [op for op in operations if place["locus"] in op.get("places", [])]
    if show_all:
        named = [f"{op['id']} ({op['status']})" for op in matching]
        hidden_excl = 0
    else:
        named = [f"{op['id']} ({op['status']})" for op in matching if op["status"] != "excluded"]
        hidden_excl = sum(1 for op in matching if op["status"] == "excluded")
    print(f"  {place['locus']:<9} {place['words']}")
    print(f"            odd: {place['odd']}")
    print(
        f"            the frame reads the line in {ways} ways; words it writes alone {len(best) - len(missing)} of {len(best)}",
        end="",
    )
    print(f" (not: {' '.join(missing)})" if missing else "")
    suffix = f" (+{hidden_excl} excluded)" if hidden_excl else ""
    print(f"            cells that name it: {', '.join(named) or 'none'}{suffix}")


def alone(frame: Frame, words: list[str]) -> int:
    return sum(frame.read([word])[0] > 0 for word in words)


def show_reading(frame: Frame, words: list[str]) -> None:
    ways, found = frame.read(words)
    print(f"ways {ways}")
    if found is None:
        return

    start, groups = found
    for word, row in zip(words, frame.write(start, groups)):
        pointers = " ".join(str(pointer) for pointer, _, _ in row)
        inputs = " ".join(str(number) for _, number, _ in row)
        print(
            f"  {word:<12} pointers {pointers:<10} inputs {inputs:<12} pieces {' . '.join(piece for _, _, piece in row)}"
        )

    written = " / ".join(" ".join(str(number) for number in group) for group in groups)
    print(f'python3 table.py write "{written}" --start {start}')


def text_of(trace: list[list[tuple[int, int, str]]]) -> str:
    return " ".join("".join(piece for _, _, piece in row) for row in trace)


def readings_of(words: str) -> list[list[str]]:
    """
    Every reading of a line of the clean pages: `{a|b}` is a sign he read two ways, `,` a space he is not sure of.
    """
    parts = CHOICE.split(words)
    choices = [part.split("|") if index % 2 else [part] for index, part in enumerate(parts)]
    readings = []
    for chosen in itertools.product(*choices):
        line = "".join(chosen)
        readings.append(line.replace(",", " ").split())
        if "," in line:
            readings.append(line.replace(",", "").split())

    return readings


def loaded_table() -> dict:
    table = tomllib.loads(TABLE.read_text())
    rows = [row.split() for row in table["pieces"]["rows"]]
    if len(rows) != POINTERS or any(len(row) != INPUTS for row in rows):
        raise ValueError(f"pieces: {POINTERS} rows of {INPUTS} pieces expected")

    for cell in (table["frame"], table["pieces"], *table["operation"]):
        if cell["status"] not in STATUSES:
            raise ValueError(f"{cell.get('id', 'frame or pieces')}: status must be one of {STATUSES}")

    names = [operation["id"] for operation in table["operation"]]
    if len(set(names)) != len(names):
        raise ValueError("operation ids must differ")

    clean = {line.locus: line.raw_text for page in ("f66r", "f85r1") for line in harness.load_clean(page)}
    loci = set()
    for place in table["place"]:
        if clean.get(place["locus"]) != place["words"]:
            raise ValueError(f"{place['locus']}: the clean page reads `{clean.get(place['locus'])}`")

        loci.add(place["locus"])

    for operation in table["operation"]:
        kind = operation.get("kind", "operation")
        if kind not in KINDS:
            raise ValueError(f"{operation['id']}: kind must be one of {KINDS}")

        unknown = set(operation.get("places", [])) - loci
        if unknown:
            raise ValueError(f"{operation['id']}: add the place {sorted(unknown)} to the table")

        decided = operation["status"] in ("forced", "excluded", "proposed_force", "proposed_exclude")
        if decided and not (operation.get("places") or operation.get("anchor")):
            raise ValueError(f"{operation['id']}: a {operation['status']} cell names the place that decides it")

        if decided and not (operation.get("run") or operation.get("origin")):
            raise ValueError(f"{operation['id']}: a {operation['status']} cell names the run that shows it")

    return table


@dataclass(frozen=True)
class Frame:
    """
    The part of the table this file can run: one piece per input, the pointer moved after every input, across
    a space too unless the word starts with one of the inputs that fix its pointer, and one cell whose piece is
    chosen by the first sign of the piece after it. `passes` says how many pointers in a row the hand may pass without
    copying between two pieces of a word (input 0): one passed is the opposite pointer, two the other neighbour,
    three the same pointer again. The table sets it with the operation pass-without-copying. `across` is how many
    pointers the hand moves across a space: 1 is the next pointer as after any input, 0 holds the pointer
    (the operation hold-across-space, while the table does not exclude it).
    """

    pieces: tuple[tuple[str, ...], ...]
    step: int
    fixing: frozenset[int]
    fixed: int
    choosing: tuple[int, int]
    chosen: tuple[tuple[str, str], ...]
    otherwise: str
    passes: frozenset[int] = frozenset()
    across: int = 1

    @classmethod
    def from_table(cls, table: dict) -> Frame:
        cells = {operation["id"]: operation for operation in table["operation"]}
        for name in EXECUTED:
            if name not in cells:
                raise ValueError(f"table.py runs the operation {name}, which the table no longer has")

            if cells[name]["status"] == "excluded":
                raise ValueError(f"the operation {name} is excluded: take it out of table.py first")

        choosing = cells["piece-by-next-sign"]
        fixing = cells.get(FIXING)
        passing = cells.get(PASSING)
        holding = cells.get(HOLDING)
        return cls(
            tuple(tuple(row.split()) for row in table["pieces"]["rows"]),
            cells["next-pointer"]["step"],
            frozenset(fixing["inputs"] if fixing and fixing["status"] != "excluded" else ()),
            fixing["pointer"] if fixing else 1,
            (choosing["pointer"], choosing["input"]),
            tuple(choosing["pieces"].items()),
            choosing["otherwise"],
            frozenset(passing["in_a_row"] if passing and passing["status"] != "excluded" else ()),
            0 if holding and holding["status"] != "excluded" else 1,
        )

    def after(self, pointer: int) -> int:
        return (pointer - 1 + self.step) % POINTERS + 1

    def first_pointer(self, last: int, number: int) -> int:
        if number in self.fixing:
            return self.fixed

        return (last - 1 + self.across * self.step) % POINTERS + 1

    def choice(self, following: str | None) -> str:
        return dict(self.chosen).get(following, self.otherwise)

    def write(self, start: int, groups: list[tuple[int, ...]]) -> list[list[tuple[int, int, str]]]:
        if start not in range(1, POINTERS + 1):
            raise ValueError(f"the first pointer is 1 to {POINTERS}")

        if any(not group or any(number not in range(INPUTS + 1) for number in group) for group in groups):
            raise ValueError(f"every word is a group of inputs 1 to {INPUTS}, 0 for a pointer passed")

        if any(not self.passes_allowed(group) for group in groups):
            raise ValueError(f"between two pieces a word passes {sorted(self.passes)} pointers in a row")

        cells = []
        last = start
        for index, group in enumerate(groups):
            pointer = self.first_pointer(last, group[0]) if index else start
            for number in group:
                cells.append([index, pointer, number, self.pieces[pointer - 1][number - 1] if number else ""])
                last = pointer
                pointer = self.after(pointer)

        copied = [cell for cell in cells if cell[2]]
        for cell, following in itertools.pairwise(copied):
            if tuple(cell[1:3]) == self.choosing:
                cell[3] = self.choice(following[3][0])

        trace: list[list[tuple[int, int, str]]] = [[] for _ in groups]
        for index, pointer, number, piece in cells:
            trace[index].append((pointer, number, piece))

        return trace

    def read(self, words: list[str]) -> tuple[int, tuple[int, list[tuple[int, ...]]] | None]:
        """
        The number of messages that write these words, and the first of them as (first pointer, input groups).
        """

        @functools.cache
        def visit(word: int, sign: int, last: int, passed: int = 0) -> tuple[int, tuple]:
            if word == len(words):
                return 1, ()

            ways = 0
            path = None
            if sign and passed < max(self.passes, default=0):
                pointer = self.after(last)
                ways, tail = visit(word, sign, pointer, passed + 1)
                if ways:
                    path = ((word, pointer, 0), *tail)

            if passed and passed not in self.passes:
                return ways, path

            for number in range(1, INPUTS + 1):
                if sign:
                    pointers = [self.after(last)]
                elif word:
                    pointers = [self.first_pointer(last, number)]
                else:
                    pointers = range(1, POINTERS + 1)

                for pointer in pointers:
                    for piece, onward in self.fitting(words, word, sign, pointer, number):
                        found, tail = visit(*onward, pointer)
                        if found and path is None:
                            path = ((word, pointer, number), *tail)

                        ways += found

            return ways, path

        ways, path = visit(0, 0, 0)
        if not ways:
            return 0, None

        groups: list[list[int]] = [[] for _ in words]
        for word, _, number in path:
            groups[word].append(number)

        return ways, (path[0][1], [tuple(group) for group in groups])

    def spans(self, word: str) -> frozenset[tuple[int, int]]:
        """
        Every (first pointer, last pointer) the word can be written with on its own, without passes.
        """

        @functools.cache
        def ends(sign: int, pointer: int) -> frozenset[int]:
            found: set[int] = set()
            for number in range(1, INPUTS + 1):
                for _, onward in self.fitting([word], 0, sign, pointer, number):
                    found |= {pointer} if onward[0] else ends(onward[1], self.after(pointer))

            return frozenset(found)

        return frozenset((start, end) for start in range(1, POINTERS + 1) for end in ends(0, start))

    def passes_allowed(self, group: tuple[int, ...]) -> bool:
        runs = [len(list(run)) for number, run in itertools.groupby(group) if number == 0]
        return group[0] != 0 and group[-1] != 0 and all(run in self.passes for run in runs)

    def fitting(
        self, words: list[str], word: int, sign: int, pointer: int, number: int
    ) -> list[tuple[str, tuple[int, int]]]:
        """
        The pieces this cell may have written at this spot, each with the spot the reading goes on from.
        """
        choosing = (pointer, number) == self.choosing
        candidates = (
            {*dict(self.chosen).values(), self.otherwise} if choosing else {self.pieces[pointer - 1][number - 1]}
        )
        found = []
        for piece in sorted(candidates):
            if not words[word].startswith(piece, sign):
                continue

            onward = (word, sign + len(piece))
            if onward[1] == len(words[word]):
                onward = (word + 1, 0)

            following = words[onward[0]][onward[1]] if onward[0] < len(words) else None
            if choosing and piece != self.choice(following):
                continue

            found.append((piece, onward))

        return found


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"table: {error}", file=sys.stderr)
        sys.exit(1)
