"""Show how the first input letter in I555 moves the discs and becomes a written word.

Replay row one of arrows_trace.tsv on the spoke inventory used by arrows.py.
Check the spelling and the position carried into row two. No fit or null model
is performed here. The equal angular steps belong to the demonstration copy.

Run from data/: PYTHONPATH=../scripts python ../scripts/figures/astra_two_discs_anim.py
"""

from __future__ import annotations

import csv
from dataclasses import dataclass
from itertools import pairwise
from xml.sax.saxutils import escape

from box.plaintext.latin17 import LETTERS17
from box.sources import paths, wheel
from box.wheel import cut, two_discs

TRACE = paths.DATA / "results/2026-12-16_return/arrows_trace.tsv"
PICTURE = paths.ROOT / "images/stroje/astra_two_discs_anim.svg"
PAPER, INK, RULE = "#fbf8f0", "#142f37", "#c5ccc1"
TEAL, AMBER, OCHRE, RED = "#125956", "#f6bc60", "#934415", "#c23c25"
# Percentages of one loop. A held final position is followed by a cut to the start.
TURN, OUTER, INNER, RETURN, HOLD = 10, 32, 48, 62, 83
DURATION = 16


@dataclass(frozen=True)
class Stroke:
    letter: str
    start: int
    home: int
    selected: int
    after: int
    ring: int
    first: str
    second: str

    @property
    def clicks(self) -> int:
        return (self.home - self.selected) % wheel.ROW_ITEMS

    @property
    def angle(self) -> float:
        return self.clicks * wheel.CLICK


def position(start: int, clicks: int) -> int:
    """A clockwise step brings the preceding spoke under the fixed pointer."""
    return (start - 1 - clicks) % wheel.ROW_ITEMS + 1


def first_stroke() -> Stroke:
    with TRACE.open(encoding="utf-8", newline="") as stream:
        trace = csv.DictReader(stream, delimiter="\t")
        row, following = next(trace), next(trace)

    # Same atoms as opposed.discs("unit"), used by I555. The Latin key overlays ring 2.
    discs = two_discs.Discs(
        {r: cut.ring_atoms(r, cut.SIGN if r == wheel.ROW_RING else cut.UNIT) for r in cut.ROUND_RINGS}
    )
    inventory = discs.standing(0)
    home = [i for i, sign in enumerate(discs.row, 1) if sign == "y"][1]
    selected, after, ring = (int(row[k]) for k in ("selected", "after", "ring"))
    outer = inventory.on_spoke(after - 1)[1]
    inner = inventory.on_spoke(selected - 1)
    if outer is None or inner[ring] is None or inner[4] is not None or row["arrow"] != "0":
        raise ValueError("The opening stroke no longer reads ring 1 and an unmarked ring 3 with ring 4 empty.")
    s = Stroke(
        row["letter"], int(row["state"]), home, selected, after, ring, "".join(outer.signs), "".join(inner[ring].signs)
    )
    if (
        row["step"] != "1"
        or LETTERS17[(s.selected - 1) % wheel.ROW_PLACES] != s.letter
        or position(s.start, s.clicks) != s.after
        or s.first + s.second != row["word"]
        or s.after != int(following["state"])
    ):
        raise ValueError("The spoke inventory, input or carried position disagrees with the I555 trace.")
    return s


def motion(s: Stroke) -> str:
    """Clock the two number strips and the two discs from the same step count."""
    rules = []

    def animate(name: str, keys: str, timing: str = "linear") -> None:
        rules.append(f"@keyframes {name}{{{keys}}}.{name}{{animation:{name} {DURATION}s {timing} infinite}}")

    for part, action, amount, unit in (
        ("disc", "rotate", s.angle, "deg"),
        ("counter", "translateY", -60 * s.clicks, "px"),
        ("upright", "rotate", -s.angle, "deg"),
    ):
        initial = f"{{transform:{action}(0{unit})}}"
        final = f"{{transform:{action}({round(amount, 5)}{unit})}}"
        start = f"0%,{TURN}%{initial}{OUTER}%,"
        steps = f"steps({s.clicks},end)"
        if part != "upright":
            animate(part + "-outer", start + "100%" + final, steps)
        animate(part + "-inner", start + f"{RETURN}%{final}{HOLD}%,100%{initial}", steps)

    def show(name: str, begin: float, end: float = 100) -> None:
        keys = "0%{opacity:0}" if begin else ""
        keys += f"{begin:g}%{{opacity:1}}"
        if end < 100:
            keys += f"{end:g}%,100%{{opacity:0}}"
        else:
            keys += "100%{opacity:1}"
        animate(name, keys, "step-end")

    phases = (0, TURN, OUTER, INNER, RETURN, HOLD, 100)
    for i, (start, end) in enumerate(pairwise(phases), 1):
        show(f"phase{i}", start, end)
    show("reading", OUTER, RETURN)
    show("outer-ink", OUTER)
    show("inner-ink", INNER, RETURN)
    show("wait-outer", 0, OUTER)
    animate("wait-inner", f"0%{{opacity:1}}{INNER}%{{opacity:0}}{RETURN}%,100%{{opacity:1}}", "step-end")
    for n, (start, end, word) in enumerate(((OUTER, INNER, s.first), (INNER, RETURN, s.second))):
        for i in range(len(word)):
            show(f"write{n}-{i}", start + 2 + i * (end - start - 3) / len(word))
    animate("scene", "0%,100%{opacity:0}2%,97%{opacity:1}")
    return "<style>@media (prefers-reduced-motion:no-preference){\n" + "\n".join(rules) + "\n}</style>"


def dial_marks() -> str:
    """Repeat one quarter of seventeen paired graduation marks."""
    ticks = [[], []]
    for i in range(wheel.ROW_PLACES):
        length = 17 if i == 0 else 10 if i % 4 == 0 else 6
        for series, radius in zip(ticks, (151, 103)):
            series.append(f'<path transform="rotate({i * wheel.CLICK:.5f})" d="M0 -{radius}v{length}"/>')
    groups = []
    for name, marks in zip(("outer", "inner"), ticks):
        quarters = "".join(
            f'<use xlink:href="#{name}-quarter" transform="rotate({i * wheel.CLICK:g})"/>'
            for i in range(0, wheel.ROW_ITEMS, wheel.ROW_PLACES)
        )
        groups.append(f'<g id="{name}-quarter">{"".join(marks)}</g><g id="{name}-ticks">{quarters}</g>')
    return "<defs>" + "".join(groups) + "</defs>"


def dial(s: Stroke) -> str:
    # Plain SVG viewers and reduced motion show the complete contact frame.
    angle = f"{s.angle:.5f}"
    return f"""
<g transform="translate(193 265)" stroke-linecap="round">
  <circle r="159" fill="none" stroke="{RULE}"/>
  <g class="disc-outer" transform="rotate({angle})">
    <circle r="155" fill="{TEAL}" stroke="#0a4644" stroke-width="2"/>
    <use xlink:href="#outer-ticks" stroke="#bce0d4" stroke-width="2"/>
    <circle cy="-126" r="8" fill="white"/>
    <circle r="9" transform="rotate(-{angle})" cy="-126" fill="none" stroke="#ffedbc" stroke-width="3"/>
  </g>
  <g class="disc-inner" transform="rotate({angle})">
    <circle r="108" fill="{AMBER}" stroke="{PAPER}" stroke-width="3"/>
    <use xlink:href="#inner-ticks" stroke="{OCHRE}" stroke-width="1.8"/>
    <circle cy="-76" r="8" fill="{INK}"/>
    <g transform="rotate(-{angle}) translate(0 -76) rotate({angle})">
      <circle r="17" fill="{RED}" stroke="{PAPER}" stroke-width="2"/>
      <g class="upright-inner" transform="rotate(-{angle})">
        <text y="9" font-size="29" font-family="Georgia,serif" text-anchor="middle" fill="white">{s.letter}</text>
      </g>
    </g>
  </g>
  <circle r="55" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>
  <circle r="45" fill="none" stroke="{RULE}" stroke-width="1.5"/>
  <circle r="17" fill="{INK}"/><path d="M-7 0H7" stroke="{AMBER}" stroke-width="4"/>
  <g class="phase2" opacity="0" fill="{TEAL}">
    <path d="M-30 20A36 36 0 1 1 34 12" fill="none" stroke="{TEAL}" stroke-width="5"/>
    <path d="M23 6L46 13L29 24Z"/>
  </g>
  <g class="phase5" opacity="0" fill="{OCHRE}">
    <path d="M30 20A36 36 0 1 0-34 12" fill="none" stroke="{OCHRE}" stroke-width="5"/>
    <path d="M-23 6L-46 13L-29 24Z"/>
  </g>
  <path d="M-13 -179H13L0 -156Z" fill="{RED}"/>
  <path d="M0 -156V-140" stroke="{PAPER}" stroke-width="5"/>
  <path d="M0 -156V-140" stroke="{RED}" stroke-width="2.5"/>
  <g class="reading">
    <path d="M0 -151V-96" stroke="#fff9de" stroke-width="5"/>
    <path d="M0 -151V-96" stroke="{RED}" stroke-width="2.5"/>
    <circle cy="-126" r="9" fill="{PAPER}"/><circle cy="-126" r="6" fill="{RED}"/>
  </g>
  <circle class="phase3" opacity="0" cy="-126" r="18" fill="none" stroke="#ffdf84" stroke-width="4"/>
  <circle class="phase4" cy="-76" r="21" fill="none" stroke="{RED}" stroke-width="3"/>
</g>"""


def counter(s: Stroke, outer: bool) -> str:
    part, start, y, paper, ink = ("outer", s.start, 111, TEAL, "white") if outer else ("inner", s.home, 184, AMBER, INK)
    strip = "".join(f'<text y="{45 + 60*i}">{position(start,i)}</text>' for i in range(s.clicks + 1))
    return f"""
<g transform="translate(390 {y})" fill="{ink}">
  <rect width="352" height="60" rx="8" fill="{paper}"/>
  <circle cx="27" cy="30" r="7"/>
  <text x="52" y="38" font-size="23" letter-spacing="1.6">{part.upper()}</text>
  <g transform="translate(290 0)" clip-path="url(#slot)" text-anchor="middle" font-size="42">
    <g class="counter-{part}" transform="translate(0 {-60*s.clicks})">{strip}</g>
  </g>
</g>"""


def readout(s: Stroke) -> str:
    lines = []
    letters = []
    x = 392
    for part, (name, ring, word, color, y) in enumerate(
        (("outer", 1, s.first, TEAL, 306), ("inner", s.ring, s.second, OCHRE, 379))
    ):
        lines.append(f"""
<g fill="{color}">
  <text x="392" y="{y}" font-size="25">Ring {ring}</text>
  <path class="wait-{name}" opacity="0" d="M683 {y-9}h35" stroke="{RULE}" stroke-width="4"/>
  <text class="{name}-ink" x="723" y="{y}" font-family="monospace" font-size="36" text-anchor="end">{word}</text>
  <path class="phase{3+part}" opacity="{part}" d="M392 {y+17}H740" stroke="{color}" stroke-width="3"/>
</g>""")
        for i, char in enumerate(word):
            letters.append(f'<text class="write{part}-{i}" x="{x}" y="513" fill="{color}">{escape(char)}</text>')
            x += 31
    return "".join(lines) + f"""
<path d="M33 441H745" stroke="{RULE}" stroke-width="2"/>
<text x="36" y="502" font-size="21" letter-spacing="1">INPUT</text>
<text x="156" y="513" font-family="Georgia,serif" font-size="55" fill="{RED}">{s.letter}</text>
<path d="M217 494H344M327 481L344 494L327 507" fill="none" stroke="{INK}" stroke-width="3"/>
<g font-family="monospace" font-size="50">{"".join(letters)}</g>"""


def picture(s: Stroke) -> str:
    captions = (
        "Set the starting marks",
        f"Turn both discs to {s.letter}",
        "Copy ring 1",
        f"Ring 4 is empty. Copy ring {s.ring}.",
        "Return the inner disc",
        f"Keep {s.after} for the next letter",
    )
    titles = "".join(f"""
<g class="phase{i}" opacity="{int(i==4)}">
  <circle cx="49" cy="40" r="21" fill="{INK}"/>
  <text x="49" y="48" font-size="24" text-anchor="middle" fill="white">{i}</text>
  <text x="89" y="51" font-size="30">{caption}</text>
</g>""" for i, caption in enumerate(captions, 1))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
 width="780" height="548" viewBox="0 0 780 548" role="img" aria-labelledby="title description">
<title id="title">Writing {s.letter} with two discs</title>
<desc id="description">Start at outer {s.start}, inner {s.home}. Turn both clockwise by {s.clicks} places.
At the pointer, outer {s.after} gives {s.first}, inner {s.selected} gives {s.second}.
Write {s.first}{s.second}. Return only the inner disc to {s.home}. Keep outer {s.after}.</desc>
{motion(s)}
{dial_marks()}
<defs><clipPath id="slot"><rect x="-60" width="120" height="60"/></clipPath></defs>
<rect width="780" height="548" fill="{PAPER}"/>
<g class="scene" font-family="DejaVu Sans, sans-serif" font-weight="bold" fill="{INK}">
<text x="743" y="47" text-anchor="end" font-size="18" fill="{TEAL}">I555 · MODEL</text>
<path d="M33 75H745" stroke="{RULE}" stroke-width="2"/>
{titles}
{dial(s)}
{counter(s, True)}
{counter(s, False)}
{readout(s)}
</g>
</svg>
"""


def main() -> None:
    svg = picture(first_stroke())
    PICTURE.write_text(svg, encoding="utf-8")
    print(f"{PICTURE.name} ({len(svg.encode('utf-8')):,} bytes)")


if __name__ == "__main__":
    main()
