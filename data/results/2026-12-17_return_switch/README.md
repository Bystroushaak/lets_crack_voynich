# Can a bench tell the writer which disc to return? (I556)

```toml
date = "2026-12-17"
name = "return_switch"
family = "astra"
what = "Undo the common turn on the outer disc instead of the inner disc at a marked stroke."
question = "Can the writer continue indefinitely and does the change favour real bench locations?"
measure = "Viable starts after 800 nonzero switches and the change in compatible homes at marked versus bare middle words."
null = "999 label shuffles within hand and collapsed middle spelling."
control = "32 planted panels, direct contact enumeration, independent assignment solver, Latin recovery, IT, agreement and no omission."
script = "data/results/2026-12-17_return_switch/switch.py"
verdict = "partly"
result = "With the fixed I555 order a single change always has a counterexample of at most four further inputs. Choosing copies by state permits immediate decoding from 396 of 800 starts. No advantage at real bench locations."
facts = ["I556"]
commit = "fb2967de"
scripts = ["data/results/2026-12-17_return_switch/switch.py", "data/results/2026-12-17_return_switch/recovery.py", "data/results/2026-12-17_return_switch/copies.py", "data/results/2026-12-17_return_switch/verify.py", "data/results/2026-12-17_return_switch/windows.py"]
files = ["plan.md", "recovery_plan.md", "copies_plan.md", "switch.txt", "cells.tsv", "plants.tsv", "recovery.txt", "recovery.tsv", "strategy.tsv", "copies.txt", "copies.tsv", "verify.txt", "latin00.tsv", "latin10.tsv", "latin11.tsv", "windows.txt", "scores.tsv", "windows.tsv"]
data_in_git = true
filled = "17 Dec 2026"
```

**Copy choice matters.** The [two-arrow writer](../2026-12-16_return/README.md)
can change which disc returns and keep working on some paths. A fixed
copy order cannot guarantee every continuation after a single change.
The manuscript comparison gives no reason to put this change at a bench.

In [I322](../2026-11-14_dial_quarters/README.md) a bench could change
which disc took the first letter. In [I287](../2026-11-06_instructions/README.md)
it could change the output ring. Here the inner disc always carries
the input. Turn both discs to the letter, read, and undo **only that
turn** on the outer disc when marked. Leave the input disc at the
chosen copy. Subsequent ordinary strokes return the inner disc to this
new position. A visible exception is assumed for the initial change.

## Why a working next letter is insufficient

Start on outer 1 and inner 32. Write `a` at inner 1. Outer 38 and
inner 1 give `pchchydaiin`. Undo the outer turn, leaving both at 1.
All 17 next letters are available. Choose `u` at 17, write `olkeeol`
and return the inner disc to 1. Now the next input `s` is blocked.
Copies 15 and 66 lack an inner reading. At 32 and 49 the outer
pointer falls on gaps 48 and 65. The letter name `s` belongs to the
demonstration key. This is the fifteenth place, marked `y` on ring 2.

[Initial plan](plan.md) and [all cells](cells.tsv). Of 850 contacts
50 involve no turn. Of the other 800, 765 still allow every next
letter after the change and 728 give 17 distinct next strings.
Returning both discs instead restores the original working state.

The [recovery follow-up](recovery_plan.md) iteratively removes states
with a missing input or an input leading only to removed states.
With ordinary returns thereafter, the [shortest blocking strings](recovery.tsv)
have lengths 1, 2, 3 and 4 for 35, 464, 298 and 3 starts respectively.
This is a worst case over inputs. A particular text may run much longer.
All end in input 15. Among 68 inner positions and 50 readable outer
positions, every one of the 150 directly blocked state-letter cells
involves that input.

## What changes if the operator chooses a copy?

The [second follow-up](copies_plan.md) keeps the 800 original exceptional
contacts fixed. A strategy may see the state and the desired letter,
with no lookahead. For immediate decoding each state must have 17
distinct observations. Match letters to observations with destinations
in the remaining set until no more states disappear.

| Subsequent rule | Any input from these starts | Also immediately decodable |
|---|---:|---:|
| Any single fixed priority of the four copies, ordinary return | 0 | 0 |
| Original priority, either disc can return | 16 | 0 |
| Choose a copy by state, ordinary return | 453 | 396 |
| Choose a copy and return by state, observing only the string | 765 | 751 |
| Same, with one extra bit identifying the return | 765 | 765 |

[All 24 orders](copies.tsv) are evaluated. If the order also changes
*before* the first exception, the starting sample changes and up to 35
can sustain writing, still zero with an immediate inverse. The extra
bit is hypothetical. It can mark any stroke. Real benches are restricted
to certain shapes. These bounds require a table and known stroke breaks.
When only the string is observed the shared codebook determines the turn.

An [independent reconstruction](verify.py) scans rotations, builds
contacts directly from the wheel and uses minimum-cost assignment.
It agrees on the three adaptive state counts and start counts. From
one eligible start per strategy the decoder recovers 1,200 folded
Latin letters each, given the constructed key. See the [ordinary](latin00.tsv),
[adaptive](latin10.tsv) and [flagged](latin11.tsv) traces.

## Does changing the return help at a real bench?

The separate text test uses the generous I555 fragment reader with
free input, free copy, an arbitrary starting position per triple and
one stroke per word. For a central `cXh` read `X`, with exactly one
gallows in that word. Require plain spaces, clean paragraph readings,
and all three words individually possible. Exclude f57v and f66r.
Match marked and bare examples on hand and exact collapsed middle
spelling. Hand assignments use the ZL page labels throughout.

Let s be the retained outer place after word one, h the initial inner
home and (p,j) the second contact, inner first. Then h = s + p − j
modulo 68. The third stroke needs inner minus outer equal to h − j
after normal return, p − s after the change, or h − s after returning
both. Count **distinct possible homes**. For each window subtract
the normal count from the changed count. Compare the marked and bare
means within each stratum, weighting by its number of marked sites.

| Sample | Eligible marked / clean | Matched marked / bare | Difference in homes | Shuffles at least as high | Gained / lost triples at any home |
|---|---:|---:|---:|---:|---:|
| ZL | 272 / 1,435 | 148 / 224 | −1.22 | 822 / 999 | 2 / 25 |
| IT | 305 / 1,560 | 195 / 263 | −0.27 | 590 / 999 | 3 / 31 |
| ZL and IT agree | 206 / 993 | 116 / 123 | −2.91 | 957 / 999 | 0 / 23 |
| ZL without omitted o | 256 / 1,435 | 141 / 178 | −1.27 | 808 / 999 | 3 / 24 |

[Scores](scores.tsv) also include the secondary both-return control
(ZL −0.28, 594/999) and homes 19 and 32. At fixed home 19 the marked
ZL counts alone gain 13 and lose 10. At 32 they gain 21 and lose 16.
Those comparisons ignore bare controls. [Windows](windows.tsv) give
the actual home sets. The rows overlap, and only 148 of 1,435 clean
ZL marked windows survive matching. The result is local to this sample.

[Planted control](plants.tsv) with paired artificial triples sharing
the first two contacts gives a positive contrast in 32 of 32 panels.
At the known home the true rule accepts 6,400 of 6,400 and the other
rule 1,313. This checks sensitivity to a strong forced change. It
does not calibrate subtle effects on manuscript spellings, persistent
role exchange, or instructions inside words.

## Reproduce

From the repository root set PYTHONPATH to the absolute path of
`scripts`. In this directory use the project environment and pass
`--out DIR` to each script with the same fresh directory throughout.
Keep the neighbouring I555 and I553 folders. Run `switch.py`,
`recovery.py`, `copies.py`, `windows.py`, then `verify.py`. Save
each printout in DIR under the corresponding .txt name. Compare the
15 TSV and TXT outputs. The initial plan was committed at a26d2b9e,
the two later plans at 0ea8edee and f5910bc7.
