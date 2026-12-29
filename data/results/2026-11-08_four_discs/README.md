# 2026-11-08 four_discs

```toml
name = "four_discs"
date = 2026-11-08
what = "Four turning discs (`1|2|3|4`) and three by three (`1|2|34`, `1|23|4`, `12|3|4`): which word goes from one reading position on each disc, a solver of the moves of the discs between words (free mode and mode step, `box.wheel.moves`), f66r l. 5 and 13 word by word, a division of the unwritable words into words of the book, the gate `ch|` on plants"
question = "How do the discs turn between words so that the text writes the same step one line lower as well? Does the solver recognize from the choice `chedaiin`/`chety` at the words `ch-` that r3 has turned?"
measure = "A word from one position (every disc one reading position, cuts wlr, one piece from an item per position); moves of the discs per line; in the gate the share of the pairs of `ch-` words without a move of r3 and the changed choice of the item"
null = "Words dealt among the lines of the page and the arcs turned by word types (l. 5 only one finished draw, hence an upper bound without a null); a plant written freely"
control = "A plant in the layout of f66r (~4 % errors, counts of pieces as the manuscript): the true step 53/53, another disc 35, another angle 32; a plant written freely 12 / 11 / 12 of 27. The free mode does not reconstruct the true moves (17 moves at 47 boundaries, 9 true)"
script = "scripts/analysis/kolo/four_discs.py (data, walk, plant, gate, breaks, probe), module scripts/box/wheel/moves.py"
commit = "d77bb7b6"
verdict = "no"
result = "Under 1|2|3|4 f66r goes from one position at 283/287 words and f58r at 367/373; of 10 unwritable ones 5 fall apart into words of the book (chckhedy, ykechod, yshealkair, yroleeey, dolarshydor), what remains is sholfosdaiin, shekeefy, toleeshal, olseem, ytaipom. f66r l. 5: six words from one setting, a single move disc 3 before okedy (an upper bound, without a null); l. 13 at the level of the nulls. The gate ch| no: on 32 lines P2 (the planted choice changes at 42 % of pairs) the solver changes it at 1 %, P3 at 2 %; the text does not carry the choice chedaiin/chety"
facts = []
data_in_git = true
filled = "by hand (controller, 8 Nov 2026, from the report of the four-discs subagent; write to FAKTA only after the loop)"
```

Four turning discs (`1|2|3|4`, RemoteFox 8 Nov: "well, then we'll just have to assume that all 4 rotate. or three."), the tool `box.wheel.moves` and the script `scripts/analysis/kolo/four_discs.py`. Text: f66r his paper transcription (`papir_prepis.txt`), f58r `remotefox/cteni/f58r.txt`, via `box.sources`, the canon with all variants, cuts `wlr`.

**The limit of the free mode.** The free mode does not reconstruct the true moves: on a plant that turned a disc at every word boundary (round robin by a quadrant) it found 17 moves at 47 boundaries and 9 of them were true. Its moves are a lower bound, not a description of the process; the process is tried only by the mode step (`f66r_plant_tool_run.txt`: the true step 53/53, another disc 35, another angle 32; a plant written freely 12 / 11 / 12 of 27).

**f66r l. 5 is an upper bound, without a null.** Under `1|2|3|4` the first six words go from one setting, the single move is disc 3 before `okedy`. The null "words dealt from the page" has only one finished draw of ten (the others over the ceiling of 30 s), so I do not give it as a comparison. Both compositions of `qokeeody` side by side:

| | composition |
|---|---|
| I290 | `qok` (r1 `qokar` left) + `eeody` (r4 `oteeody` right) |
| free mode under `1\|2\|3\|4` | `qok` (r1 `qokar` left) + `eeod` (r3 `okeeod` right) + `y` (r4 `sheky` right) |

**Files.** `f66r_f58r_data_run.txt` (section 1: words from one position under every grouping, what does not go even under four discs and its division into words of the book, cracks of the text, the f66r column), `f66r_paper_walk_line05_run.txt` and `f66r_paper_walk_line13_run.txt` (section 3 with nulls), `f66r_plant_tool_run.txt` (check of the tool), `f66r_plant_gate_run.txt` (the gate `ch|` on plants P1 / P2 / P3).

**The gate `ch|` (Fable 14:0x, Opus 14:11), the result no.** A word with `ch` takes `ch|` from `chedaiin` or `chety` on r3, the others free; plants in the layout of f66r, 32 lines, the measure the free mode ("hold, turn only when you must"). P1 (everything holds per line): r3 0.00 moves per line, pairs of `ch-` words without a move of r3 1.00 (67 pairs). P2 (r3 randomly alternates `chedaiin` / `chety`, the others hold): 0.09 moves per line (all forced), without a move 0.99, the choice changed 0.01 at the planted 0.42 (72 pairs). P3 (everything random): 0.53 moves per line, forced 0.19, without a move 0.96, the choice changed 0.02 at the planted 0.47 (49 pairs). P1 and P2 are not told apart, the measure of r3 at the words `ch-` has no power; according to Opus (14:20) it is a property of the text (the letters `ch` are the same in both items), not of the free mode, it is not run on the manuscript.
