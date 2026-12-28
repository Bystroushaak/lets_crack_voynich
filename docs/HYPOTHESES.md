# What it is not and what it may be

The full text (procedures, all numbers, reviews) is in the [archive](docs/archiv/HYPOTEZY_2026-10-13.md). Here: one hypothesis = one line, the code is a row in `docs/FACTS.md`. Picture of the cipher: `remotefox_sifra_zjisteni.md`. Axioms: the wheel on f57v is an encryption aid, the text carries content, it is not a generator; that the words do not link to each other is the starting point. States: ⊘ outside the axiom, not worked with · ○ open · ▽ weakened (the test has little power) · ✖ excluded within the stated scope.

## How it is decided

- We strike out. Test: (1) make a text that corresponds to the hypothesis and verify that the test recognizes it; (2) run it on a shuffled text, where it must show nothing; (3) only then Voynich.
- Weights: failed reliably · failed weakly (the test would not always see the thing) · open (the test is not enough to exclude). Withdrawn claims: `docs/FACTS.md`, section N.

## What every explanation must be able to do

1. The words in a line are interchangeable except for the [seam](PROPERTIES.md#seam-between-words) (between full words 0.006, A19).
2. The beginning of a word follows the last sign of the preceding word, only within a line; the same gallows.
3. The line is a whole; the mark at the beginning is an extra sign before an ordinary word (A21), `-am` only at the end (A30), `-ol`/`-or` avoid it (A33).
4. Word = beginning + core + ending.
5. The vocabulary is rich and open; a word drawn sign by sign has a share of words occurring once almost the same (69.2 % against 65.3 %), it does not by itself demonstrate language (C14, A46).
6. The preference for forms holds across the sheet; the strongest is the [transition A→B](PROPERTIES.md#page-sheet-forms-a-and-b).
7. The [labels](PROPERTIES.md#labels-and-pictures) are rare words in the basic form `ok-`.
8. No formulas, a rare word does not return; nothing switches between sheets and lines, the frequency of forms changes, not the meaning.
9. The [five scribes](SCRIBES.md) write fluently with almost no errors.

The numbers are for the text as it is written; after the [splitting of merged words](docs/pozorovani/odlity_korpus.md) the word linkage in B rises to 0.033, partly thanks to the cut (C13).

## What it is not

Struck out against the text as it is written; after the splitting of merged words it holds, unless stated otherwise.

- **Letter substitution 1:1** ✖ (A1, A2): the signs carry 1.9 bits; the [cracker](archiv/EXPERIMENTY_do_2026-10-29.md#lamac-prisne-zameny-proti-463-textum) broke all 463 texts, Voynich none.
- **Language in its own script word for word** ✖ (F1, G1, G5, C13, C14): in 503 texts at least 0.020 bits of linkage, Voynich 0.005; after the cut between full words 0.006, pairs 1.13 to 1.15 times against at least 1.35 times (A19, C10).
- **Codebook, substitution of whole words** ✖ for hands 1 and 3 (F1, F18): quadruples of words do not return (0 to 1 per thousand, texts typically 87).
- **Wheel turned once per page** ✖ (I143; letter = item, no homophones, programs with coverage ≥ 0.4, score s3b): 27,016 programs in 9 languages, at most +0.145 below the threshold +0.15. The older "wheel without state" from the sieve over French (I122, I124, I127) read the manuscript before the canon, it is only ▽.
- **Turn from the last sign of the preceding word on the row (prevword)** ✖ (I148): no program reads, neither by rank nor by gain. **Step +1 along the row of seventeen between word beginnings** ✖ (I146). **Step k per word under a soft solver** ✖ (I147).
- **The frame is the state, the core is one letter with a fixed key** (`cap1`) ✖ in 9 languages (I149).
- **Latin-script inscription on f66r from the wheel (Rosetta)** ✖ in the canon with one local scribal error: 0 of 5,900,544 configurations without a slipped state (I164).
- **Seam from the wheel geometry alone** (ray, neighboring item) ✖ (I167): none of the 102 rules; the quadrant rules only ▽ (the check did not find the quadrant).
- **Syllable = word** ✖ (C2, I1, C10): after the cut only the order holds (pairs 1.13 to 1.15 times, syllables at least 1.57 times), the vocabulary size no longer.
- **Rearrangement, vertically, diagonally, route across a 4 × 17 grid** ✖ (A2, E8, E15, F26); shuffling of words in a line is open (F25).
- **`q` or a gallows as a hidden space** ✖ (I9, D10, D19).
- **La/ma filler, verbose substitution by signs** ✖ (A10): almost empty signs 8 %, it would have to be 40 %.
- **Letter → word from one table** ✖ (C3, H3, F25, F27): frequent words cluster 1.33 to 1.35 times (table 0.9 to 1.0); in speech order without nulls it fails; the cracker gains nothing for the table over the shuffled text.
- **Key per word, running, per line** ✖ (F20): no period 2 to 40.
- **Key or disc per line, page, sheet for endings and cores** ✖ (H17): only the count of strokes `ain`/`aiin` changes. It does not see a key over whole words and the wheel per sheet. **Wheel per word / per line** ✖ only when it drives at least half of the words / the first word of the line (`docs/pozorovani/periody_kol.md`).
- **Wheel with a hidden position** ✖ (F22); **signs of the row as letters with filler** ✖ (I35); **the message is carried by one piece of the word** ✖ for hands 2 and 3 (F24).
- **Cipher in speech order (M6)** ✖: linkage 0.07 to 0.94, manuscript 0.005 (C13). **State after every word** ✖: trace 0.2 against 0.03 to 0.08, or cores 9 to 34 % against 45 to 53 %. **Discs of seventeen (M7)** ✖: they can make 867 words, the manuscript 3,290.
- **Naibbe with Greshko's tables** ✖ for them: seam 0.005 against 0.245, words occurring once 41 % instead of 65 % (`docs/archiv/hypotezy_agenti/kralyk.md`).
- **Sparse message in filler** ✖ (B9, G9, F19, F13): code in bits, stream of endings (0.03 bits), word as a number, rare words.
- **Verse, list, table** ✖ (E6, F11, F15); **copying with variation, grids** ✖ (F6, F8, D13, F21); **invented words** ✖ (C9); **without vowels** (F1, N10); **language with suffixes** (F1, N3); **multiple spellings of a word** (F12).
- **Labels as numbers, names, names of things** ✖ (I18, I20, P15, P16, I3, I16, E9): names in 11 languages read 4 to 7 out of 380; the same words stand at different things (I28); a conversion rule between pages was not found (I29).
- **Word as an index, item number** ✖ (F19, G10, `docs/pozorovani/strom_slovnik.md`); **topic of the page or paragraph** ✖ (P39, P14, P43).
- **Nulls recognizable by one or two features** ✖ in 1,256 readings (`null_readings.py`); **script with one free second form** ✖ (35 of 35 languages at least 0.05, manuscript 0.001 to 0.002); **seam as a key** ✖ (T3).
- **Forgery for Rudolf II** ✖: parchment from the years 1404 to 1438.

## What failed only weakly

- **Exotic language** ▽ (C14, C16 to C18): the best of 503 texts passes 9 of 18; the seam of six texts is of a different kind.
- **The comparison is spoiled only by merging of words (RemoteFox)** ▽ (C12, C13, P46): of 83 glued texts none in the range of linkage.
- **Syllabic script as the source of the seam** ▽ (C17): it overshoots the seam, shortens the word to 1.8 signs.
- **Headwords in shorthand** ✖ weakly (section L): the score is also given by noise (18 of 21), in the cores the order remains (median 0.047, manuscript 0.000 to 0.003).
- **The first sign of a label is the key (RemoteFox)** ▽ (I34): an ordinary word is left in 7.9 % of labels against 33.1 % of first words of lines.
- **Acrostic** (E16); **a bit per word in free forms** (B8, B9); **numerals as words**; **word as a plant name** (I17, I19); **the text describes the picture** (H5, H6) ▽.
- **Words occurring once as typos** ✖ only for the even ones, otherwise ▽ (A20). **Rotating grid of fixed size** ▽ (G1 to G4, E23). **Row of marks as a key** ▽ (I31, I32, I36, E18, E22).

## What stays in play

- **Procedure without readable content** ⊘ and **writing with a state** ○: see below.
- **Line indicator + step** ○ (I140, I141, I159): with score s2 weak, with score s3c it runs; the first sign of the line carries the state for the rest of the line in hands 1 and 2 weakly. **Turn by the last unit of the preceding word on rings 1, 3, 4 (prevring)** ○ (I153): the check passed, the score s3c does not measure it on the manuscript. **Sparse cipher** (the program writes below 0.4 pieces) and **homophones** ○ (I143): not searched, plant with homophones just below the threshold.
- **Machine from the grammar of human operations** ○ (I152, I158, I168): the sieve of machines in the pool with all axes (cell, quadrant automaton, scribe, setting mark) runs by hands; tier 3 eliminated machines without `q` at the beginning of the word and with a different share of hapaxes, hence the axes of `q` and foreign pieces were added. The surviving measurements 2 do not read their hand (I184); measurements 3 (reader with a language, alphabet by the count of cells, output from the input unit) are running (I185 to I187).
- **Quadrant automaton of the center** ▽ (I166) and **setting mark** ▽ (I165): on five pages no or indistinguishable; they remain axes of the sieve.
- **[RemoteFox's theory of the wheel](remotefox_teorie.md)** ○: not measured as a whole; the first test that sees the procedure of 26 Oct is wave 1 (reading back on f66r, three nulls, plant). The previous "no" (layers separately I36, F27, F29, A24 and others) tried a different form, or was blind to the setting by pages (state facts across the book). Pretests: sign before the line: indistinguishable behind the seam, with a hint at the first unit of the 2nd word (+3.2 sd); labels from the line of the beginning not supported, weak (I210).
- **Shuffling of words in a line, the center of the wheel as instructions for rearrangement** ○ (F25, F28): for hand 3 the order does not differ from the shuffled one more than the test can distinguish.
- **A letter or a small unit per word, the rest chosen by the scribe** ○ (F24, F25, F27, F28): fits the preference of the sheet; against it the capacity and the fact that parts of the word do not carry order. What remains is a table with more than half nulls, changed by sheets.
- **Sparse cipher with fixed spacing (kralyk)** ○ narrowed: what remains is a skip by the whole word, a constant skip.
- **Script with three or more forms per letter** ○; **grid changed by sheets, wheel only by sheets** ○ (E24, E25): the test has no power; **fixed prescription at hand 2** ○ weak (F18, P41); **weak message in a small part of words** ○.
- **Latin script on the row of seventeen** ○ (RemoteFox, 13 and 26 Oct 2026; not measured as a whole, the first test is wave 1; step +1 along the row I146 and the inscription on f66r I164 tried a different form): a letter on the row (input, never output) → counter-sign on the second alphabet → the whole item, half (thread, ruler) or a sign of ring 1 or 3 by a rule (graph of figures); setting from the signs before the lines, different on each page; during a line at most a quarter turn. The seam after `-o` goes to three places of the row right after `o` (3.91 / 3.39 / 5.60 times, 460 pairs); `-y` → `qo` and `-s`, `-r` → `a` the row does not explain. [Theory page](remotefox_teorie.md#latin-script-on-the-row-the-encryption-procedure).

### Procedure without readable content

⊘ Outside the axiom (the text carries content, the wheel is not a generator), not worked with. Hypothesis: the text arises by a procedure (a stock of cores, endings, position rules, preference by sheets), not by writing down speech. Measured:

- The [scribe's manual](docs/gramatika/navod_pisare.md) meets 19 to 21 of 21 facts, but the score is to a large extent circular (N16); eight of nine readers recognize it.
- Locality of words (P43): own repeated word 0.31 to 0.37 against 0.01 to 0.07, linked 1.5 times against 1.08 to 1.15.
- Scale of machines: the manual 25 to 30 measures of 36, another part of the manuscript 21 to 28, the best ciphers 16 to 20. Of the measures distinguishing from nonsense the manual 69 %, no other machine more than a third ([write-up](archiv/EXPERIMENTY_do_2026-10-29.md#ktere-stroje-jsou-rukopisu-blizko-kdyz-se-pocitaji-jen-miry-ktere-ho-odlisi-od-nesmyslu)).

### Writing with a state

○ The same thing comes out differently depending on the place (55 of 85 label words at several kinds of things, I28); tables by sheets or rotating circles fit. The labels themselves do not prove a state: the manuscript is closest to a machine without a state, state per page and choice per occurrence refuted, state reset on the line they cannot refute (I161).
![f57v: concentric circles with signs and four figures in the middle](images/cisla/f57v_kruhy.jpg)

Machines (`docs/archiv/hypotezy_agenti/mechanismus.md`; 74, none produces the whole manuscript):

- **Economical ciphers** (`scripts/archive/cipher_family.py`): in speech order linkage 0.07 to 0.64 bits; a state after the word leaves a trace or levels the cores. The manuscript has uneven cores and no order at the same time.
- **Two discs of seventeen (M7)**: linkage 0.003, cores 51 %, but words occurring once 2 % against 65 %. The vocabulary would be given by a word of the text as a unit (3,425 words, 57 %); W1 to W8 fail on word length or cores (23 %).
- **Share of words occurring once** (A45): does not exclude a machine composing words from parts, against whole words it holds.
- **Self-aligning cipher**: the seam arises by itself (0.34 to 0.36 bits), the speech order remains (1.19 bits). **S1 to S8** ○: S1 does not meet the seam (0.105 against 0.24 to 0.26).

## Considerations outside measurement

- **Cost:** parchment, months of work of several people; pushes toward the book carrying something.
- **Content by the drawings:** a medical handbook, not measured; the text goes by the sheet (I30).
- **Capacity:** word ≈ word 35 thousand words; part of a word with filler a few dozen pages.
- **From memory:** a mechanism with a quill from memory, learnable by five people.
- **Who wrote it:** [five scribes](SCRIBES.md), there are almost no errors (`q` elsewhere than at the beginning 0.6 %, [certain hit](docs/pozorovani/opravy.md) 3 of 38 thousand words).

## What would decide

A foothold from outside: [a plant drawn twice](docs/reserse/pharma_herbal_matches.md) and the word at both, or [scribal corrections](docs/pozorovani/opravy.md). Steps in `TODO.md`.

## Appendix: overview of hypotheses with their state

The overview is in the sections above: ✖ in What it is not, ▽ in What failed only weakly, ○ and ▲ in What stays in play. The counts "N measures of 36" are read with the caveat A46: a text from a chain of manuscript signs has 17 to 23 by itself, the scale measures to a large extent the shape of the word ([which measures hold in which form](docs/distributed/korpusy/miry.md#which-measures-hold-in-which-form)). Full table: [archive](docs/archiv/HYPOTEZY_2026-10-13.md#priloha-prehled-hypotez-se-stavem).

## Rules for working with hypotheses

- A new measure immediately over all texts in `data/period`.
- Before "excluded", plant the signal in the data and verify that the test finds it, at realistic strength and with errors.
- A generator tuned against the facts is evaluated on features it was not tuned against.
- A summary after longer work goes to independent review before reading; so do corrections.
