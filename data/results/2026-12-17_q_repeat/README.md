# Can the next qo settle how many steps wrote kee? (I564)

```toml
date = "2026-12-17"
name = "q_repeat"
family = "astra"
what = "Test repeated returns with an unknown key. Construct two segmented writers with physical qo, ke and te and audit joined readings."
question = "Can an extra e belong to the preceding gallows while both spellings take the same number of turns?"
measure = "Unmatched sites under prefix constraints, then zero, one or several readings between adjacent qo anchors."
null = "Any relabelling that preserves common prefixes, with every position of the folded source available."
control = "Equal input lengths, six placements of length and reset, agreement with IT, disjoint sites, one per line, literal replay, planted cases and frozen keys on other spellings."
script = "data/results/2026-12-17_q_repeat/reset_wheel.py"
verdict = "open"
result = "At fixed lengths the qo and left-tag model beats the central tag in 20/21 books. One complete book passes the first 156-site test but fails the cross-gap check. A constructed key at home 32 uniquely reads 504/1842 other ZL sites."
facts = ["I564"]
commit = "71b61e76"
scripts = ["data/results/2026-12-17_q_repeat/disjoint.py", "data/results/2026-12-17_q_repeat/gaps.py", "data/results/2026-12-17_q_repeat/joined_reset.py", "data/results/2026-12-17_q_repeat/reset_controls.py", "data/results/2026-12-17_q_repeat/reset_links.py", "data/results/2026-12-17_q_repeat/reset_pairs.py", "data/results/2026-12-17_q_repeat/reset_transfer.py", "data/results/2026-12-17_q_repeat/reset_units.py", "data/results/2026-12-17_q_repeat/reset_wheel.py"]
files = ["assignments.tsv", "classes.tsv", "completed.tsv", "control_plan.md", "control_sites.tsv", "controls.tsv", "controls.txt", "disjoint.tsv", "disjoint.txt", "disjoint_plan.md", "distances.tsv", "gap_totals.tsv", "gaps.tsv", "gaps.txt", "gaps_plan.md", "intervals.tsv", "joined.tsv", "joined.txt", "link_plan.md", "links.tsv", "links.txt", "paired_sites.tsv", "parsing_plan.md", "physical.tsv", "plan.md", "selected.tsv", "sites.tsv", "summary.tsv", "summary.txt", "transfer.tsv", "transfer.txt", "transfer_plan.md", "units_plan.md", "variants.tsv", "variants.txt", "wheel.txt", "wheel_keys.tsv", "wheel_traces.tsv"]
data_in_git = true
filled = "17 Dec 2026"
```

[Walk through the two paths](../../../remotefox/astra/working_machines.md).
On the grid used in [I563](../2026-12-17_unit_reset/README.md),
the indicator can take the start of **qo** in one place, **ke**
in five and **te** in three. No indicator lands on the first e of
a consecutive ee. Here a cut must start under the pointer and stay
inside one inscription. These are properties of the project grid.

A possible operation is to write `k | e` or `ke | e` in two turns.
It offers a physical way to change the number of e signs without
changing the number of input letters. Three questions are separate.

* **Can the wheel do it?** Yes, with invented 68 by 17 tables and
  the same shared turn as I563. The completed tables distinguish six
  selected intervals when the reader waits for the next qo.
* **Do the tables generalize?** Poorly. At home 32 only 504 of
  1,842 other ZL sites have exactly one reading.
* **Does a book supply the required repetitions?** One whole
  reference book passes a deliberately loose count with the left
  cut. It fails when the order of two different gaps matters.

## A test without a key

When every q returns the writer to the same position, the number
of equal steps after two q signs before the first difference must
equal the number of matching input letters. This requires a fixed
deterministic writer and a unique inverse at the unit level. It does
not require knowing the input letter for q. Compare [earlier tests
of particular offsets and shifts](../2026-12-14_outgoing/README.md).

Start with the same clean runs, UNIT convention and 21 long books as
I563. A gap begins **after** the first q and includes the next q.
Keep adjacent q positions up to 12 units apart with six more units
in the run. There are 1,503 ZL sites and 1,128 at slots agreeing with
IT. Sort the counts of distinct strings at each distance and compare
them with all source substrings of that length. Then require the same
common prefix length between the two starts, capped at six. Sum the
positive deficits by distance and class. Every position in a source
is available, even across word and line boundaries. Reusing the same
source in different distance classes is allowed. A two- or three-state
diagnostic drops the prefix restriction and compares the top k demands
to the top 2k or 3k source counts. A zero there supplies no key.

The best whole book misses 8 of 1,128 agreement sites. After keeping
disjoint intervals by earliest finish it misses only 3 of 807 in
the best book for that subset. For example f75r.13 contains four
successive `qokedy` in both transcripts. A doubtful join after the
first breaks the run. Two of the retained comparisons overlap.
These checks use the transcriptions without a new visual reading.

## Require six paths to share a key

Select the six ZL gaps occurring at least 20 times in this panel.
They are `okeedyq`, `okedyq`, `okeeyq`, `oteedyq`, `okeyq` and
`otedyq`. All instances of one gap now require one input string.
For each candidate string, count how often its continuation agrees
with its own beginning for exactly 0 through 5 letters or at least
6 letters. Sum the smaller of demand and supply in each class.
Next require each pair of input strings to have exactly the common
prefix length of its two gaps. At each fork of the prefix tree assign
distinct input letters to the children to maximize retained sites.
Each source position still has much more freedom than in a real
reading. For example words after the gap need not yet agree with
the start of any *different* selected gap.

| Sample | Sites | Only frequency | Own prefix | All six paths | All six, first 131,500 letters |
|---|---:|---:|---:|---:|---:|
| ZL | 333 | 0 | 124 | 161 | 213 |
| Agreement | 256 | 0 | 84 | 126 | 157 |
| Disjoint agreement | 169 | 0 | 41 | 75 | 95 |

Entries after the site count are minimum misses across 21 books.
The first three comparisons give each source its entire length.

## Move the extra e without changing the number of turns

Restrict to 159 disjoint sites where the second q also has o and
all six initial conventions have four complete subsequent steps.
Change the horizon to four for every comparison. Treating every
e separately gives a best shortfall of 70 with q alone and 20 with
qo. Treating an e run as one labelled unit gives 26 and 8. Erasing
the length distinction merges six paths into three and gives 49
and 27. Shorter paths have more possible positions.

Now hold each gap's input length and the six distinct paths fixed.
For the double e, put the extra information on the preceding unit,
on e itself or on the following unit. For example the three readings
of `keedy` are `ke | e | d | y`, `k | ee | d | y` and
`k | e | ed | y`. Also compare joining q to the y on its left.
The following o then becomes a separate step. Three tails do not
provide enough unambiguous lookahead for all controls. The 156
remaining intervals give the following best whole-book shortfalls.

| Joined at reset | Length on preceding unit | On e | On following unit |
|---|---:|---:|---:|
| qo | 0 | 8 | 14 |
| yq | 14 | 35 | 38 |
| qo, one per line (149) | 0 | 5 | 11 |
| yq, one per line (149) | 14 | 31 | 34 |

With qo the left tag beats the central tag in 20 books and ties in
one. The median gain is four sites. It also separates paths earlier,
which frees them to use different initial letters. It could win for
this structural reason alone. This is a comparison of conventions on
selected spellings. No independent probability or historical claim
follows. In these controls the tags apply to other e runs too. The
physical demonstration below uses just ke and te.

## Why the zero fails

The only zero is Boccaccio's commentary with 1,249,606 folded letters.
Call `k | e | d | y | qo` A and `ke | e | d | y | qo` B.
Counting only a gap's own prefix leaves three A candidates and two B
candidates. Their first steps differ, leaving just the following pairs.

| A | B | A followed by first four of B, required | Available |
|---|---|---:|---:|
| icual | ellad | 6 | 0 |
| icual | entem | 6 | 0 |

Even allowing other input strings and sacrificing some sites, at least
10 of these 90 A and B sites fail. For each gap take the greater of
its own and cross-prefix deficits. Add across the two separate groups
and minimize over all pairs. A candidate whose own deficit already
reaches the best bound cannot improve it. No reading of Boccaccio
is proposed. Longer or unrelated sources, different keys and other
reset rules remain possible.

## Try the actual mechanism

Use the I563 VM2 shared turn, turn both to one of four copies of
the input, then return the inner to home 19 or 32. Keep all I563
single units except q. Add qo, ke and te where accessible in
`physical.tsv`. The table may choose a different unit alphabet at
each position. In the search files QO denotes qo, k+2 denotes ke and
t+2 denotes te. All references to physical positions are one-based.

The path search fixes a state and input to one output and spoke
and forbids two inputs from writing the same unit in the same state.
Every partial row must extend to a full matching of the 17 letters.
The six paths can coexist at both homes. Even the two Boccaccio
pairs work mechanically under separate input permutations.
Displacement sums to zero modulo 17 on each return.

Each initial six-path table has two ambiguous joined targets. For
each alternative reading forbid one unfixed transition and rematch
its row, preserving all six desired paths. Both completions make
the six target strings unique up to the next qo. The bare prefix
`ke` always has two readings since both `k | e` and `ke` are required.
The completions are in `completed.tsv`.

Freeze the keys and consider **all** adjacent qo in joined runs,
without a distance or lookahead cutoff. The six target spellings
account for 373 ZL sites. On the other 1,372 spellings the site counts
are as follows.

| Home | Other ZL sites | No reading | One reading | Multiple |
|---|---:|---:|---:|---:|
| 19 | 1,842 | 1,290 | 414 | 138 |
| 32 | 1,842 | 1,235 | 504 | 103 |
| 32, inventory sufficient | 1,242 | 635 | 504 | 103 |
| 32, IT agreement | 1,368 | 891 | 394 | 83 |

The same manuscript informed the selection. This transfers to other
spellings only. The failure belongs to these specific tables.

## Reproduction

1. Use the project environment with scripts on the Python path and
   one empty scratch directory supplied via `--out` throughout.
   Run `reset_pairs.py` for each combination of `--lang` latin or
   italian and `--mode` whole or equal. Run once without either to
   combine the four parts. Run `disjoint.py`.
2. Repeat the four combinations and the combining run with `gaps.py`.
   Inspect `gap_totals.tsv` and the literal witnesses in `gaps.tsv`.
   The tree matching checks include 40 exhaustive small assignments.
3. Run `reset_units.py`, `reset_controls.py` and `reset_links.py`.
   Compare `paired_sites.tsv`, `control_sites.tsv` and `links.tsv`.
   The six artificial inputs test the count bounds.
4. Run `reset_wheel.py`, `joined_reset.py` and `reset_transfer.py`.
   The last script loads the completed tables, checks each physical
   contact and compares short dynamic counts with direct decoding.
   The plans record which decisions followed inspection of the data.
