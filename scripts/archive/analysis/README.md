# Archive of measurements

Old measurements of the project: statistics, comparisons with languages, tests of the seam, pages and wheels from 1 to 29 Oct 2026. It is a frozen record, like the rest of the [archive](../README.md): it is not run, nothing is imported from here and a result is reproduced by checking out the commit that the FAKTA line cites (the FAKTA column).

Most of them read the EVA transcription or arose before the canon of reading of 19 Oct 2026 (a word is composed of the steps of the wheel, the manuscript is read only in the wheel alphabet with alternatives). Their numbers therefore hold only in the reading in which they arose. None of them goes to the pool or into a new measurement without a rewrite over `box.sources` (reading through the canon, data only from there).

The column "rewrite" (in the manifest `prepsat = true`) marks measurements whose fact holds the current picture (✔ in `docs/smer.md` or in `remotefox/remotefox_sifra_zjisteni.md`): candidates for a rewrite over the boxes, not finished results in the canon.

283 files, sorted by the topics of [INDEX.md](../../INDEX.md).

## Wheel f57v (41)

| file | what it does | FAKTA | rewrite |
|---|---|---|---|
| `f57v_aligned_pair.py` | Turns the inner wheels (rings 3 and 4) so that two signs before the lines of a word from the f66r column stand against each other, and for every place of the row prints what stands on the ray in the four quadrants. |  |  |
| `f57v_centre_languages.py` | Asks whether the eight inscriptions in the centre of the wheel are words of a European language written sign by letter: looks for a one-to-one sign-letter assignment (sudoku) against nulls from paragraph words. | I97 | ✔ |
| `f57v_device.py` | Reads f57v as a literal drawing of discs: six questions (a rule from the marks onto the start and end of a word, the row of seventeen as the edge of a disc, empty bands, the fourth ring, eight inscriptions, three trial machines). |  |  |
| `f57v_empty_bands.py` | Fits the circles of the eight rings of the wheel and measures the widths of the seven bands between them, the darkness of points in the bands, the comparison of the column of marks of f66r with the circumference of the bands and whether the wheel carries a second row against the row of seventeen. |  |  |
| `f57v_hook_shapes.py` | Asks whether the hooks of ring 4 that the transcription reads r and s are one shape or two: cuts them out blind with control signs and evaluates the answers of four readers (model runs). | I79 |  |
| `f57v_index_setting.py` | Tries Alberti's index: after every word the beak in ring 4 is set under the last sign of the word and the next word is read as places of the row above its signs; measures the agreement of the output and the share of readable signs. | I93 |  |
| `f57v_items.py` | Asks what the items, single glyphs plus a word, on f57v say (is the word made from them, indexed, or do the signs belong to the word before them): every notion is a rule computed on all items with checks. | I31 |  |
| `f57v_mark_gaps.py` | Measures on the scan the gaps between marks in rings 1 and 3 (the widest section without ink) by the kind of pair and asks whether they are like gaps between words, or smaller, like between the letters of a word. | I60, I87 |  |
| `f57v_mark_pairs.py` | Asks whether pairs of marks in the rings of f57v are substitutions: where their glyphs stand in words and whether a word beginning with the first glyph has a twin with the second in its place; plus a figure. | I37 |  |
| `f57v_mark_readings.py` | Tries thirteen readings of a group of marks on rings 1 and 3 against the table of the seam of the text: which reading (the mark belongs to the word before, the pair is itself the seam, the marks are nothing) makes the wheel say what the table says. | I90 | ✔ |
| `f57v_marks_seam.py` | Asks whether items mark-then-word are examples of the seam: does the word after a group of marks begin the way words of the text begin after a word ending in the last mark of the group, against words shuffled among groups. | I38 |  |
| `f57v_quarter_words.py` | Asks whether the four quadrants of the wheel differ in what stands in them, and whether the inscriptions of the centre go with the quadrants that they connect; the unevenness of the table against shuffling the items within a ring. | I73 |  |
| `f57v_reading_direction.py` | Asks whether the text of rings 1 and 3 is read right to left: separately the glyphs inside a word backwards (a word in the text, an ending, a valid form, a pattern, a model of neighbouring glyphs) and the order of words. | I69 |  |
| `f57v_rewrite_rule.py` | Asks whether the first quadrant of ring 3 is a record of a rewriting rule with two examples (two marks, then a word beginning with the first and ending with both around one centre): on the wheel and in the book. | I68 |  |
| `f57v_ring1_gaps.py` | Are `sa`, `l`, `y` at the start of ring 1 one word or three items? Measures on the scan the gaps in the ink of the unrolled ring and ranks them among the gaps inside items and between them. |  |  |
| `f57v_ring1_start.py` | Is `sa l y` at the start of ring 1 one widely written word, or three marks? Measures the gaps between neighbouring items of the ring and cuts the join of the ring out of the scan. |  |  |
| `f57v_ring3_second_place.py` | What does ring 3 have under the four 171 of the row, as drawn and after a turn by the second place? Counts how many turns of ring 3 give under the 171 of the row equally many words with a gallows and `e`. |  |  |
| `f57v_ring_order.py` | Are rings 1 and 3 one text read from ring 3 onward by ring 1? Measures the gap in the seam of the ring, the width of a letter along it, the neighbours around the start and the distance of shared things in angle against a turned ring. | I67 |  |
| `f57v_seam_on_wheel.py` | Is the wheel a table of the seam? The pairs last-first glyph of neighbouring words of the text are compared with pairs of neighbouring items of the wheel in four directions and in all six forms of the text. |  |  |
| `f57v_sign_search.py` | Where else in the manuscript does the sign of the twelfth place of the row stand? Searches by the shape of the ink on all the scans for pieces similar to four patterns (cosine similarity, turn) and composes the most similar onto a sheet. |  |  |
| `f57v_two_wheels.py` | The f57v wheel taken as two wheels of two bands each: where it can be split, what each wheel carries and what agrees on one ray when the inner wheel turns by STEP degrees. |  |  |
| `f57v_words.py` | The words of the f57v wheel in the rest of the manuscript: which stand only on the wheel, where else, how often first or last in a line, where `dairal` stands and on which pages the rare words of the wheel accumulate. | I64, I65, I66 |  |
| `f57v_words_among_kinds.py` | Are the words on the f57v wheel written like the text of paragraphs, like labels, like texts in circles, or like none of them? Measures the share of words nowhere else, frequent elsewhere, of the pattern and of the beginnings `o` and `q`. |  |  |
| `line_position_profile.py` | Does the place of a word in a line carry what the third ring of the wheel shows as a sequence: the count of `e` and the loop of the gallows? A profile by places from the start and from the end against a random order of words. | I96 |  |
| `line_setting.py` | Is there a setting of the device that changes with every line and is nowhere written down? The agreement of two places of the same line against the same place of another line of the same page, without knowledge of the wheel. | I91 |  |
| `mark_pairs_in_text.py` | Does the text of one scribe do something with pairs of marks from the f57v wheel that it does not do with other pairs of glyphs (reading the pairs as rewriting rules)? 56 numbers for every pair, a planted rule. | I76 |  |
| `mark_pairs_inverse.py` | If the pairs of marks from the wheel are read as rewriting rules: do two edges of a word alternate on the same remainders, or did one replace the other? The overlap of the sets of remainders against the hypergeometric expectation, z-score. | I94 |  |
| `quarter_automaton.py` | Asks whether the centre of the wheel is an automaton over the four quadrants of the row on the pages f66r, f49v, f58r, f85r1, f85r2: `f`/`p` as a fingerprint of half of the state, an HMM with 4 states tied to the content of the quadrants against 19 shuffled wheels, the inscriptions of the centre as conditions of the transition (Mealy), the gallows `k`/`f\|p`/`t` as a fingerprint of the position; a check at the size of the pages. | I166 | ✔ |
| `quarter_graph_walk.py` | Asks whether the text walks along a line through the quadrants of the wheel by jumps of a transition graph (classes E, EA, A, N) and whether a word is the output of a transition (Mealy) or of a state (Moore). | I101 | ✔ |
| `quarter_walk.py` | Asks whether a quadrant of the wheel is a state that moves forward along a line: the class of a word E, EA, A, N by `e` and the `a` family, the share of forward steps against shuffled words and a control stream. | I95 |  |
| `quarter_walk_position.py` | Asks whether the forward shift of the classes E, EA, A along a line survives a null model that holds the place of a word in the line (exchange of words between lines only at the same position). | I95 |  |
| `readers_f57v.py` | Tabulates the answers of five blind readers of the centre of f57v, turned back onto the page by the key of the turn: from where each figure is visible and who points at whom. | I33 |  |
| `row_shift_geometry.py` | Where the shifts of 1, 3, 6, 10 places of the row come from that the motion solver learned (`solver_kolo_motion` M3a); two cheap readings without an HMM. | I157 | ✔ |
| `wheel_alphabet.py` | Is the wheel on f57v an alphabet of settings? Compares the glyphs of the single signs in rings 2 and 4 with the glyphs that serve in the book at the margin (before a line, before a paragraph, at the start of a label). | I44 |  |
| `wheel_part_gate.py` | The gate of the unit word part ↔ wheel item: the share of types and tokens of beginnings, cores and endings of the manuscript (A, B) equal to the text of an item (exactly, after the canon, two neighbouring items) by rings, the coverage of words against a null (glyphs of the ring shuffled preserving lengths) and a planted machine; reading of benches `--sh bench. |  |  |
| `wheel_periods.py` | Is a turning wheel visible in the text? Looks for the period of the wheel P in rows of front pieces, counts of e and back pieces of words by hands through folding with a lag. |  |  |
| `wheel_ring3_parts.py` | What does the trace of ring 3 carry in the gate of word parts: the contribution of each part and the exclusion of each item, two nulls (shuffled glyphs, items of the other rings of the same length), five forms × halves of pages, a check by planting, the share of the information of the seam. |  |  |
| `wheel_ring4_step.py` | Does the step along ring 4 of the f57v wheel say the seam of hand 1 and does it depend on the reading of the ring? The rule of the last glyph on ring 4 and the first glyph a fixed number of places further in four readings. | I81 |  |
| `wheel_skeleton.py` | Does the wheel say which glyphs are letters? Words are reduced to signs of the wheel and the rest, and the linkage of a skeleton to the next skeleton at a distance of 1 to 3 in a line is measured. | I35 |  |
| `wheel_two_rings.py` | Is the seam a pair of rings of the wheel turned against each other? The last glyph of the previous word is looked for on one ring, the first glyph of the word stands on the other after a turn by phi. | I80 |  |
| `wheel_two_rings_hooks.py` | The narrowed test of two rings (wheel_two_rings.py) again with three hooks of ring 4 read r instead of s; nothing else changes. | I80 |  |

## Folio f66r and columns of marks (35)

| file | what it does | FAKTA | rewrite |
|---|---|---|---|
| `column_f49v.py` | Asks what the margin glyph of f49v says about its line: do lines under the same glyph share a group of glyphs in the first or any word, and are lines at the same place of three cycles more alike. | E18 |  |
| `column_f66r.py` | Asks whether the column of single glyphs on f66r goes in the order of the f57v ring: the number of steps back, steps forward and the longest run forward; compared with the column of f49v and with shuffled glyphs. | E22 |  |
| `column_ring_order.py` | Finds out whether the column of glyphs at the margin of f49v and the ring of f57v give shared glyphs in the same order: the longest run preserving the order of the ring against all 720 orders of six glyphs. | E22 |  |
| `f66r_across_the_centre.py` | Where does a straight line from the sign before a line of f66r through the centre of the f57v wheel land, and do the words of the line agree with the words read from the landing place onward? Compares with the other signs of ring 4. |  |  |
| `f66r_along_rings.py` | Does the text of f66r run along the text of the rings of f57v? Looks for the first words of ring 3 in the text of the book, the most similar item of the wheel to every word of the folio and the longest common run along rings 3 and 1. |  |  |
| `f66r_column_alone.py` | What do the two columns of f66r say about themselves without the lines of text? Examines variants of a word with the signs of the group, whether the column of words is continuous text by the seam and whether the column of signs can be read as a chain. | I77 |  |
| `f66r_column_line_edges.py` | Are the words of the f66r column words of the edges of lines? Counts how often a word is the last and the first in a line in the paragraphs of the book, against words of the same frequency, length and shape. | I86 |  |
| `f66r_column_words.py` | What are the words of the f66r column made of, when each lies on its item of ring 4? Watches whether the item is a letter of the edge of the words of the book, and where on the wheel the words beginning with `qo` stand. |  |  |
| `f66r_compound_signs.py` | What stands behind the hypotheses about compound signs: items of the wheel with a crossbar in the bench and with `a` plus a closing sign, words of f66r with such a crossbar decomposed in three ways and the counts of their occurrences in the book. |  |  |
| `f66r_counting.py` | Is the sign of the f66r column a count? Counts off the place of the sign in the row of seventeen along ring 1, 3 or 4, or along the line, and tests the agreement of the start of a word with the item, against a null distribution. | I83 |  |
| `f66r_f_and_p.py` | Where `f` and `p` stand in the text of f66r: prints by paragraphs and lines every word of the folio with `f` or `p` and marks the first word of a paragraph. |  |  |
| `f66r_gallows_and_e.py` | The lines of f66r with only the gallows of each word and the count of `e` after it (a gallows inside a bench as a capital letter); a sheet for viewing, nothing is counted. |  |  |
| `f66r_letter_play.py` | A cheat sheet for a game with letters: for every word of the f66r column and the sign next to it all the places of the wheel where the sign stands alone, with the neighbours on the ring and the items on the same ray. |  |  |
| `f66r_line_decoding.py` | The lines of f66r pulled through the f57v wheel with the sign next to a line as a setting: the first words of a line decomposed into beginning, core and end, the items of the wheel in the line and the signs of the row on their ray. |  |  |
| `f66r_line_parts.py` | What does the sign before a line of f66r (and the word of the column on the left) do with the words of the line? Looks for which parts of words (beginning, core, end, first and last glyph) are missing or surplus, if a rule sign → event exists. | I72 |  |
| `f66r_lines_alike.py` | Are the lines of f66r variants of one sentence and do they hold the same number of words for some reason? The similarity of words at the same place of two lines and the variance of the number of words in full lines against shuffling. | I78 |  |
| `f66r_lines_from_wheel.py` | Does the sign before a line of f66r say from where on the f57v wheel the words of the line are taken? Looks for whole words of rings 1, 3 and 4 in the line and measures the distance of their places from the places of the sign. |  |  |
| `f66r_match_calibration.py` | How often does the search from `f66r_wheel_match` find a match as good as the f66r folio where there is none? Calibration on random folios from the words of the book and signs next to wheels without a relation. | I70 |  |
| `f66r_paragraphs.py` | Where in the paragraphs of f66r and f49v the numbered signs of the column stand, what stands on the second lines and how similar are lines at the same place of two paragraphs? Counts against an exact null distribution. | I82 |  |
| `f66r_reduced_alphabet.py` | Is the folio f66r read by two f57v wheels after reducing the alphabet (a bench as two `e`, the `a` family as one sign)? Tries again the sign by sign reading by the row and ring 4. |  |  |
| `f66r_rewrite_rules.py` | Fifteen pairs of f66r (a word of the column and the signs next to it) as model examples of the aid: which rewriting rules do they show? Divides the words into beginning, core and end and looks for leaked and missing signs. |  |  |
| `f66r_ring_stretch_of_line.py` | Is a line of f66r a section of an f57v ring written again with changes? Looks for the best run of the words of a line against the items of a ring in the direction and against it, with a tolerance of one glyph. |  |  |
| `f66r_setting_by_sign.py` | Does the sign before a line of f66r set two f57v wheels? Reads a line as a cipher disc through the setting of the inner wheel by the sign and measures whether the lines fall into one alphabet, against signs dealt anew. |  |  |
| `f66r_sign_address.py` | Is the sign before a line of f66r an address on the f57v wheel? Reads a line from the ray of the place of the sign onward in the direction and compares how many words the place of its own sign gives against the places of all the others. |  |  |
| `f66r_sign_pairs.py` | Reads the column of marks before the lines of f66r by twos as pairs of settings and asks whether both marks of a pair stand together on the f57v wheel (next to each other, on a ray, opposite), against a null reshuffling into pairs. |  |  |
| `f66r_signs_under_numbers.py` | Asks whether the marks before the lines of f66r are the letters that in Alberti's disc stand under the numbered signs of the f57v row (169 to 172), by quadrants of the wheel. |  |  |
| `f66r_stateful_wheel.py` | Stateful Wheel: the wheel turns during writing (per sign, per word, a walk by quadrants, by an item, a glyph, the length of a piece, a letter), programs of up to five moves at 68 turns. The Rosetta (Latin `u en mue clef` → the inscription above it, the key as a constraint problem), Parallel Line (two lines of a block = the same sequence of items from two starts), Page Key (one program and key for the whole f66r, a gate and a language judge); planted checks, a shuffled wheel, random targets. | I129 |  |
| `f66r_wheel_match.py` | Shifts the fields from the f57v wheel (items, words and signs of the rings, the row) against the fields from the f66r folio (the column, words, lines) and counts matches of signs against the null. | I70 |  |
| `f66r_words_from_circles.py` | Asks whether the column of words of f66r is nearer to the f57v wheel than to any other circular text of the manuscript, by the similarity of words to the shapes of the rings against a sample of equally frequent and long words. | I85 |  |
| `f66r_words_from_wheel.py` | Measures whether the words of the f66r column are more similar to what is written on the f57v wheel (items and runs of items of rings 1, 3, 4) than equally rare and long words of the book. | I84 |  |
| `glossary_f66r.py` | Asks whether the pair of columns on f66r is a glossary: a word ends or begins with the glyph next to it, words at the same pair of glyphs resemble each other and a word has a twin on the page. | I25 |  |
| `leaf_sign_line.py` | Does the sign before a line on f49v, f76r and f66r say something about the whole line, not just the first word? Compares lines with the same sign with lines with a different sign in four profiles, the null is shuffling the signs. | I104 | ✔ |
| `line_start_seam.py` | Is an extra letter before the first word of a line the same as the last glyph of the word before it, i.e. does it set the next word by the same table as the seam? The table is learned on the seam and tested on the extra letters and on the folios f49v, f76r, f66r. | I99 |  |
| `margin_key.py` | Is the column of glyphs at the margin of f49v a letter opening a line written separately? The share of lines of herbal pages of hand 1 whose first word without the first glyph is a word of the same hand; f49v, f76r and f66r among the pages. | E18 |  |
| `setting_marks.py` | Looks in seven ways for places where the scribe could have written the setting of the aid (a row of marks in a fixed order, a key, a counter), by the known column on f49v and the ring on f57v. | E19, E20 |  |

## Seam and state (44)

| file | what it does | FAKTA | rewrite |
|---|---|---|---|
| `boundary_direction.py` | Asks which side of the word boundary adapts: the end of the first word to the start of the second (regressively), or the start of the second to the end of the first (progressively), within the same stem. | D6 |  |
| `class_seam.py` | Looks for a hidden stream of symbols behind the words after removing the seam: it gauges the division of word types into classes against a null that preserves the seam exactly; a check by Latin text written one letter per word. | D18 |  |
| `content_distance_profile.py` | Measures whether the order in the core of a word along a line is a chain from word to word, a state holding for several words, or a property of the whole line: mutual information by distance and the variance between lines. |  |  |
| `content_sequence_mi.py` | Asks whether there is some order in the content of words along a line without assuming a language: the mutual information of a word and the previous word above three nulls preserving the seam, possibly the place in the line. | I110 |  |
| `core_order.py` | Measures the order of words outside the seam: for pairs of neighbouring words with an ending and a beginning, how many bits the core of the first adds to the core of the second, above shuffling; all period texts by a coarse cut. |  |  |
| `cut_classes.py` | Asks about word classes and the order of classes after cutting glued words: do the same words fall into the same classes and do short pieces stand like function words; is the linkage of classes above the seam the seam in another disguise. | P46, P47 |  |
| `doubled_start.py` | Asks whether the start of a word is omitted where it would double the last glyph of the previous word (Mantel-Haenszel odds ratio), with a check of shuffled starts and an inserted rule. | I47 |  |
| `ending_given_state.py` | Asks whether the ending of a word is given by the rest of the word and whether the word before it adds anything to that; next to start_given_state.py, with an inserted rule as a check. | I56 |  |
| `ending_swap.py` | Asks whether similar endings exchange places between pages on two sides of a sheet by a small key, a fashion of pieces or the end of a line; the parts pieces, old, company, lineend. | A34, H17 |  |
| `grammar_tests.py` | Tests from the synthesis of the grammar: why hand 1 writes `chol daiin` more often than `daiin chol` (word, glyph, place in the line) and whether the shape of a label is just the shape of a word without a continuation. | P9, P10, P11 |  |
| `grammar_tests2.py` | Three more tests from the synthesis of the grammar; among others whether an ending says where a word belongs (the similarity of the left and right neighbours of words with the same ending), against shuffling and period texts. | P12, P13, P14 |  |
| `group_keys.py` | Asks whether behind groups of lines (by the first glyph, page, sheet) there are keys or turned rotors: whether the text inside groups is sharper and whether the difference of two groups is a renaming. | H17 |  |
| `hidden_class.py` | A general test of a message with preserved order: looks for an arbitrary division of word types into K classes under which words two places apart depend on each other the most, and measures the dependence on the other half of the lines. |  |  |
| `hidden_wheel.py` | Asks whether the class of a word is a step on a wheel with a hidden position: looks in the stream of steps for second-order information that a first-order chain would not give, against nulls and planted Latin texts. | F22 |  |
| `lexical_share.py` | How much information about the following token the previous token carries lexically and how much only about the start of the following one; the words of the manuscript against the syllables of comparison texts. | F4 |  |
| `line_initial_units.py` | The first unit of a line in the alphabet of units as an indicator of the turn (20 Oct): how often it stands in the row of ring 2, how it differs from the first unit of a word inside a line and whether the rest of the line depends on it; the same for the last unit of a word (the rule of the previous word); the null shuffled starts within a page. |  |  |
| `order_beyond_seam.py` | Measures how much word order remains beyond the seam: a null model preserving the first and last sign of a word, added normalizations of the transcription, repeated triples of words and the bits that the previous word adds. | F18 |  |
| `order_null.py` | Asks whether the word order is more than a thematically local draw plus rules of the boundary: shuffles the words in a paragraph, draws the prefixes `qo-`, `o-`, `q-` anew by the neighbouring sign and measures the MI of words. | D11, F10 |  |
| `owed_tests.py` | Computes tests designed in the project and not yet computed: the margin sign of f49v, f76r, f66r and in addition the letter of the first word of a line as the word before, the end of a line against the start of the next; states in the rings of f57v. |  |  |
| `parts_given_states.py` | Measures which readable state (a sign before a word, the start of a line, page, sheet) says more about the start and end of a word, against dealing parts among words with the same rest. | I57 |  |
| `seam_as_shift.py` | Asks whether the starts of words after different endings are one division shifted around a circle (the seam as a turn of the wheel) and verifies two conditions that follow from that without knowing the order on the circle. | I43 |  |
| `seam_depth.py` | Measures how deep into the next word the seam reaches: which pairs of neighbouring words stand above the null and below the null and how often the next word has a gallows by the last sign of the word before it. | D18 |  |
| `seam_key.py` | Asks whether the last sign of a word is a key to reading the next word; three views, each against a null that holds what is already known, and each run also on an imposed key. |  |  |
| `seam_physics.py` | The seam as the physics of the wheel: does the place where the wheel stands after the last piece of a word predict, from the wheel itself, the first unit of the next word? | I167 | ✔ |
| `seam_ring_place.py` | Does the place of the last unit of a word on an f57v ring tell the first unit of the next word in the wheel alphabet? (I75 and I81 again in the canon) | I154 | ✔ |
| `seam_rule.py` | Measures how strict the rule at the seam is: the share and lift of the first sign after each last sign, guessing the start of a word from gradually added predictors and a comparison on period texts. | D14, D15 |  |
| `shape_or_word.py` | Asks whether the linkage of neighbouring words is carried by the shape of a word or by the word itself: words are replaced by a shape and pairs are counted against the same null. | F24 |  |
| `start_given_state.py` | Asks whether the start of a word fully gives the end of the word before it and the rest of the word, as a state of the wheel would when reading the state from the last sign. | I55 |  |
| `state_from_seam.py` | Asks whether the seam turns a table: whether the last sign of the previous word determines how a word is read; the linkage of neighbouring word types against a table cipher with a state. | I36 |  |
| `state_groups.py` | Asks whether there is a wheel set by a page: simple groupings of pages (by two, by four, side, kind, booklet), inside which the state changes what follows. | I50 |  |
| `state_groups_power.py` | A check of the power of the test state_groups.py: does it tell a real grouping of a planted wheel from a grouping without sense on the same planted text. | I50 |  |
| `state_groups_power2.py` | Two gaps of the test of a wheel set by a page: power for wheels with several settings (side, kind of page, booklet) and a null from random groupings of pages of the same size. | I50 |  |
| `state_groups_search.py` | Looks for groupings of sheets inside which the seam changes what follows, and verifies whether a grouping found in one half of the lines also holds in the other. | I52 |  |
| `state_key_content.py` | Two tests of the state of a device in a line, state = a quarter of the line and the last sign of the previous word: whether repeated words hold their state and whether the state carries content against shuffled lines. | I103 |  |
| `state_kinds.py` | Gradually adds layers of the state of the wheel (the last sign, a sign invented at the start of a line, the place in the line, the wheel of a sheet) and asks inside a sheet whether the state changes what follows a word. | I42 |  |
| `state_kinds_size.py` | Asks how much text the test of both wheels at once would need to decide: whether the manuscript lacks a small part, or an order of magnitude. | I53 |  |
| `state_line_cycle.py` | Asks whether there is a plan of settings by lines: whether the number of a line in a cycle changes what follows, as a column of six marks on f49v would do. | I51 |  |
| `state_line_cycle_hand1.py` | Asks with four questions whether the cycle of three lines in hand 1 is a cycle, a place on the page, or chance. | I51 |  |
| `state_line_cycle_power.py` | A check of the power of the test state_line_cycle.py: does it tell a real cycle of a planted plan from numbering without sense on the same planted text. | I51 |  |
| `state_tagged_words.py` | Asks whether words depend on each other after decoding by the last sign of the previous word: a word marked with a state is the decoded word up to a renaming, for every cipher of that kind. |  |  |
| `tie_by_distance.py` | Does the order of words in a line change against the order of speech? Measures the linkage of frequent word types by distance inside a line without the seam against nulls and checks (a language, a table cipher, swapping in pairs). | F25, F26 |  |
| `type_neighbours.py` | Do frequent word types have their own neighbours above the seam, and is it carried by the word or its shape? Measures the linkage of a type to the word on the right in a line against nulls preserving the seam. | F23 |  |
| `word_joints.py` | Is the real space before the core of the next word? The mutual information of word parts (prefix, core, suffix) inside a word and across a space, languages A and B, as written and carefully cut. | D19 |  |
| `word_link_check.py` | A check of `word_link.py` (the word → next word linkage inside a line against a permutation within the line), its value on the manuscript and reading back finished runs. | I162, I163 | ✔ |

## Line and page (37)

| file | what it does | FAKTA | rewrite |
|---|---|---|---|
| `acrostic.py` | Tests the acrostic hypothesis (a message in the first glyphs of lines): entropy and order of the streams of the first and last glyphs of lines and paragraphs against shuffling inside pages and against period texts. | E12, E16 |  |
| `acrostic_order2.py` | Asks whether the column of the first glyphs of lines has a memory longer than one line: how many bits a glyph two lines above adds. | E16 |  |
| `burst_structure.py` | Asks what makes frequent words clustered: the page, a slow drift, or short runs; compares halves of pages, pairs of words rising and falling together and checks by shuffling. | H4 |  |
| `climate_features.py` | Tests simple features of a word one by one: how many bits about the value of the feature a page tells above shuffling by pages of a group. | H8, H9 |  |
| `drawing_restart.py` | Asks whether the scribe starts anew after a drawing as at the start of a line: compares the first word after a drawing with the first, inner and last word of a line in five indicators. | A35 |  |
| `extra_letter.py` | Analyses the extra letter before the first word of a line separately from the word under it: how often it arises, which letters, the vertical rule between lines and what follows the letter. | E14 |  |
| `f_and_p_paragraphs.py` | Asks whether only one of f and p is kept inside a paragraph: neighbours the same letter and paragraphs with only one of them, against shuffling f and p within a page and an inserted state. |  |  |
| `grid_order.py` | Asks whether the text is rearranged: whether a word links to the word under it in a grid of lines (shift from -3 to 3) more than to the neighbouring one, against shuffling and period texts written by columns. | E15 |  |
| `hands.py` | Measures the rules of writing hand by hand (bits per glyph, endings, the seam `qo-`, starts and ends of lines, the first word of a paragraph), whether one system taught the five scribes. | H11 |  |
| `hands_full.py` | Runs the main analyses separately for each scribe: the sieve of facts, gains lm_gain, the asymmetry of order, the predictability of a space and the effect of a sheet inside a hand. | H12 |  |
| `line_box_ends.py` | Does the box of a line omit the writing at the ends of the line or in the gap between pieces of a line? Looks for ink outside the boxes, a check with artificially shortened boxes. |  |  |
| `line_colour_sources.py` | Where does the colour of a line come from (the share of two-loop gallows, the count of `e`, the share of class A)? Tries the first glyph, length, place in the paragraph, the line above it, paragraph, folio and section; the share of variance against a permutation. | I112 | ✔ |
| `line_composition.py` | Does a line have a composition that would remain after shuffling the text inside the line? The eigenvalues of the covariance of counts of word classes per line against shuffled words; measures the balance of the mixture of classes without knowing the classes. | F28 |  |
| `line_end_hand1.py` | Why does the family of words in r, l, m shrink at the end of a line in hand 1? A breakdown of the family by the glyph before the end, what stands at the end instead, dividing lines into groups, the most frequent and missing last words. | A33 |  |
| `line_end_m.py` | Is `m` at the end of a line a written form of `r` or `l`? Classes, stems with chi-square, guessing a hidden `r` and `l` from the surroundings and checks with a planted swap. | A30, A31 |  |
| `line_end_shift.py` | Is `y` added at the end of a line or is a glyph swapped? Compares families of stem and shapes by the share of the changed form and the weight of the family per 1000 words by the place in the line. | A30 |  |
| `line_end_y.py` | Which words in `ly` and `ry` stand at the end of a line? The most frequent words, distribution by hand and kind of page, three places where writing stops, line length, words in `m` for comparison. | A30, A32 |  |
| `line_fields.py` | Is a line a record with fields? The information between the place and the word inside a line over the same lines with shuffled words; calibration by the generator gen_a and by period texts. | F15 |  |
| `line_glyph_reach.py` | Does the first glyph of a line reach across the whole line, or only to the neighbouring word? The share of guessed word starts with a state against re-dealt starts, separately for the second, third and further word. | I59 |  |
| `line_groups.py` | Do lines beginning with the same glyph carry different words? Groups by the first glyph, shares of endings and cores in words after the first; a test by redealing the first glyphs and an artificial check with a key. |  |  |
| `line_initials.py` | Do the first letters of lines form an alphabet or numbering? Columns of first glyphs by paragraphs, repetition of neighbouring lines and bits of the previous line against shuffling inside a paragraph. | E12, E13 |  |
| `line_key.py` | Three tests of a historian: does the key change with every line by the first glyph, does only marked words carry a message, are long chains of glyphs repeated in the generator as in the manuscript. |  |  |
| `line_key_relations.py` | Does the first glyph of a line change the relations inside the line (start-core, core-ending, seam, neighbours) with unchanged frequencies? The conditional information I(Y; first glyph given X) minus I(Y; first glyph). |  |  |
| `line_letter.py` | Does the extra letter at the start of a line set the first word, or is it only chosen by it? The base of the first word against words inside the line in the ending, count of `e` and length; checks and a planted signal. |  |  |
| `line_shape.py` | If every line is a unit of its own, how does it fit into the width of the page? The variance of line length, the length and ending of a word by place; checks of Italian set to a width and by sentences. | E2 |  |
| `line_start.py` | Does a line start with a word with a beginning, or a bare one? Every word of paragraph text as a beginning, a gallows or bare, by the place in the line and by hand. | A25, E3 |  |
| `line_start_under.py` | Does the start of a line avoid the start of the line above it, and which part (the first glyph of the line, or words without the extra letter)? The number of matches one under another against values dealt within a page. | I46 |  |
| `line_unit.py` | A line as a unit: what the place in the line says about a word, what happens with the last word and whether the period of the grid test is more than the place in the line. | A26, A27, A28, A29, E23 |  |
| `marks_order.py` | Do the extra glyphs before lines follow a fixed order one under another? Agreement of neighbouring marked lines, one-sidedness of pairs, a circular order selected on half of the paragraphs and verified on the other. | A23 |  |
| `marks_page.py` | Does an extra glyph before a line mean something inside its page, folio or hand? The similarity of two lines with the same glyph against different ones in four views (endings, cores, words, start). | A24 |  |
| `paragraph_step.py` | Asks whether a paragraph is a record with content of its own: compares the shared words inside a paragraph with the shared words across the boundary to the next paragraph; calibration by the generator gen_d and texts from period/. |  |  |
| `parallels.py` | Looks for parallel passages: aligns the surroundings of a rare word at two places word by word and prints the best matches with addresses and differences; compares with a text shuffled by pages. | F21 |  |
| `recipes.py` | Measures paragraphs and starts of lines in the sections herbal and stars/recipes: counts of paragraphs, words and differences between sections. | E5 |  |
| `sheet_climate.py` | Finds how many independent axes the climate of a sheet has (a profile of the shares of endings, prefixes and cores) against words dealt randomly onto sheets. | H7 |  |
| `sheet_test.py` | Asks whether the climate of a page follows the content or the sitting: compares the similarity of two folios of one sheet with neighbouring folios from other sheets. | H5 |  |
| `todo_rules.py` | Computes rules that readers saw by eye (a mark of a line before the first word on q, words that do not open a paragraph or a line, am only at the end of a line) against words placed at random. | P21, P22, P23, P24, P25, P26, P27, P28, P29, P30, P31, P32 |  |
| `word_distance.py` | Where is the dependence between words, if not between neighbours? Bits per word that a word 1 to 12 places back adds, split into order and belonging to a page, Voynich and period texts. | F16 | ✔ |

## Word (42)

| file | what it does | FAKTA | rewrite |
|---|---|---|---|
| `a_family.py` | Counts what stands behind every `a` in a word (the number of strokes `i`, the closing sign `n`/`r`) and asks whether `a` with strokes and an ending forms one family of signs; compares with `o`. | P52 |  |
| `bare_c_as_e.py` | Tests whether a bare `c` is `e`: compares the profile of neighbours and the place in a word with other glyphs and the distance of `e` to `c` with a selection of its own occurrences of `e` of the same size. | I111 | ✔ |
| `bench_gallows_as_e.py` | Tests whether a gallows in a bench (`ckh`, `cth`, `cph`, `cfh`) is `e` + gallows + `e`: the place in the line, the seam after the word, the shift of loops and the written-out forms as words of the book. | I106 |  |
| `benches_as_e.py` | Tests whether the benches `ch` and `sh` are runs of `e` (`ch` = `ee`, `sh` = `eye`): written-out twins of words, the place in the line and the first glyph of the following word. | I107 |  |
| `bit_channel.py` | Looks for a message in free variants (one bit per word, a fixed number of bits per letter): the entropy of groups after G choices at the best shift against the other shifts; calibration by period texts. | B8 |  |
| `canon_recount.py` | Recounts the numbers from `STRANGE.md`, `SCRIBES.md` and `SIFRA.md` (unit, shape of a word, order) in the wheel alphabet instead of EVA. | I169, I170, I171 | ✔ |
| `chunks.py` | Asks whether the letters of Voynich are groups of glyphs: cuts words by joining the most frequent pairs (BPE) with the number of steps by the minimum of the description length and calibrates on Italian with a verbose cipher. |  |  |
| `coin_test.py` | Tests the choice between `k`/`t` and `i`/`ii`/`iii` as a coin toss: the share by scribes, repetition of consecutive choices in a line and triples of mutually interchangeable units. | B3, B4 |  |
| `cut_endings.py` | Asks whether an ending or a beginning classifies a word after cutting (P12): the cosine of the vectors of left and right neighbours for words with the same ending; comparison with real languages after the same damage. | P45 |  |
| `cut_grammar_tests.py` | Reruns the existing grammar tests P9 to P14 and the class scripts on a text with the glued words cut (four forms) and checks that the form `written` gives the numbers of the originals. | P44 |  |
| `cut_parallels.py` | Looks for repeated passages of words in a text with the glued words cut and asks whether more passages and identical words are found and how often the word XY stands in one passage and X Y in the other. | P48, P49 |  |
| `ending_channel.py` | Takes the stream of endings as a channel of its own: how many bits the previous ending helps, what the capacity of an ending is after the rest of the word and the page, and calibrates on texts from data/period. | G9 |  |
| `ending_fidelity.py` | Asks whether a rare stem keeps its ending when it returns on another folio: the share of identical endings of pairs of occurrences against a random distribution of endings. | G12 |  |
| `ending_source.py` | Asks where a word takes the information about its ending from: from its own core, from the ending of the previous word or from the first glyph of the following one; learns on even pages, guesses on odd ones. |  |  |
| `found_spaces.py` | Asks whether the scribe's spaces are word boundaries: throws out the spaces and returns them by the word model of Goldwater-Griffiths-Johnson (Gibbs sampling), first on languages as a check, then on the manuscript. | A47 |  |
| `frame_core_counts.py` | Three cheap counts from the theory of 13 Oct (the edges of a word carry the position, the core the message) on the lines of hands 2 and 3: the independence of the frame (beginning × ending) and the core, repetition of the frame at a distance of 4 words in a line and the dependence of the frame on the order of a line on a page; a null of 20 shuffles. | I118 |  |
| `gallows_split.py` | Asks whether a gallows is a real separator and a space something else: cuts the stream of glyphs before a gallows, without them and before another glyph and measures the number of pieces, bits and the gain of prediction. | I9 |  |
| `glued_words.py` | Asks whether glued words are a scribe's slip or a way of spacing: how often short pieces are written together with a word and how often two common words next to each other merge. | A17 |  |
| `glyph_gaps.py` | Measures from the outlines of lines on the scans the gaps around single glyphs in the text and asks whether they stand apart like marks on the f57v wheel, or tight like gaps inside words. | I45 |  |
| `glyph_pairs.py` | Ranks pairs of glyphs by the similarity of contexts and shows how stable the ratio of their swapping is, in Czech, Latin, enciphered Czech and Voynich B. | B1 |  |
| `hidden_space.py` | Looks for a glyph that behaves like a space (a short memory across it, as across a visible space), so that visible spaces could be steps of a machine and the word boundaries of the plain text inside words. | I105 |  |
| `increments.py` | Asks whether neighbouring words count: for pairs in a line differing in a single slot (beginning, core, ending) it measures whether the transition points in one direction, against shuffling. | F19 |  |
| `information_budget.py` | The information budget of a word (14 Oct): how many bits a word of hands 2 and 3 carries, where in the word they sit, how many of them the context gives (the last glyph of the previous word, the place in the line) and what remains for content; next to it the same bits for a letter, a syllable and a word of languages. | I119 | ✔ |
| `layers.py` | Does a word have two layers? Which glyphs hold a constant frequency and which change with the folio; and are the skeletons of words from selected glyphs distributed like a coin toss; calibration on Italian, Latin and the generator. | H8 |  |
| `padding.py` | Tests whether the prefix and ending of a word can be predicted and whether they are filler: the success of guessing the elements and Voynich B with `qo-` and `-ey` removed in the style of the la/ma decoding. |  |  |
| `part_attention.py` | Measures which part of an earlier word (prefix, core, ending) says something about which part of a word at a distance gap; subtracts shuffling inside pages, also with a coarse cut for texts from period/. | F17, G10 |  |
| `part_dispersion.py` | Asks which part of a word carries the page: the information of the page about the prefix, core and ending within the section of one scribe, and the swing of frequent values between neighbouring blocks. |  |  |
| `pausal_endings.py` | Asks whether the ending of a word depends on whether another word follows it: the endings of the last words of a line against the middle ones and the score of rewriting rules; calibration on period/. | D16, D17 |  |
| `rare_stream.py` | Asks whether frequent words are filler and rare ones content: after dropping the DROP most frequent types it measures the word-to-word linkage, repeated and near pairs; calibration on period/. | F13 |  |
| `rare_words.py` | Finds out what words written once are (slips, glued words, exceptions or own words): classes, closeness to frequent words, place, company; on the transcription and on the split forms. | A20 |  |
| `sign_b.py` | Prints all words with `b` in the transcription (place, hand, surroundings, the transcriber's doubt) and asks whether `b` is not an `n` closing a run of `e`; draws a picture of the sign. | P50, P51 |  |
| `slot_info.py` | Measures how many bits a unit of a word carries given the rest of the word, for Latin, Czech transcribed by the la/ma scheme and the glyphs of language B. | A10 |  |
| `slot_rings.py` | Cuts a word into ten places (beginning, bench, gallows, `e`, `i`, `d`, ending, `y`) and measures the options of each place, the links between places and which holds its setting. | A13, A14, A15 |  |
| `space_info.py` | Deletes the spaces and tries to restore them by two signs on the left and right; reports the share of spaces, accuracy and the explained part for the manuscript, period texts and the generator. | E11 |  |
| `spaces_test.py` | Three views of spaces: what stands before `q` inside a word, whether `qo` after `y` is a rule or a collocation, and the fingerprint of a text with spaces glued. | D7 |  |
| `split_test.py` | Asks whether two similar symbols are really two letters: a model with a single personality of the symbol against a model with two hidden classes (EM), learning on even pages and scoring on odd ones. |  |  |
| `stable_classes.py` | Looks in counts of marks by blocks for quiet directions whose count would, for a letter cipher, correspond to the number of letters, because the sum of all forms of one letter follows its stable frequency. |  |  |
| `strict_variants.py` | Tries strictly merging word types into variants of the same word by contexts; validation on pure Czech, on cipher J and on manuscript B. |  |  |
| `tree_index.py` | A friend's hypothesis: a word is a path prefix-core-suffix in a tree dictionary. |  |  |
| `variant_code.py` | Is there a message in the free variants (k/t, ch/sh, ain/aiin, e/ee)? Reads the stream of variants without alignment as the entropy of a bit after k previous ones and compares with chains of the first order and with shuffled lines. | B9 |  |
| `word_bits.py` | How many bits does one unit of text carry by shapes and how much of a small core does the cut make? The entropy of the prefix, core and suffix by word_parts on all forms of the corpus including glued buckets. | A49 |  |
| `words_once.py` | What are words written once? Analyses the words written once in a free corpus and how many remain for the machines after subtracting everything explicable. | A36, A37, A38, A39, A40, A41, A42, A43, A44 |  |

## Languages (21)

| file | what it does | FAKTA | rewrite |
|---|---|---|---|
| `agglutinative.py` | Compares the word agreement of Voynich B with Hungarian, Finnish and Basque and tests whether merging word variants (after the cipher two codes per letter) restores an agglutinative picture. |  |  |
| `burst_scan.py` | Applies the measures of 1 Oct 2026 (clusters of frequent words, climate of endings and beginnings, number of endings for 90 %) to every period text of at least 12 thousand words against three groups of Voynich. | G5, G7, H3 |  |
| `candidate_check.py` | Runs on the given language groups from period/ all the tests that distinguish candidates (endings, agreement of endings, prothesis, entropy of words, Zipf) with Voynich A and B as the reference. | G4 |  |
| `core_matching.py` | Matches the transition graph of the cores of Voynich words (without prefix and ending class) with the words of real languages; calibration by Italian written with a word template. |  |  |
| `cross_match.py` | Matches the most frequent words between languages (Latin, Old Czech, Czech, Italian, Spanish) and Voynich B and asks whether the matching finds real translations; normalizes by the ceiling of agreement. |  |  |
| `ending_government.py` | Measures how much information a word carries about the last glyph of the following word (linkage) and vice versa, over the same pairs re-paired, with checks on Italian. | G2 |  |
| `ending_languages.py` | Asks which languages and scripts lose the agreement of the endings of neighbouring words like the manuscript; measures like endings.py on all corpora and on Italian and Latin written in the simulated scripts from forward.py. | G1 |  |
| `ending_typology.py` | Asks whether the statistics of endings recognizes a language: number of endings covering 90 % of words, bits in the last glyph, endings per stem; samples are assigned to the nearest neighbour and then the place of the manuscript is looked up. | G5, G6, G8 |  |
| `glued.py` | Tests hypothesis H17: a European language written the Hebrew way with short function words glued to the next word; measures the distance of the fingerprint from Voynich B and the merging of endings. |  |  |
| `homophone_scan.py` | Looks for which period text written with K spellings per word gives the Voynich pair (about 9 bits per word, no gain word to word): bits, class gain and word gain lm_gain. | F12 |  |
| `hop_match.py` | Looks for one permutation of words that lays all the hop matrices (distance 1, 2) of one text onto another, and compares the agreement of a language with itself, with Voynich B and with Voynich B qok. |  |  |
| `human_randomness.py` | Compares in windows of WINDOW words the richness of the vocabulary (distinct words, hapaxes, the most frequent word, repetitions in a row) in Voynich, period texts and a nonsense text invented by humans from gibberish/. | C9 |  |
| `lm_scan.py` | Looks among all texts from period/ of at least 12 thousand words for a text whose next word is as unpredictable from the previous one as in the manuscript; sorts by the gain from lm_gain. | F1, F11 | ✔ |
| `order_asymmetry.py` | Asks whether the order of neighbouring words has a direction: asymmetry of pairs u and v, pairs by one sign and the direction of one-sign changes; calibration on texts from period/ and the generator gen_a. | F14 |  |
| `posforms.py` | Looks for positional forms of signs as in Arabic and Hebrew: pairs of signs with a similar context and a different position in the word, compared with real scripts. |  |  |
| `sanskrit_check.py` | Measures the same quantities (vocabulary size, units written once, repeated pairs, what a unit says about the next) on Sanskrit, Pali and Tibetan by words and by syllables against the manuscript. | C11 |  |
| `seam_languages.py` | Compares the manuscript with six languages that have a seam in the range of language B (Amharic, Geez, Maltese, Sardinian, Tagalog, Welsh) by five questions including the agreement of 36 measures. | C16, C17, C18, D6 |  |
| `small_texts.py` | Measures short texts of unknown words (magic prayers, lists of names, invented languages) against the manuscript on the first WORDS words, like the windows of the manuscript and period texts. |  |  |
| `split_gallows.py` | Splits the words of the manuscript into pieces before gallows and matches the pieces with the syllables of eight languages; then fills in the pieces and asks whether neighbouring filled pieces give a real word. |  |  |
| `syllable_units.py` | Is a word of the manuscript a syllable? The same measures of vocabulary and order on streams of syllables of Latin texts, words of those texts and words of language B with the glued words cut. | C10 |  |
| `word_typology.py` | Does Voynich behave as a sequence of words like some language regardless of the spelling? Coverage of frequent words, share of hapaxes, decline of linkage with distance and clustering nature; calibration by halving languages. | C4, H2 |  |

## Crackers (19)

| file | what it does | FAKTA | rewrite |
|---|---|---|---|
| `class_search.py` | Looks for a division of words into classes with the best class bigram (exchange algorithm, mutual information of neighbouring classes) and measures the gain on a held-out half; calibration by a simulated letter cipher. | F3 |  |
| `hand2_survivor_read.py` | Asks whether the six cores of the sieve `l2xd` that survived for hand 2 with M11 as the cut read hand 2. | I179 |  |
| `hruba_family_verdict_gain.py` | Ranks the families of brute force s3b only by the gain without the null of shuffled words and runs the verdict on the programs that are added at the top by that. | I148 |  |
| `hruba_replace_strength.py` | Asks whether brute force over programs of the wheel finds a planted key when most of the text is foreign as in the manuscript. | I199 |  |
| `inverse_sieve.py` | The inverse sieve: reads the manuscript back by a machine from the space of the sieve without a key and asks whether the result links word to word like a language. | I178 |  |
| `kostra_p4c_readback.py` | Reads another text with the configurations that compose the f66r inscription (`kostra_p4c`): a true configuration should also read a text to which it was not fitted. | I164 |  |
| `kostra_p4c_skip_readback.py` | Reading back `kostra_p4c` with the turn omitted by a rule (every N letters or at a word boundary), not by an error. | I172 |  |
| `null_readings.py` | Tries a poor cipher of its time: which word is counted (by one or two signs at a glance) and which symbol is read from it (core, ending, cell), and whether the stream of symbols carries order. |  |  |
| `period_key.py` | Looks for a key shifted by words: the probability of agreement of units at a distance of a multiple of the period P against the general agreement; calibration by Vigenere with the key 7. | F20 |  |
| `recheck_exclusions.py` | Reruns the old scripts of the four excluded classes of ciphers on the transcription and on both cuts of the split glued words (careful and loose), including rearrangements of letters, words and columns. |  |  |
| `running_key.py` | Tries a running key that restarts: the MI of the core of a word and the order from the start of a paragraph or page against shuffling; a check by Latin under a key of 60 letters. |  |  |
| `sieve_alphabet.py` | The open alphabet reduced to the number of cells as an axis of the sieve: merging letters when the input of the grammar has fewer cells than 19. | I185 |  |
| `sieve_fix_impact.py` | What the two repairs of 24 Oct did to the results of the sieve `l2x` / `l2xd` measured before them, by hands. | I180 |  |
| `silent_letters_detector.py` | Fixed silent letters: does the language detector see a text as a language when the scribe omits a fixed set of letters (say the vowels) before encipherment? |  |  |
| `silent_vowels_calibration.py` | Calibration of silent vowels: does the detector without a set hold Latin as a language when the vowels drop out only sometimes? The gap falls from +1.24 (none dropped) to +0.29 (all). | I132 | ✔ |
| `sito_check.py` | A check of the sieve (test 2 of the audit): a planted program among 200 random ones on an unseen text, a shuffled reference, then half of the manuscript as the reference (odd pages in the ranges of even ones) and the same programs against it. | I127 |  |
| `sito_lavice_check.py` | Does the sieve have a ceiling because the manuscript holds shapes (bench gallows) that no program of the wheel writes? A comparison in the alphabet of the canon. | I122 |  |
| `wheel_pair_rules.py` | Primitive rewriting rules from pairs of marks of rings 1 and 3: how many of the words that a rule changes change into a word of the book. | I114 |  |
| `wheel_table_rules.py` | The wheel as a table of rules read by angle: every item of ring 3 (and 1) with the places of the row that stand above it as a rewriting rule in both directions. | I116 |  |

## Machines (20)

| file | what it does | FAKTA | rewrite |
|---|---|---|---|
| `core_gain.py` | Asks whether the order of keywords survives an abbreviation of the keyword in the cores of words: the gain of a core over the next core for texts written with an abbreviation, for shuffled ones and for the manuscript; it also gives `cores` and `gain`. |  |  |
| `dispersion.py` | Measures whether frequent words are distributed evenly (as with a letter cipher) or come in batches by pages; calibrates on a shuffled text, the generator and real languages. | H3 |  |
| `f57v_wheels.py` | A family of devices built on the f57v wheel (a code of ten fields: unit, selection, pointer, step...) searched by brute force against control wheels: does some reading of the wheel write a text nearer to the manuscript? | I32 |  |
| `fixed_offset.py` | Tests a sparse cipher with chained signal words: for every word A and offset d in a paragraph looks for a peak in the distribution of successors against control offsets 12 to 25 (kralyk's proposal). |  |  |
| `grille_test.py` | Looks in the text for the period that a turning grille written over blocks of N units would leave: composes the score of neighbours modulo N and a periodogram; measures chi-square against a flat profile. |  |  |
| `kralyk_tests.py` | Tests K3 to K6 from docs/archiv/hypotezy_agenti/kralyk.md: a dense cipher with copied choices and a sparse cipher where one word in six to eleven is the message, against a planted sparse cipher from a Latin herbal. |  |  |
| `long_discs.py` | Could longer discs or more settings in a word give the vocabulary of the manuscript? Counts of distinct words from front and back pieces of the pattern, words outside the pattern and their decomposition into two words. | A16 |  |
| `machines_rerank.py` | Which machines are near the manuscript if only the measures that distinguish the manuscript from texts without words are counted? The order of machines by the number of distinguishing measures in the range of language B out of 36 measures. |  |  |
| `naibbe_tests.py` | Tries Greshko's cipher Naibbe (tests K1, K1b, K2) under the measures of the project, with the choice of tables copied from neighbours and without it, and the manuscript cut by Naibbe tables. |  |  |
| `repeats.py` | A unit test of every fixed cipher: it must survive repeated phrases; repeated runs of 3 to 6 words and chains of 12, 16, 20 signs regardless of spaces, also under a homophonic letter cipher. | F18 |  |
| `rotating_web.py` | Tests whether a net of 3 rings and 8 directions with a wreath of endings turned after every word leaves a trace: the linkage of an ending to an ending and to the core of the next word and the evenness of endings. |  |  |
| `seam_script_sieve.py` | Writes real texts in a script whose shape of the first mark of a word depends on the end of the word before it (and a list of words without the order of speech), and runs them through the sieve of facts. |  |  |
| `sheet_period.py` | Tests a turning grille with a size changing by sheet: the text is composed from the start of each unit with a variable N against a check that holds the place of the word in the line; modes power, manuscript, look, example. | E24, E25 |  |
| `skeleton.py` | Tests a cipher from a skeleton of consonants: a vowel at the end of a word gets one common final mark and part of the consonants are written by fixed pairs of signs; compares the fingerprint with the manuscript. |  |  |
| `todo_mechanism.py` | Tests T1 to T7 of the mechanism (a palette with a window, abbreviations, a word as a cell of a table, the seam as a key) on the manuscript, on a text produced by the mechanism, on generators without content and on a shuffled text. | E18, E21, I27 |  |
| `topic_locality.py` | Does a machine shuffling whole words also hide the topic of a text? Measures the own and bound words of documents against words dealt anew, on the manuscript, machines and real texts. | P43 |  |
| `transposition.py` | Is the text of the manuscript written by a columnar transposition? Compares the mutual information of pairs of words in Latin, in transposed Latin and in Voynich B. | E8 |  |
| `unglued_machines.py` | Measures 74 machines, compact ciphers, Naibbe and the scribe's recipe again against the manuscript with the glued words cut; the old scripts are run unchanged. |  |  |
| `variant_script_sieve.py` | Can an ordinary text written in a script with several forms per letter look like Voynich B? Writes the first long texts of the language groups into a family of such scripts and runs them through the sieve of facts. |  |  |
| `vocabulary_of_discs.py` | Can two small discs give the vocabulary of the manuscript? Counts on the syllables of real texts how many distinct and once-written words come out by four ways of setting the syllables. |  |  |

## Labels (9)

| file | what it does | FAKTA | rewrite |
|---|---|---|---|
| `balneo_labels.py` | Asks whether the labels of nymphs (Ln) and tubes (Lt) in the balneological section differ in shape: a profile of both kinds, naive Bayes inside pages against shuffling the kinds and words common to both kinds. | I12, I13 |  |
| `label_first_glyph.py` | Asks whether labels are ordinary words with one or two extra glyphs at the start, by the same rule of detaching as for the first word of a line, against the first words of lines. | I34 |  |
| `label_first_glyph_key.py` | Two counts around the first glyph of a line and of a label: whether one-word and two-word lines have the additional glyph as often as long ones and another auxiliary count. | I48 |  |
| `label_key.py` | Asks whether labels are names of things written by a key dependent on the page: compares the label at place k between the pages of the zodiac and other measures against nulls and planted keys. | I29 |  |
| `label_links.py` | Does the text of a page speak about the things drawn on the same page? Looks for the label words in the paragraph text of the same page, sheet, section, language and hand; a permutation test of the assignment of labels to the pages of a sheet. | I10, I11, I13 |  |
| `numerals_hunt.py` | Hunts for numbers in the manuscript in four ways: rare signs, columns of single signs (the margins of f49v, f66r, f76r, the rings of f57v), numeral words 1 to 12 and the strokes `i`/`e`. | E18 |  |
| `ring_start.py` | Asks whether the text of a ring or a ray starts with a word that is a label of the same page: one of the first three words against windows elsewhere in the rings and labels of other pages. | P34 |  |
| `todo_labels.py` | Deferred questions about the labels at drawings: sharing of word parts in a group, the own page against the others, the position in a sentence, the neighbourhood of labels, pairs of words, the kind of drawing. | P17, P18, P19, P20 |  |
| `zodiac_order.py` | Are the labels of the zodiac a count (degrees or days 1 to 30)? Repetition of labels on a page, sharing between pages, the similarity of neighbours on a circle, against shuffled labels and checks with Roman numerals. | I18 |  |

## Library (1)

| file | what it does | FAKTA | rewrite |
|---|---|---|---|
| `extreme_corpora.py` | Holds the studies around extreme corpora (the manuscript split into standing words and cut into pieces): whether a corpus deserves a place, the same question on languages, self-synchronization and glued words. | A45, A46, A48, C12, C13 |  |

## Other (14)

| file | what it does | FAKTA | rewrite |
|---|---|---|---|
| `agent_tests.py` | Three tests designed by the agents: order violated at long distance (up to 300 words), code in the lengths of runs of a free variant, and regularizing the spaces between glyphs. |  |  |
| `hruba_family_verdict.py` | a measurement over a dead family of crackers; its FAKTA hold the current picture | I148 |  |
| `line_start_state.py` | an old measurement (statistics), reads EVA or arose before the canon of 19 Oct | I159 |  |
| `marker_position.py` | an old measurement (statistics), reads EVA or arose before the canon of 19 Oct | I165 |  |
| `readers_1450.py` | Compares six readers of the year 1450 over the bath pages f75r to f84v: agreement of the number of figures and the colour of the water, the order of pages against the binding and their predictions of writing. | I30 |  |
| `sieve_grammar.py` | a measurement over a dead family of crackers; its FAKTA hold the current picture | I152, I205 |  |
| `sieve_lmreader.py` | a measurement over a dead family of crackers; its FAKTA hold the current picture | I187 |  |
| `sieve_readback.py` | a measurement over a dead family of crackers; its FAKTA hold the current picture | I158 |  |
| `sieve_readback_audit.py` | a measurement over a dead family of crackers; its FAKTA hold the current picture | I186 |  |
| `sieve_targets.py` | a measurement over a dead family of crackers; its FAKTA hold the current picture | I152 |  |
| `todo_anchors.py` | Deferred questions about anchors: forms exclusive to the herbal pages against Egerton 747 and Macer, texts with bursts against lm_scan and repeated sections of words of hand 2. | P39, P40, P41, P42 |  |
| `todo_debts.py` | Measurement debts from TODO section 9: writing rules of hand 4, seriation of folios, spread of facts by the sieve, similarity of A and B, share of labels in the text, unevenness of frequent syllables. | H13, H14, H15, H16, I21, I22 |  |
| `todo_parallels.py` | Checks of the parallel places from parallels.py: the same search on real texts, on the output of the generator gen_e, agreement of places on one folio and what changes in imprecise pairs. | F21 |  |
| `todo_scripts.py` | Five deferred questions about writing systems, the cipher of the head and the sieve of facts: a measure of word order that does not go blind in a script with free forms, and a measure over the seam on hands 1 to 3. |  |  |
