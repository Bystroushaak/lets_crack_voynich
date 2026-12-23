# Earlier results that limit the next model

A short selection. Codes refer to [the list of measured results](https://voynich.rfox.eu/) of the larger project, where each has its script and output.
Most were measured before 21 December 2026, when item 23 of ring 3 was still read `kedar`. It is `tedar`. The verdicts below have not been recomputed.

| code | what was tried | outcome |
|---|---|---|
| I579, I580, I585 | one plaintext letter per written unit | needs 4 to 6 letters per word and repeats that Latin does not have |
| I586 to I603 | a reading slit at 17.5 degrees | does not hold; a shift of 0.2 degrees halves the coverage |
| I349, I377 | pieces taken at exact angles along a thread from the centre | the procedure cannot rest on exact angles; the reader failed |
| I403 | start of an item on ring 1 or 3, one sign of the row, end of an item on ring 4 | failed |
| I608 | words composed of two pieces, rings 1 and 2 against 3 and 4, to within 15 degrees | fails the controls; the wheel has no front piece for `edy`, `eedy`, `ain`, `ckh`, `cth` |
| I632 | neighbouring words that differ in one sign, taken from different rings at one angle | refuted for pieces of two or more signs in language B; the single-sign form could not be evaluated |
| I633 | the same, stepping along one ring | refuted for pieces of two or more signs; single `k` to `t` on ring 4 not tested |
| I327 | windows on ring 1 that ignore where an item ends | write more words across neighbouring items than with the items in another order; weak |
| I347 | what follows a joint inside a word | after `l` almost the same as after `l` at the end of a word; after `y` the opposite |
| I374 | words with `l` in the middle | they are two words written without a space |
| I375 | a space after a completed item of the wheel | does not hold |
| I394 | words near each other | more often share the tall sign and the number of `e` after it; the stretch changes slowly and breaks at a paragraph |
| I536 | `y` at the end of a word before `qo` | not made by uncertain or lost spaces |
| I188 | longer pieces of the wheel in the text | fit no better than random words of the book |
| I317, I318 | `ch` from pieces of rings 1, 3 and 4 | not supplied after a tall sign; with item beginnings of ring 3 only `ch` inside a word and `-edy`, `-eedy` remain |
| I353 | one fixed cut per item, word = front + ending | not many more words than with random cuts; weak no |
| I354 | first `q`, any `ch` and last `dy` as marks outside a piece of the wheel | without them a word is one run of one item almost twice as often; weak yes |
| I365 | `-edy` as a prefix + `d` of ring 4 + `y` | the wheel does not prefer it; weak no |
| I253, I426 | `q` at the start of a word as a rule from `qokar`, `qok-` as one fixed place | does not hold |
| I439, I646 | the pair `y` then `q` across a space | in the text, and one-way; no tested rule with a state writes it as strongly |
| I605 | `sh` at the start of a word | raises `qo` in the next word |
| I614, I624, I625 | copying under the four beaks of ring 2: at one setting; up to the end of an item; with the discs turned by page, paragraph or line | failed on language B |
| I647, I648 | the two models for f85r1.5 | failed, see [f85r1_5_models.md](f85r1_5_models.md) |
| I649, I650 | read on after `l`; `l` before `k` | failed; a description, see [f66r_70_model.md](f66r_70_model.md) |
| I651 | words in the order of the items of ring 3 | does not hold, see [f66r_50_item_order.md](f66r_50_item_order.md) |
| I652 | the beginning of an item closed with `d y` | failed, see [f85r1_22_model.md](f85r1_22_model.md) |
| I653 | `q` as the place where the hand starts again | failed as a rule, see [f66r_51_model.md](f66r_51_model.md) |
| I654 | one beak sets a letter, three write a word | failed, see [f66r_51_four_beaks.md](f66r_51_four_beaks.md) |
| I656 | a word broken by the line end; the state behind `q` passed to the next line | failed, see [f85r1_19_model.md](f85r1_19_model.md) |
| I664 | front and back of a word as one frame that slides around the core | does not hold, see [f66r_80_frames.md](f66r_80_frames.md) |
| I665 | an inner disc that goes on one way after every word; a hand that turns and moves as little as possible | failed, see [f66r_54_physical_model.md](f66r_54_physical_model.md) |
| I666 | front from ring 1, middle from ring 3, ending from ring 4 under one finger | not shown, see [f85r1_19_three_touches.md](f85r1_19_three_touches.md) |
| I666 | one position of rings 3 and 4 for a page or for the book, only the finger moves | dealt wheels do as well; no setting by page, see [f66r_ring_position.md](f66r_ring_position.md) |
| I666 | rings 3 and 4 tied beak over beak, middle and ending on one ray | not shown, see [f57v_beaks.md](f57v_beaks.md) |
| I667 | inscriptions found from the text, one letter on every ring, one table for language B | failed, see [f57v_rings_from_text.md](f57v_rings_from_text.md) |
| I668 | one setting for a whole word, rings set anew by page or paragraph | does not hold, see [page_settings.md](page_settings.md) |
| I669 | the extra sign before the first word of a line as a setting | not shown, see [line_mark.md](line_mark.md) |
| I670 | the first sign of a line as a step along the row from the one above | failed, see [line_below.md](line_below.md) |
| I671 | the letter as the move of the wheel, the core as its place | undecided, see [core_as_move.md](core_as_move.md) |
| (no code yet) | the same letters after every ending, counted from another place | undecided, see [same_letters.md](same_letters.md) |

Conditions on any new model:

- It must be reversible before it is scored.
- It must not depend on the spaces being given: I588 works with them, I590 collapses without them.
- Two different inputs that give the same writing and leave the wheel in the same state refute it.
- All places of one row sign carry the same letter.
- A person with a pen must be able to do it: few steps per sign, no arithmetic, no angles finer than about half a place of the row.
- The ending of a line does not act on the `q` of the next. This does not mean that lines start from the same state: by RemoteFox they do not, the setting changes.
- The run of `e` is copied together with the ending, not with the tall sign.
- Two pieces, one from ring 1 and one from ring 3 or 4, are too few for `qokedy` and `otchdy`; the missing sign stands in the middle.
- Rings 3 and 4 must not both turn freely: then any order of the items does as well as the drawn one.
- A front alone cannot carry a letter: `ok` stands at six places of ring 1. A letter may not move one ring and leave the other parts of the word as they were.
- The inscriptions of f57v may belong to another configuration (RemoteFox, 23 December 2026); a test against dealt wheels then judges the inscriptions, not the procedure.
- The parts of a word are not chosen one by one from fixed tables.
- One table of pieces, bound in one way, for the whole of language B.
- The first word of a line, and no other word, avoids the first sign of the word above it; `s` is the exception.
- This avoidance is a step of the line: behind a drawing, at a margin of its own, the sign above is avoided much less, if at all ([margin.md](margin.md)).
- What a word tells about the next one lies in its last two signs. A one-way flow of words is no evidence for a turning wheel: the seam alone makes it.
