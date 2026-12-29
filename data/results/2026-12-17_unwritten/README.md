# What if the unwritten signs are commands? (I558)

```toml
date = "2026-12-17"
name = "unwritten"
family = "astra"
what = "Use VM2 for the I555 shared turn and let rare row signs or marked output items trigger a different action."
question = "Do the actual five positions give better continuous readings than displaced positions? Can a command copy the input letter?"
measure = "Held ZL pair and triple coverage across five folio folds, then complete paths on 4946 gapless strips."
null = "No commands, 16 displaced flag layouts, within-strip character shuffles and 16 cyclic shifts of the demonstration Latin alphabet."
control = "Planted five-command recovery, all VM2 cells, I555 agreement on every strip at both homes, explicit paths and unit-boundary controls."
script = "data/results/2026-12-17_unwritten/commands.py"
verdict = "partly"
result = "At home 32 the five marks lead the pair and triple screen but rank 14/17 on whole strips. Requiring literal copies to be complete transcription units removes 951 of 1133 apparent gains at home 19."
facts = ["I558"]
commit = "94b61885"
scripts = ["data/results/2026-12-17_unwritten/commands.py", "data/results/2026-12-17_unwritten/vm_contacts.py", "data/results/2026-12-17_unwritten/continuous.py", "data/results/2026-12-17_unwritten/literal.py", "data/results/2026-12-17_unwritten/boundaries.py", "data/results/2026-12-17_unwritten/audit.py", "data/results/2026-12-17_unwritten/verify.py"]
files = ["plan.md", "details.md", "shared.vm2", "vm.txt", "plant.txt", "commands.txt", "rotations.tsv", "transfer.tsv", "uniform.tsv", "rotated.tsv", "keys.tsv", "literal.tsv", "boundaries.tsv", "audit.tsv", "individual.tsv", "paths.tsv", "verify.txt"]
data_in_git = true
filled = "17 Dec 2026"
```

**A short-window winner falls to 14th of 17 on whole strips.** Another
attractive idea, copying a plaintext letter directly, gets most of its
extra coverage by splitting transcription units. Neither result identifies
a historical operation.

## Which part of the wheel gives the command?

The owner suggested that a mark missing from ordinary writing might
tell the operator what to do. We separated two moments in a stroke.

1. Choose any copy of an input letter on row 2. Its position might
   carry a command. The five candidate positions in each quarter are
   5, 10, 13, 14 and 17, labelled v, 169v, 170, 171 and 172. We also
   tried leaving v ordinary. There is one strip containing v.
2. Turn both discs to that copy, as in [I555](../2026-12-16_return/README.md).
   Alternatively the command might be on an inscription reached *now*.
   Check the entire outer item and the chosen inner item. On our 68
   spokes these hits are on ring 1 at 1 and 6, ring 3 at 43, 56 and
   67, and ring 4 at 11 and 24–26. The last three spokes touch one
   item. A mark outside this grid cannot fire.
3. Apply the command once. Keep the final outer position. The inner
   disc returns home. Never emit a command mark. In an ordinary stroke
   write an outer piece followed by an inner piece. The operator may
   choose either inner track and skip at most one internal o per stroke.

This is the permissive reader of I555. It allows a fresh hidden input
letter on every stroke. It does not impose a plaintext distribution,
the two constructed arrows or the deterministic copy rule of I557.
A successful path only establishes that at least one sequence exists.

### One stroke per word

For each candidate position try no change, one place in either direction,
a quarter in either direction or a half turn of the outer disc before
reading. Fit the 7,776 assignments on four folds by pair count and score
the fifth. In a triple both pairs must share the same middle contact.
The 17 layouts are rotations of the flag positions relative to the
inscriptions. Each gets the same search.

| Home | No shift, pairs | Actual flags, pairs | No shift, triples | Actual flags, triples | Rank in both |
|---|---:|---:|---:|---:|---:|
| 19 | 5,319 | 5,792 | 1,302 | 1,572 | 6/17 |
| 32 | 5,101 | 5,722 | 1,224 | 1,552 | 1/17 |
| Total tested | 8,095 | 8,095 | 3,726 | 3,726 | |

At 32 all five fits give **+17, +17, −17, +34, +17** in the order
above. The next best layouts score 5,698 pairs and 1,527 triples.
Both homes were already known. Fold fits share training material and
the two ranks use overlapping words. See [all settings](rotations.tsv).

**Remove spaces and keep the state across the strip.** At 32 we took
each layout's most frequent fitted assignment and allowed several
strokes per word. The actual layout gains 98 strips and loses 70,
moving from 1,731 to **1,759 of 4,946**. Thirteen displaced layouts
do better, up to 1,824. This [exploratory transfer](transfer.tsv)
reuses ZL. Each strip starts anywhere. Strips contain at least three
clean words in a paragraph line, excluding f57v and f66r.

### One action for all five marks at home 19

Each column counts complete strips. The shuffle permutes characters
within each strip once. It destroys writing conventions as well as order.

| Action | Input | Shuffled | Output | Shuffled |
|---|---:|---:|---:|---:|
| Ordinary | 1,750 | 93 | 1,750 | 93 |
| Outer quarter | 1,812 | 92 | 1,768 | 94 |
| Jump to next marked row position | 1,677 | 90 | 1,751 | 94 |
| Outer alone | 2,011 | 122 | 2,049 | 131 |
| Ring 3 alone | 1,816 | 114 | 1,916 | 115 |
| Ring 4 alone | 2,007 | 120 | 1,944 | 120 |
| Other inner track | 1,750 | 93 | 1,750 | 93 |
| Reverse the two pieces | 1,968 | 117 | 1,760 | 95 |
| Copy input letter | 1,685 | 103 | 2,883 | 431 |
| Fixed substitution oeyda | 1,714 | 104 | 1,887 | 111 |
| Any character except v | 4,945 | 4,945 | 4,945 | 4,945 |

An input-triggered track swap merely relabels two free choices.
The wildcard illustrates what happens when the command can write
a different character each time. In the [120 fixed keys](keys.tsv)
the maximum is 1,721 for inputs and 1,887 for outputs. The output
inventory never calls the 169v slot. See [four and five marks](uniform.tsv)
and [displaced inputs](rotated.tsv). We ran every comparison on the
full sample, including the planned 400-strip diagnostic.

## Why literal copying looks so good

Assign the toolkit demonstration alphabet `abcdefghilmnorstu` to row 2.
On a marked output contact write the input letter alone. The alphabet
leads [17 cyclic placements](literal.tsv). Suppress i and coverage
falls from 2,883 to 2,185. Permit only i as a copy and it reaches 1,848.
The gain depends on combinations of letters.

There is a problem with treating one character in the EVA transcription
as one mark on the page. For example, the toolkit reads `daiin` as
`d` and `aiin`. A path might get through by copying just one i.

| Allowed stroke boundaries | Ordinary | With copying | Gain | Alphabet rank |
|---|---:|---:|---:|---:|
| Anywhere in EVA | 1,750 | 2,883 | 1,133 | 1/17 |
| Only copy complete single-character units | 1,750 | 1,932 | 182 | 3/17 |
| Also end every stroke between units | 1,747 | 1,930 | 183 | 3/17 |

Thus **951 of 1,133 gains require a partial-unit copy** under the
toolkit segmentation. The first restriction only removes paths.
The second also changes the baseline. Both preserve the original word
boundaries for identifying units, then allow strokes across spaces.
Neither constrains the internal join within a two-piece stroke.
See [boundary checks](boundaries.tsv).

### Which units account for the difference?

Protect one family at a time from partial literal copying. In the
third column count only strips containing that unit and accepted before
the restriction. The final column counts how many of those strips lose
*every* path. Counts overlap across rows.

| Unit | Contains | Accepted before | Lost |
|---|---:|---:|---:|
| aiin | 2,306 | 1,273 | 1 |
| ain | 1,144 | 398 | 398 |
| air | 392 | 146 | 146 |
| am | 536 | 289 | 118 |
| Benched gallows | 1,491 | 202 | 202 |
| ch | 4,012 | 2,276 | 30 |
| sh | 2,425 | 1,370 | 36 |

The inventory itself is asymmetric. A single ordinary piece can give
`aiin` at 11 ring/spoke contacts, including adjacent spokes touching
the same item. There are zero such contacts for `ain` or `air`.
This explains why the counts provide no independent support for the
Latin key. They do not determine what the number of i strokes means.

At f11r.5, starting at word 6, one path through `daiin cthy d` emits
`daiin | c | t | h | yd`. The three copies reproduce the transcription
of one bench. This would require an explanation of how separate strokes
become one written sign. [Paths](paths.tsv) give one example per family
with one-based indices. [Family counts](audit.tsv) and [individual a
units](individual.tsv) use the project's UNIT segmentation. This
diagnostic makes no new visual identifications.

## Implementation and checks

[VM2](../../../scripts/vm2/README.md) compiles [the shared turn](shared.vm2).
The C table gives the contacted pair of spokes and the carried state.
Python uses inverse tables and bit sets to fit assignments and propagate
all reachable positions across possible cuts. I278 already has the six
moves on output hits. We reuse its move table and the instruction test
from I287. Here the fit applies to *input* marks and the continuous
reader also tests commands at output contacts.

* All 55,488 table entries match direct arithmetic. Synthetic triples
  recover all five planted commands in each fold. A direct replay checks
  sampled pairs and triples. The calibration uses legal inputs biased
  toward long outputs and does not model natural language.
* With commands off, the path search agrees with I555 on every strip
  at both homes under the same v filter. Explicit set propagation
  checks 1,176 paths against the bitset implementation using the same
  edges. No validation of the physical interpretation is implied.
* [Plan](plan.md) and [decisions](details.md) distinguish the initial
  tests from exploratory follow-ups. The latter reuse the same material.
  Coverage does not establish a unique decryption, a usable encoder
  or a historically plausible distribution of input letters.

## Reproduction

Use the repository Python environment in this directory with the
repository's scripts directory on the Python import path. Keep outputs
in the current directory so that the transfer stage sees rotations.tsv.

1. Run `vm_contacts.py` to check the VM2 transition tables against arithmetic. The saved output is vm.txt.
2. Run `commands.py` without options to recover the planted settings in plant.txt.
3. Run `commands.py` with `--out .` for rotations.tsv and the report in commands.txt.
4. Run `continuous.py` with stage `transfer` for transfer.tsv at home 32.
5. Use stage `uniform` for uniform.tsv at home 19.
6. Use stage `rotated` for the displaced layouts in rotated.tsv.
7. Use stage `keys` for both substitution grids in keys.tsv.
8. Run `literal.py` for literal.tsv with rotated alphabets and suppressed letters.
9. Run `boundaries.py` for the restrictions in boundaries.tsv.
10. Run `audit.py` for audit.tsv, individual.tsv and the witnesses in paths.tsv.
11. Run `verify.py` for the path checks recorded in verify.txt.
