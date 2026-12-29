# 2026-11-06 ring1_splice

```toml
name = "ring1_splice"
date = 2026-11-06
what = "The first piece of a word as the left part of an item of ring 1 cut by a line (RemoteFox 6 Nov, the clue `qokar`), the rest from rings 2–4 on the same line; coverage of the words of f58r by the shapes F1 / F2 / F3, discs 1|2|34, the turn free for every word."
question = "Does this procedure compose (almost) every word of f58r, as \"no filler\" demands, and more than a wheel with shuffled items?"
measure = "the share of the words of f58r that one line (ruler or thread) composes by the shape F1 (ring 1 before the line + 1 piece of ring 3/4), F2 (+ 1–2 pieces of rings 2–4), F3 (1–3 arbitrary pieces of one line)"
null = "a wheel with the items of each ring dealt among its places (the arcs of the places stay)"
control = "a plant of 200 words written by the shape F1 from the pieces of the true wheel"
script = "scripts/analysis/kolo/ring1_splice.py"
verdict = "no for F1 and F2 as the whole composition of a word (without filler); no for a word of 1–3 pieces of one line at a turn of the inner disc common to the line (the check passed)"
result = "F1 composes 24 % of the words of f58r, F2 39 %, F3 88 %; the shuffled wheel gives the same (0.244 / 0.381 / 0.879) and a plant F1 is composed whole on both the true and the shuffled wheel: with the turn free for every word the coverage is a property of the stock of pieces, not of the geometry. Without filler F1 and F2 cannot be the whole composition of a word (61 to 76 % of the words they do not explain); words on `ch-` (68 of 226 not composed) ring 1 does not start with its left part, no item of it starts with `ch`."
facts = ["I282"]
data_in_git = true
```

**Limits.** One draw of the shuffled wheel (by construction the same coverage, 20 draws not run); F1/F2 require at least two pieces, so one-piece words (`ar`, `aiin`, `s`, `al`) fail by definition; the geometry will be told apart only by a turn common to a line (step 2, not built). The printout of the uncomposed words is in the report to the wheel agent. **Files:** `ring1_splice_cover_run.txt`.

## Step 2: the turn of the inner disc common to a line (`line_turn.py`, `line_turn_run.txt`)

Discs `12|34`, the turn of rings 3+4 by a click of the row (68, quadrants among them), the best common one per line; measure = the mean over lines (paragraphs) of the share of words that the turn composes. A word of pieces of one disc fits with every turn; information is carried only by the words across both discs.

**The check passed:** a plant written by one turn per line (a piece of rings 1–2 + a piece of rings 3–4 of the same line) 1.000 against the words dealt among the lines 0.901 (0 of 200) and the shuffled wheels 0.854 (0 of 20).

**f58r: no** for F3 (1–3 pieces of one line) with the turn common to a line: 0.779 against 0.787 (171 of 200 ≥) and 0.774 (6 of 20); by paragraphs 0.693 against 0.701 / 0.683. F2 by lines 0.313 against 0.329 / 0.285, by paragraphs 0.255 against 0.240 (2 of 200) / 0.211 (0 of 20): one cell of eight, three paragraphs, by lines the opposite; a hint, not a finding.

**Limits:** a plant without scribe errors (the margin of the check only +0.10 above the null), one page, turns by clicks of the row, only the layout `12|34`.
