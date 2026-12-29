# 2026-11-04 f66r_colops

```toml
name = "f66r_colops"
date = 2026-11-04
what = "Is the column of signs of f66r a sequence of operations of the wheel (hypotheses of the agent H3/H4: `o` = return to the drawn position, another sign = a fixed step of the beak)? The lines of f66r as sections of the straightener of short programs, a measure without a rule over the settings that the reading chooses."
question = "Do lines with the same sign of the column have the same shift of the setting from the previous line and lines with `o` the same setting, more than with signs dealt among the lines?"
measure = "Lines of f66r (his reading from paper) as sections of the straightener (`straighten`): setting per line, key shared by the page. rel = pairs of lines with the same sign (not `o`) and the same shift of the beak from the previous line (mod 68; across an empty line, `o` and between different cuts and beaks it is not counted); o = pairs of lines with the sign `o` (2, 7, 29) with the same setting; verdict rel+o; alongside abs = the same sign and the same place of the row mod 17."
null = "Signs of the column dealt among the 32 lines of text (empty lines `o` hold the place), 2,000 deals, the same chosen settings; manuscript: share of programs with p <= 0.05 against 5 % (binomial z)."
control = "box.control, registration before the measurement: a plant from Latin written by a program per lines of f66r with the setting driven by the column (`o` = start, an empty line `o` too, another sign a fixed step; search with return, every line loses at most 0.2 letters; only the family of settings where the tables differ between places) against a plant with a random setting per line; plant p <= 0.05 in >= 90 %, negative in <= 10 %; programs q1+below+bench2+unit and q1+below+bench2+item, two draws."
script = "scripts/analysis/f66r/colops.py"
commit = "5859902f"
verdict = "weak (check passed; f66r nothing above chance, the programs do not read the page)"
result = "Check passed: plant 4 of 4 (p 0.0005 to 0.011, median rel+o 3.5 against the null 0.20, back 17 to 26 of 32 settings), negative 0 of 4 (p 0.24 to 1.0). f66r, 121 programs (parts 0 and 13 of 26 of the list of 1,563, quick straightener): rel+o p <= 0.05 for 4 (expected ~6), p <= 0.01 for 3, and those three are one reading under three names (find4, 0.19 words); by the full straightener under other draws the same V and other settings (abs p 0.28, rel+o 0.21): a tie. Median of words read 0.18, at most 0.59."
facts = ["I277"]
files = ["colops_control_run.txt", "colops_control_failed_run.txt", "colops_page_part00_run.txt", "colops_page_part13_run.txt"]
data_in_git = true
filled = "by hand (the wheel agent, 4 Nov 2026)"
```

**What was done.** Write-up `docs/pozorovani/kolo_pouziti_2026-11-04.md`, section 5: two `o` in the column of f66r stand at lines without text, so at least those are instructions, not a setting of the line; the triples of signs end with the seam of the row (`o`, 172). Model without a rule: the same sign = the same step, `o` = the same position. The lines as sections change the reading only in that the setting is chosen per line, not per paragraph.

**Check** (`colops_control_run.txt`, registration `4a4d259b…`, commit `5859902f`): plant driven by the column 4 of 4, negative 0 of 4, passed. The overall verdict of the printout "undecided" is only because the check run has no line of the manuscript. The first registered attempt (`colops_control_failed_run.txt`, `5364e91d`) failed: the plant wanted a different step for each sign and did not find such a sequence; now the signs may share a step and the search goes with return. An older unregistered version gave with the cut `unit` p 0.0005 twice (32 and 29 of 32 settings back), a random plant 0 of 6.

**f66r** (`colops_page_part00_run.txt`, `colops_page_part13_run.txt`, commit `5364e91d`, logic of the measure and reading unchanged against `5859902f`): list = programs of up to two steps through another ring, one quadrant, output item, sign, `unit`, `before`, `after`, `unitbefore`, `unitafter`, whose book differs between settings (1,563); a sample of parts 0 and 13 of 26 (121 programs), quick straightener (`QUICK`). Line `R` = program, V, words read, rel+o, null, p, abs, setting per line.

**Result:** The measure recognises the column when the text carries it, but on f66r in the sample of 121 programs nothing above chance (4 with p <= 0.05, expected ~6); the only candidate (four lines with the sign `d` on one setting) is a tie of the straightener on lines that read 1 to 4 words. Weak.

**Limits:** the programs read f66r from 18 % of words (median), so the setting of a line is often a tie; lines below 3 words read should be undetermined (test A does it, I275, `--min-words 3`). Only programs of up to two steps, one rotatable disc, a sample of 121 of 1,563, quick straightener. The model of operations is a shift (relative); RemoteFox's "I copy where the beak points" is an absolute aim, which the side measure abs measures (p <= 0.05 for 8 of 121). H2 (the column turns ring 1 against the row) on two turns by coverage: nothing (write-up, section 6).

**Files:** `colops_control_run.txt`, `colops_control_failed_run.txt`, `colops_page_part00_run.txt`, `colops_page_part13_run.txt`; script `scripts/analysis/f66r/colops.py`, test `tests/test_f66r_colops.py`.
