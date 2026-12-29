# 2026-11-16 seam thread

```toml
name = "seam_thread"
date = 2026-11-16
what = "One thread for the seam and for the start of a word: the thread stands on the boundary of two neighbouring items of ring 4 (`X|Y`), the previous word ends in X and the next word begins with two or three signs that ring 3 has from the same thread onward. For each turn of ring 3 against ring 4 (by 1°) it is counted how many seams of the text it writes this way."
question = "At which mutual turn of rings 3 and 4 does one thread give a seam on ring 4 and the start of the next word on ring 3?"
measure = "For each turn: the number of kinds of seam (the last sign of a word + the first two or three signs of the next) that the rule writes, and the number of places in the text with those kinds. The peak over turns and its sharpness (peak − mean over turns)."
null = "The items of the rings, each with a gap before it, in a new order (200 or 1,000 dealings, the same code); separately both dealt, only ring 4 dealt, only ring 3 dealt."
control = "What the drawing offers without text and what the frequencies of word endings and starts alone give (`offer_run.txt`): the decisive check, the measure did not pass it. Further the same measure for ring 4 with ring 1 (`turns_ring1_run.txt`), the mirror rule (`mirror_run.txt`) and the position searched without text (`index_run.txt`). Tests `tests/analysis/test_seam_thread.py`, `tests/box/wheel/test_blocks.py`."
script = "scripts/analysis/kolo/seam_thread.py turns | kinds | nulls | lines | index | offer"
commit = "see git log"
verdict = "no: the text does not support this position. The peak of the kinds of seam at one turn (angle on ring 3 = angle on ring 4 + 66.15°) is a property of the drawing: at it the most boundaries of ring 4 lie above the same sign of ring 3. The text from what the drawing offers writes exactly as much as the frequencies of word endings and starts alone give."
result = "All text (34,214 words), two signs: the drawing at the local turn 59 offers 12 kinds of seam (the most of all turns, mean 3.7; at least 12 is had by 16 of 500 dealings), the text writes 10 of them in 2,808 places; from the frequencies alone of the last sign of a word and the first two signs of the next comes out 2,790 (ratio 1.006; over all turns 1.009). The measure itself: 10 kinds at 59 (mean over turns 2.8), the dealt rings peak 7.0 (4 to 10), at least that high in 6 of 1,000."
facts = ["I329"]
files = ["offer_run.txt", "turns_run.txt", "turns_ring1_run.txt", "kinds_run.txt", "nulls_run.txt", "mirror_run.txt", "lines_59_run.txt", "index_run.txt"]
data_in_git = true
filled = "by hand (the wheel agent, 16 Nov 2026)"
```

## Why

The boundary of neighbouring items of ring 4 is a pair of signs that the text writes as the seam of two words ([I328](../2026-11-16_ring_windows/README.md)). That says what a seam is, but not where the wheel stands. If the thread that on ring 4 points at a seam points at the same time on another ring at the start of the next word, then the text shows how those two rings are turned against each other: at the right turn one thread writes both the seam and the start of a word, at another turn not.

## What came out

The rule: the thread stands on the boundary of two neighbouring items of ring 4, `X|Y` (X the last sign of an item, Y the first sign of the next). The previous word of the text ends in X. The next word begins with N signs (2 or 3) that ring 3 has from the same thread onward; the first of them is Y and the run along the ring does not care about the end of an item. A kind of seam is the pair X + the start of the word (`y|da`: a word in `-y`, the next in `da-`).

Text: four pages in RemoteFox's reading (f66r, f58r, f49v, f85r1) and the rest of the manuscript in the ZL transcription by languages A and B. A bench gallows is read as a bare gallows; a word is its first reading in signs of the wheel.

**Which number is which angle.** The script measures each ring from its own origin, the end of the last item: ring 4 from 288.40°, ring 3 from 295.55°. The "local turn" 59 is therefore the difference of those two local angles. On the wheel as drawn it means: **a thread at the angle a of ring 4 stands on ring 3 at the angle a + 66.15°** (59 + 295.55 − 288.40). The printouts give both (`local turn 59 (shift 66.15)`); below "at 59" is always the local turn.

**The check it did not pass** (`offer_run.txt`, all text, two signs, 500 dealings). Two questions: how many kinds of seam the drawing alone offers at each turn, without text (boundaries `X|Y` of ring 4 over a run of two signs of ring 3 that begins with Y), and how many places the text would write if the end of a word and the start of the next met only by their frequencies (words ending in X times words starting with that run, divided by the number of words).

- The drawing at the local turn 59 offers 12 kinds of seam, the most of all turns (mean 3.7). Dealt rings have a peak of the offer 9.32 (7 to 13); at least 12 is had by 16 of 500. The peak at 59 therefore stands on the wheel already without text, and even there it is not strong: it was searched over 360 turns and two pairs of rings.
- Of those 12 the text writes 10. The remaining two (`v|lo`, `f|sy`) the text does not have at all.
- Places the text writes 2,808, from frequencies alone comes out 2,790, ratio 1.006. Over all turns together 1.009.

| seam | the text writes | from frequencies alone |
|---|---|---|
| `-y da-` | 938 | 847.1 |
| `-y ot-` | 775 | 761.4 |
| `-n da-` | 290 | 345.2 |
| `-r ot-` | 287 | 277.8 |
| `-l ok-` | 283 | 317.1 |
| `-y tch-` | 125 | 104.0 |
| `-r od-` | 47 | 31.8 |
| `-l od-` | 32 | 33.3 |
| `-s da-` | 23 | 65.9 |
| `-s ych-` | 8 | 6.5 |

The text therefore does not write the seams that this turn offers more often than it would write them without the wheel. The numbers below are the measure as it came out; they say nothing about the position of the wheel that the drawing and the frequencies of signs would not say.

**The peak** (`turns_run.txt`, 200 dealings of both rings; "dealt" = the mean of the peak and the range):

| text | signs | kinds of seam: peak | at | dealt | sharpness: dealt at least as sharp | places in the text: peak | at | dealt | at least as high |
|---|---|---|---|---|---|---|---|---|---|
| all (34,214 words) | 2 | 10 | 59 | 7.0 (4 to 10) | 3 of 200 | 2,808 | 59 | 1,371.3 (412 to 2,618) | 0 of 200 |
| all | 3 | 10 | 59 | 5.6 (3 to 9) | 0 of 200 | 822 | 59 | 597.3 (131 to 1,200) | 34 of 200 |
| four pages | 2 | 9 | 59 | 4.6 (3 to 7) | 0 of 200 | 142 | 59 | 63.9 (10 to 127) | 0 of 200 |
| four pages | 3 | 8 | 59 | 3.4 (2 to 6) | 0 of 200 | 46 | 59 | 23.9 (4 to 54) | 1 of 200 |
| language A | 2 | 10 | 59 | 6.4 (4 to 9) | 0 of 200 | 962 | 59 | 468.8 (151 to 937) | 0 of 200 |
| language A | 3 | 9 | 59 | 4.9 (3 to 8) | 0 of 200 | 373 | 299 | 240.0 (48 to 506) | 17 of 200 |
| language B | 2 | 10 | 59 | 6.6 (4 to 9) | 0 of 200 | 1,784 | 110 | 885.2 (259 to 1,638) | 0 of 200 |
| language B | 3 | 10 | 59 | 5.3 (3 to 8) | 0 of 200 | 605 | 59 | 382.3 (101 to 726) | 9 of 200 |

On all text with two signs: at 59 ten kinds, at 60 nine, at 0 four, the mean over all 360 turns 2.8; places in the text 2,808 against the mean 546.6. The number of kinds has its peak at 59 in all eight rows. The number of places does not: language B with two signs has its peak at 110 and language A with three at 299.

**What lies against what** (`kinds_run.txt`, all text, two signs, local turn 59; angles of the thread on the wheel as drawn):

| seam (end of a word, start of the next) | places in the text | boundary of ring 4 | thread on ring 4 | ring 3 under the thread | thread on ring 3 |
|---|---|---|---|---|---|
| `-y da-` | 938 | `y` · `d` | 154.25 to 160.60° | `dal` from the start | 220.35 to 223.30° |
| `-y ot-` | 775 | `sheky` · `oteeody` | 243.85 to 248.85° | `otey` from the start | 314.75 to 316.60° |
| `-n da-` | 290 | `aiin` · `d` | 348.35 to 352.90° | `dar`, the end of the item `dkedar` | 55.15° |
| `-r ot-` | 287 | `teodar` · `otodal` | 197.75 to 202.65° | `otal` from the start | 264.70 to 267.70° |
| `-l ok-` | 283 | `l` · `o` | 288.40 to 298.85° | `okeeod` from the start | 4.00 to 8.05° |
| `-y tch-` | 125 | `y` · `t` | 114.55 to 117.65° | `tchor` from the start | 179.45 to 181.95° |
| `-r od-` | 47 | `ar` · `o` | 93.35 to 97.60° | `odal`, the end of the item `deeodal` | 159.70° |
| `-l od-` | 32 | `l` · `o` | 288.40 to 298.85° | the items `o` · `d` before `okeeod` | 353.05 to 355.60° |
| `-s da-` | 23 | `s` · `d` | 139.40 to 144.25° | `dar`, the end of the item `kedar` | 210.35° |
| `-s ych-` | 8 | `s` · `y` | 26.00 to 30.20° | `y` · `chedaiin` | 94.10 to 96.35° |

Together 2,808 places. Six kinds begin on ring 3 at the start of an item (`dal`, `otey`, `otal`, `okeeod`, `tchor`, `y`), three in the middle of an item (`dar` in `dkedar` and `kedar`, `odal` in `deeodal`). With three signs there are again ten kinds in the same places (`y|ote` 313, `y|dal` 176, `r|ota` 115, `l|oke` 108, `n|dar` 39, `y|tcho` 37, `r|oda` 25, `s|dar` 5, `s|yche` 2, `l|odo` 2), together 822.

**Which ring carries it** (`nulls_run.txt`, all text, two signs, 1,000 dealings; how many dealt wheels have a peak at least that high):

| what is dealt | kinds of seam: peak of the dealt | at least that high | places in the text: peak of the dealt | at least that high |
|---|---|---|---|---|
| both rings | 7.0 (4 to 10) | 6 of 1,000 | 1,337.2 (351 to 3,002) | 4 of 1,000 |
| only ring 4 | 7.0 (4 to 11) | 11 of 1,000 | 1,356.0 (330 to 2,808) | 1 of 1,000 |
| only ring 3 | 7.4 (6 to 12) | 22 of 1,000 | 2,037.8 (1,367 to 2,997) | 4 of 1,000 |

The peak of the measure needs the drawn order of both rings; that fits with its being made by the drawing.

**One turn by lines** (`lines_59_run.txt`, four pages, the turn does not change; every reading of a word is tried): of 1,001 seams 315 stand on some boundary of ring 4, for 141 the thread at the turn 59 reads on ring 3 at least two signs of the next word and for 47 at least three. If each seam were allowed to choose the turn itself, it would be at most 253 and 152. The mean over turns is 23.8; the best turns 59: 141, 60: 136, 61 and 62: 122, 110 to 112: 100.

A sample from f66r (`=n`: the thread reads n signs of that word; `.` would mark a seam on a boundary of ring 4 where ring 3 reads fewer than two signs; with no mark the seam does not stand on any boundary of ring 4):

```
  2  sair shekey qokeedar okal. okedy=3 qokeedy qokal okedy=3 qokshd
  4  shdy qotedy chdy chedy qotedal chcpheor ykady dar=2 qotey kolar
  9  dsholdaiir dalky=2 shky qoky shekair choty dar=2 okeey. shdy ykol
 12  qokchey qokaiir cheky daly=3 daiin=2 dalshedy=2 chedy lkarol. okedy=3
 14  pchof sholfosdaiin qotar otalor=4 fchedys chedy dar=2 odair=3 ofaram.
 19  sair ol. daiin daiin=2 dal=2 dol cheody dairaly=2 dairal=2 dolarshydor
 25  ydaiin shedy otchedy=2 oteochey=3 tolchedy. lsheody. qoky daiin=2 otam
 26  tcheo sheor oteody=2 lpchees. ol ar alkey otey=4 ltsholy. shecthy rol
```

On line 26 there is `alkey otey=4`: the seam `y|o` stands on the boundary `sheky` · `oteeody` and ring 3 has from the same thread the whole `otey`. On lines 1, 3, 5 and 6 there is no mark.

**Ring 4 with ring 1** (`turns_ring1_run.txt`, 100 dealings): no peak. All text, kinds of seam: two signs 10 at 112 against 9.7 (7 to 14), sharpness 59 of 100; three signs 8 at 285 against 6.6 (5 to 9), sharpness 18 of 100. By parts the peak is each time elsewhere than 59: four pages at 117, language A at 13, language B at 112.

**The mirror rule** (`mirror_run.txt`: the end of the previous word as a run on ring 3 that ends at the same thread): nothing. Two signs, kinds: peak 7 at 208 against 6.4 (5 to 10), 81 of 200; at 59 it is 2 kinds and 213 of 360 turns have the same or more.

**Without text** (`index_run.txt`, 1,000 dealings): items of ring 4 whose first sign begins within 3° of the start of an item of ring 3 with the same first sign. The most 7, at the local turn 58.5 (6 or 7 of them from 58 to 60.5), against 5.15 (4 to 8); at least that many is had by 50 of 1,000 dealings. Within 1.5°: 4 against 3.87 (3 to 7), 718 of 1,000. Against any sign of ring 3 (not only the start of an item): 10 at 71.5 against 9.28, 350 of 1,000.

## What it says

The position of ring 4 against ring 3 does not follow from this. At the turn by 66.15° the drawing has the most boundaries of ring 4 over the same sign of ring 3 (the table "what lies against what" is a description of the drawing), but the text writes those seams only as many times as the frequencies of signs at the end and at the start of words give. The peak in the number of kinds against dealt rings is a peak of the offer of the drawing, not of the text.

The wheel agent's hypotheses "ring 4 carries a seam, under the same thread on ring 3 the next word begins" and "ring 3 is turned against ring 4 by 66.15°" did not pass this check.

**Limits:**

- The check against frequencies is computed for two signs and all text; for three signs and by parts of the text not.
- The offer of the drawing at 59 alone (12 kinds, 16 of 500 dealings) is a weak deviation after a search over 360 turns; without text by the starts of items that position does not stand out (50 of 1,000 within 3°, 718 of 1,000 within 1.5°).
- Eight combinations of the measure were tried (ring 4 with ring 1 or 3, two or three signs, kinds or places).
- The mirror rule at the same turn gives nothing: the value at 59 is the 213th of 360 and the peak is elsewhere (208).
- The rule covers 141 of 1,001 seams of four pages (14 %); seams before `q-`, `ch-`, `sh-` on boundaries of ring 4 are not.
- In the number of places in the text the peak at 59 is not everywhere: language B with two signs has it at 110, language A with three at 299.
- A word is in the measure only its first reading; only runs up to ten signs; the thread may stand anywhere in the gap between items and half a degree behind it.

**Files:** `offer_run.txt` (the offer of the drawing, what the text writes and what the frequencies alone give), `turns_run.txt` (the measure by texts, ring 4 + 3), `turns_ring1_run.txt` (ring 4 + 1), `kinds_run.txt` (kinds of seam at the peak and what lies against what, two and three signs), `nulls_run.txt` (which ring carries the peak), `mirror_run.txt` (the mirror rule), `lines_59_run.txt` (lines of four pages at one turn), `index_run.txt` (without text).
