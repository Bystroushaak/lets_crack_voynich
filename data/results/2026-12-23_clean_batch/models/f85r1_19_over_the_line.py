"""
Ninth model, for f85r1.18 and f85r1.19: the state behind `q` goes on over the end of the line.

The rule is that of the fifth model: after a word in `y` the next word in `o` with a tall sign gets a `q`, after any
other ending it does not. The fifth model fails as a strict rule, so here the places where the scribe does the opposite
belong to the message as exceptions, and every text can be written and read back. What is compared is the number of
exceptions in two modes: `carried`, where a paragraph is one stream of words, and `reset`, where the hand starts every
line at `q`.
"""

import sys
from pathlib import Path
from dataclasses import dataclass

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import wheel
import writing
import f66r_51_q_home as q_home

ANCHOR = ("f85r1.17", "f85r1.18", "f85r1.19")
MODES = ("carried", "reset")

Lines = list[list[str]]
Place = tuple[int, int]


@dataclass(frozen=True)
class Message:
    """`exceptions` are the places (line, word) where `q` is written against the rule or left out against it."""

    stems: tuple[tuple[str, ...], ...]
    exceptions: frozenset[Place]


def main() -> None:
    page = wheel.load_lines("f85r1")
    lines = [writing.split_words(page[locus]) for locus in ANCHOR]
    for mode in MODES:
        message = read(lines, mode)
        assert write(message, mode) == lines
        print(f"{mode}: {len(message.exceptions)} exceptions")
        for number, (locus, words) in enumerate(zip(ANCHOR, lines, strict=True)):
            marked = [f"><{word}" if (number, place) in message.exceptions else word for place, word in enumerate(words)]
            print(f"  {locus}  {' '.join(marked)}")


def write(message: Message, mode: str) -> Lines:
    lines = []
    at_q = True
    for number, stems in enumerate(message.stems):
        if mode == "reset":
            at_q = True
        words = []
        for place, stem in enumerate(stems):
            with_q = at_q != ((number, place) in message.exceptions)
            word = f"q{stem}" if with_q and q_home.DECIDED.match(stem) else stem
            words.append(word)
            at_q = q_home.is_lifted_after(word)
        lines.append(words)

    return lines


def read(lines: Lines, mode: str) -> Message:
    stems, exceptions = [], set()
    at_q = True
    for number, words in enumerate(lines):
        if mode == "reset":
            at_q = True
        stems.append(tuple(q_home.DECIDED.sub("", word, count=1) for word in words))
        for place, word in enumerate(words):
            if q_home.DECIDED.match(word) and word.startswith("q") != at_q:
                exceptions.add((number, place))
            at_q = q_home.is_lifted_after(word)

    return Message(tuple(stems), frozenset(exceptions))


if __name__ == "__main__":
    main()
