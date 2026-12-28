# Wheel analysis: experiments v2

Experiments with the wheel f57v and folio f66r from 26 Oct 2026, when RemoteFox's theory stands as one document: [RemoteFox's theory](remotefox_teorie.md). Older experiments are in [experiments up to 25 Oct](remotefox_analyza_kola_pokusy.md). Each write-up: question, result with numbers and verdict, limits, files; the codes are lines of `docs/FACTS.md`. Words and items in the wheel alphabet.

From 2 Nov 2026 the wheel is read differently in two places ([reading table](remotefox_analyza_kola.md#where-we-read-the-wheel-differently-from-the-transcription), lines 12 and 14): the twelfth place of the row and the sign of the fourth ring after `ar` `o` tentatively `s?` instead of `r?`, `dar` of the fourth ring as `d` `as` (36 items instead of 35). Write-ups up to and including 1 Nov are measured on the reading valid until then and are not recomputed (e.g. the 195 items of the wheel are now 196).

### Wheel atlas and two rules over it (I197, I198)

From where on the wheel must the scribe take the pieces of every word of f66r and of the 200 most frequent words of the book? And do those pieces share one rule, or one row shift per page?

**Result:** **no** for both rules. A shared composition rule (23 relations between pieces) at best z 3.1 in one null out of 184 tests; row shift per page 0.81 against 0.80 ± 0.03 when the shifts are permuted among words. The atlas itself is a tool, not a measurement.

**Limits:** the atlas has no count of `e` with place, no "under what after the turn" and no direction of the beaks; the only recurring candidate "row shift −8" from 2.2 to 2.8, do not build on it.

**Files:** `scripts/analysis/kolo/wheel_atlas.py`, `data/results/2026-10-26_wheel_atlas/2026-10-26_wheel_atlas_f66r/wheel_atlas_f66r.md`, `scripts/analysis/kolo/wheel_atlas_rules.py`, `scripts/analysis/kolo/wheel_atlas_page_turn.py` with printouts.

### Glyph angles and the ruler (tool)

RemoteFox: "a thread to the centre of the wheel, or a ruler, and copy what is on the other side, and half of that word". The measured angle of every glyph on the scan and the wheel as discs that turn by angles (`box.sources.wheel`, `box.wheel`).

**Result:** 476 glyphs in 195 items, cuts inside ring items with a median of ±0.10 to 0.15°, centre ±0.4°. What came out of it: zero position 308 to 309.5° (a thread at 309° crosses `v` on ring 1, place 1 of the row `o`, `daiin` on ring 3 and `v` on ring 4; `dairal` starts at 309.5°); the ruler at 202.3° crosses `okeey` and opposite it at 22.3° `okey` (ring 1, 178.5° apart); the only `q` of rings 1 to 4 is in `qokar` (ring 1, 226.9°, quadrant 4).

![The start line and a ruler across the wheel drawn into the scan](../images/clanky/zero_and_ruler.jpg)

*The straight lines of this paragraph drawn into the scan. Blue: the start line at 309°, which crosses the `v` of ring 1, the first `o` of the row, `daiin` of ring 3 and the `v` of ring 4. Red: a ruler from `okeey` through the centre comes out at `okey`. Green: `qokar`, the only item of rings 1 to 4 with a `q`. On the right the three items straightened from the scan.*

**Limits:** at the joint of glyphs (bench, gallows with a loop) a shift of up to ~0.5°; a unit on the line goes entirely into one half. The demonstration on f76r.3 is without a null: `qokey` one line composes from two pieces 4×, `qokeey` not once.

**Files:** `scripts/f57v_glyph_angles.py`, `data/results/2026-10-26_f57v_glyph_angles/f57v_glyph_angles_run.txt`, `scripts/box/wheel/README.md`, `scripts/analysis/kolo/f76r_ruler_line.py`, `data/results/2026-10-26_f76r_ruler_line/f76r_ruler_line_run.txt`.

### Output ring as a hidden state, graph of signs (I211, I212)

Does the hidden state "from which part of the wheel the scribe copies" (output ring, quadrant, or input → output ring) explain the words better than the same wheel with the items dealt anew among the rings? And do the transitions between the states of neighbouring words follow the graph of signs of the centre?

**Result:** emission **holds**: words go from pieces of one ring better than on a shuffled wheel, from 4.1 / 5.3 / 6.9, f66r 7.9; best everywhere input → output ring, the words take mainly from rings 1 and 3 (f66r 0.55 / 0.34), the model does not pick the row as output anywhere. On f66r e.g. `daiin` = the whole item `daiin` (ring 3), `qokeeey` = start of `qokar` + end of `peeeey` (both ring 1). Graph of signs **no**: from 0.3 / 0.6 / −3.1 at strength 1.00, f66r −2.3 weak (strength 0.12).

**Limits:** emission is passed even by a plant with a state drawn after every word (from 3.6 and 9.3), so it measures that words go from pieces of one ring, not a sequence of states. Without turning the disc; 14 to 19 % of words by leakage.

**Files:** `scripts/analysis/kolo/wheel_ring_state.py`, `data/results/2026-10-26_wheel_ring_state/wheel_ring_state_run.txt`.

### Babble as a step on the wheel (I213)

RemoteFox: "`qokeey qokey qokeed okedy` … very artificial words". Are small changes between almost identical neighbouring words of a line steps on the wheel (neighbouring or opposite item) more than a shuffled wheel gives?

![The start of line 3 of f76r with its reading](../images/clanky/babble_line.jpg)

*The line the quote comes from, the start of f76r line 3, with the reading written over the words.*

**Result:** **weak**, check failed (plant 2 of 5). The babble is real and local: 17 to 21 % of neighbouring pairs are almost identical (hands 0.21 / 0.19 / 0.18, f66r 0.17), words shuffled within a page 0.11 to 0.17 (from z 3.4 to 11.1), Latin 0.25 %. The geometry of the wheel is not in them (z −0.7 to −1.5 against the shuffled wheel); a swap of gallows `k t p f` is frequent against arbitrary changes (z 19 / 27 / 30). `qokeey` → `qokey` takes `okeey` and `okey`, which stand opposite each other; outside this pair nothing (z −0.2 to +0.4).

**Limits:** the checks of both named hypotheses (opposite, `qo` in the quadrant of `qokar`) also failed (34 and 35 of 40). `qo` in the quadrant of `qokar`: z −0.2 / −0.1 / −1.6.

**Files:** `scripts/analysis/lavice/neighbour_wheel_steps.py`, `data/results/2026-10-26_neighbour_wheel_steps/neighbour_wheel_steps_run.txt`.

### Sign before the line and labels from the start line (I210)

Pretests 1 and 2 of wave 1. Does the extra sign before the line carry information about the words from the second on, when we know the first word? Do labels continue after `o` by the places of the row `l d r k t` more than text?

![The top of f66r: a column of words, a column of signs and the lines of text](../images/clanky/sign_before_line.jpg)

*What "the sign before the line" is: the top of f66r. On the left a column of words, next to it a column of single signs, one beside every line, and then the lines of text themselves.*

**Result:** the sign before the line **indistinguishable behind the seam** (⚠): under the null page × last unit of the first word S +3.5 sd, only the first unit of the 2nd word carries it (+3.2 sd); from the 3rd word +1.4 sd. It can be the path sign → start of the 1st word → start of the 2nd word (babble), which the null does not hold. Labels **not supported, weak**: after `o` 0.765, words in `o` in the middle of a line 0.767, null 0.838.

**Limits:** f66r (32 lines) and f49v (26) themselves below resolution; a finer null would hardly move anything with 508 lines; labels without a plant.

**Files:** `scripts/analysis/f66r/column_char_line_info.py`, `data/results/2026-10-26_column_char_line_info/column_char_line_info_run.txt`.

### Geometric search, wave 1

RemoteFox's theory, key from the column of f66r, 10,368 machines (thread / ruler / no line, whole item / half, step of 9 values, discs 12|34 and 1|2|34), reading back with a Latin LM.

**Result: weak, page not read (I223).** The true wheel does not read f66r better than shuffled wheels (830 against 925 bits), shuffled signs of the column or shuffled lines; a planted Latin of the same shape is found and read (+1,855 bits, back 43 % of letters). His bet (12|34, input row, whole item or half, step by a place) was inside and did not read the page.

**Limits:** excludes only these combinations of axes; most axes remain (syllable / word, other division of discs, output ring, graph of signs, inscriptions of the centre, beak as a jump, place 16 as a bench sign, `e` and `i` from the wheel). The variant "one sign" was not assessed.

## Words of the wheel that the text does not write (26 Oct, description)

RemoteFox: is there a word on the wheel that is not used, or its parts? Words of rings 1, 3, 4 against the text (his reading where it is, EVA, without f57v).

**Result:** 11 of 55 words the text does not write either whole or as a part: `soeos`, `soefchees`, `defo`, `rkedam`, `dkals`, `pchchy`, `shkeal`, `dydas`, `sher` (ring 1), `dkedar`, `deeodal` (ring 3); ring 4 the text writes whole. Each of them can be cut into a start and an end that the text knows (`rke|dam`, `dke|dar`, `pch|chy`, `dee|odal` …): the right halves are common word endings (`dar` 731, `chy` 942, `al` 2,097), the left ones rare starts (`rke` 1, `dk` 19). For long words shuffled letters hardly give that (`soefchees` 1 %, `rkedam` 13 %).

![The eleven words of the wheel that the text does not write](../images/clanky/unwritten_words.jpg)

*The eleven words of rings 1 and 3 that the book never writes, numbered on the wheel and straightened from the scan on the right. Four of them are captioned with the cut into a start and an end that the text does know.*

**Limits:** description without registration and without a null of words; the direction (the book composes from the wheel, or the wheel from the book) it does not decide, only reading back in wave 1 can do that. It supports the piece "half behind the thread".

**Files:** calculation by Fable in the conversation of 26 Oct; write-up in the `~/.claude` handover (outside the repo).

## What the wheel cannot compose (26 Oct, description)

RemoteFox: what is in the book that you cannot compose with the wheel if you deal out the signs like this? Pieces = starts and ends (≥ 2 signs) of all words of rings 1, 3, 4, words of the text composed from them one after another (EVA, without f57v).

**Result:** from the halves alone 64 % of word types cannot be composed (38 % of occurrences). With the added standalone marks of rings 1, 3, 4 only 19 % of types (9 % of occurrences) and the rest is almost only gallows in a bench: `chckhy`, `cthy`, `chcthy`, `shckhy`, `cthol` … So the wheel composes the book except for the bench with a gallows. The remainder outside the bench (`pol`, `oiiin`, `shan`) was only a division in EVA: in the canon `p` is a mark and the family `a` is one sign, and that remainder vanishes (RemoteFox). With `e` as a state mark (hypothesis, test running) the bench would vanish too and the wheel would compose everything, which only confirms that composition alone proves nothing. More precisely by his rules (ring marks may stand alone, bench aside): without the bench 2.9 % of occurrences remain, and that is `p` standalone (the wheel has only `f` at place 9, ~180 occurrences), the family `a` without `i` (`an`: `dan`, `chan`, `qokan`, `shan`, ~120 occurrences; the wheel has the family `a` only with `i`) and transcription trifles (`g`, bare `c`, ~60). With `p` = `f` and `g` = `m` the only form that the wheel does not show is `an` without `i`; that fits his suspicion about the count of `i` (test `i_pocet_stav` assigned).

**Limits:** description without a null; in the EVA spelling (in the canon the bench is `e`+sign+`e` and the special case would vanish, that is the hypothesis `e_znacka_stavu`, test running). The direction "book from the wheel" is RemoteFox's prior ("to write out a wheel that composes text is easy"), not a finding.
