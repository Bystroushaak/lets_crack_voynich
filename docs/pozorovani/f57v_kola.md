# Wheels after f57v: a page built as an aid and a family of its readings

> !! **Status: pilot, 5 Oct 2026.** The wheel is built as an exact copy of the page, and above it a family of 66 million ways to read it. The pilot tried 240 of them on three texts, and the same on twelve control wheels with the same layout and different content. Two things came out: (1) almost no reading can be read back, because against the seventeen marks of one quadrant there stand in the rings only 6 to 13 different items; (2) the real wheel did not do better than the control ones. The test on the items "marks + word" and the test of the column from f49v as a schedule of settings found nothing above the control. So nothing follows from the pilot about f57v; it is 240 readings of 66 million and three of the four properties of the reading of the centre are the estimate of one reader.

*The assignment from RemoteFox, 5 Oct 2026: "Can't we just build the real rings that will be an exact copy of those on the page? And on top of that permutations of guesses of combinations, say swap these quadrants when this comes out." The conjecture: f57v is a key, the centre says "make a wheel and on top of that one more permutation", the cross in the middle says what to do when which quadrant comes out, and that is why the four figures stand in such peculiar poses and point at each other. Scripts `scripts/archive/f57v_wheel.py` (the wheel) and `scripts/archive/analysis/f57v_wheels.py` (the family, tests, search), output `data/results/2026-10-05_f57v_wheels/f57v_wheels_run.txt`, table `data/results/2026-10-05_f57v_wheels/f57v_wheels.tsv` (a line for each member, wheel and text). The measurement of the page that this starts from is in `docs/pozorovani/f57v_kotouc.md`; the reading of the items "marks + word" from the side of word construction in `docs/pozorovani/f57v_polozky_cteni.md`.*

## 1. What is built

![A wheel built after f57v: four rings with items at measured angles, four quadrants of the row, halves A and B, figures, hands and the order of quadrants](../../images/znacky/f57v_kolo.svg)

The wheel is an object in a computer that holds everything that is measured on the page, and nothing more:

- **Four rings** with every item at the angle where it stands on the scan (`data/f57v_prstence.tsv`): the first ring 54 items, the second 68 marks, the third 31, the fourth 35. Nothing is aligned to a regular grid.
- **The row.** The second ring is seventeen marks four times around. One pass is one quadrant; the quadrants are not 90° each, but 97.7°, 88.9°, 84.7° and 88.7°, as the scribe wrote them.
- **The differences between the passes** the wheel finds itself from the table: the ninth place is `f` / `f` / `p` / `p` and the sixteenth `I` / `c` / `c` / `c`. The ninth place divides the wheel into two halves (A with `f`, B with `p`).
- **The centre:** eight words (four in a cross, four along the circle), four figures with the side from which each is seen, and two hands that reach to the inner circle (at 37° and 215°, almost exactly opposite each other).
- **Turning.** Any ring can be turned by any angle. A turn "by k places" means the angle that carries the beginning of the row to its k-th mark; so it is an angle that the page really has, not a multiple of 5.3°.
- **Reading.** At an angle stands the item that overlaps it; in a gap the one with the nearer edge. "What stands against a mark" takes to this a tolerance of half the usual gap of the ring being read (0.95° in the first, 1.48° in the third, 1.55° in the fourth): a mark pointing into a gap thus takes both neighbours, a mark pointing into a word only that word.

A check of the construction: the rule by which the wheel looks for the items "one to three marks and a word after them" finds 19 of the 20 items measured by hand (`data/f57v_polozky.tsv`); the twentieth differs only in that the transcription writes `saly` and the scan `sal` + `y`.

**How much room there is on the wheel.** Against the seventeen marks of one quadrant there do not stand seventeen different things:

| what is read against a mark | 1st quadrant | 2nd | 3rd | 4th | all 68 marks |
|---|---|---|---|---|---|
| the whole item of the first ring | 13 | 10 | 11 | 11 | 42 |
| the whole item of the third ring | 9 | 9 | 7 | 8 | 29 |
| the whole item of the fourth ring | 11 | 9 | 6 | 6 | 23 |
| the beginning from the 1st, the core from the 3rd, the ending from the 4th ring | 16 | 13 | 12 | 11 | 50 |
| the mark of the row itself | 16 | 16 | 16 | 16 | 18 |

Words are wider than marks, so under two to four marks stands the same word. And the row itself has `r` in two places (4th and 12th), so seventeen places give only sixteen different marks. This number decides everything that follows.

## 2. The family of machines

The content is given by the page. Only the way of reading changes. Every member of the family has a short code of ten fields from which it can be built again at any time, for example `l-P134-m-g-b-l-0321-v-0-0`.

| field | what it determines | options |
|---|---|---|
| unit | what one piece of input is | `l` letter (the 17 most frequent letters of the text get the 17 places of the row in alphabetical order), `s` syllable, `w` word (the 68 most frequent get the 68 marks); what has no place is not written |
| selection | what the place selects | `M` the mark of the row itself; `W` the whole item of one ring; `J` the same, the items of one word of the text written together; `P` the beginning, core and ending from three rings at the same mark; `T` three units in a row: the first gives the beginning, the second the core, the third the ending; `X` two units as coordinates: the first turns the wheel, the second is read. With the choice of rings 22 options |
| pointer | where it is read | `m` under the mark; `x` mirrored across the axis of the two hands that reach to the rings |
| step | by what the wheel is moved | `n` by nothing; `p` by every written piece; `w` by every word of the text; `l` by every line; `g` by the last written sign (its place in the row: a cipher that aligns itself); `u` by the unit just written |
| movement | what moves | `q` quadrant (by order); `t` the ring being read; `b` both |
| rest | when it returns to the beginning | `l` line, `p` paragraph, `g` page, `n` never |
| order | the order of the four quadrants | all 24; `0321` is the one we read today from the hands of the figures |
| program | what happens when which quadrant comes out | `n` nothing; `c` it is read in the quadrant that the figure points to; `w` the quadrants are swapped in pairs; `o` every second one is read from the opposite side of the wheel; `b` every second one backwards; `r` every second one from the next ring; `v` by how the figure is drawn: from the front as it stands, from behind from the opposite side of the wheel, in profile by a quadrant to the side |
| half | what the half with `p` at the ninth place does | `0` nothing; `b` the row backwards; `o` the opposite side; `r` the next ring; `x` a piece written backwards |
| schedule | the column from f49v as a setting by lines | `0` off; otherwise two letters, see section 5 |

Altogether 66,306,240 codes (after discarding the combinations that cannot differ). They cannot all be walked through; they are taken by a draw with a recorded seed, half with the order read from the hands and half with another.

**What the family takes from the manuscript.** A single table: the habit in merging, that is how often a piece of one or two signs is written together with the next word depending on its first sign (from the odd pages of form B: before `y` 94%, `d` 93%, `k` 87%, `ch` 70%, `q` never; on average 80%). And the list of signs of the manuscript by frequency. No table of what follows what.

## 3. Two conditions before measuring

**(a) It can be read back.** The written text (already merged according to the habit) is read only with the wheel in hand; the reader follows the state by the same rules. A unit is counted when all the readings that remain give it. Measured: the share of units read, the share of the letters of the whole input that come back, and how many units one damaged sign costs. A machine that cannot be read back is not a cipher. The threshold is 80% of units read.

**(b) It writes from the material of the page.** Every written piece is a mark of the row, an item of a ring or a compound of the beginning, core and ending of items; the code of the member says which. This is checked on the written pieces and came out 100% for all members.

## 4. The sieve and the control wheels

**The sieve** is eight numbers computed by its own light code on the first 2,000 written words: the seam (how much the last sign of a word says about the first sign of the next), the share of the four most frequent cores, word linkage (against words shuffled inside a line; the first and last word of a line stay in place, otherwise even the manuscript comes out negative), the length of a word and its variance, the number of different words, the share of words written once and the share of words with a sign rarer in the manuscript than 0.1%. The distance of a text from the manuscript is the average of the deviations in multiples of the fluctuation between windows of the manuscript. Members are selected on the odd pages of form B and evaluated on the even ones.

To make clear what the distance means: the odd half of B is 0.45 from the even one; form A from form B 3.46.

**The control wheels** have the same angles, the same quadrants and different content. There are three kinds, four of each:

- *shuffled*: the items of the first, third and fourth ring dealt anew among their places;
- *replaced*: every item replaced by a word of the manuscript with the same number of signs (a single sign by a sign that the manuscript writes separately);
- *plain row*: the seventeen marks replaced by the seventeen most frequent signs of the manuscript.

If the control wheels come out the same as the real one, the search says nothing about f57v.

## 5. Three tests before measuring

### The items "marks + word" as worked examples

In the first and third ring there stand twenty groups: one to three marks and a word after them. Reading as coordinates: the last mark is the place in the row, the marks before it the setting of the wheel; a member of the family is to find at those coordinates the word that stands after them. 2,735 members were tried, each in one position for all groups (the best of four). The control wheels look for their groups by the same rule.

| wheel | members that find at least one word | most words | parts of words found, average per member |
|---|---|---|---|
| page | 496 | 3 | 2.35 |
| shuffled (4) | 125 to 559 | 1 to 3 | 1.76 to 2.42 |
| replaced (4) | 180 to 494 | 1 to 2 | 1.37 to 1.96 |
| plain row (4) | 475 to 673 | 3 to 4 | 1.93 to 2.10 |

Three of the twelve control wheels have the same number of members with a find or more, one has more parts found. The best member of the page out of 2,735 found three words out of twenty. This is the number that a wheel with shuffled words gives as well: the finds are made by the word standing right next to its marks and short readings getting to it by geography. **The coordinates were not confirmed.** This agrees with the reading of the items from the other side (`docs/pozorovani/f57v_polozky_cteni.md`: the same mark in the same place does not give the same word edge).

The second reading, according to the same document: the marks are not the coordinates of the word after them but **a record of the state after the word before them**. In a cipher that aligns itself, the state is determined by the last written sign. The last sign of the word before a group is the last mark of the group in 3 groups of 20 (control wheels 1 to 3). With the reading "which mark the wheel points to after that word" (1,491 readings of the pointer) it is one of the marks of the group on average 2.02 times of 20; the control wheels 0.57 to 2.44, three of twelve the same or more. **This did not come out above the control either.**

### The column from f49v as a schedule of settings

A suggestion from 5 Oct: the column `p o r y e ɔ` before the lines of f49v, written three times under one another, is a schedule of how to set the wheel on which line. Four of the six signs are places of the row (`p` 9, `o` 1, `r` 4 or 12 depending on the shape, `y` 15); `e` and the small arc have no place. The cycle runs across paragraph boundaries. The first cycle starts with `f` and has the first shape of `r`, the other two `p` and the second shape, just like the halves of the wheel.

In the family this is the field "schedule": line k of the page sets the wheel at the place of the k-th sign of the cycle. What `e` and the small arc do is a parameter with three readings: `k` they leave the last setting, `r` they return the wheel to rest, `q` they move it by a quadrant (the small arc by two). The second letter says which form of the cycle holds: `a` the form with `f` and `r` in the fourth place (forces half A), `b` the form with `p` and `r` in the twelfth (half B), `c` the first cycle of the page `a` and the others `b`, as it is on f49v. The interruptions of the cycle on f49v (`k`, `d`, `y`) are also places of the row and are taken so in the test; `s` and `@164` set nothing and their lines are left out.

A direct test on f49v: can a member, in the setting given by the sign of the line, write the parts of words that really stand on that line more often than with the signs of the column shuffled among the lines? (The same check as for the earlier test T5.)

| reading of `e` and the small arc / form | members | with p ≤ 0.05 | expected by chance | lowest p |
|---|---|---|---|---|
| they leave the setting / a, b, c | 240, 208, 234 | 3, 9, 14 | 12.0; 10.4; 11.7 | 0.028; 0.012; 0.002 |
| rest / a, b, c | 210, 197, 223 | 10, 6, 10 | 10.5; 9.9; 11.2 | 0.002; 0.006; 0.002 |
| the next quadrant / a, b, c | 191, 233, 234 | 23, 23, 15 | 9.6; 11.7; 11.7 | 0.006; 0.002; 0.002 |
| all | 1,970 | 113 | 98.5 | 0.002 |

A hundred and thirteen members of 1,970 under five percent is as many as chance gives (98.5), and the lowest value of 0.002 is the smallest that 500 shufflings can give. The reading "the next quadrant" has twice as many members under five percent as expected (23 and 23 against ten and twelve); the members are, however, not independent (they often differ in just one field), so I take it as a place to look at in the full search, not as a finding. A check with a planted signal: when half of the words of every line are replaced by pieces that the member writes in the given setting, the test finds it in 60 members of 60. A weaker influence (on a quarter of the words and less) was not tested. **The column as a schedule of settings was not confirmed on f49v.**

## 6. What the pilot showed

240 members, three texts (French, Dutch and Occitan from the ten texts on which the family of ciphers is measured), thirteen wheels, 9,912 runs.

**Reading back.** How many members of 240 read back at least the given share of what they wrote:

| wheel | at least 30% | at least 50% | at least 80% | at least 95% | best |
|---|---|---|---|---|---|
| page | 32 | 5 | 1 | 0 | 85% |
| shuffled (4) | 22 to 28 | 3 to 6 | 1 | 0 | 85% |
| replaced (4) | 25 to 34 | 5 to 11 | 1 to 2 | 0 | 85 to 89% |
| plain row (4) | 31 to 33 | 5 | 1 | 1 | 100% |

Half of the members read back at most 5% of units. The single member that passes the 80% threshold on the page reads only the row of marks (letter → mark), so it does not depend at all on the content of the other rings, and 90% of its words contain a sign that the manuscript hardly writes. The wheel with a plain row reads it at 100%, the page only at 85%, because the row has `r` twice. One damaged sign costs this member 2.4 units.

The reason is the table from section 1: seventeen marks point to 6 to 13 different items. A wheel on which a word of the neighbouring ring is read against a mark thus cannot be read back, whatever permutation of quadrants is added to it, because a permutation does not increase the number of different items. Reading back would work only if the reader knew something more that cannot be seen on the page (for example which of the marks above a long word the scribe meant).

**The sieve: page against control wheels.** A lower distance means closer to the manuscript.

| among members | wheel | best member | average of the five best | median |
|---|---|---|---|---|
| all (without the reading condition) | page | 2.64 | 3.27 | 4.83 |
| | shuffled | 2.53 to 4.02 | 3.51 to 3.85 | 4.69 to 4.81 |
| | replaced | 2.44 to 3.40 | 2.61 to 3.36 | 4.80 to 4.99 |
| | plain row | 3.04 | 3.32 to 3.54 | 4.83 |
| read at least 30% | page (32 members) | 3.64 | 4.14 | 4.98 |
| | shuffled | 3.76 to 4.44 | 4.14 to 4.41 | 4.83 to 5.37 |
| | replaced | 2.29 to 4.12 | 3.85 to 4.51 | 5.43 to 5.58 |
| | plain row | 3.64 to 4.32 | 4.04 to 4.08 | 5.03 to 5.40 |

- Without the reading condition, 2 control wheels of 12 are as close or closer than the page by the best member, 3 by the five best and 8 by the median. Among the members that read at least 30% it is 4, 8 and 2 of 12.
- **The page lies in the middle of the control wheels.** Closest to the manuscript of all came the wheel with replaced words (2.29 and 2.44), not the page.
- The best member of the page (`w-T431-m-g-t-g-0321-c-b-0`, distance 2.64) has a seam of 0.243 (manuscript 0.252) and 649 different words (manuscript 658), but reads back 15% of what it wrote, and 14% of its words have a rare sign. It is not a cipher. For comparison: form A is 3.46 from form B.
- The distances are crude: the best members are six times farther from the manuscript than one of its halves from the other.

**The order of quadrants read from the hands.** Eight members for which the order matters went through all 24 orders. The order read from the hands (1 → 4 → 3 → 2) ended among them in 1st, 13th, 22nd, 5th, 23rd, 12th, 7th and 6th place. That is the distribution that chance gives. In the test of items the order from the hands has 2.38 parts found per member, the other orders 2.33.

## 7. What the full search will do and how much it costs

One command, one process, resumable (it skips what is already in the table):

```
cd data && PYTHONPATH=../scripts uv run --project .. python ../scripts/archive/analysis/f57v_wheels.py full members=20000 > f57v_wheels_full_run.txt
```

One run takes 136 ms (Raspberry Pi, alongside three other jobs). A member is measured on two texts and thirteen wheels, that is 26 runs: **a thousand members is about an hour, twenty thousand about twenty hours**. It can be split among processes with the option `part=1/3`, `part=2/3`, `part=3/3` (each writes to its own table, then the output `report full`). What passes reading back and the sieve will go through the full measurement of 36 measures via `scripts/metrics.py`, once it is rebuilt.

According to the pilot, however, it does not pay to run the family as it is. Nine members of ten cannot be read back and in the remaining ones the content of the rings does not decide. The full search makes sense only after one of two things is decided: either reading back is given up (then only "a machine that writes similarly" is searched for, and a wheel with other words can do that too), or a reading is found that adds places to the wheel. Candidates for such a reading: a word is determined not by one mark but by a pair (mark, quadrant) over all 68 places; items are read by signs, not by words; the fourth ring is itself a second scale.

## 8. What this cannot show

- **The pilot is 240 readings of 66 million.** That there is nothing among them does not say that there is nothing in the family. It says that the real wheel as a whole does not stand out, and that is a claim about the average, not about every member.
- **The family is my choice.** Another reasonable reading (another order of letters on the row, another unit, another way of composing a word) need not be in it.
- **The sieve is eight crude numbers** on 2,000 words. The full measurement has 36 measures and ranges from halves of the manuscript.
- **The habit in merging** is computed crudely (from pairs where the short piece is not one of the beginnings of a word); a more exact measure is in `docs/FACTS.md` P48 and is computed from the corpus, which is being rebuilt right now.
- **Texts without drawings.** A new start after every interruption (A35) is here only the beginning of a line; a text interrupted by a drawing is not modelled.
- **The test of items** has twenty items and for the shuffled wheel the groups are searched for anew, so there are 20 to 23. A setting that changes a word beyond recognition cannot be recognized from twenty items.
- **The f49v test** sees only the influence on half of the words of a line, like T5.

## 9. Where I guessed

These are the places where an eye on the scan or a decision is needed:

1. **From which side each figure is drawn** (the upper one from behind, the right one from the front, the lower one in profile facing left, the left one in profile facing right): one reader, unverified (`remotefox_analyza_kola_pokusy.md`, diary of 5 Oct). The program `v` stands on this.
2. **The order of quadrants from the hands** (1 → 4 → 3 → 2): the left figure reaches to the lower one and the lower one to the right; that the right one continues to the upper one and the upper one to the left is a supplement so that the circle closes. I chose the start at the upper figure because its hand reaches to the ring.
3. **What "in profile" means**: facing right I read as a quadrant clockwise, facing left counterclockwise. It could be the other way round.
4. **The axis of mirroring** runs through the two hands at 37° and 215° (angles from `docs/pozorovani/f57v_kotouc.md`, the pale hand has an error of about 3°).
5. **Letters on the row**: the seventeen most frequent letters of the text in alphabetical order on seventeen places. The page says nothing about this.
6. **Which quadrant is first** and that the quadrants are counted from the beginning of the row (308.6°).
7. **The mark `@169;v`** at the tenth place I take as one mark of two signs; so it is never "found" as the last sign of a word.
8. **`f` and `p` at the ninth place and `I` at the sixteenth** are from the transcription; on the scan this is not verified.
9. **What `e` and the small arc do** in the column of f49v: the three readings that I tried are mine; "a change in the number of `e`" was not tested.
10. **The division of the rings into items** is by the scan (`f` + `o` before `rkedam` may be the word `fo`, `s` + `aiin` the word `saiin`).
11. **The reading-back threshold** of 80% and the secondary threshold of 30% are chosen, not derived.

## Files

`scripts/archive/f57v_wheel.py`, `scripts/archive/analysis/f57v_wheels.py`, `data/results/2026-10-05_f57v_wheels/f57v_wheels_run.txt`, `data/results/2026-10-05_f57v_wheels/f57v_wheels.tsv`, `images/znacky/f57v_kolo.svg`. Run from `data/`: `PYTHONPATH=../scripts uv run --project .. python ../scripts/archive/analysis/f57v_wheels.py pilot > f57v_wheels_run.txt` (the first run about 25 minutes, the next only rewrites the output from the saved table).
