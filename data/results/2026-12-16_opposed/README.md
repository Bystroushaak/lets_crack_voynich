# Opposite turns cannot write most lines in two pieces per word (I553)

```toml
date = "2026-12-16"
name = "opposed"
family = "astra"
what = "Advance two independently set discs in opposite directions and take one piece from each hit item."
question = "Can each word be written in one movement under a shared sum of spoke positions?"
measure = "Ceilings with settings free per word or per line, then held-out coverage under a reusable setting."
null = "199 independent permutations of spoke entries on each inscription ring, refitting all sums and ordered ring pairs."
control = "Direct enumeration, artificial writers, full inventory, optional internal omission, IT and stricter boundaries."
script = "data/results/2026-12-16_opposed/opposed.py"
verdict = "no"
result = "With two arbitrary contiguous CANON fragments from different rings, 3,278 of 5,621 words can be formed. One ring pair and sum per line cover 2,339 words and 13 complete continuations."
facts = ["I553"]
scripts = ["data/results/2026-12-16_opposed/opposed.py", "data/results/2026-12-16_opposed/parts.py", "data/results/2026-12-16_opposed/verify.py"]
commit = "de5edab4"
files = ["controls.tsv", "examples.tsv", "inventory.tsv", "lines.tsv", "outside.tsv", "parts.tsv", "plan.md", "repair_plan.md", "run.txt", "scores.tsv", "sites.tsv", "unit/controls.tsv", "unit/examples.tsv", "unit/inventory.tsv", "unit/lines.tsv", "unit/outside.tsv", "unit/parts.tsv", "unit/run.txt", "unit/scores.tsv", "unit/sites.tsv", "unit/verify.txt", "unit/writers.tsv", "verify.txt", "writers.tsv"]
data_in_git = true
filled = "16 Dec 2026"
```

**Only 13 of 745 line continuations fit even with a separate setting
for each line.** The first problem comes before turning anything.
Of 5,621 words, only 3,278 can be made from two nonempty contiguous
pieces on different inscription rings, even with arbitrary positions.
Keeping a pair of rings and a sum of positions for a line reduces the
count to 2,339. Reusing the best fixed setting across folios reaches
1,414. Shuffling spoke layouts reaches that score in 58 of 199 trials
(mean 1,375.56). These are counts of possible spellings.

## Why a sum?

When one disc advances by as many places as the other retreats, the
two positions still add to the same number modulo 68. For example
31 and 13 can move to 18 and 26. Both add to 44. This works even if
the hidden message chooses a different movement each time.

[I552](../2026-12-16_twosettings/README.md) tried two word initials.
Here a single plaintext input and one of four copies can select any
of the 68 places **for each word**. Read one piece from each disc
simultaneously. The pieces must spell the entire written word. This
one-input, one-word assumption is mine. A series of letters spelling a
word, unequal steps, extra signs or a new state inside a word would
change the problem.

Start with ordinary A21 lines opening with an attached `d`, `s`,
`t` or `y`, at least three words. Omit the opening word. The
headline excludes f57v and f66r, including the I290 example. This
exclusion was added after the initial run. The [full scores](unit/scores.tsv)
also include all 750 ZL lines, the 785 IT lines from the same
manuscript, and a ZL check restricted to certain words with plain
boundaries or a line end. No word break is repaired.

## How much does freedom to cut help?

At a row spoke take the item met on each ring. A gap offers nothing.
Count positions rather than degrees. The [plan](plan.md) calls for
whole CANON units in the generous test. On 16 December I corrected
the first run, which used `two_discs.Discs.drawn()` and thus individual
wheel signs. The [CANON run](unit/scores.tsv) retains all 68 row signs
and uses `cut.UNIT` on rings 1, 3 and 4. The earlier [sign cut](scores.tsv)
is a sensitivity check. Its generous ceilings outside the reserved
pages are 3,619 words at arbitrary positions, 2,726 under one sum per
line and 16 complete continuations.

| CANON on 5,621 words | Free per word | Free per line | Fixed sum | Set one | Set both |
|---|---:|---:|---:|---:|---:|
| Head and tail through the touched units | 2,059 | 1,046 | 256 | 164.5 | 202 |
| Head and tail by counts along the row | 2,419 | 1,298 | 389 | 262 | 297 |
| Any contiguous piece of each item | 3,278 | 2,339 | 1,414 | 1,220 | 1,231 |

The last row even allows a piece to miss the spoke that selected the
item. [Per-word availability](unit/sites.tsv), [example cuts](unit/examples.tsv)
and [line ceilings](unit/lines.tsv) are included. A separate setting per
line chooses among six ordered ring pairs and 68 sums after seeing the
entire line. Even that generous choice covers only 13 continuations in
full. Both stricter rules cover one each.

The final three columns use a common ring pair and a starting sum fitted
on four whole-folio folds and applied to the fifth. Sum the held-out
scores, averaging ties within each fold. For the two sign-dependent
columns change the sum by the distance from `y` to the opening sign,
or twice that distance, in either direction. A change to both discs
in opposite directions at setup would leave the sum fixed. The same
[199 shuffled layouts](unit/controls.tsv) reach the two sign-dependent
scores in 96 and 84 cases, with means of 1,215.90 and 1,221.91.
Use the columns beginning with `outside_` for this comparison.
The permutations preserve item frequencies at spokes and allow the
same search. They destroy the neighbourhoods of the inscription.

## Three failures that look alike

A [follow-up](repair_plan.md) after seeing the missing forms asks
what else would be needed. Permit any items, including those between
spokes. This adds no ZL word in the basic two-piece calculation.

| Word | Occurrences | A way to write it with one rule relaxed |
|---|---:|---|
| `qokeey` | 63 | Take `q` from `qokar` and all of `okeey`. Both items are on ring 1. |
| `qokeedy` | 50 | Take `qok` from `qokar` and `eeody` from ring 4 `oteeody`. Omit the internal `o`. |
| `qokedy` | 49 | Use `qok` and `eody`, omitting the same `o`. |

These are [inventory examples](unit/parts.tsv), with positions completely
free. The [outside sample](unit/outside.tsv) gives the gains over 3,278
when each change is allowed **alone**.

- Both pieces on the same ring add 130 tokens across 40 types.
- Allowing one disc to stay silent adds 257 tokens across 14 types.
  For example, `aiin` occurs 83 times. A single CANON unit cannot
  supply two nonempty pieces under these cuts.
- Omitting a single internal `o` from one piece adds 162 tokens across
  22 types, of which 108 tokens start with `qok`. Omitting `e` adds
  50 tokens across 33 types. After excluding all `qok` words the gains
  are 54 tokens across 16 types for `o` and 41 across 31 for `e`.
- Any one internal omission adds 256 tokens across 92 types. These
  changes do not explain when the writer would use them.

## Reproduce

From the repository root set `PYTHONPATH=scripts`. Run `opposed.py`,
`parts.py` and `verify.py` here in order with `--atom unit --out run/unit`.
Repeat with `--atom sign --out run`. Capture stdout of the first and
last scripts as `run.txt` and `verify.txt` in the matching output directory.
[Direct enumeration](unit/verify.txt) checks all 2,111 observed ZL and IT
types at 408 settings per rule. [Artificial writers](unit/writers.tsv)
recover all 655 outputs at the correct setting. They repeat the same
possible steps across folds as an implementation check. This does
not measure sensitivity to a weak or noisy mechanism.
