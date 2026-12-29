# `q` as an instruction to a fixed place of the wheel (11 Nov 2026)

```toml
name = "orders"
date = 2026-11-11
what = "A sign at the start of a word (`q`, `ch`) as an instruction, not a piece: it sets the mark of one ring on one sign of the wheel `12|3|4` and the rest of the word up to the first bench gallows must be written at that setting (one to three pieces, the sign under the mark is skipped). Every sign of every ring (386) is tried as the target."
question = "Do the remainders of words after `q` have a place of the wheel in common that other words do not have? Is it `qokar`?"
measure = "For each target the number of words whose remainder is written at it; the best target and the targets on `qokar`."
null = "By the same code: for each remainder another word of the pages with the same first sign and the same length, 20 draws, each draw with its best target."
control = "Planted text no. `tests/box/wheel/test_ways.py` (target against the real wheel), `tests/analysis/test_line_ways.py`."
script = "scripts/analysis/kolo/line_ways.py orders, module scripts/box/wheel/ways.py"
commit = "3aa0fae6"
verdict = "no for a fixed target (weak: without a planted check, 127 words)"
result = "f66r, f58r, f49v, f85r1 in his reading: `q` begins 127 words, the best target writes 78 remainders, the best target of the draws 78.7 (68 to 86); without f66r 47 against 50.4 (46 to 56). `ch`: 143 against 144.3 (134 to 149). A target on `qokar` writes 18 to 51 remainders of 127 depending on the sign and the wiring."
facts = ["I305"]
data_in_git = true
filled = "by hand (the wheel agent, 11 Nov 2026)"
```

Script `scripts/analysis/kolo/line_ways.py orders`, over `box.wheel.ways` (`Wired.dials`, `set_at`). Only the pages in his reading: f66r, f58r, f49v, f85r1.

## Question

RemoteFox 28 Oct: `q` is a jump to `qokar`. 10 Nov: "yeah, they are definitely not set to an angle, but to a sign." Yesterday's loosening (`q` as a piece with its own position, one disc may turn to the rest of the word) wrote 86 words more, but determined nothing. Here `q` is an instruction, not a piece: it sets the mark of one ring on one sign of the wheel and the rest of the word (up to the first bench gallows) must be written at that setting. Every sign of every ring is tried as the target (386 targets).

## Measure and null

- For each target the number of words beginning with `q` whose remainder is written at it (one to three pieces, the sign under the mark is skipped, wheel `12|3|4`).
- The null by the same code: for each remainder another word of the pages with the same first sign and the same length (when there is none, with the same length), 20 draws, each draw with its best target.
- An instruction to one place would give the remainders a target that other words do not have.
- The first form of the null watched only the first sign and gave a false excess for `ch` (143 against 116 to 130): the remainders after `ch` are short and almost every setting writes a short word. That is why the draw is also by length.

## Result: ne for this shape

| | words | the remainder can be written somewhere | best target | best target of the draws |
|---|---|---|---|---|
| `q`, four pages | 127 | 114 | 78 (`e` in `teodar`, r4) | 78.7 (68 to 86) |
| `q`, without f66r | 83 | 70 | 47 (`k` of the row) | 50.4 (46 to 56) |
| `ch`, four pages | 191 | 170 | 143 (`k` r4) | 144.3 (134 to 149) |
| `ch`, without f66r | 153 | 137 | 113 (`k` r4) | 111.9 (106 to 118) |
| `q`, wiring 2,2,2,0 | 127 | 108 | 71 (171 of the row) | 72.4 (60 to 82) |

The remainders after `q` and after `ch` have no place in common: their best target is as good as the best target of ordinary words of the same length.

**Target on `qokar`** (the mark of ring 1 on one of its signs; remainders | draws):

| sign | wiring 1,2,2,0 | without f66r | wiring 2,2,2,0 |
|---|---|---|---|
| `q` | 26 \| 33.9 (26 to 43) | 18 \| 22.3 (13 to 28) | 39 \| 30.5 (25 to 36) |
| `o` | 23 \| 30.5 (26 to 39) | 15 \| 19.2 (14 to 26) | 39 \| 30.4 (24 to 36) |
| `k` | 31 \| 44.2 (38 to 55) | 21 \| 29.4 (24 to 37) | 51 \| 53.7 (47 to 59) |
| `a` | 22 \| 40.5 (31 to 49) | 14 \| 25.8 (23 to 31) | 19 \| 25.4 (20 to 33) |
| `r` | 25 \| 39.6 (31 to 48) | 14 \| 24.9 (21 to 30) | 18 \| 27.4 (21 to 33) |

With the wheel set on `qokar`, at most 51 remainders of 127 are written. When the mark is carried by disc 1, it is fewer than for ordinary words; when by disc 2, it is just above the draws on `q` and `o` and below them on `a` and `r`. A jump to `qokar` after which the rest of the word is written from the same setting is not what the text writes.

## What it does not say

- A target was tried that holds one mutual position of two discs; the third disc is free. An instruction that sets the whole wheel is stricter and comes out worse.
- The target is the same for all `q`. A target that depends on what stood before `q` (its autokey: "I set the disc to the last letter of the previous word") has not been tried.
- It holds for the layout `12|3|4`, two wirings and the shape "the remainder of one to three pieces at one position".
- 127 words, of which 44 on f66r. A difference of a few words means nothing here.

## Hypothesis onward (the wheel agent)

`q` does not set the wheel to a place given in advance. If it is an instruction, then the target is determined by something that changes from word to word: the last sign of the word before it, or a sign of the plaintext. The first can be tried with the same command (target = the sign with which the previous word ends, null = the sign with which another word ends).

## Files

- `orders_q_four_pages_run.txt`, `orders_q_without_f66r_run.txt`, `orders_q_four_pages_wiring_2220_run.txt`
- `orders_ch_four_pages_run.txt`, `orders_ch_without_f66r_run.txt`
- Run (from `data/`): `PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/line_ways.py orders --order q --pages f66r,f58r,f49v,f85r1 --wiring 1,2,2,0`
