# Does the alignment of the two inner rings matter? (I569)

```toml
date = "2026-12-17"
name = "inner_shift"
family = "astra"
what = "Keep the I567 single-unit writer. Rotate or reflect only ring 4, then rebuild all invertible keys."
question = "Does the arrangement on the project grid allow unusually many keys or predict which intervals are readable?"
measure = "Number of joined keys and held sites after selecting key and home by training coverage."
null = "All 34 relative offsets in both orientations. Follow-up with 999 paired column shuffles of ring 4, with and without reselecting the alignment."
control = "Second matching algorithm, equivalence of opposite offsets, VM2 motion, all original scores and explicit collisions that rejoin at 53."
script = "data/results/2026-12-17_inner_shift/inner_shift.py"
verdict = "open"
result = "Six usable keys at zero. Three other alignments admit any. At zero 17/119 feasible shuffles match 256/448 held. Searching all alignments selects shift 2 with 236/448, matched by 965/984 feasible shuffles."
facts = ["I569"]
commit = "31d43c23"
scripts = ["data/results/2026-12-17_inner_shift/diameters.py", "data/results/2026-12-17_inner_shift/inner_shift.py", "data/results/2026-12-17_inner_shift/shifted_text.py", "data/results/2026-12-17_inner_shift/verify_shift.py"]
files = ["diameter_plan.md", "diameters.tsv", "diameters.txt", "grid.tsv", "grid.txt", "plan.md", "shift_keys.tsv", "shift_scores.tsv", "shifted.txt", "verify.txt", "winners.tsv"]
data_in_git = true
filled = "17 Dec 2026"
```

[The machine](../../../remotefox/astra/working_machines.md) has a
fixed ordinary output for each of 17 letters. The outer disc
replaces that output by qo whenever its marked diameter reaches
the pointer. Leave the outer disc alone. Slide ring 4 under ring 3.
Can we still choose 17 different ordinary outputs and recover the
input from the joined output?

## The two neighbours fail

On the project grid, each neighbour one spoke away allows at most
15 distinct assignments on odd spokes and 16 on even spokes.
The original allows 17 on odd spokes. With 68 spokes, a change by
34 exchanges the ends of each diameter and leaves the options
identical. Only four of 68 settings (34 per direction) work after
testing both parities. All four use odd spokes.

| Ring 4 | Keys | At home 19, held | Selected home | Train / 1,767 | Held / 448 |
|---|---:|---:|---:|---:|---:|
| Original | 6 | 209 | 7 | 1,099 | 256 |
| Forward 2 | 3 | 210 | 7 | 1,105 | 236 |
| Forward 8 | 3 | 246 | 11 | 1,088 | 249 |
| Reflected 20 | 1 | 239 | 13 | 1,051 | 248 |

The original has the best held score of the four when the home is
free, and the worst with home 19. Including unavailable settings as
zeros gives ranks 1 and 4 of 68 respectively. Among forward settings
alone those ranks are 1 and 3 of 34. At home 19 the last two rows
can write qokeedy. With fitted homes all four can. The table shows
local IDs in [winners.tsv](winners.tsv). Local key 5 at shift zero is
key 52 in [I567](../2026-12-17_inner_key/README.md).

### Why the same ordinary signs keep coming back

There are just 18 possible ordinary units across these contacts.
Keeping a requires dropping a member of each of the disjoint pairs
{al, l} and {ar, r}. Otherwise the joined text has two readings.
There is only room to drop one unit. Thus every usable key omits a
and keeps the same 17 others. All have the same vocabulary ceiling
of 1,598 of 2,215 sites, or 841 of 1,378 spellings. The differences
in coverage come entirely from when qo interrupts the spelling.

Could a forced qo distinguish the two readings? Start just after qo.
Choose the same lead letter to reach a convenient displacement, or
omit it to stay at zero. Write al in one step or a then l in two.
Each of the three steps rules out only one starting displacement
because it would force qo. At least 14 of 17 starts remain. On each
path choose the input that forces qo next. This yields identical
text and identical final position 53. The same argument applies to
ar. The replay finds 138 al and 40 ar witnesses, tested at all 17
homes per assignment. Every one of the 13 surviving assignments
remains distinct even after allowing translation and nonzero
rescaling of the residues. The resulting 221 decisions about which
spellings are possible are all different.

## An alignment chosen in advance versus a search

The follow-up permutes the 17 columns of ring 4 as groups of four
copies. More precisely, for zero-based spoke p, use the column
(p + d) mod 17, or (d − p) mod 17 under reflection. Look up the
permuted column and retain the parity of that ring-4 spoke before
permutation. Take both ends of the resulting diameter. Use one
permutation per draw across all comparisons. Repeat the entire
selection on training sites. Resolve ties by the ordered unit tuple,
then the smaller home. An unavailable draw has score zero and a dash in the units field.

| Search allowed | Usable draws / 999 | At least six keys at one setting | Actual held | Draws matching or beating held |
|---|---:|---:|---:|---:|
| Original alignment only | 119 | 21 | 256 | 17 |
| All forward | 920 | 316 | 236 | 887 |
| Both orientations | 984 | 525 | 236 | 965 |

The 17 of 999 in the first row includes 880 draws that could never
compete. Among feasible draws it is 17 of 119. When allowed to search
for the alignment, training selects forward 2. That choice sacrifices
20 held sites. The real grid is relatively good at *providing* keys
at the designated zero. There is little reason here to identify a
historical alignment from its score on text. The project grid itself
is a reading of the drawing, and the model was developed after seeing
the corpus. These comparisons reuse the [I567 panel](../2026-12-17_inner_key/panel.tsv).
They are exploratory. Each interval starts at an assumed qo reset.
A feasible interval does not establish a Latin reading.

## Reproduction

1. Put the project scripts directory on the Python path. Give each
   program the same empty scratch directory via `--out`. Run
   `inner_shift.py` for the grid and keys. It checks matching capacity
   independently and compares the originals to I567.
2. Run `shifted_text.py` for all scores and per-setting winners.
   This uses the shared turn table and checks the residue rule.
3. Run `verify_shift.py` to test collisions and compare the compact
   prefix calculation in `diameters.py` with physical replay.
4. Run `diameters.py`. Draw zero is the identity. Here the mode
   called fixed fixes alignment only, while fixed in the earlier
   winners table fixes the home. Compare each program's standard
   output with grid.txt, shifted.txt, verify.txt and diameters.txt
   respectively. The two plans give the order of the tests.
