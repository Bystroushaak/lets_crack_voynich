# Turn both discs to a letter, return one (I555)

```toml
date = "2026-12-16"
name = "return"
family = "astra"
what = "Build a reversible two-disc writer and test the shared stroke on continuous manuscript runs."
question = "Can the choice of plaintext letter move both discs and leave one in place for the next stroke?"
measure = "Held-out pairs, complete paths through agreed runs, distinct outputs per state and recovery of folded Latin."
null = "Refit home on 499 shuffles inside eligible runs. Compare alternative spoke orders separately."
control = "IT, agreement, no omission, planted settings, independent position enumeration, gapless strings and exact replay."
script = "data/results/2026-12-16_return/pairs.py"
verdict = "partly"
result = "Two added marks suffice for a reversible code on 50 positions and 17 letters. It writes only 1 of 8,095 pairs at word boundaries. Even a flexible one-stroke reader fails on 236 of 1,529 agreed runs with a fresh setting and either disc returning."
facts = ["I555"]
commit = "cb4f9388"
scripts = ["data/results/2026-12-16_return/arrows.py", "data/results/2026-12-16_return/chain.py", "data/results/2026-12-16_return/check.py", "data/results/2026-12-16_return/dial.py", "data/results/2026-12-16_return/geometry.py", "data/results/2026-12-16_return/order.py", "data/results/2026-12-16_return/pairs.py", "data/results/2026-12-16_return/policy.py", "data/results/2026-12-16_return/safe.py", "data/results/2026-12-16_return/simple.py", "data/results/2026-12-16_return/stream.py", "data/results/2026-12-16_return/writer.py"]
files = ["arrows.txt", "arrows_key.tsv", "arrows_pairs.tsv", "arrows_trace.tsv", "availability.tsv", "chain.txt", "chain_counts.tsv", "chain_plan.md", "chains.tsv", "check.txt", "collisions.tsv", "contributions.tsv", "direction.tsv", "follow.md", "free.tsv", "free.txt", "geometry.txt", "geometry_plan.md", "groups.tsv", "holes.tsv", "homes.tsv", "key32.tsv", "key49.tsv", "layouts.tsv", "null.tsv", "order.txt", "pairs.txt", "plan.md", "planted.tsv", "policies.tsv", "policy.tsv", "policy.txt", "positions.tsv", "quarter_holes.tsv", "replay.tsv", "restricted.tsv", "roundtrip.tsv", "safe.tsv", "safe_plan.md", "scores.tsv", "silent.tsv", "silent.txt", "simple.tsv", "simple.txt", "simple_plan.md", "spans.tsv", "stream_plan.md", "strict.tsv", "strict.txt", "trace32.tsv", "trace49.tsv", "trim.tsv", "windows.tsv", "writers.tsv"]
data_in_git = true
filled = "16 Dec 2026"
```

**The motion works as a cipher. Its simplest working readout fits almost
none of the tested manuscript pairs.** Choosing a letter moves both
discs together. While they are still together, copy what the pointer
touches. Return only the disc with the input alphabet. The other disc
now remembers how far you turned. No mental arithmetic is required.

This is a constructed device using the [I553 wheel inventory](../2026-12-16_opposed/README.md).
The equal spacing, moving parts, letter key, starting mark and two arrows
are choices for this experiment. Nothing here identifies an original key.

## Try it

Use the numbered 68 places of a regular copy, starting at 1. Put the
project's folded alphabet `abcdefghilmnorstu` four times on ring 2.
For the demonstration put rings 2, 3 and 4 together. Start that disc at
the second `y` (32) and ring 1 at position 1.

1. Try the four copies of the input letter in order, starting with the
   first quarter. Turn both discs together. Use the first copy with a
   complete alphabetic outer item and at least one complete alphabetic
   inner item at the pointer. A numbered symbol alone cannot serve here.
   A turn of zero is allowed.
2. Copy the outer item, then the item on ring 4 if available, otherwise
   ring 3. Add two arrows to the selector. At position 8 check the
   preceding outer spoke. At 10 check the following one. If the same
   outer spelling continues there, use ring 3.
3. Separate the output of each stroke with a space. Return the input
   disc to 32. Leave the outer disc where it is.

| Folded input | Outer before | Copy selected | Outer after | Output |
|---|---:|---:|---:|---|
| i | 1 | 9 | 46 | karodyshes |
| n | 46 | 12 | 26 | ddale |
| c | 26 | 20 | 14 | okeyx |
| i | 14 | 9 | 59 | dshes |
| f | 59 | 6 | 33 | dshdyofchey |
| i | 33 | 26 | 27 | ytyaros |

This is the start of [a real Latin input after folding](arrows_trace.tsv).
The same letter can use the same copy twice and still have two outputs.
Every one of 50 readable outer positions gives 17 distinct strings,
and every stroke ends at another readable position. This proves unique
recovery for any folded input given the starting position and stroke
boundaries. Original Latin spelling and word breaks are lost in folding.
The independent decoder recovered 1,200 of 1,200 letters. Ten strokes
used an arrow. Try these from the repository root with its Python environment.

```sh
PYTHONPATH=scripts python data/results/2026-12-16_return/arrows.py --encode astra
PYTHONPATH=scripts python data/results/2026-12-16_return/arrows.py --decode 'pchchydaiin pchchyt ofoll soeoss okalk'
```

**Where the arrows came from.** In [the four complete copy orders](simple.tsv),
a choice attached to the input spoke alone or to the outer destination
alone never sufficed. With 1234 and ring 4 preferred, 18 of 850 cells
must change. Every collision involves 7 and 8 sharing `aiin` or 10 and
11 sharing `d` over the same outer spelling. The two local tests were
devised after inspecting these collisions. They reach the minimum of
18 changes for this default. See [every contact](arrows_key.tsv).
Only `ol ot` on f69r.1 passes among 8,095 [manuscript pairs](arrows_pairs.tsv)
even allowing any readable starting state per pair. Joining each pair and
trying any positive number of complete strokes gives 22 hits, including
cases where the entire pair is one stroke. This small score concerns
this particular output rule.

## Can any input produce the observed order?

The [original plan](plan.md) lets every stroke select any of the four
copies of any of the 17 letters. The plaintext can therefore have
arbitrary frequencies and dependencies. For returning home h, retained
position s and selected copy p, the retained position changes to
`j = s + p - h (mod 68)`. The pointer reads p and j together.
A different fixed pointer offset is absorbed into the effective home.
We test either disc returning, with the input selector attached to it.
The geometry uses counted spokes and CANON units for the inscriptions.

For this more generous reader a stroke emits any nonempty contiguous
fragment of the outer item followed by such a fragment of ring 3 or 4.
Allow one internal o to be skipped on one side. This even permits two
different readings of the same contact. Gaps contribute nothing on
that side, so a two-sided stroke there is unavailable. Each window can
start anywhere. For a pair the home must equal j1 + p2 - j2 modulo 68.
A triple must share the very same middle contact. [Direct enumeration](check.py)
agrees with the bit masks for all 11,821 ZL pairs and triples in each direction.

Take paragraph lines outside f57v and f66r. Require plain spaces inside
runs, no uncertainty flag or question mark and every word individually
possible. Of 34,781 ZL words, 12,464 belong to 4,369 runs of length at
least two. Fit home on four folio folds and score the fifth, rotating
through the five folds and averaging tied training maxima. Refit after
shuffling words within each run. Counts in the final column include ties.

| Sample | Returns | Pairs passing | Shuffle mean | Reached in 499 |
|---|---|---:|---:|---:|
| ZL, primary | outer | 5,417 / 8,095 | 5,440.70 | 402 |
| ZL | inner | 5,319 / 8,095 | 5,197.38 | 4 |
| IT | inner | 5,975 / 8,977 | 5,847.52 | 3 |
| ZL and IT agree | inner | 3,991 / 6,227 | 3,949.96 | 88 |
| ZL, no omitted o | inner | 4,579 / 7,074 | 4,474.74 | 1 |

[Scores](scores.tsv) include a reset comparison. Returning both discs
holds their relative orientation fixed within each pair, chosen afresh
per pair. This passes 6,467 against 6,528.04 shuffled. IT reads the same
book. Agreement requires the same clean spelling at the same locus and
ordinal in both readings and a plain internal boundary in both.

**Home 19 deserves caution.** All five inner training folds choose it
in ZL and IT. The [follow-up](follow.md) keeps 19 fixed. Exact expected
ZL hits under within-run shuffling are 5,242.87, a surplus of 76.13.
Reversal gives 5,060. First pairs account for 59.67 of the surplus.
Removing the ten largest positive pair contributions after looking
leaves 12.07. Fix both endpoints and only 2,646 slots can move, with
35 of 499 refits reaching the score. Keeping dy status fixed gives 0 of 499. Preserving both
dy and qok status gives 3 of 499. In the [layout comparison](layouts.tsv), 4 of 36 independent
quarter orders including the drawing and 32 of 199 independent spoke
shuffles reach the surplus over their own expected counts. All 199
spoke shuffles reach raw coverage. The ordering effect does not uniquely
identify the drawing. These comparisons are exploratory.

## Where the mechanism gets stuck

At the pair-fitted homes, 1,364 of 3,726 ZL triples pass for outer
return and 1,302 for inner. Even with any home, 343 and 341 fail.
Among 2,776 agreed triples those counts are 274 and 276.

On [f108r.45](https://voynich.rfox.eu/site/g/i/data/scans/f108r.jpg.html#f108r.45.6)
both readings give `okeey qokedy chedy`. With inner return,
`okeey qokedy` needs a home in 13–23 or 54–58. The next pair
`qokedy chedy` requires 6–11 or 34–38. No home works for both.
Outer return also fails. See [individual windows](windows.tsv).

The [later check](chain_plan.md) lets each uninterrupted agreed run
choose its own home, starting state and which disc returns. Both
orientations fail on **236 of 1,529** runs of at least three words,
including 92 of 143 with at least six and 21 of 22 with at least eight.
A minimum of 254 internal restarts would be needed if the returning
side stays fixed per run and the other settings can reset arbitrarily.
Forbidding a zero step raises 236 to 245. See [runs](chains.tsv) and
[counts](chain.txt). This is conditional on the word boundaries and
stroke inventory. A failed path can also reflect an incorrect reading.

In [selected examples](replay.tsv), path entries give previous position,
selected copy and new position. The five-word start of f75r.38 admits
homes 53–55 outer or 60–62 inner, reduced to 54 or 61 with movement
compulsory. The four words on f66r.54 allow 52 or 63 respectively.
The latter example was excluded from scoring. The f41r.7.7 illustration
fails both ways and has a y/e alternative in ZL.

## What changes without spaces?

Following the [stream plan](stream_plan.md), join each triple and let
the reader take any number of strokes. Keep the pair-fitted home for
the held folio. Also take 4,946 clean plain-space ZL stretches of at
least three words without requiring individual availability.

| Readout | Outer triples | Inner triples | Outer stretches | Inner stretches |
|---|---:|---:|---:|---:|
| Flexible fragments | 3,656 | 3,604 | 1,863 | 1,750 |
| Prefix and suffix cuts | 154 | 124 | 10 | 9 |
| Allow either side to stay silent | 3,726 | 3,726 | 2,059 | 2,059 |

The middle row uses an outer prefix and inner suffix cut through the
hit unit or by row counts. With free fragments even **every** home
works on 3,280 outer and 2,922 inner triples. Allow silence and the
home disappears entirely. For any one-sided piece, either select its
spoke directly or turn the retained disc to its spoke. Any two-sided
output splits into two one-sided outputs. The check covers 289
single-side strings and all 26,528 allowed strings. This says nothing
about decoding a particular input.

## How the working writer was found

[Six planted writers](writers.tsv) chose random available copies on
200 blocks of six folded letters. One to seven blocks per condition
stopped early. Each true home was uniquely recovered on complete
blocks. The [sustainability check](safe_plan.md) uses the longest
alphabetic pieces without skipping o. Repeatedly remove any state
that cannot serve all 17 next letters inside the remaining set.
35 outer and 39 inner homes retain some states. Requiring distinct
outputs by exact matching leaves 26 and 32. Inner 19 has no surviving
set under this particular rule.

Only inner 32 and 49 sustain every fixed copy priority. The two
[usable y homes](geometry_plan.md) can stay put on their own input
class. Prohibiting this step leaves no home covering every readable
state. Both y homes survive all 36 quarter reorderings.
The longest output at 32 with 1234 maps both `ab` and `ba` from
state 1 to `pchchydaiin okeesdaiin` and ends at 8. No later output
can distinguish them. Allowing a choice of whole inner item gives
four complete priorities at 32 and none at 49. Allowing the two
cut conventions gives 24 at each. [State-specific keys](roundtrip.tsv)
recover all 1,200 folded letters and cover 1 and 61 pairs respectively.
The [simplification](simple_plan.md) then produced the two arrows.

## Reproduce

From the repository root set PYTHONPATH to the absolute path of
`scripts`, and OPENBLAS_NUM_THREADS and OMP_NUM_THREADS to 1. Use
the project Python environment in this result directory, the corpus
snapshots in [the log](pairs.txt) and the neighbouring I553 inventory.
Pass `--out DIR` to each script, using the same initially empty
directory throughout.

1. Run `pairs.py` and then `order.py`. Save their printed output as
   `pairs.txt` and `order.txt` in DIR.
2. Run `stream.py` with `--mode free`, then `--mode strict`, then
   `--mode silent`. Save the output in `free.txt`, `strict.txt` and
   `silent.txt` respectively.
3. Run `writer.py` and `safe.py`. Only their TSV files are archived.
4. Run `geometry.py`, `policy.py`, `simple.py`, `arrows.py`, `check.py`
   and `chain.py` in order. Save each printout under the script name
   with the extension changed to `.txt`.
5. Compare the 47 TSV and TXT files in DIR with the files here.
