# Two separately set discs fail to improve coverage of word starts (I552)

```toml
date = "2026-12-16"
name = "twosettings"
family = "astra"
what = "Set two 17-place windows by the opening sign and allow a free plaintext letter for each of the next two initials."
question = "Does moving both windows with the opening sign improve held-out coverage over moving one?"
measure = "Number of compatible lines on five held-out folio folds, averaged over tied training optima."
null = "Shuffle signs within page and base ending. Repeat the fit on 199 shuffled spoke layouts and all 24 sign assignments."
control = "IT and agreement subset, planted writers, direct replay of all best settings and separate line-level fold scores."
script = "data/results/2026-12-16_twosettings/setting.py"
verdict = "open"
result = "On 745 lines two moving windows cover 345.5, one covers 338.8 and fixed windows cover 364. IT reverses the small gain over one moving."
facts = ["I552"]
scripts = ["data/results/2026-12-16_twosettings/inputs.py", "data/results/2026-12-16_twosettings/reader.py", "data/results/2026-12-16_twosettings/setting.py", "data/results/2026-12-16_twosettings/diagnostics.py", "data/results/2026-12-16_twosettings/check.py", "data/results/2026-12-16_twosettings/explain.py", "data/results/2026-12-16_twosettings/canon.py"]
commit = "40267bc4"
files = ["canon/check.txt", "canon/controls.tsv", "canon/diagnostics.tsv", "canon/extended.tsv", "canon/fits.tsv", "canon/layout.tsv", "canon/lines.tsv", "canon/models.tsv", "canon/paths.tsv", "canon/places.tsv", "canon/reader.txt", "canon/setting.txt", "canon/settings.tsv", "canon/shuffles.tsv", "canon/spokes.tsv", "canon/summary.tsv", "canon/windows.tsv", "canon/writers.tsv", "check.txt", "controls.tsv", "diagnostic_plan.md", "diagnostics.tsv", "extended.tsv", "fits.tsv", "inputs.txt", "layout.tsv", "limits.tsv", "lines.tsv", "models.tsv", "outside/check.txt", "outside/controls.tsv", "outside/diagnostics.tsv", "outside/extended.tsv", "outside/fits.tsv", "outside/layout.tsv", "outside/limits.tsv", "outside/lines.tsv", "outside/models.tsv", "outside/paths.tsv", "outside/places.tsv", "outside/reader.txt", "outside/setting.txt", "outside/settings.tsv", "outside/shuffles.tsv", "outside/spokes.tsv", "outside/summary.tsv", "outside/windows.tsv", "outside/writers.tsv", "paths.tsv", "places.tsv", "plan.md", "reader.txt", "setting.txt", "setting_plan.md", "settings.tsv", "shuffles.tsv", "spokes.tsv", "summary.tsv", "windows.tsv", "writers.tsv"]
data_in_git = true
filled = "16 Dec 2026"
```

**Two moving windows cover fewer lines than two fixed ones.** Whether
the second move helps relative to one moving window depends on how the
text and the wheel are read. Even fixed windows fall below the average
of 199 shuffled spoke layouts (364 against 387.85, 125 layouts higher).
This is a test of possible outputs. It provides no plaintext reading.

| Held-out sample | Fixed | One moves | Both move | Both minus one |
|---|---:|---:|---:|---:|
| [CANON ZL, 745 lines](outside/settings.tsv) | 364 | 338.81 | 345.50 | +6.69 |
| CANON IT, 780 lines | 387 | 369.50 | 361.50 | −8.00 |
| CANON agreement, 565 lines | 269 | 258.55 | 254 | −4.55 |
| [CANON ZL including f66r, 750 lines](canon/settings.tsv) | 369 | 341.13 | 349.50 | +8.38 |
| [Wheel signs including f66r, 750 lines](settings.tsv) | 361.67 | 322.67 | 321.33 | −1.33 |

**Correction, 16 December 2026.** The [plan](plan.md) specified CANON.
My first run used the default `two_discs.Discs.drawn()`, which returns
wheel signs (`cut.SIGN`). For instance, it can read an individual `i`
inside `aiin`. The corrected calculation uses `cut.UNIT` on rings 1, 3
and 4 and preserves the 68 signs of ring 2. This changes 31 of 204
spoke readings. The original outputs remain in this folder. The
[corrected full run](canon/diagnostics.tsv) and the [main comparison
outside the reserved pages](outside/diagnostics.tsv) include their own
shuffles, fits, planted writers and checks. The revision was made
after inspecting the original results.

Excluding f57v and f66r removes no f57v lines. The removed ZL lines
are f66r.56 (`d`), .71 and .72 (`s`), .74 (`y`) and .75 (`t`).
IT loses one each of `d`, `s`, `t` and two `y`. The agreement set
loses one of each. The I290 example f66r.54 never entered.

## What moved?

Take the [68 spokes](outside/spokes.tsv) of the row in the drawn setting.
Read the unit under a spoke on each inscription ring, using the toolkit's
nearest unit within an item. A gap between items cannot write. Fix those
readings to the positions and count positions when turning. This
idealizes the uneven spacing on the scan. See [I551](../2026-12-16_aim/README.md).

Choose any two different rings of 1, 3 and 4 in either order. For an
ordinary [A21](../2026-12-16_attached/README.md) opening with an extra
`y`, start each 17-place window anywhere. On `d`, `s` and `t` starts
the sign lies 12, 3 and 4 places before `y` in the same quarter. Shift
a moving window by that many places in its chosen direction. A fixed
one stays put. Omit `p` here because its place also reads `f` in two
quarters. For the initials of words two and three allow a freely chosen
plaintext letter in each window. There is no intervening change of state
while spelling a word.

Fit directions, rings and starts on four folds and test the fifth.
Keep whole folios together by folio number modulo five (fRos in fold
zero). Average counts over settings tied on training and sum the five
held-out counts. IT reads the same manuscript. Agreement requires the
same opening sign, first word and two CANON initials in both readings,
two plain separators and no uncertainty flags or question marks in the
first three words.

[All best full-sample settings](outside/models.tsv) and [the actual
windows](outside/windows.tsv) show how the physical rule works. The
best two-moving setting uses ring 1 from place 26 and ring 3 from
place 2 after `y`. After `d` these become 38 and 58. It covers 346
of 745 when all lines are included in training.

## Which comparison looks unusual?

The [planned contrast](setting_plan.md) was both moving minus one.
On 337 of 745 sites the opening sign can be exchanged within the same
page and final CANON unit of the opening base. Leave all other sites in
place. The gain of 6.69 was reached in 59 of 199 shuffles. In the
[extended sequence](outside/extended.tsv) 591 of 1,999 reached it.

The **absolute** two-moving score reached 345.5, equalled or exceeded
by only three of 1,999 sign shuffles (mean 324.41). Of the [24 sign
assignments](outside/places.tsv) the drawn layout and an exchange of
neighbouring `s` and `t` tie for first. However 86 of 199 [shuffled
spoke layouts](outside/layout.tsv) reach the same coverage or better.
Only one shuffled layout reaches the drawn gain of 6.69. Most of the
difference in gains comes from the one-moving reference. Its mean on
shuffled layouts is 371.02 against 338.81 on f57v, while both moving
averages 339.78 against 345.50 on f57v. This distinction matters. A link between the sign and subsequent words
can help even if a different wheel would work just as well.

The [extra comparisons](diagnostic_plan.md) were chosen after seeing
the first sign-cut run. There the gain was −1.33 against a shuffle
mean of −19.50, with 31 of 1,999 reaching it. The drawn assignment
ranked last for one moving disc and fourth for two. Those ranks do
not survive the change to CANON. The [sixteen CANON writers](outside/writers.tsv)
sampled non-gap positions independently in two moving windows. Fourteen
gave a positive held-out gain and two tied. These are strong artificial
effects.

## Can one letter choose both outputs?

After `y`, 233 ordinary ZL openings with a third word show 93 distinct
pairs of initials. Even with a new wheel tailored to the text, 17 fixed
outputs cover at most 118 of 233. Reaching 90% needs 70 pairs. In the
agreement set the bound is 99 of 182. The original 119 of 234 includes
f66r.74. **These bounds are independent of the wheel cut.** See
[limits](outside/limits.tsv) and [original limits](limits.tsv).

| Free choices after y | Best of 233 | Held out | Mean held out on shuffled spokes |
|---|---:|---:|---:|
| One letter in a single window | 45 | 42.06 | 35.50 |
| One letter, same copy of four for both discs | 63 | 57.67 | 54.02 |
| One letter, choose its copy on each disc | 116 | 113 | 105.81 |
| Two letters, one 17-place window per disc | 130 | 126.40 | 127.58 |
| Two letters, any copy on each disc | 172 | 172 | 172 |

For a shared letter each disc starts anywhere and they can advance together
or against each other. In the best shared-copy example the two one-based
places add to 44 modulo 68 on rings 1 and 3.

| Opening | Word two | Word three | Places |
|---|---|---|---|
| [f1r.25](https://voynich.rfox.eu/site/g/i/data/scans/f1r.jpg.html#f1r.25.1) `ycheey` | `okeey` | `oky` | 31 + 13 |
| [f53v.12](https://voynich.rfox.eu/site/g/i/data/scans/f53v.jpg.html#f53v.12.1) `ycheey` | `kchy` | `oky` | 18 + 26 |

The examples were known before fitting. IT reads `okay` on f1r,
leaving the initial unchanged. [Every line and its possible spokes](outside/paths.tsv)
shows why the examples alone are misleading. The best shared-copy setting
misses 170 lines. At the other extreme, with both choices entirely free
only the inventories matter. Every shuffled layout reaches exactly 172.
[Controls](outside/summary.tsv) include independent shuffles of spokes
and permutations of the four quarters per ring.

A sign could set the initial state of a mechanism that moves again for
each plaintext letter, changes rings or copies parts of items. None of
those possibilities requires a later initial to be under one of these spokes.

## Reproduce

From the repository root set `PYTHONPATH=scripts`. Run `inputs.py` and
`canon.py` here with `--out run`. For each of `run` (original wheel signs),
`run/canon` (full sample) and `run/outside` (reserved pages excluded),
use that directory as `--out` for `reader.py`, `setting.py`, `diagnostics.py`,
`check.py` and `explain.py`, in that order. The printouts of inputs,
reader, setting and check are archived under the matching filenames.
NumPy and the project corpus and wheel are required.

The first version of the shared-copy calculation moved the second disc
the wrong way at quarter boundaries in the reverse direction. Direct
replay caught it. The corrected calculation gives 64 instead of 56 on
the full ZL sample. The two-input sign experiment uses a separate calculation.
