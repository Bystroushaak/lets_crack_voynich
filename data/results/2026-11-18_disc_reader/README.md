# 2026-11-18 disc_reader

```toml
name = "disc_reader"
date = 2026-11-18
what = "Two discs set by letters alternately: a reader for such a cipher, tried on the text"
question = "When letters are set alternately by two discs and a disc stays where its previous letter left it, a piece of a word depends on the difference between the letter and the letter one before last. Does the order of words in a line carry a language under such a reading?"
measure = "A word cut into units and symbols as in move_reader (schemes `core`, `front,ending`). A hidden chain of letters in 17 classes with a Latin bigram, a table [shift][symbol] learned by EM from six random starts, shift = the difference between the letter and the letter one before last. Log2 likelihood of the text per symbol, beside it the one-disc reader and the letter reader from move_reader on the same lines."
null = "The words of each line in another order (three draws), learned anew by the same code. Plus two texts drawn from the chain of symbols of the manuscript itself."
control = "Latin outside the model written by two discs and by one disc, the same lines and kinds of symbols as the text. tests/analysis/test_disc_reader.py"
script = "scripts/analysis/slovo/disc_reader.py"
commit = "see git log"
verdict = "no: the manuscript has under the two-disc reader +0.021 and +0.022 bit per symbol, a text drawn only from its own chain of symbols +0.018 to +0.034; planted Latin +0.50 and +0.54"
result = "Bits per symbol over words of a line in another order, two-disc reader: the manuscript +0.021 (`core`) and +0.022 (`front,ending`), a text from the chain of its symbols +0.018 to +0.034, planted Latin +0.501 and +0.540 (letters back 0.984 and 0.993)."
facts = ["I339"]
files = ["disc_reader_core_run.txt", "disc_reader_front_ending_run.txt"]
data_in_git = true
filled = "by hand (write-up, 18 Nov 2026)"
```

**Question.** RemoteFox 18 Nov 2026 (the wheel agent's chat): "you also have to take into account that cleartext is still somehow creeping in there, so some rotation has to be done per letter"; 10 Nov: "you set something … to the letter you want to encipher"; the drawing at the bottom of f66r has two discs on a standing part. The reader of shifts from `2026-11-18_move_reader` reads one disc (symbol = the difference between the letter and the letter before it). Here two: letters set the discs alternately, so symbol = the difference between the letter and the letter one before last. That the discs alternate strictly and that a line begins with both at zero was added by the agent.

**Verdict: ne.** Eight pages (four of his reading: f66r, f58r, f49v, f85r1; four ZL: f111r, f76r, f80r, f85r2), Latin. Bits per symbol over words of a line in another order:

| scheme | text | two discs | one disc | letters |
|---|---|---|---|---|
| `core` (3,815 symbols, 46 kinds) | Latin written by two discs | +0.501 (letters back 0.98) | +0.015 (0.08) | +0.021 (0.09) |
| | Latin written by one disc | +0.007 (0.08) | +0.489 (0.98) | +0.026 (0.08) |
| | manuscript | +0.021 | +0.049 | +0.030 |
| | text from the chain of the manuscript, two draws | +0.019, +0.020 | +0.053, +0.067 | +0.055, +0.054 |
| `front,ending` (7,638 symbols, 49 + 53 kinds) | Latin written by two discs | +0.540 (0.99) | +0.014 (0.08) | +0.004 (0.09) |
| | Latin written by one disc | +0.005 (0.08) | +0.499 (0.99) | +0.005 (0.07) |
| | manuscript | +0.022 | +0.034 | +0.037 |
| | text from the chain of the manuscript, two draws | +0.018, +0.034 | +0.022, +0.035 | +0.066, +0.061 |

- The check passed in both directions: a cipher of two discs is read only by the two-disc reader, a cipher of one only by the one-disc reader.
- The manuscript has under the two-disc reader a twenty-fifth of what a planted text has, and the same is given by a text in which there is only a link of a symbol to the previous symbol. A cipher of this shape it is not.
- `front,ending` are two letters per word: the front from one disc, the end from the other.

**Limits.**
- The alphabet lies on the row in order (`abcdefghilmnorstu`, 17 classes `box.plaintext.latin17`; a shift and a mirror are the same). Another order is not searched and cannot be searched by climbing: a probe of the same day (outside the repo) on Latin with a secret order: one swapped pair of letters 0.94 to 0.96 letters back, two pairs 0.08 to 0.12.
- Only Latin; three discs, non-strict alternation and a line continuing from the previous one not tried.
- Four of the eight pages are ZL.

**Commands** (from `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/disc_reader.py run --scheme core
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/disc_reader.py run --scheme front,ending
```
