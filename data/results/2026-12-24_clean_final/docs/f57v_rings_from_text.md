# Rings whose inscriptions come from the text

23 December 2026. Model 13. The simplest form fails: one letter on every ring, three letters a word, one table of pieces for the whole of language B.

## Why

RemoteFox, 23 December 2026: f57v is a drawing of the same procedure in another configuration, not the one the text was written with. And: perhaps the first part is copied from ring 1, the second from ring 3, the last from ring 4.

If so, all comparisons of the drawn wheel with dealt wheels in this folder ([f66r_54_physical_model.md](f66r_54_physical_model.md), [f85r1_19_three_touches.md](f85r1_19_three_touches.md), [f66r_ring_position.md](f66r_ring_position.md), [f57v_beaks.md](f57v_beaks.md)) speak about the inscriptions of f57v only, not about the way the wheel is used.

## Model

`models/f66r_rings_from_text.py`. A word is one piece from every ring, in the order of the rings; a piece may be empty. Every ring has a limited number of places, no two alike, and turns by itself. The pieces are found by likelihood from all cuts of all words. The writer joins the pieces, the reader takes the most usual way back.

`counts_rings_from_text.py` learns the rings on every second leaf (11603 words) and tries them on the other leaves (10944) and on f85r1 and f66r (632). Wheels with one to four rings have the same number of places in all; one ring means a list of whole words. A word the rings cannot write is paid by a plain table of which sign follows which.

## Result

Bits a word on text not learned from, 72 places in all, in brackets the share of words the rings write:

| text | 1 ring | 2 rings | 3 rings | 4 rings |
|---|---|---|---|---|
| **manuscript, other leaves** | **11.74** (0.43) | 11.92 (0.72) | 12.08 (0.83) | 12.26 (0.87) |
| **manuscript, f85r1 and f66r** | 13.14 (0.31) | 13.15 (0.65) | 13.12 (0.80) | 13.34 (0.84) |
| planted, 2 rings turned at random | 10.15 (0.44) | **8.92** (1.00) | 9.47 (0.96) | 9.74 (0.97) |
| planted, 3 rings turned at random | 11.26 (0.37) | 10.80 (0.81) | **10.17** (1.00) | 10.52 (0.99) |
| planted, Latin, 3 letters a word | 13.06 (0.19) | 12.56 (0.62) | **11.62** (1.00) | 11.85 (0.99) |

With 48 and 120 places the order is the same on the other leaves. In planted texts the right number of rings is cheapest whenever they have the places they need. In the manuscript no number of rings beats a list of whole words.

The rings found, three with 24 places, the commonest pieces:

| ring | pieces |
|---|---|
| first | none 0.20, `qok` 0.12, `ok` 0.07, `ot` 0.07, `che` 0.06, `ch` 0.06, `d` 0.05, `she` 0.04, `qot` 0.04, `l` 0.03, `sh` 0.03 |
| second | none 0.61, `e` 0.10, `ee` 0.06, `ckh`, `d`, `al`, `ch`, `p`, `che` 0.01 to 0.02 |
| third | `y` 0.17, `dy` 0.11, `aiin` 0.10, `ol` 0.08, `ar` 0.07, `ain` 0.06, `al` 0.06, `eedy` 0.05 |

These 72 pieces write 83 % of the words of leaves they were not learned from. That alone says little: the planted texts show that a wheel of the right kind writes all of them.

**Condition:** the parts of a word are not chosen one by one, each by its own letter from a fixed table. They depend on one another far more than three letters of Latin in a row do, and whole words come back too often: a list of 72 words covers 0.43 of the manuscript and 0.19 of the Latin with three letters a word.

Not ruled out: another table on every page or leaf, several pieces for one letter, rings whose order changes from word to word, one setting that decides several parts at once. Limits: spaces taken as given; pieces of at most six signs; the learner gets stuck on wheels with only three pieces a ring.

## Hypothesis for the next model (untested)

One setting decides more than one part. RemoteFox's third direction has this: one beak is set to the letter and pieces are copied at the three others. Then a list of the settings used on a page must be short, and the parts of a word must tell each other within a page more than they do in language B as a whole.
