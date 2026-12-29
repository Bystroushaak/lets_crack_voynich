# 2026-11-22 round_trip_prefix_short

```toml
name = "round_trip_prefix_short"
date = 2026-11-22
what = "Checks of three forms of \"short word as one piece\" under the rest of the `pair` family of round_trip_prefix: `pairone`, `pairsecond`, `pairgap`"
question = "`pair` (every other letter two pieces) does not write the short words `ol`, `or`, `al`, `chy`. Which form, where a short word stands as one piece, returns planted Latin, so it can be run on the manuscript?"
measure = "Family check: back ≥ 0.95, resolved words of the shape of its pages ≥ 0.95, batteries C and E from ≥ 5 over 10 draws of the null, shuffled text does not stand."
null = "In the battery, line words in a different order (`words`, 10 draws); the same planted text with the words of each page shuffled."
control = "These are the checks themselves: `pairgap` (mark b in the gap → the letter is only piece a) passed, back 0.998, C from +21.2, E from +10.1; `pairone` (back 0.883, E from +4.8) and `pairsecond` (back 0.928) FAILED."
script = "scripts/bruteforcers/short_programs/round_trip_prefix.py"
commit = "see git log"
verdict = "check: only `pairgap` is usable; `pairone` and `pairsecond` have a hole (a one-sign piece is read as the start of a pair) and did not go on the manuscript. `pairgap` on the manuscript: `2026-11-22_envelope_turns_dealt/` (no, ceiling 0.344)"
result = "pairgap back 0.998, C from +21.2, E from +10.1 (passed); pairone back 0.883, C from +14.2, E from +4.8; pairsecond back 0.928, C from +14.8, E from +6.7 (failed)."
facts = ["I362"]
files = ["control_pairgap_run.txt", "control_pairone_run.txt", "control_pairsecond_run.txt"]
data_in_git = true
filled = "by hand (write-up, 23 Nov 2026)"
```

**Question.** Continuation of `pair` on his word from 22 Nov 2026 (wheel agent's chat, ~04:05), on the suggestion to go for the shape with two pieces per letter: "okay, go on, merge the code probably, no?". The three forms of the short word are the agent's axes.

**Verdict (check).** Only `pairgap` passed: a letter whose mark b stands in the gap is only piece a, so the reader can tell where the letter ends. In `pairone` and `pairsecond` a one-sign piece is read as the start of a pair and the reader does not return Latin (back 0.883 and 0.928 against the threshold 0.95).

`pairgap` on the manuscript (90 bases, 18,900 members, best 0.344 of the words of its pages) and against the dealt wheel is in `2026-11-22_envelope_turns_dealt/` and `2026-11-22_pair_readable/`.

**Limits.** Only checks with planted text; this folder says nothing about the manuscript.

**Command** (from `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/round_trip_prefix.py control --branch two.pairgap > results/2026-11-22_round_trip_prefix_short/control_pairgap_run.txt
```
