"""
Four ways to write with the four beaks of ring 2, compared on the same lines with the same controls.

whole word      one setting writes the beginning, the middle and the end of a word (model 6, with the drawn beaks)
marks outside   the same, but a first `q` and a last `dy` are marks that no beak writes
across space    one setting writes the end of a word and the beginning and middle of the next
three letters   the disc is set again before every piece, and each beak sees only its own quarter of a ring

The beaks stand at their drawn angles; the disc and the rings turn by steps of one place of the row (360 / 68 degrees).
"""

import sys
import random
import argparse
import numpy as np
from pathlib import Path
from itertools import product
from itertools import pairwise
from dataclasses import dataclass
from concurrent.futures import ProcessPoolExecutor

sys.path[:0] = [str(Path(__file__).resolve().parents[1]), str(Path(__file__).resolve().parent)]

import wheel
import writing
import f66r_51_four_beaks as four_beaks

PLACES = four_beaks.PLACES
QUARTER = four_beaks.ROW
STEP = 360 / PLACES
RINGS = four_beaks.RINGS
ONE_SETTING = ("whole word", "marks outside", "across space")
ROLES = {"whole word": (0, 1, 2), "marks outside": (0, 1, 2), "across space": (2, 0, 1)}
SHOWN = ("f66r.51", "f66r.54")

Unit = tuple[str | None, str | None, str | None]
Items = dict[int, list[four_beaks.Parts]]


@dataclass(frozen=True)
class Setting:
    """`turns` are the turns of the three rings; `first_beak` writes the first piece, `direction` leads to the next."""

    rings: tuple[int, int, int]
    turns: tuple[int, int, int]
    first_beak: int
    direction: int


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--deals", type=int, default=40)
    args = parser.parse_args()

    lines = four_beaks.load_lines()
    seeds = range(args.deals)
    with ProcessPoolExecutor() as pool:
        real = pool.submit(score_wheel, lines, None)
        dealt = [pool.submit(score_wheel, lines, seed) for seed in seeds]
        mixed = [pool.submit(score_wheel, four_beaks.mix_words(lines, random.Random(seed)), None) for seed in seeds]
        real, dealt, mixed = real.result(), [job.result() for job in dealt], [job.result() for job in mixed]

    print("share of the pieces of text written with the best setting (of the line; for three letters: of the page)")
    for name in real:
        controls = [describe(real[name], [score[name] for score in dealt], "items dealt")]
        if name in ONE_SETTING:
            controls.append(describe(real[name], [score[name] for score in mixed], "words mixed between lines"))
        print(f"  {name:14} {real[name]:.3f}; {'; '.join(controls)}")
    items = load_items(None)
    for name, locus in product(ONE_SETTING, SHOWN):
        show_line(name, locus, lines[locus], items)


def describe(real: float, control: list[float], name: str) -> str:
    return f"{name} {sum(control) / len(control):.3f} ({sum(n >= real for n in control)} of {len(control)} reach it)"


def load_items(seed: int | None) -> Items:
    """Cut the items of every ring; with a seed they are dealt among places of items with as many signs."""
    rng = random.Random(seed)
    items = {}
    for ring in RINGS:
        texts = {item.place: [] for item in wheel.load_items(ring)}
        for sign in wheel.load_signs(ring):
            texts[sign.item].append(sign.text)
        items[ring] = [four_beaks.cut_item(text) for text in texts.values()]
        if seed is not None:
            items[ring] = four_beaks.deal_same_lengths(items[ring], [len(text) for text in texts.values()], rng)

    return items


def load_beaks() -> list[float]:
    return [(sign.start + sign.end) / 2 for sign in wheel.load_signs(2) if sign.text == "v" and sign.item % 17 == 4]


def find_items_under_beaks() -> dict[tuple[int, int], np.ndarray]:
    """Say for every ring, beak and turn which item the beak points at."""
    under = {}
    for ring, (beak, angle) in product(RINGS, enumerate(load_beaks())):
        items = wheel.load_items(ring)
        angles = [(angle + turn * STEP) % 360 for turn in range(PLACES)]
        under[ring, beak] = np.array(
            [min(range(len(items)), key=lambda index: four_beaks.measure_gap(items[index], here)) for here in angles]
        )

    return under


UNDER = find_items_under_beaks()


def find_beak(setting: Setting, order: int) -> int:
    return (setting.first_beak + setting.direction * order) % 4


def write_unit(disc: int, setting: Setting, roles: tuple[int, int, int], items: Items) -> Unit:
    """Write three pieces with one setting of the disc."""
    return tuple(
        items[ring][UNDER[ring, find_beak(setting, order)][(disc + turn) % PLACES]][role]
        for order, (role, ring, turn) in enumerate(zip(roles, setting.rings, setting.turns, strict=True))
    )


def read_unit(unit: Unit, setting: Setting, roles: tuple[int, int, int], items: Items) -> int:
    """
    Read the setting of the disc back.

    Raises:
        ValueError: When no setting writes the unit, or several do.
    """
    possible = [disc for disc in range(PLACES) if write_unit(disc, setting, roles, items) == unit]
    if len(possible) != 1:
        raise ValueError(f"{unit} is written by {len(possible)} settings")

    return possible[0]


def make_units(words: list[str], name: str) -> list[Unit]:
    """Cut a line into what one setting writes; a repeated unit is kept once, None is a piece no beak writes."""
    cut = [four_beaks.cut_item(writing.split_signs(word)) for word in words]
    if name == "across space":
        units = [(left[2], right[0], right[1]) for left, right in pairwise(cut)]
    elif name == "marks outside":
        units = [(begin.removeprefix("q"), middle, None if end == "dy" else end) for begin, middle, end in cut]
    else:
        units = cut

    return list(dict.fromkeys(units))


def strip_q(items: Items) -> Items:
    return {ring: [(begin.removeprefix("q"), middle, end) for begin, middle, end in row] for ring, row in items.items()}


class Search:
    """Find the settings that write a unit, for one choice of rings, first beak and direction."""

    def __init__(self, items: Items, setting: Setting, roles: tuple[int, int, int]) -> None:
        self.rings = setting.rings
        turns = np.arange(PLACES)
        self.pieces = []
        for order, (role, ring) in enumerate(zip(roles, setting.rings, strict=True)):
            texts = np.array([item[role] for item in items[ring]])[UNDER[ring, find_beak(setting, order)]]
            masks = {text: texts == text for text in set(texts.tolist())} | {None: np.ones(PLACES, dtype=bool)}
            if order:
                masks = {text: mask[(turns[:, None] + turns[None]) % PLACES] for text, mask in masks.items()}
            self.pieces.append(masks)

    def find(self, unit: Unit) -> np.ndarray | None:
        """Return a table quarter of the disc x turn of the second ring x turn of the third, against the first."""
        first, second, third = (masks.get(text) for masks, text in zip(self.pieces, unit, strict=True))
        if first is None or second is None or third is None:
            return None

        found = np.zeros((4, PLACES, PLACES), dtype=bool)
        for disc in np.flatnonzero(first):
            found[disc // QUARTER][second[disc]] |= third[disc]

        return four_beaks.limit_turns(found, self.rings)


def list_searches() -> list[Setting]:
    return [
        Setting(rings, (0, 0, 0), beak, direction)
        for rings, beak, direction in product(product(RINGS, repeat=3), range(4), (1, -1))
    ]


def score_wheel(lines: dict[str, list[str]], seed: int | None) -> dict[str, float]:
    items = load_items(seed)
    scores = {}
    for name in ONE_SETTING:
        units = {locus: make_units(words, name) for locus, words in lines.items()}
        best = dict.fromkeys(units, 0)
        for setting in list_searches():
            search = Search(strip_q(items) if name == "marks outside" else items, setting, ROLES[name])
            found = {unit: search.find(unit) for unit in {unit for line in units.values() for unit in line}}
            for locus, line in units.items():
                best[locus] = max(best[locus], four_beaks.score_line([found[unit] for unit in line], "same quarter")[0])
        scores[name] = sum(best.values()) / sum(len(line) for line in units.values())
    scores["three letters"] = score_three_letters(lines, items)

    return scores


def score_three_letters(lines: dict[str, list[str]], items: Items) -> float:
    """Give each beak one quarter of one ring for the whole page and count the words with all pieces in view."""
    written = total = 0
    for page in four_beaks.PAGES:
        words = [word for locus, line in lines.items() if locus.startswith(f"{page}.") for word in line]
        cut = [four_beaks.cut_item(writing.split_signs(word)) for word in words]
        views = []
        for role in range(3):
            rows = []
            for ring, start in product(RINGS, range(PLACES)):
                seen = {
                    items[ring][index][role]
                    for index in np.take(UNDER[ring, 0], range(start, start + QUARTER), mode="wrap")
                }
                rows.append([parts[role] in seen for parts in cut])
            views.append(np.unique(np.array(rows, dtype=np.float32), axis=0))
        pairs = (views[0][:, None] * views[1][None]).reshape(-1, len(words))
        written += int((pairs @ views[2].T).max())
        total += len(words)

    return written / total


def show_line(name: str, locus: str, words: list[str], items: Items) -> None:
    items = strip_q(items) if name == "marks outside" else items
    units = make_units(words, name)
    best = (-1, None)
    for setting in list_searches():
        search = Search(items, setting, ROLES[name])
        score, (_, second, third) = four_beaks.score_line([search.find(unit) for unit in units], "same quarter")
        if score > best[0]:
            best = score, Setting(setting.rings, (0, second, third), setting.first_beak, setting.direction)
    score, setting = best
    written = {write_unit(disc, setting, ROLES[name], items) for disc in range(PLACES)}
    shown = [
        "|".join(text if text is not None else "*" for text in unit)
        for unit in units
        if any(all(want in (None, have) for want, have in zip(unit, made, strict=True)) for made in written)
    ]
    print(f"\n{locus}, {name}: {score} of {len(units)}; {setting}\n  {'   '.join(shown)}")


if __name__ == "__main__":
    main()
