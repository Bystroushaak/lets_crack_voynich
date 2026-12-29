# `ch` inside a word: the word is written only when it is left out (11 Nov 2026)

```toml
name = "left_out"
date = 2026-11-11
what = "For each sign separately, the words that have it inside (not first, not last, without bench): how many are written whole, how many with that sign left out (the rest as one word), how many as two sections at one position, how many with that sign read as something else."
question = "Is `ch` (and `sh`) inside a word a piece copied from the wheel like the other signs, or something added to an ordinary word of the wheel?"
measure = "Share of written words before the sign is left out and after it; `ch` and `sh` against the other signs by the same code."
null = "None drawn. The yardstick is the other signs (`k`, `t`, `e`, `o`, `d`, `l`, `a`, `r`) counted the same way: a shorter word is written more easily for every sign."
control = "Planted text no. `tests/analysis/test_line_ways.py` (`describe_left_out`)."
script = "scripts/analysis/kolo/line_ways.py left_out"
commit = "4e17b3f2"
verdict = "`ch` and `sh` inside a word do not behave as a copied sign: without them the rest is an ordinary word of the wheel (reading with a comparison, without a drawn null and without a planted check)"
result = "Four pages, `12|3|4`, wiring 1,2,2,0: of 164 words with `ch` inside, 65 (40 %) are written whole, 123 (75 %) without `ch`. `sh`: 23 of 58 (40 %) and 39 (67 %). Other signs: `k` 66 → 70 %, `t` 67 → 69 %, `e` 66 → 72 %, `o` 62 → 60 %, `d` 64 → 72 %, `l` 56 → 67 %, `a` 79 → 72 %. `ch` read as `ee` writes 29 %, as `e` 59 %. The same picture without f66r, with the wiring 2,2,2,0 and under `1|23|4`."
facts = ["I308"]
data_in_git = true
filled = "by hand (the wheel agent, 11 Nov 2026)"
```

Only the pages in his reading: f66r, f58r, f49v, f85r1.

## Result

Share of written words: whole word → with that sign left out.

| sign inside | words | `12|3|4` 1,2,2,0 | without f66r | wiring 2,2,2,0 | `1|23|4` 2,2,0,1, both sides |
|---|---|---|---|---|---|
| `ch` | 164 | 40 → 75 % | 38 → 75 % | 33 → 66 % | 49 → 79 % |
| `sh` | 58 | 40 → 67 % | 41 → 66 % | 28 → 69 % | 43 → 71 % |
| `k` | 237 | 66 → 70 % | 59 → 65 % | 58 → 66 % | 68 → 72 % |
| `t` | 162 | 67 → 69 % | 65 → 68 % | 59 → 65 % | 70 → 75 % |
| `e` | 355 | 66 → 72 % | 59 → 68 % | 61 → 66 % | 71 → 77 % |
| `o` | 420 | 62 → 60 % | 56 → 60 % | 54 → 55 % | 64 → 63 % |
| `d` | 289 | 64 → 72 % | 58 → 71 % | 54 → 69 % | 66 → 75 % |
| `l` | 174 | 56 → 67 % | 54 → 66 % | 45 → 56 % | 55 → 72 % |
| `a` | 441 | 79 → 72 % | 78 → 72 % | 72 → 69 % | 81 → 75 % |

- For `ch` and `sh` the gain is 25 to 41 percentage points, for the other signs at most 17, and for `o` and `a` nothing or a loss.
- After `ch` is left out, the rest is as well writable as words without `k`, `e` or `d` (around 70 %): it is an ordinary word of the wheel.

Inner `ch` read otherwise (`12|3|4`, 1,2,2,0, 164 words): left out 75 %, as `e` 59 %, as `o` 45 %, as `k` 43 %, as `y` 40 %, as itself 40 %, as `ee` 29 %.

## Illustration on words

Words that are written only without `ch` (56 distinct, 66 in the text): `qok[ch]dy` 4×, `chot[ch]y` 3×, `chok[ch]y` 3×, `chek[ch]y` 2×, `d[ch]eol` 2×, `ok[ch]dy` 2×, further `ok[ch]ody`, `ke[ch]ody`, `yk[ch]dy`, `otal[ch]al`, `d[ch]ol`, `qot[ch]y`, `op[ch]dy`, `dor[ch]dy`, `lk[ch]edy`. The rest is each time a word of the kind the wheel writes commonly: `qokdy`, `okdy`, `okody`, `otalal`, `dol`, `qoty`, `opdy`.

## What it says (the wheel agent's reading)

- `ch` inside a word is not a piece copied from the wheel together with its surroundings. It is something added to an ordinary word of the wheel, just like the bench gallows (`ckh`, `cth`), which is the same glyph with an inserted sign.
- The old reading `ch` = `ee` does not explain it: with it the fewest words are written.
- Taken together: `ch`, `sh`, `q` and the bench are signs that the text writes often and the wheel does not offer them as single signs. The row of seventeen, conversely, has six special signs (`v`, `x`, 169v, 170, 171, 172) that the text never writes.

## What it does not say

- That `ch` is an instruction. It says only that the word around it is ordinary; what `ch` means does not follow from it.
- In part it is the same as "the wheel has `ch` in seven places": a sign that is rare on the wheel is written worse and leaving it out helps more. New is that the rest after leaving it out is an ordinary word and that neither `ee` nor another sign replaces it.
- Where the wheel moves at `ch`: `../2026-11-11_stepped/` did not show a fixed step.
- I do not change the decision of 1 Nov (`ch` and `sh` are signs of the wheel); the reading of the text stands.

## Hypothesis onward (the wheel agent)

The text has seven glyphs that the wheel does not give as single signs (`q`, `ch`, `sh`, four benches), and the row has six special signs that the text does not write. If the scribe does not write a special sign under the mark in its shape but as `ch`, `sh` or `q`, then a word with `ch` is written at the position where the mark lies on a special sign. It can be tried geometrically: read a special sign of the row as `ch` and see which of the never-written words get written and whether it is always the same special sign.

## Printouts

- `left_out_four_pages_run.txt`, `left_out_without_f66r_run.txt`, `left_out_four_pages_wiring_2220_run.txt`, `left_out_four_pages_1_23_4_both_run.txt`
