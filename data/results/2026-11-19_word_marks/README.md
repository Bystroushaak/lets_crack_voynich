# 2026-11-19 word_marks

```toml
name = "word_marks"
date = 2026-11-19
what = "Marks of a word: the initial `q`, `ch` / `sh` anywhere and the final `dy` taken out of the word; is the remainder more often one piece of the wheel, do the marks say something about the ring or the quarter, what does the high slot of a word (`k t p f ch sh`) look like and can the start and the end of a word go by items of the wheel?"
question = "RemoteFox 19 Nov 2026 (the wheel agent's chat): \"okay, continue, then try to somehow use it regarding the use of the wheel\"; 20 Nov 2026 before 00:26: \"ok, go on with it\""
measure = "`out`: the share of words whose remainder after taking out three marks (a start / a sign anywhere / an ending) is one run of one item (or a whole item), the rank among all 1,716 triples that take out a similar number of signs (±0.03). `use`: the mutual information of a mark with the ring and the quarter of the item in which the remainder of the word stands, and with \"the same ring / quarter as the word before\". `high`: `k t p f ch sh` merged into one sign X in the text and on the wheel, the share of words as one run; frames of items with X and what the text puts into X. `start_end`: the start of a word (up to the high slot inclusive, `q` aside) as the start of an item and the end as the end of an item; the same item, neighbours along a ring (k = 1, 2), item under item at 68 turns; the same across a space."
null = "`out`: other triples of marks that take out a similar number of signs; `use`: rings and quarters dealt among items (1,000); `high`: six other signs merged in the same way (400 draws from 18 signs); `start_end`: a rotated ring with the items in a new order (120 orders for the walk, 40 for item under item)."
control = "Without a planted text: both \"ano\" and \"ne\" are weak."
script = "scripts/analysis/kolo/word_marks.py out | use | high | start_end"
commit = "see git log"
verdict = "weakly yes for `q`, `ch` and `dy` as marks outside a piece of the wheel (the rest of the word is one piece twice as often, among triples 3rd of 397, 90th of 791, 1st of 259); the marks do not tell the ring or the quadrant (no); the high place has four main starts `ok`, `ot`, `ch`, `sh` and the frames are items of the wheel, merging the six only slightly above random sixes; start and ending of a word by items of the wheel no, ring 4 across a space is the same thing as I327 / I328"
result = "Words as one run of one item: without marks 0.20 / 0.27 / 0.21, with `q`, `ch`, `dy` out 0.39 / 0.39 / 0.45 (four pages / A / B), with all four (`q`, `ch`, `sh`, `dy`) 0.45 / 0.46 / 0.50. A mark against the ring and the quarter: nothing above the dealt (the remainder can be placed for 0.14 to 0.16 of words). The six `k t p f ch sh` merged: 0.32 / 0.44 / 0.34 (with `q`, `dy` out 0.47 / 0.50 / 0.57) against other sixes 0.27 / 0.35 / 0.29 (equally good 5 to 49 of 400). Start + end inside a word the best 1 to 3 of 40."
facts = ["I354", "I355", "I356", "I357"]
files = ["out_run.txt", "use_run.txt", "high_run.txt", "start_end_run.txt"]
data_in_git = true
filled = "by hand (write-up, 20 Nov 2026)"
```

## Why

After chopping into pieces (`2026-11-19_joint_pieces`) the first piece of a word is most often one sign (`ch`, `sh`, `q`, `o`, `y`) and the last a short ending (`dy`, `y`, `ol`). When such signs stand outside a piece of the wheel, they are marks: the scribe adds them to a piece, or copies them from elsewhere. Then I ask what the marks say about the wheel. Text: his four pages (f66r, f58r, f49v, f85r1 in his reading), the rest of the manuscript in the ZL transcription by languages A and B; a bench read as a bare gallows.

## What came out

**Result:** `q`, `ch` and `dy` behave as marks outside a piece of the wheel (weak ano, without a planted text); they do not say the ring or the quarter; the start of a word has four main values that are frames of items of the wheel; the start and the end of a word do not go by items of the wheel.

### Marks out (`out_run.txt`)

| | four pages | language A | language B |
|---|---|---|---|
| words | 1,137 | 11,337 | 23,188 |
| one run of one item, nothing taken out | 0.202 | 0.265 | 0.212 |
| `q` / `ch` / `dy` out | 0.389 | 0.390 | 0.450 |
| rank among triples that take out a similar number of signs | 3rd of 397 | 90th of 791 | 1st of 259 |
| only `q` | 0.219 | 0.282 | 0.251 |
| only `ch` | 0.282 | 0.363 | 0.278 |
| only `dy` | 0.249 | 0.269 | 0.296 |
| `q` / `sh` / `dy` | 0.347 | 0.351 | 0.420 |

The triples are all combinations of 11 starts × 12 signs anywhere × 13 endings. Counted per sign taken out, it is everywhere the most effective to take out `ch` at the start and `sh` anywhere (the share of words as one run grows by 1.66 / 1.87 / 1.72 per sign taken out). With all four marks (`q`, `ch`, `sh`, `dy`) one run is 0.454 / 0.456 / 0.502 of words (`use_run.txt`). In language A the triple `q` / `ch` / `dy` does not stand out among equally heavy ones (90th of 791).

### Marks against the ring and the quarter (`use_run.txt`)

With the marks out the remainder of a word (2 and more signs) stands in a single item of ring 1, 3 or 4 for 159 words of four pages (0.14), 1,767 in A (0.16), 3,664 in B (0.16); those words get a ring and a quarter. No mark says the ring or the quarter of a word more than rings and quarters dealt among items (1,000 dealings), nor whether the word is from the same ring or quarter as the word before: of 48 cells the only one at the 1 % boundary (B, `dy` and "the same ring as the word before", 10 of 1,000; A the same 17 of 1,000). `dy` to ring 4 and `q` to ring 1 is a circle through the vocabulary: the final signs lie on ring 4, `qokar` on ring 1.

`ch` / `sh` stand before the remainder of a word or inside right after a gallows, after the remainder almost never: `ch` 207 / 126 / 24 (before / inside / after, four pages), A 2,161 / 1,537 / 20, B 3,402 / 2,299 / 339; inside most often after `t` and `k` (A `t·ch` 134, `k·ch` 70; B `k·ch` 88, `t·ch` 58).

### High slot (`high_run.txt`)

`k t p f ch sh` merged into one sign X in the text and on the wheel:

| | four pages | language A | language B |
|---|---|---|---|
| one run, words as they are | 0.324 (other sixes 0.267; 30 of 400 equally) | 0.440 (0.352; 27) | 0.337 (0.289; 49) |
| the same with `q` and `dy` out | 0.474 (0.376; 12) | 0.503 (0.400; 25) | 0.570 (0.463; 5) |

Merging the six is slightly above random sixes, not sharply. What is new are the frames: an item of the wheel with X and what the text puts into X (B):

| frame | words | what stands in X |
|---|---|---|
| `Xe` | 1,035 | `ch` 493, `sh` 430, `t` 52, `k` 52, `p` 8 |
| `oXe` | 638 | `k` 393, `t` 231, `ch` 10, `sh` 3 |
| `oXaiin` | 601 | `k` 411, `t` 175, `p` 12, `ch` 1 |
| `oXee` | 579 | `k` 411, `t` 165, `sh` 2, `ch` 1 |
| `oXeey` | 519 | `k` 389, `t` 126, `ch` 3 |
| `Xey` | 478 | `ch` 247, `sh` 201, `t` 18, `k` 8 |

A: `Xol` 551 (`ch` 284, `sh` 121, `t` 72, `k` 53), `oXy` 192 (`k` 95, `t` 81, `ch` 5), `oXol` 175 (`k` 98, `t` 68, `ch` 5). After `o` there stands in X only `k` or `t`, without `o` almost only `ch` or `sh`: the start of a word has four main values `ok`, `ot`, `ch`, `sh`. The complementarity of `o` + a gallows against `ch`/`sh` was visible already on 17 Nov; new is that the frames are items of the wheel. Reading the text as symbols (a front piece, an end) by readers with a state failed (I341); this is only the link to items.

### Start + end on the wheel (`start_end_run.txt`)

A word with the high slot in the first three signs (four pages 825 of 1,137, A 7,995 of 11,337, B 16,949 of 23,188); the start searched as the start of an item and the end as the end of an item works for 309 / 3,572 / 6,527 words.

- **Inside a word:** the start and the end from the same item 0.16 / 0.13 / 0.24; neighbours along a ring and item under item at a turn by whole signs of the row nothing above another order of items; the best 1 to 3 of 40, each time another pair of rings (four pages `3 > 1` 1 of 40, A `4 > 1` 3, B `1 > 4` and `4 > 1` 2).
- **Across a space** (the end of a word → the start of the next): the only thing that repeats in all three texts is ring 4. The start of the next word on ring 4 under the end on ring 3 or 1: four pages 0 of 40 in the drawn position, A 0 of 40 at four positions, B 2 of 40; neighbours along ring 4 by +1 and +2 on four pages 19 and 17 against 4. That is the same thing as I327 / I328 (the boundaries of items of ring 4 as a seam), which after the check against the frequencies of single signs does not hold as a link; ring 4 is almost all single signs. It is not taken as a finding.

**Limits:** without a planted text; the marks are selected after a look at the chopping (`q`, `ch`, `dy`), the rank among triples makes up for it only in part; the frames are a description without a null; only a word whose remainder stands in a single item can be "placed", i.e. a tenth to a sixth of words.

**Files:** `out_run.txt` (marks out, all triples), `use_run.txt` (marks against the ring and the quarter, the place of `ch`/`sh`), `high_run.txt` (high slot, frames, what remains), `start_end_run.txt` (start + end by items).

The probes were run on 19 Nov and in the night to 20 Nov outside the repo (`marks_out.py`, `marks_use.py`, `high_slot.py`, `start_end.py`); the script in the repo gives the same numbers, the printouts are identical to the character. The printout of the probe `start_end` had at its start also, by mistake, the printout of `pieces_items` (the module ran entirely on import); in the repo there is only `start_end`.

**Commands** (from `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/word_marks.py out
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/word_marks.py use
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/word_marks.py high
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/word_marks.py start_end
```
