"""
Where does the transliteration write `b`, and is it a sign of its own? (RemoteFox, 9 Oct 2026: on f4v the
`b` of line 8 is the stroke that ends `otaiin` and `shtaiin` a few lines lower, that is `n`.)

Printed   Every word of the transliteration that holds `b`: its locus, its place in the line, the hand, what
          stands before the `b` and whether the transcriber doubted the reading. Then, for every word that
          ends in a run of `e` and one more sign, which sign that is: if `b` is the `n` that closes a run of
          `e`, an `n` after a run of `e` should be rare. The same for runs of `i`, to compare.
Picture   The three words of f4v cut from the scan (WORDS, boxes in the points of the scan, read by eye):
          the word of line 8 the transliteration ends with `b`, and `otaiin` and `shtaiin`; under each ZL,
          his reading in red where it differs (box.sources.word_readings), and the locus.
Reading   All loci; of an uncertain reading the first is taken; a word is what stands between spaces,
          certain or not, and marks in angle brackets. Nothing is merged.

Six       The same two lists say it of two more pairs, `r` and `s`, `m` and `g`. So a third table: the six
          signs at the end of a word by the sign before them (BEFORE: a run of `i`, one `i`, `a`, a run of
          `e`, one `e`, `o`, and the commonest others), and how often each stands anywhere, at the end of a
          word and as a word alone. And a second picture: the six signs in two rows, the closing stroke on
          a straight stroke (`n`, `r`, `m`) and on a curved one (`b`, `s`, `g`), the first sample of each
          from alphabet_sheet.py.

Nothing is tested here: it is lists and pictures, for a reader to judge the shapes.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with potracer --with cairosvg python ../scripts/sign_b.py > sign_b_run.txt
"""

from __future__ import annotations

import re
import numpy as np
import alphabet_sheet as sheet
import alphabet_figure as figure
from box import sources
from PIL import Image
from pathlib import Path
from PIL import ImageDraw
from PIL import ImageFont
from collections import Counter
from dataclasses import dataclass

TRANSLITERATION = Path("ZL3b-n.txt")
SCAN = Path("scans/f4v.jpg")
PICTURE = Path("../images/pismo/znak_b_f4v.png")
WORDS = (("f4v.8", "oleeeb", (720, 1068, 885, 1138)), ("f4v.10", "otaiin", (715, 1203, 904, 1282)), ("f4v.11", "shtaiin", (1277, 1280, 1537, 1356)))
ENLARGED = 1
LABELS = 80
LABEL_LINE = 24
GAP = 30
SIX_PICTURE = Path("../images/pismo/konce_na_carce_a_obloucku.png")
SIX = (("on a stroke", ("n", "r", "m")), ("on an arc", ("b", "s", "g")))
BEFORE = ("run of i", "one i", "a", "run of e", "one e", "o", "y", "d", "l", "ch", "sh")
SIX_ENLARGED = 4
CELL = (280, 420)
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
HEAD = re.compile(r"<(f\w+)>\s+<!(.*)>")
LOCUS = re.compile(r"<((f\w+)\.\d+),[^>]*>\s+(.*)")
BREAK = re.compile(r"<[^>]*>|[.,\s]+")
GLYPH = re.compile(r"cfh|ckh|cth|cph|ch|sh|i+|e+|@\d+;|.")


def main() -> None:
    words = read_words()
    with_b = [word for word in words if "b" in word.signs]
    print(f"words of the transliteration: {len(words)}; with b: {len(with_b)}")
    print("\nlocus      word          place in line  hand  before b  after b  doubted")
    for word in with_b:
        at = word.signs.index("b")
        after = word.signs[at + 1] if at + 1 < len(word.signs) else "end"
        print(f"{word.locus:10} {''.join(word.signs):13} {word.place:>2} of {word.of:<2}       {word.hand:4}  {word.signs[at - 1]:8}  {after:7}  {'yes' if word.doubted else ''}")

    print(f"\nb by hand: {dict(Counter(word.hand for word in with_b))}")
    for run in ("e", "i"):
        closed = Counter(word.signs[-1] for word in words if len(word.signs) > 1 and set(word.signs[-2]) == {run} and len(word.signs[-2]) > 1)
        print(f"\nwords that end in a run of two or more {run} and one more sign, by that sign: {closed.most_common()}")

    six = [sign for _, signs in SIX for sign in signs]
    ends = Counter((kind_of(word.signs[-2]), word.signs[-1]) for word in words if len(word.signs) > 1 and word.signs[-1] in six)
    print("\nthe six closing signs at the end of a word, by the sign before them")
    print(f"{'before':10}" + "".join(f"{sign:>7}" for sign in six))
    for kind in (*BEFORE, "other"):
        print(f"{kind:10}" + "".join(f"{ends[(kind, sign)]:>7}" for sign in six))

    counts = (
        ("anywhere", Counter(sign for word in words for sign in word.signs)),
        ("word end", Counter(word.signs[-1] for word in words)),
        ("alone", Counter(word.signs[0] for word in words if len(word.signs) == 1)),
    )
    for name, counted in counts:
        print(f"{name:10}" + "".join(f"{counted[sign]:>7}" for sign in six))

    draw_words()
    draw_six()
    print(f"\nwritten: {PICTURE}, {SIX_PICTURE}")


def kind_of(sign: str) -> str:
    if set(sign) in ({"i"}, {"e"}):
        return f"run of {sign[0]}" if len(sign) > 1 else f"one {sign[0]}"
    return sign if sign in BEFORE else "other"


def draw_six() -> None:
    chosen = sheet.chosen_candidates()
    font = ImageFont.truetype(BOLD, 30)
    board = Image.new("RGB", (220 + 3 * CELL[0], 2 * CELL[1]), "white")
    pen = ImageDraw.Draw(board)
    for row, (title, signs) in enumerate(SIX):
        pen.text((14, row * CELL[1] + CELL[1] // 2 - 30), title, fill="black", font=font)
        for column, sign in enumerate(signs):
            first = chosen[sign][0] if sign in chosen else None
            sample = sheet.trimmed(sheet.Sample(np.asarray(first.tile), first.dark, first.mask) if first else sheet.from_box(*figure.SIGNS[sign]))
            cut = Image.fromarray(sample.colour)
            cut = cut.resize((cut.width * SIX_ENLARGED, cut.height * SIX_ENLARGED), Image.LANCZOS)
            left, top = 220 + column * CELL[0], row * CELL[1]
            board.paste(cut, (left + (CELL[0] - cut.width) // 2, top + (CELL[1] - 50 - cut.height) // 2))
            pen.text((left + CELL[0] // 2, top + CELL[1] - 30), sign, fill="black", font=font, anchor="mm")

    board.save(SIX_PICTURE)


def read_words() -> list[Word]:
    hands: dict[str, str] = {}
    words = []
    for raw in TRANSLITERATION.read_text(encoding="latin-1").splitlines():
        head = HEAD.match(raw)
        if head:
            hands[head[1]] = dict(pair.split("=") for pair in head[2].split() if "=" in pair).get("$H", "?")

        locus = LOCUS.match(raw)
        if locus:
            written = [piece for piece in BREAK.split(locus[3]) if piece]
            for place, piece in enumerate(written, 1):
                plain = re.sub(r"[{}'?!*]", "", re.sub(r"\[([^:\]]*):[^\]]*\]", r"\1", piece))
                if plain:
                    words.append(Word(locus[1], place, len(written), hands[locus[2]], GLYPH.findall(plain), "[" in piece or "?" in piece))
    return words


def draw_words() -> None:
    scan = Image.open(SCAN).convert("RGB")
    font = ImageFont.truetype(BOLD, 18)
    cuts = [scan.crop(box).resize(((box[2] - box[0]) * ENLARGED, (box[3] - box[1]) * ENLARGED), Image.LANCZOS) for *_, box in WORDS]
    tallest = max(cut.height for cut in cuts)
    sheet = Image.new("RGB", (sum(cut.width + GAP for cut in cuts) + GAP, tallest + LABELS + 10), "white")
    pen = ImageDraw.Draw(sheet)
    across = GAP
    for (locus, zl, _), cut in zip(WORDS, cuts):
        his = sources.word_readings().get((locus, zl), zl)
        sheet.paste(cut, (across, 10 + tallest - cut.height))
        lines = [(f"ZL {zl}", "#1f4e9a"), (f"RF {his}" if his != zl else "", "#b00020"), (locus, "#555555")]
        for number, (text, colour) in enumerate(lines):
            pen.text((across, 10 + tallest + 6 + LABEL_LINE * number), text, fill=colour, font=font)
        across += cut.width + GAP

    sheet.save(PICTURE)


@dataclass
class Word:
    locus: str
    place: int
    of: int
    hand: str
    signs: list[str]
    doubted: bool


if __name__ == "__main__":
    main()
