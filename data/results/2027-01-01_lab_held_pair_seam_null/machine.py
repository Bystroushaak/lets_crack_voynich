"""
Does a pair of rings held for a line survive a null that keeps the seam and the paragraph?

Question: the run three_discs left one cell open, three-discs-pair-held-for-the-line-third-free: under the layout
`12|3` (rings 1 and 2 keep their mutual turn for a line, ring 3 turns freely) the fitted machine wrote 564 of 637
words of the clean prose against 531 to 547 for the words of each page dealt among its lines. That null moved
words freely, so it also broke the seam (what a word begins with after what the word before ends with), the
words at the edges of a line and the likeness of the words of one paragraph. Two gains of this kind fell once the
null kept the seam (front_stretches). Here the same fit is judged against nulls that keep them.

Machine: the fitted machine of three_discs, unchanged: three rings of 36 places, inscriptions picked by CP-SAT (a
fit, not the wheel f57v), a word is one to three items under one thread, rings 1 and 2 are set against each other
once for a line.
Null `seam`: a word inside a line changes places only with words of the same first and last sign on its page
(`--within page`) or in its paragraph (`--within para`); the first and the last word of every line stay, and a
word repeated in a line travels with its repeats. Every place keeps its first and last sign, so the seam is kept
exactly. `--sign first` or `--sign last` keeps one of the two only (a looser null that moves more words).
Check: a text written by a hidden machine under `12|3` must come back whole and must fall once dealt by the same
null; if it does not fall, the null moves too little and the run judges nothing.
Inscriptions: free (a bound only); the run says nothing about the drawn wheel f57v.
Expected before the run (written 1 Jan 2027 before the first fit): the gain of 17 to 33 words shrinks to the noise
of the solver, as it did for the fronts in front_stretches.

Run from the repository root: python3 -B
data/results/2027-01-01_lab_held_pair_seam_null/machine.py fit --draw 1
"""

from __future__ import annotations

import sys
import random
import argparse
import importlib.util
from pathlib import Path
from collections import Counter
from collections import defaultdict

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
THREE_DISCS = LAB.parent / "2026-12-30_lab_three_discs/machine.py"
SIGNS = ("both", "first", "last")
WITHIN = ("page", "para")
PAGES = ("f66r", "f85r1")

sys.path.insert(0, str(LAB))

import harness

Word = tuple[str, ...]
Line = tuple[str, list[Word]]
Areas = dict[str, tuple]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("command", choices=("fit", "plant", "movable"))
    parser.add_argument("--layout", default="12|3", help="rings kept together for a line, e.g. 123, 12|3, 1|2|3")
    parser.add_argument("--places", type=int, default=36)
    parser.add_argument("--support", type=int, default=2, help="least words an item must serve to be a candidate")
    parser.add_argument("--seconds", type=float, default=60.0)
    parser.add_argument("--workers", type=int, default=6)
    parser.add_argument("--draw", type=int, default=0, help="solve this draw of the null instead (0 = the text)")
    parser.add_argument("--sign", choices=SIGNS, default="both", help="which signs of a word its place keeps")
    parser.add_argument("--within", choices=WITHIN, default="page", help="how far a dealt word may travel")
    args = parser.parse_args()

    task = three.Task(args.places, three.layout_of(args.layout), args.support, args.seconds, args.workers)
    lines = three.base.prose(True)
    if args.command == "movable":
        show_movable(lines)
    elif args.command == "fit":
        show_fit(lines, task, args.draw, args.sign, args.within)
    else:
        show_plant(lines, task, args.draw, args.sign, args.within)


def show_movable(lines: list[Line]) -> None:
    total = sum(len(words) for _, words in lines)
    paragraphs = areas_of("para")
    print(f"prose: {len(lines)} lines, {total} words, {len({paragraphs[locus] for locus, _ in lines})} paragraphs")
    for within in WITHIN:
        areas = areas_of(within)
        for sign in SIGNS:
            draws = [seam_dealt(lines, random.Random(three.base.SEED + draw), sign, areas) for draw in range(1, 21)]
            moved = [changed(lines, dealt) for dealt in draws]
            print(
                f"  dealt within the {within}, places keep {sign}: words that can move"
                f" {movable(lines, sign, areas)}, moved in 20 draws {min(moved)} to {max(moved)}"
            )

    sample = seam_dealt(lines, random.Random(three.base.SEED + 1), "both", areas_of("para"))
    for (locus, words), (_, dealt) in zip(lines, sample):
        if locus in three.SHOWN:
            print(f"  {locus}: {' '.join(''.join(word) for word in words)}")
            print(f"  {'dealt':>{len(locus)}}: {' '.join(''.join(word) for word in dealt)}")


def show_fit(lines: list[Line], task, draw: int, sign: str, within: str) -> None:
    name = "text"
    if draw:
        dealt = seam_dealt(lines, random.Random(three.base.SEED + draw), sign, areas_of(within))
        name = f"text dealt within the {within}, places keep {sign}, draw {draw} ({changed(lines, dealt)} words moved)"
        lines = dealt

    print(f"{name}: {task.described()}", flush=True)
    wheel = three.fitted(lines, task)
    total = sum(len(words) for _, words in lines)
    print(f"  words written: {three.written(wheel, lines, task.layout)} of {total} (best not proved)", flush=True)


def show_plant(lines: list[Line], task, draw: int, sign: str, within: str) -> None:
    """
    A hidden machine writes a text of the same shape under the layout; dealt by the null it must fall.
    """
    rng = random.Random(three.base.SEED)
    hidden = three.hidden_wheel(lines, task, rng)
    text = three.hidden_text(hidden, lines, task.layout, rng)
    planted = three.written(hidden, text, task.layout)
    name = "planted text"
    if draw:
        dealt = seam_dealt(text, random.Random(three.base.SEED + draw), sign, areas_of(within))
        name = (
            f"planted text dealt within the {within}, places keep {sign}, draw {draw}"
            f" ({changed(text, dealt)} words moved)"
        )
        text = dealt

    print(f"{name}: {task.described()}", flush=True)
    wheel = three.fitted(text, task)
    total = sum(len(words) for _, words in text)
    print(f"  words written: {three.written(wheel, text, task.layout)} of {total} (best not proved)", flush=True)
    if not draw:
        print(f"  the hidden machine writes {planted}", flush=True)


def seam_dealt(lines: list[Line], rng: random.Random, sign: str, areas: Areas) -> list[Line]:
    """
    The words inside the lines dealt among places of words of their area with the same kept signs.

    Args:
        lines: The text, a locus and the words of its line.
        rng: The source of the draw.
        sign: Which signs of a word a place keeps: `both`, `first` or `last`.
        areas: The area of every locus; a word does not leave its area.

    Returns:
        The text with the same first and last word in every line and the words inside dealt.
    """
    classes: dict[tuple, list[Word]] = defaultdict(list)
    for locus, words in lines:
        for word in inner_kinds(words):
            classes[(areas[locus], kept_signs(word, sign))].append(word)

    for words in classes.values():
        rng.shuffle(words)

    text = []
    for locus, words in lines:
        new = {word: classes[(areas[locus], kept_signs(word, sign))].pop() for word in inner_kinds(words)}
        text.append((locus, [new.get(word, word) for word in words]))

    return text


def inner_kinds(words: list[Word]) -> list[Word]:
    """
    The different words standing inside a line that do not stand at its first or last place too.
    """
    if len(words) < 3:
        return []

    edges = {words[0], words[-1]}

    return [word for word in dict.fromkeys(words[1:-1]) if word not in edges]


def kept_signs(word: Word, sign: str) -> tuple:
    if sign == "first":
        return (word[0],)

    if sign == "last":
        return (word[-1],)

    return (word[0], word[-1])


def areas_of(within: str) -> Areas:
    """
    The area of every line of the clean pages: its page, or its page and paragraph.
    """
    areas = {}
    for page in PAGES:
        for line in harness.load_clean(page):
            areas[line.locus] = (page, line.para_idx) if within == "para" else (page,)

    return areas


def movable(lines: list[Line], sign: str, areas: Areas) -> int:
    kinds: dict[tuple, set[Word]] = defaultdict(set)
    for locus, words in lines:
        for word in inner_kinds(words):
            kinds[(areas[locus], kept_signs(word, sign))].add(word)

    total = 0
    for locus, words in lines:
        counts = Counter(words)
        total += sum(
            counts[word] for word in inner_kinds(words) if len(kinds[(areas[locus], kept_signs(word, sign))]) > 1
        )

    return total


def changed(lines: list[Line], dealt: list[Line]) -> int:
    return sum(old != new for (_, words), (_, others) in zip(lines, dealt) for old, new in zip(words, others))


def loaded(path: Path):
    spec = importlib.util.spec_from_file_location(path.parent.name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)

    return module


three = loaded(THREE_DISCS)

if __name__ == "__main__":
    main()
