# f66r.51: one beak sets a letter, the other three write a word

22 December 2026. The model fails. The idea is RemoteFox's (chat, 22 December 2026): set one beak to the cleartext, copy the remaining three into one word, perhaps go on to the next quadrant. The fixed role of each beak and the turn of the rings by line are the agent's additions.

## Model 6

`models/f66r_51_four_beaks.py`. Ring 2 has the row of seventeen four times and a beak `v` in every quarter. The hand turns it to a letter. The next three beaks write the beginning, the middle and the end of the items they point at:

`o|kee|y`, `d|ke|dar`, `qo|k|ar`, `d||aiin`

Every item is cut in the same way, so there is no choice per word. The rings stand still against each other for one line. One word is one letter. Three modes: the same quarter for the whole line, the next quarter for every word, any quarter. Where the 17 words of a quarter differ, the model reads its letters back, and it finds a planted line whole.

## What it does

The best lines look tempting. With the same quarter it reads f66r.54 as

`qokeeody`=3 `qokeody`=4 `qokeody`=4 [`qokar`] [`sheky`] `qokeeody`=3 [`okedy`] [`kodary`]

(in brackets: not written). A word written twice would be a doubled letter. On f66r.51 it writes only `okedy`, twice.

Words written with the best setting for each line, 67 lines of f85r1 and f66r:

| mode | ring as drawn | items dealt | words mixed between the lines of the page |
|---|---|---|---|
| same quarter | 158 of 634 | 151.6, 16 of 200 reach it | 149.1, 1 of 200 |
| next quarter | 143 | 143.1, 116 of 200 | 147.4, 183 of 200 |
| any quarter | 189 | 183.3, 13 of 200 | 183.2, 9 of 200 |
| same quarter, a repeated word counted once | 143 of 616 | 138.4, 31 of 200 | 142.5, 103 of 200 |

Items are dealt only among places of items with as many signs. A first control that dealt all items freely gave 144.5 for the same quarter and only 1 of 300 reached 158; it put single marks in wide places, so it measured the make-up of the wheel and not the order. The rest of the gain comes from words repeated in a line.

## Where it breaks

Half of the words, 318 of 634, cannot be written with any setting.

- `qokedy` and `qokeedy`: the beginning `qo` stands only in `qokar` and the end `dy` only in `dshdy`. Both are on ring 1, about 20 places of the row apart, and two beaks are 17 or 34 places apart.
- `chdy`, `chor`, `okchy`: no item has `ch` as its middle without `e` after it.
- `oraiin`, `dair`, `sair`: no item ends in `raiin` or `air`.

**Condition:** on the even grid of places, `qo` and `dy` cannot both be copied from ring 1 at one setting of the disc. At the drawn angles two neighbouring beaks can just reach both, in windows of about 2 degrees, but then the beak of the end stands before the beak of the beginning. So either the disc moves between the pieces of one word, or one of the two is not copied under a beak.

**A second condition, from counting:** with one setting per word and the rings at rest there are at most 68 different words. f85r1 alone has 238, so the rings would have to move against each other within a page.

## Three other ways to use the beaks

`models/f66r_51_beak_variants.py`, 22 December 2026. The beaks stand at their drawn angles (80 to 95 degrees apart), and what repeats in a line counts once. All three fail as well.

- **Marks outside:** a first `q` and a last `dy` are marks that no beak writes; the beaks write the rest.
- **Across the space:** one setting writes the end of a word and the beginning and middle of the next. This would explain why the ending of a word has a say in the `q` of the next. `dshdy` and `qokar` can stand under two neighbouring beaks.
- **Three letters:** the disc is set again before every piece, and each beak sees only its own quarter of one ring, the same for the whole page.

Share of what is to be written, with the best setting (of the line; for three letters, of the page):

| | wheel as drawn | items dealt | words mixed between lines |
|---|---|---|---|
| whole word (model 6, drawn beaks) | 0.213 | 0.209, 18 of 60 reach it | 0.215, 36 of 60 |
| marks outside | 0.267 | 0.273, 50 of 60 | 0.273, 52 of 60 |
| across the space | 0.245 | 0.244, 29 of 60 | 0.236, 3 of 60 |
| three letters | 0.177 | 0.210, 60 of 60 | does not apply |

Across the space, the text itself is not random (3 of 60): that is the known seam between words. The drawn wheel writes it no better than a dealt one.

With three letters the drawn wheel does worse than every dealt one. A quarter of the drawn wheel shows fewer of the needed pieces. Why has not been tested; like items stand side by side on it (`okal okal`, `daiin aiin`), which would do this.

**Condition:** taking the pieces of a word at fixed distances, one under each beak, does not explain the text better than a wheel with its items dealt. This holds for one setting per word, for one setting across the space, and for a quarter per beak. Limits: two pages, one fixed cut of the items (before the first tall sign, bench, `ch` or `sh`, and after the `e` that follow), rings turned by whole places of the row.

What this does not test: a beak that points at a single sign instead of at a piece of an item.
