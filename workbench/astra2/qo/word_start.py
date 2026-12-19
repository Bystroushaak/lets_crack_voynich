"""
An input-driven word start on the frozen I585 table from 1fe5f792.
Spaces are instructions. The Latin labels are illustrative and can be changed.
Only the standard library is needed. No reset list is supplied or inferred.
"""

import argparse
from dataclasses import dataclass

ROW = "daiin sheeal qokeedy qokeedy qokeedy qotey qokeey qokeey otedy qotaiin"
ALPHABET = "abcdefghilmnorstu"
TABLE = tuple(
    tuple(s.split())
    for s in (
        "am ara dar ee ok r v dy k dal iin op aro ch y ot l",
        "q m ar yd ok rok v od k da ai rop ya p ot al dk",
        "ra da e oke rok y rod kar al i pa rop ar pch ot kal dk",
        "e ok rok v od kar da n pa rop a ch pch ot kal dk sh",
    )
)
ALL = tuple(tuple(p for _ in range(17)) for p in range(1, 5))
AFTER = tuple({15: 3, 17: 4}.get(i, 2) for i in range(1, 18))
ENDS = (2,) + (3,) * 15 + (4,)
EACH = tuple({7: 4, 10: 3, 15: 3, 17: 4}.get(i, 2) for i in range(1, 18))


def prefix(marks):
    return len(marks) == len(set(marks)) and all(a == b or not a.startswith(b) for a in marks for b in marks)


def opening(pointers):
    return tuple(TABLE[p - 1][x] for x, p in enumerate(pointers))


def letter_index(labels):
    if len(labels) != 17 or len(set(labels)) != 17 or any(c.isspace() for c in labels):
        raise ValueError("Choose seventeen different input labels without spaces.")
    return {c: i for i, c in enumerate(labels)}


@dataclass(frozen=True)
class Card:
    first: tuple = ALL[3]
    other: tuple = AFTER

    def __post_init__(self):
        for choices in (self.first, self.other):
            if len(choices) != 17 or not all(1 <= n <= 4 for n in choices) or not prefix(opening(choices)):
                raise ValueError("The opening contacts are ambiguous or incomplete.")

    def events(self, word, first, read=False, labels=ALPHABET):
        columns = letter_index(labels)
        choices = self.first if first else self.other
        marks = opening(choices)
        pos = 0
        while pos < len(word):
            if read:
                k = next((x for x, w in enumerate(marks) if word.startswith(w, pos)), None)
                if k is None:
                    raise ValueError(f"No contact for {word[pos:]} at position {pos+1} in {word}.")
            else:
                k = columns.get(word[pos])
                if k is None:
                    raise ValueError(f"Unknown input label {word[pos]}.")
            pointer = choices[k]
            mark = marks[k]
            yield labels[k], pointer, k + 1, mark
            choices = ALL[pointer % 4]
            marks = TABLE[pointer % 4]
            pos += len(mark) if read else 1

    def apply(self, text, read=False, labels=ALPHABET):
        out = []
        for i, word in enumerate(text.split()):
            out.append("".join(c if read else mark for c, _, _, mark in self.events(word, i == 0, read, labels)))
        return " ".join(out)


assert all(prefix(row) for row in TABLE)
LINE = Card()
MARGINS = Card(ALL[3], ENDS)
WORDS = Card(EACH, EACH)


def run(args):
    chosen = WORDS if args.each else MARGINS if args.edges else LINE
    read = args.write is None
    text = args.read if read else args.write
    labels = args.alphabet
    result = chosen.apply(text, read, labels)
    assert chosen.apply(result, not read, labels) == " ".join(text.split())
    if args.trace:
        print("word  pointers    input slots       strokes")
        for i, w in enumerate(text.split()):
            events = list(chosen.events(w, i == 0, read, labels))
            arms = " ".join(str(a) for _, a, _, _ in events)
            slots = " ".join(str(s) for _, _, s, _ in events)
            copies = " ".join(m for *_, m in events)
            print(f"{i+1:>3}   {arms:<12}{slots:<18}{copies}")
    print(result)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    policies = parser.add_mutually_exclusive_group()
    policies.add_argument(
        "--edges", action="store_true", help="Use pointer 3 with the two end slots at 2 and 4 after the first word."
    )
    policies.add_argument("--each", action="store_true", help="Use one identical start rule on every word.")
    parser.add_argument("--alphabet", default=ALPHABET)
    parser.add_argument("--trace", action="store_true")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--read", default=ROW)
    group.add_argument("--write")
    try:
        run(parser.parse_args())
    except ValueError as exc:
        parser.error(str(exc))
