# 2026-12-09 syllable_reader

```toml
name = "syllable_reader"
date = 2026-12-09
what = "A reader of the hypothesis \"a word of the manuscript (the glued `l`-words cut) is ONE SYLLABLE of the plain text, chosen from a fixed list of output forms\". Form K, catalogue: a free many-to-one map word -> syllable. Form S, structured: stem N4 of the word -> onset of the syllable (the empty onset among them), edit of the word -> rhyme. A new component, box.battery.syllable_key (cut into syllables, model over syllables, both keys, search)"
question = "Can a continuous stretch of one hand be read as a language when every word carries one syllable? And before that: does a syllable solver read a syllable cipher at all (fact I386 said the battery never sees one)?"
measure = "on the held-out pages (the 2nd, 4th, ... page of a hand), read by the key searched on the other pages: C (bits of Latin per letter after the battery's solver), E3 and E5 (share of the letters in Latin forms of 3 and more / 5 and more letters), G (bigram of syllables minus their unigram, bits per read word: what stands on the order of the syllables across their borders); beside them the share of words the key does not read and, for a plant, the share of the read words given back as written"
null = "the same code, 20 draws each, every draw with its own search (8 starts) and its own run of the solver: `line` (the inner words of a line in a new order), `seam` (the words of a page dealt among the places of the words with the same first and last unit), `band` (the words dealt among the places of the words whose kind is as common); for the texts of I386 `units` (the units of a line in a new order)"
control = "a gate before the manuscript, two seeds: (a) the syllable texts of I386 made again sign for sign, read at 40 000 places in 4 of 4 cells (0.78 to 0.92 of the units back); (b) Latin written by the view's own rule on the shape of the whole hand 2 and hand 3 with their own words: the small catalogue (128 or 256 commonest words) read in 20 of 20 cells (0.85 to 0.98 of the read words back); the full catalogue, form S, Italian, 12 pages of hand 3 and the stretch with f66r not; (c) cross check, 16 cells: the readers of one and of two letters per word do not read a syllable plant and the syllable reader does not read theirs"
script = "workbench/b0/2026-12-09_slabiky/syll_run.py (shared syll_common.py and syll_text.py; the texts of I386 syll_i386.py; parts for the pool syll_pool.py; lines syll_show.py; counts syll_capacity.py); component scripts/box/battery/syllable_key.py"
commit = "see git log"
verdict = "no (form K with a small catalogue, the whole hand 2 and hand 3, Latin, cleaned and raw text, two seeds): none of 10 registered views reads. 84 views undecided (plant not read), among them the full catalogue, all of form S, Italian, the model of letters and the stretch with f66r. Fact I386 is a limit of its solver, not of the battery: a syllable solver reads its texts"
result = "manuscript: 0 of 20 cells stand above every draw of every null in all four measures; G is -0.36 to -0.72 in every cell (floor +0.125 fixed from plants and nulls before the manuscript; plants +0.57 to +0.92), C -3.51 to -3.85 (plants -3.19 to -3.25), E5 0.02 to 0.07 (plants 0.17 to 0.35). G of the manuscript stands above all 20 draws of `line` in 19 of 20 cells and of `seam` in 6: what the reader finds in the order of the manuscript is the seam. Independent of any key: the same word stands next to itself in 0.8 to 1.8 % of the neighbours of a line, a catalogue can give at most what the language has of the same neighbouring syllable, 0.4 to 0.6 %"
facts = ["I446", "I447", "I448"]
files = ["registration.json", "capacity_run.txt", "profiles_run.txt", "plant.jsonl", "plant_summary_run.txt", "structured.jsonl", "structured_summary_run.txt", "structured_gate.jsonl", "structured_gate_summary_run.txt", "gate.jsonl", "gate_summary_run.txt", "i386.jsonl", "i386_summary_run.txt", "i386_gate.jsonl", "i386_gate_summary_run.txt", "cross.jsonl", "cross_summary_run.txt", "manuscript.jsonl", "verdict_run.txt", "show_hand2_k128_run.txt", "show_hand3_k128_run.txt", "show_hand2_k128_share099_run.txt", "show_hand3_k128_share099_run.txt", "show_hand2_k128_words_run.txt", "show_hand3_k128_words_run.txt", "show_hand2_k128_raw_run.txt", "show_hand3_k128_raw_run.txt", "show_hand2_k256_run.txt", "show_hand3_k256_run.txt", "show_f66r_f57r_key_of_hand2_run.txt", "show_f66r_f57r_key_of_hand3_run.txt"]
data_in_git = true
filled = "builder (branch slabiky_1209), 12 Dec 2026"
```

**Where the task comes from.** The hypothesis and the recommendation to test it are an outside reader's (9 Dec 2026); they are not a thesis of RemoteFox. His is only one image of 25 Nov 2026 (chat of the agent of the wheel; translated, the original is Czech): "maybe you have some specific output words, so from qokar you copy qo or qok several times now and then, because you do not jump at random along ring 1. idk." He gave it as something he can imagine, not as how it is. Nothing else here is his.

**Result:** no. Read as one syllable per word by a catalogue of the 128 or 256 commonest words, neither hand gives a language: 0 of 10 registered views read, 0 of 20 cells pass. The same reader gives back 0.85 to 0.98 of the words it reads from Latin planted on the same pages by the same rule, and reads it as Latin. The full catalogue, the structured form and Italian are undecided: their plants were not read, so they were not run on the manuscript.

**A finding about the measure, first.** "Above every draw of `line`" is also passed by plants of which the reader gives back nothing. In the probe 50 of 87 plants stand above all five draws of `line` in all four measures; 28 of those 50 give back under 0.25 of the words the key reads (0.00 to 0.21 of all held-out words) and only 11 give back 0.75 and more. A search finds something in any text that has an order and nothing in a shuffled one, so standing above shuffled texts says "the text has an order", not "the text is read". Two things were therefore added before the manuscript: a plant counts as read only when it also gives back at least 0.75 of the words the key reads, and the manuscript must have G above a floor fixed from plants and nulls alone. For the earlier readers the same thing is marginal (counted from their `plant.jsonl`): of the plants that passed their rule, back under 0.75 had 11 of 474 (units per word), 7 of 131 (two letters per word), 11 of 71 (anchor and shift); under 0.25 none.

**What I386 and I389 really say, beside how the task cited them.**

- *Cited:* "the battery above 17 letters does not see a syllable cipher; the planted `syll60` and `syll200` have E 0.40, z 0.1, not read". *Measured there:* `syll60` / `syll200` are Latin cut into syllables word by word, the 60 or 200 commonest syllables units and every other syllable spelled by its letters, and EVERY unit (a letter too) is a code of TWO signs of the row (77 and 217 kinds of unit out of 289 pairs). They were read by the battery's solver, which takes one sign as one letter, with one key and 3 draws of the null. The numbers cited are the row `syll200` of the path round_trip. So I386 measured the solver, and no syllable solver existed. Here the same texts, made again sign for sign (a test holds them to the original module), are read by a catalogue pair -> unit: at 40 000 places 0.79 / 0.87 (`syll60`, two seeds) and 0.92 / 0.78 (`syll200`) of the units back, C, E3, E5 and G above all 20 draws of `units` in 4 of 4 cells. At I386's own length (4 000 places, about 1 000 learning units) it is a limit of the text: 0.66 / 0.65 (`syll60`, two seeds) and 0.33 / 0.03 (`syll200`) back, the found key scores above the planted one. The other null of I386's kind, whole words of a line in a new order (`words`), is read as well as the text (G up to 1.03 against 1.10): the syllables inside a word keep their order. That is I386's finding about the null `words` from the other side; it is no null for a cipher that keeps the word.
- *Cited:* "a word carries 6.2 to 7.1 bits of content after the seam is taken off". *Written there:* 6.6 / 6.2 / 7.1 bits (hands 1 / 2 / 3) = entropy of the kind of word (Witten-Bell, 10 000 words) minus the entropy of the first unit of a word given the last unit of the word before. It is an estimate under the assumption "the head of the word is only state and noise"; if the head carries content the number is 9.2 to 10.1. It comes from a generator, not a reader; the words "after the seam is taken off" are not there.

**Limits:**

- **The small catalogue is a best case, not a full reading.** The key has values only for the 128 or 256 commonest words of the learning pages; every other word is skipped and breaks the chain (18 to 45 % of the held-out words of a plant, 23 to 55 % of the manuscript). Holes in the stream are filler from the point of view of the hypothesis "no filler"; the views say only: if the commonest words were syllables of Latin, this reader would see it.
- **The full catalogue cannot be learned from the text there is.** Naming it takes more bits than the order of the learning half gives (hand 2, 12 pages: 4 978 against 3 275; the whole hand 2: 9 844 against 7 057; hand 3 worse), and the kinds of word grow with the text. Its plants come back at 0.00 to 0.73 of the read words, the found key above the planted one.
- **Form S is undecided, and it has a limit of its own before any reading.** The stem N4 and the edit are not independent coordinates (a stem ending in `y` does not go with an edit without an ending, the `e`s of the edit must cover those of the stem), so not every onset goes with every rhyme: a plant of S leaves out 6 to 20 % of the syllables of the plain text, and 2 to 16 % of its words are put together anew. Its search fails about every other time (below).
- Latin only reads its plant; the Italian plants were not read (0.15 to 0.38 of the read words back). One key per hand: a catalogue that changes with the page or with a state of the wheel is not seen.
- The 12 pages f75r to f80v and f103r to f108v of the earlier readers are too short for this key: on hand 2 two views of the probe gave their plant back, on hand 3 none. The registered views are on the whole hands (46 and 31 pages).
- f66r and f57r are pages of hand 5 (f88v of hand 1) and belong to no registered stretch; the stretch "learn f57r + f88v, read f66r" has 183 learning words and no plant came back on it. Their lines are shown below by the key of a hand as an illustration only.
- The first reading of every word from `box.sources`; the cut into syllables is one simple rule (longest legal onset, no diphthongs) over 17 letters.

## How it differs from what was measured

A READER word -> syllable was never measured. Nearest:

| what | what it did | how it differs |
|---|---|---|
| I386, `2026-11-24_battery_limits` | syllable texts as codes of two signs, read sign -> letter | no syllable solver; see above |
| I387, `2026-11-24_codebook_unit`; I389, `2026-11-24_codebook_state` | GENERATORS: a word as an entry of a codebook of words or syllables, without and with a state over the space | no reading; they compare features of the generated text with the book (a syllable codebook without a state repeats whole words far too often, with a state it fits 5 of 7 features) |
| I419, `2026-12-05_homofon_reader` | class of word (stem N4 + edit, or the kind of word) -> ONE LETTER of 17, the 48 or 64 commonest classes, learn odd pages, read even | the nearest sibling. Here the output alphabet is 210 to 640 syllables instead of 17 letters. What changes: a word carries 2.15 letters instead of 1, the order gives 1.35 bits a word to search by, the held-out stream is twice as long in letters; the price is a key of 7 to 9 bits a word instead of 4, so it needs the whole hand, not 12 pages. I419's undecided cells were a limit of the text (I434); here the small catalogue on the whole hand is decided |
| I398, `2026-11-24_wordwise_units` | unit of the canon -> letter, word by word | its limits say in so many words that the syllable, two letters per unit and the nomenclator were not judged |
| I430, `2026-12-08_two_letters_per_word` | stem -> letter, edit -> letter, two letters of 17 per word | form S is its sibling: two maps, but into onsets (27 kinds, the empty one a fifth of the Latin syllables) and rhymes (477 kinds in Latin, 62 cover 0.99; an open rhyme 70 %), so a word carries 1 to 4 letters, 2.15 on average, not exactly 2 |
| I442, I443, `2026-12-08_units_per_word_and_step` | a letter per unit of the word; the word stock | I443: the hand has 1 129 kinds of word where writing by units would need about 3 400; a fixed list of output words is the other possibility, tested here |
| I121, I204, I206 (old tools) | the core of a word as a syllable; a syllable as a structured unit | features of generated text, not a reading with a gate |

## Capacity, before anything was built (`capacity_run.txt`)

| | kinds of syllable | cover 0.9 | cover 0.99 | letters a syllable | bits (unigram) | bits (bigram, held-out text) | what the order gives |
|---|---|---|---|---|---|---|---|
| Latin, cut across the words | 2 122 | 210 | 640 | 2.15 | 7.38 | 6.04 | 1.35 |
| Latin, word by word | 1 529 | 199 | 547 | 2.15 | 7.36 | 5.91 | 1.45 |
| Italian, across | 1 345 | 125 | 428 | 2.01 | 6.79 | 6.14 | 0.65 |
| Italian, word by word | 1 636 | 126 | 469 | 1.99 | 6.82 | 6.16 | 0.66 |

Onsets: 27 kinds in both languages, 10 cover 0.9; the empty onset is 20.2 % of the Latin and 26.1 % of the Italian syllables. Rhymes: 477 kinds in Latin (21 cover 0.9, 62 cover 0.99), 235 in Italian (13, 40).

| stretch | text | pages | words | kinds | bits a word | stems | edits | held-out words whose kind the learning pages have (at least 3 times) |
|---|---|---|---|---|---|---|---|---|
| hand 2, f75r to f80v | raw | 12 | 4 481 | 1 129 | 8.40 | 762 | 55 | 0.79 (0.67) |
| | `l` cut, first lines out | 12 | 4 367 | 759 | 7.51 | 498 | 54 | 0.87 (0.76) |
| hand 3, f103r to f108v | raw | 12 | 5 589 | 1 925 | 9.47 | 1 346 | 70 | 0.71 (0.56) |
| | cleaned | 12 | 4 179 | 1 165 | 8.56 | 780 | 69 | 0.78 (0.63) |
| f57r + f88v > f66r | cleaned | 3 | 448 | 278 | 7.66 | 205 | 42 | 0.40 (0.08) |
| hand 2, whole | raw | 46 | 10 843 | 2 447 | 9.13 | 1 652 | 65 | 0.81 (0.70) |
| | cleaned | 46 | 10 162 | 1 621 | 8.24 | 1 048 | 64 | 0.87 (0.78) |
| hand 3, whole | raw | 31 | 11 760 | 3 330 | 9.88 | 2 260 | 74 | 0.73 (0.59) |
| | cleaned | 31 | 9 343 | 2 017 | 8.89 | 1 313 | 74 | 0.79 (0.68) |

One word of the manuscript is one syllable of a plant; that is the hypothesis.

**The bits of the word against the bits of the syllable.** The cleaned 12 pages of hand 2 have 7.51 bits a word; a sample of Latin syllables as long has 7.06 (Italian 6.49), not 7.38 (that is the cross-entropy of the model on a held-out text). Hand 3 has 8.56, the whole hands 8.24 and 8.89. So the two numbers are near only on hand 2 and there half a bit apart. What the cut does: hand 2 raw 8.40, with the `l`-words cut 7.70 (523 cuts), without the first lines 8.22, both 7.51; hand 3 9.47, 9.00 (433 cuts), 9.02, 8.56. As many words cut at a RANDOM inner place leave the entropy where it was (8.45, range 8.42 to 8.47 over 20 draws; hand 3 9.44), so the drop is the `l` rule finding real joins, not any cut. The cut looks at one word at a time; a text with its words in another order gives the same numbers.

## The gate (step 1, no manuscript)

**The search.** Score of a key = log2 P(syllables) by a bigram of syllables along the pages + a channel of homophones; annealed Gibbs sampling, a symbol at a time. One start finds a planted catalogue about two times in five (3 of 6 and 2 of 6 on plants of the whole hand 2, 2 of 5 on `syll200`); a failed start is seen on the score (about half a bit a word lower). The probe ran with 2 starts, the gate and the manuscript with 8, text and nulls alike. A structured key cannot be found map by map: the order of the rhymes alone carries 0.08 bit a syllable and of the onsets alone 0.10, the two together 0.81; with the true rhymes held the stems come back (0.85 of the words). Its search goes through a catalogue of the 128 commonest pairs (stem, edit) whose syllables vote for the onset of a stem and the rhyme of an edit.

**Three forms of the score** (the second and third were asked for by the outside reader):

| score | what happens |
|---|---|
| the letter n-gram of the language on the spelled stream, as it is | a short syllable is cheaper than a long one (fewer letters, fewer bits), the key falls to the shortest syllables; not run. The outside reader's own probe outside the repository reports the opposite fall with a mean per letter (common classes mapped to `est`, `in`, `um`, C better than real Latin and the same on shuffled lines); not reproduced here |
| the letter trigram across the border of two syllables, normalised over the syllables (`model letters`; no learned transition of syllables) | does not fall, and does not read: 0 of 28 plants given back (0.00 to 0.24 of the read words), the found key scores 0.16 to 1.33 bits a word ABOVE the planted one: this model does not hold the key |
| a learned bigram of syllables (`model pairs`; trained on 3 000 000 letters of other texts) | reads: all 20 cells of the gate |

The battery's C on the spelled stream has the weakness the outside reader pointed at (two thirds of the letter trigrams lie inside a syllable and stay when words are shuffled), which is why G stands beside it and the verdict does not stand on C.

**(a) The texts of I386** (`i386_gate_summary_run.txt`, `i386_summary_run.txt`): above. Text C -3.24 to -3.38, E3 0.66 to 0.80, E5 0.28 to 0.52, G +0.53 to +1.09; the 80 draws of `units` C at most -4.14, E3 at most 0.50, G at most -0.69.

**(b) Plants on the shape of the manuscript** (`plant_summary_run.txt`: 92 cells of the probe, 87 returned; `gate_summary_run.txt`). Latin and Italian written by the view's rule with the words of the stretch, one word a syllable, homophones by the counts of the words, no filler, no slips. A plant carries 2.16 to 2.18 letters a word (Italian 1.93 to 1.98).

| view | stretch | plant given back (of the words the key reads) | says |
|---|---|---|---|
| K, 128 words, syllables that cover 0.9 | whole hand 2, whole hand 3 | 0.95 to 0.98 | read, both seeds, every null |
| K, 128 words, cover 0.99 | whole hands | 0.93 to 0.96 | read |
| K, 256 words, cover 0.9 | whole hands | 0.87 to 0.92 | read |
| K, 128 words, syllables cut word by word | whole hands | 0.85 to 0.96 | read |
| K, 128 words, cover 0.9, raw text | whole hands | 0.86 to 0.97 | read |
| K, every word | all | 0.00 to 0.73 | undecided: the text does not hold the key |
| K, model of letters | all | 0.00 to 0.24 | undecided: the model does not hold the key |
| K, Italian | all | 0.15 to 0.38 | undecided |
| K, 12 pages of hand 2 | 128 / 256 words, cover 0.99 | 0.91, 0.85 (probe, 2 starts) | not taken to the gate (hand 3 gives nothing at 12 pages) |
| K, 12 pages of hand 3 | all | 0.06 to 0.27 | undecided |
| S, cover 0.99 | whole hand 2 / hand 3, two seeds | 0.82, 0.86 / 0.06, 0.23 | undecided: not in both hands (search) |
| S, cover 0.9 | whole hand 2 / hand 3 | 0.36, 0.81 / 0.82, 0.19 | undecided (search) |
| K and S | f57r + f88v > f66r | 0.00 to 0.24 | undecided: 183 learning words |

The 20 cells of the gate: plant C -3.19 to -3.25, E3 0.52 to 0.68, E5 0.17 to 0.35, G +0.57 to +0.92, 0.49 to 0.75 of all held-out words back; their 1 200 draws of the nulls C at most -3.47, E3 at most 0.52, E5 at most 0.09, G at most -0.26.

**(c) Cross check** (`cross_summary_run.txt`, 16 cells of 20 draws of `line`): a plant of two letters per word (I430, family A) and of one letter by the anchor of the stem (I422) is not read by the syllable views (G -0.28 to -0.74, E5 0.03 to 0.09); a syllable plant of K and of S is not read by the reader of two letters (C -3.67 to -3.86 against draws up to the same) nor by the anchor reader (C -4.78 to -4.94). No cell passes.

## The registration and the manuscript (step 2)

`registration.json` (sha256 `bab8c29005311fe48dcc2fde7686537294c35239a1140cd44e288775f5c17f27`, 12 Dec 2026 17:34, before the manuscript was read): 10 views (5 on each whole hand), 84 undecided; the prints of the files and of the reading layer.

- **Rule.** A view reads a hand when, under both seeds, C, E3, E5 and G of the held-out pages stand above every one of the 20 draws of every null (`line`, `seam`, `band`) and G is above the floor.
- **G.** (log2 P by the bigram of syllables - log2 P by their unigram) of the syllables read on the held-out pages, summed over the runs of neighbouring read words (a word the key does not read and the end of a page break a run), divided by the number of read held-out words; the model is the learned one of the view; the key is the one of the eight starts with the highest score on the learning pages, no mean over starts.
- **Floor of G: +0.125**, the highest of zero, G of any draw of any null of the gate (-0.26) and G of any plant of which under 0.25 of the read words came back (+0.125). The plants that are read have +0.57 and more (form K). The "lowest read plant 0.3249" of `verdict_run.txt` is a plant of form S (whole hand 2, cover 0.9, seed 2: 0.81 of the read words back, `structured_gate.jsonl`, no nulls drawn): the registration counts 24 plants with at least 0.75 back, the 20 of the gate and four of form S (G +0.32 to +0.46), whose views are undecided. The floor does not depend on it. The manuscript had no part in it.

**The manuscript** (`verdict_run.txt`; C E3 E5 G, then the plant of the same view and seed):

| view | hand | seed 1 | seed 2 | plant |
|---|---|---|---|---|
| 128 words, cover 0.9 | 2 | -3.59 0.44 0.04 -0.36 | -3.85 0.38 0.03 -0.39 | -3.20 0.62 0.30 +0.87 |
| | 3 | -3.60 0.38 0.04 -0.43 | -3.70 0.38 0.02 -0.42 | -3.21 0.59 0.24 +0.79 |
| 128 words, cover 0.99 | 2 | -3.73 0.43 0.04 -0.36 | -3.66 0.40 0.05 -0.37 | -3.20 0.62 0.26 +0.80 |
| | 3 | -3.59 0.40 0.04 -0.40 | -3.60 0.40 0.05 -0.37 | -3.22 0.58 0.23 +0.81 |
| 256 words, cover 0.9 | 2 | -3.69 0.48 0.06 -0.57 | -3.68 0.44 0.05 -0.55 | -3.19 0.68 0.35 +0.88 |
| | 3 | -3.59 0.43 0.05 -0.63 | -3.61 0.46 0.07 -0.72 | -3.21 0.60 0.25 +0.74 |
| 128 words, cut word by word | 2 | -3.64 0.47 0.04 -0.44 | -3.63 0.47 0.06 -0.40 | -3.19 0.64 0.29 +0.86 |
| | 3 | -3.54 0.42 0.04 -0.42 | -3.56 0.43 0.06 -0.39 | -3.21 0.63 0.26 +0.83 |
| 128 words, cover 0.9, raw text | 2 | -3.51 0.42 0.05 -0.45 | -3.56 0.41 0.06 -0.41 | -3.24 0.56 0.20 +0.77 |
| | 3 | -3.68 0.29 0.03 -0.37 | -3.54 0.37 0.04 -0.38 | -3.24 0.55 0.20 +0.57 |

No cell passes. G is below zero in all 20 cells, inside the range of its own nulls (-0.33 to -0.86), where a read plant has +0.57 to +0.92.

Cells (of 20) in which the manuscript stands above all 20 draws of a null:

| null | C | E3 | E5 | G |
|---|---|---|---|---|
| `line` | 3 | 5 | 4 | 19 |
| `band` | 4 | 6 | 4 | 19 |
| `seam` | 1 | 2 | 2 | 6 |
| every null | 1 | 0 | 2 | 6 |

The 1 200 draws of the nulls of the manuscript: C -3.48 to -3.89, E3 0.27 to 0.49, E5 0.01 to 0.09, G -0.33 to -0.86; the manuscript C -3.51 to -3.85, E3 0.29 to 0.48, E5 0.02 to 0.07, G -0.36 to -0.72. In the letters (C, E) the manuscript is one of its own shuffles; in the order of the syllables (G) it stands above the shuffles that break the seam and not above the one that keeps it.

## Lines as they are read

For every view three stretches of about 40 words from held-out pages of each hand (the first, a middle and the last held-out page), the manuscript, one draw of `seam` and the plant of the same view, a syllable per word, `·` a word outside the catalogue: `show_hand2_*_run.txt`, `show_hand3_*_run.txt`. From `show_hand2_k128_run.txt` (128 words, cover 0.9):

```
== manuscript
f76v.3  dchedy qokeedy oteedy chedaiin chey qokeedy olkedy ror oteedy okal
        · i ta · li i ru · ta pi
        ?ita?liiru?tapi
f86v3.3  taiin ytaiin ytaiin ytaiin or ar ytas am
         · con con con tu me · tes
         ?conconcontume?tes
f86v3.6  daiinls aiin chcthy ykaiin ykaiin chdar ar aiin
         · ra le mes mes · me ra
         ?ralemesmes?mera

== plant
f76v.5  dchedy okedy dar aiin chey shdy chey aiin l chedy ol
        · fi de li ta tem ta li a cu e
        ?fidelitatemtaliacue
        written: rin fi de li ta tem ta li a cu e
f86v3.2  chey aiin chedy qotar shol shy okaiin sheo
         ta li cu an do sin su ·
         talicuandosinsu?
         written: ta li cu an do sunt su bil
```

The plant reads `fidelitatem talia que`, `tali quando sunt`; the manuscript reads `con con con tu me`, `ra le mes mes`. A reader who looks at the lines sees the same thing the numbers say.

**f66r.50 to 56 and f57r.3 to 6** (`show_f66r_f57r_key_of_hand2_run.txt`, `show_f66r_f57r_key_of_hand3_run.txt`) are read by the key found on the whole hand 2 (or 3). This is an illustration, not a verdict: the pages are of hand 5, and "the same catalogue in another hand" is an assumption of its own. The 128 words of hand 2 cover 49 % of the words of f66r and 31 % of f57r. `f66r.50` is the first line of its paragraph and is not in the cleaned text.

```
f57r.3   qokeeody cheooky qokeody sheey okeody cheody cheeody cheekeody
         · · · cu · · · ·
f66r.53  shdy qotedy chdy chedy qotedal chcpheor ykady dar qotey kol ar
         rum mu re ri · · · ca · · me
f66r.54  qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary
         · · · ci cum · de ·
```

In these lines the `-eody` words of f57r and f66r are not among the 128 common words of hand 2: the key of a hand has nothing to say about the very lines the wheel is thought to explain.

## Where it breaks

**The profile of the plant against the manuscript** (`profiles_run.txt`; whole hand 2, cleaned; plant of K, Latin):

| | manuscript | plant |
|---|---|---|
| kinds of word | 1 621 | 1 264 |
| bits a word | 8.24 | 8.08 |
| the seam (bits, over shuffled lines) | 0.27 | 0.03 |
| the same word next to itself (inside a line) | 1.4 % | 0.3 % |
| the same class of stem two words apart (I444) | 0.372 | 0.340 |
| stems / edits | 1 048 / 64 | 817 / 60 |

The plant has the number of kinds and the bits of the book, and none of its order. Whole hand 3 the same: seam 0.25 against 0.03, the same neighbour 1.1 % against 0.3 %, classes 0.379 against 0.346. The plant of S is further off (kinds of word that share half their mass with the book's, the seam 0.01).

1. **A catalogue without a state cannot write the manuscript even if it were read.** Under a catalogue the same word is the same syllable, so the same word can stand next to itself only as often as the language has the same syllable twice in a row: Latin 0.38 to 0.48 %, Italian 0.58 to 0.62 % of the neighbours (`capacity_run.txt`). The manuscript has 0.8 to 1.8 % inside lines, 1.6 to 4.8 times the Latin share and 1.3 to 3.2 times the Italian one, in both hands, cleaned and raw (cleaned text alone 1.1 to 1.8 %; the lowest, the raw whole hand 3, 0.78 %). No choice of the key changes it; homophones only lower the plant's number.
2. **The seam is not in the syllables.** A word of a plant is drawn among the homophones of its syllable by their counts; nothing ties its first unit to the last unit of the word before, and the plant has a tenth of the book's seam. To have the seam, the procedure would need a rule that picks the homophone (or sets the beginning of the word) from the end of the word before: a state over the space. That is what I389's generator needed too.
3. **What the reader finds in the order of the manuscript is the seam, not a language.** G of the manuscript stands above all 20 draws of `line` in 19 of 20 cells and of `band` in 19, and above all 20 draws of `seam`, which keeps every pair end / start between neighbours, in 6. Its level stays below zero everywhere.
4. **The catalogue's own gap.** A fifth to a half of the words are outside a catalogue of 128; the full catalogue is beyond the text. A reading that explains every word cannot come from this reader.

> ?? Hypothesis from the crack (the builder's, not measured): the list of output words is real (I443: 1 129 kinds where free composition needs 3 400), but an entry of the list is not chosen by the plain text alone. What is written is a pair (state left by the word before, content), and the repeated neighbours `qokeedy qokeedy` are the state standing still while the content does not ask for a move, as in his image of "copying qo or qok several times because you do not jump at random along ring 1". A reader for it would read the CHANGE between neighbouring words (which unit changed, from what to what) as the symbol, with the repeated word as "no change", and would be judged against `seam` first, since `seam` is the null this reader could not leave behind.

## Agreement of the pool, cost

One trial part run here and on the pool gave the same row to the last digit (`f57r+f88v>f66r`, K 128, seed 1). Draws of nulls are not repeatable between machines for short texts (I437); every registered cell has 4 600 to 7 100 read held-out letters and no cell is near the rule (the nearest has G 0.48 under the floor), so none was recomputed here. Four parts were lost by the pool in the gate and six in the manuscript run and were sent again. Cost: 164 core-hours (probe 12, texts of I386 9, cross check 4, gate 68, structured 4, manuscript 66).

## Decisions that are RemoteFox's

- Whether the word -> syllable reading is closed for him by this, or whether the undecided half (the full catalogue, form S, a key per page) is worth a stronger search and a longer text.
- Whether the rule "a plant is read only when the key gives back what was written" and a floor on a measure of order go into the standing rules for readers with a key.
- Whether the repeated-neighbour bound (point 1) is taken as a standing condition on any reading "one word, one symbol of a language".

**Files:** the list in the header. `plant.jsonl` and the other `.jsonl` hold every row (cell, part, measures, the Latin of the solver); `*_summary_run.txt` a line per cell.
