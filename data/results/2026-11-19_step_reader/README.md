# 2026-11-19 step_reader

```toml
name = "step_reader"
date = 2026-11-19
what = "Does the wheel turn after every word by a fixed step? A reader for such a cipher, tried on the text"
question = "When the wheel turns after every word by the same step, whatever the letter, the same word is written at the next place for a different letter and neighbours do not follow on from each other; readers without a step do not read such a text. Is the manuscript read under some step 1 to 16?"
measure = "A hidden chain of letters and a table [place or move][symbol] from move_reader (readers `letters`, `one disc`), the n-th word of a section read by the table turned by n × step; a section is a line or a page; schemes `core` and `front`. For each step its own table (EM, four starts), log2 likelihood per symbol; the best step against step 0."
null = "The words of each line in another order and a text from the chain of symbols of the manuscript, each with its best step (the choice among 17 steps is in the null too)."
control = "Latin outside the model written with a secret step in the lines of the text: the secret step must come out best and return the letters. tests/analysis/test_step_reader.py"
script = "scripts/analysis/slovo/step_reader.py"
commit = "see git log"
verdict = "no: the manuscript has under the best step at most +0.016 bit per symbol above no step (in six cases of eight the best step is 0), a text with the words of a line in another order finds up to +0.020; planted Latin +0.52 to +0.55"
result = "The best step over step 0: the manuscript at most +0.016 bit per symbol (`core`, line, `letters`, step 13), in six of eight cases step 0; words of a line in another order up to +0.020; a text from the chain 0; planted Latin +0.515 to +0.551, the secret step best in eight of eight."
facts = ["I342"]
files = ["step_reader_core_line_run.txt", "step_reader_core_page_run.txt", "step_reader_front_line_run.txt", "step_reader_front_page_run.txt"]
data_in_git = true
filled = "by hand (write-up, 19 Nov 2026)"
```

**Question.** RemoteFox 10 Nov 2026: "my idea is something in the style of after every word i turn this disc by a letter and this one by two, or something like that (a clear pattern that repeats for the whole line), not after every word i turn all the discs randomly". The readers so far had no state, a state given by the previous letter, or by a label of a line.

**Verdict: ne.** Eight pages (four of his reading, four ZL), 3,820 symbols, Latin. "The step gives" = the best step over step 0, bits per symbol; in brackets the best step:

| scheme, section | reader | planted Latin (letters back) | manuscript | words of a line in another order | text from the chain |
|---|---|---|---|---|---|
| `core`, line | `letters` | +0.519, step found (0.988) | +0.016 (13) | +0.020 (3) | 0 (0) |
| | `one disc` | +0.515, step found (0.973) | 0 (0) | +0.006 (15) | 0 (0) |
| `core`, page | `letters` | +0.541, step found (0.992) | 0 (0) | +0.017 (11) | 0 (0) |
| | `one disc` | +0.545, step found (0.979) | 0 (0) | +0.003 (3) | 0 (0) |
| `front`, line | `letters` | +0.544, step found (0.988) | +0.003 (15) | +0.002 (16) | 0 (0) |
| | `one disc` | +0.519, step found (0.971) | 0 (0) | 0 (0) | 0 (0) |
| `front`, page | `letters` | +0.551, step found (0.990) | 0 (0) | +0.004 (5) | 0 (0) |
| | `one disc` | +0.532, step found (0.976) | 0 (0) | 0 (0) | 0 (0) |

- The check is sharp: the secret step comes out best in all eight cases, the second best step is 0.33 to 0.51 bit lower. A reader without a step returns nothing from such a text (a test at the build: 0.08 of letters), so the earlier "ne" of readers without a step said nothing about this shape.
- The manuscript: a step adds nothing.

**Limits.** One symbol per word unit (a step for each of the two discs separately is in the family for the pool); a step in places of the row of 17, the same for the whole text; the alphabet on the row in order; Latin; four of eight pages ZL. A wider space of states (a step together with autokeys and properties of the word): the family `state_sweep`.

**Commands** (from `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/step_reader.py run --scheme core --anew line
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/step_reader.py run --scheme front --anew page
```
