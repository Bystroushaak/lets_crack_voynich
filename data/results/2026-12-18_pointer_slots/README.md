# Can other spellings predict the first pointer? (I596)

```toml
datum = "2026-12-18"
jmeno = "pointer_slots"
rodina = "astra"
co = "Recover initial pointer preferences for all 17 slots and test their dependence on row alignment."
otazka = "Do unseen spellings select a pointer more reliably under the fitted alignment than under relative row rotations?"
mira = "Expected correct pointer choices per distinct spelling, exact input collisions and minimum spelling losses."
nula = "999 distinct random relative row shifts for prediction, all 4913 relative alignments for collisions."
kontrola = "Two readers, held-out types, visible prefix exclusion, common rotation, direct vote counts and IT."
skript = "data/results/2026-12-18_pointer_slots/slots.py"
verdikt = "open"
vysledek = "Three inputs give 626.33/767 ZL correct. 611/999 rotations match or beat this. Whole-word input 7 12 16 requires P4 for dary and P1 for lchal."
fakta = ["I596"]
commit = "cfcd1b1f"
skripty = ["data/results/2026-12-18_pointer_slots/check_slots.py", "data/results/2026-12-18_pointer_slots/collisions.py", "data/results/2026-12-18_pointer_slots/slots.py"]
soubory = ["align_it.tsv", "align_zl.tsv", "collision_plan.md", "hits_it.tsv", "hits_zl.tsv", "plan.md", "reproduce.sh", "rotations_it.tsv", "rotations_zl.tsv", "scores.tsv", "slots.tsv", "training_it.tsv", "training_zl.tsv", "types_it.tsv", "types_zl.tsv"]
data_v_gitu = true
vyplneno = "18 Dec 2026"
```

[Previous constraints](../2026-12-18_pointer_constraints/README.md) ·
[Prediction plan](plan.md) · [Follow-up on collisions](collision_plan.md)

### What the other words tell us

Start with `daiin`. Under the fitted table its only path is P3 with
inputs 10 12 9 8. Remove that spelling from the odd-folio training
set. Four other spellings starting with 10 12 9 vote for P3.
Remove **every spelling starting with the visible signs da** and
all four disappear. At the shorter prefix 10 12, two remaining
spellings vote for P1. The shared input prefix helps us describe
a family of written words. The fitted alignment has no demonstrated
advantage in this test.

Use every eligible noninitial word in I595 outside numbered folios
40, 58, 80 and 108. A word can contribute even when its predecessor
cannot be written. Two readers agree on each word's paths with the
actual following initial. Of 26,534 ZL occurrences, 11,545 have
one path. In IT the figures are 26,946 and 11,633. Exclude one
spelling per source whose set of paths changes with context.
That leaves 1,130 distinct ZL spellings and 1,179 in IT. Both
sources describe the same book.

Train on odd numbered folios and score each distinct spelling
on even folios once. Exclude the tested spelling from training
even if it also occurs on odd folios. The stricter version removes
all training spellings sharing the first two visible signs, counting
`ch` and `sh` as one sign each. Use the most popular starting pointer
for the longest available input prefix up to the stated width. A
shorter word ends with a stop when the next input is inspected.
On an unseen prefix back off to a shorter prefix. A tie gives each
leading pointer equal probability. With no votes all four tie.
The input sequences themselves come from reading the written words.
This tests consistency given those sequences. It supplies no Latin key.

| Test | Types | One input | Two inputs | Three inputs | Median for three after rotation | Rotations matching or beating three |
|---|---:|---:|---:|---:|---:|---:|
| ZL, remove spelling | 767 | 458 | 617.83 | 626.33 | 631.83 | 611/999 |
| IT, remove spelling | 789 | 474 | 636.83 | 648.67 | 655 | 647/999 |
| ZL, remove visible prefix | 767 | 269.75 | 174.75 | 174.75 | 178.75 | 522/999 |
| IT, remove visible prefix | 789 | 279.25 | 181.25 | 181.25 | 180 | 491/999 |

[Scores](scores.tsv) also compare improvement over a single input.
For ZL the gain of 168.33 correct decisions is matched or exceeded
by 240/999 rotations. Fix P1 and rotate the other three rows
independently, carrying the special q contact with its cell.
Re-index each inferred input at its actual pointer. Every written
word keeps its paths and each row keeps its circular order. A common
rotation of all four rows leaves scores unchanged. These controls
condition on the chosen table and do not test physical feasibility.

The visible-prefix exclusion deliberately removes many possible
correct votes. Two identical input prefixes on the same initial
pointer normally emit the same opening signs. The low score under
this exclusion is partly mechanical. The rotation comparison is
more informative about alignment.

### Same complete inputs, different pointers

| Inputs | P1 | P2 | P3 | P4 |
|---|---|---|---|---|
| 7 12 16 | l · ch · al | | | da · r · y |
| 10 9 8 | o · p · od | ka · i · n | | |
| 10 9 16 | o · p · al | | | r · k · y |
| 16 10 14 | | y · o · l | | sh · d · ar |

These are all four collisions of length at least three in ZL and IT.
The table shows only the affected spellings. In ZL, `dary` occurs
15 times and `lchal` five times in this sample. Even inspecting the
entire current input word cannot distinguish them. We found no
repeated unique preceding path shared by these two spellings.

Across all lengths ZL has 13 conflicting sequences. If the starting
pointer depends only on the current input word, at least 15 of
1,130 spellings must be omitted. Among all 4,913 relative alignments
including the original, 2,976 lose at most 15, with a median loss
of 14. For IT the observed loss is 17 and the median 16.

With identical preceding paths there are five groups where the
same two-word positions are supported by both transcriptions
for both variants. After `daiin`, `chor` or `aiin`, input 10 can
require `o` or `d`. After `sar` or `daiin`, input 16 can require
`y` or `sh`. None has both variants at the first gap of a line
with agreement. Earlier state and uncertain spaces remain possible.
These conflicts constrain a word-only writer under this table.

### Data and reproduction

* [Per-slot counts](slots.tsv) use slot 0 for totals. Unanimity
  requires at least two training spellings at the effective prefix.
* [ZL votes](types_zl.tsv) and [IT votes](types_it.tsv) list votes
  in P1 to P4 order. Index 0 excludes the spelling and index 1
  excludes the visible prefix. The suffix is the maximum width.
  Credits are in twelfths. Example locations use the first occurrence
  in either fold.
* [ZL collisions](hits_zl.tsv) and [IT collisions](hits_it.tsv)
  give one-based positions of the second word. The left trace has
  the starting pointer followed by the inputs. A dash means no
  unique preceding path. The mixed flag is computed before filtering
  for transcription agreement.
* [ZL rotations](align_zl.tsv) and [IT rotations](align_it.tsv)
  cover all relative angles in whole slots. The prediction controls
  in `rotations_*.tsv` use the same credit units as the vote files.

With the project environment active, run from the repository root.

```sh
export PYTHONPATH="$PWD/scripts" && cd data/results/2026-12-18_pointer_slots && sh reproduce.sh "$(mktemp -d)"
```

The check script recomputes 9,336 predictions directly from the
training lists and 74 alignment counts per source using input tuples.
