# 2026-11-25 thread_beak_flow

```toml
name = "thread_beak_flow"
date = 2026-11-25
what = "The whole procedure with wheel f57v as a cipher, writer and reader, without the thread and without angles: four redrawn circles, reading always sign against sign, a piece of an item given by a number of signs. Three flows with alignment of the circles (A: the station holds, the mark of the disc goes to the sign of the letter; B1: the letter is the station, the disc steps; B2: two discs) and two flows without alignment that follow from the break (C, D: circle as a band of signs, letter as a number of signs from the mark)"
question = "Does the reader with the same setting return the Latin unambiguously, does the enciphered Latin look like f66r, does the procedure survive a wheel redrawn with an error of up to half a place of the row, and does the flow write the lines of f66r from one setting per line better on the drawn wheel than on a wheel dealt as `matched`?"
measure = "back = share of the letters of the held Latin (text of the plant, 17 classes) whose word at the same setting is written by no other letter (from the table and frequencies, verified by reading the text); features of the enciphered Latin in the shape of f66r next to f66r; moved = share of words that differ on the redrawn wheel; f66r = sum over lines of the most words that one state writes (state chosen per line, block, page; letter free at 68 places), best member of the family"
null = "wheel dealt as `matched` within the ring (`box.wheel.dealt_items`), 20 draws, with the same code including the selection of the best member; next to it the words of the page dealt between lines (20 draws) on the drawn wheel"
control = "`box.control`, registration before measuring (sha256 of the rule in the output `f66r_run.txt`). Planted texts in the shape of f66r, share 0.3 of the words of a line written by one member from a state drawn per line, the rest words of f66r dealt across the page; two planted members (A, B1 with a step) and a foreign plant written on a dealt wheel. FAILED: the planted member above the dealt wheels in 9 of 12 texts (A only in 3 of 6, B1 in 6 of 6), the foreign plant passed in 1 of 3 (may at most 0.2). The probe of flows C and D (`count_run.txt`) is without registration and without a planted text."
script = "workbench/b0/2026-11-25_flow/flow_common.py (wheel as a value, reading sign against sign, cut by count, flow tables, writer, reader), flow_show.py (unambiguity, samples, features, redrawing), flow_f66r.py (f66r with the check), flow_count.py (probe of flows C and D), flow_redrawn.py (bound redrawing), test_flow_common.py"
commit = "see git log"
verdict = "Flow A, B1 and B2 (alignment of circles on a sign and reading the item above / below the sign): brittle under independent shifts of items (with an error up to half a place of the row 0.63 to 0.96 words change, with a tenth of a place 0.18 to 0.42). Tied redrawing (`redrawn_run.txt`): a turn of the whole circle the alignment by a mark absorbs (0.00 to 0.04), but with the count on the row on rigid circles with a jitter of the item by half a glyph 0.38 to 0.61 words change (a scale written in advance: fails above 0.30) and with the whole item 0.23 to 0.26 (brittle). The trial of f66r against a dealt wheel: undecided (check failed). Flow C and D (counting signs along a band): a probe without registration and planted text, not judged; redrawing does not concern them by construction, they write 0.18 to 0.30 words of f66r the same as a dealt wheel."
result = "back, best state and quadrant of the table: A without a step median 0.643, above 0.95 is 306 of 24,080; A with a step at most 0.658; B1 without a step 1.000, with a step at most 0.889; B2 at most 0.882 and 0.485. Ending by count on the row 0.88 (median), whole item or fixed count 0.55 to 0.56. f66r, one state per line / block / page: 60 / 50 / 36 words of 289, dealt wheel 55.2 ± 1.9 (p 0.048 / 0.14 / 0.33), words dealt between lines 60.8 (p 0.76); flow A from the example 29 of 289. Probe: C 51 / 39 / 19 (dealt 51.1 / 38.6 / 18.9), D 81 / 69 / 38 (79.2 / 64.7 / 40.9), D with a beginning from ring 1 or 3 87 / 75 / 41 (89.8 / 74.5 / 44.8)."
facts = ["I402"]
files = ["show_run.txt", "f66r_run.txt", "count_run.txt", "redrawn_run.txt"]
data_in_git = true
filled = "builder (worktree flow_1125), 25 Nov 2026"
```

**Question.** RemoteFox, 25 Nov 2026 (chat of the wheel agent): "every theory that is supposed to decipher something must have a full flow. you have to a) understand how you get the cleartext into it. practically. b) understand what you do with it somewhere in between. maybe nothing, maybe you rotate the circles after every letter, maybe after every word, maybe you copy what is under the same sign opposite, or in the next/previous quarter. c) you have to understand what to copy and how d) it must be unambiguously reversible. when you have a ciphertext, you have to clearly understand how to invert it. how to decompose the word and what to copy as cleartext. d) it must explain the words in the book, because they are not random text like klllmtpf, but qokeedy qokedy. e) 66 is most likely a tutorial for it, or a demonstration with the setting too, or i dont know."

Earlier the same day: "cleartext enters the wheel by you setting some sign (beak, maybe, of circle 3) to the sign corresponding to the sign from the cleartext on circle 2. you gradually alternate the quadrants, or maybe for different pages you need different quadrants. … maybe some circle turns every letter, maybe every word. maybe you have some specific output words, so from qokar you copy qo or qok sometimes more times, because you don't jump randomly along circle 1." He stressed that he is not saying it works like this, only that he can imagine it so.

And on the thread, the same day: "you almost certainly don't use the thread, because as i said, for you to physically build the wheel, you have to redraw it. nobody can do it exactly to the degree. you have to redraw it onto 4 pages for 4 circles, which you gradually cut out and lay on top of each other. then you pin them together in the middle". 24 Nov: "so most likely they don't cut by thread, but by counting letters".

Everything below (five flows, kinds of count, stations, marks, alphabets) is the agents' reading, axes of the family, not his choice.

## What was built

The wheel is a value: the items of rings 1, 3, 4 with arcs and 68 signs of the row. Nothing is read in degrees. The **station** is the sign of the row above which (ring 1) and below which (ring 3 or 4) an item is read; the **mark** is a one-sign sign of ring 3 or 4 (beak `v` or another mark) set on a sign of the row. A piece of an item is always a **number of signs**:

- the whole item;
- `firstrow`: as many signs from the beginning as there are signs of the row standing under the item up to and including the station;
- `lastrow`: as many from the end as stand from the station onward;
- `droprow`: the item without its first `firstrow` signs;
- a fixed count (`first1` to `first3`, `last1` to `last4`) as a setting of the section.

One letter writes one word = beginning + ending. A gap under the ending gives the whole beginning item.

| flow | a) how the letter enters | b) what happens between | c) what is copied | d) how the reader reads |
|---|---|---|---|---|
| A | the mark of the disc goes to the sign of the letter in the row | the station holds for the whole section; with a step the mark goes one sign on after each word | ring 1 above the station + ring 3 or 4 below it | knows the station; finds the ending on the disc, sets it under the station, the mark shows the sign |
| B1 | the letter is the station | the mark of the disc stands on a sign of the row (state) and steps by word | ring 1 above the sign of the letter + the disc below it | knows the state and the order of the word; looks for the sign above and below which it fits |
| B2 | the beak of ring 3 goes to the sign of the letter | the beak of ring 4 stands on the state and steps | ring 3 and ring 4 at a fixed station | like A, the ending confirms the state |
| C | the sign of the letter is the n-th in the row; n signs are counted off from the mark of ring 3 or 4 | the mark and the beginning hold for the section | beginning given by the setting + item from the counted-off sign to the end | finds the ending as the end of an item, counts the signs back to the mark |
| D | two letters per word, each by a count on its own circle | the marks hold for the section | item of ring 1 up to the counted-off sign + item of ring 3 or 4 from the counted-off sign | splits the word into the beginning of an item and the ending of an item, counts both |

Family A and B1: both rings of endings × 43 one-sign marks × 5 beginnings × 7 endings × the mark of ring 1 as an item or a gap = 12,040 tables per flow, B2 408; the state each of the 68 signs; step 0, +1, −1; the quadrant fixed, alternated by word, or drawn by the writer; alphabet of 17 classes of Latin on the row in order, mirrored, and with two random keys.

## Example `f66r.54`

`qokeeody qokeody qokeody qokar` is written by flow A in 13 settings, and in all of them the **station stands on `r` of the fourth quadrant**. Above it on ring 1 is `qokar`; under `qokar`, from the beginning to the station, are the signs of the row `l d r`, so three: `qok`. Below the station on the turned ring 4 is `oteeody`; from the station to the end of the item below it stand five signs of the row (`eeody`), or four (`eody`).

- **One sign is decided by the letter on the neighbouring sign of the row.** In all 13 settings the letters for `qokeeody` and for `qokeody` lie on two neighbouring places (for example mark `aiin` of ring 4: `r` and `d` of the first quadrant; mark `x` of ring 3: `e` and `y` of the second quadrant).
- **`qokar` is a gap under the ending**: it is written by 19 to 32 places of 68.
- **None of the bare `v` writes it.** Marks that do: ring 3 `d`, `y`, `x`, 172; ring 4 `aiin`, `r`, 171', `ar`, `o`, `y`.
- The reader recognizes the count by `eeody` being the last five signs of `oteeody`: he turns the disc until five signs of the row stand under the station and beyond, and the mark shows him the sign.

Enciphered Latin with this setting (mark `aiin`, quadrant 1, back 0.896) next to f66r:

```
f66r                                                    flow A, setting f66r.54
pdaiin oteedy opchedy chap chefchy shddy ypches …       qokdar qokdal qokar qokar qokeodar qokody qokdy qoksheky qokar
sair shekey qokeedar okal okedy qokeedy qokal okedy …   qokdar qokeeody qokdal qoksheky qoksheky qokteodar qokal qokdar qokeeody
ykshedy chady cthdy qokees cheeo okchody chekeey …      qokar qokody qokteodar qokar qokody qokotodal qokteodar qokeodar qoks
shdy qotedy chdy chedy qotedal chcpheor ykady dar …     qokdal qokdar qoksheky qokdy qokody qokal qokal qokody qokdy qoks
qokeeody qokeody qokeody qokar sheky qokeeody okedy …   qokdal qokody qokdy qokeky qokdy qokteodar qoksheky qokar
ykeeody choekeey okeody chekeody qokeey dyky …          qokdar qokteodar qokeodar qokeody qokdar qokal qokotodal qokar
```

Flow A with one station per section writes the whole line with one beginning. That is what a line looks like on f66r.

## 1. Unambiguity back (`show_run.txt`, section 1)

Best state and quadrant of each table:

| flow | step | median | max | tables above 0.95 |
|---|---|---|---|---|
| A | 0 | 0.643 | 1.000 | 306 of 24,080 |
| A | ±1 | 0.320 | 0.658 | 0 |
| B1 | 0 | 1.000 | 1.000 | 23,919 of 24,080 |
| B1 | ±1 | 0.711 | 0.889 | 0 |
| B2 | 0 | 0.409 | 0.882 | 0 of 1,632 |
| B2 | ±1 | 0.257 | 0.485 | 0 |

**Where it fails.**
- **The whole item or a fixed count is not enough.** Flow A with the ending as a whole item or `last1` to `last4`: median 0.55 to 0.56, at most 0.81. Under an item of ring 4 stand three to four signs of the row, so three to four letters write the same. The count on the row (`lastrow`) tells them apart: median 0.88, at most 1.00.
- **A gap under the ending**: all letters whose turn puts a gap under the station write the whole beginning (in the example `qokar` is written by two letters of 17).
- **One-sign marks of ring 4**: `l` is on it five times, `s` four times, `y` and `d` three times. In probe C (17 endings in a row from the mark) several letters write the same most often at `l` (30 of 54 marks), `y` (29), `s` (26), `d` (15); on ring 3 `y`, `aiin`, `s`, `al`, `ey`, `d`.
- **A step** lowers unambiguity: with a step the station or state passes through the whole circle including gaps and marks.

**What brings it back, at the least.** A quadrant the reader knows (fixed or alternated), and 17 letters laid on a section without one-sign marks. On ring 4 the best section is from `d` in `teodar` to `d` in `oteeody`, 17 different endings in a row (`dar ar otodal todal odal dal al sheky eky ky y oteeody teeody eeody eody ody dy`), back 1.000. On ring 3 from the beginning of `deeodal`.

## 2. Does the output look like the book (`show_run.txt`, section 2; `count_run.txt`)

Ten lines of each setting are in the outputs. Features on the shape of the whole page (289 words):

| text | distinct words | book words | same neighbour | neighbour by one sign | `-y` | `-dy` | `-edy` | `-eody` | `-aiin` | length |
|---|---|---|---|---|---|---|---|---|---|---|
| f66r | 224 | 1.000 | 0.012 | 0.023 | 0.540 | 0.301 | 0.145 | 0.073 | 0.062 | 5.39 |
| A, setting `f66r.54` | 16 | 0.394 | 0.035 | 0.097 | 0.384 | 0.228 | 0.000 | 0.048 | 0.000 | 6.46 |
| A, most back × book words | 17 | 0.488 | 0.023 | 0.109 | 0.502 | 0.273 | 0.000 | 0.042 | 0.000 | 3.71 |
| A with a step | 41 | 0.809 | 0.006 | 0.064 | 0.123 | 0.000 | 0.000 | 0.000 | 0.140 | 2.94 |
| B1 with a step | 166 | 0.465 | 0.000 | 0.004 | 0.162 | 0.004 | 0.000 | 0.000 | 0.114 | 4.58 |
| B2 with a step | 95 | 0.660 | 0.017 | 0.114 | 0.168 | 0.067 | 0.000 | 0.050 | 0.097 | 3.77 |
| D, key in order | 121 | 0.388 | 0.004 | 0.019 | 0.637 | 0.415 | 0.000 | 0.253 | 0.000 | 5.54 |
| D, random key | 123 | 0.363 | 0.004 | 0.031 | 0.398 | 0.311 | 0.010 | 0.114 | 0.066 | 5.01 |

- **Almost no flow writes `-edy`** (at most 0.010 against 0.145 on f66r). The wheel has no item in `-edy`; it arises only as a beginning ending in `e` + `dy`.
- **Flow A writes 16 to 17 different words** per page against 224. Its babble (neighbour by one sign) is four times stronger than f66r, because all the words share a beginning.
- **B1 and D come close in the number of distinct words and in length**, but only 0.36 to 0.47 of their output are book words and they have no babble.
- `q` only before `o` holds everywhere `q` arises from `qokar`; not with D with a random key (8 of 75), because the count cuts off `q` alone.

## 3. Redrawn wheel (`show_run.txt`, section 3)

Every item of rings 1, 3, 4 and every sign of the row shifted independently by a random piece up to ± a share of a place of the row, 20 draws. The share of words of the sample that differ on the redrawn wheel:

| setting | ±0.10 place | ±0.25 | ±0.50 | ±0.50, row as is |
|---|---|---|---|---|
| A, `f66r.54` | 0.420 | 0.749 | 0.960 | 0.973 |
| A, most back × book words | 0.283 | 0.398 | 0.693 | 0.567 |
| A with a step | 0.204 | 0.500 | 0.821 | 0.648 |
| B1 with a step | 0.186 | 0.439 | 0.702 | 0.611 |
| B2 with a step | 0.178 | 0.389 | 0.630 | 0.511 |

At ±0.5 place, a different item or gap is got by 0.39 signs of the row already for ring 1 alone above the row and by 0.39 cells for ring 4 below the row. So it is not about the count, but about the very "which item stands above the sign": items are two to four signs of the row wide and an error of two circles against each other is up to one place. Flows A, B1 and B2 are fragile under independent shifts, and with them every procedure that reads an item of one circle by a sign of another circle. The example `f66r.54` is the most fragile of them (0.42 already at a tenth of a place). Independent shifts are stricter than a traced circle; what a bound error does is in section 3b.

Flows C and D take from the drawn wheel only the order of the items and their signs, redrawing changes nothing for them.

## 3b. Bound redrawing (`redrawn_run.txt`)

Whoever traces the wheel errs rather by a whole circle. Two shapes of error, 20 draws, share of words of the sample that differ.

**Rigid circles with jitter of items.** A disc whose mark is set on a sign has no turn of its own (the alignment takes it). Ring 1 against the row once in register (whoever traces sign under sign, the register holds; I293), once with one shift up to half a place. Each item jitters against its own circle by a fraction of a glyph (median glyph: ring 1 1.60°, ring 3 2.40°, ring 4 3.60°; place of the row 5.29°). The sizes and the yardstick were written in the script before the run: alignment on a sign **survives** if at half a glyph in register at most 0.10 words change, **fails** above 0.30, in between it is **fragile**.

| setting | ⅓ glyph, register | ⅓, shift | ½, register | ½, shift | 1, register | 1, shift |
|---|---|---|---|---|---|---|
| A, `f66r.54` (count on the row) | 0.452 | 0.854 | **0.607** | 0.875 | 0.877 | 0.903 |
| A, most back × book words (count on the row) | 0.291 | 0.403 | **0.382** | 0.448 | 0.480 | 0.565 |
| A, the same with whole items | 0.200 | 0.167 | **0.228** | 0.181 | 0.251 | 0.203 |
| B1 with a step (count on the row) | 0.223 | 0.424 | **0.320** | 0.482 | 0.585 | 0.640 |
| B1 with a step, whole items | 0.183 | 0.395 | **0.262** | 0.438 | 0.489 | 0.559 |

**Turn, eccentricity, stretch** (each sheet separately: turn up to half a place, pin off-centre up to 2 % of the radius, ellipse up to 2 %; the sheets are then laid on each other on the zero line as drawn):

| setting | turn | eccentricity | stretch | all three | all three, half |
|---|---|---|---|---|---|
| A, `f66r.54` | 0.000 | 0.581 | 0.576 | 0.783 | 0.473 |
| A, most back × book words | 0.037 | 0.387 | 0.299 | 0.374 | 0.284 |
| A, the same with whole items | 0.037 | 0.172 | 0.169 | 0.203 | 0.172 |
| B1 with a step | 0.002 | 0.363 | 0.188 | 0.404 | 0.213 |
| B1 with a step, whole items | 0.000 | 0.295 | 0.160 | 0.334 | 0.175 |
| C, D | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |

Share of places that get a different piece, by the distance of the read place from the aligned mark along the circumference (all three errors):

| what is read | 0 to 15° | 15 to 30° | 30 to 45° | 45 to 90° | 90 to 135° | 135 to 180° |
|---|---|---|---|---|---|---|
| ring 4 below the row, `v` on the sign, whole item | 0.021 | 0.065 | 0.069 | 0.142 | 0.160 | 0.258 |
| ring 4, count on the row | 0.021 | 0.065 | 0.084 | 0.177 | 0.230 | 0.268 |
| ring 3, whole item | 0.011 | 0.051 | 0.072 | 0.143 | 0.147 | 0.171 |
| ring 1 above the row, laid on the zero line, whole item | 0.000 | 0.070 | 0.100 | 0.235 | 0.186 | 0.232 |

**What follows from it.**
- **The error of a whole circle is absorbed by alignment on a mark** (0.00 to 0.04). So the independent shifts of section 3 exaggerated.
- **The count of signs of the row under an item fails even on rigid circles**: 0.32 to 0.61 at half a glyph in register, above the yardstick 0.30. The count changes whenever the edge of an item passes over the centre of a sign of the row, and the mark itself is an item, so its jitter shifts the whole disc (half a glyph of ring 4 is a third of a place of the row). Flow A with a count on the row (back 0.88) therefore does not stay in play as it is.
- **A whole item above / below a sign is fragile, not dead**: 0.23 to 0.26 at half a glyph, 0.17 to 0.20 at eccentricity and stretch. But with a whole item flow A returns only 0.55 of the letters (section 1).
- **Near the mark the reading holds.** Within 15° of the aligned mark (about three places of the row) 0 to 2 % of places change at eccentricity and stretch, between 15 and 45° 5 to 10 %, beyond 45° 14 to 29 %. A constraint for every further flow: read at most three places of the row from the mark that has just been set on a sign. The example `f66r.54` reads `oteeody` five to seven places from the mark.
- The second break of flow A does not depend on redrawing: one beginning per section writes 16 to 17 different words per page against 224.

## 4. f66r (`f66r_run.txt`, `count_run.txt`)

**The check failed, the numbers are a description.** The planted flow A stands above the dealt wheels only in 3 of 6 texts (excess 2.9 to 7.7 words against sd 1.9 to 2.9), the foreign plant passed in 1 of 3; with 20 draws the smallest possible p is 0.048.

| | line | block | page |
|---|---|---|---|
| A, B1, B2, best member | 60 of 289 | 50 | 36 |
| dealt wheel | 55.2 ± 1.9 (p 0.048) | p 0.14 | p 0.33 |
| words dealt between lines | 60.8 (p 0.76) | | |
| flow A from the example (mark `x` of ring 3) | 29 | | |
| probe C | 51 (dealt 51.1 ± 1.1) | 39 (38.6) | 19 (18.9) |
| probe D | 81 (79.2 ± 3.4) | 69 (64.7) | 38 (40.9) |
| probe D, beginning from ring 1 or 3 | 87 (89.8 ± 4.8) | 75 (74.5) | 41 (44.8) |

- **The flow "one letter = one word from two pieces" writes a fifth of the words of f66r**, with two letters per word not quite a third, and that even with the letter free and the state chosen for every line.
- **The state does not belong to the line**: with words dealt between lines the same comes out (60.8 against 60).
- **Flow A from the example**: line 5 (`f66r.54`) 5 of 8 on `r` of the fourth quadrant (`sheky`, `okedy`, `kodary` not), line 6 1 of 8, line 7 0 of 3, line 8 `qokeody` and line 28 `qokal qoky` again on `r` of the fourth quadrant; 10 lines write not a single word.
- **What is not written**: almost all words in `ch-` (not on ring 1, on ring 3 only `chedaiin`, `chety`), most words in `-edy` (only `okedy`, `shedy` are written, with a beginning from ring 3 also `chedy` and `kedy`), bench gallows and words that want three pieces (for example `qokeedy`, `qokeedar`, `ykeeody`, `chekeody`).

**Column sign and margin word (description only, not tested).**
- Line `.54` has `y` in the column, the block word is `qor`. The station is `r` of the fourth quadrant, the third sign of the row under `qokar`. `qor` are the first two signs of `qokar` and the sign of the station.
- The column sign agrees with the sign of one of the best states of the line in 5 of 32 lines (best member), 9 of 32 (best member by blocks), 5 of 32 (flow A from the example). A line usually has several equally good states, so this does not look like a link.
- In probe D the same mark of ring 4 returns on lines 2, 5, 9, 18 and 28, `teodar` from `d`: the section with 17 different endings from section 1.

## Four breaks

1. **Short endings are not unambiguous: confirmed.** A whole item or fixed count 0.55 (median), the one-sign `l`, `y`, `s`, `d` of ring 4 write the same from several letters. The count on the row restores it, and so does a section without marks; but the count on the row does not survive redrawing.
2. **`eeody` against `eody` as half a step: refuted for counting.** A step of one sign of the row is about two glyphs of ring 4 only under the thread. When the signs of the row under an item are counted, the neighbouring sign of the row changes the count by exactly one; for ring 3 and for flow B this is not needed.
3. **Flow A needs almost the same letter three times: confirmed.** `qokeeody qokeody qokeody` are letters on the signs i+1, i, i (or i−1, i, i) and `qokar` is one of the 19 to 32 places with a gap. A step (B) does not soften it: with a step by word the same letter three times would give the counts 5, 4, 3 (`eeody eody ody`), not 5, 4, 4.
4. **The column sign of `.54` is `y`, the thread wanted `d` of the fourth quadrant: without the thread the station comes out on `r` of the fourth quadrant**, so neither `y` nor `d`.

## A new whole flow from the breaks (our hypothesis, not his words; built and refuted in `../2026-11-25_three_piece_flow/README.md`)

The breaks say three things: alignment of circles with a count on the row does not survive redrawing, one beginning per section writes a line of one word, and a word of two pieces (beginning of an item + ending of an item) covers at most a third of f66r on any wheel. Flows C and D were the first answer to the first two and break on the third. Another flow that follows from this and has not been built:

- **a) entry.** The letter is a sign of the row and its order in the quadrant is a number 1 to 17. The row is a counter, nothing is aligned by it.
- **b) between.** On each circle the writer holds a finger on the mark; counting goes by signs of the circle from the finger. The finger of ring 4 stands on `d` in `teodar` (17 different endings up to `dy`). The finger of the ring of beginnings stays after a written word where the word ended, so the next word begins nearby ("you do not jump randomly along circle 1").
- **c) what to copy.** A word is three pieces, not two: the beginning of an item up to the counted-off sign (ring 1 or 3; which one is said by the column sign), **the middle sign from the row itself** (`e`, `k`, `t`, `d`: the sign on which counting on the row ended) and the ending of an item of ring 4 from the counted-off sign. `-edy` is then `e` from the row + `dy`, `qokeedy` is `qok` + `e` + `edy`, not a missing item.
- **d) back.** The reader cuts off the ending as the longest ending of an item of ring 4 in the section of 17, the beginning as the beginning of an item, and what remains in the middle is a sign of the row. Three numbers per word, unambiguous when the sections have no marks.
- **e) f66r.** `f66r.54` is an example of counting at one place: the same beginning (`qok`, three signs), an ending one sign shorter, then `qokar` whole. It is read as an example of a step of the count, not as text; the margin word `qor` says the item and the sign where one stands.

What would refute it: the middle piece of the words of f66r is not one sign of the row more often than on a dealt wheel, or the section `dar` to `dy` does not cover the line endings better than another section of the same length.

## Limits

- The f66r test is undecided (the check failed); I did not repeat it with another measure.
- In the family for f66r there are only five named marks (`v` of rings 4 and 3, `vo`, `x` of rings 4 and 3), not all 43. The letter is free at 68 places; a fixed quadrant would give fewer.
- A step only by one sign of the row per word. A step by an item, by a glyph and a step by letter inside a word are not built. The row turned against ring 1 only as a second station, not as a disc.
- The mark of ring 1 under the station as an item or a gap: no effect on unambiguity (median 0.643 in both).
- The redrawing in section 3 shifts items independently; bound errors are in section 3b. In the rigid shape the row stands as a frame and does not jitter.
- Probe C and D: without registration, without a planted text, without a battery; the unambiguity of D weights pairs by the product of letter frequencies.
- Bench gallows the wheel does not have (18 words of f66r according to I377). His reading, `ch` and `sh` signs of the wheel.
- Cost: about 0.2 core-hours.
