# Can the pointers write to separate streams? (I582)

```toml
date = "2026-12-17"
name = "pointer_streams"
family = "astra"
what = "Read four pink pointers at one angle into different parts of the manuscript."
question = "Can simultaneous outputs supply the inventory and the aligned columns of the prose?"
measure = "Maximum inventory matched and exact column hits for lines, words and strips."
null = "Perturb the arm spacing, shift streams and permute whole words within each line."
control = "Whole turn counts, ZL, IT, two bench expansions, planted streams and an unrestricted alignment relaxation."
script = "data/results/2026-12-17_pointer_streams/inventory.py"
verdict = "open"
result = "38,411 whole turns use all but one in-alphabet sign in ZL. Four aligned lines give 6511/89128 columns versus 6503 at the median shift. No support for the tested alignments."
facts = ["I582"]
commit = "6b6ce385"
scripts = ["data/results/2026-12-17_pointer_streams/aligned.py", "data/results/2026-12-17_pointer_streams/inventory.py", "data/results/2026-12-17_pointer_streams/shuffled.py", "data/results/2026-12-17_pointer_streams/whole.py"]
files = ["aligned.tsv", "aligned.txt", "e.tsv", "inventory.tsv", "inventory.txt", "plan.md", "proof.tsv", "shuffled.tsv", "shuffled.txt", "spacing.tsv", "targets.tsv", "whole.txt"]
data_in_git = true
filled = "17 Dec 2026"
```

**The overall counts fit. The three ways of lining up the four
streams do poorly.** In [I581](../2026-12-17_all_pointers/README.md)
one turn produced a continuous block. Here the four pink directions
share the same angle but each can write somewhere else. There is
no assumed language or choice of plaintext letters.

## If we lose the order completely

Start with the 157 outer signs and the four measured ring 2 pointers.
At each rotation in steps of 0.1 degrees, take the nearest sign to
each pointer. For instance the drawn setting gives s, o, ch, k.
Take the counts of signs in readable ZL prose outside f57v and f66r,
preserving ch and sh. Of 158,121 signs, 153,645 occur on ring 1.

A whole-number solution uses 38,411 turns and leaves one ch.
The [table](proof.tsv) lists all 23 different output combinations
and how often to take each. Multiply each sign in the combination
by its row count. The order of these turns and the places to
write them remain unknown. Replacing every cXh with X ch gives
38,909 turns with two signs left over among 155,638 supported
signs. IT gives 38,508 and 39,020 turns for the same two readings.
[Whole counts](whole.txt)

The test is weak. Even the seven-direction stencil can fit the
supported inventory with fractional counts. The same holds for
all 199 perturbed four-arm crosses. Exact right angles are special
in the opposite direction. They leave at least 5,744 supported
ZL signs unmatched with a single sign per arm. See the
[spacing controls](spacing.tsv) and [coverage bounds](inventory.tsv).

For the upper bounds, allow a nonnegative amount of each rotation
and balance visits to each outer contact against the pieces copied
there. Require the number of copies of each sign to fit the text.
For pieces of up to three signs also limit internal pairs and
triples to observed counts including overlaps. This last constraint
assumes a piece stays contiguous within a known text segment.
A singleton solution automatically avoids using any internal pairs.
The program verifies dual bounds and recovers 12 planted inventories.

## What if we keep the order?

Try one sign per pointer. Align four consecutive complete readable
prose lines on the same page at the left, taking the common length.
Also try four consecutive words in a line, and four equal strips
within one line, dropping the remainder for strips. Use all
overlapping groups. For each column, independently allow any
rotation and any starting arm in either direction. A real device
with a fixed order would be more constrained.

| Layout in literal ZL | Matching columns | Median after shifting streams | Columns containing q that match |
|---|---:|---:|---:|
| Four lines | 6,511 / 89,128 | 6,503 | 78 / 12,444 |
| Four words | 4,594 / 63,688 | 4,331 | 19 / 10,458 |
| Four strips | 2,721 / 36,249 | 2,661 | 34 / 4,741 |

Only ZL supplies these layout tests. Use the first 0.1 degree
cell of any identical contact tuple equivalently. Rotate the four
truncated streams within each group independently for each of
199 controls. Shifting destroys the special role of word starts.
A follow-up control keeps starts aligned and shuffles whole words
within lines. All 199 draws reach or exceed the observed 7.21%
of columns, with a median of 7.51%. With the two bench expansions
the counts are 197 and 190. Groups overlap, so the comparisons are
descriptive. All 2,400 planted columns match, and all shifted and
perturbed controls score lower on those plants.

In the line layout, all e columns after k or t are compatible for
346/5561 singles, 31/5994 doubles and 0/440 triples. Counts include
reused sites in overlapping groups. They are small even for singles.
This is no independent evidence against a special role for e.
[Layouts](aligned.tsv) · [Word control](shuffled.tsv) · [Runs](e.tsv)

Other alignments remain possible. Copies of unequal length can drift
out of alignment immediately. [I583](../2026-12-17_pointer_turn/README.md)
instead turns the ring for each new input.

## Reproduce

See the [plan](plan.md). With scripts on PYTHONPATH run inventory.py,
whole.py, aligned.py and shuffled.py in the repository Python
environment. Pass the same existing directory with --out. Save
standard output to the corresponding .txt files. The scripts import
I581 and reuse its perturbations and its corpus loader.
