# 2026-11-14 dial_plant

```toml
name = "dial_plant"
date = 2026-11-14
what = "A planted text for the family of two rotating discs (wheel `12|3|4`, a letter sets the mark of its disc on a sign of the row, the mark cuts a piece): a text written by one procedure of the family and on it the sieves of 13 and 14 Nov."
question = "Do the sieves find the procedure that wrote the text, and does its own reader read it?"
measure = "Text: the letters are signs of the row drawn with unequal weights (without a language, the sieves have no key), 2 to 4 per word, the discs alternate; the copy of a sign free (any where there is a piece), or given by the quarter in which the mark stands, and the quarter of the mark of ring 3 shifts at every twentieth word (what a bench would be); the mark anywhere on the sign, or on the middle; 1,100 words. On it: (1) `dial_sweep.scored` of the true procedure and 100 other procedures from the seeds; (2) the number of readings of a word for the reader of the true procedure, also with the quarter known; (3) `dial_quarters` on the marked words, the true procedure and 12 others; (4) `bench_letter` on the letters from places 7, 11, 9 of the row shown as in a bench."
null = "It is a check for I314 to I323; the nulls are inside the individual sieves."
control = "tests/analysis/test_dial_plant.py"
script = "scripts/analysis/kolo/dial_plant.py"
commit = "see git log"
verdict = "the sieves work: they find the true procedure by coverage, they see the state of the quadrant and the letter in the bench; the condition \"the reader reads in one way\" cannot be met with a free copy of the sign, not even by the true procedure"
result = "Four procedures × free copy / state × mark anywhere / on the middle, 16 texts. The true procedure always writes 1,100 words of 1,100; the best of 100 others 407 to 996, only for `15.4.183.66` also 3 to 43 others write everything (twins). With a free copy the own reader reads 0 to 32 % of words in one way; with the quarter as a state, known to the reader, and the mark on the middle 27 %, 99.7 %, 82.5 % and 27 %, but 40 to 60 % of letters then have no piece. `dial_quarters`: the true procedure z +13 to +18 (`next`) and +8 to +16 (`set`); for three procedures of four all 12 other procedures see it too. `bench_letter`: a share of at most 0.01 for 48 of 64 cases, at most 0.0012 for 35."
facts = ["I324"]
files = ["dial_plant_table_run.txt", "dial_plant_free_sign_1.4.110.35+60_run.txt", "dial_plant_free_sign_15.4.183.66_run.txt", "dial_plant_free_sign_5.3.19.86_run.txt", "dial_plant_free_sign_5.4.9.65_run.txt", "dial_plant_free_middle_1.4.110.35+60_run.txt", "dial_plant_free_middle_15.4.183.66_run.txt", "dial_plant_free_middle_5.3.19.86_run.txt", "dial_plant_free_middle_5.4.9.65_run.txt", "dial_plant_state_sign_1.4.110.35+60_run.txt", "dial_plant_state_sign_15.4.183.66_run.txt", "dial_plant_state_sign_5.3.19.86_run.txt", "dial_plant_state_sign_5.4.9.65_run.txt", "dial_plant_state_middle_1.4.110.35+60_run.txt", "dial_plant_state_middle_15.4.183.66_run.txt", "dial_plant_state_middle_5.3.19.86_run.txt", "dial_plant_state_middle_5.4.9.65_run.txt"]
data_in_git = true
filled = "by hand (write-up, 14 Nov 2026)"
```

**Question.** RemoteFox 13 Nov 2026: "i want to have confirmed that we will be able to find it when we find it, i.e. that the tools really work and are good for something". The family of two rotating discs went to the pool on 13 Nov (4.2 million procedures and growth) and on 14 Nov through `dial_quarters` and `bench_letter` without a planted text; each of its "ne" (I314 to I323) was therefore weak. Here is a text written by one procedure of the family and on it the same sieves. The texts are clean, without scribe errors (RemoteFox 13 Nov: "no 4% scribe errors").

**Verdict.** The sieves work where they measure coverage, state and letter. One condition does not work, which I put into the sieve on 13 Nov: "the reader reads a word in one way" with a letter on any of the four copies of the sign. That is not satisfied even by the procedure that wrote the text.

**Numbers** (`dial_plant_table_run.txt`; 1,100 words; "others" = 100 procedures from the seeds of 13 Nov; reading = the share of words with a single reading and the median number of readings):

| procedure | copy | mark | letters without a piece | the most for others | others that write everything | one reading, median | with the quarter known |
|---|---|---|---|---|---|---|---|
| `1.4.110.35+60` | free | on the sign | 0.000 | 734 | 0 | 0.010, 120 | |
| `1.4.110.35+60` | free | middle | 0.021 | 713 | 0 | 0.075, 17 | |
| `1.4.110.35+60` | state | on the sign | 0.261 | 839 | 0 | 0.025, 68 | 0.099, 16 |
| `1.4.110.35+60` | state | middle | 0.398 | 907 | 0 | 0.111, 17 | 0.270, 6 |
| `15.4.183.66` | free | on the sign | 0.000 | 1,100 | 3 | 0.041, 18 | |
| `15.4.183.66` | free | middle | 0.000 | 1,100 | 21 | 0.324, 2 | |
| `15.4.183.66` | state | on the sign | 0.277 | 1,100 | 20 | 0.077, 5 | 0.300, 2 |
| `15.4.183.66` | state | middle | 0.471 | 1,100 | 43 | 0.775, 1 | 0.997, 1 |
| `5.3.19.86` (line 5) | free | on the sign | 0.059 | 984 | 0 | 0.168, 6 | |
| `5.3.19.86` | free | middle | 0.066 | 996 | 0 | 0.293, 3 | |
| `5.3.19.86` | state | on the sign | 0.492 | 922 | 0 | 0.436, 2 | 0.557, 1 |
| `5.3.19.86` | state | middle | 0.605 | 943 | 0 | 0.464, 2 | 0.825, 1 |
| `5.4.9.65` (by a sign) | free | on the sign | 0.000 | 410 | 0 | 0.000, 189 | |
| `5.4.9.65` | free | middle | 0.004 | 446 | 0 | 0.007, 26 | |
| `5.4.9.65` | state | on the sign | 0.005 | 407 | 0 | 0.000, 119 | 0.009, 13 |
| `5.4.9.65` | state | middle | 0.525 | 666 | 0 | 0.046, 7 | 0.271, 2 |

The true procedure writes in all 16 texts 1,100 words of 1,100.

**What it says about the sieves.**

- **Coverage (I314, I317):** the true procedure writes its text entirely, other procedures at most 37 to 91 %; only `15.4.183.66` has among the seeds twins that also write everything. On the manuscript the same four procedures write 722, 460, 327 and 951 words of 1,135 (64 %, 41 %, 29 % and 84 %; the column "ceiling" in `data/results/2026-11-14_dial_quarters/dial_quarters_keys_run.txt`, every word from a free position). But in the batch of 13 Nov the most, 0.998 of the words of the manuscript, is written by a procedure whose letters the reader distinguishes under 0.5 (`2026-11-13_dial_sieve/dial_sweep_run.txt`, I314), so coverage alone does not separate the manuscript from the family; the "ne" in I314 rests on coverage together with the distinguishability of letters (words in rows at least 0.7 and distinguishable letters at least 0.5; on the manuscript no procedure fulfilled that). Distinguishability is a property of the procedure and the wheel, not of the text: `1.4.110.35+60` and `15.4.183.66` have 0.94, `5.3.19.86` 0.76, `5.4.9.65` 0.32. On the planted texts the true procedure fulfils that condition in 12 texts of 16 (all texts of the first three procedures) and in 10 of them 98 to 100 of 100 other seeds fulfil it too; for two texts written by `1.4.110.35+60` with a free copy only the true procedure. It does not fulfil it in four texts written by `5.4.9.65`, which has no distinguishable letters; there the sieve by its definition stays silent. The "ne" in I314 therefore passed the check for procedures with distinguishable letters: a text written by such a procedure would be recognised by the sieve of 13 Nov. Mind the other direction: a false procedure writes up to 91 % of a foreign text of the same family, so 84 % on the manuscript does not say that the manuscript would be close to the family.
- **Reading in one way (I314, I315, I318):** with a free copy of the sign the own reader reads 0 to 32 % of words in one way. The manuscript had under the same procedures 38 %, 29 % and 5 % (13 Nov, `dial_sweep.py readings`), so the same as the planted texts. This condition distinguishes nothing and the true procedure would not fulfil it; the sentence "no procedure writes the words and at the same time can be read" is a property of the family, not a finding about the manuscript.
- **The family is readable only with a state.** When the copy is given by the quarter, the reader knows the quarter and the mark is placed on the middle of a sign, `15.4.183.66` reads 99.7 % of words in one way and the program from line 5 82.5 %. But in the given quarter 47 % and 60 % of letters have no piece. It is an exchange: either the procedure writes every letter and the reading is ambiguous, or the reading is unambiguous and half of the letters cannot be written. A condition that the true cipher of this family must fulfil and that can be verified on the wheel without text: in every quarter every letter has its own piece and no two letters the same one.
- **The quarter as a state (I322):** on the marked words the true procedure has z +13.4 to +18.5 (`next`) and +7.7 to +15.8 (`set`). For three procedures of four all 12 false procedures see the state too (medians +10.9 to +19.8 and +6.5 to +11.1); for the text written by one sign (`5.4.9.65`) only 1 to 7 of 12 (medians +1.4 to +3.4). On the manuscript the best of 1,159 procedures had +2.09 and the median −0.38. I322 thereby stops being weak for the quarter: a state of the quarter changed at benches would be seen by the test even with a false procedure, except for procedures by one sign, where only the true one would see it.
- **A letter in a bench (I323):** the shown letter has a share of at most 0.0012 (the best or almost the best of 4,080 assignments) in 35 of 64 cases and at most 0.01 in 48 (a case = procedure, copy, mark, disc and the form "start of the rest" or "whole rest"; all are in the table of the printout). It has no strength for ring 3 of the procedure `5.4.9.65` (share 1.0: the piece after the letter of that disc does not depend on its position) and weak for ring 4 of the procedure `1.4.110.35+60` in the form "start" (0.04 to 0.12). On the manuscript the smallest share of 2,318 pairs was 0.019. I323 thereby stops being weak where the test has strength.

**Limits.** Four procedures, one draw of text per combination (`--draw 0`). Letters without a language; for a cracker with a key the text would have to carry a language. Words of 2 to 4 letters are the choice of the wheel agent (RemoteFox 10 Nov: "i would rather expect 2-4"). The planted texts do not look like the book (`da asd okeeol daros d kar of o kar`): that is I295 and the probe of 13 Nov, not an error of the text. Benches are represented in the text only by a flag (a marked word) and a shown letter, not by an extra sign.

**Commands** (from `data/`, `D=results/2026-11-14_dial_plant`): `PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_plant.py run --key <key> --copies <free|state> --on <sign|middle> > $D/dial_plant_<copy>_<mark>_<key>_run.txt` for the keys `1.4.110.35+60`, `15.4.183.66`, `5.3.19.86`, `5.4.9.65`; `… dial_plant.py table $D/dial_plant_*_*_*_run.txt > $D/dial_plant_table_run.txt`.
