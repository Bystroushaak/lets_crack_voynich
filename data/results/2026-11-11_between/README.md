# A piece from the middle of an item between two marks (11 Nov 2026)

```toml
name = "between"
date = 2026-11-11
what = "The ways solver (a word of one to three pieces at one position of the wheel `12|3|4`) got a fourth kind of piece: what lies on the ring between the marks of the two other discs, i.e. a piece from the middle of an item. The sign under the mark is skipped. Alongside it stay the whole item, the start up to the mark and the end from the mark, according to the wiring."
question = "Do the words that the wheel cannot write at one position (mainly those with `ch` inside) lack a piece from the middle of an item?"
measure = "Row members without a way and breaks inside lines for each of the 16 wirings, with and without the piece between the marks; words with `ch`, `sh`, `k`, `t`, `e` inside written at one position."
null = "None drawn. The same solver is compared with and without the piece."
control = "Planted text no. `tests/box/wheel/test_ways.py`: at the position of a way the piece lies between both lines of the real wheel and the position is fully determined."
script = "scripts/analysis/kolo/line_ways.py wirings|taken --between, modules scripts/box/wheel/knife.py (spans, middles, Between), scripts/box/wheel/ways.py (Wired between)"
commit = "06804647"
verdict = "no for this form (without null and plant): a piece from the middle at one position adds almost nothing"
result = "f66r, f58r, f49v, f85r1 in his reading, 1,175 row members. Wiring 1,2,2,0: without a way 257 → 252, breaks 454 → 447. Words with `ch` inside written at one position: 65 → 67 of 164. A bare `ch` can be taken from 11 places instead of one, but a piece between two marks holds the whole wheel and the rest of the word does not fit that position."
facts = ["I310"]
data_in_git = true
filled = "by hand (the wheel agent, 11 Nov 2026)"
```

Script `scripts/analysis/kolo/line_ways.py` with the switch `--between`. Only the pages in his reading: f66r, f58r, f49v, f85r1.

## Question

`../2026-11-11_taken/` showed the limit of the solver: from an item it can do the whole item, the start up to the mark and the end from the mark. A `ch` alone from the middle of `tchor`, `pchchy`, `ofchey`, `soefchees` it cannot. A wheel of three discs has over every ring the marks of two other discs; what lies between them is a piece from the middle. Are `qokchdy`, `okchdy`, `chotchy` written with it?

## Result: ne

- `qokchdy`, `okchdy`, `chotchy`, `chokchy`, `dchol`, `otalchal` are not written at one position even with a piece from the middle.
- Words with a sign inside written at one position, without the piece → with the piece: `ch` 65 → 67 of 164, `sh` 23 → 23 of 58, `k` 156 → 156 of 237, `t` 108 → 109 of 162, `e` 233 → 236 of 355.
- Line 5 of f66r does not change: `qokeeody` and `qokeody` still have a single way.

Row members without a way and breaks inside lines, without the piece → with the piece (1,175 members, rule "skip"):

| wiring | without a way | break |
|---|---|---|
| 1,1,0,0 | 377 → 345 | 592 → 560 |
| 1,1,0,1 | 377 → 352 | 572 → 550 |
| 1,1,2,0 | 256 → 254 | 455 → 453 |
| 1,1,2,1 | 294 → 290 | 487 → 484 |
| 1,2,0,0 | 360 → 352 | 581 → 566 |
| 1,2,0,1 | 336 → 319 | 535 → 511 |
| 1,2,2,0 | 257 → 252 | 454 → 447 |
| 1,2,2,1 | 285 → 278 | 482 → 477 |
| 2,1,0,0 | 309 → 299 | 548 → 534 |
| 2,1,0,1 | 266 → 256 | 485 → 477 |
| 2,1,2,0 | 283 → 275 | 489 → 477 |
| 2,1,2,1 | 283 → 274 | 485 → 477 |
| 2,2,0,0 | 306 → 304 | 544 → 539 |
| 2,2,0,1 | 256 → 253 | 473 → 469 |
| 2,2,2,0 | 306 → 306 | 501 → 497 |
| 2,2,2,1 | 294 → 290 | 485 → 481 |

## What it says

- **A piece from the middle is not what is missing.** Two cuts on one item determine both mutual positions of the ring, i.e. the whole wheel. The other pieces of the word must then lie under their marks in exactly that one position, and that almost never works out.
- **The shape "all pieces of the word at one position of the wheel" has a floor at around a fifth of the words** and neither the layout, the rule, the wiring (`../2026-11-11_layouts/`) nor another kind of piece moves it. Words with `ch` inside lie under it most often.

## Hypothesis onward (the wheel agent)

The word is not written at one position: the wheel moves inside the word (RemoteFox 10 Nov: "i would rather expect 2-4" settings per word). A free turn writes everything (`../2026-11-11_taken/`), so the movement must be tied to something. The nearest human shape: after copying a piece, the mark moves to the sign the scribe has just written (or is about to write), and the next piece is copied from that position. That is an autokey inside the word; between words it did not work out (`../2026-11-11_autokey/`), inside the word it has not been tried.

## What it does not say

- There is neither a drawn null nor a planted check.
- One layout and the rule "skip"; there is one mark per disc (where it stands on the disc does not matter for one piece, but it does for a piece between two marks).
- A piece between marks on two different items (across a space) is not here.

## Printouts

- `wirings_skip_four_pages_run.txt`, `wirings_between_skip_four_pages_run.txt`
- `taken_between_four_pages_run.txt`
