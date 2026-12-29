# 2026-11-05 h2_tworot

```toml
name = "h2_tworot"
date = 2026-11-05
what = "H2 of the agent (write-up kolo_pouziti_2026-11-04, section 2): the f66r column turns ring 1 against the row; the blocks with the word that stands in ring 1 (`saly`: l. 12, 13; `saiin`: l. 25, 26) describe the drawn position. Reading f66r back by lines under two turns `1|2|34q` (pair 1 = ring 1 against the row only as drawn or ± a quadrant)."
question = "Does the reading of f66r on the lines of the blocks `saly` and `saiin` choose pair 1 as drawn more often than on other lines?"
measure = "The lines of f66r (his reading from the paper) as sections of the straightener (quick), a setting per line, a key for the page; lines under 3 words read undetermined. h2 = how many of the four H2 lines choose pair 1 as drawn; next to it colops.statistic over the value of pair 1 (abs, rel+o)."
null = "h2: four determined lines drawn at random (5,000); abs, rel+o: the column dealt among the lines (2,000). Freedom: the same program on words dealt among the lines and on units dealt among the words (h2_null53)."
control = "A plant from Latin written by the best program line by line with pair 1 as drawn on the H2 lines and a quadrant elsewhere, against pair 1 drawn per line, 2 draws. Without registration (a probe of the write-up)."
script = "scripts/analysis/f66r/h2_tworot.py"
commit = "0fc39d33"
verdict = "nothing (check passed); weak, the reading of f66r rests on freedom"
result = "Check: the H2 plant 4 of 4, p 0.0002 in both draws, pair 1 back 32 of 32; the drawn pair 1 h2 3/4 and 1/4 (p 0.25 and 0.70). f66r, the 24 programs with the highest coverage of all whose book depends on pair 1: the best `q1+find4+thread1+unit^1.2.34q` h2 2/4 (p 0.046), four programs `q1+opposite…sign` 2/2 (p 0.107, one reading), the rest nothing; one p ≈ 0.05 of 24 is expected by chance. The reading of f66r 0.29 to 0.55 of words. A null with the same freedom at `q3+find4+thread1+sign`: f66r 0.526, words dealt among the lines 0.467 to 0.474, units dealt among the words 0.523 to 0.551; one turn 0.429 / 0.411 to 0.463 / 0.488 to 0.505."
facts = []
files = ["h2_tworot_run.txt", "h2_null53_run.txt"]
data_in_git = true
filled = "by hand (wheel agent, 5 Nov 2026)"
```

**What was done.** H2 from the conversation with RemoteFox of 4 Nov (his three parts, bottom of f66r): "word above sign" in the f66r column is an instruction how to lay ring 1 against the row; `saiin` lies in ring 1 above 172, `saly` above `l d`, and both pairs describe the drawn position. Two turns (`two_turns.py`, I276) can do that as `1|2|34q`.

**Result:** The check passed (the true pair 1 is returned whole by the straightener), on f66r H2 nothing: one p ≈ 0.05 of 24 programs. Why it is weak is shown by the null with the same freedom: two turns read f66r at 53 %, but so does a text with the units scattered inside the words; the reading does not stand on the structure of words, it is more tables. The words on their own lines give 0.05 more against the dealt ones, that is the local vocabulary of the line (babble).

**Limits:** only `1|2|34q`, 24 programs of up to two steps, the quick straightener, without scribe errors in the plant; H2 tests only four lines, because only two words of the column stand in ring 1 literally.

**Files:** `h2_tworot_run.txt` (try, the rows `C` of the check, `R` programs with pair 1 by lines), `h2_null53_run.txt`; scripts `scripts/analysis/f66r/h2_tworot.py`, `scripts/analysis/f66r/h2_null53.py`.
