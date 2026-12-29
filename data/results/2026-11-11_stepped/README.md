# A fixed step of a disc at `ch` inside a word (11 Nov 2026)

```toml
name = "stepped"
date = 2026-11-11
what = "A word with `ch` or `sh` inside as two sections (before the sign and after it, the sign itself is not written from the wheel), each at its own position, and between them one disc turns by a step equal for all words. For each disc the number of words written at each turn (grid in half degrees)."
question = "Does one disc move by a fixed step at `ch` inside a word?"
measure = "The most words written by one turn, for each of the three discs."
null = "By the same code: the second sections dealt anew among the words, 20 draws, each draw with its best turn."
control = "Planted text no. `tests/analysis/test_line_ways.py`, `tests/box/wheel/test_ways.py` (`steps` on line 5 of f66r)."
script = "scripts/analysis/kolo/line_ways.py stepped"
commit = "4e17b3f2"
verdict = "undecided: this form does not see a fixed step (the curve is flat, almost every turn writes almost the same)"
result = "221 words on four pages. At most two pieces per section: the best turn writes 175 words, the best turn of the draws 167.2 (161 to 173); the six best turns 172 to 175 and lie anywhere around the circle. One piece per section: 87 to 88 words at every turn, draws 96."
facts = ["I309"]
data_in_git = true
filled = "by hand (the wheel agent, 11 Nov 2026)"
```

Only the pages in his reading: f66r, f58r, f49v, f85r1.

## What emerged

- The curve over the turn is flat: no turn stands out, the best ones are scattered all around the circle (+140°, +97°, −106°, −37°).
- With one piece per section, two pieces bind at most two mutual positions and the third disc absorbs every step; with two and three pieces per section there are so many ways that almost everything is written at anything.
- The text is above the draws evenly at all turns (by about 12 words), not at one. I read it as a property of pairs of sections (in a real word both sections are short at the same time), not as a step.

## What it does not say

- That there is no step. The shape "two sections, each of pieces at one position, a wheel of three free discs" has no way to show it. A step would be visible if both sections bound the same pair of discs, or if the position were determined by something else (a mark on a sign).
- `ways.steps` reads the step from each mutual position separately, so it lets through somewhat more than is exact.

## Printouts

- `stepped_ch_sh_two_pieces_four_pages_run.txt`, `stepped_ch_sh_one_piece_four_pages_run.txt`
