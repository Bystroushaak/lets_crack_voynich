# 2026-12-08 state_across_seam

```toml
name = "state_across_seam"
date = 2026-12-08
what = "Readers \"a word is not read by a fixed table but in a state that the word before left: the ending of word i − 1 sets the wheel for word i and the seam is the imprint of that transition\". Four families: the state shifts the key (S1, S1A), the state selects the table (S2A, S2K, S2P, S2M, S2E), the letter is the transition itself (S3, S3W), a hidden state with memory (S4W, S4E, S4WE); and for each rule the question whether a text written by it has the seam of the book"
question = "Can a continuous section of one hand be read as a language when a word is read in a state given by the ending of the previous word? And does a text written by such a rule have a seam of the strength of the book?"
measure = "C (bits of Latin per letter after the battery solver) and E (share of letters in Latin forms of 3 or more letters) on held-out pages; for the plant also letters back, the score of the found key against the planted one and the profile against the manuscript: the seam in bits (I(last unit of the word before; first unit of the word) within lines minus the same after shuffling the lines) and the bench at the start of a word after `-n -r -s` against after `-y -o`"
null = "same code, 20 draws each, every draw with its own search and its own solver run: `line` (inner words of a line in a new order), `seam` (words of a page dealt among the places of words with the same first unit, last unit and passed state; for S1A, S2A, S3, S3W exchanges of sections of 1 to 4 words with the same start and passed state), `adjust` (edits dealt among words of a page with the same stem and the same state), `halves` (states shifted by one word), for S4W `r2_order`"
control = "plant = Latin written by the same rule with the words of the section to its shape, without filler and without scribe errors; strength probe, gate (all nulls, two search seeds), registration before the manuscript. Raw text: the plant read in both hands under both seeds for 10 of 30 views (S1A × 5, S2A × 3, S2K with components of the edit, S2E), back 0.92 to 1.00; the section with f66r for none. Cross check: readers without a state (I422, I430) do not read plants with a state and vice versa. Addendum on cleaned text: the plant read for all 18 views"
script = "workbench/b0/2026-12-08_stav/state_run.py (shared state_common.py; pieces for the pool state_pool.py, demo state_show.py, tests test_state_common.py)"
commit = "see git log"
verdict = "no (10 views of the raw text and 18 views of the addendum on the cleaned text, 12 pages of hand 2 and hand 3, Latin, two seeds): no view reads. No plant with a state has a seam of the strength of the book (at most three quarters, on the cleaned text in one hand 0.83) and the tie of the bench to the ending `-n -r -s` on the raw text at most a third. Undecided: S1 with an edit shift, S2P, S2M (plant not read), the whole section with f66r; S3 and S4 did not go on the manuscript"
result = "manuscript, raw text: C and E above all 20 draws of all nulls in 0 of 40 cells; C −4.41 to −4.96, E 0.31 to 0.48 (nulls C −4.29 to −4.91; plants C −3.19 to −3.51, E 0.56 to 0.80). C alone above all 20 draws: `halves` 13 of 40, `line` 5, `seam` 1, `adjust` 0 of 8. Seam: manuscript +0.297 / +0.272 bits (hand 2 / 3), plants S1, S2K, S2E, S2P, S4 up to +0.03, S1A +0.02 to +0.20, S2A `last` +0.21 / +0.18; the largest piece of the seam of the book (hand 2 0.55, hand 3 0.43) is the single pair `-y` → `q-`, which the plants do not have (a third of the count, 0.99 to 1.20× above chance; S1A `last` in hand 3 1.63× from the draw of the key). Addendum: 0 of 72 cells, C −4.03 to −4.89, E 0.32 to 0.47; C above all 20 draws `halves` 36 of 72, `line` 18, `seam` 3, `adjust` 0 of 12"
facts = ["I438", "I439", "I440"]
files = ["registration.json", "plant.jsonl", "cross.jsonl", "manuscript.jsonl", "profiles_run.txt", "seam_pairs_run.txt", "gate_run.txt", "cross_run.txt", "manuscript_run.txt", "verdict_run.txt", "show_f66r_S1A_end7_run.txt", "show_hand2_S1A_end7_run.txt", "show_hand2_S2A_last_run.txt", "registration_addition.json", "verdict_addition_run.txt", "show_hand2_clean_S2A_last_run.txt"]
data_in_git = true
filled = "builder (branch stav_1208), 8 and 9 Dec 2026"
```

**Where the assignment came from.** A hypothesis from the break of the reader of two letters per word (I430, 8 Dec 2026: the manuscript stands above the null `halves` and not above `adjust`) and independently of the outer reader; it is not RemoteFox's thesis. Two sentences of his on which the hypothesis builds, verbatim: 14 Nov 2026 19:41 (chat of the wheel agent) "the seam is obviously an imprint of state, that's been measured several times already."; and about the wheel (wording from I338) "turn the wheel after every sign you write … the sign would tell me by how much". That the state is carried by the ending of the previous word, that it shifts the key or selects a table, and all the axes below are from the builders and the reader. The cleaned text as an axis and "the bench resets the state" are a proposal of the reader from the oversight during the build, passed on by the assignment of the addendum.

**Result:** no. None of the 10 registered views of the raw text reads the manuscript (0 of 40 cells; plants of the same shape are returned by the reader from 0.92 to 1.00 letters and read as Latin). On the cleaned text (addendum: `l`-words cut, the first line of a paragraph out, the bench written out, the bench as a resetting of the state) none of the 18 views reads (0 of 72 cells). And the main test turned out against the hypothesis in the form in which it was given: **no procedure with a state produces a seam of the strength of the book**. The manuscript has +0.297 (hand 2) and +0.272 bits (hand 3); plants where the state shifts or selects the table of edits (S1, S2K, S2E, S2P) and where the state is hidden (S4) have up to +0.03, that is nothing; closest are S2A `last` (+0.214 / +0.182, that is 0.72 / 0.67 of the seam of the manuscript) and S1A (`last` +0.161 / +0.201, that is 0.54 / 0.74), at most three quarters. **The bench after `-n -r -s`** (hand 2: 0.46 against 0.08 after `-y -o`) is produced by none at the strength of the book; at most a third of the difference is had by S2A `end3` (0.23 against 0.09) and S2A `last` (0.22 against 0.08), for the others the difference is small, none, or reversed.

| | seam above shuffled lines, bits: hand 2 / hand 3 | bench after `-n -r -s` / after `-y -o`, hand 2 |
|---|---|---|
| **manuscript** | **+0.297 / +0.272** | **0.46 / 0.08** |
| plant S2A `last` (L = g(anchor of the stem, last unit of the word before)) | +0.214 / +0.182 | 0.22 / 0.08 |
| plant S1A (anchor + shift of the state), state `last` / `end7` / `mask` / `anchor` | +0.161 / +0.201; +0.090 / +0.127; +0.045 / +0.074; +0.020 / +0.023 | 0.18 / 0.05; 0.15 / 0.05; 0.02 / 0.19; 0.39 / 0.37 |
| plant S2A `end7`, `end3` | +0.043 / +0.067; +0.070 / +0.102 | 0.25 / 0.13; 0.23 / 0.09 |
| plant S3 `last` / `fine` (letter for the seam) | +0.175 / +0.170 | 0.12 / 0.08 |
| plant S3W `last` / `fine` (seam + stem) | +0.255 / +0.133 (the reader does not return the plant) | 0.05 / 0.09 |
| plants S1 (anchor + shift of the edit + shift of the state) | +0.008 to +0.025 | 0.08 to 0.11 / 0.04 to 0.06 |
| plants S2K (table of shifts of edits by state) | +0.002 to +0.026 | 0.04 to 0.12 / 0.05 to 0.11 |
| plants S2P, S2M, S2E (edit or stem read by the seam) | +0.006 to +0.031 | 0.03 to 0.13 / 0.05 to 0.11 |
| plants S4W, S4E, S4WE (hidden place on the row) | −0.004 to +0.007 | 0.03 to 0.08 / 0.04 to 0.07 |
| plants without a state (`K0` = I422, `A0` = I430) | +0.000 to +0.009 | 0.04 to 0.06 / 0.03 to 0.05 |

**What the closest two lack on words** (`seam_pairs_run.txt`, pair last unit → first unit within lines; count, how many times above chance):

| pair | manuscript, hand 2 | plant S2A `last` | plant S1A `last` | manuscript, hand 3 | plant S2A `last` | plant S1A `last` |
|---|---|---|---|---|---|---|
| `-y` → `q-` | 855, 1.69× (+0.162 bits of +0.297) | 248, 0.99× | 272, 1.03× | 717, 1.77× (+0.117 of +0.272) | 166, 1.04× | 241, 1.63× |
| `-y` → `l-` | 199, 1.61× | 82, 0.78× | 65, 0.40× | 204, 1.28× | 87, 0.70× | 84, 0.90× |
| `-ain` → `ch-` | 95, 2.08× | 45, 0.86× | 37, 0.97× | 71, 1.62× | 43, 0.77× | 28, 0.71× |
| `-aiin` → `ch-` | 64, 2.19× | 41, 1.06× | 14, 0.50× | 184, 1.73× | 50, 0.53× | 170, 1.38× |
| `-l` → `k-` | 38, 3.43× | 2, 0.65× | 11, 2.31× | 52, 3.65× | 7, 0.94× | 3, 0.47× |
| `-o` → `l-` | (below 8) | | | 65, 5.35× | 15, 1.17× | 8, 0.99× |
| `-s` → `aiin-` | 8, 15.8× | 2, 1.32× | 0 | 26, 12.4× | 3, 0.84× | 13, 2.25× |
| `-r` → `aiin-` | 9, 6.52× | 0 | 3, 1.17× | 33, 6.91× | 2, 0.29× | 29, 3.06× |

More than half of the seam of the book in hand 2 (0.55) and more than two fifths in hand 3 (0.43) is a single pair: after a word in `-y` the next word begins with `q`. Plants have a third as many words in `q-` after `-y` and without an excess. The reason is in the build of the reader: the prefix `qo` is in S1A and S2A a part of the edit, which does not carry the letter, and the writer places it according to the frequency of the word, not according to the state; the seam of the plant then lies on random pairs that the key gave (hand 3, S1A `last`: `-y` → `q-` 1.63× and `-r` → `aiin-` 3.06× came out of the key itself, in hand 2 the same view does not). The second thing that is missing entirely: the strong seams before the family `a` (`-s`, `-r` → `aiin-`, `ain-`, `ar-`, `al-`) and `l-` after `-y` / `-o`.

**Limits:**

- Latin only (plant, key search and battery); first reading of the word from `box.sources`; 12 pages of hand 2 and hand 3, text ZL.
- One key per section, the state from only one property of the word right before; a state from more words back and a key changing per page the reader does not see.
- The anchor of the stem only by the rule `tall`; a stem without a row sign (`ch`, `sh`, family `a`, bench) has one searched place by the first unit.
- Undecided, not refuted: S1 (shift of the edit and of the state; the search does not return the key even with a fivefold budget, the found key scores 1.2 to 1.4 bits per letter below the planted one), S2K with the whole edit and with states `end2`, `end6`, S1A with the state `anchor` (search); S2P and S2M (the found key scores above the planted one: a limit of the text); the whole section f57r + f88v → f66r (218 training words, no plant passed the probe).
- S3, S3W and S4 did not go to the manuscript (section below); about the manuscript there is nothing new about them here.
- The measure of the seam is a plug-in estimate on 12 pages (manuscript +0.297 / +0.272); the number of the book from I145 (+0.190 on 28,393 pairs) is another text and another reading of the benches, I compare only the plant with the manuscript of the same section by the same code. One plant per view; the seam of the plant depends on the drawn key (the same view gives in hand 2 and 3 +0.09 and +0.13).
- The writer of the plant has no liking of its own for a word after an ending: it draws by frequency. The seam of the plant is thus only what the rule produces; a plant with a writer who would imitate the seam of the manuscript by choosing among homophones would have a seam, but that would say nothing about the rule.
- The lines of the probe and gate of the raw text were computed by the pool with `state_common.py` before the axes `clean` and `bench` were added; they do not touch the raw view and the registration carries the fingerprints of the files in their final form.

## How it differs from what was measured

Readers with a state already failed on 18 to 24 Nov. None of them had the stem as an anchor on the row of ring 2, the gate C + E with a plant of the same shape written with the words of the section itself, the nulls `adjust`, `halves` and a null that keeps the seam, nor the search from I431 and I434; the key was then learned and read on the same pages.

| what | what read | how this build differs | what here |
|---|---|---|---|
| I369, `2026-11-24_last_orders`; I148, I149 | position of the wheel from a property of the word right before × step 1 to 16, order of the alphabet from the list 191, symbol = cut of the word `core` / `front`; plant read in 671 pieces of 672. I148 undecided (the check did not pass), I149 frame as a state | there shift = step × numeric property, here a free value for each class of ending; there the order from a list, here searched; there a symbol of a word without a stem, here the anchor of the stem on the row; there only the null "words of a line otherwise" | S1A and S2A stayed and went to the manuscript |
| I358, I359, I360 (`state_sweep`, `untwist_*`) | table turned by a multiple of a visible property of the words before; a third of the pieces not judged | the same as above | – |
| I412 (capacity of the edit), I421, reader `E` in I430 | the edit at a known stem carries 1.8 to 1.9 bits; the edit itself as a letter without a state | I412 is not a reader; S2E does not read the stem at all and reads the edit in a state | S2E stayed |
| I368, the cut `across` | word ending + front piece of the next word = one symbol, core the second; plant back from 1.00; manuscript +0.074 bits above the words of a line in another order, "that much does the seam do" | that is the core of S3W; only a null that keeps the seam would be new, and a stricter null does not make a reading from a "no" | **cut**: S3 and S3W did not go to the manuscript; the gate of S3 is here only as a row about the plant |
| I338, I146, I147, I342, I366, I367 | symbol = shift along the row, the letter is the place reached (EM, alphabet in order, plant back 0.98); step per word; autokey | that is S4, here with the step from the anchor or from the components of the edit and with an unknown order of the alphabet | **cut**: S4 did not go to the manuscript, and would have nothing to go with (section Probe) |
| I340, I423 | setting from the first mark of a line or page; setting per section | the state there is not carried by the ending of the previous word | – |
| I288, `2026-11-06_seam_autokey` | beak at a written sign, programs of the old VM; it produces a seam of the strength of the book, the shape not | other tools; hence the question "does the plant have a seam" | the measure of the seam is here for every plant |
| I422, I430 (readers without a state) | anchor + shift → 1 letter; stem → L1, edit → L2 | without a state | `K0` and `A0` in the cross check |
| branch `jednotky_1208`, family K | letter = difference of the anchors of neighbouring words, without memory | S1A with the state `anchor` is more general (a free shift for every anchor of the word before; K is the case shift = −place) and here the search did not return it; S4 is the opposite (the anchor is a step, the letter a sum of steps) | does not overlap |

## How it is read

- **Text** from `box.sources`, first reading of the word. Hand 2 f75r to f80v, hand 3 f103r to f108v (12 pages), and the section f57r + f88v → f66r (learned on f57r and f88v, f66r is read; f66r is RemoteFox's reading). Pages alternately: odd training, even held out.
- **State** of word i is a property of word i − 1: its last unit (`last`), the class of ending (`end7`: `dy` / `y` / `n` / `l` / `r` / `s` / other; `end6`, `end3`, `end2` coarser), the ending that the mask over `e e o d y` writes (`mask`, I427), or the anchor of its stem on the row (`anchor`). At the start of a line (`reset line`) or only of a paragraph (`reset paragraph`) the state is `START`. Axis `opening setting`: the first word after the start is not read, it only passes on the state.
- **S1** L = alphabet[(place of the anchor of the stem + shift of the edit + shift of the state) mod 17]; **S1A** without the shift of the edit (the edit does not carry the letter, only passes on the state); **S2K** the shift of the edit has its own table for each state; **S2A** L = g(anchor, state) by a free table. The anchor as in I422 (`box.battery.stem_runs`, rule `tall`), a stem without a row sign has a searched place by the first unit. Axis `edit`: the shift of the whole edit, or the sum of shifts of the prefix, the number of `e` and the ending (`parts`). S1A and S2A were added after the first profiles: with the shift of the edit in the sum the word classes mix all beginnings and the plant has no seam.
- **S2P** two letters per word, L1 = f(stem), L2 = g(edit, state), that is the reader of I430 with the second half read by the seam; **S2M** the mirror, L1 = f(stem, state), L2 = g(edit); **S2E** one letter, L = g(edit, state).
- **S3** one letter per seam: L = g(state, beginning of the word); the beginning `start3` (three classes of stems from I427) or `fine` (prefix and first unit of the stem). **S3W** the seam gives one letter and the stem the second, interleaved.
- **S4** hidden place on the row: pos_i = (pos_(i−1) + step(word i)) mod 17, L_i = alphabet[pos_i], before the first word of a line (paragraph) pos = 0, so the first word is a setting and a text. The step is the place of the anchor (**S4W**), the sum of shifts of the components of the edit (**S4E**), or both (**S4WE**).
- **Search.** Additive key: two starts, the better by the score of the training pages (the direct hot annealing from I434 and two stages from I431). Free tables: `many_to_one_groups.staged_search`. Walk of S4: steps and order of the alphabet annealed together on the Latin trigram.
- **Plant.** The key is annealed so that the expected shares of word types of the writer come out as in the section; for S1 and S1A the shifts of states are given, mutually different (annealed ones all come out the same and the plant is without a state). The writer goes word by word, knows the state from the last written word and draws by frequency a word of the section that writes the next letter in that state; a letter without a word is left out. When more than two thirds of the plaintext are left out, the plant cannot be written.
- **The end is the battery:** held-out letters as `decrypt.Reading`, `decrypt.solve(shifts=False)`, `decrypt.segment`. **Read** = C and E above all 20 draws of each null of the family, under both search seeds, in both hands.

## Do the plants have a seam? The whole table

`profiles_run.txt`. Seam = I(last unit of the word before; first unit of the word) within lines minus the mean of 20 shufflings of lines; "types outside the manuscript" = half of the sum of differences of the shares of word types (0 = the same distribution); `·` = not measured, "nejde" = the plant cannot be written. The cleaned text is described in the addendum.

| writer | seam, raw text: hand 2 / hand 3 | seam, cleaned text: hand 2 / hand 3 | seam, cleaned with the bench written out | bench after `-n -r -s` / after `-y -o` (raw: hand 2; hand 3) | types outside the manuscript (raw, hand 2 / 3) | letters skipped (raw, hand 2 / 3) |
|---|---|---|---|---|---|---|
| **manuscript** | +0.297 / +0.272 | +0.322 / +0.281 | +0.318 / +0.284 | 0.46 / 0.08; 0.12 / 0.05 | · / · | · / · |
| `S1A state end7 reset line` | +0.090 / +0.127 | +0.211 / +0.111 | +0.117 / +0.101 | 0.15 / 0.05; 0.09 / 0.07 | 0.29 / 0.34 | 0.10 / 0.03 |
| `S1A state last reset line` | +0.161 / +0.201 | +0.085 / +0.208 | · / · | 0.18 / 0.05; 0.06 / 0.05 | 0.30 / 0.32 | 0.05 / 0.05 |
| `S1A state mask reset line` | +0.045 / +0.074 | +0.042 / +0.061 | · / · | 0.02 / 0.19; 0.05 / 0.05 | 0.30 / 0.35 | 0.06 / 0.05 |
| `S1A state anchor reset line` | +0.020 / +0.023 | · / · | · / · | 0.39 / 0.37; 0.15 / 0.08 | 0.30 / 0.37 | 0.26 / 0.23 |
| `S1A state end7 reset paragraph` | +0.076 / +0.131 | +0.096 / +0.115 | · / · | 0.14 / 0.06; 0.26 / 0.07 | 0.28 / 0.32 | 0.01 / 0.02 |
| `S1A state end7 reset line opening setting` | +0.115 / +0.101 | +0.109 / +0.110 | · / · | 0.13 / 0.20; 0.31 / 0.05 | 0.28 / 0.28 | 0.05 / 0.04 |
| `S2A state end7 reset line` | +0.043 / +0.067 | +0.136 / +0.095 | +0.146 / +0.116 | 0.25 / 0.13; 0.06 / 0.05 | 0.27 / 0.29 | 0.04 / 0.03 |
| `S2A state last reset line` | +0.214 / +0.182 | +0.266 / +0.183 | · / · | 0.22 / 0.08; 0.11 / 0.09 | 0.30 / 0.32 | 0.04 / 0.04 |
| `S2A state end3 reset line` | +0.070 / +0.102 | +0.206 / +0.185 | · / · | 0.23 / 0.09; 0.05 / 0.06 | 0.31 / 0.31 | 0.03 / 0.09 |
| `S1 edit parts state end7 reset line` | +0.008 / +0.025 | · / · | · / · | 0.11 / 0.06; 0.06 / 0.04 | 0.15 / 0.18 | 0.00 / 0.00 |
| `S1 state end7 reset line` | +0.019 / +0.022 | · / · | · / · | 0.08 / 0.04; 0.05 / 0.05 | 0.16 / 0.19 | 0.00 / 0.00 |
| `S2K edit parts state end2 reset line` | +0.026 / +0.005 | · / · | · / · | 0.04 / 0.06; 0.04 / 0.03 | 0.16 / 0.18 | 0.00 / 0.00 |
| `S2K edit parts state end3 reset line` | +0.015 / +0.012 | +0.007 / +0.022 | · / · | 0.04 / 0.09; 0.02 / 0.02 | 0.16 / 0.18 | 0.00 / 0.00 |
| `S2K edit parts state end6 reset line` | +0.011 / +0.025 | · / · | · / · | 0.12 / 0.05; 0.03 / 0.03 | 0.15 / 0.18 | 0.00 / 0.00 |
| `S2K state end3 reset line` | +0.002 / +0.011 | · / · | · / · | 0.08 / 0.11; 0.04 / 0.03 | 0.15 / 0.18 | 0.00 / 0.00 |
| `S2P state end2 reset line` | +0.011 / +0.030 | · / · | · / · | 0.13 / 0.06; 0.01 / 0.03 | 0.35 / 0.33 | 0.14 / 0.08 |
| `S2P state end3 reset line` | +0.031 / +0.019 | · / · | · / · | 0.03 / 0.05; 0.02 / 0.07 | 0.35 / 0.35 | 0.12 / 0.06 |
| `S2M state end2 reset line` | +0.022 / +0.011 | · / · | · / · | 0.04 / 0.10; 0.04 / 0.02 | 0.35 / 0.42 | 0.25 / 0.15 |
| `S2E state end3 reset line` | +0.006 / +0.025 | +0.012 / +0.011 | · / · | 0.06 / 0.11; 0.03 / 0.04 | 0.21 / 0.28 | 0.04 / 0.01 |
| `S2E state end6 reset line` | +0.018 / +0.010 | +0.025 / +0.003 | · / · | 0.04 / 0.09; 0.05 / 0.04 | 0.23 / 0.25 | 0.05 / 0.01 |
| `S3 state end7 start start3 reset paragraph` | +0.068 / nejde | · / · | · / · | 0.02 / 0.04; nejde / nejde | 0.22 / nejde | 0.63 / nejde |
| `S3 state last start fine reset paragraph` | +0.175 / +0.170 | · / · | · / · | 0.12 / 0.08; 0.12 / 0.05 | 0.23 / 0.20 | 0.00 / 0.00 |
| `S3 state mask start fine reset paragraph` | +0.038 / +0.042 | · / · | · / · | 0.07 / 0.07; 0.05 / 0.05 | 0.23 / 0.21 | 0.01 / 0.01 |
| `S3 state last start fine reset line opening setting` | +0.140 / +0.167 | · / · | · / · | 0.03 / 0.07; 0.02 / 0.12 | 0.20 / 0.21 | 0.02 / 0.01 |
| `S3W state end7 start start3 reset paragraph` | +0.085 / +0.022 | · / · | · / · | 0.06 / 0.02; 0.04 / 0.02 | 0.49 / 0.43 | 0.38 / 0.35 |
| `S3W state last start fine reset paragraph` | +0.255 / +0.133 | · / · | · / · | 0.05 / 0.09; 0.08 / 0.06 | 0.45 / 0.38 | 0.05 / 0.02 |
| `S4W reset line` | −0.004 / +0.001 | · / · | · / · | 0.08 / 0.05; 0.06 / 0.05 | 0.30 / 0.41 | 0.43 / 0.27 |
| `S4E edit parts reset line` | +0.000 / +0.007 | · / · | · / · | 0.08 / 0.07; 0.05 / 0.04 | 0.32 / 0.32 | 0.24 / 0.25 |
| `S4WE edit parts reset line` | −0.000 / +0.002 | · / · | · / · | 0.07 / 0.07; 0.02 / 0.03 | 0.20 / 0.23 | 0.00 / 0.00 |
| `S4WE edit parts reset paragraph` | +0.002 / +0.006 | · / · | · / · | 0.03 / 0.04; 0.04 / 0.05 | 0.21 / 0.23 | 0.00 / 0.00 |
| `K0` | +0.000 / +0.002 | · / · | · / · | 0.06 / 0.03; 0.05 / 0.03 | 0.16 / 0.19 | 0.00 / 0.00 |
| `A0` | +0.008 / +0.009 | · / · | · / · | 0.04 / 0.05; 0.02 / 0.02 | 0.36 / 0.31 | 0.04 / 0.00 |
| `S1A bench zero state end7 reset line` | · / · | +0.097 / +0.127 | · / · | · / ·; · / · | · / · | · / · |
| `S1A bench step state end7 reset line` | · / · | +0.119 / +0.080 | · / · | · / ·; · / · | · / · | · / · |
| `S2A bench zero state end7 reset line` | · / · | +0.114 / +0.124 | · / · | · / ·; · / · | · / · | · / · |
| `S1A bench held state end7 reset line` | · / · | +0.061 / +0.090 | · / · | · / ·; · / · | · / · | · / · |
| `S2A bench held state end7 reset line` | · / · | +0.073 / +0.059 | · / · | · / ·; · / · | · / · | · / · |

- The section f57r + f88v + f66r has 507 words and its own seam by this measure is +0.057 (the estimate of shuffled lines eats almost everything there, 0.37 of 0.42 bits); the seam of a plant cannot be judged on it.
- Hand 3 has the binding of the bench to an ending weak even in the manuscript (0.12 against 0.05; I330 gives for language B after `-n` 0.45 on the whole book, here it is 12 pages and `-n -r -s` together).
- S4W and S4E cannot be written in the shape of the manuscript: step = place of the anchor needs from every place of the row all 17 steps and the anchors of the words do not have them all; 24 to 43% of the letters are left out and what remains has no Latin trigram (the score of the planted key −4.44 bits per letter, worse than chance).
- S3 with the state `end7` and three classes of beginnings: from one state only three letters can be written, hand 2 leaves out 63% and in hand 3 the plant cannot be written at all.

## Strength probe and gate

`gate_run.txt` (`state_run.py summary --file plant`), `plant.jsonl`. Raw text, 12 pages. "Found − planted key" is the difference of the score on the training pages in bits per letter: negative = the key is in the text and the search did not find it; positive for an unread plant = the text does not determine the planted key and no search would return it (limit).

| view | back, hand 2 / hand 3 | found − planted key | C of the plant | E of the plant | probe (2 / 3) | gate, seeds 1 and 2 (2 / 3) | overall |
|---|---|---|---|---|---|---|---|
| `S1A state end7 reset line` | 0.99 / 1.00 | +0.00 / +0.00 | −3.33 / −3.22 | 0.71 / 0.77 | yes / yes | yes yes / yes yes | passed |
| `S1A state last reset line` | 0.99 / 1.00 | +0.01 / +0.01 | −3.30 / −3.30 | 0.73 / 0.74 | yes / yes | yes yes / yes yes | passed |
| `S1A state mask reset line` | 0.99 / 0.99 | +0.01 / +0.01 | −3.33 / −3.29 | 0.74 / 0.74 | yes / yes | yes yes / yes yes | passed |
| `S1A state anchor reset line` | 0.11 / 0.09 | −0.24 / −0.47 | −4.45 / −4.50 | 0.49 / 0.42 | no / no | no – / no – | undecided |
| `S1A state end7 reset paragraph` | 1.00 / 1.00 | +0.00 / +0.00 | −3.19 / −3.22 | 0.80 / 0.78 | yes / yes | yes yes / yes yes | passed |
| `S1A state end7 reset line opening setting` | 0.99 / 1.00 | +0.01 / +0.00 | −3.32 / −3.29 | 0.56 / 0.60 | yes / yes | yes yes / yes yes | passed |
| `S2A state end7 reset line` | 0.97 / 0.97 | +0.03 / +0.03 | −3.32 / −3.30 | 0.72 / 0.70 | yes / yes | yes yes / yes yes | passed |
| `S2A state last reset line` | 0.93 / 0.93 | +0.09 / +0.10 | −3.51 / −3.45 | 0.62 / 0.61 | yes / yes | yes yes / yes yes | passed |
| `S2A state end3 reset line` | 0.99 / 0.97 | +0.01 / +0.04 | −3.27 / −3.45 | 0.72 / 0.63 | yes / yes | yes yes / yes yes | passed |
| `S1 edit parts state end7 reset line` | 1.00 / 0.09 | +0.00 / −1.35 | −3.17 / −4.60 | 0.81 / 0.42 | yes / no | – yes / no – | undecided |
| `S1 state end7 reset line` | 0.12 / 0.11 | −1.16 / −1.19 | −4.70 / −4.87 | 0.42 / 0.40 | no / no | no – / no – | undecided |
| `S2K edit parts state end2 reset line` | 0.50 / 1.00 | −0.81 / +0.00 | −4.06 / −3.15 | 0.47 / 0.82 | no / yes | no – / yes – | undecided |
| `S2K edit parts state end3 reset line` | 0.98 / 0.96 | −0.04 / −0.17 | −3.23 / −3.33 | 0.78 / 0.75 | yes / yes | yes yes / yes yes | passed |
| `S2K edit parts state end6 reset line` | 0.11 / 0.08 | −1.04 / −1.13 | −4.79 / −4.90 | 0.40 / 0.40 | no / no | no – / no – | undecided |
| `S2K state end3 reset line` | 0.20 / 0.22 | −0.75 / −0.63 | −4.63 / −4.43 | 0.43 / 0.39 | no / no | no – / no – | undecided |
| `S2P state end2 reset line` | 0.02 / 0.09 | +0.20 / +0.21 | −3.97 / −4.15 | 0.46 / 0.39 | no / no | no – / no – | undecided |
| `S2P state end3 reset line` | 0.29 / 0.19 | +0.19 / +0.21 | −3.88 / −4.06 | 0.43 / 0.41 | no / no | no – / no – | undecided |
| `S2M state end2 reset line` | 0.19 / 0.21 | +0.63 / +0.43 | −3.61 / −3.68 | 0.44 / 0.43 | no / no | no – / no – | undecided |
| `S2E state end3 reset line` | 0.95 / 0.96 | +0.04 / +0.04 | −3.47 / −3.35 | 0.67 / 0.71 | yes / yes | yes yes / yes yes | passed |
| `S2E state end6 reset line` | 0.83 / 0.92 | +0.11 / +0.07 | −3.66 / −3.38 | 0.55 / 0.67 | yes / yes | yes no / yes yes | undecided |
| `S3 state end7 start start3 reset paragraph` | 0.17 / nejde | +1.82 / – | −4.50 / nejde | 0.42 / nejde | no / no | no – / no – | undecided |
| `S3 state last start fine reset paragraph` | 0.91 / 0.91 | +0.11 / +0.12 | −3.46 / −3.44 | 0.62 / 0.64 | yes / yes | yes yes / yes yes | passed |
| `S3 state mask start fine reset paragraph` | 0.91 / 0.26 | +0.09 / −0.17 | −3.46 / −4.08 | 0.61 / 0.39 | yes / no | yes yes / no – | undecided |
| `S3 state last start fine reset line opening setting` | 0.90 / 0.89 | +0.10 / +0.12 | −3.54 / −3.58 | 0.42 / 0.46 | yes / yes | yes yes / yes yes | passed |
| `S3W state end7 start start3 reset paragraph` | 0.04 / 0.13 | +0.39 / +0.45 | −3.82 / −4.05 | 0.48 / 0.43 | no / no | no – / no – | undecided |
| `S3W state last start fine reset paragraph` | 0.11 / 0.15 | +0.22 / +0.17 | −3.98 / −4.44 | 0.48 / 0.38 | yes / no | no no / no – | undecided |
| `S4W reset line` | 0.00 / 1.00 | +0.01 / +0.00 | −4.50 / −4.09 | 0.44 / 0.52 | no / yes | no – / no no | undecided |
| `S4E edit parts reset line` | 0.08 / 0.08 | +0.90 / +1.06 | −2.56 / −2.63 | 0.77 / 0.78 | no / no | no – / no – | undecided |
| `S4WE edit parts reset line` | 0.06 / 0.07 | −1.95 / −1.77 | −4.64 / −4.45 | 0.48 / 0.48 | no / no | no – / no – | undecided |
| `S4WE edit parts reset paragraph` | 0.05 / 0.06 | −2.13 / −2.18 | −4.65 / −4.78 | 0.47 / 0.45 | no / no | no – / no – | undecided |

- **10 views passed** (S1A × 5, S2A × 3, S2K `parts` `end3`, S2E `end3`), plus two views of S3 that were not registered.
- **Search, not text:** S1 (both forms of the edit; with components the key returned whole in hand 2 and not at all in hand 3), S2K with the whole edit and with `end2`, `end6`, S1A with the state `anchor`, S4WE. For S1 neither a five times longer budget of the direct annealing nor two stages helped (back 0.08 to 0.14).
- **Limit of the text:** S2P and S2M (back 0.02 to 0.29, the found key 0.2 to 0.6 bits above the planted one; the plant leaves out 6 to 25% of the letters and has word types a third elsewhere than the manuscript), S3W, S4E. For S4E the reader finds "Latin" under every text (plant C −2.56, E 0.77 with back 0.08, the null `line` the same): a walk with free steps is a trap, not a reading.
- S2E `end6` passed with the first seed in both hands and with the second in hand 2 not (back 0.07): without the second seed it would have gone to the manuscript.
- **Section f57r + f88v → f66r** (locally, 30 views): none passed the probe; back 0.02 to 0.32; for 7 views the found key is below the planted one (search: S1A `end7` × 3, S1 with components of the edit, S2K `parts` `end2`, S4WE × 2), for 23 above it (limit; 218 training words).

## Cross check of the new blind spot

`cross_run.txt`, 12 pages, against the null `line`; C of the text, in parentheses how many of 20 draws are below the text in C and in E.

| plant written | reader | hand 2 | hand 3 | |
|---|---|---|---|---|
| without a state, `K0` (anchor + shift, I422) | `K0` | −3.49 (20, 20) | −3.21 (20, 20) | read, back 0.92 and 0.99 |
| without a state, `A0` (two letters, I430) | `A0` | −3.46 (20, 20) | −3.38 (20, 20) | read, back 0.90 and 0.90 |
| with a state: S1A `end7`, S2A `end7`, S2K `parts end3`, S3 `last fine` | `K0` | −4.78 to −4.88 | −4.81 to −4.98 | unread, back 0.03 to 0.15 |
| with a state (the same four) | `A0` | −3.80 to −3.91 | −3.85 to −3.99 | unread (C and E above 20 draws in no cell) |
| without a state, `K0` | S1A, S2A, S2K, S3 | −4.58 to −4.83 | −4.64 to −4.76 | unread, back 0.06 to 0.15 |
| without a state, `A0` | S1A, S2A, S2K, S3 | −4.68 to −4.82 | −4.71 to −4.89 | unread |

A text written with a state is not seen by readers without a state and vice versa; the blind spot was real and these readers close it for the views that passed the gate.

## Manuscript

`verdict_run.txt`, `manuscript_run.txt`. Registration `aded9b75b7f9c2baaead9018aff451a63d2c2f1c3fd9ddeb249fec56fb0fd0f9` (`registration.json`) after the gate and before the first reading of the manuscript; 10 views × 2 hands × 2 seeds = 40 cells. Prediction written in the registration: no view reads.

| view | text | C of the manuscript (hand 2 s1, s2 / hand 3 s1, s2) | E of the manuscript | medians of nulls C | C above all 20 draws: `line` / `seam` / `adjust` / `halves` (of 4 cells) | E above all 20: the same | reads |
|---|---|---|---|---|---|---|---|
| `S1A state end7 reset line` | raw | −4.64, −4.70 / −4.91, −4.96 | 0.42, 0.38 / 0.40, 0.39 | −4.90 to −4.66 | 0 / 0 / · / 0 | 0 / 0 / · / 0 | no |
| `S1A state last reset line` | raw | −4.66, −4.78 / −4.91, −4.86 | 0.37, 0.42 / 0.38, 0.40 | −4.91 to −4.68 | 0 / 0 / · / 0 | 0 / 0 / · / 0 | no |
| `S1A state mask reset line` | raw | −4.52, −4.64 / −4.83, −4.70 | 0.44, 0.40 / 0.37, 0.40 | −4.87 to −4.55 | 1 / 0 / · / 2 | 0 / 0 / · / 0 | no |
| `S1A state end7 reset paragraph` | raw | −4.66, −4.66 / −4.87, −4.84 | 0.42, 0.45 / 0.37, 0.41 | −4.88 to −4.66 | 0 / 0 / · / 0 | 0 / 1 / · / 0 | no |
| `S1A state end7 reset line opening setting` | raw | −4.47, −4.42 / −4.70, −4.76 | 0.36, 0.31 / 0.34, 0.31 | −4.72 to −4.51 | 1 / 0 / · / 0 | 0 / 0 / · / 0 | no |
| `S2A state end7 reset line` | raw | −4.66, −4.65 / −4.67, −4.66 | 0.43, 0.45 / 0.38, 0.39 | −4.85 to −4.57 | 2 / 0 / · / 2 | 1 / 0 / · / 0 | no |
| `S2A state last reset line` | raw | −4.56, −4.57 / −4.70, −4.64 | 0.40, 0.40 / 0.38, 0.38 | −4.80 to −4.52 | 1 / 0 / · / 3 | 0 / 0 / · / 0 | no |
| `S2A state end3 reset line` | raw | −4.59, −4.55 / −4.70, −4.77 | 0.48, 0.39 / 0.36, 0.40 | −4.69 to −4.46 | 0 / 0 / · / 0 | 0 / 1 / · / 0 | no |
| `S2K edit parts state end3 reset line` | raw | −4.60, −4.66 / −4.87, −4.79 | 0.40, 0.36 / 0.38, 0.43 | −4.91 to −4.68 | 0 / 1 / 0 / 3 | 0 / 1 / 0 / 1 | no |
| `S2E state end3 reset line` | raw | −4.51, −4.41 / −4.60, −4.58 | 0.48, 0.40 / 0.44, 0.41 | −4.82 to −4.29 | 0 / 0 / 0 / 3 | 0 / 0 / 0 / 1 | no |

- **Read 0 of 10 views, 0 of 40 cells.** C and E above all 20 draws of at least one null is had by a single cell (hand 3, S2K, one seed, null `halves`).
- By nulls over 40 cells, C above all 20 draws: `line` 5, `seam` 1, `halves` 13, `adjust` 0 of 8; E: `line` 1, `seam` 3, `halves` 2, `adjust` 0.
- The manuscript lies where its nulls lie (C −4.4 to −5.0), plants 1.1 to 1.5 bits per letter higher.

## Demo

`show_f66r_S1A_end7_run.txt`: S1A with the state `end7`, the key searched on f57r and f88v, read f66r. This section is **undecided** (the reader does not return the plant, back 0.32); the lines show what the key does, not a reading, and f57r is a training page.

```
f66r.54 (odložená stránka)        kmen | úprava        ve stavu
   qokeeody       keoy | qo/2/dy             ^        -> c
   qokeody        keoy | qo/1/dy             dy       -> i
   qokeody        keoy | qo/1/dy             dy       -> i
   qokar          kar | qo/0/-               dy       -> i
   sheky          sheky | -/1/y              r        -> s
   qokeeody       keoy | qo/2/dy             y        -> u
   okedy          ky | o/1/dy                dy       -> i
   kodary         kodary | -/0/y             dy       -> i
   čte se: ciiisuii

f57r.3 až f57r.6 (učicí stránka)
   f57r.3  qokeeody cheooky qokeody sheey okeody cheody cheeody cheekeody   c i u l u s s i
   f57r.4  dchos cheocthy cheody qoteeody octhody okeeody chteody cheody s  e t e u m i u s o
   f57r.5  qokcho daiin cheeodam                                            c i u
   f57r.6  tcheodal okam chckhey okchdy doctho opchey dy kedaiin oforam     n t o u e a i i a
```

On f66r.54 one can see what the rule demands of the text: all eight words of the line have the anchor `k`, so the letter is determined only by the state; five words after `-dy` are the same letter (`i i i … i i`), `qokeeody` after `-y` another, `sheky` after `-r` a third and the first word of the line a fourth. A line of eight words carries four different letters.

The held-out pages of hand 2 as the solver writes them, next to the plant of the same view and the first draw of the null `seam` (`show_hand2_S2A_last_run.txt`, `show_hand2_S1A_end7_run.txt`; the first ~150 letters):

```
S2A, stav last
  rukopis  maiuuenptnniaaeeoicuuliuiamltmusiaesulestts?iiueaeeatisuesesi?neiiaacdiaaitttttruiiitoitineaaeuicinuereii??beninruamu?curnaccniuiceisiulibieoiacuiaeaalneal
  plant    oina?abicumposteainlatinumesalaot?angt?meruntsacu?istetpnsgatoretpfuisaliideleceruntpro?tercuo?aficuaiocgubr?olocu??usdamesgosicioniusillustraremanciauerof   (zpět 0,93)
  seam     lst?rabiueamuiiieilsoiamui?emarsteeariiiucsaruaiadiciessaaiissucniccdoiiaeucimue?emiseruaeotiseiauueaediuiseisieneiie?diatemilitbocssiiiaeuimetoo??ruuamame

S1A, stav end7
  rukopis  ooiooatesaiiuumatiepaditinrdsruiiumcunrissidiiuaeaaesiipememiltaiiuertiuuiasssseniiiaeisiammueaieitueeeiimdnetianausulcusiuidtitiiaiiitdinimeieuainmmmdeamd
  plant    stetransloretpluresadefeceruntproptercuodacuadeoclibroolocuibusdamesposicionibusillustraremanciauerogreceestdiuciolatinecuamagiciacmematiciutuntrsecundumc   (zpět 0,99)
  seam     udeemurnucaaemsasiemuauscuttaoutsuauttueastsagmlcumueatumtusuatictuesiesieuasmnnttenimnascmsueiuertainaaaastctecisseaeasianaeesieisitesearaeeuseuierupsrais
```

The plant is Latin even with reading errors ("… arabicum postea in latinum … transtulerunt sicut iste translator et plures alii … propter quod … locis quibusdam expositionibus illustrare …"). From the manuscript the solver composes runs of the same letters (`ttttt`, `ssss`, `mmm`): a line of words with the same anchor in the same state is under this rule the same letter several times in a row.

## Addendum: cleaned text and the bench as a resetting

A proposal of the reader from the oversight, alongside the raw text, not instead of it. Registration `ddbc604f92788fef82d215bb578ddfc4f0b186b9522912e001dc0eba6bcdc043` (`registration_addition.json`) after the probe and gate on plants written to the cleaned text and before the first reading of the cleaned manuscript; the result of the raw text was known at that moment and the registration says so.

- **`clean`**: a word is cut after a unit ending in `l` if the pair (`l`, first sign of the next unit) does not lie inside an item of the wheel (I374; `olchedy` → `ol` · `chedy`, `olkeedy` stays; the list of signs is computed from the items of rings 1 to 4, `box.wheel.windows.ring_items`, and the test holds the cut against the original `cut_after_l` on all 2,736 shapes of three sections, 0 differences), and the first line of every paragraph is out (I396). Hand 2 4,481 → 4,367 words, hand 3 5,589 → 4,179. Reason: an uncut `l`-word swallows the seam and shifts the states behind it by one word.
- **`clean+bench`**: the same with the bench written out as `e` + gallows + `e` (`sources.BENCH_BEFORE_9NOV`, I385); only for S1A and S2A with the state `end7`.
- **Axis `bench`** (on the cleaned text, S1A and S2A with the state `end7`): `zero` = a word with a bench `cth ckh cph cfh` is read in the state `START`; `step` = for S1A a searched value by the bench is added; both act only on the word itself. `held` = the bench changes the setting for the words AFTER it: the state of a word is a pair (what the word before passes on, the last bench written since the start of the line), until the next bench or the start of the line; for the writer of the plant it is a part of the preceding state. A form "number of switches mod M" is not built.

Gate, all 18 views passed (the plant read in both hands under both seeds; `gate_run.txt`):

| view | back, hand 2 / hand 3 | found − planted key | C of the plant | E of the plant | probe (2 / 3) | gate, seeds 1 and 2 (2 / 3) | overall |
|---|---|---|---|---|---|---|---|
| `S1A state end7 reset line` | 1.00 / 0.99 | +0.00 / +0.00 | −3.27 / −3.28 | 0.76 / 0.78 | yes / yes | yes yes / yes yes | passed |
| `S1A state last reset line` | 0.99 / 0.98 | +0.00 / +0.01 | −3.30 / −3.28 | 0.75 / 0.78 | yes / yes | yes yes / yes yes | passed |
| `S1A state mask reset line` | 1.00 / 0.97 | +0.00 / +0.01 | −3.36 / −3.49 | 0.73 / 0.68 | yes / yes | yes yes / yes yes | passed |
| `S1A state end7 reset paragraph` | 1.00 / 0.99 | +0.00 / +0.00 | −3.20 / −3.26 | 0.80 / 0.81 | yes / yes | yes yes / yes yes | passed |
| `S1A state end7 reset line opening setting` | 1.00 / 1.00 | +0.00 / +0.00 | −3.29 / −3.31 | 0.60 / 0.60 | yes / yes | yes yes / yes yes | passed |
| `S2A state end7 reset line` | 0.94 / 0.95 | +0.05 / +0.04 | −3.41 / −3.42 | 0.69 / 0.70 | yes / yes | yes yes / yes yes | passed |
| `S2A state last reset line` | 0.89 / 0.86 | +0.12 / +0.13 | −3.54 / −3.70 | 0.59 / 0.57 | yes / yes | yes yes / yes yes | passed |
| `S2A state end3 reset line` | 0.99 / 0.99 | +0.02 / +0.03 | −3.32 / −3.32 | 0.73 / 0.75 | yes / yes | yes yes / yes yes | passed |
| `S2K edit parts state end3 reset line` | 0.98 / 0.98 | −0.09 / −0.09 | −3.30 / −3.30 | 0.79 / 0.80 | yes / yes | yes yes / yes yes | passed |
| `S2E state end3 reset line` | 0.91 / 0.90 | +0.07 / +0.07 | −3.53 / −3.50 | 0.59 / 0.62 | yes / yes | yes yes / yes yes | passed |
| `S2E state end6 reset line` | 0.87 / 0.81 | +0.11 / +0.14 | −3.64 / −3.81 | 0.58 / 0.54 | yes / yes | yes yes / yes yes | passed |
| `S1A bench zero state end7 reset line` | 0.99 / 1.00 | +0.01 / +0.01 | −3.35 / −3.28 | 0.69 / 0.79 | yes / yes | yes yes / yes yes | passed |
| `S1A bench step state end7 reset line` | 1.00 / 1.00 | +0.00 / +0.00 | −3.25 / −3.27 | 0.77 / 0.78 | yes / yes | yes yes / yes yes | passed |
| `S2A bench zero state end7 reset line` | 0.97 / 0.94 | +0.05 / +0.04 | −3.39 / −3.41 | 0.68 / 0.66 | yes / yes | yes yes / yes yes | passed |
| `S1A bench held state end7 reset line` | 0.99 / 1.00 | +0.01 / +0.01 | −3.28 / −3.32 | 0.77 / 0.75 | yes / yes | yes yes / yes yes | passed |
| `S2A bench held state end7 reset line` | 0.84 / 0.80 | +0.13 / +0.13 | −3.62 / −3.75 | 0.57 / 0.56 | yes / yes | yes yes / yes yes | passed |
| `S1A state end7 reset line` | 0.99 / 0.99 | +0.00 / +0.01 | −3.32 / −3.29 | 0.76 / 0.76 | yes / yes | yes yes / yes yes | passed |
| `S2A state end7 reset line` | 0.97 / 0.94 | +0.03 / +0.03 | −3.34 / −3.47 | 0.70 / 0.66 | yes / yes | yes yes / yes yes | passed |

Manuscript (`verdict_addition_run.txt`; 18 views × 2 hands × 2 seeds = 72 cells):

| view | text | C of the manuscript (hand 2 s1, s2 / hand 3 s1, s2) | E of the manuscript | medians of nulls C | C above all 20 draws: `line` / `seam` / `adjust` / `halves` (of 4 cells) | E above all 20: the same | reads |
|---|---|---|---|---|---|---|---|
| `S1A state end7 reset line` | clean | −4.49, −4.54 / −4.89, −4.81 | 0.46, 0.43 / 0.43, 0.36 | −4.82 to −4.32 | 1 / 0 / · / 0 | 0 / 0 / · / 2 | no |
| `S1A state last reset line` | clean | −4.45, −4.53 / −4.70, −4.67 | 0.42, 0.39 / 0.46, 0.39 | −4.85 to −4.47 | 0 / 0 / · / 2 | 0 / 0 / · / 0 | no |
| `S1A state mask reset line` | clean | −4.62, −4.55 / −4.58, −4.65 | 0.41, 0.39 / 0.44, 0.39 | −4.83 to −4.52 | 0 / 0 / · / 2 | 0 / 0 / · / 0 | no |
| `S1A state end7 reset paragraph` | clean | −4.57, −4.53 / −4.61, −4.78 | 0.44, 0.40 / 0.40, 0.42 | −4.85 to −4.51 | 1 / 0 / · / 1 | 0 / 0 / · / 0 | no |
| `S1A state end7 reset line opening setting` | clean | −4.27, −4.28 / −4.71, −4.53 | 0.32, 0.35 / 0.33, 0.36 | −4.67 to −4.34 | 0 / 1 / · / 1 | 0 / 0 / · / 0 | no |
| `S2A state end7 reset line` | clean | −4.39, −4.25 / −4.80, −4.59 | 0.44, 0.43 / 0.35, 0.40 | −4.75 to −4.39 | 2 / 1 / · / 2 | 0 / 0 / · / 0 | no |
| `S2A state last reset line` | clean | −4.39, −4.30 / −4.63, −4.68 | 0.44, 0.42 / 0.36, 0.39 | −4.79 to −4.32 | 1 / 0 / · / 3 | 0 / 0 / · / 0 | no |
| `S2A state end3 reset line` | clean | −4.24, −4.27 / −4.64, −4.63 | 0.42, 0.43 / 0.37, 0.39 | −4.65 to −4.34 | 1 / 0 / · / 1 | 0 / 0 / · / 0 | no |
| `S2K edit parts state end3 reset line` | clean | −4.42, −4.49 / −4.66, −4.68 | 0.42, 0.42 / 0.44, 0.41 | −4.88 to −4.42 | 2 / 0 / 0 / 4 | 0 / 0 / 0 / 0 | no |
| `S2E state end3 reset line` | clean | −4.03, −4.08 / −4.57, −4.55 | 0.46, 0.42 / 0.42, 0.39 | −4.71 to −4.10 | 2 / 0 / 0 / 4 | 0 / 0 / 0 / 0 | no |
| `S2E state end6 reset line` | clean | −4.17, −4.24 / −4.57, −4.56 | 0.44, 0.41 / 0.41, 0.38 | −4.81 to −4.16 | 1 / 0 / 0 / 4 | 0 / 0 / 0 / 1 | no |
| `S1A bench zero state end7 reset line` | clean | −4.54, −4.50 / −4.65, −4.78 | 0.42, 0.43 / 0.43, 0.45 | −4.85 to −4.51 | 0 / 0 / · / 1 | 0 / 1 / · / 1 | no |
| `S1A bench step state end7 reset line` | clean | −4.49, −4.55 / −4.68, −4.77 | 0.42, 0.47 / 0.43, 0.39 | −4.83 to −4.38 | 0 / 0 / · / 1 | 0 / 0 / · / 1 | no |
| `S2A bench zero state end7 reset line` | clean | −4.31, −4.34 / −4.71, −4.57 | 0.43, 0.44 / 0.40, 0.37 | −4.82 to −4.39 | 2 / 0 / · / 1 | 0 / 0 / · / 0 | no |
| `S1A bench held state end7 reset line` | clean | −4.63, −4.69 / −4.79, −4.69 | 0.41, 0.44 / 0.39, 0.42 | −4.90 to −4.47 | 1 / 0 / · / 2 | 0 / 0 / · / 0 | no |
| `S2A bench held state end7 reset line` | clean | −4.23, −4.15 / −4.61, −4.76 | 0.41, 0.41 / 0.37, 0.39 | −4.77 to −4.34 | 3 / 1 / · / 3 | 0 / 0 / · / 0 | no |
| `S1A state end7 reset line` | clean+bench | −4.52, −4.53 / −4.83, −4.72 | 0.46, 0.39 / 0.44, 0.41 | −4.86 to −4.38 | 0 / 0 / · / 0 | 0 / 0 / · / 0 | no |
| `S2A state end7 reset line` | clean+bench | −4.41, −4.28 / −4.65, −4.64 | 0.42, 0.47 / 0.36, 0.42 | −4.82 to −4.38 | 1 / 0 / · / 4 | 1 / 0 / · / 1 | no |

- **Read 0 of 18 views, 0 of 72 cells.** By nulls, C above all 20 draws: `line` 18, `seam` 3, `halves` 36, `adjust` 0 of 12; E: `line` 1, `seam` 1, `halves` 6.
- Cleaning sharpens the picture but does not turn it: against `halves` C stands in half of the cells (raw text a third; S2K and both S2E in 4 of 4), so the binding of a word to the state of the word before is cleaner after the `l`-words are cut; against the null that keeps the seam nothing is left again (3 of 72).
- The seam of the manuscript rises slightly after cleaning (+0.322 / +0.281) and plants come closer to it at most to 0.83 (S2A `last`, hand 2: +0.266) and 0.74 (S1A `last`, hand 3: +0.208); the bench after `-n -r -s` (0.45 against 0.08) is not produced consistently by any there either: individual plants have the difference in one hand and in the other not (S2A `bench held` 0.39 against 0.17 in hand 2 and 0.18 against 0.24 in hand 3; S1A `bench zero` 0.57 against 0.08 in hand 3 and 0.17 against 0.28 in hand 2), so it is the draw of the key (`profiles_run.txt`).
- The bench as a resetting of the state (`zero`, `step`, `held`) and the bench written out do not read and do not differ from the views without them.

Demo on the cleaned text (`show_hand2_clean_S2A_last_run.txt`, S2A with the state `last`; f76r is a training page):

```
f76r.5   qokedy qokeey or or or chkorol otey qokedy lkedy chdy qokchdy qokal chdam   -> s i e e e t t i i d i i n
  rukopis  icinsiauuuuatiiiabietiaestsetuitisereaerii??lestieanusres?tersieriliebiotsrisessrdasriesacite?rerietescsatrerisoatotietetetetapioteeoiuiuialuriietissstseri
  plant    mesalaiimetdan?tu??ntsicutistetracm??oretpluresaliidefere?untdopterrua?alicualeoclimrouesoduibuslaeesposidianibusinusurareeanciaueregreceestliuinaciabetin   (zpět 0,89)
  seam     sesmisunitietpieuooiileeriareteiutpsueuareuetmratueuieriieuriaiseursatsauaieputissetuteuenersetiiale?auue?utio??earaetontietisciaututintiniueduetiiaeriairc
```

## Where it breaks

- **On the seam, and earlier than at the reader.** The rules where the state changes the reading of the edit (S1, S2K, S2E, S2P) do not produce a seam at all: the class of a word "anchor + shift of the edit" mixes all beginnings of words, so what the state shifts is not visible on the first unit of the word. A seam is produced only by the rules where the state changes the reading of the beginning of the word (anchors of the stem: S1A, S2A; or the beginning itself: S3), and even those only half of it to three quarters.
- **Exactly the seam that the book has is missing.** Half of the seam of the book is `-y` → `q-` (hand 2 855 pairs, 1.69×; hand 3 717, 1.77×). In all readers `qo` is either in the edit, which carries nothing (S1A, S2A), or one of the components of the shift (S2K), and the plant does not write it after `-y` more often than elsewhere. Further missing are `l-` after `-y` and `-o`, `ch-` after `-ain` / `-aiin`, `k-` after `-l` and the family `a` after `-s` and `-r`.
- **The manuscript against `halves` stands in C often** (13 of 40 cells; S2E 3 of 4, S2A `last` 3 of 4), against `seam` almost never (1 of 40) and against `adjust` never. It is the same picture as in I430: the reader sees that a word and a state belong together (that is the seam), and as soon as the null keeps the seam nothing is left. A state across the seam therefore in this form does not carry a language; the seam is the build of the text.
- **Runs.** Under S1A and S2A a line of words with the same anchor after the same ending is the same letter several times (f66r.54: eight words, four different letters). Latin does not have that many doubled letters; the rule "letter = anchor in a state" breaks on the babble.
- **S1 with the shift of the edit** stays unjudged: the plant can be written exactly (types outside the manuscript 0.15), has no seam and the search does not return the key. If a search were ever found that returns it, it would say something about a rule that does not produce the seam of the book.

> ?? Hypothesis from the break (the builder's, not measured): the prefix is not a part of word i but the end of the transition from word i − 1. `q-` after `-y`, `l-` after `-y` and `-o` and the family `a` after `-s` and `-r` are not choices of the scribe between words that carry the same thing, but what the wheel writes by itself when it is set to the next letter after a word with that ending; `-y` + `qo-` is one mark of the transition and the letter of the word begins only with the stem. The seam is then an imprint of the state in the literal sense and carries nothing extra: the reader should take the prefix (and for words of the family `a` the first unit) as a function of the state, not as an input. A test with the same components: (1) by a description on the manuscript, how much of the +0.30 bits of the seam disappears when the prefix `qo` / `o` / `l` is cut off the word and added to the ending of the word before (if the rest falls below +0.10, the seam is the prefix); (2) a plant S1A / S2A where the writer writes the prefix by the state in the shares of the manuscript and the state of the word is (ending of the word before, without the prefix), must produce `-y` → `q-` 1.7× and a seam above +0.25; (3) the manuscript against the null `seam` computed on words without a prefix. If even then the manuscript does not stand above `seam`, the seam is not a trace of a key with a state at all and what remains is the orthography of the transition.

## Agreement of the pool with the local run

A trial piece under its own name (plant S2A `end7`, hand 2, 12 pages: the text and 20 draws of the null `line`) computed locally and through the pool: the line of the text and of all 20 draws match to the digit. The section with f66r is computed locally (on a few hundred letters the battery solver decides ties and another machine breaks them differently).

## Decisions that are not mine

- Whether to follow the hypothesis from the break (the prefix as a mark of the transition), first by a description (point 1), which is without the pool.
- Whether it is worth looking for a stronger search for S1 (anchor + shift of the edit + shift of the state), when its plant has no seam.
- Whether to run S3 (letter for the seam) on the manuscript with a null that keeps the seam: the plant passed the gate in two views, it did not go to the manuscript because of I368.
- Whether to judge the section with f66r otherwise than by a reader with a key learned on 218 words (it stays undecided for all 30 views).

**Files:** `registration.json` and `registration_addition.json` (registrations before the manuscript with fingerprints), `plant.jsonl`, `cross.jsonl`, `manuscript.jsonl` (a line per text and per null of a cell), `profiles_run.txt` (profiles of plants), `seam_pairs_run.txt` (pairs of the seam), `gate_run.txt`, `cross_run.txt`, `manuscript_run.txt`, `verdict_run.txt`, `verdict_addition_run.txt`, `show_*_run.txt`. Cost: probe, gate and cross check 94.4, manuscript 67.3 (raw text 28.1, addendum 39.2), together 162 core-hours through the pool (x86_64 and aarch64), plus about 4 core-hours locally (section with f66r 1.5, profiles, demos, tuning). Nothing was removed from the outputs (there is no interpreter warning or local path in them).
