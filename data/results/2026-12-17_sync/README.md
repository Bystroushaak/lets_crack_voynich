# Can an opening sign bring a reader back into step? (I574)

```toml
date = "2026-12-17"
name = "sync"
family = "astra"
what = "Read A21 openings from all 68 positions and skip one complete unit in a second reader."
question = "Can an initial sign synchronize a reversible wheel, and do the manuscript openings do so more often than comparable words?"
measure = "Distinct final states, exact convergence, and the fraction of previously divergent pairs that agree again."
null = "Match by hand, language, initial sign and length. Vary contact order with 128 seeds per alphabet and home. Compare imposed resets and permutations."
control = "VM2, independent matching, IT agreement, literal words, q-free runs, paired deletion replay, standard-library demonstration."
script = "data/results/2026-12-17_sync/recovery.py"
verdict = "open"
result = "With the I565 extra p contact, p leaves at most two states. At home 19 pdaiin merges after d in the frozen key but in only 1/128 variants. Six simultaneous resets are possible by construction. No stable A21 advantage."
facts = ["I574"]
commit = "5561bfe8"
scripts = ["data/results/2026-12-17_sync/missed.py", "data/results/2026-12-17_sync/readers.py", "data/results/2026-12-17_sync/recovery.py", "data/results/2026-12-17_sync/sync_joint.py", "data/results/2026-12-17_sync/variation.py", "data/results/2026-12-17_sync/verify_sync.py"]
files = ["alphabets.tsv", "controls.tsv", "example_key.tsv", "frozen.tsv", "joint.tsv", "joint.txt", "joint_plan.md", "largest.tsv", "matched.tsv", "missed.txt", "openings.tsv", "plan.md", "possible.tsv", "readers.txt", "recovery.tsv", "recovery.txt", "traces.tsv", "variation.tsv", "variation.txt", "variation_plan.md", "verify.txt"]
data_in_git = true
filled = "17 Dec 2026"
```

**A missed sign can stop damaging the reading even though the
missing letter remains lost.** [Watch two readers recover at p](../../../remotefox/astra/working_machines.md#7-recover-after-missing-a-unit).
This is a constructed example. The manuscript test below uses
different keys, chosen without selecting for recovery.

## Reading pdaiin on f66r

At [f66r.50.1](https://voynich.rfox.eu/site/g/i/data/scans/f66r.jpg.html#f66r.50.1)
A21 suggests splitting pdaiin into p and daiin. Start 68 readers
in all possible outer positions. Every reader accepts every unit.
The inner disc returns to its home after each stroke. A single
remaining position therefore means all histories have met. No
reader has been eliminated for failing to spell a word.

Given a starting position, each written unit identifies one input
letter. Two readers can still arrive at the same next position
from different starts. Once there, they agree on every later
letter as long as they split the remaining text the same way.
Meeting again does not restore letters already lost or misread.

| Unit just read | Outer positions at home 19 | Outer positions at home 32 |
|---|---|---|
| p | 38 or 42 | 38 or 42 |
| d | 25 | 17 or 20 |
| aiin | 8 | 60 or 57 |

The first partition has 45 and 23 members. At home 19 the readers
still disagree on the letter for d. The following aiin has just
one input reading. The particular convergence depends on the key.
Only one of 128 additional home-19 tables merges by the end of
pdaiin.

### Where p comes from

The [I563 reader](../2026-12-17_unit_reset/README.md) takes one unit
directly under the pointer. That convention never offers p. In the
[I565 sensitivity test](../2026-12-17_qo_coverage/README.md) a p
one unit to the left of the outer pointer is also available.
This happens at 38 in pchchy and 42 in opaiin. The two-position
bound follows directly from that extra convention. It would apply
to the same p inside a line. With the original contacts q always
lands at 53. The sign f is available only on two inner spokes.
At most two of the 68 starts can reach any one destination on f.

Keep the original 17-unit key 999 and compare a second alphabet
called left_p. Replace one non-marker unit by p, require a complete
table and unique concatenation, and maximize coverage on I563 counts.
This replaces am. For both alphabets fill each row by the I563
matching procedure. The choice of home changes how the next unit
uses the retained position. The [single-sign bounds](possible.tsv)
test whether one chosen destination can be required from every
start while keeping a full 17-letter matching in every row.

## Do manuscript openings synchronize more often?

Use [A21](../2026-12-16_attached/README.md) via box.language.attached.
The 1,125 suggestions comprise 324 paragraph and 801 regular line
openings. Excluding f57v and f66r leaves 322 and 796, so the example
above does not contribute to the totals. Require a complete reading
of the first word with its first unit equal to the proposed sign.
The original alphabet reads 138 and 713. The extended one reads
299 and 746. A word outside the alphabet is excluded before testing.
The table reports exact convergence from all 68 starts on left_p.

| Home | Paragraph | Regular line | Paragraph with sign removed | Regular line with sign removed |
|---|---:|---:|---:|---:|
| 19 | 12 / 299 | 0 / 746 | 0 / 299 | 0 / 746 |
| 32 | 50 / 299 | 6 / 746 | 0 / 299 | 0 / 746 |

All these full recoveries start with p. None of the candidate
signs alone synchronizes every reader in these frozen tables.
The paragraph p subset gives 12 and 50 of 161. Agreement at the
same clean IT slot gives 11 and 42 of 143. Every one of the
4,046 readable interior words beginning q synchronizes on the
first unit, as required by the model. [Individual sites](openings.tsv)
also give results after the next word across a clear space.
At home 32, 132 of 557 ordinary openings merge by the second word.
Excluding q anywhere in the two words leaves 16 of 441.

Match each opening with later words of the same hand, language,
first sign and length in units. Average the inside rate in each
group, weighting by the number of openings. This leaves 276
paragraph openings and 727 ordinary line openings with controls.

| Home | Paragraph vs matched inside | Regular line vs matched inside |
|---|---:|---:|
| 19 | 4.35% vs 3.40% | 0.00% vs 0.43% |
| 32 | 16.30% vs 8.19% | 0.83% vs 1.46% |

In 128 other valid assignments per home the paragraph contrast
favours openings 51 times at 19 and 58 times at 32. The ordinary
line counts are 36 and 27. In the home-32 pdaiin check, five keys
merge at d and two more at aiin. The variations reorder available
contacts before matching. They check sensitivity to contact order.
The sampling procedure gives some keys more weight than others. Literal word matches tie by construction.
A position-independent decoder cannot detect a special instruction
that applies only at a physical line break. Lack of a stable
advantage here leaves that possibility open.

## Losing a unit

For every opening take each possible state before one preceding
unit and try all 17 units as the omission. The correct reader
consumes the unit and the damaged reader skips it. Count only
cases where this actually puts them in different positions.
Feed both the identical subsequent observations. This measures
recovery after a state error with the subsequent units correctly
segmented. A skipped stroke that changes later tokenization would
need a separate test. The totals weight states and inputs equally,
without estimating Latin letter frequencies.

At home 19 the extended reader repairs 146,621 of 343,551 such
paragraph trials by the end of the opening word. Omitting the
candidate sign from both continuations gives 66,435. At home 32
the figures are 153,760 and 51,069 of 331,890. Adding an extra
step can help in itself. At home 32 the matched paragraph rates
are 45.82% versus 42.75% inside, and the ordinary line rates are
20.29% versus 23.57%. These are repeated mechanical trials on
the same words. They are not independent manuscript observations.

## Could a designer make it happen?

Keep q as a reset and impose constant destinations for a subset of
the A21 signs. In every state a target determines which spoke the
writer must aim at. Reject assignments that need the same input for
two signs or prevent a full matching for the remaining letters.
The maximum for key 999 is five simultaneous resets including q.
For left_p there are 19 assignments with six resets. All use
**p, d, k, s, y and q**. An example sends them to **38, 25, 56, 6,
3 and 53** respectively. This is a designed alternative, separate
from the two frozen tables. The contact for p still needs the extra
cut. No historical key was recovered.

[The example table](example_key.tsv) brings 194 of 299 paragraph
and 603 of 746 ordinary openings into step after the first sign.
The artificial control assigning each visible unit a fixed cyclic
displacement never repairs a divergent pair. Each displacement
permutes positions, so two distinct positions remain distinct.

## Reproduction

1. The demonstration needs only [missed.py](missed.py) and
   [example_key.tsv](example_key.tsv) together, with standard Python.
   The defaults drop unit three in the invented message solislumen.
   The options are `--start`, `--text` and `--skip`.
2. For measurements put the repository scripts directory on the
   Python path. Give each program the same scratch directory with
   `--out`. Run readers.py and recovery.py for the candidate
   tables, per-site outcomes, matching and traces.
3. Run sync_joint.py to enumerate joint resets and create the
   demonstration key. Run variation.py for the 512 alternative
   assignments. Then run verify_sync.py to check maxima with a
   second matching algorithm and compare paired reads with the
   vectorized state computation.
4. Compare the reports readers.txt, recovery.txt, joint.txt,
   variation.txt and verify.txt respectively. The three plan files
   record the decisions before each stage. The first experiment
   precedes inspection of the individual destinations. The
   simultaneous key and sensitivity checks followed that inspection.
