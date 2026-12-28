"""
Have the words of the wheel of f57v the shape of a word inside a line, of the first word of a piece of writing,
or of the last?

Question   In the paragraphs the first word of a piece of writing (a line, or the part of a line behind a
           drawing) and the last one are written otherwise than the words between them (docs/FACTS.md A21,
           A28, A35), and RemoteFox holds that the last glyph of the word before is the key of a word. The
           words of the wheel stand between marks and alone. Which of the three shapes have they? And
           where do the labels, the circles and the rays of the book fall, which also stand apart?
Classes    The rows of the paragraphs by their place in a piece of writing of two words and more: first,
           last, inside (the rest); learned in hand 1 (which wrote the wheel) and in hands 2 and 3
           together. A piece is as many consecutive rows of one place as the part of the wheel has
           written words (the first words of consecutive pieces of writing, and so on).
Measure    The four readers of wheel_kind.py between the three places.
Known      Pieces of the three places, read with their pages left out: how often the place is told right
answer     in the hands it is learned in, and in the other hands.
Null       (1) Pieces mixed of the three places with the same chance: where a reader puts them and with
           what lead. (2) Pieces of the three places with the glyphs shuffled inside every word: the place
           told of what is no word (the last word of a line is the place richest in words written once, so
           a reader could put there anything unusual).
Reference  Pieces of the labels (L1, L4), the circles (C4) and the rays (R4): the place they are told.
           And the other way round: what the seven classes of c_kind.py tell the pieces of a place as
           (their pages left out), to see whether "label" there is the shape of a word at the edge.
Wheel      The place told, the lead, the share of mixed pieces that reach it; for the told place against
           each other place, the share of the true pieces of the other place this far towards the told one
           or farther (under LOW: shut out) and of the true pieces of the told place this near or nearer.
Merged     Nothing in the units (wheel_kind.py). In the forms with the layer letters the glyph in front of
           the first word of a line is already taken off where the rule of the corpus fires.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/f_position.py > <this folder>/f_position_run.txt
"""

from __future__ import annotations

import numpy as np
import wheel_kind as wk
from collections import Counter

SEED = 9102030
PIECES = 200
SHUFFLED = 30
LOW = 0.025
PLACES = ("inside", "first", "last")
HANDS = {"hand 1": "1", "hands 2 and 3": "23"}
REFERENCE = ("L1", "L4", "C4", "R4")


def main() -> None:
    rng = np.random.default_rng(SEED)
    runs = wk.wheel_runs()
    sizes = {part: sum(map(len, runs[part])) for part in wk.PARTS}
    summary = []
    for form in wk.FORMS:
        shelf = wk.Shelf(form)
        for hands in HANDS.values():
            for place in PLACES:
                shelf.add(f"{place} {hands}", rows_at(shelf.book, hands, place))
        print(f"\n\n=== form {form} ===")
        print("rows of a place: " + ", ".join(f"{place} {hands} {len(shelf.streams[f'{place} {hands}'].rows)}" for hands in HANDS.values() for place in PLACES))
        for part, size in sizes.items():
            print(f"\n--- size {size} written words (the {part}), form {form} ---")
            units = wk.in_form(runs[part], form)
            for label, hands in HANDS.items():
                summary.append(f"{form:<9}{part:<7} learned in {label:<14}: " + told(shelf, label, hands, size, units, [len(run) for run in runs[part]], part, rng))

    print("\n\n=== summary: the place every reader tells of the wheel, and the places not shut out ===")
    print("\n".join(summary))


def rows_at(found: wk.Book, hands: str, place: str) -> np.ndarray:
    """
    The rows of the paragraphs of the hands at a place of a piece of writing of two words and more.
    """
    out = []
    for at, row in enumerate(found.rows):
        if row.kind != "P" or row.hand not in hands or row.part_length < 2:
            continue

        mine = "first" if row.part_place == 1 else "last" if row.part_place == row.part_length else "inside"
        if mine == place:
            out.append(at)
    return np.array(out)


def told(shelf: wk.Shelf, label: str, hands: str, size: int, units: list[wk.Word], shape: list[int], part: str, rng: np.random.Generator) -> str:
    sides = {place: (f"{place} {hands}",) for place in PLACES}
    own = {place: pieces_of(shelf, f"{place} {hands}", size, sides, rng) for place in PLACES}
    print(f"  learned in {label}")
    for other_label, other in HANDS.items():
        found = own if other == hands else {place: pieces_of(shelf, f"{place} {other}", size, sides, rng) for place in PLACES}
        print(f"    known answer, the place told right on the pieces of {other_label}: " + "; ".join(f"{reader} " + " / ".join(f"{share(found[place], lambda piece: piece.told(reader) == place):.0%}" for place in PLACES) for reader in wk.READERS) + f"   ({' / '.join(PLACES)})")

    for place in PLACES:
        seen = Counter(piece.told("all") for piece in pieces_of(shelf, f"{place} {hands}", size, wk.SEVEN, rng))
        print(f"    reference, the seven classes (reader all) tell the pieces of {place} of {label} as: " + " ".join(f"{name} {count / sum(seen.values()):.0%}" for name, count in seen.most_common()))

    mixed = mixed_pieces(shelf, sides, size, rng)
    for name in REFERENCE:
        seen = {reader: Counter(piece.told(reader) for piece in pieces_of(shelf, name, size, sides, rng)) for reader in ("all", "shape")}
        print(f"    reference, pieces of {name} told: " + "; ".join(f"{reader} " + " ".join(f"{place} {count / sum(found.values()):.0%}" for place, count in found.most_common()) for reader, found in seen.items()))

    shuffled = shuffled_pieces(shelf, sides, size, shape, rng)
    print("    null, pieces with the glyphs shuffled inside the words told: " + "; ".join(f"{reader} " + " ".join(f"{place} {count / len(shuffled):.0%}" for place, count in Counter(piece.told(reader) for piece in shuffled).most_common()) for reader in wk.READERS))
    wheel = shelf.units_read(part, units, sides)
    line = []
    for reader in wk.READERS:
        place, lead = wheel.told(reader), wheel.lead(reader)
        seen = Counter(piece.told(reader) for piece in mixed)
        reach = np.mean([piece.lead(reader) >= lead for piece in mixed])
        kept = [place]
        pairs = []
        for other in (other for other in PLACES if other != place):
            ahead = wheel.ahead(reader, place, other)
            as_far = share(own[other], lambda piece: piece.ahead(reader, place, other) >= ahead)
            as_near = share(own[place], lambda piece: piece.ahead(reader, place, other) <= ahead)
            kept += [other] if as_far >= LOW else []
            pairs.append(f"ahead of {other} by {ahead:.3f} (true {other} this far {as_far:.1%}, true {place} this near {as_near:.1%})")
        print(f"    THE {part.upper()}, reader {reader:<11}: {place}, lead {lead:.3f} bits a unit, mixed pieces reach it in {reach:.0%} (mixed told " + " ".join(f"{name} {count / len(mixed):.0%}" for name, count in seen.most_common()) + "); " + "; ".join(pairs))
        line.append(f"{reader} {place} (not shut out: {' '.join(kept)})")
    return ";  ".join(line)


def pieces_of(shelf: wk.Shelf, name: str, size: int, sides: dict[str, tuple[str, ...]], rng: np.random.Generator) -> list[wk.Reading]:
    return [shelf.rows_read(name, int(start), size, sides) for start in shelf.streams[name].starts(size, PIECES, rng)]


def share(pieces: list[wk.Reading], holds) -> float:
    return float(np.mean([holds(piece) for piece in pieces])) if pieces else float("nan")


def mixed_pieces(shelf: wk.Shelf, sides: dict[str, tuple[str, ...]], size: int, rng: np.random.Generator) -> list[wk.Reading]:
    out = []
    for _ in range(PIECES):
        drawn = Counter(rng.choice(list(sides), size).tolist())
        rows = {sides[place][0]: rng.choice(shelf.streams[sides[place][0]].rows, count, replace=False) for place, count in drawn.items()}
        out.append(shelf.scattered_read("mixed", rows, sides))
    return out


def shuffled_pieces(shelf: wk.Shelf, sides: dict[str, tuple[str, ...]], size: int, shape: list[int], rng: np.random.Generator) -> list[wk.Reading]:
    out = []
    for name in (classes[0] for classes in sides.values()):
        stream = shelf.streams[name]
        for start in stream.starts(size, SHUFFLED, rng):
            rows = [shelf.book.rows[at] for at in stream.rows[start : start + size]]
            words = [wk.shuffled(wk.glyphs(row.written), rng) for row in rows if "?" not in row.written]
            out.append(shelf.units_read(name, wk.in_form(wk.as_runs(words, shape), shelf.form), sides, int(shelf.book.page_of[stream.rows[start]])))
    return out


if __name__ == "__main__":
    main()
