# How far do 17 inputs go after qo? (I571)

```toml
date = "2026-12-17"
name = "contact_budget"
family = "astra"
what = "Allow at most 17 next contacts in each state and fit the most permissive possible continuations."
question = "Which counts could come from the input, and could the preceding unit select the start?"
measure = "Minimum exceptions at one, two or four starts and after conditioning the choice on an observable cue."
null = "999 deals of tails within page side. Repeat with matched boundary classes and refit the best binary split each time."
control = "120 subset checks, 120 exhaustive binary checks, I570 unlimited input thresholds, separate ZL and IT agreement samples."
script = "data/results/2026-12-17_contact_budget/capacity.py"
verdict = "open"
result = "With one input per e and separate i and bench contacts, a fixed reset excludes 32 of 4220 agreement tails. Two freely selected starts suffice. A fitted binary choice by previous unit misses 24, matched by 272 of 999 boundary deals."
facts = ["I571"]
commit = "718c9699"
scripts = ["data/results/2026-12-17_contact_budget/capacity.py", "data/results/2026-12-17_contact_budget/previous.py", "data/results/2026-12-17_contact_budget/selectors_test.py", "data/results/2026-12-17_contact_budget/verify.py"]
files = ["binary.cpp", "capacity.tsv", "capacity.txt", "conditioned.tsv", "contacts.tsv", "cues.tsv", "cues.txt", "deals.tsv", "outliers.tsv", "plan.md", "preceding.tsv", "previous.tsv", "previous.txt", "previous_plan.md", "selector_plan.md", "sides.tsv", "verify.txt"]
data_in_git = true
filled = "17 Dec 2026"
```

## Where a fixed reset runs out of letters

Suppose qo leaves the writer in the same position each time. The
next input letter picks a contact. If there are 17 input letters,
at most 17 different contacts can come next. Give the writer a
fresh table after every step. This makes the test generous.

After qo there are **28** observed next contacts on agreeing slots
when each e takes one turn and i lengths and benches are separate
choices. Even after **qo k** there are **19**. These are the only
two overloaded prefixes in this reading. The most permissive
one-start table must set aside 30 starts at the first contact and
two more after k. That leaves 4,188 of 4,220. A second freely
chosen start suffices for all of them. One table of responses
per page side also suffices. Neither tells an operator which
physical letter to select.

[The page control in I572](../2026-12-17_page_capacity/README.md)
finds that every one of 999 random deals within hand also fits at
17 choices on agreement. The perfect page fit gives little evidence
for a change of setting at a page boundary.

[The 32 sites](outliers.tsv) give one optimum on agreement and a
separate solution on ZL. Ties use lexical order. The first-contact
cutoff can retain cph or s, both seen six times. The chosen sites
are candidates to inspect, not proposed transcription changes.

## Where the count comes from

Use [I570](../2026-12-17_copy_memory/README.md) runs and the same
nonempty tails as its full test. Close each observation just after
the next qo if one appears. This keeps eight immediate qo contacts
which the earlier gap test omitted. Drop an unfinished e run at the
end of a clean run in every comparison. Spaces inside a run use no
input. Each contact boundary is assumed known. A real inverse may
have to resolve additional ambiguities.

| On 4,220 agreement tails | Starts needed | Missed with one | With two | With four |
|---|---:|---:|---:|---:|
| e length, i length and bench all decided by state | 10 | 1,306 | 297 | 105 |
| Separate e steps, state decides i and bench | 9 | 463 | 114 | 16 |
| Separate e steps, state decides i only | 5 | 352 | 16 | 2 |
| Separate e steps, state decides bench only | 3 | 151 | 45 | 0 |
| Separate e steps, distinct i and bench contacts | 2 | 32 | 0 | 0 |
| One contact for each e length, distinct i and bench | 2 | 52 | 0 | 0 |
| Attach first extra e to k or t, distinct i and bench | 2 | 47 | 0 | 0 |

In the last row, k e e becomes ke followed by e. A third e
takes another step. A benched gallows never takes the extra e.
This uses the physical ke and te pieces of I564. The unrestricted
length tags in its source comparison are a different convention.
[All 16 assignments](capacity.tsv) include unclipped tails and a
control lifting the limit at the first contact only. In the 32-site
case this leaves two exceptions. With the ke and te cuts it leaves four.

At a node, let each basic contact require as many branches as the
sum of the requirements of its different marked outputs. The same
start can handle different basic contacts. The number of trees
needed is at least the largest branch requirement and at least the
total divided by 17, rounded up. Both conditions together suffice
in this relaxation. Assign each contact's branches to successive
trees in a circle. No contact visits one tree twice and no tree
gets more than 17 branches. For partial coverage use a knapsack
calculation at each node, allocating at most one branch per tree
for each contact and at most 17 per tree overall. No consistency
between different nodes or successive starts is imposed.

## Can the preceding sign choose between two starts?

Use the separate-e reading with distinct i and bench contacts.
A toggle after each qo leaves 30 misses and cycling four starts
leaves 28, compared to shuffle medians of 29 and 25. A fresh
tree for each preceding UNIT leaves **13**, versus a median of
20. Only 2 of 999 deals match or improve that score. For the
largest improvement over each cue's median across seven cues,
8 deals reach the observed seven-site gain. See [the cue table](cues.tsv).

That apparent gain uses 23 groups, including a start-of-run label.
The preceding y alone covers 2,574 sites with 24 different first
contacts and 18 continuations after k. Any deterministic grouping
of the preceding sign still faces those choices. Fit the best
assignment of the groups to just two starts. Each shuffle also
gets the full search.

| Within-side comparison | Sites | One | Free groups | Deals as good | Best split in two | Deals as good |
|---|---:|---:|---:|---:|---:|---:|
| Preserve run and word starts | 4,220 | 32 | 13 | 3 | 24 | 272 |
| Also preserve whether another contact is in that word | 4,220 | 32 | 13 | 11 | 24 | 425 |
| Require a prior word across a plain gap | 3,498 | 23 | 9 | 4 | 18 | 597 |
| Also require continuation in that word | 3,483 | 19 | 8 | 40 | 15 | 834 |

Each count of deals is out of 999. The last two rows require qo
at a word start. No initial q and o in these samples straddle
a gap. The plain-gap filter excludes a run start and a qo inside
a word. In consecutive qo contacts, the preceding UNIT is o.
The cue is computed on the original text throughout. [Matched
deals](previous.tsv) also include raw ZL. There the one-start
total is 55 of 5,154 and the best split leaves 42. The association
with a preceding sign gives little evidence for a binary switch.
These follow-ups reuse known material and measure capacity, not
held prediction or the probability of a historical machine.

## Reproduction

1. Put the project scripts directory on the Python path. Use the same
   scratch directory via `--out` throughout. Run `capacity.py` and
   `selectors_test.py` for the trees and the original deals.
2. Run `previous.py` for each combination of `--sample` (agreement,
   zl) and `--variant` (boundaries, next, gap, same). Each starts at
   seed 571. Run it again with only the output directory to gather
   the eight sets of tables. The archived previous.txt concatenates
   the eight reports in the order above, with sample as outer loop.
3. Run `verify.py`. The two last programs compile binary.cpp with
   g++ in a temporary directory. The binary search groups identical
   predecessor labels, fixes the largest group on one side and
   prunes a partial assignment once its losses reach the incumbent.
   A group whose edges are guaranteed slots even after any remaining
   additions can go to that side for free. Each selected split is
   rescored in Python. The reduced seven-label checks and synthetic
   checks enumerate every split independently.
