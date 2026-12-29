# 2026-11-24 foreign_circles

```toml
name = "foreign_circles"
date = 2026-11-24
what = "The measures that document \"the book is an imprint of the wheel\" (I327, I344), run unchanged with the f57v wheel replaced by circular texts of other pages of the book and by stretches of ordinary text bent into a circle; in addition the share of words of a page that the book does not write elsewhere (2c), and a repeated row of single signs in other circles"
question = "Does the same come out on a foreign circular text as on f57v? If so, the wheel behaves as a sample of the text of the book and an \"imprint\" says nothing about the direction wheel → book; if not, how exactly is f57v special? (I88: the words of the wheel cannot be told apart from the texts of pages with circles.)"
measure = "I327 windows: types of words that a ring writes with one or two windows only across the boundary of neighbouring items (`ring_windows.against_orders`, all text, 200 new orders), z and the number of orders with at least as many. I327 boundaries: how many times the text writes a pair (last sign of an item, first sign of the next) inside a word and as the seam of two words (`ring_windows.border_pairs`, 1,000 new orders). I344: share of pairs of signs inside the words of the text that lie inside some item of the ring. 2c: share of word types of a page (at least two signs, canon units) that do not stand elsewhere in the book."
null = "For I327 the same as in the original measurement: items of the same ring in a new order. For comparing f57v with foreign circles: the distribution of values over foreign circles (a) and stretches of text (b) with the same number of items."
control = "Without planted text. The calibration is itself the comparison group: (a) and (b) are measured by the same code as f57v."
script = "`workbench/b0/2026-11-24_zdi/foreign_circles.py measure | strange | rows` (a probe, not a component); measures from `scripts/analysis/kolo/ring_windows.py` and `joints.py` called unchanged"
commit = "see git log"
verdict = "the wheel behaves in these measures as a sample of the circular text of the book: I344 gives every circle and section of text (holds); I327 windows on ring 1 at most 1 of 61, but foreign circles reach from 2.85 (weak); f57v is \"foreign\" (3rd of 227 pages), but the same as circular texts in general, not because of the ZL reading (holds)"
result = "Ring 1: windows z 3.00 (foreign circles median 0.59, at most 2.85, 0 of 30 at least as much; text at most 2.52); boundary inside a word z 3.91 (foreign 2 of 30 higher, at most 5.01; text 1 of 30); boundary as a seam z −1.96 (lowest foreign −1.87); I344 0.78 (foreign median 0.79, 0.67 to 0.87; text 0.79). Ring 4: seam z 2.11 (highest foreign 2.09). 2c: f57v 27 of 62 types (0.435), 3rd of 227 pages (median 0.207); his reading of rings 1, 3, 4 and ZL 19 of 51 (0.373); against 67 circular loci (median 0.250) ring 1 0.400 (7 of 67 at least as much), ring 3 0.389 (8 of 67). A repeated row of single signs is had by no other circle."
facts = ["I373"]
files = ["circles_measure_run.txt", "strange_run.txt", "rows_run.txt"]
data_in_git = true
filled = "subagent of thread b0 (worktree `zdi_1124`), 24 Nov 2026; FAKTA is written by the wheel agent"
```

**How the foreign "rings" are cut (the limit on which the verdict stands).** (a) Loci of type C (circles) of one ZL page, except f57v, in the order of loci one after another as a single stream of words; it is cut into consecutive stretches of 51, 31 and 36 words (the numbers of items of rings 1, 3, 4) and each stretch is read round and round as a ring. The match is in the number of items, NOT of signs: ring 1 has 157 signs (it carries single-sign marks), the foreign stretches of 51 words 193 to 277. The stretches are not whole natural circles (the start and the end of a stretch touch only in the measure, not on the parchment). A word with a sign that the wheel does not have is left out and the next one is taken. (b) Stretches of ordinary text (`ring_windows` `all`: his four pages and ZL language A and B outside them) from a random place, equally long in items, 30 per size. Ring 2 (the row of seventeen) is not taken. This limit changes the interpretation of I344 from "a property of the wheel" to "a property of the circular text of the book (and of text in general)": 0.80 to 0.88 of pairs inside an item is given by any such piece of the book.

**Result** (`circles_measure_run.txt`, summary at the end; number of foreign rings: 30 of 51, 58 of 31, 49 of 36; stretches of text 30 per size):

| ring | measure | f57v | (a) foreign circles: median (range), at least as high | (b) text: median (range), at least as high |
|---|---|---|---|---|
| 1 | windows, z | 3.00 | 0.59 (−0.76 to 2.85), 0 of 30 | 0.22 (−1.14 to 2.52), 0 of 30 |
| 1 | boundary inside a word, z | 3.91 | 1.16 (−0.42 to 5.01), 2 of 30 | 1.02 (−0.78 to 5.01), 1 of 30 |
| 1 | boundary as a seam, z | −1.96 | 0.19 (−1.87 to 2.30), none lower | 0.06 (−0.82 to 1.37) |
| 1 | I344 share | 0.78 | 0.79 (0.67 to 0.87), 20 of 30 | 0.79 (0.69 to 0.87), 16 of 30 |
| 3 | windows, z | 1.00 | 0.88 (−1.00 to 2.70), 27 of 58 | 0.05, 12 of 30 |
| 3 | I344 share | 0.67 | 0.73 (0.62 to 0.84), 51 of 58 | 0.75, 24 of 30 |
| 4 | windows, z | −0.30 | 0.66 (−1.49 to 2.56), 42 of 49 | 0.66, 25 of 30 |
| 4 | boundary as a seam, z | 2.11 | 0.34 (−2.21 to 2.09), 0 of 49 | 0.24 (−1.12 to 2.13), 1 of 30 |
| 4 | I344 share | 0.43 | 0.75 (0.57 to 0.85), 49 of 49 | 0.75, 30 of 30 |

Foreign circles that approach or exceed f57v: windows f70r2 #1 (`sal air am shedy …`) and f72v3 #1 (`soees otchs otedar …`) from 2.85; boundary inside a word f72r3 #2 5.01, f72v2 #1 4.64, fRos #6 3.45, f68v3 #1 3.42.

How f57v is special: only by the polarity of the boundaries, and even that at the edge: the boundaries of ring 1 are written in the text least as a seam of all 61 rings of size 51 (z −1.96, lowest foreign −1.87), the boundaries of ring 4 most as a seam (z 2.11, highest foreign 2.09). Both are carried by single-sign marks between words (`o`·`rkedam`, `sh`·`ofol`, `k`·`sher`, `d o l`; ring 4 is almost entirely marks); other circles hardly have them.

**2c** (`strange_run.txt`). For each ZL page (all loci: paragraphs, labels, circles, rays) the share of its word types (at least two signs, canon units, first reading) that do not stand on another page. Median 0.207 (quartiles 0.163 to 0.249). f57v (ZL, all loci) 27 of 62 (0.435), 3rd of 227; pages with a similar number of types (32 to 92) median 0.196. The most foreign pages: f67v2, f96v, f57v, f68r2, f72v3, fRos, f72r3, f72v1, f25v, f71r, f58r, f67r2 – predominantly circular. The wheel by rings against the book without f57v: his reading of ring 1 12 of 30 (0.400), ring 3 7 of 18 (0.389), ring 4 0 of 5; ZL 11 of 30, 8 of 18, 0 of 5; rings 1, 3, 4 together his reading and ZL 19 of 51 (0.373). So it is not an artefact of the ZL reading and it agrees with I88 (41 of 65 are words of the book, that is 0.63; here 32 of 51). Against 67 circular loci of other pages with at least ten types (median 0.250, 0.048 to 0.550) ring 1 is in the top tenth (7 of 67 at least as foreign), ring 3 too (8 of 67).

Words of the wheel (his reading) that the book does not write elsewhere: ring 1 `ddal defo dkals dydas ofol pchchy rkedam sher shkeal soefchees soeos vs`; ring 3 `aros daro deeodal dkedar okeeod vo yf`. Difference of readings: ZL additionally has `dar das dy eeety sal`, his reading `as chety dydas saiin saly`.

**Row of single signs** (`rows_run.txt`). On 27 pages with a circular locus no locus except f57v.3 (the row) and f57v.5 (ring 4) has a run of at least four single-sign words that would repeat. Nearest: fRos.62 (`s y o d`, `x k r`) and fRos.94 (`o r a r`), once. A canon unit, so `aiin`, `ar` count as one sign.

**Limits.** Without planted text. The cutting of foreign rings see above (match in items, not in signs; stretches, not whole circles). The I344 share takes pairs from `joints.text_of` (pages, A, B), and `bench_seam.manuscript_words("A"/"B")` does not leave out the four pages (the docstring of `joints.py` says the opposite), so the four pages are in the text of this measure (three texts at once) twice (1,162 of 35,662 words; A 521 of 11,337, B 641 of 23,188; docstrings corrected on 24 Nov); this holds the same for f57v and for the comparison rings. The text of I327 (`ring_windows` `all`) leaves the four pages out correctly. 2c: the book is ZL, his pages only in ZL; the size of a page affects the share (hence the comparison with pages of similar size).

**Files.** `circles_measure_run.txt` (I327, I344, foreign circles and text), `strange_run.txt` (2c), `rows_run.txt` (rows); probe `workbench/b0/2026-11-24_zdi/foreign_circles.py`, run from `data/`.
