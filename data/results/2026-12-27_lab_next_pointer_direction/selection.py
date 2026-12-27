"""
The null of the choice behind the cell next-pointer: would any order of the same words on the ring give a mark
and a direction that write the clean pages as well?

The table of operations is the drawn wheel at the mark 17.5 degrees, chosen from 5,574 settings in two directions
(I585, I586). The settings and the place of every contact on the ring are taken from the code of those runs, read
only. A piece is the shortest run of one to three signs from its contact that no other contact of the pointer
starts with, so nothing is fitted to the text.

Count: words of a clean page written alone, each sign from a piece, the hand moving one pointer on after every
piece in the direction of the setting. Null: the 51 words of the ring dealt in another order onto the same places,
the best of all settings and both directions taken for every dealt ring, on the page itself and across pages.

Run from the repository root:
    python3 -B data/results/2026-12-27_lab_next_pointer_direction/selection.py --rings 25
"""

from __future__ import annotations

import sys
import random
import argparse
import statistics
from pathlib import Path
from collections import Counter
from dataclasses import replace

import numpy as np

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
RESULTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB))
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
sys.path.insert(0, str(RESULTS / "2026-12-17_pointer_reset"))
sys.path.insert(0, str(RESULTS / "2026-12-17_pointer_cost"))
sys.path.insert(0, str(RESULTS / "2026-12-17_pointer_gap"))
sys.path.insert(0, str(RESULTS / "2026-12-17_pointer_turn"))

import cost
import gaps
import turn
import probes
import harness
import table as machine

SEED = 20261227
PAGES = ("f66r", "f85r1")
POINTERS = 4
LONGEST = 3
CHOSEN = ("pair", "follow", 2, 175)
DIRECTIONS = (-1, 1)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--rings", type=int, default=25)
    parser.add_argument("--plant", action="store_true")
    parser.add_argument("--deal", type=int, default=0, help="number of the batch of dealt rings")
    parser.add_argument("--foreign", action="store_true", help="fill the ring with words of Currier B prose")
    args = parser.parse_args()
    settings = sorted({key[:3] + key[4:] for key in cost.geometries()})
    starts = np.array([[contact_places(key, pointer) for pointer in range(POINTERS)] for key in settings])
    used = np.unique(starts[settings.index(CHOSEN)])
    print(f"{len(settings)} settings in two directions; the ring holds {turn.N} signs in {len(gaps.R.signs)} words")
    print(
        f"the chosen setting {CHOSEN} reads {len(used)} places, all between {used.min()} and {used.max()}: "
        f"{''.join(turn.SIGNS[place] for place in range(used.min(), used.max() + LONGEST))}"
    )
    words = {page: Counter(clean_words(page)) for page in PAGES}
    if args.plant:
        words = planted_pages(words[PAGES[0]], starts, settings)

    drawn = counts_of(turn.SIGNS, starts, words)
    if not args.plant:
        check_against_table(drawn, settings, words)

    for page in words:
        show_drawn(page, drawn[page], settings, sum(words[page].values()))

    show_dealt(args.rings, args.deal, starts, words, drawn, settings, prose_by_length() if args.foreign else None)


def contact_places(key: tuple, pointer: int) -> np.ndarray:
    rule, schedule, offset, tenths = key
    return gaps.raw_cells(gaps.details(tenths, schedule, offset, pointer), rule)[0]


def clean_words(page: str) -> list[tuple[str, ...]]:
    found = []
    for line in harness.load_clean(page):
        for word in machine.readings_of(line.raw_text)[0]:
            signs = tuple(turn.SPLIT.findall(word))
            if "".join(signs) != word:
                raise ValueError(f"{page}: the word {word} does not split into signs of the ring")

            found.append(signs)

    return found


def planted_pages(page: Counter, starts: np.ndarray, settings: list[tuple]) -> dict[str, Counter]:
    """
    Two pages of the size of the clean one: every word written by the machine of the chosen setting against the
    clock from two to four random inputs, and half of the words so, the other half words of the clean page that
    the machine does not write.
    """
    rng = random.Random(SEED)
    rows = cost.menu((*CHOSEN[:3], -1, CHOSEN[3]), "short")
    size = sum(page.values())

    def machine_word() -> tuple[str, ...]:
        pointer = rng.randrange(POINTERS)
        signs: list[str] = []
        for turn_number in range(rng.randint(2, 4)):
            row = [piece for piece in rows[(pointer - turn_number) % POINTERS] if "v" not in piece]
            signs.extend(rng.choice(row))

        return tuple(signs)

    held, _ = pieces_held(turn.SIGNS, starts)
    chosen = settings.index(CHOSEN)
    missed = [
        word for word, count in page.items() for _ in range(count) if not written(word, held, -1, len(settings))[chosen]
    ]
    whole = Counter(machine_word() for _ in range(size))
    half = Counter(machine_word() for _ in range(size // 2)) + Counter(rng.sample(missed, size - size // 2))
    return {"plant, every word by the machine": whole, "plant, half of the words by the machine": half}


def counts_of(ring: tuple[str, ...], starts: np.ndarray, words: dict[str, Counter]) -> dict[str, np.ndarray]:
    """
    For every page an array (direction, setting) of the words written alone; -1 where a pointer has two contacts
    that no run of three signs tells apart.
    """
    held, valid = pieces_held(ring, starts)
    found = {}
    for page, counted in words.items():
        totals = np.zeros((len(DIRECTIONS), starts.shape[0]), dtype=int)
        for word, count in counted.items():
            for row, direction in enumerate(DIRECTIONS):
                totals[row] += count * written(word, held, direction, starts.shape[0])

        totals[:, ~valid] = -1
        found[page] = totals

    return found


def pieces_held(ring: tuple[str, ...], starts: np.ndarray) -> tuple[dict[tuple[str, ...], np.ndarray], np.ndarray]:
    size = len(ring)
    held: dict[tuple[str, ...], np.ndarray] = {}
    valid = np.ones(starts.shape[0], dtype=bool)
    for number, setting in enumerate(starts):
        for pointer, places in enumerate(setting):
            runs = [tuple(ring[(place + ahead) % size] for ahead in range(LONGEST)) for place in places]
            seen = Counter(run[:length] for run in runs for length in range(1, LONGEST + 1))
            for run in runs:
                piece = next((run[:length] for length in range(1, LONGEST + 1) if seen[run[:length]] == 1), None)
                if piece is None:
                    valid[number] = False
                    continue

                if piece not in held:
                    held[piece] = np.zeros((POINTERS, starts.shape[0]), dtype=bool)

                held[piece][pointer, number] = True

    return held, valid


def written(word: tuple[str, ...], held: dict[tuple[str, ...], np.ndarray], direction: int, size: int) -> np.ndarray:
    reached = [np.zeros((POINTERS, size), dtype=bool) for _ in range(len(word) + 1)]
    reached[0][:] = True
    for sign in range(len(word)):
        for length in range(1, min(LONGEST, len(word) - sign) + 1):
            holders = held.get(word[sign : sign + length])
            if holders is not None:
                reached[sign + length] |= np.roll(reached[sign] & holders, direction, axis=0)

    return reached[-1].any(axis=0)


def check_against_table(drawn: dict[str, np.ndarray], settings: list[tuple], words: dict[str, Counter]) -> None:
    frame = machine.Frame.from_table(machine.loaded_table())
    pieces = tuple(tuple("".join(piece) for piece in row) for row in cost.menu((*CHOSEN[:3], -1, CHOSEN[3]), "short"))
    short = replace(frame, pieces=pieces, choosing=(0, 0), step=-1)
    for page, counted in words.items():
        by_table = sum(count for word, count in counted.items() if short.spans("".join(word)))
        here = drawn[page][DIRECTIONS.index(-1), settings.index(CHOSEN)]
        assert by_table == here, (page, by_table, here)

    print("check: the count agrees with the reader of table.py on both pages for the chosen setting")


def show_drawn(page: str, counts: np.ndarray, settings: list[tuple], size: int) -> None:
    chosen = settings.index(CHOSEN)
    against, with_clock = counts[DIRECTIONS.index(-1), chosen], counts[DIRECTIONS.index(1), chosen]
    flat = np.sort(counts.ravel())[::-1]
    rank = int((counts > against).sum()) + 1
    best = np.unravel_index(counts.argmax(), counts.shape)
    print(
        f"\n{page}, {size} words, the drawn ring: chosen setting against the clock {against}, with the clock "
        f"{with_clock}; rank {rank} of {counts.size}; best five {flat[:5].tolist()}, median {int(np.median(flat))}; "
        f"the best is {settings[best[1]]} direction {DIRECTIONS[best[0]]}"
    )


def prose_by_length() -> dict[int, list[tuple[str, ...]]]:
    """
    Words of Currier B prose in ZL outside the two clean pages, by their number of signs.
    """
    found: dict[int, list[tuple[str, ...]]] = {}
    for folio, paragraphs in probes._as_folio_dict(harness.load_b("zl")).items():
        if folio in PAGES:
            continue

        for paragraph in paragraphs:
            for line in paragraph:
                for word in line:
                    signs = tuple(turn.SPLIT.findall(word))
                    if word.isalpha() and "".join(signs) == word:
                        found.setdefault(len(signs), []).append(signs)

    return found


def largest_loss(counts: np.ndarray) -> tuple[int, int]:
    """
    The most words any usable setting loses when its direction is turned, and the number of that setting.
    """
    losses = np.where(counts[0] >= 0, np.abs(counts[0] - counts[1]), -1)
    return int(losses.max()), int(losses.argmax())


def show_dealt(
    rings: int,
    batch: int,
    starts: np.ndarray,
    words: dict[str, Counter],
    drawn: dict[str, np.ndarray],
    settings: list[tuple],
    foreign: dict[int, list[tuple[str, ...]]] | None,
) -> None:
    rng = random.Random(SEED + batch)
    chosen = settings.index(CHOSEN)
    first, second = words
    best: dict[str, list[int]] = {page: [] for page in words}
    carried: dict[str, list[int]] = {page: [] for page in words}
    mirrored: dict[str, list[int]] = {page: [] for page in words}
    turned: dict[str, list[int]] = {page: [] for page in words}
    usable = []
    for _ in range(rings):
        dealt = rng.sample(list(gaps.R.signs), len(gaps.R.signs))
        if foreign is not None:
            dealt = [rng.choice(foreign[len(word)]) for word in gaps.R.signs]

        ring = tuple(sign for word in dealt for sign in word)
        counts = counts_of(ring, starts, words)
        usable.append(int((counts[first][0] >= 0).sum()))
        for page, other in ((first, second), (second, first)):
            best[page].append(int(counts[page].max()))
            own = np.unravel_index(counts[page].argmax(), counts[page].shape)
            mirrored[page].append(int(counts[page][1 - own[0], own[1]]))
            turned[page].append(largest_loss(counts[page])[0])
            winner = np.unravel_index(counts[other].argmax(), counts[other].shape)
            carried[page].append(int(counts[page][winner]))

    print(
        f"\nNull, batch {batch}: {rings} rings with "
        f"{'words of Currier B prose of the same lengths' if foreign else 'the words dealt in another order'}"
        f"; usable settings per ring "
        f"{min(usable)} to {max(usable)} of {len(settings)}"
    )
    for page, other in ((first, second), (second, first)):
        seen = int(drawn[page][DIRECTIONS.index(-1), chosen])
        own = int(drawn[page].max())
        winner = np.unravel_index(drawn[other].argmax(), drawn[other].shape)
        across = int(drawn[page][winner])
        print(f"  {page}: the chosen setting of the drawn ring writes {seen}; the best setting of the drawn ring {own}")
        print(
            f"    best setting of a dealt ring on the page itself: {statistics.mean(best[page]):.1f} +- "
            f"{statistics.pstdev(best[page]):.1f}, from {min(best[page])} to {max(best[page])}; "
            f"at least {seen} in {sum(count >= seen for count in best[page])}, at least {own} in "
            f"{sum(count >= own for count in best[page])}"
        )
        other_way = int(drawn[page][DIRECTIONS.index(1), chosen])
        gaps_dealt = [top - mirror for top, mirror in zip(best[page], mirrored[page])]
        print(
            f"    the same setting in the other direction: drawn ring {other_way}, {seen - other_way} fewer; "
            f"best settings of dealt rings {statistics.mean(mirrored[page]):.1f}, "
            f"{statistics.mean(gaps_dealt):.1f} +- {statistics.pstdev(gaps_dealt):.1f} fewer; "
            f"as large a loss in {sum(gap >= seen - other_way for gap in gaps_dealt)}"
        )
        loss, where = largest_loss(drawn[page])
        print(
            f"    largest loss by turning the direction among all settings: drawn ring {loss} at {settings[where]}; "
            f"dealt rings {statistics.mean(turned[page]):.1f} +- {statistics.pstdev(turned[page]):.1f}, from "
            f"{min(turned[page])} to {max(turned[page])}; at least {loss} in {sum(top >= loss for top in turned[page])}"
        )
        print(
            f"    setting picked on {other}, counted here: drawn ring {across}; dealt rings "
            f"{statistics.mean(carried[page]):.1f} +- {statistics.pstdev(carried[page]):.1f}, from "
            f"{min(carried[page])} to {max(carried[page])}; at least {across} in "
            f"{sum(count >= across for count in carried[page])}, at least {seen} in "
            f"{sum(count >= seen for count in carried[page])}"
        )


if __name__ == "__main__":
    main()
