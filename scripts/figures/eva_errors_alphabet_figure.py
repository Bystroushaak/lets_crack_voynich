"""
The alphabet of the page remotefox/remotefox_eva_errors.md as two pictures (RemoteFox, 18 Dec 2026: "z tohohle
udelat nejaky obrazek, neco jako uz mame s tou abecedou na strance abecedy, i s ukazkama vedle"; then "sortni ten
levej sloupec podle usage, + to chce obrazek raw eva v podobnym stylu, also odeber z toho obrazku v, odeber z nej
taky vsechny ciselny znaky"): the signs of the script as he reads them, and the signs of EVA as ZL writes them,
each with its letter, one drawing in black and samples cut from the scans.

Samples   Those of the printable alphabet (alphabet_sheet.samples_of_signs, chosen there by eye), trimmed the
          same way; the rare letters of ZL where alphabet_figure.py found them by eye (its SIGNS), g from
          `chag` (f3r.4, box G read by eye), j at f105r with its upper loop (box J; the box of alphabet_figure cuts it off) and I from place 16 of the wheel row of f57v. One scale per picture.
          The drawing is the first sample traced.
Counts    alphabet_figure.counted(): how often ZL writes the sign in the whole transliteration (a run of i is
          one glyph). The first column of each picture is ordered by it.
Side      His: ALSO, the rare letters of ZL that are the sign on the scan. Raw: READ, how he reads a rare letter.

Writes ../images/teorie/eva_errors_alphabet.png and eva_errors_alphabet_raw.png.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with potracer --with cairosvg python ../scripts/figures/eva_errors_alphabet_figure.py > results/2026-12-17_eva_errors_figure/eva_errors_alphabet_run.txt
"""

from __future__ import annotations

import json
import cairosvg
import numpy as np
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
from figures import alphabet_sheet as table
from figures import alphabet_figure as figure

HIS = (
    ("o", "e", "y", "a", "d", "l", "k", "t", "r", "s", "n", "q", "i", "p", "f", "m", "x"),
    ("ch", "sh", "cth", "ckh", "cph", "cfh"),
)
RAW = (
    ("o", "e", "y", "a", "d", "l", "k", "t", "r", "s", "n", "q", "i", "p", "f", "m", "x", "v"),
    ("ch", "sh", "cth", "ckh", "cph", "cfh", "ii", "iii", "c", "h", "I", "j", "g", "b", "u", "z"),
)
ALSO = {"d": "j", "e": "c h I", "m": "g", "n": "b"}
READ = {"c": "e", "h": "e", "I": "e", "j": "d", "g": "m", "b": "n", "u": "an in", "z": "?"}
G = ("f3r.jpg", 1000, 778, 1082, 882)
J = ("f105r.jpg", 2276, 2600, 2309, 2650)
CPH = (("f18v.jpg", 1760, 1012, 1852, 1090), ("f17v.jpg", 1170, 900, 1245, 980))
CFH = (("c_85r_part_86v_part_part_of_85_86_foldout.jpg", 6645, 1205, 6716, 1270),)
I_PLACE = 16
M_SAMPLES = (("f18v.3", 5, 4), ("f24r.16", 0, 2), ("f79v.17", 9, 3), ("f88r.9", 9, 1), ("f115r.8", 12, 4))
TARGETS = {"c": ("e",), "h": ("e",), "I": ("e",), "j": ("d",), "g": ("m",), "b": ("n",), "u": ("a", "i", "n")}
ARROWS_BETWEEN = 30
ARROW = "#b3261e"
ARROW_OWN = {"j": "#1f5fbf", "b": "#2e8b3e", "u": "#8e3fb0"}
PICTURE = Path("../images/teorie/eva_errors_alphabet.png")
RAW_PICTURE = Path("../images/teorie/eva_errors_alphabet_raw.png")
WIDE = 125
LEFT = 6
TOP = 16
BETWEEN = 8
LETTER_ROOM = 12
COUNT_ROOM = 11
ALSO_ROOM = 13
GAP = 2
ROOM = 2.4
FOOT = 10
LARGEST = 0.21


def main() -> None:
    every = table.samples_of_signs()
    every.update({sign: [table.from_box(*figure.SIGNS[sign])] for sign in ("c", "h", "b", "u", "z")})
    every["j"] = [table.from_box(*J)]
    every["g"] = [table.from_box(*G)]
    every["cph"] = [table.from_box(*box) for box in CPH]
    every["cfh"] = [table.from_box(*box) for box in CFH]
    every["I"] = [table.from_row(I_PLACE)]
    every["m"] = [table.Sample(np.asarray(candidate.tile), candidate.dark, candidate.mask) for candidate in candidates("m", M_SAMPLES)]
    seen = figure.counted()
    counts = {sign: seen[figure.code(sign)] for sign in every}
    for order, side, side_head, title, written in (
        (HIS, ALSO, "ZL also", "REVA: the signs of the script, as we read them", PICTURE),
        (RAW, READ, "REVA", "The signs of EVA, as the ZL transcription writes them", RAW_PICTURE),
    ):
        columns = (tuple(sorted(order[0], key=lambda sign: -counts[sign])), order[1])
        samples = {sign: [table.trimmed(sample) for sample in every[sign]] for column in columns for sign in column}
        scale = min(
            LARGEST,
            min((WIDE - LETTER_ROOM - COUNT_ROOM - ALSO_ROOM - (len(those) + 1) * GAP) / (those[0].mask.shape[1] + sum(sample.mask.shape[1] for sample in those)) for those in samples.values()),
        )
        print(f"{title}; scale {scale:.3f} mm to a point of the scan")
        print(f"sign   samples  in ZL  {side_head}")
        for column in columns:
            for sign in column:
                print(f"{sign:6} {len(samples[sign]):7}  {counts[sign]:5}  {side.get(sign, '')}")
        drawn = picture(columns, samples, counts, scale, side, side_head, title, red=set(READ) if side is READ else set())
        cairosvg.svg2png(bytestring=drawn.encode(), write_to=str(written), dpi=200)
        print(f"written: {written}\n")


def candidates(sign: str, addresses: tuple[tuple[str, int, int], ...]) -> list[table.Candidate]:
    """
    The candidates of alphabet_sheet at these addresses (locus, word, place), as its chosen_candidates finds
    them; for m, a sample from five parts of the book instead of three alike (RemoteFox, 18 Dec 2026: "chci vic
    variaci kde ja i eva cteme m"; every m of ZL is m in REVA).
    """
    files = {page["page"]: file.stem for file in table.BOXES.glob("*.json") for page in json.loads(file.read_text())["pages"]}
    wanted = sorted({files[locus.split(".")[0]] for locus, _, _ in addresses})
    with ProcessPoolExecutor(max_workers=table.WORKERS) as pool:
        found = {(candidate.sign, candidate.locus, candidate.word, candidate.place): candidate for page in pool.map(table.candidates_of_scan, wanted) for candidate in page}
    return [found[(sign, *address)] for address in addresses]


def picture(columns: tuple[tuple[str, ...], ...], samples: dict[str, list[table.Sample]], seen: dict[str, int], scale: float, side: dict[str, str], side_head: str, title: str, red: set[str]) -> str:
    """
    Two columns like the printable alphabet: letter, drawing, samples, how often ZL writes it, and what else
    ZL writes for it. The page is as high as the higher column.
    """
    drawing_room = max(those[0].mask.shape[1] for those in samples.values()) * scale + GAP
    heights = [sum(max(sample.mask.shape[0] for sample in samples[sign]) * scale + ROOM for sign in signs) for signs in columns]
    between = ARROWS_BETWEEN if red else BETWEEN
    width = 2 * LEFT + 2 * WIDE + between
    middles: dict[str, float] = {}
    height = TOP + max(heights) + FOOT
    shapes = [
        f'<rect width="{width}" height="{height}" fill="#fff"/>',
        f'<text x="{LEFT}" y="8" font-family="DejaVu Sans" font-weight="bold" font-size="5">{title}</text>',
    ]
    for column, signs in enumerate(columns):
        left = LEFT + column * (WIDE + between)
        right = left + WIDE
        heads = (("sign", left, "start"), ("drawing", left + LETTER_ROOM, "start"), ("samples from the scans", left + LETTER_ROOM + drawing_room, "start"), ("in ZL", right - ALSO_ROOM, "end"), (side_head, right, "end"))
        shapes += [f'<text x="{across:.2f}" y="{TOP - 2.2}" text-anchor="{anchor}" font-family="DejaVu Sans" font-size="2.3" fill="#555">{head}</text>' for head, across, anchor in heads]
        top = float(TOP)
        for sign in signs:
            high = max(sample.mask.shape[0] for sample in samples[sign]) * scale + ROOM
            middle = top + high / 2
            middles[sign] = middle
            shapes.append(f'<line x1="{left}" y1="{top:.2f}" x2="{right}" y2="{top:.2f}" stroke="#999" stroke-width="0.15"/>')
            shapes.append(f'<text x="{left + 1}" y="{middle + 1.8:.2f}" font-family="DejaVu Sans Mono" font-weight="bold" font-size="5" fill="{'#b3261e' if sign in red else '#000'}">{sign}</text>')
            first = samples[sign][0]
            shapes.append(table.traced(first, left + LETTER_ROOM, middle - first.mask.shape[0] * scale / 2, scale))
            across = left + LETTER_ROOM + drawing_room
            for sample in samples[sign]:
                shapes.append(table.picture(sample, across, middle - sample.mask.shape[0] * scale / 2, scale))
                across += sample.mask.shape[1] * scale + GAP
            shapes.append(f'<text x="{right - ALSO_ROOM}" y="{middle + 1:.2f}" text-anchor="end" font-family="DejaVu Sans" font-size="2.6" fill="#333">{seen[sign]}×</text>')
            if sign in side:
                shapes.append(f'<text x="{right}" y="{middle + 1.2:.2f}" text-anchor="end" font-family="DejaVu Sans Mono" font-weight="bold" font-size="3.2" fill="{ARROW_OWN.get(sign, ARROW) if red else ARROW}">{side[sign]}</text>')
            top += high
        shapes.append(f'<line x1="{left}" y1="{top:.2f}" x2="{right}" y2="{top:.2f}" stroke="#999" stroke-width="0.15"/>')

    heads = "".join(f'<marker id="head{colour[1:]}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0L10,5L0,10z" fill="{colour}"/></marker>' for colour in {ARROW, *ARROW_OWN.values()})
    shapes.append(f"<defs>{heads}</defs>")
    arriving: dict[str, int] = {}
    for sign, targets in TARGETS.items() if red else ():
        for target in targets:
            arriving[target] = arriving.get(target, 0) + 1
    landed: dict[str, int] = {}
    for sign, targets in TARGETS.items() if red else ():
        for target in targets:
            spread = (landed.get(target, 0) - (arriving[target] - 1) / 2) * 1.6
            landed[target] = landed.get(target, 0) + 1
            start = (LEFT + WIDE + between - 1, middles[sign])
            end = (LEFT + WIDE + 2, middles[target] + spread)
            pull = between * 0.55
            colour = ARROW_OWN.get(sign, ARROW)
            shapes.append(f'<path d="M{start[0]:.2f},{start[1]:.2f} C{start[0] - pull:.2f},{start[1]:.2f} {end[0] + pull:.2f},{end[1]:.2f} {end[0]:.2f},{end[1]:.2f}" fill="none" stroke="{colour}" stroke-width="0.35" marker-end="url(#head{colour[1:]})"/>')

    if red:
        notes = (
            "One scale for the whole table. The drawing is the first sample traced. \"in ZL\": how often the Zandbergen–Landini transcription writes the sign.",
            "In red: letters of EVA that are not signs of the script on the scan, and what they are in REVA, the arrow to the sign (z: undecided). Signs ZL writes only as numbers are left out.",
        )
    else:
        notes = (
            "One scale for the whole table. The drawing is the first sample traced. \"in ZL\": how often the Zandbergen–Landini transcription writes the sign.",
            "\"ZL also\": rare letters of ZL that are this sign on the scan. ZL's u is the ending an or in. Signs ZL writes only as numbers are left out.",
        )
    shapes += [f'<text x="{LEFT}" y="{height - 6 + 3.2 * line}" font-family="DejaVu Sans" font-size="2.3" fill="#333">{note}</text>' for line, note in enumerate(notes)]
    return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{width}mm" height="{height}mm" viewBox="0 0 {width} {height}">' + "".join(shapes) + "</svg>"


if __name__ == "__main__":
    main()
