# 2026-11-02 short_programs

```toml
name = "short_programs"
date = 2026-11-02
what = "Gate of short programs over f58r before the pool: a primitive program encrypts Latin, returns it backwards and the cracker finds it in the space of 1,519 programs as the first; unit test of the cracker on 22 plants"
question = "Do the composition, the VM2 reading and the straightener return the text and pick out its program from the space, and do they fail with the step switched off and on pieces without order?"
measure = "Round trip: share of letters back under the true settings (exactly; except for signs that write the same piece). Blind: setting and letters back from the straightener. Space: order by gain_order (bits of the path across the page minus the same on pieces dealt among the read words)."
null = "Pieces of the plant dealt among the read words, the same program and code; alongside atoms of the paragraph and whole words."
control = "This is a check. Plant: Latin latin_bacon_secretum_secretorum left out of the models, shape of f58r, three settings of different turns, favourable choice; second round 4 % errors and F 0.1."
script = "scripts/bruteforcers/short_programs/gate.py"
commit = "a3679cce"
verdict = "no (gate FAILED; replaced by a practical test)"
result = "The gate did not pass: blind 0.927 letters come back and the settings fit, but the program of the gate is 4th of 14 fully computed in the space (gain_order 610 against 660 for the twin q2+thread4+sign). The order of programs by gain_order therefore does not pick the true program; it was replaced by a practical test (2026-11-03_short_programs_walks). Unit test of the cracker: 15 of 22 plants stable."
facts = ["I260"]
files = ["gate_run_after_repair.txt", "unit_test_run.txt", "unit_test_run_before_repair.txt", "gate_run.txt", "gate_cheap_stages.json"]
data_in_git = true
filled = "by hand (agent blind_v2, 2 and 3 Nov 2026)"
```

**What was done.** `q1+next2+thread4+item` (the sign at 2 in quadrant 1 → the same sign in the next quadrant → copy from 4; in the list as `q2+thread4+item`, the same codebook) wrote Latin under three settings of paragraphs. The whole space (1,519 programs, gap rule `letter`) went through a cascade: flat reading, quick straightener, full score with nulls only for the best. So not every program had the full score. The printout `gate_run_after_repair.txt` is over the straightener after the repair (key over pieces, ties summed, `exact`, two independent attempts; README of the cracker, "Unit test").

**Result** (`gate_run_after_repair.txt`):

| what | number |
|---|---|
| blind, program given | settings [0, 190, 199] = true, 0.927 letters back, C −3.639 |
| order by gain_order | the program of the gate 4th of 14 fully computed, 610 against 660; above it `q2+thread4+sign` (660), `q2+thread4+bench2+sign` (652), `any+next2+thread4+item` (648) |
| pieces of the plant without order | 69 against 610 |
| verdict of the printout | gate FAILED |

**Unit test** (`unit_test_run.txt`, before the repair `unit_test_run_before_repair.txt`; 3 starts per plant, stable = worst start ≥ 0.9): stable 15 of 22 (before the repair 2 of 22); favourable 5 of 5, strict 2 of 2, other programs 3 of 3, valid ones of the program of the gate 5 of 10; others `search` 2, `limit` 2, `ceiling` 3. It is a test of the cracker, it says nothing about the manuscript.

**Limits.** The order among twins (programs that write almost the same pieces on the plant) is variance: on the same wheel it was once 1st, once 2nd depending on the seed (`gate_run_wheel_s*.txt`, not versioned). `any` has an inflated gain_order after the repair (key only over `pairs`), it does not give a candidate. The manuscript was not measured here. Hence before the pool the question is not "is the true program first" but "is the planted text legible in what the cracker shows" (`practical.py`).

**Files.** `gate_run_after_repair.txt` (gate after the repair), `unit_test_run.txt`, `unit_test_run_before_repair.txt`, `gate_run.txt` (gate before the repair of the straightener, old space of 1,388 programs), `gate_cheap_stages.json`. Script `scripts/bruteforcers/short_programs/gate.py`, `unit_test.py`. Program: [README of the cracker](../../../scripts/bruteforcers/short_programs/README.md).
