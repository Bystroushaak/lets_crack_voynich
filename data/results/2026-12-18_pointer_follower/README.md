# A second disc that turns within a word (I591)

```toml
datum = "2026-12-18"
jmeno = "pointer_follower"
rodina = "astra"
co = "Test an endpoint marker and a disc coupled only during turns inside words."
otazka = "Can the extra disc distinguish I590 alternatives without a supplied final position?"
mira = "Recovered input strings, rejected alternate spacings and unique held triples."
nula = "I588 handoff, same-line matched assignments and 1000 refits after shuffling the 17 coordinates."
kontrola = "Independent sequential reader, all two-example constraints, word prefixes and complete lines."
skript = "data/results/2026-12-18_pointer_follower/gate.py"
verdikt = "open"
vysledek = "At home, return to pointer 2. This resolves both examples and only 8 of 129 other ZL pairs. Starting one word earlier on f80v.22 admits both spacings."
fakta = ["I591"]
commit = "1e53bbd4"
skripty = ["data/results/2026-12-18_pointer_follower/constrain.py", "data/results/2026-12-18_pointer_follower/direct_reader.py", "data/results/2026-12-18_pointer_follower/ending.py", "data/results/2026-12-18_pointer_follower/follower.py", "data/results/2026-12-18_pointer_follower/gate.py", "data/results/2026-12-18_pointer_follower/home.py", "data/results/2026-12-18_pointer_follower/missing.py", "data/results/2026-12-18_pointer_follower/pairs.py", "data/results/2026-12-18_pointer_follower/prefix.py", "data/results/2026-12-18_pointer_follower/recovery.py", "data/results/2026-12-18_pointer_follower/specificity.py"]
soubory = ["changed.tsv", "constrain.txt", "constrain_plan.md", "constraints.tsv", "contexts.tsv", "direct_reader.txt", "ending.tsv", "ending.txt", "failures.tsv", "gate.txt", "gate_plan.md", "gates.tsv", "home.tsv", "home.txt", "lines.tsv", "missing.tsv", "missing.txt", "other_pairs.tsv", "pairs.tsv", "pairs.txt", "permutations.tsv", "plan.md", "prefix.tsv", "prefix.txt", "readings.tsv", "recovery.txt", "refits.tsv", "specificity.tsv", "specificity.txt", "summary.tsv"]
data_v_gitu = true
vyplneno = "18 Dec 2026"
```

[Work through both examples](../../../remotefox/astra/working_machines.md#let-a-second-disc-choose-the-next-pointer)
· [The two original ambiguities](../2026-12-18_pointer_spaces/README.md)
· [The fixed writer](../2026-12-18_pointer_handoff/README.md)

**One rule distinguishes both chosen pairs of readings.** Put a
second disc at zero. Hold it while aiming for the first input of each
word, then let it move with the input dial. When it shows zero at
a space, return to pointer 2. Keep the I588 exceptions for incoming
slots 10 and 13, which always choose pointer 1.

**The decision on f40r.5 depends on the disputed last sign.**
Both readings reach the end of the ten words shared by ZL and IT.
With IT and canonical REVA `dam`, only the recorded spacing works.
With ZL `dag`, neither works. See the [last word test](#the-last-word).

The short example starts in the middle of f80v.22. Move the start
back by one word and both readings work. On f40r.5, the rule
eliminates the proposed one-sign shift but introduces more readings
elsewhere. The evidence supports a mechanical possibility. It gives
no reliable way to recover the manuscript input.

## What information is missing?

In the [first test](plan.md) the writer follows I588 unchanged. The
reader gets one or more extra observations from the path with the
recorded spaces. We have no evidence of such marks in the manuscript.

* **Bit.** Astra II suggested flipping a marker when a word finishes
  on pointer 1 or 3. Include the last word. Shifting a single piece
  between adjacent pointers always changes this bit if the other
  word ends stay the same.
* **Disc.** Number the slots 1 to 17. From first input u to last
  input x of a word the accumulated motion is x minus u, wrapping
  at 17. Start at zero and carry the position across spaces.
  This models equal ticks. Real drawing angles are irregular.
* **Full turn.** Retain all four quarters on a 68-position dial.
  Use the input quarter opposite the pointer as in I586. A step
  inside the word changes the input quarter by one as well.

For one local swap compare inputs `u x / z` and `u / y z`. The two
17-position readings agree exactly when x minus u and z minus y
are equal modulo 17. For every legal z exactly one u does this.
Across the [20 swaps](contexts.tsv) the disc distinguishes 4,960
of 5,270 contexts. The bit distinguishes all 5,270.

The actual one-sign shifts in I590 can change more than one input.
They do not all satisfy the single-piece argument.

| Extra information | Specified pairs distinguished, ZL / 143 | IT / 134 | Unique inputs among all ZL windows / 435 | IT / 397 |
|---|---:|---:|---:|---:|
| None | 0 | 0 | 130 | 113 |
| Final bit | 135 | 127 | 205 | 185 |
| Final disc position | 127 | 119 | 365 | 334 |
| Final bit and position | 143 | 134 | 395 | 359 |
| Final position on 68 ticks | 138 | 130 | 403 | 369 |
| Disc position after every word | 143 | 134 | 429 | 391 |

The last two columns hide both spaces and give only the number
of words plus the indicated observations. I590 selected windows
with one path given the recorded breaks. These windows overlap.
ZL and IT describe the same book. On f40r.5, with eleven words,
the final bit plus the final disc position still leave 373 distinct
input strings. With the start and length also known, 42 remain.

Keep the paths fixed and permute the coordinates of the slots,
using the same permutation for the entire sample. Given just the
word count and final disc position, 631 of 1,000 permutations match
or beat 365 unique ZL readings, including 27 ties. IT gives 579
of 1,000, including 47 ties. The extra observation helps under
many numbering schemes.

[Pairs](pairs.tsv) · [Window counts](readings.tsv) · [Totals](summary.tsv)
· [Remaining ambiguities](failures.tsv) · [Coordinate controls](permutations.tsv)

## Can the reader do without an extra mark?

The [second test](gate_plan.md) changes the writer. Start the
disc at zero at each tested span and try all four initial pointers.
At one of 17 positions, apply one of seven actions at the next
space. Step clockwise by one, two or three, or set an absolute
pointer. Otherwise hold the last pointer. Inputs 10 and 13 always
override the action. Including I588 gives 120 rules. Each disc
continues from its position after the preceding word.

| Rule | Odd ZL / 12,326 | Even ZL / 12,330 | Matched ZL | Even IT / 12,607 | Matched IT |
|---|---:|---:|---:|---:|---:|
| I588 | 435 | 435 | 453.41 | 397 | 412.73 |
| Step counterclockwise at zero | 463 | 452 | 465.15 | 399 | 411.59 |
| Return to pointer 2 at zero | 448 | 442 | 460.30 | 408 | 421.37 |

Scores count windows with one path given the recorded spaces.
The counterclockwise step won on odd ZL. On even ZL it adds 73
and loses 56 unique readings. Using the I588 control, keep the first
word and assign two different other positions on its line, preserving
each successor's first sign and isolated readability. Average over
all such assignments per site. Both new rules fall below expectation.
After refitting on each shuffled coordinate order, 342 of 1,000
match or beat the winner on even ZL and 456 on even IT.

The step at zero can occur because the disc has never moved.
Allow the step only while the disc has never moved within a word
and the 452 even ZL hits remain **452 in total**, with IT rising
from 399 to 409. Require actual motion before returning home
and the totals are 437 and 387. Each of the three main rules
admits only four complete multiword lines on each even sample
(1,900 ZL and 1,976 IT lines). The winning rule loses f40r.5.

[Rules](gates.tsv) · [Refits](refits.tsv) · [Independent replay](direct_reader.txt)
· [Changed windows](changed.tsv) · [Motion controls](home.tsv) · [Lines](lines.tsv)

## Why try pointer 2?

After the winner failed, the [two-example prediction](constrain_plan.md)
used the return to zero after `lokar` on pointer 2, after the proposed
`o` on 1, and after the proposed `dar` on 3. Only the return to 2
at zero keeps both recorded paths unique and blocks both proposed
spacings. These examples were used to select the rule. In 1,000
shuffles, 171 admit a rule satisfying the same conditions, 131 admit
exactly one and 97 admit this particular rule.

Remove folios 40 and 80. The rule resolves 8 of 129 remaining ZL
pairs and 7 of 121 IT pairs by the same criterion. For 110 and 109
respectively the original path stays unique but the alternative
also survives. Three ZL cases lose the recorded spacing while
admitting one path for the alternative.

| Starting at home | Recorded spacing, paths | Shifted spacing, paths |
|---|---:|---:|
| ol chey dal | 1 | 0 |
| qokal ol chey dal | 1 | 2 |
| dchedy qokal ol chey dal | 0 | 0 |

Only one of 17 initial disc positions selects the recorded short
reading and rejects the other. In an exploratory check, set aside
the initial d. Two different rules read `chedy qokal ol chey dal or`
uniquely. Both also admit two paths for the shift. Neither reads
f40r.5. The next word `shedy` is impossible in isolation on every
pointer. No transcription was changed.

Finally, hide all spaces while keeping the word count. Returning
to pointer 2 reduces the short example from four to three input
strings but increases f40r.5 from 12,247 to 15,041. Even with the
initial pointer and length known, the latter rises from 1,279 to
1,735. Distinguishing a proposed pair is a much weaker test than
reading an entire line.

[Pair constraints](constraints.tsv) · [Shuffled fits](specificity.tsv)
· [Other pairs](other_pairs.tsv) · [Initial positions](constrain.txt)
· [Line prefixes](prefix.tsv) · [Missing spaces](missing.txt)

## The last word

After the shifted `qokch dar`, the follower shows zero. The next
`ar` can still be written on pointer 2 using slot 14. For `or`,
slot 10 forces pointer 1 in both readings. The two inputs 10 and
10 leave the follower unchanged. Both paths finish `or` on pointer
4. Only the second disc still distinguishes the histories.

| Earlier spacing | Disc after or | Ordinary pointer for the last word | Possible three-letter endings beginning with da |
|---|---:|---:|---|
| qokchd ar | 10 | 4 | dad, dae, dak, dam, dar |
| qokch dar | 0 | 2 | dal, dar |

On 4 the writer can take `da` and then `m` on 3. Pointer 2
offers whole `dal` and `dar` pieces. With the last sign masked,
both spacings remain possible. No rule among the 120 solves both
demonstrations using only the shared ten-word prefix. The variants
in this table are tests of the code, not proposed readings of the
scan. [Traces](ending.txt) · [Final letters](ending.tsv)

## Reproduction

From this directory with the project environment and the repository's
`scripts` directory on PYTHONPATH, run the following in order.

```sh
for s in pairs recovery gate direct_reader home constrain missing specificity prefix ending; do python3 "$s.py" > "$s.txt" || break; done
```

[follower.py](follower.py) replays paths with the original writer
and compares their multiplicities with I590. [gate.py](gate.py)
enumerates routes for fixed words. [direct_reader.py](direct_reader.py)
checks the selected rule from individual signs. [home.py](home.py)
also checks every triple count for the three main rules against the
sequential reader. [missing.py](missing.py) verifies the number of
paths at each admitted spacing with that reader. All random orders
use seed 591. Draw zero is the stored order.
