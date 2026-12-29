# 2026-11-24 column_ring_choice

```toml
name = "column_ring_choice"
date = 2026-11-24
what = "The sign of the f66r column (and the label of a line of f49v) as a CHOICE of ring by membership: the ring that has that sign as its own item is set. Table of membership; a family of machines (the ring with the sign set to the zero line, to the beak of ring 3 or 4, against the same sign of the row; the row also turns against ring 1; unit line by order, line geometrically, block with an inscription); separately a family where the sign only says which ring is taken from"
question = "Are the words of a line composed from items at hand better when the ring chosen by the sign is set according to the sign, with the real column and the drawn wheel than with a shuffled column and a dealt wheel?"
measure = "A word goes when it decomposes entirely into pieces of items at hand (envelope, any variant). Own state minus others: words of the line from the state of its own line minus the mean from the states of the other lines of the same member, summed over lines; best member of the family."
null = "Best member of the whole family by the same code (1) on a column with the signs shuffled over its positions, (2) on a wheel dealt `matched` (`box.wheel.dealt_items`; for the family ring across rings 1, 3, 4, because inside a ring the ring keeps its items). p max = the larger of the two p."
control = "Planted text in the shape of a page (numbers of words of lines and their lengths, without filler, without errors): share 0.3 of the words from pieces at hand of one member with the real column, the rest from pieces anywhere on rings 1, 3, 4; two planted members per family. Registered: planted member within the 5th place of the family in ≥ 0.8 of texts, p max ≤ 0.05 in ≥ 0.8, text planted from a shuffled column p ≤ 0.05 in ≤ 0.2. f66r geo passed (16 of 16, 14 of 16, 0 of 4); f66r ring failed (15 of 20, 3 of 20); f49v geo failed (8 of 20, 16 of 20, 2 of 5); f49v ring failed (8 of 20, 1 of 20)."
script = "workbench/b0/2026-11-24_sloupec_volba/ring_choice.py (test), ring_choice_common.py (wheel as a value, family, states), ring_choice_table.py (tables), ring_choice_word.py (inscription of a block, after looking), ring_choice_word_test.py (inscription of a block with a check); builds on workbench/b0/2026-11-24_sloupec/column_common.py and column_state.py"
commit = "see git log"
verdict = "f66r, the sign builds the ring that has it and the line is written from the ray: no (check passed, power 1.00). f66r, the sign says only the ring from which it is taken: undecided (check failed). f49v: undecided for both families (check failed). The inscription of the block as a place on ring 1 (a hypothesis from the break, a test with a check): no (check passed, power 1.00)."
result = "f66r geo (1408 members): manuscript +16.7, shuffled column 17.8 ± 3.0 (p 0.65), dealt wheel 18.4 (p 0.69); planted text 27.8 to 43.5 against the null 16 to 20. f66r ring (36 members): manuscript +0.7 against 3.6 ± 3.5, not judged. f49v geo (384 members): +6.4 against 9.9 ± 3.7, not judged. Membership: only the row has 169 and `p`; no ring has `air` (f49v: 140, 192, 164); on all four rings are `y o s d l` (16 of the 34 signs of the column). Pairs of signs of a block as neighbours or on one ray in the drawn position: 8 of 15 blocks against 8.3 (p 0.70) and 10.0 on the dealt wheel (p 0.98). After looking: the row sign under the inscription of a block on ring 1: +16.7 against inscriptions dealt among blocks 8.0 ± 5.2 (p 0.051), against shuffled signs p 0.21. Test with a check (what the place adds over the item that carries the inscription): manuscript +12.9, inscriptions dealt among blocks 7.6 ± 4.7 (p 0.15), rings 3 and 4 dealt around a standing ring 1 10.2 (p 0.26); planted position 29 to 67, planted letter agreement −4.6 to +7.0."
facts = ["I399", "I400"]
files = ["table_run.txt", "f66r_geo_run.txt", "f66r_ring_run.txt", "f49v_geo_run.txt", "f49v_ring_run.txt", "f66r_geo_show.txt", "f66r_ring_show.txt", "f49v_geo_show.txt", "block_word_run.txt", "block_word_test_run.txt", "block_word_test_show.txt"]
data_in_git = true
filled = "subagent of the wheel agent (worktree sloupec_1124b), 24 Nov 2026"
```

**Question.** RemoteFox on 24 Nov 2026 (wheel agent's chat): "this was meant so that on 66 in that row before the text the sign x is used. so you know that it must set the wheel that has x, not some other wheel." Earlier the same day: "those items of column 66 are quite interesting, because they are almost certainly wheel settings, so they tell you something that is being set and where the encryption happens. special signs like x determine the wheels for you". On the beaks: "I would simply count both. or that all discs turn, right. idk. or maybe they are not beaks at all and the wheel has no beaks whatsoever." On the blocks: "yeah, like if you go through those signs in f66 it should be clear to you which circles they will be, right? and there are two signs for each inscription on the left". On the row: "2 can also turn relative to 1".

The hypothesis is the wheel agent's reading, not his words: the sign before a line says WHICH ring is set, and that by membership (the ring that has the sign as an item is set). What "set" means was proposed by the subagent as axes of the family.

**What was decided before and what was not.**
- `column_beak` (9 Nov): six pointers, each separately and the same for all lines (beak of ring 1, 3 or 4 onto the sign of the ROW, thread on the row, beak of ring 3 or 4 onto the mark of ring 1), the row stands, the setting must last the whole line under a greedy reader. The ring was not chosen by anything there. What is decided by it is only "a beak of a fixed ring onto a copy of the sign in the row, held for the whole line": ne.
- `column_state` (I391): the disc is chosen only by `x` (or also 169, 172, 195) as the "next disc" or a fixed display, an ordinary sign sets the beak to the sign of the row, the row always stands. Ne.
- Not covered and built here: choice of the ring by membership; the sign ON the chosen ring (not a copy in the row) as what is set; the row as a rotating disc, also against ring 1; both `v` as a beak and a variant without a beak; a block with an inscription as a unit.

## 1. Which rings have which sign (`table_run.txt`)

Item = the whole item of the ring is that sign. The angle is the centre of the item, places from 0.

| sign | in the f66r column | ring 1 | row (2) | ring 3 | ring 4 |
|---|---|---|---|---|---|
| `y` | 4× | 1× (101°) | 4× | 1× (98°) | 3× (32°, 113°, 153°) |
| `o` | 5× | 4× (352°, 41°, 252°, 282°) | 4× | 2× (357°, 28°) | 2× (99°, 301°) |
| `s` | 2× | 1× (98°) | 4× | 1× (92°) | 4× (24°, 106°, 137°, 282°) |
| `d` | 4× | 2× (355°, 249°) | 4× | 1× (3°) | 3× (355°, 146°, 162°) |
| `l` | 1× | 2× (10°, 256°) | 4× | 1× (24°) | 5× (315°, 38°, 62°, 128°, 286°) |
| `sh` | 2× | 1× (57°) | – | 1× (201°) | – |
| `f` | 4× | 1× (39°) | 2× | – | 1× (17°) |
| `r` | 1× | 2× (163°, 199°) | 4× | – | 2× (323°, 70°) |
| `x` | 3× | – | 4× | 1× (149°) | 2× (55°, 275°) |
| `e` | 1× | – | 4× | – | 1× (10°) |
| `t` | 2× | – | 4× | – | 1× (122°) |
| 172 | 1× | – | 4× | 1× (235°) | – |
| 195 (read as 172) | 1× | – | 4× | 1× | – |
| 169 | 1× | – | 4× | – | – |
| `p` | 1× | – | 2× | – | – |
| `air` | 1× | – | – | – | – |

- **Only the row:** 169 and `p`. **No ring:** `air`.
- **On all four:** `y o s d l`, together 16 of the 34 signs of the column. For them membership chooses nothing.
- **Membership narrows:** `sh` (1, 3), `x` (2, 3, 4), `e` and `t` (2, 4), 172 (2, 3), `f` and `r` (1, 2, 4).
- **f49v** (26 labels): `e` 4× (2, 4), `f` (1, 2, 4), `r` 2× (1, 2, 4), `p` 2× (only the row); `o y k s d` on all four; 140 (2×), 192 and 164 are on no ring.

**Blocks of f66r** (an inscription on the margin and its signs; from the paper transcription, not by eye):

| inscription | lines | signs and their rings | common | without the row |
|---|---|---|---|---|
| `rary` | `f66r.50`–`.51` | `y` 1234, `o` 1234 | 1234 | 134 |
| `sals` | `.52`–`.53` | `s` 1234, `sh` 13 | 13 | 13 |
| `qor` | `.54`–`.56` | `y` 1234, `d` 1234, `o` 1234 | 1234 | 134 |
| `dary` | `.57`–`.58` | `f` 124, 169 2 | 2 | – |
| `ykeol` | `.59`–`.60` | `x` 234, `air` none | 234 | 34 |
| `saly` | `.61`–`.62` | `d` 1234, `sh` 13 | 13 | 13 |
| `salf` | `.63`–`.64` | `y` 1234, `f` 124 | 124 | 14 |
| `fary` | `.65`–`.66` | `f` 124, `y` 1234, `o` 1234 | 124 | 14 |
| `qotesy` | `.67`–`.68` | `d` 1234, `s` 1234 | 1234 | 134 |
| `ykaly` | `.69`–`.71` | `f` 124, `e` 24, 172 23 | 2 | – |
| `doly` | `.72`–`.73` | `x` 234, `t` 24, `o` 1234 | 24 | 4 |
| `saiin` | `.74`–`.75` | 195 23, `l` 1234 | 23 | 3 |
| `qokal` | `.76`–`.77` | `r` 124, `t` 24 | 24 | 4 |
| `qolsa` | `.78`–`.79` | `o` 1234, `x` 234 | 234 | 34 |
| `raral` | `.80`–`.81` | `p` 2, `d` 1234 | 2 | – |

The intersection gives a single ring outside the row for `doly` and `qokal` (4) and `saiin` (3); for `dary`, `ykaly`, `raral` only the row remains.

**Pairs of signs of a block in the drawn position** (a separate number; the row may turn against ring 1, so the hypothesis is not judged by it):
- neighbours in the row: `dary` (`f`, 169), `ykaly` (`e`, 172); neighbours on ring 1, 3 or 4: `qor`, `fary`, `qotesy`, `ykaly`; on one ray across two rings: `rary`, `qor`, `saly` (`d` of the row under `sh` of ring 1), `fary`, `ykaly`, `saiin` (172 of the row and `l` of ring 4).
- Numbers of blocks (neighbours in the row / neighbours elsewhere / one ray / any): **2 / 4 / 6 / 8 of 15**.
  - Signs shuffled over the positions of the column (2000×): 1.5 / 4.3 / 6.9 / 8.3; p 0.47 / 0.72 / 0.80 / 0.70.
  - Wheel dealt `matched` (200×): – / 4.6 / 7.5 / 10.0; p 0.79 / 0.89 / 0.98.
- **Nothing above the null.** The neighbourhood of `f`,169 and `e`,172 in the row is visible, but two blocks of fifteen are also given by a random dealing of the signs.

**Inscription of a block on the wheel and the signs of the block under it:**
- as a whole item there are only `saly` (ring 1, place 1; under it in the row `l d`, sign of the block `d`) and `saiin` (ring 1, place 50; under it 172 and `o`, sign of the block 195 = 172);
- the other inscriptions lie only as a piece (`qor`: `qo` in `qokar`; `qokal`: `qoka` in `qokar`, `okal` in `okal`; `dary`: `dar` in `daram`, `dkedar`, `kedar`, `daro`, `teodar`);
- blocks where at least one of their signs lies under some place of the inscription: **12 of 15** against 9.6 with shuffled signs (p 0.075); blocks with all signs under one place: 0.

## 2. Sample on `f66r.50` to `.55` (`f66r_geo_show.txt`, `f66r_ring_show.txt`)

**Member named before the run** (line by order; the rings that have the sign are set, the row only when it has it itself; sign to the beak of ring 3, ring 3 itself by its `v` onto the copy of the sign in the row; at hand the ray and one place of the row on each side; the row is not written):

| line | sign | rings | how the wheel stands | at hand | goes | does not go |
|---|---|---|---|---|---|---|
| `.50` | `y` | 1, 3, 4 | r3 −3.0° (`v` on `y` of the row, 290.9°), r1 −170.1°, r4 −100.8° (their `y` to the beak) | r1 `yty s y daiir`, r3 `daiin daro v`, r4 `s y l` | 0 of 9 | `pdaiin oteedy opchedy chap chefchy shddy ypches cholpchd okedals` |
| `.51` | `o` | 1, 3, 4 | r3 +15.3°, r1 +27.0°, r4 +8.7°; ray 309.3° | r1 `dydas o k sher`, r3 `daiin daro v`, r4 `o v l` | 5 of 9: `sair shekey okal okedy okedy` | `qokeedar qokeedy qokal qokshd` |
| `.52` | `s` | 1, 3, 4 | r3 −20.6°, r1 +175.8°, r4 −8.6°; ray 273.4° | r1 `yty s y daiir`, r3 `daiin daro v`, r4 `x s l` | 0 of 9 | all nine |
| `.53` | `sh` | 1, 3 | r1 −122.9° (`sh` to the beak at 294.0°); ring 3 stands, `sh` is not in the row | r1 `rkedam sh ofol`, r3 `daiin daro v`, r4 `o l` | 2 of 10: `dar kolar` | `shdy qotedy chdy chedy qotedal chcpheor ykady qotey` |
| `.54` | `y` | 1, 3, 4 | as `.50` | as `.50` | 0 of 8 | `qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary` |
| `.55` | `d` | 1, 3, 4 | r3 +25.2°, r1 −35.5°, r4 −35.6°; ray 319.2° | r1 `okees d soefchees`, r3 `daiin daro v`, r4 `aiin d 170` | 0 of 8 | all eight |

On all 32 lines 71 words from the own state, own minus others −1.1.

**Best member of the family** (block; the row turned so that the copy of the first sign of the block stands under the place of ring 1 that carries the inscription of the block or its longest piece; state carried; at hand the ray ± one place; the row is written):

| block | line | how the wheel stands | at hand | goes | does not go |
|---|---|---|---|---|---|
| `rary` (`y`, `o`) | `.50` | row +8.7°, ray 215.8° | r1 `okeey daram qokar`, row `171 y e 172`, r3 `kedar dal`, r4 `otodal` | 1 of 9: `oteedy` | the other eight |
| | `.51` | the same | the same | 6 of 9: `qokeedar okal okedy qokeedy qokal okedy` | `sair shekey qokshd` |
| `sals` (`s`, `sh`) | `.52` | row +37.5°, ray 137.6° | r1 `dshdy dkals oty`, row `t s 170`, r3 `chety x`, r4 `l s d` | 6 of 9: `ykshedy chady cheeo okchody chekeey chedy` | `cthdy qokees chckhy` |
| | `.53` | the same | the same | 4 of 10: `shdy chdy chedy ykady` | `qotedy qotedal chcpheor dar qotey kolar` |
| `qor` (`y`, `d`, `o`) | `.54` | row +19.8°, `y` of the row under `qokar`, ray 226.9° | r1 `daram qokar okal`, row `171 y e 172`, r3 `kedar dal 172`, r4 `otodal sheky` | **8 of 8** | – |
| | `.55` | the same | the same | 4 of 8: `ykeeody okeody qokeey dyky` | `choekeey chekeody chctho rotaiin` |

On all 32 lines 135 words, own minus others +16.7. **It is not above the null** (section 3): on a column with shuffled signs the best member of the family gives 17.8 on average.

**Family ring** (the sign only says the ring): `.53` with the sign `sh` takes from rings 1 and 3 and 9 of 10 words go (`chcpheor` does not); the other five lines have the sign on all rings, all 118 items are at hand and 7 to 9 words of 8 to 9 go. The difference between lines is made here only by benches outside the wheel.

## 3. Test (`f66r_geo_run.txt`, `f66r_ring_run.txt`, `f49v_geo_run.txt`, `f49v_ring_run.txt`)

**Family geo**, axes (none decided beforehand):
- unit: line by order / line geometrically / block;
- sign on more rings: all are set (also the row) / the row only when it has it itself / the row does not turn;
- discs: four free rings / rings 3 and 4 as one disc; the row is always its own disc, it also turns against ring 1;
- where the sign of the chosen ring is set: zero line / beak of ring 3 / beak of ring 4 / against the same sign of the row;
- which occurrence of the sign: the first from the zero line / the one with the smallest turn;
- state carried between units / each unit from the drawn position;
- at hand: ray / ray and one place of the row on each side;
- the row is written / not written;
- for a block in addition pairs: the first sign names the ring and the last says against which sign of the row to set it (and vice versa); copy of the first sign in the row under the item of ring 1 that is the last sign (and vice versa); copy of the first or last sign in the row under the inscription of the block on ring 1.
- 195 is read as 172.

f66r has 1408 members, f49v (without blocks) 384. **Family ring** (at hand all items of the chosen rings) has 36 and 12 members.

Registration through `box.control` before the first line of each run (sha in the header of the listing).

| run | check: planted member within the 5th place | above both nulls | text from a shuffled column | check | manuscript | shuffled column | dealt wheel | verdict |
|---|---|---|---|---|---|---|---|---|
| f66r geo | 16 of 16 | 14 of 16 | 0 of 4 | **passed** | +16.7 | 17.8 ± 3.0, p 0.65 | 18.4, p 0.69 | **no** (power 1.00) |
| f66r ring | 15 of 20 | 3 of 20 | 0 of 5 | failed | +0.7 | 3.6 ± 3.5, p 0.78 | 1.2, p 0.59 | undecided |
| f49v geo | 8 of 20 | 16 of 20 | 2 of 5 | failed | +6.4 | 9.9 ± 3.7, p 0.81 | 7.5, p 0.63 | undecided |
| f49v ring | 8 of 20 | 1 of 20 | 0 of 5 | failed | +0.6 | 2.5 ± 4.3, p 0.67 | 2.9, p 0.88 | undecided |

- **f66r geo:** the planted text gives 27.8 to 43.5 against the null 16 to 20 (16 texts; p at the floor of what is attainable, 0.012 and 0.038). The manuscript lies in the middle of the null. The measure would see a planted signal of share 0.3.
- **f66r ring:** the sets at hand are whole rings and they overlap; the planted line member stands above the shuffled column (median p 0.017), but not above the wheel dealt across rings (median p 0.094), the planted block member is not visible at all (median p 0.59). The same limit as for the wide sectors in `column_state`.
- **f49v:** 26 lines and only 4 kinds of signs for which membership narrows. The planted member is not found at the top (8 of 20) and the text from the shuffled column passes in 2 of 5: the f49v column has 5× `y`, 4× `o`, 4× `e`, so a shuffled column is often close to the real one. I do not judge the numbers of the manuscript.

**Ranges.** "17.8 ± 3.0" is the mean and standard deviation of the BEST member of the family over the draws of the null, not a range of members. For planted texts the range is over texts.

## 4. Where it breaks

1. **Half of the column is not chosen by membership.** `y o s d l` (16 of 34 signs) are on all four rings; `x` is on three. A single ring outside the row comes out of the intersection of a pair only for three blocks.
2. **A sign on a ray offers a sign, the line wants inscriptions.** If I set `y` of rings 1 and 4 to the beak, at hand are `y`, `s`, `l` and neighbours; `f66r.50` and `.54` need `daiin`, `oteedy`, `qokar`, `oteeody`, `sheky`. One-sign marks stand together on the wheel (ring 4 almost entirely, ring 1 between inscriptions), so the ray at a mark takes marks again.
3. **The best member does not need the signs for the place.** The place on ring 1 is given to it by the inscription of the block (`qor` → `qokar`, `sals` → `dkals`), the sign only determines by how much the row is turned. That is why shuffling the signs does not knock it down.
4. **`f66r.54` goes 8 of 8, `.55` from the same state 4 of 8.** A block as a unit of one state does not hold even inside itself.

## 5. From the break: inscription of a block instead of signs (`block_word_run.txt`, after looking)

A hypothesis of the subagent, not his: **the place from which a block takes is named by the inscription on the margin (its item or a piece on ring 1), not by the signs of the column.** The signs then say something other than the place.

Tried at once on 32 members who set the row sign under the inscription of a block on ring 1:
- real inscriptions +16.7;
- inscriptions dealt among blocks (1000×): 8.0 ± 5.2, at most 26.6, **p 0.051**;
- signs shuffled over the column (1000×): 13.9 ± 3.3, p 0.21;
- wheel dealt `matched` (100×): 11.5 ± 5.6, p 0.19.

**Weak, only a hint.** The members were chosen after looking at the best member, the planted text was not. The dealt wheel does not knock the inscription down (p 0.19), so part of it is plain letter agreement (block `qor` has lines full of `qok-`), not a position on the wheel.

What would decide it: a planted text where a block takes from the surroundings of the item of its inscription, and a null that keeps the letters (the inscription at the same place of ring 1, but the neighbours on the other rings dealt). f49v has no inscriptions on the margin, an independent testimony will not come from there.

A second hypothesis from the break (not tried): the signs for which membership does not narrow (`y o s d l`) are not a choice of ring but something on the row (which copy, which quadrant); the choice of ring is carried only by `sh x e t f r` and numeric signs. A test on those 17 signs alone has 17 units and on f66r alone it will not have power.

## 6. Inscription of a block as a place on ring 1, with a check (`block_word_test_run.txt`, `block_word_test_show.txt`)

The hypothesis from section 5 (the subagent's): the inscription on the margin names a place of ring 1 (the item that carries the inscription or its longest piece), the row is turned by the copy of the sign of the block under that place and the lines of the block are written from the ray ± one place of the row.

**The measure separates position from letter agreement.** Per line: the words that go from the items at hand at that place, minus the words that go already from the item of ring 1 alone on the ray (that one carries the letter agreement of the inscription with the lines). From the difference "own state minus others", the best of 32 members (first or last sign of the block; first or nearest occurrence; state carried or not; ray or ± 1; row written or not).

**Nulls** (best member by the same code): inscriptions dealt among the 15 blocks (300×); a wheel where ring 1 and the row stand as drawn and rings 3 and 4 are dealt `matched` (100×): the item of the inscription stays and gives the same letters, the neighbours do not.

**The check, registered before the run, passed entirely:**

| planted text (share 0.3) | value | inscriptions dealt | wheel with dealt 3, 4 | registered | came out |
|---|---|---|---|---|---|
| position, line member (10 texts) | 33.0 to 67.1 | 9.2 to 15.4; p 0.003 to 0.007 | 17.6 to 35.0; p 0.010 to 0.030 | within the 3rd place and p max ≤ 0.05 in ≥ 0.8 | 20 of 20 and 19 of 20 (both members) |
| position, carried member (10) | 29.0 to 57.4 | 8.3 to 12.7; p 0.003 to 0.007 | 13.8 to 29.0; p 0.010 to 0.089 | | |
| letter agreement only (10): words from pieces of items that carry the inscription, without neighbours | −4.6 to +7.0 | p 0.59 to 0.99 | p 0.089 to 0.85 | p max ≤ 0.05 in ≤ 0.2 | 0 of 10 |
| position from inscriptions dealt among blocks (5) | 9.4 to 21.8 | p 0.15 to 0.55 | p 0.010 to 0.72 | p max ≤ 0.05 in ≤ 0.2 | 0 of 5 |

**Manuscript: +12.9** (the same member as in section 2). Inscriptions dealt among blocks 7.6 ± 4.7, **p 0.15**; wheel with dealt rings 3 and 4 10.2, **p 0.26**. **Verdict: no**, at power 1.00 (a planted position of share 0.3 gives 29 to 67).

**Sample** (best member; "only with neighbours" = the word does not go from the item of the inscription, it goes only with the items around):

| line | block | item of the inscription | row, ray | only with neighbours | does not go |
|---|---|---|---|---|---|
| `f66r.50` | `rary` | r1 `daram` | +8.7°, 215.8° | `oteedy` | the other eight |
| `.51` | | | | `qokeedar okal okedy qokeedy qokal okedy` | `sair shekey qokshd` |
| `.52` | `sals` | r1 `dkals` | +37.5°, 137.6° | `ykshedy chady cheeo okchody chekeey chedy` | `cthdy qokees chckhy` |
| `.53` | | | | `shdy chdy chedy ykady` | `qotedy qotedal chcpheor dar qotey kolar` |
| `.54` | `qor` | r1 `qokar` | +19.8°, 226.9° | seven words; `qokar` from the item itself | – |
| `.55` | | | | `ykeeody okeody qokeey dyky` | `choekeey chekeody chctho rotaiin` |

Two blocks where it does not go:
- **`doly`** (`f66r.72`–`.73`, signs `x t o`; item r1 `saly`, row +156.0°, ray 316.3°; at hand r1 `v saly soeos`, row `v x k`, r3 `daiin otey`, r4 `v l r`): 5 of 20. In `.72` `oteedy ykeeody ol ld` go, `sshedy sheocthy lshedy chokeey chekey chey` do not; in `.73` only `dor` goes, `ysheeod qoteeod qotol qoky chckhedy shey dcheol cheky cheo` do not.
- **`saiin`** (`.74`–`.75`, signs 195 `l`; item r1 `saiin`, row +170.4°, ray 301.8°; at hand r1 `v sher saiin`, row `e 172 o`, r3 `daiin v`, r4 `o v l`): 5 of 20. In `.74` only `daiin` goes; in `.75` `sheor ol ar rol` go. The inscription `saiin` lies on the wheel as a whole item and its lines take nothing from it.

**What follows:**
- The letter agreement between the inscription and the lines is itself small: from the item of the inscription alone 0 to 2 words per block go (10 words of 289). The hint p 0.051 from section 5 was thus neither position nor letters, and under the measure with a check it vanished.
- Blocks differ in how many of their words go at all from SOME place of the wheel with inscriptions (`qotesy` 16 of 21, `saiin` 5 of 20), not in where their inscription points.

## Limits

- The verdict "no" holds for the family as described: at hand is the ray or the ray ± one place of the row at the place where the sign was set. Wider windows and reading elsewhere than at the set sign are not there.
- The measure takes a word that decomposes ENTIRELY into pieces at hand; bench gallows are outside the wheel.
- Membership is "the whole item is that sign". A sign inside a longer item is not counted.
- 195 only as 172; 195 as a sign outside the wheel not run.
- Dealt wheel: the marks `v`, `x`, 169 to 172 stay in place (`box.wheel.dealt_items`), the row is not dealt.
- Shuffles: f66r geo 80 columns and 25 wheels per line (smallest p 0.012 and 0.038), ring 300 and 100, f49v geo 200 and 40.
- The check "planted member at the top" was after the probe, only on planted texts, relaxed from "best value" to "within the 5th place" (the planted member came out 1st to 3rd of 1408); it is in the registration.
- Section 5 and points (b), (c) of the table are after looking and without planted text. Section 6 has a check, but the hypothesis and the 32 members arose from looking at the best member on the same page.
- Section 6: the place of the inscription is the item of ring 1 with the whole inscription or its longest piece (at least two signs); an inscription on rings 3 and 4 is not searched for. The second null also leaves the neighbours on ring 1 standing.
- The probes are in workbench; `Wheel` (the wheel as a value, drawn and dealt, without installing into the process) and batch scoring of the sets at hand would belong in `box.wheel`.

## Commands

From `data/`, W = `../workbench/b0/2026-11-24_sloupec_volba`, P = `../scripts:../workbench/b0/2026-11-24_sloupec:$W`:

```
PYTHONPATH=$P ~/voynich_venv/bin/python3 $W/ring_choice_table.py > results/2026-11-24_column_ring_choice/table_run.txt
PYTHONPATH=$P ~/voynich_venv/bin/python3 $W/ring_choice.py --page f66r --family geo --plants 8 --null-draws 80 --dealt 25 > results/2026-11-24_column_ring_choice/f66r_geo_run.txt
PYTHONPATH=$P ~/voynich_venv/bin/python3 $W/ring_choice.py --page f66r --family ring --plants 10 --null-draws 300 --dealt 100 > results/2026-11-24_column_ring_choice/f66r_ring_run.txt
PYTHONPATH=$P ~/voynich_venv/bin/python3 $W/ring_choice.py --page f49v --family geo --plants 10 --null-draws 200 --dealt 40 > results/2026-11-24_column_ring_choice/f49v_geo_run.txt
PYTHONPATH=$P ~/voynich_venv/bin/python3 $W/ring_choice.py --page f49v --family ring --plants 10 --null-draws 300 --dealt 100 > results/2026-11-24_column_ring_choice/f49v_ring_run.txt
PYTHONPATH=$P ~/voynich_venv/bin/python3 $W/ring_choice.py --page f66r --family geo --dealt 0 --show > results/2026-11-24_column_ring_choice/f66r_geo_show.txt
PYTHONPATH=$P ~/voynich_venv/bin/python3 $W/ring_choice_word.py > results/2026-11-24_column_ring_choice/block_word_run.txt
PYTHONPATH=$P ~/voynich_venv/bin/python3 $W/ring_choice_word_test.py --plants 10 --null-draws 300 --dealt 100 > results/2026-11-24_column_ring_choice/block_word_test_run.txt
PYTHONPATH=$P ~/voynich_venv/bin/python3 $W/ring_choice_word_test.py --dealt 0 --show > results/2026-11-24_column_ring_choice/block_word_test_show.txt
```

Times on one x86_64 core: f66r geo 14 min, block inscription with a check 12 min, f49v geo 5 min, the others under 3 min.
