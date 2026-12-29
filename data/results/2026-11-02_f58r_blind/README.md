# 2026-11-02 f58r_blind

```toml
name = "f58r_blind"
date = 2026-11-02
family = "f58r_blind"
what = "Blind reading of the first paragraph of f58r on VM2: every VM2 program under every setting of the paragraph, 75 period languages, check with a planted text before the pool"
question = "Does any wheel program, set once per paragraph, read f58r.1–15 into a period language better than the same search on the dealt atoms of the paragraph? First: does the search find a planted text and its language?"
measure = "Language gain over the null: log-likelihood ratio of language L against the shared model of 75 languages on the letters read by the best candidates (2 beaks × 17 starts), paragraph minus null; z per language over the family. Bare gain (score of the paragraph minus null under the shared model) alongside."
null = "Atoms of the paragraph (instead of the word with alternatives) dealt among the words, the same code; for a plant its units dealt among the words."
control = "Plants in the shape of the paragraph (Latin and ENHG left out of the models, random program of the first wave, 4 % local errors, F 0.1), negative by a step +3 outside the space; each on 6 programs with the same views around the true one. Prediction in the header of the printouts (box.control) before the measurement."
script = "scripts/bruteforcers/f58r_blind/f58r_blind.py"
scripts = ["scripts/bruteforcers/f58r_blind/f58r_blind.py", "scripts/bruteforcers/f58r_blind/f58r_blind_floor.py", "scripts/bruteforcers/f58r_blind/f58r_blind_power.py"]
commit = "0360dae3"
verdict = "undecided"
result = "Kontrola failed: the Latin plant has the true program 3rd of 6 by language gain (bare gain +2,766 bits, the language not), ENHG 1st of 6, but with Maori and 0.00 letters; the negative passed. The plaintext of the Latin plant alone (193 letters) gives Latin against the shared model only +3.0 bits (lower tail: on 100 windows of 193 letters the median is +31.9, the floor for 10⁴ candidates +62, I258), ENHG +61.6. The manuscript was not read; not to the pool."
facts = []
files = ["f58r_blind_controls_run.txt", "f58r_blind_power_run.txt", "f58r_blind_cost_run.txt", "controls/", "probe/"]
data_in_git = true
filled = "by hand (agent f58r_blind, 2 Nov 2026)"
```

**What was done.** The cracker `scripts/bruteforcers/f58r_blind/` (README there): space (live human space of 61,812 programs, wave 1 without the sign column 864, Program 0 on layer 1 144), setting per paragraph (start 17 × beak 68 [× D2 68], Program 0 start × turn), variant `reset` (cursor back along the line) and `flow`, all readings of a word as a minimal automaton, two-stage search, plants as the text of the job, verdict. Text: his reading of f58r (`box.sources`, sha `470f1744f345`), paragraph 1 = 15 lines, 135 words, 26 with more readings.

**Result (undecided, check failed).** `f58r_blind_controls_run.txt`:

| plant | true program | rank by language gain | language of the winner | bare gain of the true one | letters back |
|---|---|---|---|---|---|
| Latin | human:4640 (12\|34, output ring 1, whole item, beak, step +17 per word, place 16 beak, mark e) | 3 of 6 | manx | +2,766 | 0.00 (at the true setting 0.378) |
| ENHG | human:121200 (12\|34, quadrants per letter, counter-sign glyph, output ring 1, whole item, thread, place 16 beak) | 1 of 6 | Maori | +2,972 | 0.00 (at the true setting 0.590) |
| negative (step +3) | human:5978 with the step +1 rewritten to +3 | – | – | +2,112 | best program 0.03 < 0.15: passed |

Why (`f58r_blind_power_run.txt`):

1. **Bare gain over the null is an agreement of words with wheel pieces, not reading.** Programs with the same views get +2,300 to +3,300 bits on a plant they do not read (neighbours of the true one; for ENHG the neighbour 121212 is above the true one), and +1,644 to +3,385 on the negative (the probe with 20 settings on 1 Nov: +1,534). On the negative the neighbour human:5980 reads 0.24 letters; it passed only because the language gain put it in 5th place.
2. **A bigram in 17 classes hardly distinguishes the language on one paragraph.** The plaintext of the Latin plant alone: Latin +3.0 bits against the shared model on 193 letters (1st of 75); ENHG +61.6 on 161 letters (2nd after `mhg`). The shared model of 75 languages is almost Latin.
3. **Reading back returns only a part of the letters** even for the true program and setting: Latin 0.378 with the scribe / 0.642 without it, ENHG 0.590 / 0.696; under the shared model then Latin −45 bits (28th of 75), ENHG −16.5 (2nd).
4. **The maximum over 34 candidates × 75 languages gives a noise floor of ~+35 bits** (Maori, Hawaiian on wrong starts), more than the ENHG signal at the true start.
5. **Not even "is it a language at all" is distinguished**: the true program of the Latin plant reads the text at 0.695 bits per letter over the uniform model, the null 0.697; the freedom of reading (foreign pieces, repeated items) shapes the chain of letters according to the model.

Plants with whole items of ring 1 moreover do not have the shape of the paragraph: 943 and 779 units against 579 (whole items are longer than the words of f58r; a word carries ~1.2 to 1.4 letters).

**First build of the measure** (`controls/first/`, code before 0360dae3): language as the best path under each language. It also failed: the maximum over the hidden letters of slips rewards a sharp model on anything (composite Vietnamese won every null) and the null has more slips than the read text, so Latin of the true program came out below the null (−109 bits at a bare gain of +2,665).

**Cost** (`f58r_blind_cost_run.txt`, estimate from the probe `probe/`: 26 to 161 s per program on one x86 core, memory at most 253 MB): the whole space 14,581 core-hours, the first wave (cost ≤ 4 for the human space without `1|2|3|4` and `verbose`, wave 1 and Program 0 up to cost 3) 13,409 programs, 431 core-hours, 862 jobs of ~30 min (`data/f58r_blind_w1_jobs.txt`). Program 0 not timed.

**Limits.** Plants only from two programs of the first wave and on 6 programs around the true one, not on the whole wave; profile legacy (`ch` = `ee`, `sh` = bench); the probe of the manuscript (`probe/`) was measured before the fix of the weights of words with more readings, it serves only for time and memory.

**Files.** `f58r_blind_controls_run.txt` (verdict over the plants and the probe), `f58r_blind_power_run.txt` (anatomy of the failed check), `f58r_blind_cost_run.txt`, `controls/` (checkpoints and printouts of the plants over 0360dae3), `controls/first/` (first build of the measure), `probe/` (3 programs of part 0 of the manuscript).
