# Autokey: a mark on the sign with which the previous word ends (11 Nov 2026)

```toml
name = "autokey"
date = 2026-11-11
what = "The setting of the wheel changes from word to word: a mark of one ring of the wheel `12|3|4` lies on the sign with which the previous word ends (or starts), and the word must be written at that setting (one to three pieces, the sign under the mark is omitted). Tried for the rest of a word after `q`, after `ch` and for whole words without an instruction, each of the four rings separately."
question = "Does the last sign of the previous word determine where the wheel stands when the next word is written?"
measure = "For each ring the number of words that are written with the mark of that ring on the key sign (on any of its occurrences on the ring)."
null = "By the same code: the same keys dealt again among the same words (20 draws, for three runs 200). The words and the counts of keys stay, only who stands before whom is lost. Next to it the best single sign held for all words."
control = "No planted text. `tests/box/wheel/test_ways.py` (`dial_of` against the real wheel), `tests/analysis/test_line_ways.py`."
script = "scripts/analysis/kolo/line_ways.py autokey, module scripts/box/wheel/ways.py"
commit = "e8cc66cb"
verdict = "no for this form (weak: without a planted check; 80 of 112 keys before `q` are `y`)"
result = "f66r, f58r, f49v, f85r1 in his reading. `q`, key the last sign: by ring 67 / 71 / 61 / 81 words of 112, keys dealt again 64.0 / 71.5 / 63.4 / 79.4. Whole words: 489 / 473 / 437 / 565 of 988 against 488.9 / 457.4 / 424.4 / 550.6 (200 draws, all inside the range). A single sign held for all words always writes more than the key."
facts = ["I306"]
data_in_git = true
filled = "by hand (wheel agent, 11 Nov 2026)"
```

The script `scripts/analysis/kolo/line_ways.py autokey`, over `box.wheel.ways` (`Wired.dial_of`, `set_at`). Only pages in his reading: f66r, f58r, f49v, f85r1.

## The question

RemoteFox 10 Nov: "those patterns can probably be more complicated, especially if some autokey is used there like I set the disc to the last letter of the previous word, or something like that." The morning run (`../2026-11-11_orders/`) tried `q` as an instruction at one fixed place and did not come out. Here the target changes from word to word: it is the sign with which the previous word ends.

## The measure and the null

- The mark that cuts a ring lies on a sign with the text of the key, on any of its occurrences on that ring (the key names a sign, not a place). That holds one mutual position of two discs, the third disc is free.
- The word (or its rest after `q` / `ch`, after the first bench) must be written at that from one to three pieces.
- The first word of a line has no key and is not counted.
- The null by the same code: the same keys dealt again among the same words.
- Next to it "one sign for all": how many words are written by the best fixed sign on the same ring. A key that does not beat even one held sign carries nothing.

## Result: no for this shape

Wiring 1,2,2,0, key the last sign of the previous word. Written | keys dealt again (range) | one sign for all.

| | words | ring 1 | ring 2 | ring 3 | ring 4 |
|---|---|---|---|---|---|
| `q`, four pages | 112 | 67 \| 64.0 (57–69) \| 84 | 71 \| 71.5 (66–76) \| 81 | 61 \| 63.4 (58–67) \| 88 | 81 \| 79.4 (76–83) \| 85 |
| `q`, without f66r (200 draws) | 72 | 38 \| 34.2 (30–39) \| 41 | 41 \| 41.3 (36–47) \| 49 | 36 \| 38.7 (34–43) \| 48 | 46 \| 45.2 (42–51) \| 48 |
| `ch`, four pages | 186 | 128 \| 130.9 (124–137) \| 149 | 94 \| 95.0 (91–99) \| 144 | 129 \| 128.8 (125–138) \| 151 | 130 \| 128.0 (123–132) \| 150 |
| whole words, four pages (200 draws) | 988 | 489 \| 488.9 (474–505) \| 620 | 473 \| 457.4 (430–477) \| 543 | 437 \| 424.4 (406–444) \| 634 | 565 \| 550.6 (527–571) \| 597 |
| whole words, without f66r (200 draws) | 736 | 361 \| 361.3 (342–377) \| 460 | 345 \| 334.7 (316–355) \| 401 | 320 \| 312.3 (297–331) \| 469 | 413 \| 405.3 (387–424) \| 444 |

Other runs (printouts alongside): `q` with the wiring 2,2,2,0: 48 / 60 / 49 / 57 against 51.6 / 56.5 / 48.5 / 57.0. The key the first sign of the previous word, `q`: 57 / 31 / 55 / 46 against 56.2 / 31.2 / 54.6 / 47.5; whole words: 475 / 243 / 407 / 350 against 477.8 / 255.2 / 399.6 / 353.7.

Everything lies inside the range of the dealt keys. For whole words rings 2, 3 and 4 are in the upper part of the range (by about 3 %); none goes over the maximum of 200 draws.

## A demonstration on words

`q`, four pages, ring 4 (the most written). Before `q` the word ends 80× in `y`, 14× in `l`, 6× in `n`, 4× in `r`, 3× in `d`, 3× in `m`, once in `o` and `s`.

- The key `y`: of 80 words it writes 59. But the mark on `y` writes 82 of all 112 rests, so the same share (74 % against 73 %).
- The key `l`: 11 of 14; the mark on `l` writes 76 of 112.
- L. 5 of f66r: `qokeeody` → `qokeody` → `qokeody` → `qokar` is written with the key `y` on rings 1, 2 and 4. But `y` does the same for most words.

## What this does not say

- The power is small: the key is 71 % `y`, so the dealt keys are almost the same as the true ones. The test would see only a strong linkage at the other keys (32 words at `q`).
- No planted check was run.
- One shape was tried: a mark of one ring on a sign, a word of at most three pieces at that setting, the layout `12|3|4`. A key that sets another part, a key from the plaintext, a key from two signs or another layout it does not touch.
- The layout `12|3|4` is an assumption of the solver, not its word; see `../2026-11-11_layouts/`.

## Printouts

- `autokey_q_last_four_pages_run.txt`, `autokey_q_last_without_f66r_run.txt`, `autokey_q_last_without_f66r_200_draws_run.txt`
- `autokey_q_last_four_pages_wiring_2220_run.txt`, `autokey_q_first_four_pages_run.txt`
- `autokey_ch_last_four_pages_run.txt`
- `autokey_all_last_four_pages_run.txt`, `autokey_all_last_four_pages_200_draws_run.txt`
- `autokey_all_last_without_f66r_run.txt`, `autokey_all_last_without_f66r_200_draws_run.txt`
- `autokey_all_first_four_pages_run.txt`
