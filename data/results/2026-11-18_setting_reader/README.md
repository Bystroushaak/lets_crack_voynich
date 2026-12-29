# 2026-11-18 setting_reader

```toml
name = "setting_reader"
date = 2026-11-18
what = "Is the wheel set anew for a line? A reader with a hidden turn of the wheel that is shared by lines of one label"
question = "When the wheel is turned over at the start of a line or a page, one table across all pages does not read the text, even if the shape of the cipher were right. Is the text read when each label (the first sign of a line, the page) gets its own turn of the table by 0 to 16 places?"
measure = "A hidden chain of letters and a table [place][symbol] from move_reader (scheme `core`), for each label a hidden turn summed in learning (EM, six starts). Log2 likelihood of the text per symbol against the same table without a turn."
null = "Labels dealt among lines anew (two draws); the words of a line in another order; and instead of 17 turns 17 dealt orders of the rows of the table (`mixed`): lines of one label that only write other words gain the same from it, a turned wheel does not."
control = "Latin outside the model written with a secret turn for each label of the text. tests/analysis/test_setting_reader.py"
script = "scripts/analysis/slovo/setting_reader.py"
commit = "see git log"
verdict = "no: the marks of the lines sort (true marks above dealt +0.040 and +0.087 bit per symbol), but dealt orders of the rows of the table give the same as a turn (−0.009 and −0.005; for planted Latin the turn is higher by +0.31) and the order of words under that does not carry language"
result = "Reader of letters, first sign of a line / page: true labels over dealt +0.040 / +0.087, turn over dealt orders of the rows of the table −0.009 / −0.005, over words in another order +0.019 / −0.000; planted Latin turn over dealt orders +0.310 / +0.307, letters back 0.989 / 0.986."
facts = ["I340"]
files = ["setting_reader_first_core_run.txt", "setting_reader_page_core_run.txt", "setting_reader_first_core_mixed_run.txt", "setting_reader_page_core_mixed_run.txt"]
data_in_git = true
filled = "by hand (write-up, 19 Nov 2026)"
```

**Question.** RemoteFox 10 Nov 2026 about a sign glued to the start of a line: "a letter is really some setting that tells you to turn the wheels to this … it is often at the start of a paragraph and if i were doing it, i would make a setting exactly there"; 11 Nov about f66r: "probably changes the setting after every line". That the setting is a turn of the whole table by a number of places was added by the agent.

**Verdict: ne.** Eight pages (four of his reading, four ZL), scheme `core`, 3,820 symbols, 46 kinds, Latin, reader of letters (`_mixed_run.txt`):

| label | text | the turn gives | true labels over dealt | the turn over dealt orders of rows | over words in another order | letters back |
|---|---|---|---|---|---|---|
| first sign of a line (14) | planted Latin | +0.480 | +0.484 | +0.310 | +0.403 | 0.989 (with dealt labels 0.07 and 0.08) |
| | manuscript | +0.035 | +0.040 | −0.009 | +0.019 | |
| page (8) | planted Latin | +0.438 | +0.452 | +0.307 | +0.368 | 0.986 (0.12 and 0.09) |
| | manuscript | +0.074 | +0.087 | −0.005 | −0.000 | |

- The check passed: the secret turns are all found (except for a common shift, which changes nothing) and with dealt labels nothing is found.
- The manuscript: labels carry something, but 17 random orders of the rows of the table serve it equally. It is a sorting of lines by vocabulary, not a turned wheel: for pages f111r and f76r get the same turn; for the first sign `d`, `q`, `s`, `o`, `y` have one in common and only `p`, `t`, `k`, `sh`, `ch`, `l` another, i.e. mainly the starts of paragraphs (I321).
- The order of words in a line carries no language under it (for pages 0.000).

**Limits.**
- The reader of moves (`one disc`) with a turn did not pass the check (letters back 0.09 and 0.16; `setting_reader_{first,page}_core_run.txt`), nothing follows from it about the manuscript.
- The label `line` (each line alone) and schemes with two symbols not run.
- The alphabet on the row in order, Latin, four of eight pages ZL.

**Commands** (from `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/setting_reader.py run --labels first --scheme core --restarts 6 --readers letters
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/setting_reader.py run --labels page --scheme core --restarts 6 --readers letters
```
