# 2026-11-18 move_reader

```toml
name = "move_reader"
date = 2026-11-18
what = "Is a word a move of the wheel? A reader for a cipher with a state, tried on the text"
question = "When a symbol of the text does not mark a letter but a move along the row (the plaintext letter is the place that was reached), or when after a word in `-y` it marks a place and otherwise a move: does the order of words in a line carry a language?"
measure = "A word cut into units (prefix, core, number of `e`, ending; A13, A16), a unit as symbols by a scheme. A hidden chain of letters in 17 classes with a bigram of the language (`box.battery.models`), a table [move or letter][symbol] learned by EM from eight random starts. Log2 likelihood of the text per symbol for the reader `move` (symbol = move), `letter` (symbol = letter) and for schemes with a seam `seam` (after `-y`, `-d` and at the start of a line a place, otherwise a move)."
null = "The words of each line in another order, learned anew by the same code. Plus texts drawn from the chain of symbols of the manuscript itself (`chain`): only the link of a symbol to the previous symbol, nothing else."
control = "Latin outside the model written as the reader reads (moves with homophones; without a state with homophones; by the seam), the same lines and number of symbols as the text; the reader must return the letters. tests/analysis/test_move_reader.py"
script = "scripts/analysis/slovo/move_reader.py"
commit = "see git log"
verdict = "no: the manuscript has under the shift reader a tenth of what planted Latin has, and a text drawn only from the linkage of neighbouring symbols of the manuscript gives the same or more; the mixed reader by seam nothing"
facts = ["I338"]
files = ["move_reader_chain_run.txt", "move_reader_core_by_seam_eight_seam_run.txt", "move_reader_core_his_run.txt", "move_reader_core_eight_both_run.txt", "move_reader_front_eight_run.txt", "move_reader_unit_eight_run.txt", "move_reader_front_by_seam_eight_seam_run.txt", "move_reader_languages_run.txt", "move_reader_core_by_seam_eight_run.txt", "move_reader_front_by_seam_eight_run.txt", "move_reader_core_eight_run.txt"]
data_in_git = true
filled = "by hand (write-up, 18 Nov 2026)"
```

**Question.** RemoteFox about the wheel: "turn the wheel after every sign you write … the sign would tell me by how much". Taken literally: what is written does not say a letter, but by how many places of the row one goes from the previous letter to the next; the plaintext is a running sum along the line. Such a text has no letter frequencies and its neighbouring words do not follow on from each other, so a substitution solver does not read it. An independent review of the same night (a probe outside the repo) showed that a state after every piece is necessary: the manuscript has the same word right after itself as often as after shuffling, open texts almost never.

To that his sentence of 18 Nov about the seam: "well that seam says something rather about quadrants where it is taken from the wheel no? or about the procedure? what you describe sounds like rotation of wheels". The reading "procedure" (the agent's hypothesis): after a word in `-y` or `-d` and at the start of a line the wheel is set anew (symbol = a place of the row), after another ending one continues from the place (symbol = a move). That is the reader `seam`.

**Verdict: ne.** Eight pages (four of his reading: f66r, f58r, f49v, f85r1; four ZL: f111r, f76r, f80r, f85r2), 3,820 symbols, Latin. Bits per symbol over words of a line in another order:

| scheme | symbols | planted Latin by its reader (letters back) | manuscript as a move | manuscript as a letter |
|---|---|---|---|---|
| `core` (core with the number of `e`) | 46 | moves +0.490 (0.98); without a state +0.315 (0.95) | +0.052 | +0.029 |
| `front` (prefix and core) | 49 | moves +0.482 (0.98); without a state +0.306 (0.95) | +0.051 | +0.030 |
| `unit` (core with the number and ending) | 136 | moves not found (0.10); without a state +0.246 (0.83) | +0.032 | +0.038 |
| `front|seam`, reader `seam` | 99 | by the seam +0.369 (0.96) | +0.003 (z 0.9) | |
| `core|seam`, reader `seam` | 102 | by the seam +0.332 (0.95) | +0.004 (z 1.2) | |
| `core`, only his four pages (1,577 symbols) | 36 | moves not found (0.29); without a state +0.273 (0.86) | not judged (+0.025) | +0.014 |

- The manuscript has under the reader of moves about a tenth of what a real cipher of this kind has.
- **A check by a chain** (`move_reader_chain_run.txt`): a text drawn only from the link of a symbol to the previous symbol of the manuscript gives the reader of moves +0.054 to +0.067 and the reader of letters +0.048 to +0.053 (three draws), the manuscript +0.048 and +0.027. What the reader of moves sees on the manuscript is therefore the seam and similar links of the first order, not a cipher with moves. That the reader of moves is above the reader of letters means nothing.
- A mixed reader by the seam: it reads the planted text (0.96 letters), the manuscript does not stand above the null.
- **Languages** (`move_reader_languages_run.txt`, scheme `core`, 27 languages of the battery, three nulls per language): the reader of moves +0.033 (Romansh, Friulian) to +0.055 (Navarrese), Latin +0.043; the reader of letters +0.020 to +0.033. No language stands out; the differences are in the noise of the starts.
- For schemes with a seam label (`front|seam`, `core|seam`) the readers `move` and `letter` come out higher (+0.108 to +0.136 and +0.03 to +0.06). It is an artefact of the label: the label of a word follows from the end of the word before it, so shuffling the words breaks it.

**Check and limits of the tool.**
- About half of the random starts of learning find the planted table entirely (0.96 to 0.98 letters back), the rest end in nothing and nothing lies in between; the best of eight is taken.
- The more symbols for the same text, the worse: at ~45 symbols for 3,820 places the check passes, at ~100 and 136 the clean check of moves no longer does. On his four pages alone (1,577 symbols) the tool is at the edge.
- The alphabet lies on the row in the order of 17 classes `box.plaintext.latin17` (an assumption of the test A of the battery). Another layout of letters on the row the tool does not try.
- Schemes with two symbols per unit (`core,ending`, `front,ending`; 7,640 symbols) did not fit into two and a half hours per run and have no printout; not computed.
- One symbol carries one letter; "every sign has its own step and a word moves the wheel by the sum" could not be learned (a probe outside the repo, the check did not pass), so about that form the result says nothing.
- Three earlier forms of the same experiment did not pass the check and are not in the repo: a hard search of moves (stepwise and annealing), a reader without a language (transitions learned too) and steps by signs.

**Commands** (from `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/move_reader.py run --scheme core
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/move_reader.py run --scheme "front|seam"
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/move_reader.py chain --scheme core --nulls 4
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/move_reader.py languages --scheme core --nulls 3
```
