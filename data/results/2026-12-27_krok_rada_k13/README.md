# Step k = 13 along the row between neighbouring words under a joint seam-and-line null: no

```toml
date = "2026-12-27"
name = "krok_rada_k13"
family = ""
what = "Tested theory krok_rada_k13 (the wheel moves 13 places along the row between words) on the first units of adjacent words against a null that holds BOTH the seam and the line, with planted-step controls."
question = "Does the direct first-unit step d = 13 along the row of seventeen between neighbouring words beat a null that holds the seam (last unit -> next first unit, word first/own-last coupling) and the line (sequence of last units, piece boundaries, positions), with a planted-step control?"
measure = "Weighted share of step d = (place(first_next) - place(first_prev)) mod 17 among adjacent word pairs inside a piece of writing (line or part of a line) whose both first units stand on the row: 31,801 pairs pooled (9,476 / 10,408 / 11,917 in hands 1 / 2 / 3); primary statistic share[13], z = (obs - null mean)/null sd, one-sided p, effect in bits log2(obs/null mean); all k = 0..16 printed."
null = "Primary joint null D (2000 draws): last-unit sequence, piece boundaries, page/hand and slot positions held fixed; the first-unit category of every slot is redrawn from the empirical Q_h(cat | prev_last, own_last) of the same text (hierarchical smoothing alpha = 0.5, beta = 5; 17 places + OFF). This holds the seam, the word-level first/own-last coupling and the line structure and breaks only the residual relation between consecutive first units. Comparison nulls as in I146: (a) words dealt in a piece, (b) dealt in (page, prev_last, own_last), (c) dealt in (page, position); plus 200 uniform permutations of the 17 row place labels."
control = "Planted step k = 13 on the manuscript's own pieces/words at F = 0.10 and F = 0.20 recovered before the manuscript was read: z_D(13) +4.54 and +7.25, best k = 13 both times; negatives k = 5 at F = 0.20 (z_D(13) -0.08, z_D(5) +6.30, best 5) and shuffled-step F = 0.15 (z_D(13) +0.23, best 9, z 0.90) did not flag 13. Control gate PASS. Shuffled-row control of the manuscript: observed share[13] 3.750 % against shuffled 4.585 % +- 2.728 % (z -0.31, p 0.587)."
script = "data/results/2026-12-27_krok_rada_k13/krok_rada_k13.py"
verdict = "no"
result = "Control gate passed, but the direct step 13 does not beat the joint seam-and-line null: pooled share[13] 3.750 % against null D 2.732 % +- 1.563 % (z_D 0.65, p 0.208, 0.457 bits; hands z_D 0.53 / 0.42 / 0.22, all small positive excesses), z against null (b) 2.26, against (a) 4.58 and (c) 3.31, shuffled-row z -0.31; the pre-registered verdict is no."
facts = []
scripts = ["data/results/2026-12-27_krok_rada_k13/krok_rada_k13.py"]
files = ["data/results/2026-12-27_krok_rada_k13/krok_rada_k13_run.txt"]
data_in_git = true
```

## What was asked and why

Theory `krok_rada_k13` (teorie.toml): "Between words the wheel moves by 13 places along the row (a hidden
position takes it in all hands)." Its note says: "Under a null that holds the seam and the line, not measured."
I146 (2026-10-21_seam_row_step) tested the direct step +1 against three one-sided nulls, and its hidden-position
HMM picked k = 13 in all hands over a free model (+0.0158 bits/word, z 14.7 / 17.9, standing hand 2), but the
FAKTA kontrola says the seam/line nulls tear the line in the hidden position, so k = 13 stayed undecided.
This brick tests the direct first-unit step d = 13 with a null that holds both the seam and the line.

## Data, measure, null, control (frozen in `prereg.json` before the run)

- Data: `box.sources` via `sources.using("remotefox", "canon").pages(hands=h, layers=("noise", "letters",
  "standing"))`, same standing form and pieces as I146; f57v skipped; extra line-start sign removed when it is
  the first unit. Hand 1: 1,985 pieces / 11,461 words / 9,476 pairs; hand 2: 1,393 / 11,801 / 10,408; hand 3:
  1,209 / 13,126 / 11,917; pooled 31,801 pairs. Mean on-row weight per word 0.487 / 0.483 / 0.485; observed
  weighted on-row pair rate 0.230 against null D 0.250.
- Measure: weighted share of d = (place(first_next) - place(first_prev)) mod 17 among adjacent pairs on the row.
  A first unit with several readings counts each reading with weight 1/n; first unit of the canonical reading
  gives the row place (o0 l1 d2 r3 v4 x5 k6 m7 f/p8 169=9 t10 170=12 171=13 y14 e15 172=16).
- Null D (primary, 2000 draws): the sequence of last units, piece boundaries, page/hand and position of every
  slot are held fixed; each slot's first-unit category is redrawn from the empirical Q_h(cat | prev_last,
  own_last) of the same text (weighted counts; hierarchical add-alpha 0.5 global then add-beta 5 from the
  prev_last level to the cell; 17 places + OFF). It holds the seam P(first_next | last_prev), the word-level
  first/own-last coupling and the line structure; it breaks only the residual relation between consecutive first
  units. Contexts per hand: 416 / 340 / 406.
- Comparison nulls: (a) words dealt inside a piece, (b) words dealt inside (page, prev_last, own_last), (c)
  words dealt inside (page, position in piece), 2000 draws each; shuffled-row control: 200 uniform permutations
  of the 17 place labels applied to both sides' profiles.

## Controls (run before the manuscript verdict, 400 draws of null D per plant)

| plant | F | k | obs share[13] | null D mean | z_D(13) | bits | z_D(5) | best k | z best |
|---|---|---|---|---|---|---|---|---|---|
| plant_k13_F0.10 | 0.10 | 13 | 11.956 % | 4.001 % | +4.54 | 1.579 | 0.38 | 13 | 4.54 |
| plant_k13_F0.20 | 0.20 | 13 | 18.604 % | 4.784 % | +7.25 | 1.959 | -0.16 | 13 | 7.25 |
| neg_k5_F0.20 | 0.20 | 5 | 3.327 % | 3.464 % | -0.08 | -0.058 | +6.30 | 5 | 6.30 |
| neg_shuffled_step_F0.15 | 0.15 | random != 13 | 3.370 % | 3.020 % | +0.23 | 0.158 | 0.69 | 9 | 0.90 |

**CONTROL GATE: PASS.** The test recovers a planted k = 13 step (unique best k at both strengths) and does not
flag 13 for a k = 5 plant or for random steps. Shuffled-row control (pooled manuscript): observed share[13]
3.750 % against shuffled-row mean 4.585 % +- 2.728 % (z_row -0.31, p_row 0.587): the observed share is not above
what a random relabelling of the 17 row places gives.

## Manuscript result (2000 draws per null)

| unit | pairs | obs share[13] | null D share[13] | z_D(13) | p | bits | z_a(13) | z_b(13) | z_c(13) |
|---|---|---|---|---|---|---|---|---|---|
| hand 1 | 9,476 | 6.259 % | 4.479 % +- 3.371 % | 0.53 | 0.2404 | 0.483 | 6.56 | 1.37 | 4.01 |
| hand 2 | 10,408 | 3.156 % | 2.111 % +- 2.514 % | 0.42 | 0.1994 | 0.580 | 1.13 | 1.56 | 1.02 |
| hand 3 | 11,917 | 2.251 % | 1.864 % +- 1.787 % | 0.22 | 0.2729 | 0.272 | 0.11 | 0.89 | 0.41 |
| **pooled** | **31,801** | **3.750 %** | **2.732 % +- 1.563 %** | **0.65** | **0.2079** | **0.457** | **4.58** | **2.26** | **3.31** |

- Pooled excess of step 13 over null D: +1.018 percentage points (0.457 bits). All three hands have a positive
  excess (obs > null D mean) but none reaches z_D >= 2; the pre-registered rule required pooled z_D >= 3, at
  least two hands z_D >= 2, z >= 3 against each of (a), (b), (c) and z_row >= 3. **VERDICT: no.**
- Against the one-sided nulls: step 13 is above the weak piece-deal null (a) (z 4.58) and the line-place null
  (c) (z 3.31), but not above the seam-holding null (b) (z 2.26) nor above the joint null D (z 0.65) nor the
  shuffled-row distribution (z -0.31). This is consistent with I146's warning that the hidden-position k = 13
  lead does not survive a null that holds the seam and the line.
- Other steps in the pooled table (for the record; not pre-registered findings): step 5 is 4.32 % against
  (a) 2.91 % (z 8.54), (b) 3.81 % (z 3.02), (c) 2.72 % (z 9.82), null D 3.09 % (z_D 0.68); step 9 is 4.32 %
  against (b) 3.52 % (z 4.71), D 2.87 % (z_D 0.91); step 1 is 5.43 % against (a) 4.85 % (z 2.77). These are
  multiple-comparison leads for challenger bricks, not results.
- Null D itself is noisy: its per-draw share[13] has sd 1.563 percentage points (pooled), because many
  (prev_last, own_last) contexts are near-deterministic, so a context-level redraw moves many slots at once; it
  also gives step 0 a higher share than observed (36.71 % vs 30.75 %, z_D -0.93). The pre-registered null is
  therefore conservative and has low power for an effect of about 1 percentage point: the +1.02 pp excess is
  0.65 sd. The plants only prove power for large planted effects (F = 0.10 gives ~8 pp excess; z +4.54).

## Limits and what would show this was done wrong

- The direct statistic uses only pairs whose first units stand on the row (weighted on-row pair rate 0.230);
  words starting off the row (q, ch, sh, family a, benches, ...) are outside it.
- Null D's high variance and step-0 mismatch mean a small step-13 effect (~1 pp) is not detectable with this
  power; the verdict "no" means "not shown above the joint seam-and-line null", not "ruled out by an exact
  high-power test". A lower-variance exact/analytic expectation null (seam table x word first-last coupling) or
  a Rao-Blackwellised conditional permutation is the needed challenger (child brief W6.K13.CHAL.DNULL).
- The result is conditional on the canonical r/s reading (`rs_hook` not run here), the REVA/ZL/IT transcription
  (not varied here; W7.K13.READINGS), and the `standing` layer form (W2.K13.ADJ.FORMS).
- What would show it was done wrong: a code or population mismatch against I146 (words/pieces/pairs), the
  planted controls failing (they passed), or the shuffled-row control flagging 13 (it did not).
- No code in this brick reran the old hidden-position HMM as new; the old I146 numbers are quoted from the
  fact row, not recomputed here.

## Files and commands

- Script: `data/results/2026-12-27_krok_rada_k13/krok_rada_k13.py`
- Output: `data/results/2026-12-27_krok_rada_k13/krok_rada_k13_run.txt` (contains the full tables and JSON)
- Preregistration: `voynich-ledger/logs/W2.K13.01/prereg.json`
- Run (from `data/`):

```
PYTHONPATH=../scripts ../.venv/bin/python3 results/2026-12-27_krok_rada_k13/krok_rada_k13.py --draws 2000 --controls-draws 400 --shuffle-rows 200 > results/2026-12-27_krok_rada_k13/krok_rada_k13_run.txt
```
