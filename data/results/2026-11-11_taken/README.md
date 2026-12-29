# Where `ch` inside a word comes from, when it is from the wheel (11 Nov 2026)

```toml
name = "taken"
date = 2026-11-11
what = "A sign inside a word is taken from the wheel like any other. For the words that the wheel `12|3|4` (wiring 1,2,2,0, the sign under the mark is skipped) does not write at one position, two sections are tried, each at its own position, with the wheel turned just before the sign or just after it. For each way it is read from which item of the wheel the piece with the sign is copied."
question = "When `ch` is taken from the wheel, from which places, and does the wheel move inside the word precisely at it?"
measure = "For each sign separately: words written at one position, with a turn only before the sign, only after it, both, neither; the items from which the piece with the sign is; the discs that make the turns themselves."
null = "None drawn. The yardstick is the other signs (`sh`, `k`, `t`, `e`, `o`, `d`, `l`, `a`) by the same code."
control = "Planted text no. `tests/box/wheel/test_ways.py` (`sources` against the wheel: `tch` is from `tchor`, a bare `ch` only from `chedaiin` and `chety`), `tests/analysis/test_line_ways.py`."
script = "scripts/analysis/kolo/line_ways.py taken, modules scripts/box/wheel/ways.py (sources, item), scripts/box/wheel/knife.py (cuts)"
commit = "ce507757"
verdict = "does not decide (reading, without null): two sections write almost every word at every sign; the place of the bare `ch` is determined by the limit of the solver, not by the scribe"
result = "f66r, f58r, f49v, f85r1 in his reading. `ch` inside: 164 words, at one position 65 (40 %), with one turn in the word another 93, none 6. The same for the yardsticks: `k` 73 of the remaining 81, `t` 49 of 54, `e` 106 of 122. Where the word is written at one position, `ch` can be copied in 60 of 65 words also with its neighbour (`tch` from `tchor`, `pch` and `chy` from `pchchy`, `che`/`ched` from `chety` and `chedaiin`, `chey` from `ofchey`)."
facts = ["I308"]
data_in_git = true
filled = "by hand (the wheel agent, 11 Nov 2026)"
```

Script `scripts/analysis/kolo/line_ways.py taken`, over `box.wheel.ways` (`Wired.sources`, `Wired.item`, `steps`). Only the pages in his reading: f66r, f58r, f49v, f85r1.

## Question

`../2026-11-11_left_out/` showed that a word with `ch` inside is written whole in 40 %, without `ch` in 75 %. The wheel agent read it as "`ch` is added, not copied". RemoteFox 11 Nov 17:13: "well, i dont know, they are on the wheel, so imho they are simply taken from the wheel no?" A second reading of the same number: `ch` is from the wheel, but from a different position than the rest of the word, the wheel moves inside the word. The wheel has `ch` in seven places of six items: `soefchees` and `pchchy` (ring 1), `ofchey`, `chedaiin`, `chety`, `tchor` (ring 3).

## Result

Words with the sign inside (not first, not last, without bench). At one position | of the remaining: turn only before the sign | only after it | both work | none:

| sign | words | one position | only before | only after | both | none | remaining written with a turn |
|---|---|---|---|---|---|---|---|
| `ch` | 164 | 65 (40 %) | 22 | 8 | 63 | 6 | 93 of 99 |
| `sh` | 58 | 23 (40 %) | 5 | 1 | 26 | 3 | 32 of 35 |
| `k` | 237 | 156 (66 %) | 10 | 20 | 43 | 8 | 73 of 81 |
| `t` | 162 | 108 (67 %) | 4 | 6 | 39 | 5 | 49 of 54 |
| `e` | 355 | 233 (66 %) | 9 | 20 | 77 | 16 | 106 of 122 |
| `o` | 420 | 260 (62 %) | 15 | 13 | 105 | 27 | 133 of 160 |
| `d` | 289 | 184 (64 %) | 35 | 2 | 48 | 20 | 85 of 105 |
| `l` | 174 | 97 (56 %) | 8 | 12 | 50 | 7 | 70 of 77 |
| `a` | 441 | 349 (79 %) | 25 | 3 | 42 | 22 | 70 of 92 |

Without f66r `ch`: 133 words, 51 (38 %) | 18 | 8 | 52 | 4.

Discs that make the turns before `ch` themselves: disc 0 for 75 words, disc 1 for 82, disc 2 for 65 of 85. None stands out.

## Where `ch` is from

- **Words written at one position (65):** `che` from `chety` 17, `tch` from `tchor` 17, bare `ch` from `chety` 17, `ched` from `chedaiin` 12, bare `ch` from `chedaiin` 12, `pch` from `pchchy` 10, `chey` from `ofchey` 9, `che` from `chedaiin` 7, `chy` from `pchchy` 7, `tcho` from `tchor` 5, `chor` from `tchor` 3, `ofch` from `ofchey` 2 (a word is counted for every possibility). Only a bare `ch` has 5 words of 65. `soefchees` gives nothing.
- **Words written with a turn before `ch` (85):** bare `ch` from `chety` 66 and from `chedaiin` 65, `che` 26, `chy` from `pchchy` 17, `ched` 9. For 41 words a bare `ch` is the only possibility.
- On words: `qok|chdy` 4×, `chot|chy` 3×, `chok|chy` 3×, `chek|chy` 2×, `d|cheol` 2×, `qot|chedy` 2×, `qot|chdy` 2×, `ok|chdy` 2×.

## What it says

- **Where the wheel writes a word at one position, `ch` can almost always be copied together with its surroundings** from five items (`tchor`, `pchchy`, `chety`, `chedaiin`, `ofchey`). That fits with `ch` being taken from the wheel.
- **It does not decide between the two readings.** One turn in the word writes 94 % of the remaining words with `ch`, but also 90 % with `k`, 91 % with `t` and 87 % with `e`. Two sections of three pieces each are a free shape: they write almost everything and determine nothing.
- **"A bare `ch` is from `chety` or `chedaiin`" is a limit of the solver, not a finding.** The solver can do the whole item, the start up to the mark and the end from the mark. A piece from the middle of an item it cannot, so it gets `ch` from `tchor`, `pchchy`, `ofchey` and `soefchees` only together with a neighbour. A bare `ch` is left to it only where an item begins with `ch`.

## Hypothesis onward (the wheel agent)

Words like `qokchdy`, `okchdy`, `chotchy` lack a piece from the middle of an item. A wheel of three discs can do it by itself: each ring lies between the marks of two other discs, and what is between two marks is a piece from the middle (`ch` from `tchor` between the mark on `t` and the mark on `o`). The solver today gives each ring a mark of one disc. With two marks per ring the position of the wheel would be determined fully (all three mutual positions), so more would be struck out, not fewer. To verify: earlier runs with a piece between two threads (up to 9 Nov) are from a time that is not trusted, and the knife does not have this kind of piece.

## What it does not say

- There is neither a drawn null nor a planted check.
- The cut is only just before the sign or just after it; a piece that holds the sign in the middle of an otherwise split section is not here.
- The "where from" counts add up all possible ways, not the one the scribe used.
- One wiring (1,2,2,0), one layout, the rule "skip".

## Printouts

- `taken_four_pages_run.txt`, `taken_without_f66r_run.txt`
