# What a fresh start hides (I593)

```toml
datum = "2026-12-18"
jmeno = "pointer_start"
rodina = "astra"
co = "Test the effect of shifting the start and separating the follower from the first-pointer rule."
otazka = "Do the earlier starts in I592 fail because the writer needs a reset?"
mira = "Left extensions, exclusive phases, entry contacts and uniquely readable triples."
nula = "Length-matched sets on distinct lines, selection repeated for all 4080 placements, same-line successors."
kontrola = "Two readers, planted resets, 65536 priority maps, even ZL and IT, direct six-word trace."
skript = "data/results/2026-12-18_pointer_start/baseline.py"
verdikt = "open"
vysledek = "Slot 10 forced to pointer 1 blocks 590 internal daiin and 219 dy in outside ZL. A special case at zero reads the last six words of f107r.19 from 16 but only 6 of 590 daiin pairs."
fakta = ["I593"]
commit = "b8d1a7aa"
skripty = ["data/results/2026-12-18_pointer_start/baseline.py", "data/results/2026-12-18_pointer_start/conflict.py", "data/results/2026-12-18_pointer_start/entry.py", "data/results/2026-12-18_pointer_start/phase.py", "data/results/2026-12-18_pointer_start/phase_zero.py", "data/results/2026-12-18_pointer_start/plants.py", "data/results/2026-12-18_pointer_start/priority.py", "data/results/2026-12-18_pointer_start/reselect.py", "data/results/2026-12-18_pointer_start/sensitivity.py"]
soubory = ["baseline.txt", "breadth.tsv", "bridges.tsv", "conflict.txt", "constraints.tsv", "entry.tsv", "entry.txt", "entry_plan.md", "forms.tsv", "free_only.tsv", "home.tsv", "interventions.tsv", "phase.tsv", "phase.txt", "phase_plan.md", "phase_summary.tsv", "phase_zero.txt", "plan.md", "plants.tsv", "plants.txt", "priority.tsv", "priority.txt", "priority_examples.tsv", "priority_plan.md", "ranks.tsv", "reproduce.sh", "reselect.txt", "reselected.tsv", "reselection_plan.md", "sensitivity.tsv", "sensitivity.txt", "sets.tsv", "summary.tsv", "trace.tsv", "windows.tsv"]
data_v_gitu = true
vyplneno = "18 Dec 2026"
```

[Work through f107r.19](../../../remotefox/astra/working_machines.md#when-the-same-input-needs-two-pointers)
· [The three marks](../2026-12-18_pointer_delay/README.md)
· [Trace](trace.tsv)

**The reader gets a privilege at the start of an excerpt.** It
can choose any first pointer. After a space, inputs 10 and 13
always start on pointer 1. This difference alone rules out `dy`
and `daiin` anywhere except at a fresh start under the I592 table.
All counts below keep whole pieces at recorded word breaks and the
q lookahead across spaces. They describe a particular model.

## The entry conflict

| Word | Only input sequence | Pointers | Copy |
|---|---|---|---|
| dy | 10 16 | 3 2 | d · y |
| daiin | 10 12 9 8 | 3 2 1 4 | d · ai · i · n |

Aiming for 10 on pointer 1 gives `o`. No setting of the second
disc can override that instruction. Resetting only the disc to
zero leaves it in force.

Count paragraph-text words on the same eligible lines outside
folios 40, 58, 80 and 108 as in the I592 transfer. At each position
try all pointers in the actual right context. The middle column
counts words with paths, all of which violate the priority rule.
The last column is an optimistic count before checking the actual
predecessor.

| Internal words | No path even at a free start | Free start only | At least one ordinary entry |
|---|---:|---:|---:|
| ZL | 12,216 | 1,013 | 13,305 |
| IT | 12,750 | 1,063 | 13,133 |

Of the 1,013 ZL occurrences, 939 need pointer 3 with input 10,
48 need 2 with 10, 14 need 4 with 10 and 12 need 4 with 13.
These include all 590 internal `daiin` and 219 `dy` occurrences.
IT has 637 and 219 respectively. In ZL, 184 line openings require
a free start versus 177.53 expected when choosing among individually
readable words with the same initial sign on the line. Only 32 lines
offer both kinds of candidate. That comparison gives little evidence
for a special opening signal.

[Entry plan](entry_plan.md) · [Forms](forms.tsv) · [Every affected occurrence](free_only.tsv)
· [Totals](entry.tsv) · [Separate reset interventions](interventions.tsv)

## Can a different priority rule fix this?

Keep the three marks. For each of inputs 10 and 13 independently,
let the pointer selected by the marks choose one of four starting
pointers. The eight digits specify the four answers for 10 followed
by the four answers for 13. For example, `1131` for input 10 keeps
pointer 3 when already there and otherwise selects 1.

Of the 65,536 maps, the unique odd ZL winner is the single change
suggested by `cholal dy` before the search. Also fit a version
requiring all four destinations for 10 and both 1 and 4 for 13.
The first three rows below are fixed maps. The last row uses the
disc position too.

| Inputs 10 / 13 | Odd ZL unique | Even ZL unique | Matched | Even IT unique | Matched | Internal ZL daiin pairs |
|---|---:|---:|---:|---:|---:|---:|
| 1111 / 1111 | 458 | 354 | 371.22 | 328 | 339.13 | 0 |
| 1131 / 1111 | 467 | 367 | 377.44 | 343 | 347.69 | 29 |
| 4321 / 1141 | 441 | 341 | 339.60 | 314 | 317.11 | 122 |
| Keep 3 only at zero | 462 | 357 | 374.28 | 331 | 341.75 | 6 |

The samples contain 12,326 odd ZL, 10,621 even ZL and 10,866 even
IT triples. Matched values average over the I588 same-line successor
assignments preserving first sign and isolated readability. For the
last column, start at zero on the actual preceding word. Only 288
of 590 occurrences have a predecessor readable in isolation. The
local winner adds 29 unique triples and loses 16 on even ZL. It also
loses f40r.5 and f58v.31. Both halves of the book have been explored
before. The two transcriptions share the manuscript.

### Why use the second disc here?

Of the 65,536 maps, **960** preserve all four I592 example pairs
with a unique recorded reading and no shifted reading. Every one
sends 3 to 1 for input 10. None admits `cholal dy cheeody okeeey
cheodaiin aldy` on f107r.19 from any phase. The proposed exception
can distinguish the conflicting contacts directly.

| Passage | After | Pointer selected by marks | Disc | Need for input 10 |
|---|---|---:|---:|---|
| f40r.5 | ar before or | 3 | 10 | 1 for o |
| f58v.31 | kar before okal | 3 | 8 | 1 for o |
| f107r.19 | cholal before dy | 3 | 0 | 3 for d |

Keeping 3 only at zero retains all four examples and connects
the six-word ending on f107r.19. The required start at 16 was
found by trying all 17 positions. Even this change cannot add the
preceding `aiin`. No manuscript mark has been identified that
supplies 16. The walkthrough uses this fitted exception. The
standalone I592 reader retains the original rule.

[Map plan](priority_plan.md) · [Scores](priority.tsv) · [Examples](priority_examples.tsv)
· [Constraints](constraints.tsv) · [Earlier starts](bridges.tsv)
· [Direct reader](phase_zero.py) · [Phase tests](phase_zero.txt) · [Totals](home.tsv)

## How surprising were the earlier failures?

Two shifts in I592 test the same break on f107r.25. Count that
excerpt once. There are six distinct favourable delayed excerpts
per source. ZL has three of length four and three of length five.
IT has four and two. The initial plan misstated the IT mix. Counts
use the lengths in the data. A 3+3 IT check gives 22.96% below
instead of 21.93%.

Take every uniquely readable four- or five-word excerpt starting
at zero with a predecessor on the line. Exclude target lines from
the controls. Prepend the preceding word and count failure if no
complete reading exists. Any input path is accepted. A polynomial
count in [baseline.py](baseline.py) selects at most one excerpt
per line and counts each set matching the length mix once.

| Left extension | Targets failing | Controls failing | Sets with at least that many failures |
|---|---:|---:|---:|
| ZL from zero | 6/6 | 189/235 | 31.60% |
| ZL from any phase | 6/6 | 135/235 | 3.96% |
| IT from zero | 6/6 | 171/210 | 32.48% |
| IT from any phase | 5/6 | 122/210 | 21.93% |

In four of six ZL targets, the preceding word itself has no path.
The other two are `choty` before `oky` on f29r.2 and `cholal`
before `dy` on f107r.19. In IT, f75r.6 permits an earlier start
at `keeor` from 13. The full opening still fails.

### Account for how the six were found

Four favourable ZL excerpts admit only phase zero. Just 19 of the
235 control excerpts do. The favourable excerpts were selected
because the disc distinguished two readings after a delay. Repeat
that selection for all 4,080 placements of the same three actions.
Keep internal starts, count each distinct successful span once and
require a unique recorded reading at the decision. Shifting every
mark back by v is equivalent to starting the disc at v. The direct
reader verifies this identity on the tested spans.

| Placements selecting six | At least as many exclusive zero starts | At least as many left failures at all phases |
|---|---:|---:|
| ZL, 235 placements | 26 with at least four | 28 with six |
| IT, 135 placements | 51 with at least three | 55 with at least five |

The 235 placements and 235 ZL control excerpts are different
populations. The equal totals are coincidental. These comparisons
reuse the manuscript and describe sensitivity to the selection.
They do not establish a reset signal. In the unfiltered four-word
sample, zero ranks fifth including ties in both sources by the
number of spans admitted.

As a check, generate 1,000 continuous samples with random input
slots and 1,000 with a fresh pointer and zero after word one.
Preserve q lookahead. Trying all phases admits all continuous
samples. It also admits 630 reset samples by some continuous path.
The test misses a reset whenever such a path exists.

[Plan](plan.md) · [Windows](windows.tsv) · [Sets](sets.tsv)
· [Phase counts](phase_summary.tsv) · [Sensitivity](sensitivity.tsv)
· [Repeated selection](ranks.tsv) · [Planted messages](plants.tsv)

## Reproduction

Run `sh reproduce.sh` here in the project environment with the
repository's `scripts` directory on PYTHONPATH. A directory argument
sends the outputs there. The word-based and sequential readers
compare all 17 left-extension positions. [priority.py](priority.py)
fits the maps. [conflict.py](conflict.py) checks their intersection
on the four examples. [phase_zero.py](phase_zero.py) independently
reads the fitted exception from the signs.
