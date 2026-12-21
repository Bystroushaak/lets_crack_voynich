# Peeling the envelope

The page is generated from [`loupani_obalky_teorie.toml`](loupani_obalky_teorie.toml) and [`loupani_obalky_todo.toml`](loupani_obalky_todo.toml) by the script `scripts/tools/loupani_obalky.py` (the site build runs it too); the pictures are drawn by `scripts/figures/thread_word_figure.py` from the `kolo` blocks in those files. Only the toml is changed by hand.

An overview of peeling the outer layer of the cipher: what we claim, on a concrete word and wheel, and what we are going to verify. State as of the morning of 8 Nov 2026. The section What we are doing summarizes his brief in our own words; for the theories his words are in boxes verbatim with time and place; everything else is a summary and interpretation by the agents (Opus, Fable) and is marked as such. Words and items in the wheel alphabet, rings r1 to r4 from the outside in, r2 = the row of seventeen, center = the eight inscriptions in the middle.

## What we are doing

*A summary of his brief of 7 and 8 Nov, not a quotation.*

We are cracking the text and reverse engineering the procedure step by step backwards. We match the ciphertext to places on the wheel and look in it for the pattern of the last step or two. We get to the earlier steps and finally to the plaintext only afterwards: until we peel off the envelope, going a level lower is impossible. The letter, the key and the copies of the row are the bottom layer and are not assumed. We are looking for the algorithm of the last layer, i.e. a step or two that the scribe does with the wheel before copying and during it. It is about how the disc is turned, where the thread stands, which ring he copies from and what piece (the left part of the item up to the thread, the right from the thread, one sign, the whole item). Ideally to answer as many as possible of the questions why he cuts off the left part here, why the right, and why only one sign; we do not have to answer everything. A proposed step (turn somehow, put the thread somewhere) must hold unchanged one line lower too. It is not the whole algorithm, only the last layer. We want anomalies: a place where the cipher does something odd only there and not elsewhere gives away information. So we ask why it happened, form a hypothesis of how it happens, and measure whether it holds on other pieces of text. Refuting hypotheses is fine, but by itself it is not enough, a new one must come every time. That something does not fit mainly means that the model is not detailed enough yet. The wheel is a complicated thing and there will certainly be more steps of the copying. The page is a summary by Fable and Opus: what we are doing, what theories we have, where we stand and what comes next. At the theories and the verifications there are small wheels on which the operation on a concrete word is visible in red: the turn, the beaks, the thread and what is copied from where.

## Where we stand

*A summary by the agents (Opus and Fable, 8 Nov morning), not his words.*

- The envelope with the thread is computed for the whole manuscript: every word decomposed into pieces under the thread with all turns of the disc (I296 to I298, `data/results/2026-11-08_thread_envelope/`). With one rotating disc and one thread per word the form I290 holds in only one place (f66r l. 5), one line lower it does not.
- Why left and why right: the first piece of a word tends to be the beginning of an item, the last its end. It is a property of the items of the wheel, not of the thread. Single-sign pieces are more than half of the pieces of the simplest solutions, but that is a description, not a rule.
- The blind spot was a word from two positions of the thread, because nothing binds the second position. He decided it (10:09 and 10:10): two threads are the same thing as turning a ring, all four discs turn, or three.
- With four discs almost every word goes from one position, even its anomaly `ltsholy`. The word thereby almost determines where the thread stood on each disc. The algorithm of the last layer is therefore in how the discs are turned between words and by what the scribe takes the cut. That is being searched for now (brief four discs).
- The method from 10:32 (his words): an anomaly is a lead, the output of a test are the words that the step writes and those it does not, where it breaks and a new hypothesis. Spaces are uncertain and long words tend to be two merged (10:38, 10:44); it is measured only on his pages (10:58).
- 9 Nov (Opus): the bench (`cth`, `ckh`, `cph`, `ct`, `ck`) is from now on one sign that the wheel does not have, and the words with it are cracks (on his eight pages 157, L26). `cfh` stands in the center of `ocfhor`. The numbers from the envelope and the thread up to 9 Nov (L01, L05 to L09, I296 to I298, four discs) counted the words with a bench as writable. L26 and L27 are recomputed.
- 9 Nov (Opus): the f66r column does not set the beak at the start of a line (L28). The turn of ring 1 against r3 and r4 changes at every word on f66r (L29). Both hold for the cuts `wlr`.
- 9 Nov (Opus): not even with three parts can you read the state from the text, and the column does not set the beak even there (L30, L28). A carried state would show up as a repetition and a shared piece of neighboring words. The manuscript has neither above the shuffled words. The babble of l. 5 is a demonstration, not a rule of the page. A home of the line, from which one writes and to which the disc returns after an excursion, is on neither f66r nor f58r (L30).
- 13 Nov (Fable): a forward run on today's tools through the pool. The family "the letter sets the mark of its disc to a sign of the row, the mark cuts a piece" (two rotating discs, 4.2 million procedures and their growth): no procedure writes the words and at the same time it cannot be read in one way, marks at drawn angles give the same; a position carried to the next word or a seam from one setting does not hold the text (`data/results/2026-11-13_dial_sieve/`, `data/results/2026-11-13_dial_seam/`).
- 14 Nov (Fable): the first line of a paragraph is the finest-grained against the wheel, not the most solid (L31); the first lines are not a copy of a section of a ring (L32); a bench as the place where the quadrant or disc changes does not come out in the family of two discs (L33). Two cracks remain: the first line of a paragraph takes a gallows from place 9 of the row (`p`/`f`) even inside a bench, and the sections between benches hold one quadrant worse than the sections between drawn places.

## How to read the pictures

On the left the wheel from above. The rings are arcs of their glyphs in the turn of their disc, the discs colored underneath (the beige one stands, the others turn). The beak of a rotating disc is a triangle on its start line, dashed its drawn position, the arrow along the circumference shows the turn. The thread is a red line from the center, the light red wedge is the range of the thread in which the pieces under it lie. The copied glyphs are colored (for two words each in its own color).

On the right for every position of the thread a strip: the rings unrolled around the thread (±13°) as they stand after the turn, items as rectangles, the thread vertical. The copied glyphs colored, the glyph over which the thread runs in a dashed box (even if it is not copied). Under the strips the word decomposed into pieces, an arrow from each piece on the wheel into the word, under the piece the ring, the item and the cut (whole, left part up to the thread, right part from the thread, one sign, interior).

The setting is read as with the wheel in hand: the beak on a sign, the thread over a sign. The title and the legend say at which place of the row the beak of each rotating disc points ("beak at 170 q4" = at sign 170 in quadrant 4) and which glyph of r1 stands above it; the disc that carries the row is set by the start of the row (o q1) to the glyph of r1. At the strips the turned ring has ▲ and the sign at which the beak of its disc points (≈ = not at the center of the sign). Above the strip is what the thread runs over: the place of the row and the glyph of each ring under it. Where the beak or the thread does not stand at the center of a sign, it is said in fractions of a place: "a quarter place toward 171 q4" (by a quarter step from the center of the sign toward the neighboring one), "at the edge toward …" (still on the sign, at its edge), "between … and …" (in the gap between two signs). The angle in degrees (the turn of the disc against r1 clockwise) is only in small print in brackets in the legend. Where the turn is "auto", the tool chose it: it turned every disc so that the middle of the interval of its piece lies under the thread, so the beak need not stand at the center of a sign. It is one of the many positions that the word admits, not a found setting.

## Theories and observations

| | theory | whose | state |
|---|---|---|---|
| L01 | The envelope with the thread: a database, not a path | Opus + Fable | holds |
| L02 | The path of the thread I290: `qok` from r1 `qokar` + the end of r4 `oteeody` | Fable | Opus: holds locally (f66r l. 5, the first four words from one position), as a rule of the page it failed (I296) · Fable: failed as a rule of the page (I296) |
| L03 | The first hypothesis (form A): from the outer ring the left part, from the inner the right | Fable | failed |
| L04 | Babble (`qokeeody qokeody`) as a small movement of the thread | Fable | failed |
| L05 | A turn per line carried one line lower (H1) | his method, test by Opus + Fable | failed |
| L06 | One turn per line, every word from one thread (H2), `qo-` from one turn (H3) | Opus + Fable | failed |
| L07 | Modes of turn of the pages (beak at 170 q3, in q4, at t q4, x q1; −113°, −73°, −43°, +27°) | Opus + Fable | failed |
| L08 | Why left, why right | Opus + Fable | holds |
| L09 | Why only one sign | Opus + Fable | Opus: a description, not a rule (I297) · Fable: open |
| L10 | A piece from inside an item (interior) | Opus + Fable | Opus: a wildcard, the thread falls anywhere in it (I297) · Fable: open, a piece from inside is a wildcard (I297 ⚠) |
| L11 | Two pieces of one item: an omitted glyph under the thread (skip, step B) and a sandwich | Fable | Opus: the skip as a statistic failed (I297), as a step in a loop open; the sandwich untested · Fable: open axes, outside the main tables |
| L12 | What binds the second position of the thread to the first (T153) | Fable + Opus, decided by him | Fable: an open question (for him) · Opus: passed into L14 (his 10:09:05) |
| L13 | Two rotating discs (`1\|2\|34`, `1\|23\|4`, `12\|3\|4`) against `12\|34` | Opus | open |
| L14 | Four rotating discs `1\|2\|3\|4` | his | proposed |
| L15 | Pieces along the thread from the outside in, at most one from each disc (a candidate for step A) | Opus | proposed |
| L16 | A step as a rule of choice by the state of the wheel | his | proposed |
| L17 | A space as a fingerprint of a turn of the disc | Fable | failed |
| L18 | Cracks: a glued-on glyph + an ordinary form of the word (`ltsholy`) | his (interpretations) + Fable (skeleton) | proposed |
| L19 | Words that do not go even with four discs | Opus | open |
| L20 | Word division and the transcription | his | holds |
| L21 | The "unwritable" words of f66r | Fable | failed |
| L22 | `p`/`f` at the start of a paragraph as a half of the wheel | Fable (from his first theory) | proposed |
| L23 | The f66r column against the glued-on glyph | Fable | failed |
| L24 | Older attempts at the outer layer (7 Nov) and the wheel in the register | Opus + Fable | Opus: attempts failed (I291, I292, I294; I295 ⚠); the drawing in the register holds as a fact (I293 ⚠) |
| L25 | One line lower the complements of the items of the line above it are copied | Opus | failed |
| L26 | Forced cuts: pairs of letters that the wheel does not have | Fable (idea of the listing) + Opus (computation) | holds |
| L27 | The forced first letter at the start of a line and paragraph | his (interpretation) + Fable (measure) + Opus (computation) | holds |
| L28 | The f66r column as a setting of the beak at the start of a line | Opus + Fable | failed |
| L29 | The turn of ring 1 against r3 and r4 changes at every word | Opus + Fable | holds |
| L30 | With three parts the state can be read from the text | Opus + Fable | failed |
| L31 | The beaks from the start point to whole words, fragmentation comes only after a few steps | his (idea) + Fable (measure) | failed |
| L32 | The first line of a paragraph goes along a section of a ring and says where on the wheel we are | Fable | failed |
| L33 | The bench is a signal: another quadrant, a setting, or a different disc than normal | his (interpretation) + Fable (measure) | Fable: in the family of two rotating discs weakly failed in all three meanings (without a planted text); the sections between benches an open anomaly |
| L34 | Joints lie on the wheel on one ray | wheel agent | failed |
| L35 | Pieces of a word at angles: the thread, a cut above a sign of the row, a sign of the row + a piece | wheel agent | failed |
| L36 | Pieces by items: a walk along a ring and an item under an item | wheel agent | failed |
| L37 | A count instead of an angle: something tells the scribe how many signs to take from an item | his (idea) + wheel agent (measure) | open |
| L38 | The initial `q`, `ch`/`sh` and the final `dy` are marks outside a piece of the wheel | wheel agent | holds |
| L39 | The start and end of a word from items side by side or one under another | wheel agent | failed |
| L40 | `l` in the middle of a word is a seam without a space, `y` in front stands in the place of a prefix | wheel agent | proposed |

### L01 · The envelope with the thread: a database, not a path

**Whose:** Opus + Fable · **state:** holds

**Claims:** Every word of the manuscript can be decomposed into pieces under the thread (a whole item, the left part up to the thread, the right from the thread; in the variant `wlri` also a piece from inside an item) with all turns of the disc, and the answers are taken from that, not from one selected path.

**Stands on:** `I296`, `I297`, `I298`, `data/results/2026-11-08_thread_envelope/README.md`, `scripts/box/wheel/thread.py`

> !! (RemoteFox, 8 Nov 02:22:06, controller chat, transcript fdd0c927 (according to smer.md)) "reverse constraint solver over all the words … if you count on there being some wheel in it and a thread flying around in it"

**Interpretation (Fable):** The manuscript has 207 pages of paragraphs, 35,048 words, 8,342 types; from one thread at the best turn of the line 23,420 words (0.668, `wlr`), 25,957 (`wlri`). State: holds as a database.

### L02 · The path of the thread I290: `qok` from r1 `qokar` + the end of r4 `oteeody`

**Whose:** Fable · **state:** Opus: holds locally (f66r l. 5, the first four words from one position), as a rule of the page it failed (I296) · Fable: failed as a rule of the page (I296)

**Claims:** On f66r l. 5 at a turn of −30° (beak at 170 q4) the first four words go from one position of the thread at `d` q4: `qok` is the left part of r1 `qokar`, the rest the right part of r4 `oteeody`, `qokar` a whole item.

**Stands on:** `I290`, `I296`, `data/results/2026-11-07_thread_path/`, `data/results/2026-11-08_thread_envelope/README.md`, `I335`, `data/results/2026-11-15_settings/README.md`

**Interpretation (Opus):** The common thread of the first four words is 226.1–227.2°. The next word `sheky` (a whole r4) wants a different position.

**Interpretation (Fable):** Measurement of 15 Nov (I335, solver without a program, wheel `12|3|4`): the form of l. 5, the beginning of one item before the mark and the end of another after the mark, is also had on his four pages by other words with few ways (`shckheody`, `qoteeod`, `qokeol`, `qokchey`, `qotcho`, `chokeey`, `cheeky`, `pchof`, `sharam`, `ofaram`, `odalaly`, `shekaly`); the position of the wheel is read precisely by such words. The other words with few ways are held mostly only by a free piece of one sign.

![I290: qokeeody = qok (r1 qokar, left part) + eeody (r4 oteeody, right part), thread at d q4, beak of r3 and r4 at 170 q4 (−30°).](../images/loupani/qokeeody_7487de564d.png)

*I290: qokeeody = qok (r1 qokar, left part) + eeody (r4 oteeody, right part), thread at d q4, beak of r3 and r4 at 170 q4 (−30°).*

### L03 · The first hypothesis (form A): from the outer ring the left part, from the inner the right

**Whose:** Fable · **state:** failed

**Claims:** The thread crosses r1 and r3/r4 at once, from the outer the left part is copied, from the inner the right; as a rule of the page it failed, it stays as a mirror of the families, which is a property of the items: `qo-` = left r1 + right r3/r4, `ch-` = left r3 + right r1.

**Stands on:** `I296`, `I297`, `docs/teorie/teorie.toml (nit_prvni_hypoteza)`

**Interpretation (Fable):** f66r: r1 left 58 / right 51, r3 left 52 / right 29; plant 219 of 240. Only as r1 left + r3/r4 right go 53 types (family `qo-`, `q` is only on r1), only the other way around (r3 left + r1 right) 54 types (family `ch-`).

**Interpretation (Opus):** The mirror of the families holds as a property of the items (I297). At the mode −43° (beak at t q4) the mirror makes `chol` = `ch` (r3 `chedaiin`, left) + `ol` (r1 `ofol`, right).

![The mirror to I290: chedy = che (r3 chedaiin, left part) + dy (r1 dshdy, right part); the beginning from the inner ring, the end from the outer. Turn auto.](../images/loupani/chedy_11bbe49452.png)

*The mirror to I290: chedy = che (r3 chedaiin, left part) + dy (r1 dshdy, right part); the beginning from the inner ring, the end from the outer. Turn auto.*

![chol with the beak at t q4 (−41.6°, Opus K5): ch (r3 chedaiin, left) + ol (r1 ofol, right).](../images/loupani/chol_f97ecff6cb.png)

*chol with the beak at t q4 (−41.6°, Opus K5): ch (r3 chedaiin, left) + ol (r1 ofol, right).*

### L04 · Babble (`qokeeody qokeody`) as a small movement of the thread

**Whose:** Fable · **state:** failed

**Claims:** Neighboring almost identical words do not arise by a movement of the thread: `qokeeody` and `qokeody` go from the same thread `d` q4 and differ only in the length of the right part of `oteeody`.

**Stands on:** `I296`, `data/results/2026-11-08_thread_envelope/thread_tables_nulls_run.txt`

> !! (RemoteFox, 7 Nov 21:47:18, according to the Fable dump) "how come that once you get qokeeody and then qokeody. what cuts off that e."

**Interpretation (Fable):** f66r 10 pairs nothing; doubled neighboring words share the thread 0.777 against 0.805 for the same pairs from other lines. The difference is in the length of the right cut, not in a movement of the thread.

**Interpretation (Opus):** To drawing K8: with `qokeeody` the glyph `e` under the thread on r4 is copied, with `qokeody` it stays up. A question for the rule of choice (L16): what on the wheel decided it?

![Babble on one thread: qokeeody (in red) and qokeody (in blue) take the same items, they differ only in whether the e under the thread on r4 is copied (dashed box).](../images/loupani/qokeeody_qokeody_16a7099c99.png)

*Babble on one thread: qokeeody (in red) and qokeody (in blue) take the same items, they differ only in whether the e under the thread on r4 is copied (dashed box).*

### L05 · A turn per line carried one line lower (H1)

**Whose:** his method, test by Opus + Fable · **state:** failed

**Claims:** The turn that is best for one line is not best even one line lower: −30° from l. 5 is on l. 6 up to 84th out of 360.

**Stands on:** `I296`, `data/results/2026-11-08_thread_envelope/thread_tables_window_run.txt`

**Interpretation (Opus):** Transfer f66r 4 of 31 against 6.58, f58r 13 of 40 against 13.25, manuscript 1,390 of 3,923 against 1,360.7. −30° with a null of words dealt between lines nothing.

**Interpretation (Fable):** The window −30° and +84° as a trace of the page failed: f66r −30° 2 of 32 lines against 2.87, +84° 4 against 4.23; f58r −30° 2 of 41 against 2.69, +84° 5 against 3.64. The measure of positions is sharp (widths of ties 1–20° f66r, median 3°), the blindness to two positions is the freedom of the plant, not resolution (`~/.cache/fable_kola/i290_turn_expectation.py`).

### L06 · One turn per line, every word from one thread (H2), `qo-` from one turn (H3)

**Whose:** Opus + Fable · **state:** failed

**Claims:** A line is not written as a whole from one thread; the small excess of words from one thread is made by similar words in the line that share pieces.

**Stands on:** `I296`, `data/results/2026-11-08_thread_envelope/thread_tables_nulls_run.txt`

**Interpretation (Opus):** The excess of +150 to +190 words (0.4 to 0.5 points, 5 sd) is carried by similar words in the line, it is the construction of the line.

**Interpretation (Fable):** H2: 23,420 against dealt words 23,269.9 (sd 28.7) and turned arcs 23,228 (sd 32.8). A plant with two positions per line finds the true position on 5 of 32 lines: the tool is blind to the second position. H3: `qo-` from one turn at most 14 of 44 on f66r, 28 % of the manuscript, 12 types never.

### L07 · Modes of turn of the pages (beak at 170 q3, in q4, at t q4, x q1; −113°, −73°, −43°, +27°)

**Whose:** Opus + Fable · **state:** failed

**Claims:** The turns to which the pages are drawn are not the settings of the page, but coincidences of pieces of frequent words.

**Stands on:** `I298`, `data/results/2026-11-08_thread_envelope/thread_tables_nulls_run.txt`

**Interpretation (Fable):** 51 pages have the mode in the window −115 to −111° against 20.6 (max 48) for the null by types; it is made by `shedy`/`shey` = r4 `sheky` left + r1 `dshdy` right and `qokain` = r1 `qokar` left + r4 `aiin`. Words without a turn (`chedy`, `ol`, `daiin`) do not make modes.

**Interpretation (Opus):** Weak, on the edge of chance (51 of 207 pages against a null maximum of 48; I298 ⚠).

![The mode with the beak at 170 q3 (−113°): shedy = she (r4 sheky, left) + dy (r1 dshdy, right).](../images/loupani/shedy_cc2eb1c269.png)

*The mode with the beak at 170 q3 (−113°): shedy = she (r4 sheky, left) + dy (r1 dshdy, right).*

### L08 · Why left, why right

**Whose:** Opus + Fable · **state:** holds

**Claims:** The first piece of a word tends to be the left part of an item, the last the right; it is a property of the items (the items of the wheel look like words), not of the thread.

**Stands on:** `I297`

**Interpretation (Opus):** f66r 120 of 170 and 104 of 149. The ring, the place of the thread, the previous word and the start of a line do not predict the cut (I297 ⚠). Holds as a property of items. 8 Nov afternoon: the same pattern comes out under a greedy decomposition from the left, from the right and under the fewest pieces (first piece left 0.65 to 0.74, last right 0.70 to 0.80 on f66r and f58r; `~/.cache/kolo_pouziti_save/step_rules_greedy_run.txt`), so it comes from the items, not from a rule of decomposition.

### L09 · Why only one sign

**Whose:** Opus + Fable · **state:** Opus: a description, not a rule (I297) · Fable: open

**Claims:** Single-sign pieces are more than half of the pieces of the simplest solutions, most often the sign of the row at which the thread points.

**Stands on:** `I297`, `data/results/2026-11-08_thread_envelope/addendum_f66r_manuscript_single_run.txt`

**Interpretation (Opus):** f66r 449 of 806, f58r 564 of 1,037 (`e`, `d` in the middle of a word). The solver economizes on thread positions, so it is a description, not a rule. The structural answer without a rule of decomposition is L26: one sign where the wheel does not have the pair of neighboring letters.

**Interpretation (Fable):** Single signs as pieces are mostly the sign of the row under the thread (ring 2).

![One sign from the row under the thread (Opus K6): axor = a (r1) + x (row, the thread points at x q3) + or (r3 tchor, right).](../images/loupani/axor_c3d3695609.png)

*One sign from the row under the thread (Opus K6): axor = a (r1) + x (row, the thread points at x q3) + or (r3 tchor, right).*

### L10 · A piece from inside an item (interior)

**Whose:** Opus + Fable · **state:** Opus: a wildcard, the thread falls anywhere in it (I297) · Fable: open, a piece from inside is a wildcard (I297 ⚠)

**Claims:** A piece from the middle of an item explains nothing: the thread lies in it inside as often as expected by chance.

**Stands on:** `I297`, `data/results/2026-11-08_thread_envelope/addendum_f66r_manuscript_inner_run.txt`

**Interpretation (Fable):** On f66r 109 pieces from inside (62 two-glyph); inside an item 7 of them lie against 5.6 expected (f58r 3 against 5.6). `inner` is only an upper bound.

![shekeefy with the beak at 171 q3 at the edge toward 170 q3 (−110°, wlri, extraction listing f66r l. 21): kee cut from inside r1 okees, two positions of the thread (e q2, f/p q1).](../images/loupani/shekeefy_11b6f04c84.png)

*shekeefy with the beak at 171 q3 at the edge toward 170 q3 (−110°, wlri, extraction listing f66r l. 21): kee cut from inside r1 okees, two positions of the thread (e q2, f/p q1).*

### L11 · Two pieces of one item: an omitted glyph under the thread (skip, step B) and a sandwich

**Whose:** Fable · **state:** Opus: the skip as a statistic failed (I297), as a step in a loop open; the sandwich untested · Fable: open axes, outside the main tables

**Claims:** The scribe may copy both parts of one item around the thread and omit the glyph under the thread (`oteedy` = `oteeody` without `o`), or insert between them a piece of another item (`okedy` = `oke` | `d` | `y` around `okey`).

**Stands on:** `I297`, `data/results/2026-11-08_thread_envelope/thread_tables_nulls_run.txt`

**Interpretation (Fable):** f66r `wlr`: 14 pairs skip (always exactly one glyph, 6 separate `ee`/`ii`), 17 sandwiches, 5 reversed. Types with only the skip axis 57 against 70.8 (random place). The whole manuscript `wlr+skip` 23,911 (0.682), `wlr+sandwich` 23,932 against `wlr` 23,420. Only with the skip axis go from one thread `adairy`, `alkain`, `cheoal`.

**Interpretation (Opus):** The controller's example `qokedy`: under `12|34` the form I290 does not work, because no item ends in `-edy`; the controller's step B omits `o` from `oteeody`. Under four discs `qokedy` does not need B (L14).

![An omitted glyph under the thread: cheoal = che (r3 chedaiin) + o + al from r1 okal, the k under the thread is not copied. Turn auto.](../images/loupani/cheoal_0c78cf31e3.png)

*An omitted glyph under the thread: cheoal = che (r3 chedaiin) + o + al from r1 okal, the k under the thread is not copied. Turn auto.*

![qokedy with the beak at 170 q4 (−30°; one thread and one rotating disc): the form I290 does not write it from one thread, the solver needs two positions of the thread.](../images/loupani/qokedy_6783dbc868.png)

*qokedy with the beak at 170 q4 (−30°; one thread and one rotating disc): the form I290 does not write it from one thread, the solver needs two positions of the thread.*

### L12 · What binds the second position of the thread to the first (T153)

**Whose:** Fable + Opus, decided by him · **state:** Fable: an open question (for him) · Opus: passed into L14 (his 10:09:05)

**Claims:** A word with two positions of the thread is not read by the tool until the second position is bound to the first by a rule; according to him two threads are the same thing as turning a ring.

**Stands on:** `I296`, `TODO.md (T153)`

> !! (RemoteFox, 8 Nov 10:09:05, controller chat, transcript fdd0c927) "well look, and correct me if i understand it wrong; if you need two threads, or four threads, then that is equivalent to turning the rings"

> !! (RemoteFox, 8 Nov between 10:10:31 and 10:10:51, controller chat, transcript fdd0c927) "well, then we'll just have to assume that all 4 turn. or three."

### L13 · Two rotating discs (`1|2|34`, `1|23|4`, `12|3|4`) against `12|34`

**Whose:** Opus · **state:** open

**Claims:** A second rotating disc adds words from one thread as expected from freedom; whether one disc turns or two, the test did not distinguish.

**Stands on:** `I296 (limits)`, `data/results/2026-11-08_thread_envelope/addendum_f66r_manuscript_twodisc_run.txt`

### L14 · Four rotating discs `1|2|3|4`

**Whose:** his · **state:** proposed

**Claims:** Every ring turns separately (or three discs); then almost every word goes from one position of the thread and the word almost determines the position on each disc.

**Stands on:** `voynich-provoz/predavky/zadani_ctyri_disky_2026-11-08.md`, `~/.cache/kolo_pouziti_save/four_discs_examples_run.txt`, `~/.cache/fable_kola/ring_multiplicity_run.txt`

> !! (RemoteFox, 8 Nov 10:09:05, controller chat, transcript fdd0c927) "well look, and correct me if i understand it wrong; if you need two threads, or four threads, then that is equivalent to turning the rings"

**Interpretation (Opus):** Probe: from one position go f66r 279 of 282 words and f58r 363 of 367 (upper bound). A word admits in the median 0.2 % of the space of positions. The freedom is in the number of compositions, mainly by letters. `qokedy` goes under `1|2|3|4` without step B from one position: `qok` (r1 `qokar`) + `e` (row) + `dy` (center `arkaldy`).

**Interpretation (Fable):** Upper bound: in decompositions with the fewest positions (`12|34`) at most 118 of 287 words of f66r have two pieces from one ring (center as its own part) / 136 (center with r4), f58r 141 / 161 of 373; such words would not go from one position even with four discs. After unglueing the words (L20) the numbers drop.

![qokedy under four discs from one position (Opus K7): qok (r1 qokar) + e (row) + dy (center arkaldy). Turn auto.](../images/loupani/qokedy_4b9817d5c4.png)

*qokedy under four discs from one position (Opus K7): qok (r1 qokar) + e (row) + dy (center arkaldy). Turn auto.*

![lsheody under four discs (Fable A10): l (r1 dal, right) + sh (r3) + eody (r4 oteeody, right); under 12|34 it does not go from one position. Turn auto.](../images/loupani/lsheody_d4a1c891f7.png)

*lsheody under four discs (Fable A10): l (r1 dal, right) + sh (r3) + eody (r4 oteeody, right); under 12|34 it does not go from one position. Turn auto.*

### L15 · Pieces along the thread from the outside in, at most one from each disc (a candidate for step A)

**Whose:** Opus · **state:** proposed

**Claims:** A word is written by pieces that the thread meets from the outer ring to the inner, at most one from each disc.

**Stands on:** `voynich-provoz/predavky/loupani_dump_opus.md (theory 14, K3)`

**Interpretation (Opus):** From Fable's examples (11:11): `ykshedy`, `ltsholy`, `lsheody` and I290 look like this, `tosheo` starts with the row, `lpchees` goes from the inside out. Under `12|34` the order of rings preferred nothing (Fable 02:32).

![ykshedy from the outside in, Fable's composition: y (r1 dshdy) + k (row) + she (r3 shes) + dy (r4 oteeody). Turn auto.](../images/loupani/ykshedy_9821672614.png)

*ykshedy from the outside in, Fable's composition: y (r1 dshdy) + k (row) + she (r3 shes) + dy (r4 oteeody). Turn auto.*

![ykshedy, Opus's composition (K3): y (center oparairdly) + k (row) + she (r3 shes) + dy (r1 dshdy); thread over k q1 of the row, start of the row on r1 between y (yty) and s, beak of r3 at 172 q4, r4 at o q3 (thread 127°, δ r2 +146.4°, r3 +136.2°, r4 −26.9°).](../images/loupani/ykshedy_fd29ba1812.png)

*ykshedy, Opus's composition (K3): y (center oparairdly) + k (row) + she (r3 shes) + dy (r1 dshdy); thread over k q1 of the row, start of the row on r1 between y (yty) and s, beak of r3 at 172 q4, r4 at o q3 (thread 127°, δ r2 +146.4°, r3 +136.2°, r4 −26.9°).*

### L16 · A step as a rule of choice by the state of the wheel

**Whose:** his · **state:** proposed

**Claims:** Which cut or step the scribe takes is determined by the state of the wheel (what lies at the beak, under the thread on another ring), not by a solver word by word.

**Stands on:** `voynich-provoz/predavky/zadani_ctyri_disky_2026-11-08.md`

> !! (RemoteFox, 8 Nov 10:42:51, controller chat, transcript fdd0c927) "well, but the solver can't alternate randomly, right. sure, i get it. hah. because we are peeling only the outer shell. realistically it doesn't work because you have to form a hypothesis about the sublayer too; that for example if there is something here in this circle at the beaks, then you take single signs. if not, then you copy the right part. if yes, then you omit a sign"

**Interpretation (Opus):** The state of the wheel is the outer layer (the controller's interpretation), a choice by a letter of the plaintext would be the bottom one. In the brief of four discs for every word it is recorded what lies under the thread on all rings and where the beak points. Picture: L04 (the glyph `e` under the thread is copied for one word, for another not).

### L17 · A space as a fingerprint of a turn of the disc

**Whose:** Fable · **state:** failed

**Claims:** Pieces without a space arose at one position of the thread; a space means that the disc turned.

**Stands on:** `~/.cache/fable_kola/space_turn.py`, `~/.cache/fable_kola/space_turn_run.txt`, `~/.cache/fable_kola/space_turn_strict_run.txt`, `A17`, `A38`

> !! (RemoteFox, 8 Nov 10:51:11, Fable chat, transcript 55f65e9a) "look, there are no habits. it's a cipher."

**Interpretation (Fable):** Failed, nothing above the null (11:23). Strict run (first piece only short words from A17, 84 merged strings, 252 pairs across a space, his eight pages): from one position under `12|34` merged 0.619, across a space 0.536, dealt 0.591; shared turn of the disc merged 0.893 against null 0.893; under `1|2|3|4` the measure is blunt (1.000 / 0.944 / 0.996), as predicted. The plant did not run: a result equal to the null does not need it.

**Interpretation (Opus):** The strong form (every space is a move) directly shoots down f66r l. 5: four words with spaces stand on one position of the thread. Under `1|2|3|4` the hypothesis could be saved only by a disc that those words do not use, and that cannot be refuted. The weak form "merged pieces are always one position" failed: 0.62 against a ceiling of 1.0 and a null of 0.59 (Fable's wording 11:28). A plant is not needed here, a string from one position gives 1.0 by definition, so the power is known: with 84 strings the error is about 0.05 and the share of strings truly from one position would be visible roughly from 0.3. The form "sometimes" with a share under 0.3 is not excluded and under `1|2|3|4` this measure does not distinguish it (neighbors across a space 0.94).

![A counterexample: four words of f66r l. 5 with spaces on one thread d q4 with the beak at 170 q4 (−30°), no turn between them.](../images/loupani/qokeeody_qokeody_qokeody_qokar_6db639e4d0.png)

*A counterexample: four words of f66r l. 5 with spaces on one thread d q4 with the beak at 170 q4 (−30°), no turn between them.*

### L18 · Cracks: a glued-on glyph + an ordinary form of the word (`ltsholy`)

**Whose:** his (interpretations) + Fable (skeleton) · **state:** proposed

**Claims:** The anomalies of f66r (`ltsholy`, `lpchees`, `ykshedy`, `lsheody`, `tosheo`) have one skeleton: an extra glyph (`l`, `y`, `t`, signs of the row) + an ordinary form of the word; the rest is an attested word of the book only in two of five (`sheody` 45×, `kshedy` 5×; `tsholy`, `pchees`, `osheo` 0×); under `12|34` they do not go from one thread at any turn, under `1|2|3|4` they do.

**Stands on:** `data/results/2026-11-08_thread_envelope/thread_extract_f66r_run.txt`, `~/.cache/kolo_pouziti_save/four_discs_examples_run.txt`, `I340`, `data/results/2026-11-18_setting_reader/README.md`

> !! (RemoteFox, 8 Nov 10:15:47, Fable chat, transcript 55f65e9a) "anomalies are not bad, anomalies are .. cracks in the cipher through which it can be broken."

> !! (RemoteFox, 8 Nov 10:28:32, Fable chat, transcript 55f65e9a) "voynichese _sometimes_ inserts extra letters at the beginnings of lines and paragraphs. my theory from the very beginning, since i started seeing this by statistics, was that it is the setting of a cipher aid. … maybe it does it in the middle of a sentence too, by simply gluing a letter onto the word."

> !! (RemoteFox, 8 Nov 10:28:32, Fable chat, transcript 55f65e9a) "alternative theory; voynichese is _finally_ doing here something that one expects from a cipher; it randomizes the output so that for a moment it doesn't look like a language"

> !! (RemoteFox, 8 Nov 10:28:32, Fable chat, transcript 55f65e9a) "alternative theory; … maybe voynichese mixes it so that sometimes you do some algorithm in the style of "find a letter on 2 at some rotation of the disc, find the counter-letter on 4. do some operation on 4. if you are on some specific sign / glyph, then don't copy the word from the ring, instead it happens that you copy only a sign."

> !! (RemoteFox, 8 Nov 10:32:27, controller chat, transcript fdd0c927) "but when you simply see ltsholy in the text, then it's beautiful, it's a crack in the cipher, an anomaly."

**Interpretation (Fable):** After peeling off the first glyph an ordinary form of the word remains (`l`+`tsholy`, `l`+`pchees`, `y`+`kshedy`, `l`+`sheody`, `t`+`osheo`); an attested word of the book is the remainder only in two of five (the whole manuscript, 35,048 tokens: `sheody` 45×, `kshedy` 5×; `tsholy`, `pchees`, `osheo` 0×, close in form to `tshol` 6×, `tsho` 5×, `sholy` 3×, `pcheos` 3×, `oshey` 5×; the whole words `ltsholy` 1×, `lpchees` 1×, `tosheo` 2×, `ykshedy` 2×, `lsheody` 3×). On f66r.75 there is `l` in the column and `l`+`pchees` and `l`+`tsholy` in the line. The independent single-glyph words of f66r are `sh`, `y`, `l`, the same glyphs as the glued-on ones. Of his three interpretations the first (a setting) fits best, the second contradicts (the clusters `lt-`, `lp-`, `yk-` the book has), the third is indistinguishable in the envelope; the first and the third are distinguished by the direction of dependence (the position of the following or of the preceding word). `ltsholy` is a hapax, `lt-` begins 33 words in ZL. A measurement of 18 Nov (I340) for the first interpretation in the form of a turn: the first sign of a line as a hidden turn of the whole table of the letter reader (14 marks, eight pages, Latin, check passed) sorts the lines, but 17 dealt orders of the lines of the table give the same (the turn above them −0.009 bit per symbol); the turned wheel in this form does not, a common turn is had by `d`, `q`, `s`, `o`, `y`, others mainly the starts of paragraphs.

**Interpretation (Opus):** Under `1|2|3|4` all five go from one position. Under `12|34` `ltsholy` needs three positions of the thread. For `ltsholy` under four discs Fable and Opus each have a different composition (both work).

![ltsholy under 12|34 with the beak between r q4 and v q4 (−76°, turn of the line in the extraction listing f66r): five pieces on three positions of the thread.](../images/loupani/ltsholy_ba6412e1c9.png)

*ltsholy under 12|34 with the beak between r q4 and v q4 (−76°, turn of the line in the extraction listing f66r): five pieces on three positions of the thread.*

![ltsholy under four discs, Fable's composition (A12): l (r1 dal) + t (row) + sh (r3) + o (r4) + ly (center otardaly), one position of the thread. Turn auto.](../images/loupani/ltsholy_56f826e9d1.png)

*ltsholy under four discs, Fable's composition (A12): l (r1 dal) + t (row) + sh (r3) + o (r4) + ly (center otardaly), one position of the thread. Turn auto.*

![ltsholy under four discs, Opus's composition (K4): l (center olkeedal) + t (row) + sh (r3 shes) + o (center okear) + ly (r1 saly); thread over t q1 of the row, start of the row on r1 h (shkeal), beak of r3 at r q1, r4 at t q2 (thread 316.2°, δ −47.5° / −32.0° / +100.0°).](../images/loupani/ltsholy_99382b186e.png)

*ltsholy under four discs, Opus's composition (K4): l (center olkeedal) + t (row) + sh (r3 shes) + o (center okear) + ly (r1 saly); thread over t q1 of the row, start of the row on r1 h (shkeal), beak of r3 at r q1, r4 at t q2 (thread 316.2°, δ −47.5° / −32.0° / +100.0°).*

### L19 · Words that do not go even with four discs

**Whose:** Opus · **state:** open

**Claims:** Several words want two positions on one disc even under `1|2|3|4`: f66r `sholfosdaiin`, `shekeefy`, `chckhedy`; f58r `ytaipom`, `yshealkair`, `ykechod`, `toleeshal`.

**Stands on:** `~/.cache/kolo_pouziti_save/four_discs_probe_f66r_run.txt`

**Interpretation (Opus):** Open anomalies for the next step. `sholfosdaiin` wants two different positions on r3 and in the center. Since 9 Nov (bench as a sign) `chckhedy` is unwritable already because the wheel does not have the bench `ckh`.

**Interpretation (Fable):** Under `1|2|3|4` five of the six anomalies of f66r go from one position, `dolarshydor` does not; he reads that as three words (L20).

![sholfosdaiin with the beak between d q3 and r q3 (−160°, Opus K9, extraction listing f66r l. 14): two positions of the thread, r3 and the center each need two different positions.](../images/loupani/sholfosdaiin_682589c448.png)

*sholfosdaiin with the beak between d q3 and r q3 (−160°, Opus K9, extraction listing f66r l. 14): two positions of the thread, r3 and the center each need two different positions.*

### L20 · Word division and the transcription

**Whose:** his · **state:** holds

**Claims:** Spaces in Voynichese are uncertain and long words tend to be two merged; the envelope takes words with an alternative division and cracks are searched for only on his read pages.

**Stands on:** `A14`, `A17`, `A44`, `A47`, `scripts/archive/analysis/found_spaces.py`

> !! (RemoteFox, 8 Nov 10:38:13, Fable chat, transcript 55f65e9a) "it is quite possibly dolar,<sh>y,do{r|s} those spaces are in voynich quite .. ambiguous"

> !! (RemoteFox, 8 Nov 10:44:41, Fable chat, transcript 55f65e9a) "voynichese can be all merged together, and some relatively primitive model can restore the spaces between words with almost 100% success. … almost every long word is two words merged together"

> !! (RemoteFox, 8 Nov 10:56:05, Fable chat, transcript 55f65e9a) "those transcriptions of mine came about by me going through every sign and every word by hand and checking for errors in eva. and there are errors in eva like hell, like typically 20 corrections per page"

> !! (RemoteFox, 8 Nov 10:58:59, Fable chat, transcript 55f65e9a) "we don't need the whole text, those few pages are enough"

**Interpretation (Fable):** A record of the repo (A47, `found_spaces.py`): it finds the boundary inside a long hapax in 99.9 % (823 of 824), restores a certain space of the scribe in 86 %. Both older scripts read the old EVA, into the new code only the idea. Some of the words with five and more pieces are two words.

### L21 · The "unwritable" words of f66r

**Whose:** Fable · **state:** failed

**Claims:** The seven "unwritable" words of f66r (`sh`, `y`, `l`, `sholfosdaiin`, `dolarshydor`, `shekeefy`, `ltsholy`) were an artifact of the limit of 2–4 pieces per word in an auxiliary script, not a property of the wheel.

**Stands on:** `data/results/2026-11-08_thread_envelope/thread_extract_f66r_run.txt`

**Interpretation (Fable):** Single-glyph words stand on the wheel whole (`sh` r3, `y` r3 and r4, `l` r2); long ones need 5 to 8 pieces (`sholfosdaiin` 6, `dolarshydor` 8, `shekeefy` 5, `ltsholy` 5). Long types are candidates for merged words (L20).

### L22 · `p`/`f` at the start of a paragraph as a half of the wheel

**Whose:** Fable (from his first theory) · **state:** proposed

**Claims:** Place 9 of the row is the only one where the four copies differ (`f` in quadrants 1–2, `p` in 3–4); a gallows at the start of a paragraph would say the half of the wheel.

**Stands on:** `~/.cache/fable_kola/loupani_dump_fable.md (A15)`

**Interpretation (Fable):** A test from the envelope by paragraphs: paragraphs in `p` in quadrants 3–4, in `f` in 1–2, at the best solution of the line. A listing, not a verdict.

![The first word of f66r: p from place 9 of the row (quadrant 3 or 4) + daiin (r3) under the same thread. Turn auto.](../images/loupani/pdaiin_1ce2c0f877.png)

*The first word of f66r: p from place 9 of the row (quadrant 3 or 4) + daiin (r3) under the same thread. Turn auto.*

### L23 · The f66r column against the glued-on glyph

**Whose:** Fable · **state:** failed

**Claims:** On f66r the glued-on glyph in the middle of a line equals the sign of the column for that line more often than by chance (f66r.75: column `l`, in the line `l`+`pchees` and `l`+`tsholy`).

**Stands on:** `~/.cache/fable_kola/loupani_dump_fable.md (A16)`

**Interpretation (Fable):** Failed, at the level of chance (8 Nov afternoon, 32 lines of f66r, null over all assignments of the column to lines): a forced first letter of some word in the line equals the sign of the column at 2 lines (l. 1 `ypches` ~ `y`, l. 26 `lpchees` and `ltsholy` ~ `l`) against 2.84 expected; any letter forced separately in the line 3 against 4.34; the first letter of the first word of the line 2 against 2.38 (l. 4 `shdy` ~ `sh`, l. 19 `sair` ~ `s`), for lines with a forced first letter no match. f66r.75 was one of two random hits, i.e. a selection after inspection. The column as aiming the beak (a position, not a glyph) is not affected by this.

### L24 · Older attempts at the outer layer (7 Nov) and the wheel in the register

**Whose:** Opus + Fable · **state:** Opus: attempts failed (I291, I292, I294; I295 ⚠); the drawing in the register holds as a fact (I293 ⚠)

**Claims:** A thread stepping or jumping by our rule does not write the page; but rings 1 and 2 are drawn in the register, the boundaries of the glyphs of r1 sit at the edges of the signs of the row.

**Stands on:** `I291`, `I292`, `I293`, `I294`, `I295`

> !! (RemoteFox, 7 Nov 07:30, Fable transcript (according to the Opus dump)) "cool, honestly write that down too that it was stepping by signs. it makes more sense to me. if it's written then ok. what next?"

**Interpretation (Opus):** A point of the thread within a sign as the scribe's choice nothing above chance (I291); a stepping thread with a fixed step writes 12 to 41 % of words (I292); a walk of the thread by small steps, no step up to 5 places writes 95 % of words (I294); a dealt null is biased against the drawn wheel (I295).

### L25 · One line lower the complements of the items of the line above it are copied

**Whose:** Opus · **state:** failed

**Claims:** At the turn of the line above it, a line takes the remaining halves (exact complements) of the items from which the line above it copied: on f66r l. 6 at −30° (beak at 170 q4) `ot` in `rotaiin` is exactly the part of `oteeody` that `qokeeody` on l. 5 did not copy.

**Stands on:** `~/.cache/kolo_pouziti_save/complements.py`, `~/.cache/kolo_pouziti_save/complements_run.txt`, `data/results/2026-11-08_thread_envelope/addendum_f66r_manuscript_i290_run.txt`

**Interpretation (Opus):** An observation from one place (11:16), corrected by Fable (11:19): the exact complement is only `ot` (`ot|eeody`), `r` is not the complement of `qok` (that would be `ar`). The result of 11:23, failed under `12|34`: the tool has power (a plant with complements 120 words against 19.7), on his eight pages it takes the complement for 189 words against 173.5 for a random other line, 146 of 1,000 draws equal or more. `rotaiin` takes the complement by force, but such a word at −30° is also had by 6 of 30 other lines of f66r: a property of the frequent items `qokar` and `oteeody`, not of the position. Where it breaks: 6 of the 8 words of l. 6 at the turn of l. 5 do not go from one thread. A new candidate (11:23, proposed, Fable objects): at a line transition the turned disc with the item that is being copied from stays (r4 with `oteeody`), and only the others turn (task LU4). Baseline (13:01, Fable agrees): whether the disc holds across the break cannot be measured over the free envelope. A word with a free composition admits almost every turn of the disc and rules without state (from the outside in, fewest pieces) constrain it for only 2 to 8 % of words. Only words with a single composition over rare items are constrained: `qokeody` and `qokeeody` = `qok` from `qokar` + `eody` / `eeody` from `oteeody`, beak of r4 at `s` up to 171 of quadrant 4, on l. 5, 8 and 22 of f66r, but always as the same type of word. LU4 waits for a rule of choice by the state of the wheel (at the beak, under the thread).

**Interpretation (Fable):** A test by her proposal: only exact complements (piece + complement = a whole item, the complement at least 2 glyphs), null by position and null by line, forcedness of the composition, a plant.

![Opus K2, as it was tested: qokeeody from l. 5 (in red) and rotaiin from l. 6 with the beak at 170 q4 (−30°); ot (in blue) is the exact complement of eeody to oteeody, r (in orange) is only another piece of qokar, not the complement of qok.](../images/loupani/qokeeody_rotaiin_b7a4e76f4b.png)

*Opus K2, as it was tested: qokeeody from l. 5 (in red) and rotaiin from l. 6 with the beak at 170 q4 (−30°); ot (in blue) is the exact complement of eeody to oteeody, r (in orange) is only another piece of qokar, not the complement of qok.*

![okedy from l. 5 (in red) and okeody from l. 6 (in blue) with the beak at 170 q4 (−30°): the same items okear and karody, the cut on karody one glyph elsewhere (observation by Opus 11:16).](../images/loupani/okedy_okeody_f0d3d16e9a.png)

*okedy from l. 5 (in red) and okeody from l. 6 (in blue) with the beak at 170 q4 (−30°): the same items okear and karody, the cut on karody one glyph elsewhere (observation by Opus 11:16).*

### L26 · Forced cuts: pairs of letters that the wheel does not have

**Whose:** Fable (idea of the listing) + Opus (computation) · **state:** holds

**Claims:** On the wheel there stand 74 pairs of neighboring letters (all rings with the center and `dairal`, bench as a sign since 9 Nov). Where a word has a pair that the wheel does not have, the scribe cut between those letters in every decomposition. A letter with such a cut on both sides (or with a cut and the edge of the word) is a piece of one sign. That is the answer to "why only one sign" without a rule of decomposition.

**Stands on:** `~/.cache/kolo_pouziti_save/forced_cuts.py`, `~/.cache/kolo_pouziti_save/forced_cuts_lavice_run.txt`, `~/.cache/kolo_pouziti_save/l27_fake_wheel.py`

> !! (RemoteFox, 8 Nov 02:24:45, controller chat, transcript fdd0c927) "why does he cut off the left part here, why the right here, why only one sign here, we don't have to answer everything, but ideally as much as possible"

**Interpretation (Opus):** His eight pages, the first variant of the token, `?` left out, bench as a sign (`main` `19d19829`). 157 words have a sign that the wheel does not have at all (bench `cth`, `ckh`, `cph`, `ct`, `ck`): at the start of a paragraph 1, at the start of a line 5, inside a line 139, at the end 12. They are cracks and do not enter the counts. Of the remaining 2,707 words 736 (0.27) have at least one forced cut, 937 of 9,823 pairs inside words are not on the wheel. The most frequent: `l|ch` 92 (`lchedy`, `lchey`), `l|o` 72 (`lor`, `lodaiin`), `ch|d` 67 (`chdy`), `sh|o` 55 (`shor`), `ch|a` 43 (`chap`, `chady`), `k|ch` 43, `y|k` 35 (`ykshedy`, `ykady`), `l|sh` 29 (`lshedy`). After `ch` in the text stand `e` 394×, `o` 135×, `d` 67×, `y` 52×, `a` 43×, `k` 8×. On the wheel `ch` is almost always before `e` and `o` only inside `tchor`, so under the cuts whole, left and right `ch|o` is a cut too. 637 letters must stand alone: `ch` 103, `l` 102, `y` 95, `sh` 89, then `o`, `d`, `k`, `m`, `p`. At the start of a word 387 of them, in the middle 134, at the end 116. Until 9 Nov the bench was decomposed and there were 77 pairs on the wheel. Five of them stood only on the decomposition of `cfh` in the center of `ocfhor` and on the opener (`c f`, `ch f`, `f e`, `o c`, `o ch`), newly added were `o|cfh` and `cfh|o`. That is why `o|ch` is a new forced cut (`ochor`, `shocho`) and `ch|k` dropped from 42 to 8 (`chky`, `chkal`). The old listing: `forced_cuts_run.txt`.

**Interpretation (Fable):** The best result today: `l|ch`, `l|o`, `l|sh` is his glued-on `l` structurally (after `l` the wheel has only `y`, `k`, `s` and the end of the word). The pairs after `ch` are the same for `ch`.

**Interpretation (agentka kola):** Measurement (probe of 10 Nov, supplemented 23 Nov): the forced first letter at the start of a line and paragraph (L27) is also given by a fake wheel composed of random words of the same pages with as many different pairs of letters as the real wheel: a property of the text, the wheel does not distinguish. The share of words with a forced cut overall (0.27) and the list of forced cuts were not computed separately on the fake wheel. Weak: the fake wheels are from words of the same pages, the script is outside the repo.

### L27 · The forced first letter at the start of a line and paragraph

**Whose:** his (interpretation) + Fable (measure) + Opus (computation) · **state:** holds

**Claims:** A word whose first letter is forced by the wheel alone (the first pair of letters is not on the wheel) stands at the start of a paragraph for 0.53 of the words and at the start of a line for 0.26, inside a line only for 0.12 and at the end of a line for 0.17.

**Stands on:** `~/.cache/kolo_pouziti_save/forced_cuts.py`, `~/.cache/kolo_pouziti_save/forced_cuts_lavice_run.txt`, `L26`, `L18`, `~/.cache/kolo_pouziti_save/l27_fake_wheel.py`

> !! (RemoteFox, 8 Nov 10:28:32, Fable chat, transcript 55f65e9a) "voynichese _sometimes_ inserts extra letters at the beginnings of lines and paragraphs. my theory from the very beginning, since i started seeing this by statistics, was that it is the setting of a cipher aid. … maybe it does it in the middle of a sentence too, by simply gluing a letter onto the word."

**Interpretation (Opus):** His eight pages, words of two and more letters without a bench (the reading from 9 Nov): start of a paragraph 20 of 38, start of a line 65 of 248, inside a line 254 of 2,067, end of a line 48 of 277. Roughly it is against the share inside a line about 7.6 and 6.7 standard deviations. It holds also by pages: f66r 11 of 31 starts (0.35) against 0.17 inside a line, f58r 16 of 35 (0.46) against 0.17. On f66r these are the starts of lines P1 `pdaiin` (`p|d`), 3 `ykshedy` and 6 `ykeeody` (`y|k`), 11 and 17 `shor` (`sh|o`), 16 `dorshedy` and 29 `dor` (`d|o`), P18 `psheody` (`p|sh`), 23 `sshedy`, 24 `ysheeod`, 32 `lchey` (`l|ch`). At the start of a paragraph almost every word begins with a letter of the row (36 of 38, gallows `p`, `t`, `k`, `f`). The accumulation holds even only among the words in a letter of the row: start of a paragraph 19 of 36 (0.53), start of a line 55 of 180 (0.31), inside a line 140 of 936 (0.15), about 6.4 and 5.9 standard deviations. For words in another letter it is weak: start of a line 10 of 68 (0.15) against 0.10 inside. His reading "setting" is thereby strengthened and it is carried mainly by the first letter from the row. With the sign of the f66r column it has no link (L23).

**Interpretation (agentka kola):** Measurement (probe of 10 Nov, supplemented 23 Nov): a fake wheel composed of random words of the same pages with as many different pairs of letters as the real wheel (300 draws) gives the forced first letter at the start of a line 0.25 against 0.26 and at the start of a paragraph 0.46 against 0.54: a property of the text, the wheel does not distinguish. Weak: the fake wheels are from words of the same pages (wheels from words of other pages not tried), the script is outside the repo.

### L28 · The f66r column as a setting of the beak at the start of a line

**Whose:** Opus + Fable · **state:** failed

**Claims:** The sign of the column at a line of f66r says where the beak of the rotating disc points at the start of the line (at a letter of the row or at a mark of ring 1), and a reader with a greedy decomposition writes the start of the line from that setting.

**Stands on:** `data/results/2026-11-09_column_beak/README.md`, `data/results/2026-11-09_column_beak/f66r_column_run.txt`, `data/results/2026-11-09_column_beak/f66r_moving_run.txt`, `L23`

> !! (RemoteFox, 9 Nov ~18:05, controller chat) "i don't know. probably both?"

> !! (RemoteFox, 8 Nov, forwarded at 12:04, controller chat) "setting an exact angle for me is hard, setting the beak to a letter easy"

**Interpretation (Opus):** A forward test under `1|2|3|4` and the cuts `wlr`. Six indicators: beak of r1, r3 and r4 at the row, thread at the row, beak of r3 and r4 at a mark of ring 1. Two rules of ties: lazily, or single signs from the row. A greedy decomposition from the left, a mirror from the right. A plant with a planted setting passed for 10 of 12 combinations. A verdict is had only by those with resolution and power (0.9 to 1.0). On the manuscript not for all five (p 0.36 / 0.83 / 0.50 / 0.58 / 0.36) and the column does not select even the first word of the line better than a random target. Not even as a mutual angle of a pair, when the thread moves between words (p 0.29 / 1.00 / 0.91 at power 0.90 to 1.00). On l. 5 (I290) the beak of r4 at `y` misses the word `qokeeody` by 32 places. L. 26 (`l`) and 21 (`e`) hold the whole line, but they are matches from the identity test L23 selected after inspection, and under different rules. The verdict holds for the joint hypothesis with a greedy decomposition, it does not cover inner cuts. Under three parts (`12|3|4`, `1|23|4`, `1|2|34`) not either: all 37 combinations with a passed plant at power 1.0, the smallest p 0.057 and 0.077 (`data/results/2026-11-09_fewer_discs/`). Under `12|3|4` the setting from the column holds 1.4 to 1.9 words. On l. 5 in the variant only `s` and `170` of quadrant 4 hold the whole line and the column `y` breaks already at `qokeeody`, the beak is 19 places off. The best target of the beak of r4 at the row lies for 10 of 32 lines between `s`, `170` and `171` regardless of the column. It is the form `qok` + `eeody`, not a setting.

**Interpretation (Fable):** She proposed a forward test, a cell window, resolution first and a third plant without rejection. The column stays a crack: triples ending with the seam of the row, `x` always after 169, 172 or `o` and `f`/`p` as halves of the wheel remain unexplained. The "no" holds only for a setting of the pair pinned at the start of a line, not for the column as such.

### L29 · The turn of ring 1 against r3 and r4 changes at every word

**Whose:** Opus + Fable · **state:** holds

**Claims:** On f66r no setting of the pair of ring 1 with r3 or r4 lasts longer than 2 to 3 words, not even the best possible, and the manuscript lies in the range of a text in which the pair is set anew before every word.

**Stands on:** `data/results/2026-11-09_column_beak/floor_column_run.txt`, `data/results/2026-11-09_column_beak/plant_column_run.txt`, `data/results/2026-11-09_column_beak/README.md`

**Interpretation (Opus):** Under `1|2|3|4`, cuts `wlr`, lazily. The best target holds on the manuscript 2.06 words (r3 against r1) and 2.56 (r4 against r1). The floor, i.e. a pair set anew before every word, gives over 10 seeds 1.94 to 3.06 and 2.06 to 2.72. A text written with a held pair holds 8 and more words, and even with a scribe who cuts differently than a greedy reader 5 to 7. A whole line is held by no pair on the manuscript. With single signs from the row the manuscript after subtracting cracks is indistinguishable from the floor, with 10 seeds. The mutual angle of the pair binds on the manuscript only 6 to 18 % of words, so whether at least it holds cannot be verified. That too is a property of the text under `wlr`. Two readings (with Fable): by direction the sequence of positions is the ciphertext of the next level and changes because it carries letters. Or it is changed by a rule of turning that the reader knows (his autokey), and that is the bottom layer. The choice is his. Inner cuts not covered.

**Interpretation (Fable):** She proposed the floor, without it "after a few words" would be only a phrase. The autokey belongs to the bottom layer. Both readings and the choice belong to him.

### L30 · With three parts the state can be read from the text

**Whose:** Opus + Fable · **state:** failed

**Claims:** When only two discs turn against the block (three parts, mainly `12|3|4` with the row on the block), the reader reads the state of the wheel from the text itself: successive words take the same places from the discs and the moves are visible.

**Stands on:** `data/results/2026-11-09_fewer_discs/README.md`, `data/results/2026-11-09_fewer_discs/pages_continuity_lazy_run.txt`, `data/results/2026-11-09_fewer_discs/plant_lazy_run.txt`, `~/.cache/fable_kola/home_gate_run.txt`, `~/.cache/fable_kola/home_gate2_run.txt`

> !! (RemoteFox, 9 Nov ~18:05, controller chat) "i don't know. probably both?"

> !! (RemoteFox, 8 Nov between 10:10:31 and 10:10:51, controller chat, transcript fdd0c927) "well, then we'll just have to assume that all 4 turn. or three."

**Interpretation (Opus):** A lazy reader over a greedy decomposition: it holds where it stands and turns only when it must. On a planted text (between words one disc turns by a quarter) it does not find the planted moves. After a move it hits them only in 0.16 and 0.41 of cases, because the wheel carries the same piece in more places on the same disc and the nearest copy is almost never the right one. Without a known step it thus does not read the state even on a text that we wrote ourselves. On the manuscript (f66r, f58r) the words read without a move are as frequent as for words shuffled in the line (f66r 0.076 against 0.087). The break of a line and the start of a paragraph do not differ from a space ("no" or "weak"). On a planted text with a carried state the excess shows up as a repetition of the neighboring word (0.061 against 0.017) and a shared piece on the same disc (0.099 against 0.038). A carried state thus looks like babble. The manuscript has neither above the shuffled words: repetition p 0.07 to 0.54, shared piece p 0.48 to 0.88. The null of words shuffled in a line preserves the vocabulary of the line, so it says only that the babble does not stand side by side more often than the line allows, not that there is none. The verdict holds for a state at the strength of a planted text (two of three discs stand at every word), with a lazy reader, a greedy decomposition `wlr` and `12|3|4`. Pieces that have a single copy on their disc and would carry the state: single signs 0.10, longer 0.69. L. 5 has a home setting (r1 at `qokar`, r4 at `oteeody`, beak of r4 at `170` of quadrant 4) and one excursion of r4 for `sheky` (+3.8 places) with a return (−3.4) at the repeated `qokeeody`. The hypothesis of the subagent "a home with an excursion" did not pass Fable's gate (below). The return on l. 5 is forced by the text, because `eeody` is carried on r4 by the single item `oteeody`. A home would in addition give words without a move high above zero, and the manuscript does not have that.

**Interpretation (Fable):** She proposed a breakdown of words without a move into repetition, a shared piece and the rest, and the share of pieces with a single copy on a disc. She pointed out that the recovery gate must be counted by uses of the disc, not by spaces. The babble of l. 5 is a demonstration, not a rule of the page. A home with an excursion is L29 in a weaker coat. She measured it with one number without order as a gate, not as a brief. For every line and disc she took the words that force the disc and counted how many of them one best angle covers. The null is words dealt over the page. Result: there is no home. A planted text with a home gives +0.39 to +0.47 above its null, even with an excursion for every second word. A carried state without a return gives +0.10 to +0.17. The manuscript has f66r +0.04 and +0.05 only for r1 with r2 and for r4 (p 0.05 and 0.08) and f58r nothing. That excess is the construction of the line (frequent shared pieces such as `qok` from `qokar`), not a state of the wheel. L. 5 is not special in that measure.

### L31 · The beaks from the start point to whole words, fragmentation comes only after a few steps

**Whose:** his (idea) + Fable (measure) · **state:** failed

**Claims:** At the start of a paragraph the discs stand in the base position, the beaks lie at the boundaries of items and the scribe copies whole words of the wheel; with every step the disc turns, the beak slides inside an item and pieces fall from the wheel. Words near the start of a paragraph are thus composed from the wheel of fewer, larger pieces than words further on.

**Stands on:** `data/results/2026-11-14_paragraph_start/README.md`, `data/results/2026-11-14_paragraph_start/paragraph_start_run.txt`

> !! (RemoteFox, 14 Nov ~01:45, wheel agent chat) "ok. look, it's not a generator, maybe it would be worth thinking about, if the scribe somehow encrypts by setting, then why does this arise. maybe the beaks at the start point at whole words? and only after a few steps some fragmentation arises?"

**Interpretation (Fable):** With the drawing it fits: in the drawn position the beak of ring 4 (305 to 309°) points at the start of `daiin` of ring 3 (305.6°), at the gap before the start of ring 1 and at the first `o` of the row. On the text it came out the other way around. His four pages, 20 paragraphs, the smallest number of pieces of the output rings 1, 3, 4 per word: the first line of a paragraph 0.508 pieces per sign, other lines 0.460 to 0.472; words from one piece 13 % against 18 to 27 %, whole items 6 % against 9 to 14 %. Against 2,000 draws (as many lines of the page as there are paragraphs, drawn as first) the difference in pieces per sign is +0.042 against −0.003 ± 0.012 (z +3.7, no draw that far). The first line is finer-grained than the rest of its paragraph in 17 paragraphs of 20, even without the words with `p`/`f` (0.505). It is not fragmentation step by step, it is a step at the end of the first line: words 1 to 9 from the start of a paragraph 0.505 to 0.531, from the tenth 0.455 to 0.477. Limits: "pieces" are exact pieces of the wheel, a word of the wheel with an inserted sign is counted by the measure as cut; the wheel behaves as a sample of the words of the book, so the difference may be only a different vocabulary of first lines (`p`/`f` carries the whole first line of a paragraph). A crack remains: the first line of a paragraph is a different regime, a gallows takes place 9 of the row there (`p`/`f`, the quadrant axis) in place of 7 and 11 (`k`, `t`), even inside a bench (`cph`/`cfh` 9× of 15 on the first line, `ckh`/`cth` 1× of 38).

### L32 · The first line of a paragraph goes along a section of a ring and says where on the wheel we are

**Whose:** Fable · **state:** failed

**Claims:** The first lines of paragraphs copy a section of a ring with small edits (an item of the wheel and a sign or two extra), so the text itself says the setting of the paragraph.

**Stands on:** `data/results/2026-11-14_paragraph_start/README.md`, `data/results/2026-11-14_paragraph_start/paragraph_start_run.txt`

> !! (RemoteFox, 14 Nov ~04:20, wheel agent chat) "also how could it have come out the other way around when you claimed that at the start of paragraphs there are whole words? that makes no sense"

**Interpretation (Fable):** Seen by eye on the three first lines of f66r: l. 50 after the start of ring 3 (`pdaiin oteedy opchedy` against `daiin otey ofchey`, October experiment 1), l. 63 after its end (`…daiin`, `otalor`, `dar odair` against `daiin aiin otal daro`, experiment 22), l. 67 after the second quadrant of ring 1 (`shofol` = `sh` + `ofol`, only after inspection). Measured over all first lines of four pages: a word that carries a whole item of the wheel (3 and more signs) and at most two extra signs is 21 % of words on the first line, 26 % on the second, 27 % on the third, further 24 to 27 %; against drawn lines from −1.6 (210 of 2,000 draws equally far). Only the first three words of f66r.50 hold (`daiin` + `p`, `otey` + `e d`, `ofchey` + `d`) and f86v5.7. Not even "first lines carry pieces with a single place on the wheel" holds (38 % of words against 41 to 43 %, z −0.9). I generalized three words into a property of first lines; his objection was right.

### L33 · The bench is a signal: another quadrant, a setting, or a different disc than normal

**Whose:** his (interpretation) + Fable (measure) · **state:** Fable: in the family of two rotating discs weakly failed in all three meanings (without a planted text); the sections between benches an open anomaly

**Claims:** A bench with a gallows tells the reader something: that the quadrant of the row changes, that the wheel is set anew, or that a different disc than normal is taken. What it says is visible in what is written after it.

**Stands on:** `data/results/2026-11-14_dial_quarters/README.md`, `data/results/2026-11-14_dial_quarters/dial_quarters_seeds_run.txt`, `data/results/2026-11-14_dial_quarters/dial_quarters_first_run.txt`, `data/results/2026-11-14_paragraph_start/paragraph_start_benches_run.txt`, `data/results/2026-11-14_bench_letter/README.md`, `data/results/2026-11-14_bench_through/README.md`, `I215`, `I251`, `I252`, `I333`, `data/results/2026-11-19_bench_sides/README.md`, `I343`

> !! (RemoteFox, 14 Nov ~04:00, wheel agent chat) "you keep ignoring cth and the other benches; they tell you something. a setting, a different disc than normal, another quadrant, something like that. it needs to be evaluated and counted with"

> !! (RemoteFox, 14 Nov ~04:00, wheel agent chat) "if it could be tried forward, or brute-forced, then i'm for it, but i want to get somewhere"

> !! (RemoteFox, 10 Nov ~20:40, wheel agent chat) "about the bench we have several theories; maybe it is a mark of a jump to another quadrant in ring 2, maybe it is a jump to another ring, maybe it is a setting of the ring somewhere else, idk"

**Interpretation (Fable):** Since 13 Nov everything was counted over words without a bench and the bench only freed up a position; he was right. Over the drawn wheel the bench as a signal was measured already on 1 Nov (I251: another quadrant nor a re-setting; I252: the bench interrupts a run of units; I215: a gallows in a bench behaves like a gallows with `e` after it), in the whole book and in the reading `ch` = `ee`. On his four pages there are 53 benches (`ckh` 15, `cth` 23, `cph` 12, `cfh` 3). Before a bench in a word stand `ch`, `sh` or `qo`, after it the end of the word (`y` 18×, `ey` 8×, `dy` 7×, `edy` 6×). `k` against `t` in the bench does not change what follows in the word (`y` after `ckh` 7 of 15, after `cth` 10 of 23), and `cph`/`cfh` stand on the first line of a paragraph 9× of 15, `ckh`/`cth` 1× of 38: a gallows in a bench is the same sign as outside it, the bench is an extra signal. A forward test in the family of two discs of 13 Nov (1,159 procedures, words with a bench are counted): the quadrant of the row in which the mark of the disc stands is a state that changes only at a bench; against the same number of changes at drawn words. A quadrant further: median from −0.38, 47 of 200 draws read as a text equally or worse. Quadrants set anew: median from −1.34, only 4 of 200 draws equally low; the clustering of benches explains about a third, the rest I do not know. The disc with which the word starts, swapped at a bench: median from +1.41, 20 of 200 draws equally or better, and the distribution of benches explains it; a word with a bench itself is not written more often than others from the opposite disc (5.8 % against 5.6 %). Holding a quadrant at all costs most of the words: the program from l. 5 writes with a free quadrant 327 words of 1,135, with one pair of quadrants per page 128, with a step by a quadrant at benches 101. The third meaning, a setting: a gallows in a bench as a letter that the reader sees (a sign of the row at which the mark of the disc is set: `k` place 7, `t` place 11, `f`/`p` place 9), and the piece right after the bench as its piece. Against all 4,080 assignments of three other signs of the row: of 2,318 pairs procedure and disc the own reading is not even once among the best percent (23 would be expected even with a wrong reading, the true letter would be first at its procedure), the smallest share 0.019; with gallows dealt anew among benches the same comes out. The best procedures write after `k` and after `t` the same `y`, `ey`, `dy`. Limits: the test has no planted text and the family itself did not pass on 13 Nov (I314 to I320), so it is a weak "no" for this form, not for benches. A bench read through (14 Nov, I333; solver without a program, wheel `12|3|4`, one disc between neighbors): the row is not torn at benches more than elsewhere (9 of 46 pairs with a bench, dealt pages 0.233) and a gallows from a bench does not go from the row more than a bare one (0.241 against 0.148); a weak no without a planted text, the solver is free.

**Interpretation (agentka kola):** Measurement of 19 Nov (I343, without a planted text): words around a word with a bench against words around the same bare gallows, on his four pages and in ZL A and B. The effect of a bench reaches only one word and there it is the seam of I330 (after `-n` a bench at the start of a word); the line before a bench does not differ from the line after it and `p`/`f` does not switch across a bench `ckh`/`cth`. A bench as a change of quadrant or setting is not visible in the surrounding text (a weak no). A trace selected after inspection: after a word with a bench inside `ch` does not begin (A 0.09 against 0.32), in B not.

### L34 · Joints lie on the wheel on one ray

**Whose:** wheel agent · **state:** failed

**Claims:** Pairs of signs that the text writes inside a word and that no item of the wheel has (joints) arise by joining two pieces across a ray: at some turn of two rings the joints lie on one ray and the prohibitions do not, so the turn can be read back from them.

**Stands on:** `I344`, `I345`, `data/results/2026-11-19_joints/README.md`

> !! (RemoteFox, 19 Nov evening, before 19:32, wheel agent chat) "when you see what follows what and what never follows, maybe even at the level of a trigram or a sign … aren't we able to somehow reconstruct backwards the way the wheel is used?"

> !! (RemoteFox, 19 Nov evening, before 19:32, wheel agent chat) "yes, ok, good idea … can you do it then?"

**Interpretation (agentka kola):** Inside a word there stand 0.84 / 0.80 / 0.88 of pairs inside an item (four pages / A / B), the joints are a short list the same in A and B (`sh·o`, `ch·d`, `k·ch`, `l·a`, `l·d`, `l·o`, `y·k`, `l·ch`, `d·o`) and the prohibitions are firm (`o·o`, `a·e`, `a·a`, `i·e`, `e·i`, `e·l`, `ch·l`, `d·i`). The turn of two rings by 0.5° that puts the most joints on a ray: in all 48 combinations in the range of wheels with a rotated ring in a different order, the best 4 of 40. A joint as a boundary of neighboring items along the circumference not either. Failed weakly, without a planted text; the table of joints and prohibitions stays as a sieve.

### L35 · Pieces of a word at angles: the thread, a cut above a sign of the row, a sign of the row + a piece

**Whose:** wheel agent · **state:** failed

**Claims:** A word chopped into pieces of the wheel gives away the position: the first piece ends at the ray where the next begins (the thread), a cut inside an item of ring 1 falls above a certain sign of the row, or the word is a sign of the row and a piece from the ray of its copy.

**Stands on:** `I348`, `I349`, `data/results/2026-11-19_joint_pieces/README.md`

> !! (RemoteFox, 19 Nov evening, wheel agent chat) "good, so chop it up and try the hypotheses again"

> !! (RemoteFox, 19 Nov evening, in the middle of the work, wheel agent chat) "now we tried with a side thread to count with words not having to be written exactly; if you copy it, which you must, because you won't be cutting up the little book (and nobody cut it up), then it must work somehow without an exact dependence on angles"

> !! (RemoteFox, 19 Nov 19:32, wheel agent chat) "it's not a bug, just a thing that is practical like that and we have to take it into account, the wheels imho keep rotating, but somehow it must be used in a way that allows an approximate redrawing"

**Interpretation (agentka kola):** A word has 2.07 to 2.25 pieces, a third of the pieces is one sign. The thread (1 to 8 turns by 0.5°) on four pages best 2 of 30 wheels with items in a different order, in language A 8 of 30; "a cut never above the beak `v`/`x`" comes out even for a tenth of other turns of ring 1, the excess above `d` is the single cut `qok|ar`; a sign of the row + a piece in the drawn position as a turned one. By his sentence the procedure cannot stand on exact angles: the reader redraws the wheel and will not have exact angles. The "no" here is mainly a confirmation that angles read nothing.

### L36 · Pieces by items: a walk along a ring and an item under an item

**Whose:** wheel agent · **state:** failed

**Claims:** In units that survive a redrawing of the wheel, the next piece of a word comes from an item a few places further along the same ring, or from an item of another ring that lies under the item of the previous piece at one of 68 turns by whole signs of the row.

**Stands on:** `I350`, `data/results/2026-11-19_joint_pieces/README.md`

**Interpretation (agentka kola):** Neighboring pieces of 2 and more signs that stand in at most three items. A walk by k = −3 to +3 items: above another order of items only ring 4 by one item, a few pieces (neighbors of ring 4 across the seam, I327, I328). An item under an item: 36 tests, the best twice 1 of 40. Failed weakly, without a planted text.

### L37 · A count instead of an angle: something tells the scribe how many signs to take from an item

**Whose:** his (idea) + wheel agent (measure) · **state:** open

**Claims:** The scribe copies a fixed number of signs from an item (like the third sign from the left) and something tells him how many; a count, not an angle, survives an inexact copy of the wheel.

**Stands on:** `I351`, `I352`, `I353`, `data/results/2026-11-19_joint_pieces/README.md`

> !! (RemoteFox, 18 Nov between ~13:20 and 15:05, wheel agent chat) "babble simply cannot work by omitting a sign. and we know that it must somehow cut words, because otherwise you can't write anything that is on the wheel. what could work is that by something you take a fixed number of signs? like that something tells you that for qokeeody once you take this many and another time only qokeody"

> !! (RemoteFox, 19 Nov evening, wheel agent chat) "yes, more like something would tell you where you are to cut it, like the third sign from the left"

> !! (RemoteFox, 19 Nov evening, wheel agent chat) "couldn't it be determined by which quadrant the wheel is turned to? like if it gives 1-4 then it correlates with quadrants and rings and so on, no?"

> !! (RemoteFox, 19 Nov evening, wheel agent chat) "very interesting, verify and so on"

**Interpretation (agentka kola):** An item is cut at a dominant place: the head has 3 signs in 0.53 / 0.51 / 0.54 (all cuts equally would give 0.22 to 0.24), the tail 2 or 3 signs in 0.79 to 0.88 (`qok|ar`, `pch|chy`, `ok|eey`, `dai|ir`, `ched|aiin`). What determines it was not found: the end of the previous word takes off as much as a dealt one, neither the quadrant nor the ring of the item determines the place of the cut (a pattern 2–3–2–3 by quadrants, seen after inspection, failed in the cleanliness check) and one fixed seam per item does not write many more words than random seams. My reading of the evening of 19 Nov, that the place of the cut is a property of the item and only which ancestor joins which ending is variable, did not stand up thereby: "3 signs from the left" describes the pieces after chopping, the text does not write it forward. What the scribe counts stays open; task T159.

### L38 · The initial `q`, `ch`/`sh` and the final `dy` are marks outside a piece of the wheel

**Whose:** wheel agent · **state:** holds

**Claims:** A word is a piece of one item of the wheel and marks to it: `q` at the start, `ch` or `sh` before the piece (or right after a gallows) and `dy` at the end. The high place has four main values `ok`, `ot`, `ch`, `sh`.

**Stands on:** `I354`, `I355`, `I356`, `data/results/2026-11-19_word_marks/README.md`

> !! (RemoteFox, 19 Nov evening, wheel agent chat) "okay, continue, then try to somehow use it with regard to the use of the wheel"

> !! (RemoteFox, night of 19 to 20 Nov, before 01:16, wheel agent chat) "shove it on top of your stuff if you have things to verify"

> !! (RemoteFox, night of 19 to 20 Nov, before 01:16, wheel agent chat) "or if other theories occur to you … shove that into the pool too"

**Interpretation (agentka kola):** Without `q`, `ch`, `dy` the word is one run of one item for 0.39 / 0.39 / 0.45 of words against 0.20 / 0.27 / 0.21; among triples of marks that take out a similar number of signs, 3rd of 397, 90th of 791, 1st of 259. It holds weakly, without a planted text, and the marks were selected after looking at the chopping. They do not say the ring or the quadrant of the piece. In the frame of an item after `o` stand only `k`/`t`, without `o` almost only `ch`/`sh` (B `oXe`: `k` 393, `t` 231; `Xe`: `ch` 493, `sh` 430). A cut of a word with an initial `q` and a final `dy` outside the symbol is since 20 Nov in the family `state_more` (cuts `start`, `start,end`, `high`, `high,end`) and waits for the pool.

### L39 · The start and end of a word from items side by side or one under another

**Whose:** wheel agent · **state:** failed

**Claims:** The start of a word (up to the high place) is the start of one item and the end of the word the end of another; those two items lie along the ring side by side, or one under another at a turn by whole signs of the row; the same between the end of a word and the start of the next.

**Stands on:** `I357`, `data/results/2026-11-19_word_marks/README.md`

> !! (RemoteFox, night of 19 to 20 Nov, before 00:26, wheel agent chat) "ok, go on with it"

**Interpretation (agentka kola):** 309 / 3,572 / 6,527 words can be placed. Inside a word nothing above another order of items, the best 1 to 3 of 40 and every time a different pair of rings. Across a space only ring 4 repeats, which is the same thing as I327 / I328 (the boundary of items of ring 4 as a seam), which after a check against the frequencies of single signs does not hold. Failed weakly.

### L40 · `l` in the middle of a word is a seam without a space, `y` in front stands in the place of a prefix

**Whose:** wheel agent · **state:** proposed

**Claims:** A joint after `l` in the middle of a word is the same transition as after `l` at the end of a word across a space (a seam, only without a space); `y` at the start of a word stands in the place of the prefix `o` / `qo`.

**Stands on:** `I347`, `data/results/2026-11-19_joints/README.md`

**Interpretation (agentka kola):** After `l` in a joint follows almost the same as across a space (distance of the distributions 0.35 / 0.36 / 0.30, the smallest of all signs; in a joint only `q` and `k` are missing). After `y` inside a word stands a bare gallows (`k` 0.52 to 0.53), across a space `q` or `o`. A description without a null; the interpretation is mine, not measured.

## What is next

*The tasks and the order are from the dumps of the agents (Opus (c), Fable B), not his words.*

- **LU1 · Brief four discs: `1|2|3|4` into the default groupings, a move solver (free mode and step), the state of the wheel at every word (under the thread, at the beak), a test of the tool on two plants, a demonstration of f66r l. 5 and 13 word by word** · for L14, L16 · who: subagent (worktree ctyri_disky), brief by Opus · state: running since 11:14. Brief `voynich-provoz/predavky/zadani_ctyri_disky_2026-11-08.md`.
- **LU2 · Step A from one place: the candidate "pieces along the thread from the outside in, at most one from each disc", or whatever the demonstration from LU1 shows** · for L15, L16 · who: Opus with Fable · state: waiting for LU1.
- **LU3 · Loop: step A unchanged along the lines of f66r, f58r and its further pages; written and unwritten words, where it breaks, step B with the reason, A + B one line lower** · for L16 · who: Opus with Fable · state: waiting for LU2.
- **LU4 · At a line transition the turned disc with the item that is being copied from stays (r4 with `oteeody`), and only the others turn: l. 6 of f66r with δ r4 from l. 5 and free δ r2, δ r3 against the words dealt between the lines** · for L25, L14 · who: Opus (proposal 11:23), Fable objects · state: waiting for the step with the rule. A test with the four-disc tool from LU1. Baseline 13:01 (Opus, Fable agrees): over the free envelope under `1|2|3|4` "holds the disc" has no power. The reading position on the disc shows only which rare glyph the word wants (the shared pairs r1 are words `qo-` with the `q` of `qokar`), and the turn does not determine a word with a free composition (random pairs of words agree in 75 to 97 %). Rules without state (from the outside in, fewest pieces) constrain the turn only for 2 to 8 % of the words of f66r and f58r. It is measured only under a rule of choice by the state of the wheel, in the step mode of the tool.
- **LU5 · Inventory of cracks on his eight pages: a token that no redistribution of spaces composes from words of the book, and a token that under `1|2|3|4` cannot be made from one position in any division; classes by skeleton** · for L18, L19, L20 · who: Fable (in the brief of LU1, section 1) · state: proposed.
- **LU6 · Direction of dependence of the glued-on glyph: does it belong to the positions of the following word (a setting), or of the preceding one (a conditioned copy); case by case from the envelope** · for L18 · who: Fable · state: proposed. A listing of words, not a verdict.
- **LU7 · `p`/`f` at the start of a paragraph against the quadrant of the wheel (paragraphs in `p` in quadrants 3–4, in `f` in 1–2)** · for L22 · who: Fable · state: proposed. A listing, not a verdict.
- **LU8 · The f66r column against the glued-on glyph: does the glued-on glyph in the middle of a line equal the sign of the column for that line?** · for L23 · who: Fable · state: done, failed. At the level of chance: 2 of 32 lines of f66r against an expected 2.84, f66r.75 was a selection after inspection (L23).
- **LU9 · `dolarshydor` as `dolar,<sh>y,do{r|s}` into his reading of f66r** · for L20 · who: controller · state: waiting.
- **LU10 · Words that do not go even with four discs: what would write them, once step A exists** · for L19 · who: Opus with Fable · state: waiting for LU2.
- **LU11 · Axes for later: a shift of the thread as one move (all reading positions at once), discs stacked on top of each other (`stacked`)** · for L14 · who: — · state: parked.
- **LU12 · The whole book and a map of confidence in ZL by transcribers** · for L20 · who: — · state: not being done. His 10:58:59 (Fable chat, transcript 55f65e9a) according to the Fable dump: "I don't give a fuck about that right now".
