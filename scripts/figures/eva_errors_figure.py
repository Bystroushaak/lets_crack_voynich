"""
Cut-outs for the article on signs the ZL transcription writes where the scan has a common sign
(remotefox/remotefox_eva_errors.md; RemoteFox, 17 Dec 2026: "cut-outs of words I transcribed differently
… starting with the alphabet, with cut-outs, say 10 samples of things like j, and words that have that j
against the same words where there is no j").

Pairs     For a rare sign of ZL (j, a bare c before a gallows, a lone h after a bench or a gallows, g at the
          end of a word) every word of ZL that holds it is paired with its twin: the same word with the
          common sign (d, e, e, m) that ZL writes elsewhere, on the same page if it has one, else on the
          page nearest in the book; without a twin, a word of the same page that holds the common sign in
          the same surroundings (NEIGHBOURS). Both are cut from the scan and stand side by side, so the eye
          compares the two strokes.
His       The words of the pages RemoteFox read himself (box.sources.diff) where his letters differ from
          ZL, each cut once, labelled with both readings; HIS_EXTRA is a word his reading changes that the
          diff does not list (f66r.59, ZL `chckhhy`, his `chckhey`).
Cut       The line from its box (data/line_boxes, as alphabet_sheet reads it) laid straight; the words of
          the line found as runs of ink dealt to the words (alphabet_sheet.words_among); the word cut with
          MARGIN of the strip height to both sides and underlined in red. A word the finder does not trust
          is taken between its two trusted neighbours, or else placed by the order of the letters
          (estimated: a wider cut, no red line). When ZL parts a line differently from its box, the parts
          of the box are laid side by side and the line read as one. The text of a line is ZL from
          box.sources, an uncertain space read as no space, the first reading of an alternative.
Choice    The pairs drawn are CHOSEN: every cut was looked at by eye, and pairs that showed the wrong word or
          a cut-off word were dropped or given another partner; SKIP does the same for single words.
          --candidates draws every word with a rare sign instead, to choose from (it overwrites the pictures).
Counts    How many words of ZL (box.sources, reading="zl") hold each rare sign, and how many times ZL itself
          marks the hesitation between the rare sign and the common one ([j:d], [r:s] …). box.sources
          does not keep the alternatives of ZL yet (its README, "What is not here yet"), so these are read
          from the lines of the transliteration the same way bare_c_figure reads them.

No null: samples for the eye, and occurrences counted, nothing measured.

Writes ../images/teorie/eva_errors_<panel>.jpg.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with potracer --with cairosvg python ../scripts/figures/eva_errors_figure.py > results/2026-12-17_eva_errors_figure/eva_errors_figure_run.txt
"""

from __future__ import annotations

import re
import json
import argparse
import numpy as np
from PIL import Image
from pathlib import Path
from PIL import ImageDraw
from PIL import ImageFont
from box import sources
from dataclasses import dataclass
from figures import alphabet_sheet as sheet

PICTURES = Path("../images/teorie")
MARGIN = 0.55
UNSURE_MARGIN = 1.2
HEIGHT = 120
PAD = 14
GAP = 40
LABEL_TOP = 6
LABEL_LINE = 28
ZL_COLOUR = "#1f4e9a"
RF_COLOUR = "#b00020"
LOCUS_COLOUR = "#555555"
WIDEST = 2300
HIS_PAGES = ("f49v", "f58r", "f66r", "f85r1")
RARE = {
    "j": (re.compile(r"j"), "d"),
    "c": (re.compile(r"c(?=[ktpf](?!h))"), "e"),
    "h": (re.compile(r"(?<=[ktpfc]h)h"), "e"),
    "g": (re.compile(r"g$"), "m"),
}
ALL = {"b": re.compile(r"b"), "u": re.compile(r"u")}
NEIGHBOURS = {
    "j": re.compile(r"[ao]d[ay]"),
    "c": re.compile(r"(?<![ch])e[kt](?!h)"),
    "h": re.compile(r"[ktpf]he"),
    "g": re.compile(r"[ao]m$"),
}
HESITATIONS = (("j", "d"), ("c", "e"), ("h", "e"), ("g", "m"), ("r", "s"), ("ch", "ee"))
TRIED = 6
ALONE = "-"
MANUAL = {
    ("f105r.31", "aiijy"): ("aiijy", "f105r.jpg", (945, 2572, 1105, 2628)),
    ("f88r.10", "cheojam"): ("cheojam", "f88r.jpg", (2105, 1135, 2335, 1205)),
    ("f96v.1", "osoj"): ("osoj", "f96v.jpg", (1160, 178, 1268, 234)),
    ("f75r.26", "ajy"): ("dar,ajy", "f75r.jpg", (1900, 1835, 2125, 1910)),
    ("f83r.10", "cheeb"): ("cheeb", "f83r.jpg", (785, 850, 925, 937)),
    ("f11v.4", "tu"): ("tu", "f11v.jpg", (1240, 1178, 1312, 1228)),
    ("f35v.6", "chkcheeu"): ("chkcheeu", "f35v.jpg", (1252, 945, 1550, 1035)),
    ("f89v1.9", "du"): ("du", "c_89v_part_and_90r.jpg", (1578, 810, 1628, 852)),
    ("f108v.16", "teedu"): ("teedu", "f108v.jpg", (2300, 1135, 2455, 1210)),
    ("f5r.3", "oteeeb"): ("oteeeb", "f5r.jpg", (1100, 706, 1310, 790)),
    ("f7v.4", "choteeeb"): ("choteeeb", "f7v.jpg", (298, 340, 458, 405)),
    ("f35v.18", "qokeeeb"): ("qokeeeb", "f35v.jpg", (1062, 1945, 1365, 2040)),
    ("f22r.6", "ctheeb"): ("ctheeb", "f22r.jpg", (395, 462, 495, 505)),
    ("f30r.11", "soeeb"): ("soeeb", "f30r.jpg", (750, 1252, 842, 1296)),
}
CHOSEN = {
    "j": (
        ("f6r.11", "olchaj", "f106v.31", "olcham"),
        ("f6v.4", "jajy", "f21r.6", "dady"),
        ("f24r.17", "cthoj", "f24r.14", "qod"),
        ("f105r.32", "ajam", "f105r.32", "dair"),
        ("f106r.4", "arojy", "f105r.1", "arody"),
        ("f105r.31", "aiijy", "f105v.31", "aiidy"),
        ("f88r.10", "cheojam", "f93r.15", "cheodam"),
        ("f96v.1", "osoj", "f96v.1", "odar"),
        ("f75r.26", "ajy", ALONE, ""),
    ),
    "c": (
        ("f28r.2", "cty", "f42r.8", "ety"),
        ("f104v.7", "qocky", "f104v.8", "qoeky"),
        ("f99r.41", "ckey", "f102r1.5", "ekey"),
        ("f114v.12", "chcty", "f115r.32", "chety"),
        ("f68v2.2", "shckeey", "f68v2.3", "shekeey"),
        ("f115v.34", "sheckeey", "f111v.2", "sheekeey"),
    ),
    "h": (
        ("f87v.10", "cthhy", "f87v.6", "cthey"),
        ("f90v1.4", "cthhy", "f90v1.5", "cthey"),
        ("f87r.3", "cthhody", "f87r.10", "ctheody"),
        ("f99v.10", "qockhhy", "f99v.34", "qockhey"),
        ("f113r.2", "chckhhy", "f113r.19", "chckhey"),
        ("f15r.10", "chckhhy", "f50v.4", "chckhey"),
        ("f39r.6", "shockhhy", "f102r1.11", "shockhey"),
        ("f70r2.9", "shocthhy", "f87r.9", "shocthey"),
        ("f104v.11", "qocthhy", "f104r.20", "qocthey"),
        ("f7v.2", "chcphhy", "f77r.38", "chcphey"),
        ("f10v.4", "shcthhy", "f31r.9", "shcthey"),
    ),
    "g": (
        ("f3r.4", "chag", "f3r.2", "cham"),
        ("f40v.2", "arag", "f58r.40", "aram"),
        ("f49v.24", "chokag", "f52r.6", "chokam"),
        ("f52r.7", "daig", "f51r.9", "daim"),
        ("f111v.43", "chotag", "f115v.7", "chotam"),
        ("f82r.30", "rag", "f80r.48", "ram"),
        ("f106v.29", "cheog", "f111r.46", "cheom"),
        ("f93v.5", "dchog", "f53v.2", "dchom"),
        ("f93v.2", "cthog", "f45r.3", "cthom"),
        ("f87v.7", "qokeog", "f88v.7", "qokeom"),
    ),
}
SKIP = {"f49v.6 cthey", "f49v.20 qoksho", "f58r.24 tazain", "f58r.28 air", "f85r1.12 am"}
REVA_READ = (
    (re.compile(r"j"), "d"),
    (re.compile(r"c(?=[ktpf](?!h))"), "e"),
    (re.compile(r"(?<=[ktpfc]h)h"), "e"),
    (re.compile(r"g$"), "m"),
    (re.compile(r"b"), "n"),
    (re.compile(r"u"), "an"),
)
BENCH = re.compile(r"c[ktpf]h|ch|sh")
HIS_EXTRA = (("f66r.59", "chckhhy", "chckhey"),)


@dataclass
class Cut:
    locus: str
    word: str
    picture: Image.Image
    sure: bool = True


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    parser.add_argument("--candidates", action="store_true", help="draw every word with a rare sign, not only CHOSEN")
    candidates = parser.parse_args().candidates
    text = sources.pages(reading="zl")
    print(sources.banner(text))
    boxes = located_boxes()
    words = [word for word in text.words() if word.page in boxes]
    lines = {line[0].locus: line for page in text for line in page.lines() if page.name in boxes}
    scans: dict = {}

    print("\nWords of ZL that hold a rare sign (all pages, box.sources, reading zl):")
    for sign, (pattern, _) in RARE.items():
        print(f"  {sign}: {sum(1 for word in text.words() if pattern.search(word.written))}")

    print("\nHesitations ZL marks itself ([a:b] or [b:a] anywhere in the transliteration):")
    for one, other in HESITATIONS:
        print(f"  {one} / {other}: {hesitations(one, other)}")

    at = {(word.locus, word.written): word for word in words}
    for sign, (pattern, common) in RARE.items():
        pairs = []
        for rare, partner in chosen(sign, pattern, words, at, candidates):
            if (rare.locus, rare.written) in MANUAL:
                left = placed(rare)
            else:
                left = cut(rare, lines, boxes, scans) if f"{rare.locus} {rare.written}" not in SKIP else None
            if partner == ALONE:
                pairs.append((left, None))
                continue
            right = None
            for other in [partner] if partner else partners_of(rare, sign, words)[:TRIED] if left else []:
                right = cut(other, lines, boxes, scans)
                if right and f"{other.locus} {other.written}" not in SKIP:
                    break
                right = None
            if left is None or right is None:
                print(f"  {sign}: {rare.locus} {rare.written}: not cut")
                continue

            pairs.append((left, right))
        print(f"\n{sign} -> {common}: {len(pairs)} pairs")
        for left, right in pairs:
            twin = f"{right.locus:<10} {right.word}{'' if right.sure else ' (estimated)'}" if right else "(alone)"
            print(f"  {left.locus:<10} {left.word:<14}{'' if left.sure else ' (estimated)':<12} {twin}")
        draw_pairs(pairs, PICTURES / f"eva_errors_{sign}.jpg")

    for sign, pattern in ALL.items():
        found = [word for word in words if pattern.search(word.written) and word.locus_type[0] == "P"]
        singles = []
        for word in found:
            if (word.locus, word.written) in MANUAL:
                continue
            single = cut(word, lines, boxes, scans)
            if single is None:
                print(f"  {sign}: {word.locus} {word.written}: not cut")
                continue
            singles.append((single, None))
        by_hand = [placed(Placed(locus, word)) for locus, word in MANUAL if pattern.search(word)]
        singles = sorted(singles + [(single, None) for single in by_hand], key=lambda pair: (folio(pair[0].locus.split(".")[0]), int(pair[0].locus.split(".")[1])))
        print(f"\nevery word with {sign}: {len(singles)} ({len(by_hand)} cut by hand)")
        for single, _ in singles:
            print(f"  {single.locus:<10} {single.word}{'' if single.sure else ' (estimated)'}")
        draw_pairs(singles, PICTURES / f"eva_errors_{sign}.jpg")

    his = []
    for page in HIS_PAGES:
        zl_lines = {line[0].locus: line for line in sources.page(page, reading="zl").lines()}
        changes = [(change.locus, change.zl, change.his) for change in sources.diff(page) if change.change == "glyphs"]
        for locus, zl, reading in changes + [extra for extra in HIS_EXTRA if extra[0].startswith(page + ".")]:
            word = next((word for word in zl_lines[locus] if word.written == zl), None)
            picture = cut(word, lines, boxes, scans) if word and f"{locus} {zl}" not in SKIP else None
            if picture is None:
                print(f"  his: {locus} {zl} -> {reading}: not cut")
                continue

            his.append((picture, reading))
    print(f"\nhis readings: {len(his)} words")
    for picture, reading in his:
        print(f"  {picture.locus:<10} ZL {picture.word:<14} RF {reading}{'' if picture.sure else ' (estimated)'}")
    draw_his(his, PICTURES / "eva_errors_his.jpg")


@dataclass
class Placed:
    """A word of a line without a usable box: cut by MANUAL."""

    locus: str
    written: str


def placed(word) -> Cut:
    """The word cut from the scan by its box in MANUAL (read by eye), shown as MANUAL names it."""
    shown, scan, box = MANUAL[(word.locus, word.written)]
    return Cut(word.locus, shown, Image.open(Path("scans") / scan).convert("RGB").crop(box))


def chosen(sign: str, pattern: re.Pattern, words: list, at: dict, candidates: bool) -> list:
    """
    The pairs to draw: the CHOSEN ones (looked at by eye), or with --candidates every word of paragraph
    text that holds the rare sign, its partner left to partners_of.
    """
    if not candidates:
        return [(at.get((locus, word)) or Placed(locus, word), ALONE if other_locus == ALONE else at[(other_locus, other)] if other_locus else None) for locus, word, other_locus, other in CHOSEN[sign]]
    return [(word, None) for word in words if "?" not in word.written and len(word.written) > 1 and pattern.search(word.written) and word.locus_type[0] == "P"]


def located_boxes() -> dict[str, str]:
    files = {}
    for file in sorted(sheet.BOXES.glob("*.json")):
        for page in json.loads(file.read_text())["pages"]:
            if page["status"] == "ok":
                files.setdefault(page["page"], file.stem)
    return files


def hesitations(one: str, other: str) -> int:
    pattern = re.compile(rf"\[(?:{one}:{other}|{other}:{one})\]")
    return sum(len(pattern.findall(locus[2])) for raw in sheet.TRANSLITERATION.read_text(encoding="latin-1").splitlines() for locus in [sheet.LOCUS.match(raw)] if locus)


def partners_of(word, sign: str, words: list) -> list:
    """
    The twins of a word (the rare sign written as the common one), the same page first, then by the
    distance in the book; then the words of the same page that hold the common sign in the same
    surroundings (NEIGHBOURS), the nearest line first.
    """
    pattern, common = RARE[sign]
    twin = pattern.sub(common, word.written)
    twins = [other for other in words if other.written == twin and other.locus_type[0] == "P"]
    twins.sort(key=lambda other: (other.page != word.page, abs(folio(other.page) - folio(word.page))))
    same_page = [other for other in words if other.page == word.page and other is not word and other.locus_type[0] == "P" and NEIGHBOURS[sign].search(other.written) and "?" not in other.written]
    return twins[:3] + sorted(same_page, key=lambda other: abs(line_of(other) - line_of(word)))


def folio(page: str) -> int:
    return int(re.match(r"f(\d+)", page)[1])


def line_of(word) -> int:
    return int(word.locus.split(".")[1])


def cut(word, lines: dict, boxes: dict, scans: dict) -> Cut | None:
    line = lines.get(word.locus)
    if line is None:
        return None

    parts: list[list[str]] = [[]]
    shown: list[list[str]] = [[]]
    owner: list[tuple[int, int]] = []
    for other in line:
        if other.before == "/":
            parts.append([])
            shown.append([])
        written = re.sub(r"[^a-z]", "", re.sub(r"\(\d+\)", "o", re.sub(r"\{([^|}]*)\|[^}]*\}", r"\1", other.written))) or "o"
        if other.before == "," and parts[-1]:
            parts[-1][-1] += written
            shown[-1][-1] += "," + other.written
        else:
            parts[-1].append(written)
            shown[-1].append(other.written)
        owner.append((len(parts) - 1, len(parts[-1]) - 1))
    file = boxes[word.page]
    if file not in scans:
        stored = json.loads((sheet.BOXES / f"{file}.json").read_text())
        scan = Image.open(sheet.SCANS / stored["scan"]).convert("RGB")
        scans.clear()
        scans[file] = (np.asarray(scan), sheet.darkness(scan), stored)
    colour, dark, stored = scans[file]
    polygons = next((box["polygons"] for page in stored["pages"] if page["status"] == "ok" for box in page["lines"] if box["locus"] == word.locus), None)
    if polygons is None:
        return None

    part, at = owner[word.index]
    if len(polygons) == len(parts):
        strip = sheet.straightened(colour, dark, polygons[part])
    else:
        at += sum(len(words) for words in parts[:part])
        parts, part = [[written for words in parts for written in words]], 0
        shown = [[written for words in shown for written in words]]
        strip = joined([sheet.straightened(colour, dark, polygon) for polygon in polygons])
    own = sheet.own_ink(strip.ink)
    runs = sheet.runs_of(own.any(axis=0))
    asked = [sum(width for _, width in sheet.strokes_of(written)) for written in parts[part]]
    spans = sheet.words_among(runs, asked)
    span = spans[at] or between(spans, at)
    sure = span is not None
    span = span or estimated(runs, asked, at)
    if span is None:
        return None

    height = strip.colour.shape[0]
    margin = int((MARGIN if sure else UNSURE_MARGIN) * height)
    left, right = max(0, span[0] - margin), min(strip.colour.shape[1], span[1] + margin)
    picture = Image.fromarray(strip.colour[:, left:right])
    if sure:
        ImageDraw.Draw(picture).line([(span[0] - left, height - 2), (span[1] - left, height - 2)], fill="#d32f2f", width=3)
    return Cut(word.locus, shown[part][at], picture, sure)


def joined(strips: list) -> sheet.Strip:
    """
    The strips of the parts of a line side by side, when ZL parts the line differently from its box; the
    lower ones padded with empty parchment (white) at the bottom.
    """
    height = max(strip.colour.shape[0] for strip in strips)

    def padded(array: np.ndarray, fill) -> np.ndarray:
        extra = np.full((height - array.shape[0],) + array.shape[1:], fill, dtype=array.dtype)
        return np.concatenate([array, extra])

    return sheet.Strip(*(np.concatenate([padded(getattr(strip, name), fill) for strip in strips], axis=1) for name, fill in (("colour", 255), ("dark", 0), ("ink", False))))


def estimated(runs: list, asked: list[float], at: int) -> tuple[int, int] | None:
    """
    Where a word the finder could not place should stand by the order of the letters: the ink of the line
    shared among the words by the widths they ask (and SPACE between them), the edges moved to the nearest
    gap. Such a cut gets no red line and a wider margin; it is kept only when the eye finds the word in it.
    """
    if not runs:
        return None

    start, end = runs[0][0], runs[-1][1]
    unit = (end - start) / (sum(asked) + sheet.SPACE * (len(asked) - 1))
    first = start + unit * (sum(asked[:at]) + sheet.SPACE * at)
    last = first + unit * asked[at]
    gaps = [run[0] for run in runs] + [run[1] for run in runs]
    return min(gaps, key=lambda gap: abs(gap - first)), min(gaps, key=lambda gap: abs(gap - last))


def between(spans: list, at: int) -> tuple[int, int] | None:
    """
    A word the finder did not trust, taken as the ink between its two trusted neighbours (inside the line
    only); its cut is checked by eye like every other.
    """
    if 0 < at < len(spans) - 1 and spans[at - 1] and spans[at + 1]:
        return spans[at - 1][1] + 1, spans[at + 1][0] - 1
    return None


def scaled(picture: Image.Image) -> Image.Image:
    return picture.resize((round(picture.width * HEIGHT / picture.height), HEIGHT))


def tile(picture: Image.Image, lines: list[tuple[str, str]]) -> Image.Image:
    """The cut with its labels under it, one (text, colour) a line."""
    font = ImageFont.truetype(sheet.BOLD, 20)
    picture = scaled(picture)
    width = max([picture.width] + [round(font.getlength(text)) for text, _ in lines]) + 4
    out = Image.new("RGB", (width, HEIGHT + LABEL_TOP + LABEL_LINE * len(lines)), "white")
    out.paste(picture, (0, 0))
    pen = ImageDraw.Draw(out)
    for number, (text, colour) in enumerate(lines):
        pen.text((0, HEIGHT + LABEL_TOP + LABEL_LINE * number), text, font=font, fill=colour)
    return out


def reva(word: str) -> str:
    """The word in REVA: the rare signs of ZL read as the page argues (REVA_READ, in order)."""
    for pattern, common in REVA_READ:
        word = pattern.sub(common, word)
    return word


def labels(cut: Cut) -> list[tuple[str, str]]:
    """ZL, then RemoteFox's reading in red where REVA differs (an empty line where not), then the locus."""
    read = ",".join(sources.word_readings().get((cut.locus, part), reva(part)) for part in cut.word.split(","))
    return [(f"ZL {benched(cut.word)}", ZL_COLOUR), (f"RF {benched(read)}" if read != cut.word else "", RF_COLOUR), (cut.locus, LOCUS_COLOUR)]


def benched(word: str) -> str:
    """A bench, with or without a gallows in it, in parentheses, (cth), (ch), so that the label shows where it ends (RemoteFox, 18 Dec 2026)."""
    return BENCH.sub(lambda found: f"({found.group()})", word)


def draw_pairs(pairs: list[tuple[Cut, Cut]], path: Path) -> None:
    tiles = []
    for left, right in pairs:
        one = tile(left.picture, labels(left))
        if right is None:
            tiles.append(one)
            continue
        two = tile(right.picture, labels(right))
        pair = Image.new("RGB", (one.width + PAD + two.width, one.height), "white")
        pair.paste(one, (0, 0))
        pair.paste(two, (one.width + PAD, 0))
        tiles.append(pair)
    compose(tiles, path)


def draw_his(his: list[tuple[Cut, str]], path: Path) -> None:
    compose([tile(picture.picture, [(f"ZL {benched(picture.word)}", ZL_COLOUR), (f"RF {benched(reading)}", RF_COLOUR), (picture.locus, LOCUS_COLOUR)]) for picture, reading in his], path)


def compose(tiles: list[Image.Image], path: Path) -> None:
    rows: list[list[Image.Image]] = [[]]
    for one in tiles:
        if rows[-1] and sum(other.width + GAP for other in rows[-1]) + one.width > WIDEST:
            rows.append([])
        rows[-1].append(one)
    width = max(sum(one.width for one in row) + GAP * (len(row) - 1) for row in rows) + 2 * PAD
    height = sum(max(one.height for one in row) for row in rows) + PAD * (len(rows) + 1)
    page = Image.new("RGB", (width, height), "white")
    top = PAD
    for row in rows:
        left = PAD
        for one in row:
            page.paste(one, (left, top))
            left += one.width + GAP
        top += max(one.height for one in row) + PAD
    page.save(path, quality=90)


if __name__ == "__main__":
    main()
