# A bench on crossing home in a hand-built 17-place codebook reads about half the B sample (I544)

```toml
date = 2026-12-16
name = "benchreader"
family = "astra"
what = "Test a mandatory crossing mark and two pointer updates on three hand-built bands."
question = "Can the same rule recover unknown-key Latin controls and account for B groups?"
measure = "Exact inverse, folded letters recovered, Latin log score, legal groups and intact segments."
null = "Carry the pointer after a bench and compare both fits to whole-word permutations."
control = "Paired RESET and CARRY plants, exhaustive inversion, two B panels and f66r.54."
script = "data/results/2026-12-16_benchreader/check.py"
verdict = "no"
result = "Eight of eight calibration wins. RESET accepts 11701 of 22782 local groups and CARRY 11700. Both fail the 90% screen."
facts = ["I544"]
scripts = ["scripts/box/wheel/bench_reader.py", "data/results/2026-12-16_benchreader/invert.py", "data/results/2026-12-16_benchreader/layout.py", "data/results/2026-12-16_benchreader/plant.py", "data/results/2026-12-16_benchreader/check.py", "data/results/2026-12-16_benchreader/conflicts.py"]
commit = "4a824cdc"
files = ["calibration.tsv", "check.txt", "conflicts.txt", "invert.txt", "words.tsv"]
data_in_git = true
filled = "16 Dec 2026"
```

**I built the three bands by hand.** A marked gallows records a crossing of home.
This particular codebook is reversible and fails as a general reader of the B panel.
The experiment cannot decide what a bench does on f57v. The strongest obstacle is
the spelling inventory. The two pointer updates disagree on the legality of just
one transcribed group. No manuscript key was fitted and no Latin was recovered from the book.

## How to use the proposed wheel

Draw 17 equal positions, starting at the first `o` of the second ring. Count positions
clockwise. Copy three stationary bands and pin a movable alphabet of 17 letters in
the middle. Index by ordinal marks, matching the first mark and counting the rest,
so half a place of drawing error need not change a choice. The three bands are
a proposed redrawing. They are **not** three inscriptions found on the page.

```
place    0  1  2  3  4   5    6     7   8  9   10   11   12  13    14 15  16
head     o  l  d  r  qo  ch   k     m   f  p   t    s    sh  aiin  y  e   a
middle   ef l  ek r  et  ch   k     ep  f  p   t    s    sh  ech   esh el  er
tail     o  al dy ar ody eody eeody am  or ol  aiin aiir ey  eey   y  edy eedy
```

The [reader](../../../scripts/box/wheel/bench_reader.py) uses `box.sources.wheel`
and short `box.wheel.programs` operations. Eleven head positions retain the first
quarter's entries. I put `p` from place 42 at 9 and substituted `qo ch sh aiin a`
at 4, 5, 12, 13 and 16. For instance `qo` comes from `qokar`, `ch` from the first
glyph of `chety`, `ody` from `karody`. I composed the other bands, including the
extra e's. Only the ingredient readings come from the device. Unlike the I539
single inventory, the output depends on the letter's role. The new component
supplies that role, the compulsory mark and the carrying inverse. The local
scripts only supply the test layout, controls and accounting.

1. Choose a secret order of the folded Latin alphabet `abcdefghilmnorstu`. Start
   at home on each uninterrupted segment. Put the **first letter of that order**
   against the pointer. Follow the moving alphabet clockwise to the desired letter.
2. Copy the stationary piece under it. A group of two to four letters uses one
   head, zero to two middles and one tail. Keep spaces. Move to the copied place.
3. If the walk crosses home and the piece ends in `k t p f`, write that sign
   as `ckh cth cph cfh` respectively. Keep any preceding `e`. Landing at home
   counts, staying there does not. In RESET move home after writing this mark.
   In CARRY leave the pointer at the copied place. Repeat even across a space.
4. To read, temporarily unwrap the marks. Look up the unique sequence of pieces.
   Place the first key letter at the incoming pointer, read the letter opposite
   each piece, check every required and forbidden mark and apply the same move.
   An invalid mark stops strict reading. No silent sign, free reset or filler.

Equivalently an input letter at key offset `x` sends pointer `s` to
`j = (s + x) mod 17`. Crossing means `j < s`. The inverse reads
`(j − s) mod 17`. These numbers describe the alignment. The scribe can do it
by matching signs. All 88,723 unmarked groups are distinct across lengths.
[Exhaustive enumeration](invert.txt) recovered the input and final pointer
for all 1,508,291 input and start combinations per mode. Induction extends
this to streams with known boundaries. Neither the original Latin spelling
before folding nor missing spaces can be uniquely recovered by this proof.

## Can a blind test tell the two programs apart?

The [criteria](criteria.md) were frozen in `773a53c4` before calibration.
The four paired Bacon excerpts follow the manuscript's segment sizes but use
random groups of two to four folded letters, cutting through Latin words.
In pair 54401 the secret order is `ofblnuhsmeacrdigt`. A star marks a
crossing that writes a bench. The moving alphabet is realigned at every step.

| Input | RESET path | Copy | CARRY path | Copy |
|---|---|---|---|---|
| in | 0 → 14 → 1 | yal | 0 → 14 → 1 | yal |
| cifi | 1 → 12 → 9* → home → 1 → 15 | shcphledy | 1 → 12 → 9* → 10 → 7 | shcphtam |
| tcui | 15 → 14 → 8* → home → 5 → 2 | ycfhchdy | 7 → 6* → 0* → 5 → 2 | ckhecfhchdy |

For example, `i` in `cifi` takes the pointer from 12 through home to 9.
The scribe writes `cph`. Now `f` is one place from the key start. RESET
copies `l` at 1 and CARRY copies `t` at 10.

The [eight correct fits](calibration.tsv) recovered **100% of folded letters**
without the key. Each beat the other fit and all six word-shuffled fits for that
ciphertext on the battery's Latin log score. Both writers passed 4 of 4, above
the required 3. The wrong reader incurred 6–15 illegal marks per text. For this
comparison alone it followed observed marks despite errors so it could score the
same number of letters. One wrong fit still recovered over 90% of letters. A
good language score alone would be a weak way to identify this operation.
These are positive controls on the chosen programs, with just three null draws
per fit. No significance level or power on natural manuscript groups follows.

## What breaks on the book

First, `ain` and `air` are missing. As a **post hoc diagnostic** only, changing
those strings to `aiin` and `aiir` would give 571 and 634 otherwise unparseable
groups a split. Of these 527 and 591 would also pass both local mark checks
with their original incoming conditions. The measured text stays unchanged.
Even isolated `ol`, `ar` and `aiin` fail because they need a head as well as a tail.
A codebook that treats a whole sign as a possible group could behave differently.

The [G9 sample](../2026-12-15_g9control/eva.tsv) retains its two B panels,
line breaks and internal cuts. See [the layout](layout.py) for exclusions.
The local score gives the reader the previous tail even after a marking failure.
After an unsplittable group it grants any incoming place for that group’s successor.
Strict segments start at home and fail at the first error.

| Measure | Panel 0 | Panel 1 |
|---|---:|---:|
| Groups | 11,346 | 11,436 |
| Have a split ignoring marks | 6,506 | 6,584 |
| Local RESET | 5,800 | 5,901 |
| Local CARRY | 5,800 | 5,900 |
| First failure at missing split, either mode | 1,116 | 1,129 |
| First failure at marking, either mode | 156 | 174 |
| Intact segments, either mode | 35 / 1,307 | 49 / 1,352 |
| Groups inside intact segments | 131 | 215 |

Even ignoring marks gives only 57.5% overall. Both fail the 90% local screen
on both panels. The [group ledger](words.tsv) includes the known incoming
place or `?`. Strict traces and common failures are in [check.txt](check.txt).

* On f26r.5 after the recorded break, `qokeedy qokedy cthey` reads
  `qo+k+eedy / qo+k+edy / cth+ey`. The first two key-offset triples are
  `4 2 10` and `5 2 9`. The last pair is `12 12` under RESET and `12 2`
  under CARRY. These are key positions, not plaintext.
* The complete f75r.38 sequence `qokeedy qokeedy qokedy qokedy qokeedy ldy`
  passes. The first repeated spelling gives offsets `4 2 10` then `5 2 10`.
  On f103r.13 the very first group `podar` has no split.
* [ZL f66r.54](../../ZL3b-n.txt) reads
  `qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary`.
  The first four groups give `4 2 0 / 15 2 16 / 16 2 16 / 16 2 14`.
  Both readers stop at `sheky`. After `sh` at 12, `ek` at 2 must cross
  home, predicting `sheckhy`. I290 was already familiar and influenced
  the inventory. No f66r group entered the fit. This is a worked check,
  not an independent discovery or a recovered tutorial setting.

## Why changing the order alone cannot fix every mark

These are [post hoc diagnostics](conflicts.txt). A reset changes the inferred
next input letter, but the next visible piece fixes the pointer again. To
change legality, the next piece must itself contain a gallows. Among 753
splittable groups containing a bench, just four contain adjacent gallows-bearing
pieces. Only `shckhefy` on [f46v.4](../../scans/f46v.jpg) passes one mode alone.
The path is `sh(12) ckh(6) ef(0) y(14)`. RESET stays at home for `ef`.
CARRY crosses from 6 to 0 and requires `ecfh`. The two tall forms at the
right end of the line are close together on the scan. I would not rely on
the precise transcription of the second one to choose a mode.

A different objection survives arbitrary fixed reordering of the bands **with
the same cuts**. After a non-gallows head the pointer is fixed. For each
head and first middle containing a gallows, either every occurrence must mark
it or none may. Sum the smaller count for each such pair. Even letting each
pair choose its own answer costs at least **355 errors in 6,499 occurrences**.
Conditioning on the whole unmarked group still leaves 227 conflicts by that count.
These are lower bounds on disagreements with this transcription, not estimates
of scribal error.

For example, `cheky` occurs 42 times and `checkhy` 45 times across the two
panels. Fourteen pages contain both, no single sampled line does. See
[f39r](../../scans/f39r.jpg), second word of line 2 and third word of line 3.
The contrast in the crossbar is visible there. Both split as `ch + ek + y`
after unwrapping. Any fixed order forces the same decision. A testable
alternative is a second setting that survives the head. It would have to
predict which form occurs from earlier writing, without choosing a setting
after seeing the mark. Different cuts or transcription errors also remain possible.

## Reproduction

Run from `data` with `PYTHONPATH=../scripts` and single-thread BLAS.
Run `invert.py` first. Run `plant.py` once for each argument 0 through 3,
saving stdout separately. Run `check.py OUTPUT_DIR` to write the word ledger
using archived calibration. Append the four paths in order to regenerate
calibration in that output directory too.
Then run `conflicts.py`. All four scripts are in this directory.
The [unit tests](../../../tests/box/wheel/test_bench_reader.py) include a
second crossing that distinguishes the modes.
