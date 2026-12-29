# A quarter turn per word fails the centre test (I554)

```toml
date = "2026-12-16"
name = "rotor"
family = "astra"
what = "Test the arc and ray captions as edits, then fit eight unknown action labels to four turning sectors."
question = "Can one quarter turn per word predict the next distinct action on unseen folios?"
measure = "Fraction of different-action pairs whose later action lies in the predicted sector, averaging tied training layouts."
null = "Refit on 499 within-page marker shuffles. Separately permute distances for optional turns and preserve dy endings for clustering."
control = "IT, plain intervals, two-reading agreement, planted motion, direct replay of all 630 paired assignments and a bench trigger."
script = "data/results/2026-12-16_rotor/clockfit.py"
verdict = "no"
result = "231 of 727 changes fit a quarter step per word, against a shuffle mean of 28.78%. At least 150 of 250 agreed adjacent pairs require the same sector under every two-actions-per-sector assignment."
facts = ["I554"]
commit = "eb4c2f6b"
scripts = ["data/results/2026-12-16_rotor/edits.py", "data/results/2026-12-16_rotor/markers.py", "data/results/2026-12-16_rotor/clockfit.py", "data/results/2026-12-16_rotor/trigger.py", "data/results/2026-12-16_rotor/optional.py", "data/results/2026-12-16_rotor/persistence.py", "data/results/2026-12-16_rotor/endings.py", "data/results/2026-12-16_rotor/agreement.py", "data/results/2026-12-16_rotor/audit.py"]
files = ["adjacent.tsv", "agreed_pairs.tsv", "agreement.tsv", "agreement.txt", "agreement_plan.md", "assignments.tsv", "audit.txt", "captions.tsv", "clockfit.txt", "controls.tsv", "edits.txt", "ending_plan.md", "endings.tsv", "examples.tsv", "folds.tsv", "intervals.tsv", "long_pairs.tsv", "markers.tsv", "markers.txt", "optional.tsv", "optional_null.tsv", "optional_orders.tsv", "optional_pairs.tsv", "optional_plan.md", "orders.tsv", "pages.tsv", "pairs.tsv", "persistence.tsv", "persistence_plan.md", "plan.md", "rules.tsv", "scores.tsv", "trigger.tsv", "trigger.txt", "trigger_null.tsv", "trigger_plan.md"]
data_in_git = true
filled = "16 Dec 2026"
```

**A compulsory quarter turn at every word fails.** In the [planned
comparison](plan.md) the second action was compatible on 231 of
727 different-action pairs on held-out folios. Of 499 within-page
shuffles, 43 reached this score. Only 73 of 714 repeated-action pairs
had spacing compatible with that movement.

On
[f31r.10](https://voynich.rfox.eu/site/g/i/data/scans/f31r.jpg.html#f31r.10.5)
both transcriptions read `qokedy qokeedy`. Under the [I553](../2026-12-16_opposed/README.md)
inventory, each word requires omitting an internal `o`. If that action
occurs in only one sector, a pointer that steps once between the words
cannot reach it twice. It can if it waits.

**I chose the agreement check after seeing conflicting readings.**
Keep only adjacent candidate pairs where the readings agree on both
words, positions and plain boundaries. In **every** assignment of eight
actions to four sectors, at least 150 of these 250 pairs require the same
sector at both ends. Of these, 149 repeat the same action. The particular
additional pairs depend on the assignment. With at most one quarter step
per word, a compatible same-sector pair requires a wait. This bound
applies only to these selected pairs and this inventory. It estimates
neither the rate for all words nor how often the real wheel turned.

## Could the centre show worked edits?

The [centre](../../../images/teorie/f57v_stred_sken.jpg) has four
inscriptions around the outside and four on rays. I paired the ray
inside each sector with the arc at its clockwise end, then tried all
four relative quarter turns. With two directions per pair that gives
eight candidate edits. This is a proposed reading of the drawing.

[Captions](captions.tsv) come from `box.sources.wheel.centre()`.
For each pair preserve every shortest sequence of single-unit copies,
substitutions, deletions and insertions. Make each copied unit a
variable carried through unchanged. Require at least one such copy.
Keep every changed unit literal. Apply this template within any longer
word. Separately try replacing just the part remaining after dropping
the shared prefix and suffix. See [rules](rules.tsv).

Ask whether an unedited spelling in the 41,939-form I553 inventory
of two contiguous CANON pieces from different rings can become one of
the 1,088 unavailable types (2,343 occurrences). The drawn pairing
rescues none. Turning one way recovers `okchdy` once. The half turn
recovers two occurrences of `otarar`, both depending on the uncertain
`aralarar` reading. The last rotation gives none. No placement among
all 24 permutations rescues more than two occurrences. Joining the
two words of `ocfhor okear` does not change those counts. The
prefix/suffix version recovers nothing. [Assignments](assignments.tsv)
and [the two witnesses](examples.tsv) include the bases. A planted
deletion transfers from `oteeody → oteedy` to `qokeeody → qokeedy`.

## What if we cannot read the labels?

The second test ignores what the labels say. It gives the rotor the
freedom to assign eight different actions to its eight positions.
The choices came from the earlier I553 gains. They are **assumptions
about editing**, not translations of the eight inscriptions.

- Require a breakdown into two nonempty fragments on different
  inscription rings to be impossible under I553. Then allow a single
  fragment, two fragments from one ring, or one internal omission.
- Keep a marker only when exactly one repair class works among all
  those checked. Multiple cuts in one class count as one class.
  Use the single fragment, same ring, and omissions of `o`, `e`,
  `k`, `d`, `t` or `ch`. No `t` omission is uniquely required in
  the resulting samples. Its position is unconstrained by direct evidence.
- Look at paragraph text outside f57v and f66r. ZL gives 3,714
  [markers](markers.tsv) among 34,781 tokens. Use [consecutive
  markers](pairs.tsv) in each line. These can be several words apart.
  Marker pairs can share a word. The first marker sets the phase, so
  the initial position of each line is free.

Try all 630 assignments of two actions to each of four sectors, up to
rotation, or all 5,040 assignments to eight sequential slots. This
includes both directions. Fit on four folio folds (folio number modulo
five, fRos in fold zero), count successes on the fifth and sum over
folds. Average over tied optima on training. The primary statistic is
the hit rate among **different** actions. Recompute the denominator
after each within-page shuffle of marker labels. Repeated actions are
reported separately because their compatibility is independent of the
layout at a fixed step.

| A quarter turn per word | Different pairs | Held-out matches | Hit rate | Shuffled mean | At least observed |
|---|---:|---:|---:|---:|---:|
| ZL | 727 | 231 | 31.77% | 28.78% | 43/499 |
| IT | 572 | 177.67 | 31.06% | 28.26% | 72/499 |
| ZL plain intervals | 386 | 114.83 | 29.75% | 28.80% | 171/499 |

For ZL the one-sided randomization tail with the observed run included
is 44/500. Among the 714 identical-action pairs only 73 have spacing
compatible with quarter turns. [All scores](scores.tsv) also cover one
step per marker or written CANON unit. Plain intervals require plain
spaces through the interval and at the two margins unless at a line
end, with no uncertainty flags or question marks. IT is a second
transcription of the same writing.

All 32 full-strength plants for the main test recovered perfect
held-out compatibility. A second 32 overlaid a planted order on a
random 20% of lines in shuffled data. All 32 cleared the same
shuffle threshold. These plants have a free initial phase, uniform
choices within each sector and the observed marker positions. They
change action frequencies and include the unused slot, so this is a
check of the calculation, not calibrated sensitivity to real text.

## What happens if the centre waits?

The following diagnostics were chosen after looking.

**Trigger on benched gallows.** In 124 intervals with a bench between
the two markers, a quarter turn per bench covers 33 compared with 63
for no turn. Across all pairs this gives 869 versus 903.5. After
shuffling counts within hand and distance, 166 of 499 reach 869, or
48 of 499 within page and distance. IT covers 25 of the 101 affected
intervals against 52 without motion. [Other triggers](trigger.tsv)
include a half turn, a single turn for any number of benches and a
quarter turn per ordinary gallows. This test is silent about a change
at the start of a line or an edit on the bench itself.

**Let the hidden input decide.** Permit a wait, a step forward or a
step back at every word. For each distance compute every reachable
sector. Now the best full-sample order covers 1,431 of 1,441 ZL pairs.
But any two sectors are reachable in two steps, so only adjacent
pairs can ever fail. On different-action pairs the held-out count is
708.67 of 727, against 713.29 after shuffling distances within page
and refitting. With only waits and forward steps the counts are
614.67 and 605.05. [Optional steps](optional.tsv) are compatibility
bounds. The data do not identify which move the input chose.

**Check the readings.** ZL and IT disagree on both f26r.8.9
(`qokeedy` or `qokchdy`) and the second word of the pair at f87r.6.3,
f87r.6.4 (`pcheos` or `fcheos`).
After seeing those examples I required matching plain words and
positions in both readings. At least five of the [250 agreed adjacent
pairs](agreed_pairs.tsv) still fail even with a free step in either
direction or a wait. This alone is too few to rule out transcription
problems. [All ZL pairs](adjacent.tsv) and the [independent
enumeration](audit.txt) give the full range of checks.

## Why repeated actions can look persuasive

On different adjacent spellings 290 of 468 ZL pairs share a repair
class. The [shuffle mean](persistence.tsv) is 54.48% against 61.97%
observed when each page retains its `qok` positions and single-unit
positions. But 191 of those 290 matches are pairs of single CANON
units, including `s aiin`. Exclude all pairs involving a single unit.

| Longer, differently written pairs | Same action | Observed | Keep page and qok | Also keep dy |
|---|---:|---:|---:|---:|
| ZL | 99/197 | 50.25% | 42.20% | 48.95% |
| IT | 92/190 | 48.42% | 40.89% | 47.85% |
| ZL plain | 89/179 | 49.72% | 40.63% | 47.58% |
| Both readings agree | 75/152 | 49.34% | 40.32% | 47.00% |

Here complete forms and their actions move together. Identical spellings
are excluded anew in every shuffle. Of the 99 ZL matches, 88 involve
the proposed omission of `o` and 81 of those share the visible `dy`
ending. The number of shuffles reaching the ZL rate changes from
7 to 483 of 1,999 when that ending is held fixed. This stricter match
also reduces how many pairs can change between a match and a miss
from 236 to 96. The ending could itself be an output of a mechanism.
The clustering adds little independent evidence for a rotating centre.
In this inventory, “skip o” may simply name a frequent way to spell
words ending in `dy`. The match does not establish that the scribe
actually skipped a written sign.
[Counts and exact expectations](endings.tsv) and the [two-reading
check](agreement.tsv) include the changing denominators.

## Reproduce

From the repository root set `PYTHONPATH=scripts`. Keep the sibling
I553 results folder. Run these Python files in order with the same
`--out run` argument. NumPy and SciPy are required.

1. `edits.py` and `markers.py` implement the [initial plan](plan.md).
2. `clockfit.py` scores the regular clocks and control writers.
3. `trigger.py` tests [bench triggers](trigger_plan.md).
4. `optional.py` tests [free waits](optional_plan.md).
5. `persistence.py` and `endings.py` implement the [clustering](persistence_plan.md)
   and [ending](ending_plan.md) checks.
6. `agreement.py` implements the [paired reading check](agreement_plan.md).
7. `audit.py` scores the main folds and adjacent constraints directly.

The six archived printouts have the same basenames as their scripts.
