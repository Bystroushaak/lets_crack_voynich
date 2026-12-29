# 2026-11-25 margin_examples

```toml
name = "margin_examples"
date = 2026-11-25
what = "Fifteen inscriptions on the margin of f66r as MODEL EXAMPLES of the f57v wheel: an inscription is what the wheel yields at the setting that the signs of the block say (inscription + two, in places three, signs of the column). A table of compositions of each inscription from at most three pieces of items of the wheel; a family of rules \"signs of the block → turn → inscription\" (4.7 million members); separately a variant where the inscription is not an output but the name of a setting of the row against ring 1"
question = "Does one rule (a setting by the signs of the block + a copy from the thread) yield more of the fifteen inscriptions than the same search with the signs shuffled among blocks, on a dealt wheel and on words of the book of the same lengths?"
measure = "One member (setting + copy) for all 15 blocks: how many inscriptions it writes exactly; alongside how many signs it gives at the right place (signs written beyond the length of an inscription are subtracted). The best member of the family for each of the two numbers."
null = "The best member of the whole family by the same code (1) with pairs and triples of signs shuffled among blocks, (2) on the wheel dealt `matched` (`box.wheel.dealt_items`, rings 1, 3, 4; the row and marks stand), (3) instead of inscriptions 15 words from lines of f66r of the same lengths. p max = the largest of the three p, on exact inscriptions."
control = "Planted inscriptions: one member of the family writes 15 \"inscriptions\" from the real signs of the blocks, in two of them one glyph copied wrongly. Registered through `box.control` before the run: nobody beats the planted member and p max ≤ 0.05 in ≥ 0.8 of texts (came out 3 of 3 and 3 of 3); planted only 8 blocks of 15, the others with real inscriptions, p max ≤ 0.05 in ≥ 0.8 (2 of 2); inscriptions planted from signs shuffled among blocks p max ≤ 0.05 in ≤ 0.2 (0 of 1). Passed entirely."
script = "workbench/b0/2026-11-25_okraj/margin_common.py (state of the wheel from signs, copy, measure, search), margin_test.py (test with a check and a sample), margin_table.py (table of compositions and three observations by eye), margin_name.py (variant: name of a setting); builds on workbench/b0/2026-11-24_sloupec_volba/ring_choice_common.py"
commit = "see git log"
verdict = "The inscription as an output of the wheel with the setting by the signs of the block: no (check passed, power 1.00). The variant \"inscription = anchor on ring 1 + sign of the row under its cut\": weak, only a hint (after viewing, without a planted check)."
result = "Family 2376 settings × 1992 copies: manuscript 2 inscriptions of 15 exactly (`saly`, `saiin`, both whole items of ring 1), nulls together 1.13 ± 0.34; p 0.20 against shuffled signs, 0.10 against the dealt wheel, 0.17 against words of the book. Signs: 18 of 67 against 16.0 (p 0.70). Planted member: 13 of 15 against a null of 1.8 to 3.4; planted 8 of 15: 6 exactly against 2.1. Table: `qotesy` and `qolsa` do not go from at most three pieces at all, only `saly` and `saiin` go as one piece; `ary`, `yk` and `rar` are not on the wheel as a piece. Variant: 8 of 15 inscriptions are an anchor of ring 1 or its start + one sign (words of the book 4.4 ± 1.5; p 0.018); the sign of the block stands under the cut of the anchor for 4 (`saly`/`d`, `saiin`/172, `qor`/`d`, `qokal`/`r`) against 1.9 with shuffled signs (p 0.068), 1.2 on the dealt wheel (p 0.025), 0.8 for words of the book (p 0.004)."
facts = ["I401"]
files = ["table_run.txt", "margin_test_run.txt", "margin_show.txt", "margin_name_run.txt"]
data_in_git = true
filled = "subagent of the wheel agent (worktree okraj_1125), 25 Nov 2026"
```

**The hypothesis is the wheel agent's, not his words:** the fifteen inscriptions on the margin of f66r are model examples; an inscription is what the wheel yields at the setting that the signs of the column next to it say. The opposite direction to I400 (there the lines of a block were written from the place of the inscription).

**His sentences on which it relies** (RemoteFox, verbatim):
- 10 Nov 2026 ~20:00: "that second text maybe has a point that the word there can be composed of two things, like fary f+ary. is there ary on disc 1?"; "hm, on ring 4 there is also ar (171 ar / 171ar)"; "I don't know how you would set that disc according to the words, but it would be worth trying".
- 24 Nov 2026: "this was meant so that on 66 in that row before the text the sign x is used. so you know that it must set the wheel that has x, not some other wheel."; "yeah, like if you go through those signs in f66 it should be clear to you which circles they will be, right? and there are two signs for each inscription on the left"; "2 can also turn relative to 1"; on the beaks: "I would simply count both. or that all discs turn, right. idk. or maybe they are not beaks at all and the wheel has no beaks whatsoever."
- 24 Nov 2026 (the shape of the hole): "I think the input is somehow turning the beak, probably on wheel 2. the discs are mixed into it."
- 25 Nov 2026: "I can't interpret the word on the left. the sign before each line is either a) the setting of one circle for that line, or b) since there are two of them, the setting of two circles. cleartext enters the wheel by setting some sign (beak, maybe, of circle 3) to the sign corresponding to the sign from the cleartext on circle 2." and "what does that word on the left in 66 do? it looks almost like it somehow transforms, I don't get how."

**How this differs from before.** I77 (a template of seven words, the last consonant between signs), I86, rules P1 to P6 and two-piece programs for `dary`, `fary`, `rary` did not turn the wheel according to the signs of a block. Here the signs of a block set the rings and the thread and the inscription is copied from that state.

## 1. Table of compositions (`table_run.txt`, a sample without statistics)

Piece = the start of an item, its end, or a whole item (a one-sign mark only whole); rings 1, 3, 4 and the row; at most three pieces, each from a different ring. For each composition it is given by how much each ring would have to be turned for the pieces to lie on one ray, and which sign of the row stands under the ray (`*` = it is among the signs of the block).

| inscription | signs | compositions | without turning | into one place of the row | sign of the block on the ray | pieces 1 / 2 / 3 |
|---|---|---:|---:|---:|---:|---|
| `rary` | `y o` | 1259 | 2 | 2 | 359 | 0 / 0 / 1259 |
| `sals` | `s sh` | 2013 | 1 | 5 | 1084 | 0 / 24 / 1989 |
| `qor` | `y d o` | 132 | 0 | 0 | 35 | 0 / 12 / 120 |
| `dary` | `f` 169 | 2749 | 2 | 4 | 175 | 0 / 94 / 2655 |
| `ykeol` | `x air` | 106 | 0 | 0 | 0 | 0 / 0 / 106 |
| `saly` | `d sh` | 2100 | 1 | 1 | 46 | 1 / 26 / 2073 |
| `salf` | `y f` | 550 | 0 | 1 | 306 | 0 / 4 / 546 |
| `fary` | `f y o` | 394 | 0 | 0 | 289 | 0 / 0 / 394 |
| `qotesy` | `d s` | 0 | – | – | – | – |
| `ykaly` | `f e` 172 | 327 | 0 | 0 | 0 | 0 / 0 / 327 |
| `doly` | `x t o` | 486 | 1 | 1 | 49 | 0 / 0 / 486 |
| `saiin` | 195 `l` | 823 | 4 | 4 | 151 | 1 / 162 / 660 |
| `qokal` | `r t` | 92 | 2 | 2 | 0 | 0 / 20 / 72 |
| `qolsa` | `o x` | 0 | – | – | – | – |
| `raral` | `p d` | 391 | 0 | 1 | 24 | 0 / 0 / 391 |

- **`qotesy` and `qolsa` do not go from at most three pieces at all.** As one piece only `saly` and `saiin` go (whole items of ring 1).
- Six inscriptions (`rary`, `ykeol`, `fary`, `ykaly`, `doly`, `raral`) go only from three pieces, typically two one-sign marks and one piece of an item. There are then hundreds to thousands of compositions, because `r`, `y`, `d`, `o`, `l`, `s` are on the wheel many times; a composition by itself says nothing.
- Where the sources differ: the paper transcription (used) against the table of heights on the scan gives different signs for 10 blocks of 15 (`ykeol`, `saly`, `salf`, `fary`, `qotesy`, `ykaly`, `doly`, `saiin`, `qolsa`, `raral`; listing in the header of `table_run.txt`).

**Three observations of the wheel agent by eye, verified from the data:**
1. **The cut `sal|y` at `d`: fits.** The thread through `d` of the first quadrant of the row (319.2°) lies on ring 1 in the glyph `y` of the item `saly`, to the left of it is `sal`. The block `saly` has the sign `d`. But the sign `d` is also had by the blocks `qor`, `qotesy`, `raral`.
2. **The neighbours `f s y` on ring 4: fits** (items 9, 10, 11 at 17.0°, 24.2°, 31.8°). Under the thread through `d` they would be placed by turning the four by −57.8°, −65.1°, −72.6°. The last sign of the inscription is among the signs of the block for `sals` (`s`) and `salf` (`f`), for `saly` not (`d`, `sh`).
3. **The rows: `sal` is on the wheel only as the start of `saly`, `qo` only as the start of `qokar`; `ary`, `yk` and `rar` are not on the wheel as a piece.** `ar` is a whole item on ring 1 (place 4) and 4 (place 18) and the end of `sar`, `qokar`, `dkedar`, `kedar`, `teodar`. The row `-ary` thus does not come from the wheel otherwise than `r`/`d`/`f` + `ar` + `y` from three places.

## 2. Family "signs of the block → turn → inscription" (`margin_test_run.txt`)

**State** = the turn of the four rings and the angle of the thread. **Settings** (2376, no axis decided beforehand):
- discs: 1|2|34, 1|2|3|4 (the row also turns against ring 1), 12|3|4;
- a sign on more rings sets all / the row only when it has it itself / the row does not turn;
- what a sign does with the ring that has it as an item: sets it under the thread (the thread starts at the zero line) / to the beak of ring 3 / to the beak of ring 4 (the disc that carries the beak aims the beak at the copy of the sign in the row) / against the same sign of the row;
- roles of the signs of a block: all turn and the thread ends at the ray of the last / of the first; the last sign aims the thread at its copy in the row and the others turn; the first aims and the others turn; the first names the rings and is set against the copy of the last in the row, and vice versa;
- occurrence of a sign: the first from the zero line / the smallest movement;
- state carried from block to block / each block from the drawn position;
- step by an item: none / ring 1 or 4, along the direction or against (carried state: by one item per block; not carried: by as many items as the number of the block).

**Copy** (1992): one to three pieces from different rings (1, row, 3, 4) in order; a piece of an item under the thread: left of the glyph under the thread, left with it, from it to the right, right after it, the whole item, only that glyph. 195 is read as 172.

| line | exactly of 15 | nulls together | p signs | p wheel | p words of the book | signs | check |
|---|---:|---|---:|---:|---:|---|---|
| planted member without carrying (2 texts) | 13 | 2.9 to 3.4 | 0.05 | 0.05 | 0.05 | 43 against 16.5 | nobody beats it |
| planted member carried with a step (1) | 13 | 1.8 | 0.05 | 0.05 | 0.05 | 56 against 14.5 | nobody beats it |
| planted 8 blocks of 15 (2) | 6 | 2.1 | 0.05 | 0.05 | 0.05 | 20 and 24 against 14 | |
| planted from shuffled signs (1) | 2 | 2.8 | 1.0 | 1.0 | 1.0 | 13 against 12.5 | should fail, failed |
| **manuscript** | **2** | 1.13 ± 0.34 | 0.20 | 0.10 | 0.17 | 18 of 67 against 16.0 (p 0.70) | |

- p 0.05 is the floor of the attainable with 19 draws per null; the manuscript has 29 draws of signs and words of the book and 19 dealt wheels.
- **The check passed entirely, verdict: ne**, at power 1.00. A member that wrote 8 inscriptions of 15 would be visible (the planted one gives 6 exactly against a null of 2.1).
- No member writes 8 inscriptions, so nothing was run on the lines of f66r (a point of the assignment conditional on eight inscriptions).

**Two inscriptions that go** (401 members with two, all in the same way): `saly` and `saiin` are whole items of ring 1; the row stands against ring 1 as drawn and the thread at `saly` lies on `d` of the first quadrant (319.2°), at `saiin` at 307.1° at the zero line. It is the same as already stands in `column_ring_choice`, not a new mechanism.

## 3. Sample on eight blocks (`margin_show.txt`)

**Member named before the run** (discs 1|2|34, the row stands; the first sign of a block aims the thread at its nearest copy in the row, the other signs set under the thread the rings that have them; the whole item of ring 1 under the thread and the sign of ring 4 under the thread are copied):

| block | how the wheel stands | thread | under the thread: ring 1 / row / 3 / 4 | copies | inscription |
|---|---|---|---|---|---|
| `sals` (`s`, `sh`) | r1 −143.6°, r3 and r4 +72.2° (`sh` of the one and the three under the thread) | 273.4° (`s` of the fourth quadrant) | `s[h]` / `s` / `s[h]` / `[o]todal` | `sho` | ne |
| `saly` (`d`, `sh`) | r1 −97.8°, r3 and r4 +118.0° | 319.2° (`d` of the first quadrant) | `s[h]` / `d` / `s[h]` / `[o]todal` | `sho` | ne |
| `salf` (`y`, `f`) | r1 −107.6°, r3 and r4 −86.1° (`f` of the one and the four under the thread) | 290.9° (`y` of the fourth quadrant) | `f` / `y` / `okee[o]d` / `f` | `ff` | ne |
| `rary` (`y`, `o`) | r1 +8.6°, r3 and r4 −65.9° (`o` under the thread) | 290.9° | `o` / `y` / `o` / `d` | `od` | ne |
| `dary` (`f`, 169) | as drawn (169 is had only by the row) | 350.1° (`f` of the first quadrant) | `okee[s]` / `f` / `sh[e]s` / `aii[n]` | `okeesn` | ne |
| `fary` (`f`, `y`, `o`) | r1 −51.0°, r3 and r4 −37.6° | 350.1° | `o` / `f` / `o` / `s` | `os` | ne |
| `qor` (`y`, `d`, `o`) | r1 +38.7°, r3 and r4 −65.9° | 290.9° | `o` / `y` / `o` / `d` | `od` | ne |
| `saiin` (195, `l`) | r1 +43.1°, r3 and r4 −84.9° (`l` under the thread) | 298.6° (172 of the fourth quadrant) | `l` / 172 / `l` / `s` | `ls` | ne |

0 inscriptions exactly, 2 signs in place.

**The best member by exact inscriptions** (discs 12|3|4; the rings that have the sign to the beak of ring 4, the thread on the ray of the first sign; ring 1 is copied from the start of the item to the glyph under the thread):

| block | how the wheel stands | thread | under the thread: ring 1 / row / 3 / 4 | copies | inscription |
|---|---|---|---|---|---|
| `sals` | r3 +169.1°, r4 +63.1° | 10.2° (`s` of the first quadrant) | `l` / `s` / `s[h]` / `v` | `l` | ne |
| `saly` | r3 +118.0°, r4 +12.1° | 319.2° (`d` of the first quadrant) | `sal[y]` / `d` / `s[h]` / `v` | `saly` | **ano** |
| `salf` | r3 −68.1°, r4 +43.0° | 29.6° (`y` of the first quadrant) | `[d]efo` / `y` / `y` / `aii[n]` | `d` | ne |
| `rary` | r3 −47.5°, r4 +2.2° | 29.6° | `[d]efo` / `y` / `[a]ros` / `s` | `d` | ne |
| `dary` | r4 +43.0° | 350.1° (`f`) | `okee[s]` / `f` / `sh[e]s` / `v` | `okees` | ne |
| `fary` | r3 −47.5°, r4 +2.2° | 350.1° | `okee[s]` / `f` / `l[k]eeol` / `aii[n]` | `okees` | ne |
| `qor` | r3 −47.5°, r4 +2.2° | 29.6° | `[d]efo` / `y` / `[a]ros` / `s` | `d` | ne |
| `saiin` | r3 −69.7°, r4 +6.7° | 307.1° | `saii[n]` / `o` / `okee[o]d` / `o` | `saiin` | **ano** |

The best member by signs (18 of 67) writes for 13 blocks of 15 the same `dar` (the start of `daro` of ring 3) and collects signs from `dary`, `rary`, `fary`, `raral`; the signs of the block do not matter.

## 4. Where it breaks

1. **A sign sets a mark under the thread, the inscription wants a piece of an inscription.** The ring that "has" the sign has it as a one-sign item; if I set it under the thread, I copy `o`, `d`, `sh`, `f`. The inscriptions need `sal`, `qo`, `dar`, `ar`. The same break as for the lines in `column_ring_choice`.
2. **Six inscriptions of fifteen go only from three pieces, two do not go at all.** `ary`, `yk`, `rar` are not on the wheel; `rary` is `r` + `ar` + `y` from three places. One ray does not give them, whatever is turned.
3. **Where the thread aims the first sign, blocks with the same first sign get the same thread**, but they have different inscriptions: `rary`, `qor`, `salf` (first sign `y`), `dary`, `fary`, `ykaly` (`f`), `saly`, `qotesy` (`d`). The second and third sign would have to carry the whole difference, and for no member of the family do they carry it.
4. **What goes, goes without turning:** `saly` and `saiin` lie under the sign of their block in the drawn position of the row against ring 1.

## 5. From the break: the inscription as the name of a setting of the row against ring 1 (`margin_name_run.txt`, after looking)

A variant of the wheel agent (25 Nov, not his words): the inscription is not an output, but the name of a setting: **an anchor on ring 1 (an item or its start) + the sign of the row that is set under its cut.**

Computed from angles (the quadrants of the row are not equally long). Anchor = an item of ring 1 of two or more glyphs, or two to three neighbouring marks read together (`d o l`). "Under the cut" = the centre of a copy of the sign in the row (the row as drawn) within 2.65° (half a place of the row) of the end of the last glyph of the start; for a whole anchor anywhere under it.

| inscription | signs | anchor on ring 1 | added sign | sign of the block under the cut |
|---|---|---|---|---|
| `sals` | `s sh` | `saly`: `sal` | `s` (sign of the block) | – |
| `saly` | `d sh` | `saly` whole | – | `d` |
| `salf` | `y f` | `saly`: `sal` | `f` (sign of the block) | – |
| `qor` | `y d o` | `qokar`: `qo` | `r` | `d` |
| `qokal` | `r t` | `qokar`: `qoka` | `l` | `r` |
| `dary` | `f` 169 | `daram`: `dar` | `y` | – |
| `doly` | `x t o` | marks `d o l` | `y` | – |
| `saiin` | 195 `l` | `saiin` whole | – | 172 |

Without an anchor: `rary`, `fary`, `raral` (`ar` is not the start of an inscription), `ykeol`, `ykaly`, `qotesy`, `qolsa`.

| number of 15 | manuscript | signs shuffled (2000×) | dealt wheel (200×) | words of the book (2000×) |
|---|---:|---|---|---|
| shape (anchor or its start + one sign) | 8 | 8 (does not change) | 7.0 (anchors stay, only `d o l` vanishes) | 4.4 ± 1.5; p 0.018 |
| and the added sign is a sign of the block | 4 | 3.0 ± 0.9; p 0.28 | does not change | 1.8 ± 1.2; p 0.083 |
| sign of the block under the cut of the anchor | 4 | 1.9 ± 1.1; p 0.068 | 1.2 ± 0.9; p 0.025 | 0.8 ± 0.8; p 0.004 |
| the added sign itself under the cut | 2 | 0.5 ± 0.6; p 0.040 | 0.7 ± 0.7; p 0.114 | 0.3 ± 0.5; p 0.035 |

**Weak, only a hint.**
- The anchors, the shape and the tolerance were chosen after looking at those fifteen inscriptions; four numbers side by side; there is no planted check.
- The tolerance of 2.65° is more than one glyph of ring 1, so "under the cut" is loose: for `qor` the thread through `d` of the fourth quadrant lies inside `qokar` after `qo`, for `qokal` the thread through `r` at the end of `qoka`.
- What fits firmly: `saly` and `saiin` (known from I400 and `column_ring_choice`). New are only `qor` and `qokal`, both above the single item `qokar` and its neighbouring signs of the row `d` and `r`.
- The added sign as a sign of the block (`sals`, `salf`) is not above the null (p 0.28); that is I77 in other words.

**Turn of the row against ring 1 and compositions.** Confirmed with a reservation: for compositions that take no piece from the row, the turn of the row does not change which words can be composed; that is determined only by the mutual position of rings 1, 3 and 4 and the row only says which sign each ray belongs to. There are 4,932 of 11,422 such compositions in the table and all thirteen inscriptions that go at all have them. The remaining 6,490 compositions take a one-sign piece from the row and for them the turn of the row decides whether that sign is on the ray.

**New hypothesis from the break** (ours, untried): the inscription and the signs of the block are not the input and output of the same step. The inscription names WHERE on ring 1 one stands (the anchor and the cut), the signs say what is in the row under that cut, that is how the row is turned against ring 1. It can be tried without new statistics over fifteen words: for each block set the row with the sign of the block under the cut of its anchor and ask whether the lines of the block read from the row in that turn differently than in the drawn one (the input according to his sentence of 25 Nov: sign to the sign of the row). Seven blocks without an anchor will not answer that.

## Limits

- The family is reduced because of time (one process, 18 minutes): the copy from three pieces takes four kinds of piece of six (left without the glyph under the thread, from it to the right, the whole item, the glyph); the step by an item only on rings 1 and 4, not on 3; the window "ray ± one place of the row" is only in the table, not in the family.
- The step by an item goes by the order of blocks on the page, not by the rows of inscriptions (`sals`, `saly`, `salf` do not neighbour on the page).
- The glyph under the thread: if the thread falls into a gap, the nearest glyph is taken. A copy never takes more than one item from a ring and nothing from the centre of the wheel.
- The measure of signs counts only a sign at the right place from the start of the inscription; an omitted sign in the middle shifts the rest.
- The nulls have 19 to 29 draws (p at least 0.05 and 0.033); for the manuscript that is enough, it lies inside the nulls.
- Words of the book for the null: only words of lines of f66r written by single glyphs of the wheel (without benches `ch`, `sh`), the same lengths.
- 195 only as 172; `air` has no ring and sets nothing.
- An inscription with one reading in the alphabet of the wheel; `r` and `s` separately, a reading with a swapped hook was not run.
- Section 5 is after looking and without a planted check.
- The code is in workbench without tests of its own; the state of the wheel from signs (`margin_common.states`) and a piece of an item under the thread would belong in `box.wheel`.

## Commands

From `data/`, W = `../workbench/b0/2026-11-25_okraj`, P = `../scripts:../workbench/b0/2026-11-24_sloupec:../workbench/b0/2026-11-24_sloupec_volba:$W`:

```
PYTHONPATH=$P ~/voynich_venv/bin/python3 $W/margin_table.py > results/2026-11-25_margin_examples/table_run.txt
PYTHONPATH=$P ~/voynich_venv/bin/python3 $W/margin_test.py --plants 2 --null-draws 19 --dealt 19 --manuscript-draws 29 > results/2026-11-25_margin_examples/margin_test_run.txt
PYTHONPATH=$P ~/voynich_venv/bin/python3 $W/margin_test.py --show > results/2026-11-25_margin_examples/margin_show.txt
PYTHONPATH=$P ~/voynich_venv/bin/python3 $W/margin_name.py > results/2026-11-25_margin_examples/margin_name_run.txt
```

Times on one x86_64 core: test 18 min, the others under 2 min.
