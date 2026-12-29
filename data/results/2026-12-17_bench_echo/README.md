# Same input, different continuations after qo and cho (I579)

```toml
date = "2026-12-17"
name = "bench_echo"
family = "astra"
what = "Trace equal inputs at I578 fixed contacts and bound required plaintext fragments under every alphabet permutation."
question = "Do the matched continuations after qo and cho occur like those in encrypted references?"
measure = "Conditional next-unit rates and an optimistic lower bound on occurrences beyond reference rates."
null = "Encode Latin, Italian and uniform inputs with the example tables. Compare a different home. Maximize fragment supply over all consistent letter assignments."
control = "VM2, two k targets, all starts, ZL, IT, manual sources, direct expansion, no spaces within lines, 43 folded books, planted paths and exhaustive small checks."
script = "data/results/2026-12-17_bench_echo/echo.py"
verdict = "open"
result = "At home 31 the inputs after the first stroke of qokee and chopkk agree. The qok versus chop conditional gap is 60.3 points, at most 4.44 in 48 within-word reference runs. Even the best k-only reference fit falls short by about 139 of 2211. Arbitrary plaintext remains possible."
facts = ["I579"]
commit = "e7e06bc2"
scripts = ["data/results/2026-12-17_bench_echo/branch.py", "data/results/2026-12-17_bench_echo/control.py", "data/results/2026-12-17_bench_echo/echo.py", "data/results/2026-12-17_bench_echo/length.py", "data/results/2026-12-17_bench_echo/nested_counts.py", "data/results/2026-12-17_bench_echo/next_letter.py", "data/results/2026-12-17_bench_echo/related.py", "data/results/2026-12-17_bench_echo/volume.py"]
files = ["branch.tsv", "branch.txt", "branch_plan.md", "control.txt", "echo.txt", "length.txt", "length_plan.md", "nested.tsv", "nested.txt", "nested_plan.md", "next.tsv", "next.txt", "next_plan.md", "plan.md", "plants.tsv", "proof.tsv", "rates.tsv", "related.tsv", "related.txt", "shapes.tsv", "sides.tsv", "sites.tsv", "survivors.tsv", "volume.tsv", "volume.txt", "volume_plan.md"]
data_in_git = true
filled = "17 Dec 2026"
```

**I would lower the priority of the home-31 reader for ordinary
Latin and Italian prose.** The [I578 reader](../2026-12-17_bench_o/README.md)
sends o to 31 except at one position per quarter, where it sends
o to 17. This is a condition on position. It does not predict
periodicity every 17 letters. I tested a consequence that holds
however the 17 input letters are named.

## One exact prediction

| Units | Positions after the strokes | Example labels |
|---|---|---|
| q o k e e | 53 31 18 49 49 | b **i a m r** |
| ch o p k k | 39 17 38 18 18 | e **i a m r** |

The first input can vary with the start. In each column the two
positions differ by 14 modulo 17. Therefore both paths take the same
successive steps modulo 17 after the first unit. The input of a
step from s to j is the home plus j minus s on the 17-letter row.
Both k locations, 18 and 35, give the same input. A permutation of
the labels preserves the equality. The displayed letters are
invented labels for the demonstration.

At homes **14, 31, 48 and 65** this works at every start for
the first three paired continuations in any combination. Following
qo versus cho, the three forced pairs of ordinary reset units are
k versus p, e versus k, and q versus ch. [Path check](proof.tsv).
The check uses VM2 and both I575 target sets. It does not depend on
the arbitrary completion of the other output units. The other
[compatible prefixes](related.tsv) ko versus po and eo versus ko
belong to different homes and give gaps below 4.5 percentage points
on the same three comparisons in ZL.

## What appears in the book

Count each prefix with an identifiable next unit. The main panel
expands cXh into X then ch. We use the [I577 readings](../2026-12-17_bench_literal/README.md)
and omit f57v and f66r from ZL and IT. The manual panel retains all
four manually read sides. The same words can appear in more than one
panel. See [locations](sites.tsv) and [all rates](rates.tsv).

| Reading | k after qo | p after cho | Gap in percentage points |
|---|---:|---:|---:|
| ZL expanded | 3130/5095 | 29/2500 | 60.27 |
| IT expanded | 3123/5114 | 28/2555 | 59.97 |
| Same word at the same slot | 2595/4178 | 23/2000 | 60.96 |
| Four manual sides | 71/121 | 0/114 | 58.68 |
| ZL without expanding benches | 3060/4991 | 22/2092 | 60.26 |
| ZL complete ordinary alphabet words | 2649/4397 | 20/2006 | 59.25 |
| ZL expanded across word spaces | 3133/5146 | 32/2707 | 59.70 |

In ZL, 180 of [193 sides](sides.tsv) containing both contexts favour
k after qo, three favour p after cho and ten tie. Giving sides equal
weight reduces the gap to 51.60 points. Within words qokee occurs
773 times and chopkk never appears. In the joined panel a gap in
eligible words or a new line stops the search. Literal local scans
keep sh distinct and recognize the longest ordinary unit at a time.
An unrecognized unit immediately after a prefix contributes no trial.
The total variation column groups all other continuations together
and gives a lower bound for the difference between the two next-input
distributions.

**The equality concerns letters, not their probabilities.** If the
next input depended only on the last letter, the same last input
would give the same next-input distribution in an unfiltered stream.
Longer language history, layout and selection of complete words
can break that prediction. No manuscript probability model is assumed
in deriving the paths above.

For [known plaintext](plants.tsv), take the first 100,000 folded
letters of each of the three I576 books, Bacon, Egerton and Crescenzi.
At home 31 encrypt continuously using two k targets and eight alphabet
orders, retaining the original word lengths. Every input was recovered.
The 48 within-word gaps range from −3.56 to +4.44 points and the
continuous gaps from −2.89 to +3.22. The largest within-word gap at
home 19, where the matched-input premise fails, is 16.41 points.
[Uniform controls and denominator checks](control.txt) include the
same comparisons. These runs share texts and keys. They do not sample
all completions of the reader.

## Could a different assignment supply enough letters?

A second test covers all homes with the I578 **o repair**, one fixed
home, alphabet and key throughout. It also covers arbitrary completion
of the unused contacts. Each qokee demands four particular consecutive
input letters after q. The same is true of qotee. Write distinct
letters as distinct capitals. The [shapes](shapes.tsv) are ABCD and
AEAD at 64 homes, ABCD and AEFD at the four homes where q triggers the
exception (11, 28, 45, 62). Each shape holds for both k locations.

For each of 25 Latin and 18 medieval Italian texts in data/period,
use its full box.plaintext.latin17 folded character stream. Count
overlapping substrings even across word boundaries. Multiply rates
by 173,513, allowing one input per recorded EVA character on the
chosen ZL prose pages, including unreadable words. This intentionally
overstates the available length. Compare four increasingly restrictive
panels, giving each the entire allowance. The last uses only word
starts in completely parsed ordinary words on ZL and IT agreement.
The [original screen](volume.tsv) and [nested counts](nested.tsv)
show why a tempting four-letter fit can disappear.

* At home 31 one book passes the two four-letter rates on agreement.
  Its example ibus / icis in the Viterbo text has enough ibus but
  supplies only about 1,087 ib at manuscript length. The weakest
  initial-only panel already requires 2,211 for qok alone.
* Require the two-, three- and four-letter prefixes simultaneously.
  On the initial-only panel no reference passes the AEAD case.
  One book, Alphita, passes AEFD with two assignments, idem / icum
  and idem / inum. There are 424 literal instances of the word idem.
  These strings describe the inventory of that reference book.
  They are not deciphered text.
* [Repeated e and shorter length allowances](survivors.tsv) strain
  even these fits. At the 142,231-letter allowance the expected count
  of idemm misses 30 by about one. Such a narrow margin has little
  weight. A much stronger constraint comes from the next input.
  Each e lands on 49, so d and y must correspond to the same two
  distinct inputs after qoke, qokee, qote and qotee. In Alphita the
  two most common letters after idem occur 76 and 45 times. Even at
  the gross allowance they supply about 284 slots. The manuscript
  requires at least 295 + 260 = 555 for qokeed and qokeey.
  [All 272 assignments](next.tsv) fail for each surviving pair.
  A different reference can easily supply more than 555 slots
  for a different four-letter prefix.

## Allowing exceptions

Drop every constraint involving qot. Grant every four-letter string
of distinct inputs for okee, all choices for d and y after e apart
from equality with each other or the repeat-e input, and the gross
length allowance. The weakest panel has 2,211 qok, 1,140 qoke and
647 qokee word starts. The d/y branches require 262/88 after qoke
and 295/260 after qokee. Count a shortfall only once along a nested
path and add shortfalls across disjoint children. See
[the per-book bounds](branch.tsv) and [small exhaustive checks](branch.txt).

The best of 43 rate profiles falls short by **139.1 of 2,211**
(6.3%) in the Italian Pronostichi reference. Among the 28 books
with at least 50,000 folded letters, the best shortfall is 293.7.
These are deficits relative to scaled whole-book frequencies.
They are not counts of transcription mistakes. Different vocabulary,
a local passage with unusual repetition, another source language,
changing assignments or a reader with additional state could give
other results. This does not exclude arbitrary plaintext or f57v.

## Reproduction

Read the [original plan](plan.md) and successive exploratory checks
for [volume](volume_plan.md), [prefix nesting](nested_plan.md),
[length](length_plan.md), [following letters](next_plan.md) and
[soft deficits](branch_plan.md). With the repository scripts on the
Python path pass one existing scratch directory via `--out` to
echo.py, control.py, volume.py, nested_counts.py, length.py,
next_letter.py, branch.py and related.py. The last program checks
rates.tsv from the first with direct literal expansion. Compare
stdout with echo.txt, control.txt, volume.txt, nested.txt, length.txt,
next.txt, branch.txt and related.txt respectively. The scripts use
the current reference books and I575 to I578 helpers. Check the
TSV outputs against the adjacent files.
