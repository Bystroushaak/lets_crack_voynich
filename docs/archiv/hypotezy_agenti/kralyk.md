# Kralyk's two cipher proposals and the Naibbe cipher (3 Oct 2026)

## Výsledky

Status on the evening of 3 Oct 2026, all six proposed tests computed. The detailed analysis the numbers come from starts below this section; it was written before the measurement, so where it says "not measured", the tables here apply.

**Hypothesis 1: the Naibbe cipher, where the scribe chooses the table by copying neighbouring words.** Measured, does not fit (for Greshko's tables).

| what was measured | Naibbe | with copying (p = 0.5) | manuscript B | fits? |
|---|---|---|---|---|
| word linkage | 0.006 | 0.009 | 0.005 | yes |
| four most frequent cores | 47% | 47% | 54% | almost |
| distinct words per 20,000 | 3,203 | 3,223 | 3,290 | yes |
| of them written once | 41% | 41% | 65% | no |
| seam (end of word → start of the next) | 0.005 | 0.005 | 0.245 | no |
| sieve facts out of 21 | 12 | 12 | 21 | no |
| spelling characters per input letter | 3.02 | 3.04 | | expensive |

- Naibbe hits the order, the core frequencies and the vocabulary size at once and can be read back; none of the project's 68 machines could do that.
- It has no seam and few words written once. Copying from neighbours fixes neither; it only moves the similarity of neighbours towards the manuscript.
- The manuscript read with Greshko's tables (one reading covers 80% of B's words) does not carry a sequence of letters: +0.012 bits, the real cipher +0.588, a cipher with half the words replaced by random ones +0.065. The check passed.
- The table of a word in the manuscript follows the last character of the word before it (+0.016), not its table (+0.001): seam, not copying.
- Limits: holds for Greshko's tables and his cut of the word; a cipher of the same type with different tables is not seen by the test. The weaker copying (p = 0.25) and kralyk's rules S2 and S3 were not measured.

**Hypothesis 2: a sparse cipher, a signal word followed by 5 to 10 words of filler.** There is no practical form of it in the manuscript; the skip by the whole word remains undecided.

| test | planted cipher | manuscript | what it says |
|---|---|---|---|
| fixed offset: spike at frequent words | −1.5 deviations | +2.9 | the test does not see the cipher |
| fixed offset: individual word pairs | −1.3 deviations | +0.5 | the test does not see the cipher |
| K5 chain from the start of the paragraph, skip by a word feature | 14 of 14 found, +9.9 to +22.1 | −1.3 to +1.9, no feature | no such chain |
| K4 five words after the first word of the paragraph resemble it (filler by copying) | +5.4 to +25.7 | −0.3 to +1.8 | filler copying the signal word is not there |
| K3 part of a word copied from the word on the line above | 15 to 16 cells of 54 (strength 0.30) | 0 of 54 | no vertical copying; a weak (0.10) one the test does not see |
| K6 which ready-made measures tell a sparse cipher apart | | | none the chain; nearly all the filler by copying |

- A skip recognisable by eye (word length, first or last character, ending, beginning, number of `e`, gallows) is not in the manuscript: the test has power and found nothing.
- Filler written by copying and varying the signal word is not there: K4 sees it and so do the ready-made measures (core linkage 0.14 to 0.20 against 0.000 to 0.001 in the manuscript).
- The nulls in word distance, linkage and locality say nothing about a sparse cipher with filler without copying: the chain itself is invisible to them. On that kralyk was right.
- What remains: a skip by the whole word (the fixed-offset test has no power for it), a constant skip the same for all words, a combination of features, a chain that does not start with the first word of the paragraph.

Scripts and printouts: `scripts/archive/analysis/naibbe_tests.py`, `data/results/2026-10-03_naibbe_tests/naibbe_tests_run.txt`, `scripts/archive/analysis/fixed_offset.py`, `data/results/2026-10-03_fixed_offset/fixed_offset_run.txt`, `scripts/archive/analysis/kralyk_tests.py`, `data/results/2026-10-03_kralyk_tests/kralyk_tests_run.txt`.

## What the rest of the document is about

An analysis of two experiment proposals that kralyk sent on 3 Oct 2026 ([mdshare](https://www.mdshare.online/s/z6lo7LTivyDL9mWMntUmk); the verbatim text is in `docs/archiv/hypotezy_agenti/kralyk_naibbe_c.md` and `docs/archiv/hypotezy_agenti/kralyk_pevny_odstup.md`), against what the project has measured; the yardstick is `SIFRA.md`.

Both texts are experiment proposals with the status "experiment design, not yet implemented", not results. Kralyk's reasoning behind them (from IRC): a cipher cannot work word by word, because it would not hide the predictability of the words or syllables in sequence; it either mixes the order over a whole block, or it is heavily verbose. That gives two hypotheses: a dense verbose cipher of the Naibbe type, where the scribe copies the free choices from neighbours, and a sparse cipher, where one word in six to eleven is a signal word and the rest is filler.

Where things in this document come from: the Naibbe mechanism is read from the author's code and tables; what the author claims about the cipher is from the abstract and from a summary of the forum discussion, I did not read the paper itself (the publisher's page returns error 403). Kralyk's hypotheses are from his two texts. The manuscript numbers are from `docs/FACTS.md` and `SIFRA.md`. Where I write "inference", it follows from the mechanism and is not measured. I calculated nothing.

## The Naibbe cipher

Michael A. Greshko, *The Naibbe cipher: a substitution cipher that encrypts Latin and Italian as Voynich Manuscript-like ciphertext*, Cryptologia, online 26 Nov 2025, [doi:10.1080/01611194.2025.2566408](https://doi.org/10.1080/01611194.2025.2566408), licence CC BY.

**The tables and code are public.** The author's repository [github.com/greshko/naibbe-cipher](https://github.com/greshko/naibbe-cipher) contains the tables (`references/naibbe_tables.csv`, 414 items), the encryption script `naibbe.py`, the decryption script, the input texts (Pliny, the Divine Comedy) and a finished ciphertext (`encrypted/nathist_output_ciphertext.txt`). The licence is a modified MIT with an obligation to cite the paper. The README links to further data, including the original Excel tables on [Zenodo](https://doi.org/10.5281/zenodo.16415087); I did not open that archive. The transcribed tables and a sample ciphertext are also in the appendices of the preprint by Rozanova and Temerev ([arXiv:2608.17096](https://arxiv.org/abs/2608.17096)), according to the file list. So kralyk's first experiment can be built.

**The mechanism** (read from `naibbe.py` and from the tables):

The unit of the plaintext is the letter. The text is first stripped of spaces and of everything except letters, `W` is written `UU`, `J` as `I`, `K` as `C`, so the alphabet has 23 letters. Then it is split again into pieces of one and two letters: for each piece a draw decides whether it will be one letter (probability 17/36, i.e. 47.2%) or two. In the paper the draw is made with dice; I did not find the exact wording of the rule (on the forum it is called the "snake eyes" rule), the code has only the ratio and a simplified form 18/36.

There are six tables: alpha, beta1, beta2, beta3, gamma1, gamma2. The table is chosen by a drawn card, separately for each letter. In a 52-card deck 20 cards belong to the table alpha, 8 each to the tables beta and 4 each to the tables gamma (ratio 5 : 2 : 2 : 2 : 1 : 1); for a 78-card tarot deck it is 28, 14, 11, 11, 7, 7. The cards are taken from the deck without replacement and the deck is shuffled only when it runs out.

Each table gives each letter three strings: a whole word, a front piece and a back piece. A piece of one letter is written as a whole word from the drawn table. A piece of two letters is written as one word composed of the front piece of the first letter and the back piece of the second, each from its own drawn table. So one letter has six possible words and a pair of letters 36 possible words; if the composed word came out the same as some whole word, it is drawn again. The cipher has no nulls. The reader inverts the tables and does not need to know anything about the dice and the cards.

The whole words in the tables are ordered: the letter gives the back part of the word and the table the front. The letter `b` is `qokchdy` (alpha), `okchdy` (beta1), `otchdy` (beta2), `qotchdy` (gamma1), `olkchdy` (gamma2) and `sheckhy` (beta3). In the project's language, for words of one letter the table thus chooses the beginning (`qo`, `o`, `ol` or nothing) and the free form `k`/`t`, and the letter sits in the rest of the core and in the ending. Several letters have ordinary words of the manuscript instead (`ol`, `chey`, `chedy`, `shedy`, `daiin`, `aiin`, `ar`, `or`, `dal`). The front and back pieces for pairs (`sh`, `qok`, `lk`, `cth` and `aiin`, `edy`, `ey`, `ol`) are combined freely, each with each.

**Length of the spelling.** A word carries one or two letters, at the ratio 17/36 on average about 1.5 letters (my count from that ratio). According to the forum discussion, which cites the paper, the manuscript's 38 thousand words would carry 57 to 76 thousand letters. With a word of 4.4 characters (A6) that is roughly three characters per input letter.

**What the author claims about the cipher.** The abstract (in the repository README): the cipher can be carried out entirely by hand with 15th-century means, the ciphertext of Latin and Italian remains fully legible and "reliably reproduces many key statistical properties of the manuscript at once"; according to him the ciphertext hypothesis remains viable. He does not claim it is a solution. According to the summary of the discussion on [Voynich Ninja](https://www.voynich.ninja/thread-5081-page-2.html), where the author appears as magnesium (I read a machine summary of the thread, not the paper, so I take it as a second-hand claim):

- according to the author it reproduces character and character-pair frequencies, entropy and conditional entropy of characters, the distribution of word lengths, the word structure by the slot grammar and roughly the Zipf distribution of word frequencies; the tables and the card ratio are tuned to the 70 most frequent words of form B;
- according to the author it does not reproduce long-range couplings (every draw is memoryless), phenomena tied to the place in the line, paragraph and page, and the vocabulary: in the manuscript there are only about 29% of the distinct words that the cipher writes, and the cipher can write about five sixths of the words of form B; this holds for form B;
- criticism in the same place (Torsten Timm): the tables are filled with words of the manuscript and the ratios tuned to its frequencies, so the match in those properties is not independent evidence; the complexity is a leap compared with attested 15th-century ciphers.

**What the project says about Naibbe.** We did not measure it ourselves. From the literature (Rozanova and Temerev 2026, `docs/reserse/anchors.md`): the cipher reproduces the weak word linkage, but not the seam (0.006 to 0.009 bits against 0.197) nor the share of words written once (41% against 70% by their measure); that is row D13. In the generative test of seventeen ciphers (`docs/archiv/log_08.md`, row H12 "Naibbe type") there is only a rough imitation with three tables of our own, not Greshko's tables: it came out with a word length of 3.50 ± 0.50, a share of one-off words of 0.22 and a coupling across the word boundary of 0.01.

## Hypothesis 1: Naibbe, where the scribe copies the choice of table from neighbours (Naibbe-C)

Source: `docs/archiv/hypotezy_agenti/kralyk_naibbe_c.md`.

### What it proposes

The text is a dense verbose homophonic cipher of the Naibbe type: every word carries one or two letters, there are no filler words, every letter has several interchangeable spellings. The only difference from Naibbe: among the spellings the scribe does not choose by card, but so that the new word resembles words written nearby, that is earlier on the line or on the line above. The reader inverts the tables and does not need to know the way of choosing. The similarity of neighbouring words that Timm and Schinner describe would then be a by-product of the choice of homophone, and the message would be carried by the identity of the letter.

The neighbourhood of a word in the proposal is the previous `k` words of the same line and the words on the line above up to a distance of `m` places (defaults 3 and 1). There are four rules of choice: S0 a card as in the original cipher; S1 with probability `p` take the table that a random neighbour used in the same role; S2 with probability `p` take the table whose output has the smallest edit distance to some neighbour; S3 like S2 and in addition the split into one and two letters also follows the neighbours. At the beginning of a paragraph and page it returns to S0. The optional S4 adds to the word a free place that carries nothing and is always copied; that already changes the tables and kralyk takes it as a different model.

The experiment has two parts. Part A: build a generator and find out whether some rule hits the properties of neighbours without worsening what Naibbe already hits. Part B: a test that separates, within a word, the components carrying signal from the freely chosen ones (a copy index of each place of the word against neighbours; then a search for a partition of the values of the place into 12 to 30 classes, between which there is no copying and whose sequence looks like a sequence of letters), calibrated on the output of part A and run on the manuscript.

Where I am not sure from reading: the proposal does not say whether the choice of table for pairs of letters is copied separately for the front and the back piece (for S1 "in the same role" it looks like that), and it does not say what the neighbourhood of the first word of a line within a paragraph is (probably only the line above). Kralyk himself writes that the experiment is not meant to reproduce the phenomena at the beginning and end of the line and that he has his description of Naibbe second-hand.

### What would have to be visible in the text

- The free component of the word (the table, i.e. for words of one letter the beginning and `k`/`t`) agrees among neighbours more than chance gives, on the line and below each other.
- The component carrying the letter is not copied from neighbours and its sequence has the properties of a sequence of letters: unequal frequencies, a strong coupling of neighbouring letters, repeated pairs.
- The tables are the same for the whole book, so nothing is renamed between sheets.
- Words written once and the vocabulary are as many as 138 whole words and the composition of 138 front and 138 back pieces give.
- A repeated word of the plaintext does not give a run of the same words, because the split and the choice of table change.

### Property from `SIFRA.md` → fits, does not fit, not measured

"Not measured" means that the project measured neither Naibbe nor Naibbe-C; in brackets is where the literature or the mechanism points.

| property | status | why, reference |
|---|---|---|
| the unit is the word, not the syllable and not the character; the word carries 8.9 bits (C1) | not measured | a Naibbe word carries one to two letters and the choice of table; how many bits that gives is not calculated |
| a character carries 1.9 bits, fixed places of the characters (A1, A2) | not measured (author: fits) | the tables are composed of strings of the manuscript, so it is built in, not explained |
| word length 4.4 characters, variance 1.54 (A6) | not measured (author: fits) | tuned to the manuscript |
| the word is one cell of a table, the parts are bound by 0.56 to 0.74 bits, half of the combinations are missing (A14) | not measured (inference: does not fit) | for pairs of letters the front and back piece are drawn independently; machine M7 B with pieces turned separately gave a coupling of 0.026 against 0.32 to 0.35 (`mechanismus.md`, section h); according to the forum only 29% of the words that Naibbe writes exist in the manuscript |
| unequal frequencies of cores (G11) | not measured | point 2 |
| vocabulary size, words written once, open vocabulary (C2, C3) | not measured (literature: does not fit) | point 3 |
| the free forms `k`/`t` carry nothing, the choice predicts nothing, the hand has inertia (B1 to B3) | fits | `k`/`t` is in the tables the difference between tables (beta1 `ok-`, beta2 `ot-`; alpha `qok-`, gamma1 `qot-`), i.e. a homophone; the inertia 62.5% against 57.5% is what the copying of the choice predicts, only weak |
| stream of cores 0.000 to 0.003, stream of endings 0.03 bits (F2, G9) | not measured (inference: does not fit) | point 1 |
| seam, reach of the gallows, break at the end of the line (D1, D18, E1) | not measured (literature and inference: does not fit) | point 5 |
| memory is one link, nothing holds across several words (F16, F17) | not measured (inference: does not fit for the rules with `k` = 3) | copying from the three previous words gives a coupling also at distance 2 and 3; the manuscript has 0.001 to 0.004 already at distance 2 |
| neighbours with the same front piece only as chance (8.7 to 11.2% against 8.9 to 10.1%) | not measured (inference: does not fit) | the rules S1 to S3 do exactly this: the neighbour gets the same table, i.e. the same beginning |
| line under line: word above word says nothing (E15), copying from the line above not confirmed | not measured (inference: does not fit) | half of the neighbourhood in the proposal is the line above |
| the first word of a line has an extra letter, the last form "before a pause" (E3, E4, E14) | does not fit | kralyk himself: the experiment does not reproduce it |
| there is no key, no period (F20, H17) | fits | the cipher has no key, the reading does not depend on the table |
| the order of the input is not in the output (F1) | not measured (literature: fits for S0) | point 1 |
| no repeated runs of words (F18) | not measured (inference: fits) | six to 36 spellings of the same piece and a random split of the run break them |
| a rare word does not return (P43, P39, P14) | not measured | point 4 |
| frequent words cluster, sheet preference (H3, H5, H17) | not measured | point 6 |
| A and B one vocabulary, different preference (H1) | not measured | the tables are only for form B |
| labels (D9, P19) | not measured | point 8 |
| written off the top of the head, fluently, by five people, almost without corrections (P35) | condition of the assignment not met | point 7 |

### Eight points

**1. Word linkage and core linkage (F1, F2).** Naibbe has, according to Rozanova and Temerev, a weak linkage of whole words like the manuscript, and our simulated cipher "letter per word" gave 0.011 (F3). That fits, but it says nothing: zero is given by any spelling that writes one unit by many words. It is worse on the parts of the word. For words of one letter the letter sits in the rest of the core and in the ending, the same in all six tables. Two such words in a row (less than a quarter of the pairs, inference from the ratio 47%) are therefore two neighbouring letters of the text, and their cores and endings should know about each other as much as neighbouring letters do: the stream of letters of 503 texts has at least 0.22 bits (G9), the manuscript has in the cores 0.000 to 0.003 and in the endings 0.03. Copying the choice of table changes nothing about that, because it does not concern the component with the letter. Status: not measured; from the mechanism I expect a trace that the manuscript does not have. The nearest measured thing speaks in the same direction: an attack with the letter transitions of European languages gave +0.28 on the simulation and at most +0.07 on the manuscript (section L), and that is precisely the case without nulls.

**2. Unequal frequencies of cores.** In the manuscript four cores (`k`, empty, `ch`, `kch`) make 45 to 53% of the words. In the Naibbe tables most whole words have the form `qok…`, `ok…`, `ot…` and the frequent vowels got `ol`, `chedy`, `aiin`, so a large share of the cores `k`, `ch` and empty is built into the tables. How much exactly, nobody has counted in our cut of the word. Status: not measured; if it came out, it is not evidence, because the tables are tuned to the word frequencies of form B. Copying (S2, S3) can shift the frequencies of the tables; kralyk watches that.

**3. Vocabulary size and 65% of words written once.** According to Rozanova and Temerev Naibbe has 41% of words written once against 70% of the manuscript by their measure; our measure gives the manuscript 65 to 68% (C2). The Naibbe vocabulary is finite (138 whole words and at most 138 × 138 composed), the manuscript has a Heaps exponent of 0.65 to 0.69 (C3). Copying from neighbours narrows the choice, so it removes distinct words, not adds them (inference). Status: not measured; according to the literature it does not fit and the change goes the wrong way.

**4. A rare word does not return in the neighbourhood, a page has no topic (P43, P39, P14).** Here the dense cipher by letters has an advantage: the word is not a word of the text, so the topic of the page is not projected into the words, and a rare word is a rare combination of tables. The original Naibbe (S0) should thus not have locality. Copying spoils that, though: when the same pair of letters appears again in the neighbourhood and the scribe takes the tables after the neighbour, the same rare word is written a second time. This is exactly what the scribe's guide fails on (own repeated word per 90 words 0.31 to 0.37 against 0.01 to 0.07 in the manuscript). Status: not measured; S0 should fit, S1 to S3 are threatened all the more the larger `p` is.

**5. Seam, reach of the gallows, end of the line (D1, D18, E1).** The original Naibbe has no seam (0.006 to 0.009 bits, D13). The rules S1 to S3 will not produce it, because they do a different thing: the neighbour gets a similar word, i.e. the same beginning. The seam of the manuscript is a relation between the last character of a word and the first character of the next one (after `-y` the next word begins with `qo-` in 31%, elsewhere in 5 to 9%), the character decides, not the word (D5), and the beginning knows nothing about the beginning of the neighbour (F17). That is a rule of choice by the end of the previous word, not by similarity. Status: not measured, does not follow from the mechanism. Two things about it, both inference. First, if the rule of choice were replaced by "choose the table by the last character of the word before", the seam would come out and with it, for free, also D18, because the table in Naibbe determines the beginning and also whether the word has a gallows (beta3 writes words in `sh-` without `k`). But that is a different hypothesis from kralyk's, and the project tried something close to it: "letter per word, four spellings by boundary, half nulls" passed 18 of 19 on the old sieve and failed on the clusters and the weather of endings (section L, brute force). Second, the break of the seam at the end of the line: the neighbourhood "previous words of the same line" breaks off by itself at the end of the line, but the proposal adds the line above to it, and there the manuscript has nothing (E15) and the first characters of lines under each other even avoid agreement (E12, E20).

**6. Sheet preference is a preference, not a key (H17).** The direction fits: the tables are one for the whole book, so nothing is renamed, and copying can make a local fashion. Two difficulties, both inference. Scale: the neighbourhood has three words and one line, the manuscript's preference holds across a sheet; S1 moreover has the long-run shares of tables equal to the shares of the cards, so it does not produce a drift. And what clusters: in the manuscript families of forms with the same ending (H4), whereas copying of the table gives for words of one letter clusters of the same beginning; the ending there is held by the letter. For words of two letters the back piece is a homophone and a fashion of endings can arise from it. The original Naibbe without copying is a cipher with a fixed key and that has clusters of frequent words 0.9 to 1.0 against 1.46 to 1.72 (H3). Status: not measured.

**7. Length of the spelling and writing off the top of the head.** The spelling comes out at around three characters per input letter, the project's condition is at most about two; the whole manuscript would carry 57 to 76 thousand letters. The aid has 414 items in six tables. The whole words are regular (the table gives the beginning, the letter the rest) and those can be learned; 276 front and back pieces for pairs of regular ones cannot. Kralyk's modification removes the dice and cards from the aid, the tables stay. Five scribes who write fluently and almost without corrections (P35) would have to know them by heart. Status: condition of the assignment not met in length; for writing off the top of the head it is inference, not measurement. The author himself, according to the forum, admits that the cipher is a leap in complexity compared with attested 15th-century ciphers.

**8. Labels.** A label of one word would be one or two letters. That would explain why the same words stand by different things (55 of 85, P19) and why labels cannot be read as names (I20); a letter as a reference by a drawing is imaginable, but that is inference, not measurement. The form of the label does not follow from the mechanism: 92% of the labels with a core in `k` begin with `ok-`, `qok-` has 2% (D9), whereas a card would give most often the table alpha, i.e. `qok-`. A rule "without a neighbour write with the table beta" would have to be added. And the labels of the zodiac, if they were letters, should be a sequence; they are not (I18). Status: not measured; two things fit by themselves, the form does not.

### What of the proposed experiment the project has already measured by another route

- **Similarity of words by place in the line and in the lines above** (part A, tables after Timm). Copying from the line above: the effect was the position in the line, without extreme positions +0.004 (languages +0.023; `EXPERIMENTY.md`, "Did the scribe copy from the line above?"). Word above and diagonally: −0.010 to 0.008 (E15). Repetition at every other word 2.6 times, the generator of Timm and Schinner 49 times (F6); aligned repetitions 1.97 / 1.11 / 1.03 / 1.06 against 4 to 6 (F8); repetition of pairs within 200 words 1.9 to 3.2 times as individual texts (F7). The same front piece among neighbours as chance, the same ending 1.2 times, but the same at every other word too (P30); only the core returns within three or four words. The proposal's assumption that the manuscript has a strong similarity of neighbours is thus confirmed by our measurements only to a small extent.
- **Coupling of characters across the word boundary and how much of it disappears by shuffling** (D1, D10, E1).
- **Word linkage over a shuffled line** (F1) and **repeated runs of three to six words** (F18).
- **Copy index by places of the word** (part B, step 1). Nine pairs of word parts at a distance of 1 to 4: the only coupling goes from the ending to the beginning of the next word, everything else in noise (F17); the same place of the word among neighbours at most 0.040 bits (A15). Horizontally, then, no place of the word is "copied"; the result of step 1 is for the most part known and negative.
- **The search for classes whose sequence looks like letters** (part B, step 2), several times and by another route. The search for 20 classes against a null that preserves the seam: check failed, planted letters are not found by the test, about the cipher "letter per word" it says nothing (`scripts/archive/analysis/class_seam.py`). Reading of 1,256 selections and symbols including the cell core × ending: none stands out, the remaining order is 0.02 to 0.04 bits and it is the colour of the place (`scripts/archive/analysis/null_readings.py`). The attack "part of a word = letter": the manuscript comes out as a generator without content (section L). The last character of the word as a key for reading the next word: no (`scripts/archive/analysis/seam_key.py`).
- **Check with a copying generator** (step 5.7 of the proposal): we have our own generator after Timm and Schinner (`scripts/self_citation.py`).

### What is not measured and would have to be calculated

- The original Naibbe and Naibbe-C by our measures: we never ran the finished ciphertext or the generator through the sieve.
- Similarity of words by edit distance 1 and 2 by place, against a null that holds the seam and the page.
- A copy index of the places of the word in the vertical direction (word above, above left, above right).
- A partition of the values of a place into classes by the similarity of the neighbourhood (Jensen–Shannon) and a "like letters" score, with calibration on an output where the truth is known. Our search for classes took the word parts as they are; clustering of homophones into classes we did not do at the level of word parts (at the level of characters yes, B1).
- The power of the test with a wrong decomposition of the word (step 5.6 of the proposal).

## What was calculated

Tests K1 and K2 from the section "What would decide" and with them the rule S1 from kralyk's proposal (K1b), 3 Oct 2026. Script `scripts/archive/analysis/naibbe_tests.py`, printout `data/results/2026-10-03_naibbe_tests/naibbe_tests_run.txt`, the tables and the author's ciphertext in `data/naibbe/` (source and citation in `data/naibbe/ZDROJ.md`). The prediction is written in the header of the script before the measurement.

**What was used for encrypting.** Our own implementation from the author's tables, which remembers for every word the letter, the table and the role; the author's `naibbe.py` does not return this and does not know the rule S1. With the same seed it gives word by word the same as the author's function `encrypt_naibbe` (four texts of 22 to 34 thousand words, a match every time). A deck of 52 cards, the split 17/36, as in `naibbe.py`. 50 texts written in the Latin alphabet were encrypted (one from each language group, the same selection as for the machines S1 to S3), 20,000 words from each, lines of 10 words, paragraphs of 8 lines, sheets of 300 words; plus the author's finished ciphertext of Pliny (the first 20,000 words). Letters outside the 23 letters of the tables were omitted, at most 9.7% of the text. Before the measurement the words were merged in the same way as the manuscript in `lines.voynich_paragraphs` (`t→k`, `f→p`, `cth→ckh`, `cfh→cph`, `ii→i`, `sh→ch`), because the sieve is calibrated on such a text.

### K1 and K1b: Naibbe by the project's measures

Median over 50 texts, in brackets the smallest and largest value. The manuscript by the same functions (paragraph text of form B, 23,084 words, and of form A, 11,231 words).

| measure | Naibbe, cards (S0) | author's Pliny text | Naibbe-C, S1, p = 0.5 | Naibbe-C, S1, p = 0.9 | manuscript B | manuscript A |
|---|---|---|---|---|---|---|
| facts out of 21 | 12 (9 to 13) | 12 | 12 (11 to 14) | 14 (8 to 16) | 21 | 15 |
| word linkage | 0.006 (0.001 to 0.028) | 0.002 | 0.009 (0.002 to 0.033) | 0.045 (0.018 to 0.135) | 0.005 | 0.003 |
| core linkage | 0.000 (0.000 to 0.002) | 0.000 | 0.001 (0.000 to 0.003) | 0.006 (0.002 to 0.031) | 0.003 | 0.000 |
| ending → next core | 0.029 (0.006 to 0.066) | 0.020 | 0.033 (0.015 to 0.072) | 0.054 (0.033 to 0.096) | 0.082 | 0.030 |
| four most frequent cores | 47% (42 to 50) | 49% | 47% (41 to 49) | 47% (41 to 49) | 54% | 45% |
| distinct words per 20,000 | 3,203 (1,965 to 3,650) | 3,306 | 3,223 (1,991 to 3,676) | 3,278 (1,998 to 3,753) | 3,290 | 2,578 (per 11,231) |
| of them written once | 41% (26 to 46) | 41% | 41% (24 to 45) | 41% (23 to 46) | 65% | 68% |
| distinct words without merging | 4,087 | 4,331 | 4,148 | 4,169 | 4,225 | 3,217 |
| words attested in B | 72% (63 to 75) | 74% | 71% (62 to 75) | 71% (62 to 74) | | |
| glyphs of spelling per input letter | 3.02 (2.87 to 3.20) | 3.06 | 3.04 | 3.05 | | |
| seam (last → first character) | 0.005 (0.001 to 0.016) | 0.003 | 0.005 (0.001 to 0.013) | 0.007 (0.002 to 0.019) | 0.245 | 0.137 |
| coupling of front and back piece | 0.373 (0.284 to 0.548) | 0.306 | 0.377 | 0.383 | 0.325 | 0.348 |
| the same front piece side by side, against shuffling | 0.95 (0.87 to 1.06) | 0.92 | 1.07 (0.98 to 1.26) | 1.22 (1.08 to 1.52) | 1.06 | 1.16 |
| the same front piece one under the other, against shuffling | 1.00 (0.95 to 1.05) | 0.99 | 1.12 (1.06 to 1.19) | 1.28 (1.21 to 1.36) | 1.19 | 1.13 |
| the same core within three words, against shuffling | 0.96 (0.92 to 1.03) | 0.97 | 1.03 (0.97 to 1.11) | 1.14 (1.05 to 1.26) | 1.17 | 1.16 |
| neighbour differing by at most one character, against shuffling | 0.84 (0.68 to 1.29) | 0.75 | 0.97 (0.79 to 1.53) | 1.16 (0.90 to 1.84) | 1.21 | 1.45 |

The last four rows are the ratio to the same words shuffled in blocks of 30 lines. For the manuscript they also contain the colour of the line and the place in the line, so a value above 1 for "one under the other" is not evidence of copying from the line above (the project measured that separately and found nothing, E15).

Facts on which more than half of the texts fail. S0: the share of words written once, the coupling across the word boundary (three facts about the seam), `ok` after `-n`, repetition at every other word, clusters of frequent words, the weather of endings, and for 29 texts of 50 `ch` with a beginning. S1 at p = 0.5 additionally passes the repetition at every other word. At p = 0.9 the clusters and the weather of endings pass too, but for 48 texts of 50 the word linkage fails.

What came out against the prediction. Came out: word linkage below 0.025, seam up to 0.03, 12 facts, 2,500 to 5,000 distinct words with 40 to 55% written once, about 3 glyphs per letter. Did not come out: I expected a coupling of the front and back piece below 0.1 and it is 0.373 (manuscript 0.325); I expected core linkage above 0.005 and it is 0.000; words attested in B are 72%, I expected at most two thirds. For S1 I expected that copying would overshoot the similarity of neighbours (a ratio above 1.3 already at p = 0.5) and remove distinct words; at p = 0.5 the ratio is 1.07, i.e. as in the manuscript, and distinct words were not lost.

### K2: the manuscript decomposed by the tables

A word is read as the reader of the cipher would read it: if it is whole in the tables, it is one letter; otherwise every cut into a front and back piece is tried. The unmerged transcription is read.

| | hands 2 and 3, form B (21,714 words) | hand 1 (10,481 words) |
|---|---|---|
| words with one reading | 80.1% | 71.3% |
| words with more readings | 2.4% | 4.1% |
| words without a reading | 17.4% | 24.6% |
| words that are whole in the tables | 48.2% | 32.1% |
| distinct words without a reading | 54.2% | 55.0% |

The most frequent words without a reading in B: `l`, `s`, `r`, `o`, `checkhy`, `aiiin`, `cheky`, `checthy`.

Couplings between neighbours on a line, in bits above zero; in brackets deviations from zero. The first null is words shuffled within the page, the second `null_readings.permuted` (a word may be moved only to a place with the same first character, last character and gallows, so it holds the seam).

| coupling | manuscript B, over the shuffled page | manuscript B, over the null with the seam | hand 1, over the shuffled page | hand 1, over the null with the seam |
|---|---|---|---|---|
| (a) last letter → first letter of the next word | +0.031 (+19.8) | +0.012 (+4.9) | +0.020 (+2.8) | +0.002 (+0.6) |
| (b) table → table of the next word | +0.004 (+5.8) | +0.003 (+3.6) | +0.001 (+0.4) | −0.001 (−0.5) |
| (b) last character → table of the next word | +0.018 (+30.7) | +0.003 (+2.3) | +0.002 (+1.5) | −0.004 (−1.7) |
| table → table, when the last character is known | +0.001 (+1.3) | +0.002 (+2.5) | −0.002 (−0.5) | −0.001 (−0.3) |
| last character → table, when the table is known | +0.016 (+13.5) | +0.003 (+1.7) | −0.000 (−0.1) | −0.004 (−1.0) |
| table → table in the same role | +0.006 (+6.3) | +0.005 (+3.8) | +0.012 (+4.3) | +0.006 (+1.8) |

**Check passed.** The same decomposition and the same measures on the ciphertexts from K1 and K1b (median over 50 texts, in brackets the smallest and largest value):

| | sequence of letters, over the null with the seam | table → table, over the shuffled page | table → table in the same role, over the shuffled page |
|---|---|---|---|
| Naibbe, cards (S0) | +0.588 (+0.369 to +0.900) | +0.001 (+4.5 deviations) | +0.001 |
| Naibbe-C, p = 0.5 | +0.585 | +0.043 (+149.8 deviations) | +0.175 |
| Naibbe-C, p = 0.9 | +0.582 | +0.293 (+343.4 deviations) | +1.081 |
| the author's Pliny text | +0.452 | +0.001 | +0.001 |
| S0, half of the words replaced by random words from B | +0.065 (+0.035 to +0.128; +39.0 deviations) | +0.000 | +0.000 |
| p = 0.5, half of the words replaced | +0.061 | +0.005 (+14.1 deviations) | +0.024 (+47.3 deviations) |
| p = 0.9, half of the words replaced | +0.066 | +0.035 | +0.153 |

The decomposition returns the letters and the tables without error (for words with one reading a match of 1.0000 in all 150 runs; one reading has 97.5% of the words). Neighbouring letters of the plaintext share 0.642 bits (0.398 to 0.986) and the sequence of letters read from the cipher comes out the same. The copying of tables is visible at both p, even after replacing half of the words. There is no seam in the cipher: the last character says nothing about the table of the next word (+0.000).

### What follows

- **The basic Naibbe fits where I expected it to fail, and fails elsewhere.** It does not leave a sequence of letters in the cores (core linkage 0.000) and has the coupling of the front and back piece like the manuscript (0.373 against 0.325), so two objections from the analysis above (point 1 and the row on A14) were not confirmed. It has no seam (0.005 against 0.245), has 41% of words written once against 65%, has no clusters of frequent words or weather of endings, and the spelling is three times longer than the input. It satisfies 12 facts of 21; the check with shuffled letters satisfied 14 in section (g).
- **Copying the table from neighbours (S1) does not produce the seam** (0.005 and 0.007) and does not change the share of words written once (41%). It moves the similarity of neighbours to the manuscript: at p = 0.5 the same front piece side by side comes out 1.07 (manuscript B 1.06) and the other measures do not get worse; at p = 0.9 the word linkage already fails (0.045). The rule of choice can thus be tuned to the similarity of neighbours, but not to what distinguishes the manuscript most from Naibbe.
- **With Greshko's tables the manuscript does not carry a sequence of letters.** In B, 0.012 bits remain above the null with the seam, in hand 1 nothing (0.002); the cipher gives 0.37 to 0.90 and even with half of the words broken at least 0.035. The remainder in B is a fiftieth of what the cipher gives and a third of the weakest broken control. Where that remainder comes from is not measured; inference: the known trace ending → next core (0.082 bits in B), which the null with the seam does not hold entirely.
- **The table of a word in B follows the last character of the previous word, not its table:** the last character gives +0.016 bits even when the table of the previous word is known, the table given a known last character +0.001. Copying with p = 0.5 would give +0.043 (broken +0.005 and in the same role +0.024); the manuscript has in the same role +0.006. Copying at the strength p = 0.5 and more is thus not in the manuscript with these tables; the weaker copying I did not measure (p = 0.25 is missing in the experiment).
- **Limits.** K2 says something only about Greshko's tables and the cut "whole word, or front and back piece"; it does not touch a cipher of the same type with different tables. The broken control replaces words randomly, not the way badly estimated tables would differ from a real cipher. The rules S2 and S3 (choice by the shape of the word) are not calculated.

## Hypothesis 2: a sparse cipher with a fixed offset

Source: `docs/archiv/hypotezy_agenti/kralyk_pevny_odstup.md`.

### What it proposes

The text is a verbose cipher with a sparse signal. The unit in which the reader locks on is the paragraph. A signal word encodes one whole word of the plaintext. After it come 5 to 10 words of filler and then the next signal word. The number of filler words is a fixed function of the signal word: the reader reads the word, skips as many as the word says, and reads the next. The filler follows the same word-formation rules as the signal and the scribe improvises it, mainly by copying and varying words nearby, including the signal word. The experiment does not cover forms where the count depends on the state of the aid or where the signal is carried only by a part of the word; for the latter it has an extension.

The prediction: a signal word `A` always has the next signal word `d*(A)` places further, so a repeated pair of words of the plaintext shows up as a repeated pair `(A, B)` in exactly this one offset, as a spike, not a bump; the offsets of different words are spread between 6 and 11. The test: for every word written at least thirty times and every offset 1 to 25 within a paragraph, the statistic G against the words in the control offsets 12 to 25, a spike score, nulls by shuffling within the paragraph and within the line, a control by line length, a mandatory positive control with a planted cipher, and when spikes are found, a chain test. Kralyk himself writes that it is not clear whether the sum is visible at real parameters and that a negative result will not exclude forms with a state or with a codebook.

The numbers in the proposal are kralyk's estimates, not ours: about 38 thousand words and 8 thousand distinct ones, about 5 thousand words of plaintext, the most frequent word pair 15 to 25 times in an analytic language and 5 to 10 times in Latin.

Where I am not sure from reading: the proposal does not say how a signal word arises from a word of the text (in the positive control it is an assignment type to type by frequency, i.e. a codebook), nor with what a paragraph ends (whether after the last signal word there stands all of its filler).

### What would have to be visible in the text

- A spike at one offset for frequent signal words and a chain that merges from different starts onto one track.
- The first word of a paragraph is a signal word and the five words after it are always filler.
- The subsequence of signal words has the properties of a text written word by word: linkage, repeated pairs, topic.
- Six to ten words of eleven are improvisations by copying, so most of the properties of the text are properties of the filler.

### Property from `SIFRA.md` → fits, does not fit, not measured

| property | status | why, reference |
|---|---|---|
| the unit is the word, the vocabulary as a vocabulary of words (C1, C2) | not measured | point 3 |
| word structure, bound parts, stops (A13, A14) | not measured | the hypothesis says nothing about word structure; signal words and filler "follow the same rules" |
| unequal frequencies of cores (G11) | not measured | point 2 |
| the free forms carry nothing (B2, B8) | not measured | it depends on whether the codebook distinguishes `k` and `t` |
| seam, reach of the gallows, break at the end of the line (D1, D18, E1) | not measured (does not follow from the mechanism) | point 5 |
| memory is one link (F16, F17) | not measured (inference: does not fit with filler that copies) | the filler copies "words nearby", i.e. also every few words |
| the line sets nothing, the margins of the line have their own forms (E3, E4) | not measured | the unit is the paragraph, the line is not in the hypothesis; the marginal forms would have to be outside the code |
| there is no key, no period (F20, H17, periods of wheels) | fits | the skip is different every time, a period does not arise; nothing is renamed |
| the previous word does not hint at the next (F1) | fits | the order of speech is 6 to 11 places further; the copying generator has a word gain of 0.000 (F3) |
| no repeated runs of words (F18) | fits | signal words do not neighbour each other |
| rearrangement and coupling at a distance: nothing within 12 and within 300 words (F16, E7) | not measured | our measures average over all the words at one offset and a spike at one word would be diluted by them; see below |
| a rare word does not return (P43, P39, P14) | not measured (inference: does not fit with filler that copies literally) | point 4 |
| frequent words cluster, sheet preference (H3, H17) | fits in kind, does not follow from the mechanism | point 6 |
| labels (D9, P19, I20) | not measured | point 8 |
| length of the spelling, writing off the top of the head (P35) | condition of the assignment not met in length | point 7 |

### Eight points

**1. Word linkage and core linkage (F1, F2).** Neighbouring words are a signal word and filler or filler and filler, the order of speech between them is not there. This is the only one of our machines without rearrangement where a zero linkage follows from the construction and yet the reader is able to read. For the cores it depends on the filler: copying with variation keeps the core and changes the edges, so it gives an echo of the core, which the manuscript has (within three or four words, F6); how much, is not calculated. Status: word linkage fits, cores not measured.

**2. Unequal frequencies of cores.** Five sixths to ten elevenths of the text is filler, so the frequencies of the cores are determined by what the scribe copies and how he varies it, not by the plaintext. Nothing follows from the mechanism; it is the same situation as with the cipher with an indicator, which had unequal cores "for free, because the scribe chooses them" (`mechanismus.md`, section g). Status: not measured.

**3. Vocabulary size and 65% of words written once.** According to kralyk there are about 5 thousand signal words, and those have the vocabulary of a five-thousand-word text. The rest of the vocabulary has to be produced by the filler. According to Rozanova and Temerev the copying generator has 59 to 60% of words written once against 70% of the manuscript, i.e. closer than Naibbe, but under it (I take the number from `docs/reserse/word_order_literature.md`; which of the two numbers belongs to which generator I read there from the order and from `docs/reserse/anchors.md`). Status: not measured. Inference: a codebook that gives every word of the text its own word of the manuscript is an aid of thousands of items, and that is not written off the top of the head; otherwise the signal word would have to arise by a rule from the word of the text, and that is a spelling word by word, which the project tried in a number of forms (machines W1 to W8, S1).

**4. A rare word does not return in the neighbourhood, a page has no topic (P43, P39, P14).** Signal words are words of the text and those have a topic, but there are eight to fifteen of them per 90 words and that is little for our measures; the power of those measures at such dilution is not measured. Worse is the filler: when it copies words nearby including the signal word, it returns a rare word into the neighbourhood, and the manuscript does not do that (own repeated word per 90 words 0.01 to 0.07; the scribe's guide that reuses new words 0.31 to 0.37). The copying would thus have to always vary a rare word and the variants would not be allowed to meet. Places that return with a variation the manuscript has 1.6 times more than a shuffled text, real texts typically twenty times (F21). Status: not measured; filler that copies literally would fail on P43.

**5. Seam, reach of the gallows, end of the line (D1, D18, E1).** Nothing follows from the mechanism. The filler is improvisation, so the seam can be a habit of the scribe as in the procedure without readable content, but the copying generator does not give it by itself (0.03 to 0.05 against 0.20 to 0.24, D13). A signal word has a form given by the code, and yet in the manuscript the beginning follows the previous word for all words including those written once (D7) and the same word has `qo-` after `-y` in 52%, otherwise in 17% (D6). The beginning of the word would thus have to stand outside the code and the reader would have to be able to strip it off; the same holds for the extra letter at the start of a line and the form at its end. Status: not measured, the hypothesis on the seam is silent.

**6. Sheet preference is a preference, not a key (H17).** Nothing is renamed, that fits. That the preference for endings and words holds by sheet would be a matter of the filler, i.e. of the scribe; that is the same explanation as for the procedure without readable content and it does not follow from this hypothesis by itself. Status: fits in kind, the mechanism adds nothing to it.

**7. Length of the spelling and writing off the top of the head.** The manuscript would carry about 5 thousand words of text (kralyk's estimate), i.e. a few pages. Per input letter there are about six characters (my rough count from 38 thousand words of 4.4 characters and 5 thousand words of text); the project's condition is about two. The filler is written fluently off the top of the head and there need not be corrections in it, that fits well. The signal word wants a codebook and counting; an error in the count nobody will see, but it breaks the rest of the paragraph for the reader, so the scribe would have to count reliably, and five scribes the same. Status: length does not meet the condition; fluency fits for the filler, for signal words it is inference.

**8. Labels.** A label of one word has no chain, so it would be a signal word, i.e. a word of the text by the codebook. Then the same words by different kinds of things (55 of 85, P19; `otaly` by a figure, water and a piece of a plant) would be the same words of the text, and the label of a root should stand by a plant with such a root, which it does not (P16). The form `ok-`/`ot-` of 92% of labels does not follow from a codebook. Status: not measured; the hypothesis is silent on labels and what we know sits badly with "a label is a word of the text".

### What of the proposed experiment the project has already measured by another route

- **Coupling of words at a distance of 1 to 12** (F16, `scripts/archive/analysis/word_distance.py`): at distance 2 already 0.001 to 0.004, further nothing. **Within 300 words** (`scripts/archive/analysis/agent_tests.py`): no spike, at most 0.004; Latin dealt into 17 columns has a spike. Both measures, however, sum over all words at one offset. Kralyk's spike is at a different offset for every word and signal words are a tenth to a sixth, so it would be diluted in those measures; that they would see it is not verified. In this kralyk is right: we did not have a test conditioned on the first word.
- **Most words are nulls, the content in the marked words** (16 features and seven marks; weak), **the stream of rare words** (F13: gain 0.000) and **1,256 readings with nulls recognisable by eye** (`scripts/archive/analysis/null_readings.py`): no selection by the shape of the word concentrates a signal. That concerns signal words recognisable by shape; for kralyk they are recognised by the place in the chain, so these results do not touch his hypothesis.
- **Copying with variation** as the source of filler: the generator of Timm and Schinner is excluded in its form (repetition at every other word 49 times, aligned repetitions 4 to 6 times, seam 0.03 to 0.05; F6, F8, D13), copying within a sheet is not visible and parallel places are an order of magnitude fewer than in texts (F21), copying from the line above not confirmed. Filler "mainly by copying" thus has more measurements against it than the signal.
- **The check by line length** (section 6.2 of the proposal) rests on similar words accumulating under each other; our measurement did not find that (E15).
- **Words tied to a paragraph** (P14, P43): the manuscript 1.08 to 1.15 times above the deal, texts median 1.5.
- **The fixed-offset test itself is being calculated right now** (`scripts/archive/analysis/fixed_offset.py`, printout `data/results/2026-10-03_fixed_offset/fixed_offset_run.txt`; see `CHANGELOG.md`, "Currently in progress"). In the printout as it stood when this analysis was being written, the sum of scores does not find the planted cipher (deviation of the sum from the null of shuffled lines for the planted text −2.3 to +2.2, for the manuscript −0.9 to +2.9), so it says nothing about the manuscript so far. The conclusion belongs in the write-up of that experiment, not here.

### What is not measured and would have to be calculated

- Kralyk's test in a form that has power: merging words by a feature that would determine the skip (section 9 of the proposal), and a variant with filler that copies.
- How much of the prediction would already be seen by the ready-made measures (F16, distance up to 300) if they were run on a planted cipher.
- The chain test (section 8 of the proposal).
- Stratification by line length.
- What the filler does to the locality of words (P43) and to the seam.

## What would decide

Tests that the project does not have and that can be calculated from the transcription, from the comparison texts in `data/period` and from the public Naibbe tables. I do not propose again what kralyk proposed, nor the fixed-offset test, which is already running.

### Hypothesis 1

**K1. The finished Naibbe ciphertext by our measures.** Run the author's ciphertext of Pliny and our own run of `naibbe.py` over the texts from `data/period` through the sieve and the measures on which the machines failed: core linkage (F2), stream of endings (G9), nine pairs of word parts (F17), coupling of front and back piece (A14), four most frequent cores, distinct words per 20,000 and the share written once (C2), clusters of frequent words (H3), locality of words (P43), seam (D1). That is the original cipher without copying, i.e. the base from which Naibbe-C differs only by the choice of table. What each answer means: if the base already leaves a sequence of letters in the cores and endings, has no coupling of pieces or has a small vocabulary, no rule of copying will repair it, because it does not touch the component with the letter or the composition of pieces; the hypothesis would then need different tables (kralyk's S4 or more). If the base fits in these measures and fails only on the seam, clusters and sheet preference, the rule of choice is the right place to look and part A of kralyk's experiment makes sense to build.

**K2. The manuscript decomposed by the Naibbe tables into a table and a letter.** Rewrite the words of the manuscript that are in the tables as a whole word (137 distinct forms) as a pair (table, letter) and measure three things against a shuffled line: whether the table of a word follows the table of the neighbour (that is what S1 to S3 expect), whether it follows the last character of the word before it (that is the seam), and whether the sequence of letters of neighbouring pairs has a coupling like the sequence of letters of a text. It is a cheap special case of kralyk's part B with a decomposition given in advance. What each answer means: the table follows the last character and not the table of the neighbour → the free choice in the manuscript follows the seam, not similarity, the rules S1 to S3 are wrong and only the form "homophone by the seam" stays alive; a sequence of letters without coupling (as F2 suggests) → in this component of the word there is no letter, at least not with this decomposition; a sequence of letters with a coupling above 0.2 bits would be the first finding in favour of a dense cipher in the whole project.

**K3. Copying from the line above by word parts.** Measure the nine pairs of word parts (beginning, core, ending), as F17 measures them horizontally, vertically: the word above, above left, above right, against lines shuffled within the page. So far only whole words (E15), the similarity of words and the first characters of lines have been measured vertically. What each answer means: all in noise → half of the neighbourhood in kralyk's proposal falls away and the parameter `m` has nothing to tune; a coupling in the beginning or in `k`/`t` and not in the core and ending → the first measurement that says the free component is copied and the carrying one is not, i.e. exactly the split on which the hypothesis stands.

### Hypothesis 2

**K4. The first word of a paragraph and the five words after it.** The paragraph is the unit and the smallest skip is five, so the first word of a paragraph is a signal word and the words in the second to sixth places are filler in every paragraph, without knowing the function of the skip (for hands 1 to 3 that is 690 paragraphs according to the printout of the fixed-offset test). Measure whether those five words resemble the first word (core, ending, edit distance without the beginning) more than the first words of other paragraphs of the same page, and whether their vocabulary differs from the words in the later places of the paragraph. What each answer means: a similarity above zero → the filler really copies the signal word, the first direct trace of the construction that the hypothesis claims; nothing → either the filler does not copy the signal word, and then only a bare chain is left for the hypothesis, or the first word of the paragraph is not a signal word. Beware of the ornamental `p`/`t` and `p`/`f` of the first line (E5, A12); hence without the beginning of the word.

**K5. A chain from the start of the paragraph for a skip given by a feature of the word.** A scribe would hardly remember a skip for every word separately; more likely it is determined by a feature (ending, first character of the core, number of `e`, length). For every feature with at most six classes go through all assignments of classes to skips 5 to 10, from every paragraph pull out the chain from the first word and on the subsequence measure the word linkage and repeated pairs against equally dense random subsequences of the same paragraph. Plant the same into a shuffled hand. Unlike the spike at individual words, here it is summed over the whole text, so the power does not depend on how many times a given pair returns. What each answer means: the planted chain is found and no assignment stands out in the manuscript → the form "skip by one feature, chain from the start of the paragraph" fails reliably; the planted one is not found → it says nothing and the sparse cipher stays where it is, among the things the tests do not see; one assignment stands out for all three hands → there is something to read.

**K6. The power of the ready-made measures against a planted sparse cipher.** Run a text built by the hypothesis (kralyk's positive control, filler by draw and by copying) through the measures the project has: coupling at distance 1 to 12 and within 300 words, locality of words (P43), repetition at every other word (F6), parallel places (F21). What each answer means: if the ready-made measures see the planted cipher and the manuscript has zero in them, the hypothesis is dealt with without a new test; if they do not see it (I expect that for the distance, not for the locality and the repetition), we know exactly which of our nulls say nothing about it, and K4 and K5 remain.
