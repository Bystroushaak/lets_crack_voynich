# Which layouts and wirings of the wheel write line 5 and the pages (11 Nov 2026)

```toml
name = "layouts"
date = 2026-11-11
what = "The same solver (a word of one to three pieces at one position of the wheel, at most one disc turns between neighbouring words) under every layout of the three-disc wheel (`1|2|34`, `1|23|4`, `12|3|4`), each of the five rules for the sign under the mark and each of the 16 wirings: 240 combinations."
question = "Do the negative results so far rest on the assumption `12|3|4` and on the wiring? Does line 5 of f66r select as a fixed point a layout that then holds better elsewhere too?"
measure = "For each combination the number of words without a way and the number of breaks of the row inside lines; on line 5 of f66r, on four pages and without f66r."
null = "None drawn. The combinations are compared with each other; a combination selected by one line is verified on the other lines."
control = "Planted text no. `tests/analysis/test_line_ways.py` (the layout printout agrees with the reading of the line)."
script = "scripts/analysis/kolo/line_ways.py layouts"
commit = "e8cc66cb"
verdict = "neither the layout nor the wiring causes the negative results; line 5 does not select the layout (reading, without null)"
result = "f66r, f58r, f49v, f85r1 in his reading, 1,175 row members. The best combination of each layout leaves 223 (`1|2|34`), 230 (`1|23|4`) and 233 (`12|3|4`) members without a way and the row breaks in 394 to 414 places. The whole of line 5 of f66r without a break is written by 6 combinations of 240; four of them are among the worst on the pages."
facts = ["I307"]
data_in_git = true
filled = "by hand (the wheel agent, 11 Nov 2026)"
```

Script `scripts/analysis/kolo/line_ways.py layouts`. Only the pages in his reading: f66r, f58r, f49v, f85r1.

## Question

All the negative measurements of 10 and 11 Nov (two discs held per line, heads `q` / `ch`, `q` as an instruction, autokey) assumed the wheel `12|3|4` and mostly the wiring 1,2,2,0. Both are an assumption of the solver, not RemoteFox's word (10 Nov: "i dont know which discs are split"). If it were wrong, correct hypotheses would be struck out on the wrong wheel.

Line 5 of f66r (`qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary`) is the only place where several words have a single way on their own. Does it select the layout?

## Line 5 of f66r

- All eight words have a way under 116 combinations of 240.
- The whole line without a break is written by 6 combinations:

| layout | sign under the mark | wiring | ways before → after striking |
|---|---|---|---|
| `1|23|4` | before | 1,2,0,1 | 39 → 16 |
| `1|23|4` | where there is more of it | 1,2,0,1 | 44 → 15 |
| `1|23|4` | both sides | 1,0,0,1 | 59 → 20 |
| `1|23|4` | both sides | 1,2,0,1 | 61 → 26 |
| `1|23|4` | both sides | 2,2,0,1 | 92 → 38 |
| `12|3|4` | both sides | 1,2,2,0 | 96 → 32 |

- The default so far (`12|3|4`, skip, 1,2,2,0) writes all eight words, but the row breaks once.
- `1|2|34` does not write the line without a break under any wiring and rule.

## Four pages and without f66r

Row members without a way | breaks inside lines, the best combination of each layout (always the rule "both sides"):

| layout | four pages (1,175 members) | without f66r (873 members) |
|---|---|---|
| `1|2|34` (wiring 1,2,0,1) | 223 \| 394 | 185 \| 313 |
| `1|23|4` (wiring 2,2,0,1) | 230 \| 400 | 190 \| 317 |
| `12|3|4` (wiring 1,2,2,0) | 233 \| 414 | 193 \| 324 |

Average over the 16 wirings, four pages, members without a way by rule (before / after / where there is more of it / both / skip):

| layout | before | after | more | both | skip |
|---|---|---|---|---|---|
| `1|2|34` | 349.8 | 345.8 | 343.5 | 288.2 | 323.2 |
| `1|23|4` | 323.2 | 320.8 | 318.9 | 268.8 | 298.2 |
| `12|3|4` | 322.6 | 323.8 | 319.4 | 271.1 | 302.8 |

Where on the pages the six combinations that wrote line 5 stand (rank of 240 by members without a way, four pages):

| combination | without a way | rank | breaks |
|---|---|---|---|
| `1|23|4` before 1,2,0,1 | 390 | 221st | 576 |
| `1|23|4` more 1,2,0,1 | 390 | 222nd | 572 |
| `1|23|4` both 1,0,0,1 | 313 | 140th | 477 |
| `1|23|4` both 1,2,0,1 | 314 | 141st | 480 |
| `1|23|4` both 2,2,0,1 | 230 | 2nd | 400 |
| `12|3|4` both 1,2,2,0 | 233 | 3rd | 414 |
| default so far `12|3|4` skip 1,2,2,0 | 257 | 25th | 454 |

## What it says

- **It does not rest on the layout.** In their best combination the three layouts differ by ten words of 1,175. Each leaves about a fifth of the words without a way and the row breaks in more than a third of the places.
- **The differences are made by freedom.** The rule "both sides" gives the most ways and writes the most; combinations with more ways have fewer words without a way. That is a property of the solver, not of the wheel.
- **Line 5 does not select the layout.** Of the six combinations that write it, four are among the worst on the pages. The two best are from different layouts and both are the loosest.
- The limit is therefore in the shape "all pieces of the word at one position, at most three pieces", not in which rings hold together.

## What it does not say

- A wheel of two and of four discs is not here (the solver is for three).
- There is no drawn null: it is a comparison of the combinations with each other.
- The wiring gives each ring one mark of one disc. Two marks per ring or a mark that changes are not here.

## Hypothesis onward (the wheel agent)

A fifth of the words without a way is nearly the same under every layout. Whether under all layouts they are the same words, it is a list of places where the scribe does something that the shape "pieces at one position" cannot do: more positions per word (his "2–4 settings"), or a sign that is not copied from the wheel. It can be computed by an intersection over the combinations.

## Printouts

- `layouts_f66r_line5_run.txt`: line 5 of f66r, 240 combinations.
- `layouts_four_pages_run.txt`, `layouts_without_f66r_run.txt`: the same over the pages.
