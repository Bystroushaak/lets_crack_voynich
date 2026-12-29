# What does o change before a gallows? (I578)

```toml
date = "2026-12-17"
name = "bench_o"
family = "astra"
what = "Hold the entire spelling around a gallows fixed except for o and the bench form. Test two one-exception readers."
question = "Does o predict a spelling change, and can it preserve the distinction between q and ch?"
measure = "Matched token and frame differences, complete assignments in 68 states, held spelling errors."
null = "Compare e and other intervening units. Flip paired differences by folio. Hold out one folio at a time."
control = "Current ZL and IT, manual sources, independent literal windows, VM2, two matching methods, 68 homes and two reset target sets."
script = "data/results/2026-12-17_bench_o/compare.py"
verdict = "open"
result = "With the prefix through ch or sh fixed, adding o coincides with cXh to Xch in 15 same-side pairs, zero reverse, 16 ties. Both fixed resets o=31 and e=49 fail in four states. One alternate o at 17 repairs them. Distinguishing qo from cho increases held errors."
facts = ["I578"]
commit = "ac0955c3"
scripts = ["data/results/2026-12-17_bench_o/blocked.py", "data/results/2026-12-17_bench_o/compare.py", "data/results/2026-12-17_bench_o/double.py", "data/results/2026-12-17_bench_o/memory.py", "data/results/2026-12-17_bench_o/o_transfer.py", "data/results/2026-12-17_bench_o/reader.py", "data/results/2026-12-17_bench_o/repair.py", "data/results/2026-12-17_bench_o/trace.py"]
files = ["blocked.tsv", "blocked.txt", "bounds.tsv", "by_shape.tsv", "classification.tsv", "configs.tsv", "destinations.tsv", "double.txt", "double_plan.md", "errors.tsv", "flips.tsv", "home31.tsv", "homes.tsv", "matched.tsv", "memory.tsv", "memory.txt", "memory_pairs.tsv", "memory_plan.md", "pairs.tsv", "plan.md", "reach.tsv", "reader.txt", "repair.txt", "repair_plan.md", "report.txt", "sites.tsv", "trace.txt", "traces.tsv", "transfer.tsv", "transfer.txt", "transfer_plan.md"]
data_in_git = true
filled = "17 Dec 2026"
```

[On f49v.6](https://voynich.rfox.eu/site/g/i/data/scans/f49v.jpg.html#f49v.6.1)
the owner's reading starts with **ch o tch y** and **ch cth y**.
Both the leading ch and the final y are identical. Does the same
contrast hold elsewhere? [I577](../2026-12-17_bench_literal/README.md)
compared what came immediately before cXh or Xch, where X is one
of k, t, p and f. Here the two words must have the same complete
prefix through ch or sh, the same X and the same complete suffix.

## A small set of exact matches

Read the table from the spelling without the intervening letter to
the spelling with it. This ordering of the comparison does not imply
a chronological edit. Include every literal Xch, even in chkch.
Discarding ambiguous cases would disproportionately remove Xch after ch.

| On the same side | cXh to Xch | Xch to cXh | Unchanged |
|---|---:|---:|---:|
| ZL, add o | 15 | 0 | 16 |
| IT, add o | 15 | 0 | 15 |
| Same word slots in ZL and IT, add o | 9 | 0 | 10 |
| Owner's four sides, add o | 3 | 0 | 0 |
| ZL, add e | 8 | 2 | 239 |
| ZL, replace e with o | 4 | 1 | 3 |

The [31 ZL pairs](pairs.tsv) use 24 side-specific frames. Each
frame is a particular prefix, X and suffix. A word can occur in
several pairs. Eleven frames have a lower share of cXh with o and
13 tie. Just eight of 20 folios have any net direction. All eight
favour Xch with o. Of 9,999 [folio sign flips](flips.tsv), 49
reach the observed sum. On agreement only five folios contribute
a nonzero difference, with 317 of 9,999 at least as large. The
three manual pairs reuse one f49v.6 word. The two same-line ZL
examples are f49v.6 and [f14v.6](https://voynich.rfox.eu/site/g/i/data/scans/f14v.jpg.html#f14v.6.4).

Across the book, 29 of 43 frames lean that way, two lean the other
way and 12 tie. Treating Xee as another separate form gives 27 to
zero with 21 ties on the same side. Including the remaining bare X
gives 65 to three with 45 ties. These extra comparisons cut after the
first ch or ee following X if present, otherwise just after X.
For e the corresponding last comparison gives 137 to 32 with 285
ties. The contrast is sensitive to the definition of a spelling.
The direct comparison between e and o on the same side is sparse.
Among other units y supplies only two matched side frames and the
others supply none. No same-side match puts o before the ch or sh
instead. [All counts](matched.tsv) include these support sizes.

## Does information survive across o?

Keep o in place. Compare exact word prefixes o, qo and cho with the
same X and suffix on a side. Among [ZL pairs](memory_pairs.tsv)
cho has cXh where o has Xch in 17 cases, the opposite in one,
and 18 tie. Comparing cho with qo gives 31 to two with 29 ties.
On agreement these contrasts are 15 to zero with seven ties and
23 to two with 23 ties respectively. [Results for sho](memory.tsv)
alone have little support. These comparisons were chosen after
looking at the first results.

[Held folios](transfer.tsv) test a different question. Use all
1,579 eligible ZL sites with the three prefixes, including unmatched
words. Learn a cXh rate by X using half-counts. Shrink the detailed
prefix rate toward it with four pseudo-observations. With the entire
receiving folio held out, prefix knowledge gains 0.034 bits per
site but makes 25 more classification errors. After also conditioning
both rates on language and the exact suffix, the gain is −0.002
bits in ZL and +0.004 in IT. This gives little support for a
specific mechanical instruction. The predictors were selected on
this text, so these checks are exploratory.

There is a useful counterexample on f113r. Both readings contain
[chckhy](https://voynich.rfox.eu/site/g/i/data/scans/f113r.jpg.html#f113r.5.9),
[chokchy](https://voynich.rfox.eu/site/g/i/data/scans/f113r.jpg.html#f113r.14.11)
and [chockhy](https://voynich.rfox.eu/site/g/i/data/scans/f113r.jpg.html#f113r.33.5).
I inspected the scan. Earlier word divisions shift the first two
ordinal numbers in IT to 8 and 10. The last two spellings have
the same proposed expansion and differ on the same side.

## What the wheel can and cannot do

Assume [I575](../2026-12-17_bench_contact/README.md) with cXh read
as X followed by ch. After ch every reader is at 39. Inserting
either o or e must move to a different residue modulo 17 because ch
already uses that input. The input for X changes. Its destination
and the following ch input stay fixed. For k at home 19 the first
example gives s then f without an insertion, f then f with o, h
then f with e. These are demonstration labels. See the [traces](traces.tsv).

The double f suggested a possible instruction. Require X and
the following ch to use the same input. If j is the position
before X and t is the destination of X this means j + 39 and 2t
agree modulo 17. Across the two homes and two target sets there
are [138 compatible assignments](configs.tsv) of o and e at 39.
Only 18 double the k input after cho. None double t or p in the
three contexts. Always writing cXh misses 155 of 772 sites ending
the prefix in ch, cho or che. The best [double rule](errors.tsv)
misses 152 after choosing the assignment and direction on the same
data. A free rule by ending and X still misses 136. The [side
bounds](bounds.tsv) are optimistic fits, not held predictions.

### One exceptional setting in each quarter

Keep all six original targets. [Only 31 works for o](reach.tsv)
from every start and only 49 works for e. Either constraint works
alone. Together they leave four failures, each with the outer
position eight steps ahead of the inner home modulo 17. At home
19 these are 10, 27, 44 and 61. At home 32 they are 6, 23, 40
and 57. Seven outputs aiin, al, ar, l, r, sh and y have just six
available inputs. [The witness](blocked.tsv) lists all alternatives.

Two repairs give complete 17-input tables in every state.

* Keep e at 49. In the four exceptional settings take o from
  outer 17 instead of 31. This is the only common alternate landing.
* Keep o at 31. In those settings read e on inner spoke 9,
  ring 3 in shes. Its outer destination varies.

With the first repair, qo and cho finish at different positions
in eight of [68 homes](homes.tsv). At homes 14, 31, 48 and 65
both o moves even use the same spoke. For home 31 it is spoke 9.
The two histories remain 14 places apart until k brings both to 18.
[Run this example](../../../remotefox/astra/working_machines.md#8-keep-two-readings-apart-through-o).
The second repair always merges the two histories at o.

For the 846 ZL sites beginning qo or cho, the best fixed choice
of spelling by X misses 171 sites. Allowing different choices at
the two o positions misses 170. Fit on other folios with half-counts
and classify ties as separate. [Held errors](classification.tsv)
rise from 171 to 223 even as log loss improves from 0.720 to 0.667
bits per site. The more detailed probabilities sometimes lie on
the wrong side of one half. Both forms remain common after cho.
**The machine can retain the distinction. The simple spelling
rule does not reliably exploit it.**

## Reproduction

Use the repository scripts directory on the Python path. Pass one
existing scratch directory with `--out` to compare.py, reader.py,
double.py, memory.py, o_transfer.py, blocked.py and repair.py in
that order. Compare stdout to report.txt, reader.txt, double.txt,
memory.txt, transfer.txt, blocked.txt and repair.txt respectively.
The TSVs include the word locations and [home 31 key](home31.tsv).
Run trace.py beside that key with standard Python. Compare to trace.txt.

The [first plan](plan.md) predates the counts. The [double check](double_plan.md),
[comparison across o](memory_plan.md), [held test](transfer_plan.md)
and [repair](repair_plan.md) followed inspection. I577 supplies
the reading filters and the separate literal ledger. The two examples
use VM2 motion and retain all six reset targets. Independent SciPy
matching checks candidate positions, the simultaneous constraints
and the alternatives in all four blocked settings.
