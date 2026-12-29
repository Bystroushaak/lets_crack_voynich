# A possible extra sign and the start of word three (I549)

```toml
date = "2026-12-16"
name = "signs"
family = "astra"
what = "Test A21 opening signs against the next words and the next gallows."
question = "Does a sign still predict the continuation when the rest of the opening word is identical?"
measure = "Pooled squared deviations of five sign tables from within-cell expectations."
null = "3,999 sign permutations within hand, language and written base. Maximum over five targets, then two scopes."
control = "Artificial channels and null assignments, exact overlap enumeration, IT, unmarked openings and joint margins."
script = "data/results/2026-12-16_signs/run.py"
verdict = "open"
result = "Word three on ordinary A21 lines passes when the page is free. No detection when page and ending are matched. The selected y/o pair does not generalize reliably."
facts = ["I549"]
scripts = ["data/results/2026-12-16_signs/signs.py", "data/results/2026-12-16_signs/run.py", "data/results/2026-12-16_signs/follow.py", "data/results/2026-12-16_signs/seam.py", "data/results/2026-12-16_signs/cycles.py", "data/results/2026-12-16_signs/audit.py", "data/results/2026-12-16_signs/examples.py"]
commit = "9422a9aa"
files = ["criteria.md", "followup.md", "cycle_plan.md", "run.txt", "power.tsv", "scores.tsv", "sites.tsv", "follow.txt", "outside.tsv", "checks.tsv", "seam.txt", "seams.tsv", "cycles.txt", "cycles.tsv", "movable.tsv", "audit.txt", "examples.tsv"]
data_in_git = true
filled = "16 Dec 2026"
```

**Compare two lines on f79v.** Both first words leave `chedy` if we set
aside the [possible extra letter](../2026-12-16_attached/README.md).
The middle words both end in `y`. Look at the start of the third word.

| Site | First word | Second | Third |
|---|---|---|---|
| [f79v.8](https://voynich.rfox.eu/site/g/i/data/scans/f79v.jpg.html#f79v.8.1) | **y**chedy | qotey | **o**kedy |
| [f79v.20](https://voynich.rfox.eu/site/g/i/data/scans/f79v.jpg.html#f79v.20.1) | **d**chedy | lchey | **q**ety |
| [f80v.24](https://voynich.rfox.eu/site/g/i/data/scans/f80v.jpg.html#f80v.24.1) | **y**shedy | qokeey | **q**okey |
| [f80v.2](https://voynich.rfox.eu/site/g/i/data/scans/f80v.jpg.html#f80v.2.1) | **t**shedy | qotedy | **o**lkain |

The second pair goes the other way. The question is whether such choices
are biased. No character has been removed from the transcription.

## What was predicted

The [plan](criteria.md) was committed at `c99f2b58` before scoring.
Start with all 324 A21 paragraph openings and 801 other openings in ZL.
Keep the scopes separate. Shuffle signs only among identical written
bases in the same hand and language. This leaves 147 openings in 43
variable groups for paragraphs and 532 in 77 groups for other lines.

For every sign and outcome, subtract the count expected within each group
from its observed count. Pool these deviations across groups before
squaring and summing. The test favours associations pointing the same way
across groups. The [scores](scores.tsv) include the raw permutation tail
and the tail after comparing to the maximum standardized score across
five outcomes and doubling for two scopes. Missing outcomes have their
own category. No normal approximation is used.

Only the first CANON unit of **word three on ordinary lines** passed
(adjusted p = 0.0025). The primary test leaves page differences free.
**Matching page and the last unit of the base instead** gives 383 sites
in 115 groups, z = 1.61, raw p = 0.06725 and adjusted p = 0.516.
This comparison detected the 30% writer for word three in 32 of 32
trials. The selected `y` and `o` direction persists here (34 against
24.83), but the full third-word table falls below the threshold.
Changing this match also relaxes the exact-base requirement.

No test passed on paragraph starts. Neither
the start of word two suggested by I210, the next gallows, its family
(`p/k` or `f/t`, I396), nor its distance passed. No page-based
diagnostic table passed the five-target screen.
In [controls](power.tsv) a 50% forced channel was detected in 32 of 32
runs per primary outcome and scope. The 30% writer was detected in 29–31
of 32 on ordinary lines and 15–28 on paragraph openings. Each scope
gave one false alarm in 32 null runs. These are strong artificial effects.

## What emerged after looking

The largest residual pairs initial `y` with `o` at word three. Of 147
comparable `y` openings, 45 have that outcome against 25.76 expected.
The [45 lines with gallery links](examples.tsv) span 39 pages. Of these,
34 have one hit, four have two and f79v has three. Hands 1, 2 and 3
contribute 22, 9 and 14 hits. The denominators in `y_page` and `y_picture`
count eligible `y` openings, including misses, for the page and ZL picture
category respectively. The spread alone cannot rule out page effects.

For a fair comparison of positions, take only lines long enough to show
all five positions and require variation in `y` versus other signs. This
leaves 322 lines in 49 groups. The same 113 `y` lines enter each column.

| Word position | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|
| Starts with `o` after opening `y` | 18 | **34** | 19 | 32 | 29 |
| Expected within groups | 17.57 | **18.93** | 16.68 | 27.32 | 26.26 |

This choice of letters is exploratory. The adjusted p above belongs to
the entire table of third-word starts. The [position checks](checks.tsv)
and [other comparisons](seams.tsv) use selected letters. Their upper tails
are descriptive. IT is a second transcription of the same writing.

- Requiring three words gives 45 overlaps against 25.91 expected. With
  two plain spaces through word three the count is 40 against 23.84.
  Hands 1, 2 and 3 all have positive residuals, largest in hand 1.
- Matching also on the final unit of word two gives 28 against 15.76
  in ZL and 28 against 18.82 in IT. Matching the entire second word
  as well as the base leaves only 17 ZL observations. Counting either
  `o` or `qo` still gives 64 against 47.74 in the three-word ZL sample.
- Matching the page and exact base together leaves 66 ZL observations
  with 10 overlaps against 8.83. Power for odds 2.5 is only 23%.
  A [different check](cycle_plan.md) preserves the two sets of totals
  separately. Among lines that moved, observed versus mean overlaps are
  31 versus 25.44 in ZL and 35 versus 28.93 in IT. Also preserving the
  middle ending within the base groups gives 9 versus 5.50 in ZL but
  8 versus 7.34 in IT. See [draws by line](movable.tsv) and
  [summary](cycles.tsv). These margins allow page-by-base interactions
  to vary. The stricter result is sensitive to the transcription.

## Does it extend beyond A21?

The [directional comparison](followup.md) was fixed at `ec885451`
before reading the outcomes on 980 other lines. Of these, 753 compare
`y` with another opening in the same page. Word three begins with `o`
59 times after `y` against 53.67 expected (exact one-sided p = 0.154,
power 99.7% at odds 2.5). No strong extension to these openings.
These are different lines on overlapping pages, with different bases.
A miss here does not establish a difference between the populations.
The result gives a constraint to investigate. Neither a wheel
instruction nor the origin of the spacing follows from it.

## Reproduce

From `data/`, set `PYTHONPATH=../scripts` and run each script with
Python 3.13 and NumPy. Steps 1 to 5 write their files beside the script.
Redirect its standard output to the matching `.txt` file.

1. `run.py` uses `signs.py`, `box.language.attached` and `box.sources`.
   [Sites](sites.tsv) include the literal continuation. `-` marks absence.
   A bench contributes its inner gallows only to gallows questions.
2. `follow.py` writes [unmarked sites](outside.tsv) and position checks.
   `clear` requires two ordinary spaces. The exact test convolves
   per-group hypergeometric distributions. Power tilts each overlap
   probability by 2.5 raised to the count, then normalizes.
3. `seam.py` processes ZL and IT independently using their own line marks.
4. `cycles.py` uses the design frozen at `9de83044`. In `movable.tsv`,
   `y_draws` counts assignments out of 1,999. IT rows have no gallery link.
5. `audit.py` [checks](audit.txt) the transition probabilities, small
   exact distributions, sample separation and all 40 observed scores.
6. Redirect the standard output of `examples.py` to `examples.tsv`.
