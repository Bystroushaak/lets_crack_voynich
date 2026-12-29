# 2026-11-19 state_sweep

```toml
name = "state_sweep"
date = 2026-11-19
family = "state_sweep"
what = "Every simple state of the wheel by brute force: the table of the reader turned by what the words before say and by the letter before"
question = "Is the manuscript read when the table for each word is turned by a multiple of some visible property of the words before it (a fixed step, the number of `e`, `i`, signs, a bench, a gallows and its place in the row, the place of the last and first sign in the row, an ending in `y` or `d`, `q`, `a`, a repeated word), from the word before or summed over a line or a page, and at the same time by a hidden multiple of the letter before (0 to 16)?"
measure = "The reader from move_reader: a hidden chain of Latin letters in 17 classes, a table [place][symbol] learned by EM; for a symbol it is turned by hidden × (the letter before) + a multiple × (what the words before say). Schemes `core` and `front`, eight pages (four of his reading, four ZL). 28,322 pieces; log2 likelihood per symbol. A peak is read: a rule that turns the wheel has one multiple that reads and the others not; a rule that only sorts words gains the same under every multiple."
null = "Other multiples of the same rule (the summary); for the confirmation the words of a line in another order and the rows of the table dealt randomly for each turn instead of the turn of the wheel."
control = "Every piece carries its own Latin outside the model written by the same rule in the lines of the text; a piece whose Latin does not come back from at least 0.9 of letters is not judged. It came back in 27,657 pieces of 28,322. tests/analysis/test_state_sweep.py"
script = "scripts/analysis/slovo/state_sweep.py"
commit = "see git log"
verdict = "no: no rule has a sharp peak of one multiple; the largest is +0.029 bit per symbol, a planted rule gives +0.3 to +0.5. What it gains above no rule (at most +0.048) it gains the same under every multiple, so it sorts words. It holds for the alphabet laid onto the row in order."
result = "The peak of one multiple against the others at most +0.029 (`front 15 signs.last.page.13`, 3.9 spreads), +0.022 (`core 15 same.sum.page.4`, 9.6 spreads). Over no rule the most `front 0 one.last.line.*` +0.036 to +0.048 under each of the multiples 1 to 16 (for the multiple 9, +0.047, the Latin did not come back from 0.9 and the piece is not judged) and `core 0 same.sum.page.*` +0.024 to +0.043 under each of 16; likewise `front 0 ends_y.last.line.*` +0.025 to +0.039 and `front 0 last_place.last.line.*` +0.024 to +0.040 (computed from all pieces in the checkpoints, the printout shows only the first 40 rows). Confirmation (6 draws): the first candidate is with the turn worse by 0.020 than without it; the second +0.024 over no turn, of that +0.014 over rows of the table dealt randomly."
facts = ["I358"]
files = ["state_sweep_run.txt", "state_sweep_confirm_run.txt"]
data_in_git = true
filled = "by hand (the wheel agent, 20 Nov 2026)"
```

**Question.** RemoteFox 19 Nov 2026 (the wheel agent's chat): "ugh, look, this is cool and all, but i dont know why we simply dont brute force over all states. like one step, two steps, n steps. then brute force over autokeys on X different variants, last letter, only some signs jump and so on". The family is the first batch: one step and one property at a time, with an autokey on the letter before. The second batch (`state_more`: two discs, two properties, sections by paragraphs, an autokey of only some letters, other cuts of the word) runs separately.

**Source of the text.** Eight pages of the reader (f66r, f58r, f49v, f85r1 his reading; f111r, f76r, f80r, f85r2 prefilled from ZL), a bench read as a gallows.

**How to read the printout.** `state_sweep_run.txt` has two tables. The first: for each rule (scheme, hidden multiple, property, way, section) the best multiple against the other fifteen; "in spreads" is the distance in the spreads of the others. The second: pieces by the gain over "no rule" of the same scheme and hidden multiple. `state_sweep_confirm_run.txt`: the two highest candidates of the first table again, against a text without a turn, with the words of a line in another order and with the rows of the table dealt randomly.

**Result.** There is a sharp peak nowhere. The rules with the highest gain over no rule gain similarly under each of the 16 multiples (the range in the header, no multiple stands out): `one.last.line` distinguishes only the first word of a line from the others, `same.sum.page` counts repeated words. That is a sorting of words into groups with a different table, not a wheel turned by a step. For the second confirmed candidate +0.014 bit remains after dealing the rows of the table, a twentieth of what the planted rule gives.

**Limits.**
- The alphabet lies on the row in order (`abcdefghilmnorstu`); changes of order that are a shift or a multiple the table absorbs, others not. For another order of the alphabet the result says nothing.
- Only schemes `core` and `front`, one symbol per word unit; one property at a time.
- Half of the text is ZL, not his reading.
- The cost of the run: of the order of 400 core-hours.
