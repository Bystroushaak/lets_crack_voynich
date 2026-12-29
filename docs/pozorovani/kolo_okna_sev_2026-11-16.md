# Windows across a ring and neighbouring items as pairs of signs (16 Nov 2026)

We keep asking the same thing: how is the f57v wheel used in practice. Today two things hold weakly: words written by a window across the boundary of items on ring 1, and the fact that the standalone `o` and `a` on ring 1 and the group `d`·`y`·`d`·`as` on ring 4 stand so that, with their neighbour, they give the most frequent pairs of signs in the text. The position of the wheel and the seam did not come out.

The write-up is by the wheel agent. The text is four pages in RemoteFox's reading (f66r, f58r, f49v, f85r1) and the rest of the manuscript in the ZL transcription by languages A and B, 34,214 words in total; a bench gallows is read as a bare gallows. It is compared with the same ring whose items stand in a different order, and with what the frequencies of the signs alone give.

## 1. A window does not look at the end of an item

A window is a continuous run of signs along the ring between two threads. So far we always cut a piece of a word from a single item; a window may take the end of one item and the beginning of the neighbouring one. What it reads then depends on which items are adjacent.

On ring 1 it looks like this:

| neighbours on ring 1 | window across the boundary | words that need it |
|---|---|---|
| `o` · `rkedam` | `or` | `chor`, `shor`, `dor`, `cheor`, `tor`, `kor` |
| `l` · `shkeal` | `lsh` | `lshey`, `lsheey`, `lshy`, `lshed` |
| `o` · `l` · `shkeal` | `olsh` | `olshey`, `olsheey`, `olshy` |
| `d` · `o` · `l` · `shkeal` | `dolsh` | `dolshy`, `dolsheey`, `dolshed` |
| `k` · `sher` | `ksh` | `kshy`, `kshey`, `kshedy`, `ksheody` |
| `o` · `k` · `sher` | `oksh` | `okshy`, `okshey`, `okshedy` |

The windows `lsh-`, `olsh-` and `dolsh-` end at the same place, after the `sh` of the item `shkeal`, and start one, two and three signs earlier. The same holds for `ksh-` and `oksh-` before `sher`. A word with a sign stuck on at the front looks here like the same window, only started earlier.

Ring 1 reads like this in one direction only, the one in which its items are written; backwards it gives nothing.

| | word types written only across the boundary | other item orders (200) | orders with at least as many |
|---|---|---|---|
| ring 1, all text | 362 | 233.1 (136 to 331) | 0 of 200 |
| ring 1, four pages | 45 | 24.2 (6 to 42) | 0 of 200 |
| ring 1, language A | 187 | 112.5 (57 to 198) | 1 of 200 |
| ring 1, language B | 232 | 148.2 (85 to 234) | 1 of 200 |
| ring 1 read backwards | 190 | 227.7 (117 to 382) | 160 of 200 |
| ring 3, all text | 279 | 231.7 | 33 of 200 |

Ring 4 does not stand out by this measure (132 against 141.7). The rest: [ring_windows](../../data/results/2026-11-16_ring_windows/README.md), [I327](../../data/results/2026-11-16_ring_windows/README.md).

## 2. Neighbouring items give pairs that the text writes inside a word

The boundary of two neighbouring items is a pair of signs: the last sign of one item and the first sign of the next. We ask whether the text writes that pair inside a word more often than would follow from how frequent the two signs are each on its own.

**Ring 1.** The standalone items `o` and `a` stand before items that begin with `k`, `l`, `r`, `d`: `o`·`k`, `o`·`l`, `a`·`r`, `o`·`rkedam`, `o`·`d`. Together they give `ok` (5,671× inside a word), `ol` (5,067×), `ar` (2,809×), `or` (2,440×), `od` (1,946×), that is, the most frequent pairs of the text of all.

**Ring 4.** This holds for one place: the group of standalone items `d` · `y` · `d` · `as`. Its boundaries give `dy` (6,350× inside a word) and `da` (3,625×). On ring 1 the same stands as a single item `dydas`; what is one word there is spelled out sign by sign on ring 4.

| boundary inside a word, all text | text writes | from the frequencies of the signs alone | ratio | the same ratio with a different item order | orders with at least that (of 1,000) |
|---|---|---|---|---|---|
| ring 1 | 23,975 | 11,033 | 2.17 | 0.91 (0.28 to 2.47) | 3 |
| ring 4 | 13,518 | 5,115 | 2.64 | 1.20 (0.21 to 2.94) | 4 |
| ring 3 | 13,969 | 8,225 | 1.70 | 1.06 (0.28 to 2.56) | 86 |

Ring 1 holds in every part of the text separately (ratio 1.99 on the four pages, 2.37 in language A, 2.12 in language B; 2, 4 and 7 of 1,000). Ring 4 holds on the four pages and in language B (2.26 and 2.90; 3 and 4 of 1,000), in language A weakly (2.10; 61 of 1,000). Two items further on, nothing.

How much of this rests on a few boundaries is shown by a probe outside the repo (wheel agent, 16 Nov): the most frequent boundary is merged into a single item, so the pair stops being a boundary.

| | as drawn | without the most frequent boundary | without two | without three |
|---|---|---|---|---|
| ring 1 (successively without `ok`, `ol`, `ar`) | 2.17 (3 of 1,000) | 1.92 (5) | 1.63 (31) | 1.39 (105) |
| ring 4 (successively without `dy`, `da` and a third) | 2.64 (4 of 1,000) | 1.89 (85) | 1.28 (396) | 1.02 (498) |

For ring 1 it holds after removing two boundaries, after three it no longer does. For ring 4 it rests entirely on `dy` and `da`. The rest: [ring_windows](../../data/results/2026-11-16_ring_windows/README.md), [I328](../../data/results/2026-11-16_ring_windows/README.md).

## 3. What did not come out: the seam on ring 4

The claim tested: the boundary of the items of ring 4 is the seam of two words, that is, a word ends with the last sign of one item and the next begins with the first sign of the neighbouring one (`-y o-` 2,503×, `-y d-` 1,445×, `-r o-` 1,299×, `-l o-` 996×, `-n d-` 445×). Against a different item order this stood out (9,762 against 6,601, 13 of 1,000).

The check against the frequencies of the signs did not confirm it. The text writes these seams 9,762 times; from how many words end in the given sign and how many begin with the other one alone, 9,344 comes out. Ratio 1.04, with a different item order 0.99 (0.70 to 1.38), at least that many in 299 of 1,000.

A narrower thing remains: on ring 4 the signs with which words end (`y`, `r`, `l`, `n`) stand before the signs with which words begin (`o`, `d`) more often than with a different item order (30 of 1,000). On ring 1 it is the other way round (more in 996 of 1,000). This is a property of where which signs stand on the ring; it does not follow that the text composes seams according to ring 4.

## 4. What did not come out: the position of ring 4 against ring 3

The rule tested: a thread stands on the boundary of two items of ring 4, the preceding word ends with the sign before the thread, and the next word begins with the two signs that ring 3 has from the same thread onward. Over all 360 turns, one writes the most kinds of seam: the thread at angle a of ring 4 stands on ring 3 at angle a + 66.15°.

That peak is a property of the drawing, not of the text. At that turn the largest number of ring 4 boundaries lie on the drawing above the same sign of ring 3: `y`·`d` above `dal`, `sheky`·`oteeody` above `otey`, `aiin`·`d` above `dar` (the end of `dkedar`), `teodar`·`otodal` above `otal`, `l`·`o` above `okeeod`, `y`·`t` above `tchor`. The drawing thus offers 12 kinds of seam (average over the turns 3.7); at least 12 occurs in 16 of 500 wheels with items dealt anew, and that after a search over 360 turns.

The text writes 2,808 places from the offer. From the frequencies of word endings and of the beginnings of the next words alone, 2,790 comes out. Ratio 1.006: the text does not write these seams more often than it would without the wheel.

| seam | text writes | from the frequencies alone |
|---|---|---|
| `-y da-` | 938 | 847.1 |
| `-y ot-` | 775 | 761.4 |
| `-n da-` | 290 | 345.2 |
| `-r ot-` | 287 | 277.8 |
| `-l ok-` | 283 | 317.1 |

The rest: [seam_thread](../../data/results/2026-11-16_seam_thread/README.md), [I329](../../data/results/2026-11-16_seam_thread/README.md).

## 5. What this does not say

- **Windows are a weak measure.** When 133 words from windows across the boundaries of a secret order are added to the text, the secret order rises only to z 1.6.
- **Ordinary text rolled into a circle stands out too.** Of 40 sections the highest has z 3.4, ring 1 the same measure 3.9. It is at most the highest of 41, not an order of magnitude.
- **Few adjacencies carry the windows** (probe outside the repo, wheel agent, 16 Nov). After merging the strongest adjacencies into a single item: as drawn 362 against 233.1 (0 of 200); without `o`·`rkedam` 305 against 220.0 (2 of 200); additionally without `sh`·`ofol` 270 against 207.9 (4 of 200); additionally without `shkeal`·`dydas` 235 against 188.5 (15 of 200); additionally without `okal`·`okal` and `dal`·`karody` 176 against 145.2 (33 of 200). It holds after removing two adjacencies, after three only weakly.
- **A pair inside a word is carried by a few boundaries** (table in section 2). For ring 4 it is one group of items, not a property of the ring.
- **The linkage across a boundary does not reach three signs** (probe outside the repo, wheel agent, 16 Nov). The text writes triples of signs across a boundary below what the pairs give, and against a different order they do not stand out (ring 1 57 of 1,000, ring 4 850 of 1,000; `dyd` 18 times against 2,305 expected from the pairs).
- **Runs of three signs across a word space** (the earlier "the window of ring 1 does not run across a space, on ring 4 it does") have not been checked against the frequencies of individual signs.
- **The ending `-edy` explains none of this:** `e`, `d`, `y` are nowhere adjacent on ring 1.
- **We do not know the position of any ring.** The check of the position against frequencies is computed for two signs and all text.

## 6. The wheel agent's hypotheses

RemoteFox did not approve them.

> ?? A glyph stuck on at the front is a window started one sign earlier. `lsheody`, `ykshedy`, `ypchey` are not a word with an extra letter, but a window on ring 1 that took the end of the neighbouring item as well. Items of one sign (`d`, `o`, `l`, `k`, `s`, `y`, `a`, `r`) would then not be standalone pieces, but signs across which the window runs.

On the stuck-on letters, RemoteFox, 10 Nov: "cracks; yeah, but why. nobody sticks a letter into the ciphertext just for fun".

Two other hypotheses of today failed the check against the frequencies of signs: "ring 4 carries a seam, that is, the transition from the end of a word to the beginning of the next" (section 3) and "ring 3 is turned against ring 4 by 66.15°" (section 4).

## 7. Where it is

- Windows and item boundaries: [data/results/2026-11-16_ring_windows](../../data/results/2026-11-16_ring_windows/README.md), script `scripts/analysis/kolo/ring_windows.py`, component `scripts/box/wheel/windows.py`.
- Position of rings 3 and 4: [data/results/2026-11-16_seam_thread](../../data/results/2026-11-16_seam_thread/README.md), script `scripts/analysis/kolo/seam_thread.py`, component `scripts/box/wheel/blocks.py`.
- Facts I327, I328 and I329 in [FAKTA](../FACTS.md).
