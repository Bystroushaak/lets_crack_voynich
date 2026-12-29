# Does a hidden instruction return the wheel to one place? (I573)

```toml
date = "2026-12-17"
name = "snap"
family = "astra"
what = "Infer a post-contact destination or fixed turn from the preceding input spoke. Test the inferred sector with one or several strokes."
question = "Does a common destination repair joins more than expected from the available contacts?"
measure = "Held pair gains after training, triples sharing the middle stroke, contact capacity and minimum use of any five adjacent starts."
null = "999 redeals of preceding words within each page side. Repeat selection of home and parameter on each training deal."
control = "VM2, 136 known targets, direct replay, shifted marks, IT agreement, two matching methods, no skipped o and multiple strokes."
script = "data/results/2026-12-17_snap/snap.py"
verdict = "open"
result = "Training selects a return to 13 at home 19. Of 999 deals, 593 equal or beat its held gain. A five-place sector required at 773 q sites under one stroke becomes avoidable at every one under multiple strokes."
facts = ["I573"]
commit = "43bd1316"
scripts = ["data/results/2026-12-17_snap/anywhere.py", "data/results/2026-12-17_snap/bands.py", "data/results/2026-12-17_snap/cut_check.py", "data/results/2026-12-17_snap/deals.py", "data/results/2026-12-17_snap/fixed_snap.py", "data/results/2026-12-17_snap/snap.py", "data/results/2026-12-17_snap/verify.py"]
files = ["anywhere.txt", "anywhere_plan.md", "bands_other.tsv", "bands_other.txt", "bands_plan.md", "bands_q.tsv", "bands_q.txt", "capacity_plan.md", "ceilings.tsv", "cuts.tsv", "cuts.txt", "cuts_plan.md", "deals.tsv", "deals.txt", "fixed.tsv", "fixed.txt", "forced.tsv", "grid.tsv", "plan.md", "plants.tsv", "q_contacts.tsv", "q_pages.tsv", "routes.tsv", "scores.txt", "sector_words.tsv", "shared.tsv", "snap_changes.tsv", "turn_changes.tsv", "verify.txt", "winners.tsv", "witness.tsv"]
data_in_git = true
filled = "17 Dec 2026"
```

## Starting at a place and passing through it are different observations

In this reading of the wheel, an outer piece beginning with q can
come only from the item qokar on spokes **53–55**. If the word
begins a stroke, those are the possible outer landings of that
stroke. The previous position can be quite different.

For example, begin at outer 19 with inner home 19. Turn both discs
to the indicated inner spoke. Write the outer piece first and the
inner piece second. Return only the inner to 19. Here is one
possible reading using the [I555 cuts](../2026-12-16_return/README.md).

| Outer before | Aim at inner | Outer after | Ring 1 | Inner piece | Joined so far |
|---:|---:|---:|---|---|---|
| 19 | 55 | 55 | qo | k on 4 | qok |
| 55 | 13 | 49 | e | e on 3 | qokee |
| 49 | 3 | 33 | d | y on 3 | qokeedy |

There is no jump or omitted o here. Each piece may be any nonempty
substring in units of the item touched by the indicator. A stricter
pointer need not offer these pieces. The path supplies neither the
plaintext nor a common key for the book.

## Learn a return destination from broken joins

[I305](../2026-11-11_orders/README.md) tried observed commands on a
different arrangement. [I558](../2026-12-17_unwritten/README.md)
modified motion before emission. Here the command comes **after**
a stroke. Use one stroke per written word, one free start per pair
or triple and at most one omitted internal o per stroke. Retain the
outer position. When the input spoke is at position 5, 10, 13, 14
or 17 in its quarter, apply a mandatory rule after reading.

* Snap sets the outer to the same absolute destination from any
  landing.
* Turn adds the same displacement to any landing.

Try all 68 parameters and homes 19 and 32. The input and copies
remain unknown. Count whether at least one path works. Exclude
f57v and f66r as in I558. Select on 4,771 ZL pairs on numerical
folios with residues 2, 3 or 4 modulo five. Test unchanged on
3,324 pairs and 1,515 triples on the other folios. The middle
word of a triple must use the same contact for both joins.

| Selected at home 19 | Held pairs | Gained | Lost | Net gain when next starts q | Held triples |
|---|---:|---:|---:|---:|---:|
| Ordinary | 2,220 | 0 | 0 | 0 | 570 |
| Snap to 13 | 2,576 | 362 | 6 | 134 | 755 |
| Turn by 49 | 2,660 | 446 | 6 | 108 | 774 |

On 2,534 held pairs agreeing with IT the counts are 1,661, 1,946
and 2,014. Unchanged movement reproduces I558 at both homes. As
there, the panel includes sho vor at f3r.9 but the command reader
cannot emit v. The choices were made without naming q.

On 999 deals of preceding words within each side, **593** equal
or beat the snap gain over ordinary motion at the selected home.
For the turn it is 703. For the difference in gains in favour of
snap it is 557, or 702 on the q subset alone. In 492 deals the
winner is again home 19 and target 13. Two of 16 shifted mark
patterns do at least as well on held pairs, one on triples.
Optional returns after any stroke select the same target. In only
one original failed pair at either home does the next word force
a single start, okal oltal at f78v.30.7. It requires 46 at home
19 or 59 at home 32. These observations give little evidence for
a command to return to 13. They do not exclude other triggers.

## What a deterministic operator could actually write

At a fixed outer start s and inner home h, landing at j requires
inner spoke p = j + h − s modulo 68. The three q landings give
only three distinct input residues. A fixed writer with no other
memory can therefore offer at most three q words in one stroke.
Of the 362 newly admitted held pairs at 13, a fixed table at that
destination admits at most 214. A training fit admits 207.
The 135 gains with a q successor use 20 spellings and just spokes
59–61. Both the training fit on those gains and the best possible
held assignment retain 85. See [the actual pieces](routes.tsv).
A trace in snap_changes.tsv gives one possible witness per change.
For losses it shows the original path.

Now drop the trigger, pair requirement and even the need to arrive
from the previous word. Let every clean word starting q choose
its most favourable start. Match each spelling to a distinct
(start, input residue) slot. Maximizing the number of occurrences
is an upper bound on any such writer. It allows unrelated starts
and imposes no constraints from other words.

| Sample | All q sites | Individually possible | Best one start | Two | All 68 |
|---|---:|---:|---:|---:|---:|
| ZL | 5,265 | 2,601 | 846 | 1,318 | 2,569 |
| Agreement | 4,285 | 2,160 | 735 | 1,130 | 2,137 |
| ZL without omitted o | 5,265 | 1,875 | 595 | 944 | 1,872 |

## A narrow sector that disappears with another cut

Twenty ZL spellings share precisely nine contacts, outer 53–55
with inner 60–62. They combine parts of qokar and oteeody. The
relative starting position j − p has to fall between −9 and −5.
That means outer **10–14 at home 19** or **23–27 at home 32**.

* On the original cuts 773 of 2,601 individually possible q sites
  require this sector. Among 15,673 individually possible other
  sites only ten require it. No single position is necessary for
  any individual q spelling. Of the 773, just 116 remain after
  setting aside qokeedy, qokedy and qoteedy.
* Among all assignments reaching 2,569 q sites, at least 746 must
  start there. Among those reaching 2,137 on agreement the minimum
  is 656. The two samples overlap. An assignment can use more
  than the minimum.
* With no omitted o only 84 sites still require the sector in one
  stroke. Allow several connected strokes with UNIT boundaries
  and none require it at either home. At home 19, 4,532 q sites
  then have a path. Even qokeedy admits 60 starts, 55 outside
  the sector. This permits many alternative cuts and a different
  hidden input per stroke.

The fixed-table limits apply to single strokes. The multi-stroke
test only asks about paths. Both assume the written word starts a
stroke. A space inside an emission would change the question.

## Reproduction

Use the repository Python environment, the scripts directory on
the Python path and one scratch directory via `--out` throughout.

1. Run `snap.py` for the grid and winners, then `deals.py`. The latter
   uses seed 573. In grid.tsv the snap parameter is one-based, the
   turn is an amount and relative offsets are zero-based modulo 68.
2. Run `verify.py`. All 136 artificial home and target combinations
   are unique winners on their own panels of 180 pairs. These use
   favourable long emissions. The code checks 4,480 decisions by
   direct forward replay. Simulated recovery checks implementation
   under the assumed model.
3. Run `fixed_snap.py` and `anywhere.py`. The latter checks weighted
   assignments by an independent augmenting path method.
4. Run `bands.py` with `--subset q`, then with `--subset other`.
   Give site count priority over any sector bonus or penalty.
   For other words, different physical contacts can compete for
   one slot. Optimize the two subsets separately.
5. Run `cut_check.py` for the alternative cuts and [example
   paths](witness.tsv). Each step shows start, inner spoke and
   outer landing, followed by its emission. The plans record
   the order of the follow-up questions.
