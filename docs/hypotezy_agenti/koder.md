# Encoder: where a message can sit and how to look for it (2 Oct 2026)

The view of information theory and cryptanalysis. The premise of the assignment: behind the text is an ordinary language and an encoder that a scribe can manage from his head (one or two small tables, one or two operations per unit, a state visible on the page or sustainable in the head, free choices "by dice"). The numbers are from `PROPERTIES.md` and `docs/FACTS.md`; where I count myself, it is marked as an **estimate**. I ran nothing. The tables in the examples are invented for illustration, not found.

Notation: word = a Voynich word; unit = a piece of plaintext (letter, syllable, word); ρ = the share of words that carry the message; g = the mutual information of neighbouring units of the plaintext.

## A. What follows from facts 3 and 4 together

### A1. The basic inequality

A decoder from the head is a function `u = d(word, visible state)` with a description in tens of items. The stream `u` is then the plaintext itself (or its mapping) and carries its dependencies at full strength. Private randomness (dice, homophones) does not lower the true mutual information, it only hides it from an estimate that counts with whole words. After merging words into the classes of the decoder it returns. Therefore:

- An encoder that preserves the order and writes a unit into a compartment carries over into the stream of that compartment a dependence ρ² · g (both neighbouring places must be carriers).
- The project measured the stream of letters of 44 language groups: g = 0.28–0.93 bits at distance 1, 0.09–0.33 at 2, 0.03–0.13 at 3. The stream of words: [held-out gain](../archiv/EXPERIMENTY_do_2026-10-29.md#pomaha-predchozi-slovo-hadat-dalsi-zisk-slova) median 0.25, minimum 0.020.
- Voynich: all 81 cells "part → part" at distance 2–4 lie within −0.020 to 0.017; at distance 1 only the end → beginning is nonzero (0.03–0.11) and that is governed by a sign, not by the word (D5).

From this: a stream of letters in any single compartment has ρ ≤ √(0.02 / 0.28) = **0.27**. A stream of words has ρ ≤ √(0.005 / 0.25) = **0.14** for a typical text and ρ ≤ 0.5 for the least linked text of 503.

The sensitivity can be raised. For a table k × k over N = 30,000 pairs the null expectation of mutual information is (k − 1)² / (2N ln 2): for k = 5 it is 0.0004 bits with a standard deviation 0.00014; for k = 16 it is 0.005 ± 0.0005 (**estimate**). A pooled test over the whole manuscript thus sees a dependence from 0.002 bits and the ceiling falls to ρ ≤ √(0.002 / 0.28) = **0.085**.

### A2. Where the redundancy goes

A scribe from the head cannot compress. Latin has about 4.0 bits per letter without context and 1.5–2 bits with context; the difference must appear somewhere as a dependence. There are only four ways not to show it:

1. **A key as long as the message.** From the head it is impossible, unless the key is visible on the page (the previous word, the line above, the line mark). Then the attacker sees it too and the dependence returns after conditioning on the key.
2. **Destroy the order before encryption.** Entries without sentences in random order. Then g = 0 and no statistic of order has anything to find.
3. **Dilute.** The message only in a small share of places, the rest habit.
4. **Spread** a unit across distant words. Distances 2–12 and the vertical and diagonal direction are measured zeros (F16, E15), so only a step longer than 12 words outside the grid of lines remains. That is not possible from the head.

### A3. What the seam, clusters and sheet weather say

- **[The seam](../../PROPERTIES.md#seam-between-words)** (end → beginning of the next word, forward, holds also for words with a single occurrence, the same word has `qo-` after `-y` in 52% and otherwise in 17%): the prefix is not a property of a word, but of a place. The compartment of the prefix (1.41 bits) is thus either a habit, or a channel keyed by a visible state. It does not carry dictionary content.
- **The ending** alternates on the same core in one line (P3) and follows the sheet (H4, H9). The core knows 0.85 of 2.24 bits about it. About 1.4 bits remain free and of these 0.07–0.2 is taken by the sheet.
- **Clusters of cores** (word skeletons cluster 1.5–1.7, H8): the core cannot be a letter or a syllable under a fixed table, because the frequencies of letters are stable in blocks of 200 words (a cipher with a fixed key 0.9–1.0). The core is either a unit of the size of a word (a topic), or a habit with a slow state, or a table that changes by sheets.
- **[Repeated series of 4 words](../archiv/EXPERIMENTY_do_2026-10-29.md#opakovane-rady-tri-az-sesti-slov) 0–5.6 per 1,000** against a median of 87: a fixed mapping word to word is excluded. A key with n equally frequent values lowers the number of repetitions n-fold; from a median of 87 to below 5.6 we need n ≥ 16, from the fifth percentile (14) n ≥ 3 suffices.
- **Strings of 16 signs repeat as in texts**: chance is not at the level of signs. The whole word or the whole compartment is chosen.

### A4. Budget by channels

| channel | gross capacity (bit/word) | what is measured | ceiling for a message with preserved order | ceiling for a message without order |
|---|---|---|---|---|
| core | 5.26 | core → core ≈ 0 at 1–4; it clusters | 0.27 × 5.26 = **1.4**; after the pooled test 0.45 | about 5 |
| ending | 2.24 (1.4 with a known remainder) | stream of endings 0.03 (letters ≥ 0.22); sheet weather | **0.4–0.6** | about 1.2 |
| prefix | 1.41 | only the seam 0.03–0.11 | **0.4**; with a key from the seam up to 1.3 (family 4) | 0 (it is a property of a place) |
| [free forms](../archiv/EXPERIMENTY_do_2026-10-29.md#2-volne-varianty-dva-tvary-jedno-pismeno) `k/t`, `ch/sh`, `ain/aiin` | 0.6–0.9 (**estimate**: gallows in 43–54% of words × entropy 0.91–0.98, `aiin` 0.1–0.16, the rest `ch/sh`) | no fixed-length code 3–8 (B8); inertia 62.5 against 57.5% (B3) | **≤ 0.9**, only a variable-length code | the same |
| place: gaps | about 0.1 (**estimate**: an optional gap in 10–15% of words × 0.77 bits) | 94–96% of gaps given by the surrounding | **≤ 0.1** | the same |
| place: start of a line | about 0.1–0.2 | an extra letter given by the following sign from 0.63–0.80 bits; the binding only by a line | **≈ 0** as a stream; possible as a key (family 3) | — |
| sparse places | ρ × 9 | stream of rare words 0.000 (F13) | marked places: **excluded** where tried; unmarked: 0.14 × 9 = **1.3** | — |
| long range (sheet) | about 20 bits per sheet | 52 sheets | **0.02** | — |

The sum for a message that holds the order: at most about **1–1.5 bits per word**, that is 0.25–0.35 of a letter per word, in the whole manuscript 10–13 thousand letters (about 2,000 Latin words). After a pooled test with a sensitivity of 0.002 bits the ceiling would be 0.35 bits per word, about 3,000 letters. At full speed (5–7 bits per word) only a message without order passes: a bag of entries.

## B. Families of encoders

Ordered by how easily a 15th-century scribe would do it. For each it is said how it stands against the measurements. Example: "Recipe radicem ireos et coque in aqua pluviali donec tertia pars consumatur".

### 1. An abbreviation over a telegraphic text, ending free

**State.** The last sign of the previous word; [the favour of endings on a sheet](../../PROPERTIES.md#page-sheet-forms-a-and-b).
**Input.** A text stripped of function words (`et`, `in`, `donec` drop out); entries without sentence order.
**Tables.** A (first letter → compartment of gallows, 8 classes): `c g q → k`, `r l → t`, `p b f → p`, `a e o u → nothing`, `i → l`, `t d → lk`, `s x → lt`, `m n → f`. B (second letter → middle): `a → ch`, `e → e`, `i → ee`, `o → sh`, `u → che`, `r l → she`, another consonant `→ ched`. C (last letter → a triple of endings): `a e → y dy edy`; `i o u → ey eey eedy`; `m n → ain aiin am`; `s → ol al l`; the others `→ ar or r`.
**Output.** A + B + one ending of the triple (the one that fits the next word and the favour of the sheet); `o-/qo-` before a gallows by the seam.
**Example.** recipe `tedy`, radicem `qotchaiin`, ireos `lsheol`, coque `okshedy`, aqua `chedy`, pluviali `psheey`, tertia `olkedy`, pars `pchol`, consumatur `okshor`. `coque` and `consumatur` have the same core: the reader must know the recipe.
**Speed.** One entry per word; fixed about 3 + 2.8 + 2.3 = 8 bits, that is 2 letters per word out of an average 5.5 (**estimate**).
**Decoder.** Three tables and knowledge of the field; it is a mnemonic aid, not an unambiguous record.
**Against the measurements.** `head_ciphers.py` gave 16 of 21, but only over a shuffled list. [Real lists and recipes have linkage](../archiv/EXPERIMENTY_do_2026-10-29.md#maji-skutecne-seznamy-a-tabulky-navaznost-slov) (0.13–0.56, F11). The family thus needs the order of entries to be random, and none of the 503 texts has that.
**Test.** The agreement of the class of the ending for rare cores. Units: pairs of occurrences of the same core with 2–6 occurrences and a length ≥ 3 signs. Statistic: the share of pairs whose endings fall into the same class under the best division of 16 endings into 5 classes (search the division on half of the data, measure on the other). Message: ≥ 0.7 (the last letter determines the word). `gen_d`: the same search gives about 0.3–0.4. The deciding one, however, is an external anchor (section C).

### 2. Carrier words marked by a free form, the rest filler

**State.** None; the filler is written by habit as in `gen_d`.
**Input.** A letter.
**Table.** Letter → ending (16 items, the alphabet contracted to 16): `e → y`, `i → aiin`, `a → edy`, `u → ol`, `t → ain`, `s → ar`, `r → dy`, `n → ey`, `o → or`, `m → al`, `c → eey`, `l → eedy`, `p → am`…
**Output.** A carrier word has the gallows `t`, the filler has `k` or no gallows.
**Example.** RECIPE: `qokeedy` **`otdy`** `chedy qokain shedy` **`oty`** `ol` **`qoteey`** `chey daiin okal` **`otaiin`** `shedy qokedy` **`otam`** `chol` **`qoty`**.
**Speed.** The share of words with `t` is about 0.18 (**estimate**: gallows 43–54% × `t` 33–42%), that is 0.18 of a letter per word, in the manuscript about 6,800 letters.
**Decoder.** A rule of the mark and a table of 16 items.
**Against the measurements.** ρ = 0.18 is below the ceiling 0.27 for an unmarked stream. But the selected stream nobody measured. Against speak B1 (the surrounding of `k` and `t` similar from 0.965–0.989) and B4 (the share of `aiin` [follows the hand](../../SCRIBES.md)).
**Test.** For every two-form pair (`k/t`, `ch/sh`, `ain/aiin`, `e/ee`, `o/qo`, `p/f`) and both polarities select the subsequence of words with the given value and count the held-out gain of the ending (and of the first sign of the core) from the previous element of the subsequence. Comparison: 1,000 random subsequences of the same size from the same lines. Message: ≥ 0.2 bits. Filler: 0 ± 0.01. The same for about 50 further visible predicates (the word after a line mark, the word before `-m`, length ≥ 7…); it is a generalization of F13.

### 3. A line key written by a mark at its start

**State.** A row r of the table for the whole line; it is chosen freely, only not the same as the one above (that is E12). The mark (`y s d o q` or nothing) is a key written openly.
**Input.** A word of plaintext, abbreviated as in family 1.
**Table.** Table A as a circle `nothing k t p l lk lt f`; the mark determines the shift (`nothing` 0, `y` 1, `d` 2, `s` 3, `o` 4, `q` 5).
**Output.** As in family 1, only the compartment of gallows shifted by r.
**Example.** `recipe` (r → `t`): in a line without a mark `tedy`, in a line `y` shift 1 → `pedy`, in a line `d` shift 2 → `ledy`. The same phrase comes out the same only in lines with the same mark.
**Speed.** As family 1, but over a continuous text: 2 letters per word.
**Decoder.** Table A and 6 shifts.
**Against the measurements.** It explains the reset at the end of a line (E1) and the avoidance of the same sign one under another. There are effectively about 6 marks, repeated series fall from 87 to 14, not below 5.6; the word gain from 0.25 at most to 0.04. It passes only with an unusually little linked text. Against: the extra letter is given from 0.63–0.80 bits by the following sign (`y` before `t` in 93%), which looks like orthography, not a key.
**Test.** The mutual information between the line mark and the first sign of the core for words at the 3rd and further place of the line (omit the first two words because of E14), above the zero obtained by shuffling marks between lines of the same page. A message with a shift: 0.1–0.5 bits. Habit: 0 ± 0.002. A second test: the ratio of the frequency of common series of 3 words between pairs of lines with the same and with a different mark (at the same distance of pages). Message: ≥ 5. Habit: 1.

### 4. An autokey from the seam

**State.** The last sign of the previous word, g ∈ {`y`, `n`, `l`, `r/s`, other}. The scribe chooses the ending freely, thereby he himself draws the key for the next word and writes it openly.
**Input.** A digit 1–5; a letter = two digits from a square 5 × 5 (row 1: `e i a u t`, 2: `s r n o m`, 3: `c l p d q`, 4: `b g f h x`).
**Table.** 5 rows × 5 beginnings. After `y`: 1 `qo`, 2 `o`, 3 `ch`, 4 `d`, 5 `a`. After `n`: 1 `ch`, 2 `o`, 3 `d`, 4 `a`, 5 `qo`. After `r/s`: 1 `a`, 2 `ch`…
**Output.** The beginning of the word by the table, the rest of the word habit.
**Example.** R = (2,2), E = (1,1), the start of a line is read as row `y`: `okeedy` (2) `otain` (2; ends in `n`) `chedy` (1 after `n`) `qokal` (1 after `y`). The most frequent digit 1 gives exactly `qo` after `-y` and `ch` after `-n`, that is the shape of table D15.
**Speed.** At most 1.3 bits per word; one letter per two words.
**Decoder.** A table of 5 × 5 beginnings and the square.
**Against the measurements.** Without conditioning on the key the beginning → beginning is zero even if a message exists (the key is random and independent), so F17 does not exclude this family. A pure permutation table, however, demands that the sorted profile of probabilities of beginnings be the same after every ending; D15 gives peaks of 31% (after `y`), 41% (after `n`), 43% (after `s`), 24% (after `r`), which is not the same profile. The pure form is thereby almost dealt with, the form with noise remains.
**Test.** (a) Agreement of profiles: sort p(beginning | last sign) descending for every row, measure the Jensen–Shannon distance between rows against a bootstrap. A pure autokey: 0 (sample noise about 0.001 bits). Habit: arbitrary. (b) De-keying: for every row search for a permutation of beginnings (5 rows × 7! possibilities, by hill climbing) that maximizes the mutual information of the de-keyed stream at distance 1 and 2; measure on a held-out half. Message: ≥ 0.1 bits and a difference between even and odd alignment. `gen_d` and a text shuffled within a line: 0 ± 0.01.

### 5. The length of a run in a free form

**State.** A counter up to at most about 20.
**Input.** A letter with the frequency rank i (`e` 1, `i` 2, `a` 3, `u` 4, `t` 5, `s` 6, `r` 7, `n` 8, `o` 9, `m` 10, `c` 11, `l` 12, `p` 13…).
**Table.** Only the order of letters.
**Output.** i − 1 words with `ch` and then one with `sh` (only the words that have `ch/sh` are counted); the words themselves are habit.
**Example.** RECIPE = runs 7, 1, 11, 2, 13, 1: six `ch`-words and a `sh`-word; right away a `sh`-word; ten `ch` and a `sh`; and so on. Altogether 35 words with `ch/sh` for 6 letters.
**Speed.** About 0.15 of a letter per word with this sign; in the manuscript 1–2 thousand letters (**estimate**).
**Decoder.** The order of the alphabet.
**Against the measurements.** B8 tested only a fixed-length code, B3 only the agreement of neighbours. The lengths of runs nobody measured. Against: `ch/sh` is chosen differently at the start of a page (B8) and the choice has inertia, such as the hand has.
**Test.** For every two-form pair and both polarities: the sequence of lengths of runs between occurrences of the marked form; the mutual information of neighbouring lengths (merge lengths ≥ 12). Message: 0.28–0.93 bits, because a run is a letter. Habit: a geometric distribution and 0 ± 0.01 after subtracting shuffled runs within a page.

### 6. A code of pairs (a row word and a column word), a class from two compartments

**State.** An even or odd word.
**Input.** A letter as (row, column) in a square 5 × 5.
**Table.** The number of the beginning (other 0, `o` 1, `qo` 2, `ch/sh` 3, `d/s/y` 4) and the number of the end (`y` 0, `n` 1, `l` 2, `r` 3, other 4). The class of the word = the sum modulo 5.
**Output.** The first word of a pair has the class of the row, the second the class of the column. Each class is given by 5 combinations, so the seam and the sheet weather can be satisfied at once.
**Example.** R = (2,2): `okain` (1 + 1), `cham` (3 + 4 = 7 → 2). E = (1,1): `otedy` (1 + 0), `raiin` (0 + 1).
**Speed.** 0.5 of a letter per word.
**Decoder.** Two series of five and the square.
**Against the measurements.** For a class by a single compartment it is excluded (F17, G9). A class from two compartments has not been tried. Addition modulo 5 for every word is on the edge for a scribe; the speed of 0.5 of a letter per word is above the ceiling from A, if I find the class.
**Test.** Over all assignments of numbers (two mappings into Z_m, m = 4–6, by hill climbing) maximize the difference: the mutual information of classes of neighbouring words at even alignment from the start of a line minus at odd. Message: 0.2 bits (inside a letter about 0.3, across the boundary of letters about 0.1) and in addition 0.1–0.3 bits at distance 2. Filler: 0 ± 0.01 (calibrate with the same search on `gen_d`).

### 7. An optional gap

**State.** None.
**Input.** A bit.
**Table.** None; bit = a detached or stuck ending (`otaram` / `otar am`, `sain` / `s ain`).
**Example.** The letters R, E by five bits (10001, 00101): ten places with an optional gap, that is about 70–100 words.
**Speed.** At most 0.1 bits per word, 0.02 of a letter per word, in the manuscript several hundred letters.
**Decoder.** A list of detachable pieces and a five-bit alphabet.
**Against the measurements.** `sain` 142 : `s ain` 41 is far from half and half; a fixed-length code would have a dip of entropy at the alignment.
**Test.** The stream of decisions at places where both forms are attested at least 10×: the difference of entropy of groups between alignments for lengths 3–8 (like `bit_channel.py`) and the share of detachment by hands. Message: a dip of −0.3 to −0.5 and the same share for all hands. Habit: a dip up to −0.06 and the share by hand and sheet.

### Summary of families

| family | letters per word | standing against measurements | what is missing to measure |
|---|---|---|---|
| 1 abbreviation over entries | 2 (one entry) | passes only with a random order of entries | agreement of classes of endings; external anchor |
| 2 marked carrier words | 0.18 | not tried | gain in selected subsequences |
| 3 line key | 2 | strained (few keys, E14) | mark × interior of a line |
| 4 autokey from the seam | 0.3 | the pure form almost falls on D15 | profiles and de-keying |
| 5 run length | 0.15 | not tried | binding of neighbouring runs |
| 6 code of pairs from two compartments | 0.5 | not tried, hard for a scribe | difference of alignment |
| 7 optional gap | 0.02 | improbable | alignment and hands |

## C. The deciding test

**What a statistic can decide.** Every encoder that preserves the order and has a decoder with a small table over a visible state must have a stream `d(word, state)` with the dependence of a language. The class of such decoders is finite and searchable. One program:

1. Parametrize `d` as a table (prefix 7 × class of core about 12 × ending 16) × (visible state: the last sign of the previous word, the line mark, the place in the line, evenness) → a class of at most 25, possibly with a selection of a subsequence by one visible predicate.
2. Search for the `d` that maximizes the held-out mutual information of the stream of classes at distance 1–3.
3. Calibrate: plant each of families 2–7 with Latin and Italian text into the output of `gen_d` at ρ = 1, 0.3, 0.1 and check that the search finds it; the same search on pure `gen_d` gives the noise level.

It is an extension of `letter_hmm.py` by conditioning on a visible state and by selection of a subsequence; precisely these two things are so far missing. If Voynich comes out at the level of `gen_d`, every message with a preserved order above about 0.35 bits per word (about 3,000 letters in the whole manuscript) is excluded in the whole permitted class.

**What a statistic cannot decide.** Two things remain:

- **A bag of entries** (family 1 with a random order). `gen_d` has a small vocabulary of a paragraph, and that is exactly the model of a bag. The difference between "the words of a paragraph designate something" and "the words of a paragraph are drawn" is not in the statistics of the text itself. No measure of order, repetition or clusters separates them.
- **A message below the sensitivity ceiling** (below 0.1 of a letter per word, in unmarked places).

Conversely: a statistic that a generator without content has and a message cannot have does not exist. An encoder with free choices can imitate habit in every compartment that it does not use.

**An anchor that decides.** Mutual information between a word and a quantity outside the text, with a check for the sheet:

1. **[The same plant on two sheets](../reserse/pharma_herbal_matches.md)** (I4): 5 strong pairs give p = 0.005, four of them inspired the test. A list of about 20 new pairs written down in advance by people who did not see the labels; the statistic as in `label_test.py`, comparison with other labels of the same page and with other pages of the same herbal sheet. A generator without content gives the percentile 0.5. At the same effect size 20 pairs give p below 10⁻⁴ (**estimate**).
2. **[Corrections by the scribe on the scans](../pozorovani/opravy.md).** Whoever writes filler has nothing to correct. Corrections that change the core (not the shape of a stroke) are evidence that a correct form existed. Count: the number of corrections per 1,000 words and which compartment is corrected; compare with the families (family 1 corrects the core and the class of ending, families 2 and 5 two-form pairs, family 4 beginnings).

![f78r.29, an erased word: a scraped area between chy and ol](../../images/opravy/f78r.29.jpg)
3. **Copying errors** (the eye skipping between identical words, a doubled line): evidence of an original, not of content, but it distinguishes writing from the head from copying.

Without such an anchor only this can be said: a message with a preserved order fits at most into 1–1.5 bits per word and after the proposed search into 0.35 bits; everything else that a word carries (about 7.5 bits) is either a bag of entries, or habit, and the text itself will not decide between them.
