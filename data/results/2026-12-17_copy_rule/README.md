# Choosing a copy after a change of return (I557)

```toml
date = "2026-12-17"
name = "copy_rule"
family = "astra"
what = "Test visible checks for a usable y, then compress the viable state set of the I556 writer."
question = "Can an operator choose the copy and the return without a table of 17 outputs for every disc position?"
measure = "Number of the original 800 post-switch starts admitting every continuation with an immediate inverse."
null = "Same starts without a y check, three copy orders, three return priorities, with and without greedy collision handling."
control = "Independent one-based implementation on every cell, 751 folded Latin round trips, reachability and pair coverage."
script = "data/results/2026-12-17_copy_rule/choose.py"
verdict = "partly"
result = "A y check alone preserves writing from 755 starts but unique reading from one under the primary copy order with fallback returns. Four forbidden offsets, seven pairs and local collision repair reach the 751-start bound. The original start still matches one of 8095 pairs."
facts = ["I557"]
commit = "a29b7917"
scripts = ["data/results/2026-12-17_copy_rule/choose.py", "data/results/2026-12-17_copy_rule/marked.py", "data/results/2026-12-17_copy_rule/compact.py", "data/results/2026-12-17_copy_rule/persist.py", "data/results/2026-12-17_copy_rule/starts.py"]
files = ["plan.md", "offset_plan.md", "persistence_plan.md", "start_plan.md", "choose.txt", "rules.tsv", "trace.tsv", "marked.txt", "marked_trace.tsv", "repairs.tsv", "persist.txt", "terminal.tsv", "pairs.tsv", "starts.txt", "start_scores.tsv", "cycle.tsv"]
data_in_git = true
filled = "17 Dec 2026"
```

**One can reproduce the optimal set of starts with a short rule.**
From the original start the rule does exactly what [I555](../2026-12-16_return/README.md)
did. The improvement applies to other starting positions. This is a
constructed cipher with known boundaries. The added marks are inferred
from the [I556](../2026-12-17_return_switch/README.md) calculation.
No claim is made that they are drawn on f57v.

## What the first test missed

For each of 50 readable outer positions and 68 inner positions, turn
both discs together to the input letter. Copy the same two items as in
I555, including its two arrow tests. Undo just that turn on one disc.
Require every subsequent letter to work and its output to identify it
immediately. Count the same 800 positions after nonzero exceptional
returns from I556. We use one-based positions and ordinary modular
differences from 0 to 67.

The [initial test](plan.md) checks whether an input at place 15
(the wheel sign y) would still be possible after the proposed return.
Its only usable inner copies are 32 and 49. If both would touch outer
gaps, the next state cannot write this input. This is equivalent to
rejecting outer minus inner equal to 16, 51 or 60 modulo 68. Every
other state can write all 17 immediate inputs before imposing the guard.

| Rule with copy order 1234 | Write forever | Also decode immediately |
|---|---:|---:|
| Ordinary return only | 0 | 0 |
| Check y, ordinary only | 263 | 1 |
| Check y, try every ordinary option before changing return | 755 | 1 |
| As above, assign scarce spellings first | 98 | 98 |

[All 36 combinations](rules.tsv) include trying both returns before
changing copy, clockwise order and nearest copy. In the last row, the
writer explicitly avoids duplicate outputs, which can make a cell
unavailable. The [first Latin trace](trace.tsv) used no further change
of return. Writing alone tolerates identical spellings for two letters.

## A rule with no per-state lookup

The [follow-up](offset_plan.md) takes the largest closed set from I556
with no visible bit. Of 3,400 positions, 207 fall outside it. Reject
these **after** the proposed return, and reject them as starting pairs.

* Reject four offsets of outer minus inner, modulo 68. These are
  **11, 16, 51, 60**. Each excludes 50 positions. The fourth obstacle
  beyond the y test is an output collision at offset 11. In all 50
  positions the only legal copies for inputs d and e are 55 and 56
  respectively. Both emit `shersheky` before any destination checks.
* Reject seven more pairs in **inner, outer** order.
  `(16,13) (22,67) (31,62) (33,3) (50,13) (57,27) (63,60)`.

An operator could check the offsets with four marks fixed relative to
the inner disc. The seven pair exceptions require checking both scales.
At every allowed start try copies in quarter order 1234 with the inner
disc returning. If none works, try 1234 with the outer disc returning.
Only use copies with two complete alphabetic items and an allowed
destination. Check all 17 tentative spellings for duplicates. In case
of a tie, try the later input in alphabet order first, then the earlier
one. Take the first alternative giving a spelling no other input uses.
This last check still costs work. The machine is table-free, and a
scribe may have to examine other letters to select the desired one.

[Repairs](repairs.tsv) are needed in 130 of 3,193 states, once per
affected state. The other 3,063 use the first legal choices. Inputs 8
and 9 account for 100 of the collisions. Just the four offsets with
the same repair procedure sustain 697 starts. Adding the seven pairs
gives **751 of 800**, the I556 optimum for this output rule without
a separate flag. All 17 choices end in the allowed set and give
different strings, so the argument holds for arbitrary continuations.

[compact.py](compact.py) uses one-based positions and checks one
replacement directly. It agrees with the search implementation on
54,281 choices, including the return. The two versions share the
I555 label inventory. From each eligible start the 1,200 folded
Latin letters return exactly using the constructed key. Of 751 runs,
473 use at least one outer return, with a maximum of four. See the
[example](marked_trace.tsv) starting at inner 1 and outer 1.

## Does the choice keep changing?

[Reachability check](persistence_plan.md). Among 312 choices that
return the outer disc, just two lie on directed cycles. The five
letters `glfms` at inner 6 and outer 31 take both of them and
[return to the same start](cycle.tsv). From the repository root try

```sh
PYTHONPATH=scripts python data/results/2026-12-17_copy_rule/compact.py --start 6 31 --encode glfms
PYTHONPATH=scripts python data/results/2026-12-17_copy_rule/compact.py --start 6 31 --decode "sheras saiind dshdyofchey soeosd oteyt"
```

Of 67 strongly connected components, [16 have no exit](terminal.tsv).
None of these 16 contains an outer return. An input stream with
independent letters of fixed positive probabilities will eventually
enter one of them with probability one. A chosen input can keep
cycling. Of 751 eligible starts, 519 can ever reach an outer return.

## Fit to the manuscript

On the original I555 panel of 8,095 ZL pairs, allowing any of 3,193
positions afresh gives [146 hits](pairs.tsv), or 216 after joining
each pair and allowing any number of strokes. The [later comparison](start_plan.md)
restricts the starting position of each pair to the states reachable
from one initial setting, still allowing a fresh path to each pair.

| Initial setting, inner then outer | Reachable positions | Matched pair types | Occurrences |
|---|---:|---:|---:|
| Original 32, 1 | 50 | 1 | 1 |
| Example 1, 1 | 382 | 16 | 47 |
| Union from 751 starts | 2,353 | 49 | 144 |
| Any allowed position | 3,193 | 51 | 146 |

The [751 individual scores](start_scores.tsv) range from 0 to 76,
median 17. Even these are upper bounds for connected text. At the
original setting all 850 reachable actions agree with I555 and the
outer disc never returns. Changing the allowable starts explains
the apparent gain. This test neither locates a bench nor explains
the manuscript with whole inscriptions.

## Reproduce

Use the project environment with NetworkX (tested with 3.7) and
PYTHONPATH set to the absolute path of `scripts`. Keep the neighbouring I553, I555 and I556 results.
Run `choose.py`, `marked.py`, `persist.py`, then `starts.py` from
this directory, passing `--out DIR` to each with the same fresh
directory. Save each printout in DIR with the .txt extension and
compare all 12 TXT and TSV files. Plans were committed at cc8a1d41,
ab6b35d1, 86e60944 and b3cfcc2f respectively.
