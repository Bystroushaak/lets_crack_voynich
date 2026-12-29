# 2026-11-16 ring windows

```toml
name = "ring_windows"
date = 2026-11-16
what = "A word as one or two windows along a ring: a window is a continuous run of signs between two lines that does not care about the end of an item (RemoteFox's piece between threads). Counted are word types that a ring writes only when a window crosses the boundary between two neighbouring items."
question = "Is the order in which the items are drawn on a ring visible in the text?"
measure = "The number of word types written only across the boundary of neighbouring items (not possible by one or two windows inside items), by rings 1, 3, 4."
null = "The same ring with the items in a new order (200 orders): runs inside items stay, runs across boundaries change."
control = "Planted: words from windows across the boundaries of a secret order added to the text (`plant_run.txt`); the measure is weak, 133 added types give z 1.6. Calibration: 40 sections of ordinary text rolled into a circle and measured the same way (`text_run.txt`). Tests `tests/box/wheel/test_windows.py`. Boundaries as pairs of signs (`seams`) against the expectation from the frequencies of single signs alone, by the same code also for the new orders."
script = "scripts/analysis/kolo/ring_windows.py count | looks | borders | text | plant | spaces | seams"
commit = "see git log"
verdict = "weakly yes for ring 1: its order of items is visible in the text above its own shuffling and also outside the four pages; against ordinary text rolled into a circle it is at most 1 of 41, not by an order of magnitude. Rings 3 and 4 no."
result = "Ring 1, all text: 362 types against 233.1 (136 to 331), z 3.0, none of 200 orders. Four pages 45 against 24.2 (0 of 200), language A 187 against 112.5 (1 of 200), language B 232 against 148.2 (1 of 200). Ring 3 z 1.0, ring 4 z −0.3."
facts = ["I327", "I328"]
files = ["count_run.txt", "looks_run.txt", "borders_ring1_run.txt", "plant_run.txt", "text_run.txt", "spaces_run.txt", "seams_run.txt"]
data_in_git = true
filled = "by hand (the wheel agent, 16 Nov 2026)"
```

## Why

All the views so far cut a piece of a word from one item of the wheel. A wheel with the items dealt anew then wrote the same as the drawn one, so the geometry was not visible. RemoteFox has spoken from the beginning of a piece between two threads. Two lines across a ring do not care where an item ends: a window can take the end of one item and the start of the neighbouring one. What such a window reads depends on the order of the items, and that is the first measure that distinguishes the drawn wheel from a shuffled one.

## What came out

Text: four pages in his reading (f66r, f58r, f49v, f85r1) and the rest of the manuscript in the ZL transcription by languages A and B (without those four pages). A bench gallows is read as a bare gallows.

| text | ring 1: types only across a boundary | new orders of items | z | orders with at least as many |
|---|---|---|---|---|
| four pages (1,135 words, 722 types) | 45 | 24.2 (6 to 42) | 2.9 | 0 of 200 |
| language A (10,655 words, 2,802 types) | 187 | 112.5 (57 to 198) | 2.4 | 1 of 200 |
| language B (22,424 words, 4,475 types) | 232 | 148.2 (85 to 234) | 2.9 | 1 of 200 |
| all together (6,533 types) | 362 | 233.1 (136 to 331) | 3.0 | 0 of 200 |

Ring 3 on all text: 279 against 231.7, z 1.0, 33 of 200. Ring 4: 132 against 141.7, z −0.3.

Which neighbourhoods carry it (`borders_ring1_run.txt`, all text; the number of types, in brackets words):

| neighbours on ring 1 | types (words) | words |
|---|---|---|
| `o` · `rkedam` | 66 (1,030) | `chor`, `shor`, `cheor`, `tor`, `dor`, `sheor`, `lor`, `kor` |
| `sh` · `ofol` | 41 (186) | `sholdy`, `ksho`, `shoin`, `oksho`, `tsho`, `shom` |
| `shkeal` · `dydas` | 41 (71) | `qokaldy`, `sholdy`, `ldaiin`, `otaldy`, `olaldy` |
| `okal` · `okal` | 33 (98) | `lor`, `alor`, `loin`, `loly`, `alom` |
| `dal` · `karody` | 31 (165) | `lkaiin`, `lkain`, `lky`, `lkl`, `alkain`, `lkam` |
| `d` · `o` · `l` | 23 (37) | `chedol`, `shodol`, `doly`, `doldy`, `pchdol` |
| `l` · `shkeal` | 17 (43) | `lshey`, `lsheey`, `lshy`, `lshed`, `lshor` |
| `oty` · `pchchy` | 16 (33) | `ypar`, `ypchey`, `ypchdy`, `ypchol`, `ypchy` |
| `k` · `sher` | 16 (51) | `ksho`, `kshy`, `kshey`, `kshedy`, `ksheody` |
| `o` · `k` · `sher` | 11 (34) | `okshy`, `okshey`, `oksho`, `okshedy` |
| `o` · `l` · `shkeal` | 11 (33) | `olshey`, `olsheey`, `olshy`, `olshed` |
| `d` · `o` · `l` · `shkeal` | 3 (3) | `dolshy`, `dolsheey`, `dolshed` |

The windows `lsh`, `olsh`, `dolsh` end in the same place (after the `sh` of the item `shkeal`) and begin one, two and three signs earlier; likewise `ksh` and `oksh` before `sher`.

**Direction and one-sign items** (`looks_run.txt`, all text, ring 1):

| how the ring is read | types only across a boundary | new orders | z | orders with at least as many |
|---|---|---|---|---|
| as drawn | 362 | 233.1 (136 to 331) | 3.0 | 0 of 200 |
| items in the opposite direction | 190 | 227.7 (117 to 382) | −0.9 | 160 of 200 |
| signs in the opposite direction too | 197 | 217.5 (106 to 360) | −0.4 | 131 of 200 |
| without items of one sign | 250 | 157.7 (81 to 257) | 3.4 | 1 of 200 |
| only items of one sign | 108 | 69.0 (27 to 129) | 2.0 | 8 of 200 |

Ring 1 is read in one direction, the one in which its items are written; backwards it is at the level of a shuffled order. Without one-sign items it holds the same, so it does not rest on `o`, `d`, `l`, `k`.

**A space between words** (`spaces_run.txt`; against the frequencies of single signs these counts are not controlled, see boundaries as pairs of signs below; all text read as a stream of signs without spaces; counted are places where a run of three signs of the text stands on the ring only across the boundary of items):

| ring | run of the text | places | new orders of items | z | orders with at least as many |
|---|---|---|---|---|---|
| 1 | inside a word | 1,796 | 1,187.4 (396 to 2,600) | 1.5 | 17 of 200 |
| 1 | across a space | 5,207 | 8,262.5 (4,276 to 13,952) | −1.6 | 195 of 200 |
| 4 | inside a word | 471 | 914.2 (116 to 6,445) | −0.5 | 131 of 200 |
| 4 | across a space | 4,755 | 2,189.9 (414 to 5,075) | 2.8 | 3 of 200 |

On ring 1 the boundary of neighbouring items behaves like the inside of a word: a window across it writes pieces of words, and does not run across a space between two words of the text (the drawn order is here below 195 of 200 shuffled). On ring 4 it is the other way round by a simple count; but the check against the frequencies of signs below shows that it is not a link of a seam, only the position of ending and starting signs on the ring. It is carried by `d`·`y`·`d`·`as` (`-dy da-`, 938 and 520 places), `sheky`·`oteeody` (`-y ot-`, 775), `ar`·`o` (656), `aiin`·`d` (431), `otodal`·`sheky` (`-l she-`, 390), `teodar`·`otodal` (287), `y`·`l`·`k` (242). For four signs ring 4 holds more weakly (1,629 against 688.0, 15 of 200), for five and six not. The measure counts places in the text, not types, and it is carried by a few frequent runs, so the range of the null is wide; ring 3 has nothing in either direction.

The signs `d`·`y`·`d`·`as` are separate items on ring 4; on ring 1 the same stands as one item `dydas`.

**Boundaries of items as pairs of signs** (`seams_run.txt`, all text, 1,000 new orders): a boundary is the last sign of an item and the first sign of the neighbouring item. How many times the text writes such a pair as two neighbouring signs inside a word and how many times as a seam (the last sign of a word, the first sign of the next). Beside it stands how much would come out of the frequencies of single signs alone: for a seam the words ending in x times the words starting with y, divided by the number of words; inside a word the same with the left and right signs of all inner pairs. The ratio written / expected says whether the text binds those two signs together.

| ring | pairs in the text | written | from frequencies alone | ratio | ratio for new orders | orders with at least such a ratio |
|---|---|---|---|---|---|---|
| 1 | inside a word | 23,975 | 11,033 | 2.17 | 0.91 (0.28 to 2.47) | 3 of 1,000 |
| 4 | inside a word | 13,518 | 5,115 | 2.64 | 1.20 (0.21 to 2.94) | 4 of 1,000 |
| 3 | inside a word | 13,969 | 8,225 | 1.70 | 1.06 (0.28 to 2.56) | 86 of 1,000 |
| 1 | seam of two words | 9,129 | 8,718 | 1.05 | 0.99 (0.80 to 1.22) | 221 of 1,000 |
| 4 | seam of two words | 9,762 | 9,344 | 1.04 | 0.99 (0.70 to 1.38) | 299 of 1,000 |
| 3 | seam of two words | 10,548 | 11,481 | 0.92 | 1.00 (0.78 to 1.29) | 870 of 1,000 |

**Inside a word it is a link of pairs, on ring 1 and 4.** The text writes the pairs from the boundaries of ring 1 inside a word 2.17 times more often than the frequencies of single signs give, the pairs from the boundaries of ring 4 2.64 times. For ring 4 that was not visible by the simple count (13,518 against 10,128 for new orders, 232 of 1,000), because its boundaries are from infrequent signs. It is carried by the boundaries `d|y` (6,350) and `d|a` (3,625) in the group `d`·`y`·`d`·`as`; for ring 1 `o|k` 5,671, `o|l` 5,067, `a|r` 2,809, `o|r` 2,440, `o|d` 1,946, `l|k` 1,019, `sh|o` 918.

By parts of the text and by subsets of items (ratio; in brackets orders with at least such a ratio of 1,000):

| boundary inside a word | all | four pages | language A | language B |
|---|---|---|---|---|
| ring 1 | 2.17 (3) | 1.99 (2) | 2.37 (4) | 2.12 (7) |
| ring 1 without items of one sign | 1.84 (42) | 1.54 (84) | 2.08 (50) | 1.71 (56) |
| ring 1, only items of one sign | 1.99 (52) | 1.80 (60) | 2.05 (66) | 2.04 (57) |
| ring 4 | 2.64 (4) | 2.26 (3) | 2.10 (61) | 2.90 (4) |
| ring 4 without items of one sign | 1.59 (572) | 1.36 (606) | 0.68 (871) | 2.21 (249) |
| ring 4, only items of one sign | 2.56 (14) | 2.13 (16) | 1.52 (331) | 3.03 (4) |

Ring 1 holds in every part of the text. Ring 4 holds on four pages and in language B, weakly in language A (61 of 1,000), and only in items of one sign.

**A seam is not a link.** The boundaries of ring 4 the text writes as seams exactly as many times as the frequencies alone give: 9,762 against 9,344, ratio 1.04, 299 of 1,000 (four pages 1.04, language A 1.01, language B 1.06). That ring 4 stood out by the simple count (9,762 against 6,601 for new orders, 13 of 1,000) is done by where which signs stand on it: the signs with which words end (`y`, `r`, `l`, `n`) stand on it before the signs with which words begin (`o`, `d`) more often than with another order of items. The expectation from frequencies alone is 9,344 against 6,675 for new orders, 30 of 1,000 (four pages 42, language A 13, language B 50). On ring 1 it is the other way round: 8,718 against 12,642, more has 996 of 1,000 orders. The boundaries of ring 4 written as a seam: `y|o` 2,503, `y|d` 1,445, `r|o` 1,299, `l|o` 996, `y|l` 821, `y|t` 668, `l|sh` 618, `n|d` 445.

Two items further there is no link inside a word (ring 1 ratio 0.41, ring 4 0.88). Backwards (the last sign of an item and the first sign of the item before it) for ring 1 neither (0.66); for ring 4 the ratio is 2.05, 39 of 1,000.

## What it says

> ?? A hypothesis of the wheel agent, RemoteFox did not approve it: words with a glued glyph at the front (`lsheody`, `ykshedy`, `ypchey`; "cracks") are not a word with an extra letter, but a window on ring 1 begun one sign earlier, so it took the end of the neighbouring item. The one-sign items of ring 1 (`d`, `o`, `l`, `k`, `s`, `y`, `a`, `r`) would then not be separate pieces, but signs that the window runs across.

The end `-edy` is not explained by this: `e`, `d`, `y` are nowhere neighbours on ring 1.

The wheel agent's hypothesis "ring 4 carries a seam" did not pass the check against the frequencies of signs: the text writes the boundaries of ring 4 as seams as many times as the frequencies of word endings and starts give.

**Limits:**

- The measure is weak. A planted check: 133 words from windows across the boundaries of a secret order, added to the text, raise the secret order only to z 1.6 (the drawn one stays at 2.4 to 2.9 meanwhile). Short windows can be read even with another order (`o` before an item in `r` comes out often), and that is why the range of the null is wide.
- It is carried by few neighbourhoods; `o` · `rkedam` alone gives 66 types.
- A probe outside the repo (the wheel agent 16 Nov): after merging the strongest neighbourhoods of ring 1 into one item the number of types written only across a boundary weakens (all text, 200 orders): as drawn 362 against 233.1, 0 of 200; without `o`·`rkedam` 305 against 220.0, 2 of 200; without `sh`·`ofol` in addition 270 against 207.9, 4 of 200; without `shkeal`·`dydas` in addition 235 against 188.5, 15 of 200; without `okal`·`okal` and `dal`·`karody` in addition 176 against 145.2, 33 of 200. It holds after removing two neighbourhoods, after three already weakly.
- Ordinary text rolled into a circle stands above its own shuffling too: 40 sections, mean z 0.6, median 0.6, five above 2, one above 3 (3.4). Ring 1 has by the same measure 3.9 (with 40 orders), i.e. the most of 41, not by an order of magnitude. It may therefore say only "ring 1 is read across the boundaries of items as a continuous text, more than an ordinary section of text", not a mechanism.
- Between neighbouring words of a line there is no linkage along a ring (a probe outside the repo: the second word does not take a piece from the item right after the item of the first more often than with a shuffled order). The gaps of ring 1 do not lie above special signs of the row more often than with a turn of the row.
- Only one and two windows, only windows up to ten signs, only one ring at a time. It does not determine the position of the second window.
- The link of pairs inside a word is carried by a few boundaries with a very frequent pair, because the measure counts places in the text (a probe outside the repo, the wheel agent 16 Nov: the most frequent boundaries merged into one item so that the pair stops being a boundary; the ratio written / expected and orders with at least such a ratio of 1,000). Ring 4: as drawn 2.64 (4); without `d|y` 1.89 (85); without `d|y` and `d|as` 1.28 (396); without three 1.02 (498). For ring 4 it therefore stands entirely on the group `d`·`y`·`d`·`as`, i.e. on `dy` and `da`, and it is not a property of the whole ring. Ring 1: as drawn 2.17 (3); without `o|k` 1.92 (5); without `o|k` and `o|l` 1.63 (31); without three (`a|r`) 1.39 (105); without five 1.22 (190). For ring 1 it is carried by the separate items `o` and `a` before `k`, `l`, `r`, `d` (`ok`, `ol`, `ar`, `or`, `od` are the most frequent pairs of the text at all); it holds after removing two boundaries, after three not.
- The link does not reach three signs across a boundary (a probe outside the repo, the wheel agent 16 Nov): the text writes triples of signs across a boundary below what the pairs give, and against a shuffled order it does not stand out (ring 1 57 of 1,000, ring 4 850 of 1,000; `dyd` 18 times against 2,305 expected from the pairs).

**Files:** `count_run.txt` (counts by texts and rings), `looks_run.txt` (direction of reading, one-sign items), `borders_ring1_run.txt` (neighbourhoods of ring 1 and the words that need them), `plant_run.txt` (planted check), `text_run.txt` (ordinary text as a circle).
