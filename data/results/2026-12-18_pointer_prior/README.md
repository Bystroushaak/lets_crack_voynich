# At a gap, does it matter where the previous word ended? (I598)

```toml
datum = "2026-12-18"
jmeno = "pointer_prior"
rodina = "astra"
co = "Condition the next pointer on inferred inputs, the preceding pointer and the final written sign."
otazka = "Does the previous pointer help select among the conflicting spellings in I596?"
mira = "Ordered pairs sharing both pointer choices, conditional permutations, prediction scores and unreachable transitions."
nula = "9999 conditional permutations, fixed final signs, converse test, same line and same Currier language."
kontrola = "Two readers, firm gaps in both sources, 170595 writer replays, odd to even selection of a half-turn mark."
skript = "data/results/2026-12-18_pointer_prior/prior.py"
verdikt = "open"
vysledek = "At firm gaps the P4 to P4 excess falls from 31.88 to -0.31 after matching the final sign. 458/3282 pairs fail even with arbitrary incoming phase and optional continuation."
fakta = ["I598"]
commit = "b64468f4"
skripty = ["data/results/2026-12-18_pointer_prior/contacts.py", "data/results/2026-12-18_pointer_prior/converse.py", "data/results/2026-12-18_pointer_prior/endings.py", "data/results/2026-12-18_pointer_prior/other_words.py", "data/results/2026-12-18_pointer_prior/prior.py", "data/results/2026-12-18_pointer_prior/verify_prior.py"]
soubory = ["blocked.tsv", "bounds.tsv", "cells.tsv", "contacts.tsv", "converse.tsv", "final_signs.tsv", "followup.md", "marks.tsv", "matched.tsv", "mechanism.tsv", "other.tsv", "plan.md", "reproduce.sh", "reverse_plan.md", "selected.tsv", "sites.tsv", "tests.tsv", "transfer_plan.md"]
data_v_gitu = true
vyplneno = "18 Dec 2026"
```

[Previous collisions](../2026-12-18_pointer_slots/README.md) ·
[Initial plan](plan.md) · [Ending controls](followup.md) ·
[Converse](reverse_plan.md) · [Transfer](transfer_plan.md)

## A concrete ambiguity

In [I596](../2026-12-18_pointer_slots/README.md), inputs 7 12 16
require P4 for `dary` and P1 for `lchal`. Only seven ZL occurrences
have a unique preceding path. Six are `dary`. At f114r.6 the path
for `ykar` ends on P3 before `dary`. At f113v.19 the path for
`ched` also ends on P3 before `lchal`. The two pairs have different
left words. Only the former has same-position word agreement in IT.
The previous pointer alone cannot resolve this example under ZL.

## What carries across a space?

[Sites](sites.tsv) are adjacent words with exactly one path each
from free starts in their recorded right context. Keep I596 outside
paragraph lines, excluding folios 40, 58, 80 and 108. Position is the
one-based index of the right word. The firm subset requires a dot
between the words and identical words, positions and paths in both
transcriptions. It contains 3,282 sites from the same manuscript.

Group sites by the incoming input sequence. Only groups varying in
both previous and required pointer can change the statistic. Within
these groups count ordered pairs of distinct sites sharing both
pointers. Randomly reassign predecessors within each group, keeping
both margins fixed. The expected count per group is the product of
the two counts of ordered matches divided by the number of ordered
pairs. The tables report the number of draws at least as large as
the observation in the column `ge`. This descriptive comparison
does not account for all dependencies among neighbouring words.

| Inputs fixed, firm subset | Sites in varying groups | Matching pairs | Expected | Draws at least as large out of 9,999 |
|---|---:|---:|---:|---:|
| Entire incoming word | 38 | 82 | 77.55 | 3,020 |
| First two inputs | 791 | 44,784 | 44,610.25 | 3,627 |
| First input | 3,278 | 380,892 | 373,462.23 | 0 |
| First input and previous final sign | 2,071 | 231,718 | 231,398.34 | 1,281 |
| First input and same line | 139 | 16 | 16 | 5,846 |

[Tests](tests.tsv) use width 99 for whole words. [Additional controls](matched.tsv)
count `ch` and `sh` as single signs. Each restriction changes support.
The whole-word comparison has very little power. A dependence at the
first slot alone need not narrow a choice between two full readings.

[Pointer residuals](cells.tsv) give observed transitions minus their
expected counts, conditional on the specified input prefix. With just
the first slot fixed, the largest positive firm residual is P4 to P4.
It is +17.98 on odd and +14.75 on even folios, +31.88 pooled. Fix
the previous final sign as well and the pooled residual is -0.31.

| Previous end on P4 | Slot | Firm sites | Next starts on P4 | Expected given incoming first slot |
|---|---:|---:|---:|---:|
| n | 8 | 668 | 161 | 127.81 |
| l | 14 | 442 | 75 | 66.09 |
| r | 10 | 247 | 42 | 53.24 |

[All final contacts](contacts.tsv) · [Residual by ending](final_signs.tsv).
On P4 these endings also specify the last input. A sign effect and a
mechanical position effect can look identical here.

[Reverse test](converse.tsv). Within groups sharing the last pointer
and first incoming input, count matches on previous final sign and
required pointer. Firm sites give 266,866 versus 263,261 expected.
None of 9,999 draws reaches the observation, also when the two folio
halves are tested separately. The ending carries information beyond
the previous pointer at this resolution.

## Prediction on different words

[Exploratory scores](other.tsv) use odd folios for training and even
folios for testing. The baseline uses the last pointer and the incoming
prefix with one pseudocount per pointer. Refine within a visible ending
using four pseudocounts in the baseline proportions. The repeat control
adds the same extra weight in the proportions of the full eligible
group. Tied leaders split credit equally. Both halves had already been
examined when this analysis was designed.

With one incoming input and the entire preceding spelling excluded
from training for each prediction, expected correct choices rise from
992.83 to 1,010 of 1,553 firm sites. The ending saves 0.01137 bits per
site against the repeat control. With two incoming inputs the gain
is three choices and 0.00345 bits. Excluding only identical word pairs
at width one gives 994.5 versus 988 correct. The top choice advantage
depends on how the neighbours are withheld.

## Hard limits of the current rule

[Bounds](bounds.tsv) use the [narrow I594 writer](../2026-12-18_pointer_bench_entry/README.md).
Allow any disc phase independently at each gap, then allow an ordinary
counterclockwise step across it as well. This is a generous upper
bound on reachable transitions. It gives no continuous passage.

| Sample | Eligible pairs | Active at some phase | Only continuous | Impossible |
|---|---:|---:|---:|---:|
| ZL | 5,030 | 4,263 | 28 | 739 |
| IT | 5,005 | 4,250 | 25 | 730 |
| Firm | 3,282 | 2,813 | 11 | 458 |

[Blocked contacts](blocked.tsv) · [By slot](mechanism.tsv).
Of the 458 firm failures, 31 involve priority inputs 10 or 13.
The other 427 need the opposite pointer and cannot use the special
move to P4. For example, [f13v.8](https://voynich.rfox.eu/site/g/i/data/scans/f13v.jpg.html#f13v.8.3)
has `daiin y`. The first path ends on P4. Input 16 needs P2 for
`y`. Active moves reach only P4, P1 or P3. Continuation gives P3.
A different earlier phase cannot help under this rule.

[Try one extra half-turn](marks.tsv) at any of the 14 unused positions.
Start each two-word excerpt at phase zero, advance by the left word's
net displacement, keep priority rules and score active gaps. Both
odd ZL selection procedures [pick zero](selected.tsv). The change gains
105 and loses 92 on odd ZL. On even ZL it gains 74 and loses 88.
Restricting to actual first gaps on even ZL gives nine gains and ten
losses. The mark does not transfer.

## Reproduction

Run from the root with the project environment active.

```sh
export PYTHONPATH="$PWD/scripts" && cd data/results/2026-12-18_pointer_prior && sh reproduce.sh "$(mktemp -d)"
```

The check replays every pair at 17 phases, checks the continuation
pointer, recomputes the primary counts directly and compares a small
shuffle distribution with exact enumeration.
