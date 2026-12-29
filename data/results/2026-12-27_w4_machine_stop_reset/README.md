# Minimal stop-reset wheel procedure against the stop effects: the seam reset fits a state reset, the stop loss does not fit a fixed stop setting

```toml
date = "2026-12-27"
name = "w4_machine_stop_reset"
family = ""
what = "Pre-registered test of a minimal wheel procedure StopSetting(p,k), in which the wheel is reset at a stop to one fixed setting (thread at a row place p, inner disc turn k) and the stop word is copied from 1-2 unit pieces under that thread, against the stop loss of run-of-e and core words (I685/I686) and the seam reset across an inline drawing (I679)."
question = "Can a minimal wheel procedure reproduce the line-end/stop loss of run-of-e and core words (I685/I686) and the reset of the -y to q- seam across an inline drawing (I679), under plant and shuffled-wheel controls?"
measure = "Stop-word coverage (fraction of stop tokens spellable by 1-2 pieces at a setting), scan over 68 inner-disc turns at the drawn zero thread and 68 row pointer places at the drawn wheel; core share and run-of-e share of the setting inventories; inside-line vs across-drawing -y -> q- seam excess in pp (two-proportion z)."
null = "T1 within-page x written-length permutation of the stop label; T2 shuffled-wheel null (piece readings shuffled among equal disc/length slots, 100 draws, max over the 68 settings); T4 synthetic reset/continuous/no-seam plants (1000 draws)."
control = "T1 home plant: stop slots replaced by the 9 home words gives +95.59 pp, z +125.19, p 0.0005 (PASS). T2 plant gate: all 6 planted turns and all 3 planted places recovered as top setting with 100% coverage, p 0.0099 vs shuffled-wheel null (PASS; unique best for turns 8,17,29,34,51 and places 17,34; home/pointer 0 tie 4/2 settings because their 9-word inventory is spellable there). T4 plant classification: reset 1.000, continuous 0.999, no seam 1.000 (PASS). Same-code direction check reproduces I685/I686: last-line core 57.3% vs length-matched inside 71.8 +- 0.5 (z -27.5), run-of-e 10.0% vs 21.0 +- 0.5 (z -20.4)."
script = "data/results/2026-12-27_w4_machine_stop_reset/stop_reset.py"
verdict = "partly"
result = "The seam reset across an inline drawing fits a state reset (across-drawing -y -> q- excess +1.3 pp, 3.8% vs after-drawing baseline 3.1%, against inside-line +21.2 pp; classification reset in all, B and A), but the fixed stop-setting wheel procedure does not reproduce the stop loss: no turn or pointer setting covers the last-in-line words above the shuffled-wheel null (turn max 6.30% p 0.82; pointer max 12.18% p 0.030), the home setting covers 4.70% of stop tokens vs 4.41% inside (diff +0.30 pp, z +0.84), and every setting's inventory is 0% core and 0% run-of-e against 57.3% and 10.0% observed at line ends."
facts = []
scripts = ["data/results/2026-12-27_w4_machine_stop_reset/stop_reset.py"]
files = ["data/results/2026-12-27_w4_machine_stop_reset/stop_reset_run.txt"]
data_in_git = true
```

## Question and procedure

A minimal wheel procedure `StopSetting(p, k)` was pre-registered
(`voynich-ledger/logs/W4.MACHINE.02/prereg_v2.json`; v1 before the pilot in `prereg.json`):
the f57v wheel as drawn, layout `12|34` (rings 1+2 stand, rings 3+4 turn), canonical wheel
alphabet, a front thread only. A setting `(p, k)` puts the thread at the middle angle of row
place `p` (`p` = 0..67) and turns the inner disc by `delta_k = k * 360 / 68` degrees. At a stop
(last word of a line, last word of a paragraph, word before an inline drawing) the scribe resets
the wheel to ONE fixed setting and writes the stop word by copying 1 or 2 unit pieces cut by the
thread from rings 1-4 (`box.wheel.compose`, rule UNIT/BOTH). Inside a line the state goes on;
across an inline drawing the seam state is reset.

Source: `box.sources.pages(hands='123')` default REVA, 33,176 words, 6,851 written types. Stops are
taken from page/paragraph/line structure and `word.before == '/'`: inside 24,185; last in line
3,891; first in line 3,891; last in paragraph 690; before drawing 712; after drawing 712.
Core (I686) = canonical reading has any unit in `k t p f ch sh ckh cth cph cfh`; run-of-e (I685)
= canonical reading ends with `edy`, `eedy`, `ey` or `eey`.
Placements were computed with a fast exact reimplementation of `box.wheel.compose.placements`
(1-2 pieces, front only); it was cross-checked against `compose.placements` on 45 types with
**0 mismatches**. Full command in section "Commands".

## Controls (run before the manuscript verdict)

- **T1 home plant:** stop slots replaced by the 9 home words (cyclically): diff +95.59 pp, null
  +10.06 +- 0.68, z +125.19, p 0.0005 -> PASS.
- **T2 plant gate:** at planted turns 0, 8, 17, 29, 34, 51 the planted coverage at `k*` is 100.0%,
  `k*` is in the argmax of the 68-turn scan, and p vs the shuffled-wheel null is 0.0099 (all 6 PASS;
  unique best for 8, 17, 29, 34, 51; `k*=0` ties 4 turns because its 9-word inventory is spellable
  there). Planted places 0, 17, 34: 100.0%, p 0.0099 (all 3 PASS; unique for 17, 34; `p*=0` ties 2).
  Shuffled-wheel null: 100 draws, 15 shuffle groups, sizes 1..156; null done in 27.2 s.
- **T4 plant simulations (1000 draws):** reset plant accuracy 1.000 (target `reset`), continuous
  plant 0.999 (target `continued`), no-seam null 1.000 (target `no seam`).
- **Same-code stop direction check:** last line core 57.3% vs length-matched inside 71.8 +- 0.5
  (z -27.5), run-of-e 10.0% vs 21.0 +- 0.5 (z -20.4); before drawing core 56.3% vs 66.4 +- 1.1
  (z -8.9), run-of-e 5.5% vs 12.6 +- 0.9 (z -7.5); last paragraph core 71.2% vs 83.8 +- 1.2
  (z -10.2), run-of-e 20.1% vs 27.1 +- 1.6 (z -4.5).

## Results

### T1 Home setting H0 (thread at drawn zero 308.55 deg, wheel drawn k=0)

| group | stop home | inside home | diff | permutation null | z | p |
|---|---:|---:|---:|---:|---:|---:|
| last_line (primary) | 183/3891 = 4.70% | 1066/24185 = 4.41% | +0.30 pp | +0.02 +- 0.32 | +0.84 | 0.2109 |
| last_para | 37/690 = 5.36% | 4.41% | +0.95 pp | +0.12 +- 0.76 | +1.11 | 0.1559 |
| before_draw | 34/712 = 4.78% | 4.41% | +0.37 pp | -0.02 +- 0.63 | +0.61 | 0.3098 |
| first_line | 186/3891 = 4.78% | 4.41% | +0.37 pp | -0.56 +- 0.31 | +3.02 | 0.0015 |
| after_draw | 46/712 = 6.46% | 4.41% | +2.05 pp | +0.90 +- 0.68 | +1.68 | 0.0540 |

Primary stop set `last_line` has no appreciable enrichment at home. `first_line` shows a tiny
+0.37 pp excess (z +3.02), secondary and exploratory.

### T2 Scans (primary stop group last_line, n = 3891 tokens)

- **68 turns at thread ROW_ZERO:** home k=0 4.70% (inside 4.41%); best k=67 6.30% (inside at best
  6.97%); top turns 67: 6.30%, 38: 5.55%, 0/11/12: 4.70%. Observed max 6.30% vs shuffled-wheel
  null mean 8.04 +- 1.71, 95th pct 10.82, max 11.36, **p 0.8218**.
- **68 pointer places at the drawn wheel:** home p=0 4.70%; best p=1 12.18% (inside at best 8.18%);
  top places 1: 12.18%, 57: 7.32%, 45: 6.73%, 2: 6.43%, 62: 6.37%. Observed max 12.18% vs null
  mean 9.19 +- 1.36, 95th pct 11.33, max 13.31, **p 0.0297** (not below the pre-registered 0.01).
- Exploratory enrichment stop-minus-inside at best settings: turn k=8 +1.84 pp; place p=1 +4.00 pp.
- No setting covers more than 12.18% of stop tokens; the procedure predicts 100% at its setting.

### T3 Inventory profile vs observed stop words

| inventory / group | types | core | run-of-e |
|---|---:|---:|---:|
| H0 inventory (turn 0): aiin d daiin daiino do o oaiin od odaiin | 9 | 0.0% | 0.0% |
| best turn k=67 inventory | 16 | 0.0% | 0.0% |
| best place p=1 inventory | 42 | 0.0% | 0.0% |
| inside (observed, n=24185) | - | 76.3% | 25.6% |
| last_line (observed, n=3891) | - | 57.3% | 10.0% |
| last_para (observed, n=690) | - | 71.2% | 20.1% |
| before_draw (observed, n=712) | - | 56.3% | 5.5% |
| first_line (observed, n=3891) | - | 73.0% | 19.0% |
| after_draw (observed, n=712) | - | 69.7% | 11.4% |

Token-weighted core/run-of-e of the inventories are also 0.0% / 0.0% (home token weight 1506,
best turn 2238, best place 2992). Every setting's inventory is depleted in core and run-of-e far
beyond the observed stop loss (0% vs 57.3% / 10.0%), so the fixed stop-setting procedure fails
T3 match. The observed stop loss itself is reproduced by the same code (see controls).

### T4 Seam reset across an inline drawing

| set | inside: -y | inside: not -y | excess | z | across: -y | across: not -y | excess | z |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| all | 3302/11583 = 28.5% | 1240/16990 = 7.3% | +21.2 pp | +48.1 | 12/313 = 3.8% | 10/399 = 2.5% | +1.3 pp | +1.0 |
| B | 2853/8703 = 32.8% | 787/10595 = 7.4% | +25.4 pp | +44.8 | 8/93 = 8.6% | 6/91 = 6.6% | +2.0 pp | +0.5 |
| A | 446/2862 = 15.6% | 452/6380 = 7.1% | +8.5 pp | +12.8 | 4/215 = 1.9% | 4/307 = 1.3% | +0.6 pp | +0.5 |

Baselines: after-drawing q-rate 22/712 = 3.1%; first-word-of-line q-rate 511/3891 = 13.1%.
Across-drawing q-rate after -y is 3.8%, next to the after-drawing baseline 3.1% and far from the
inside continuation 28.5%. Pre-registered classification: **reset** in all, B and A.

### Verdict

`controls_ok=True` (turn plants 6/6, places 3/3, T1 home plant True, T4 plants True);
T1_signal=False; T2_signal=False; T3_match=False; T4_reset=True -> **PARTLY**.
The seam reset is consistent with a wheel state reset at a drawing/line end, but the fixed
stop-setting procedure does not reproduce the stop loss of core and run-of-e words. This is a
negative result for the minimal procedure family tested; it does not rule out wheel procedures
that move between words, take more than 2 pieces, use a ruler/back side, or change a ring at a stop.

## Limits and what would show it wrong

- The procedure family is deliberately minimal: one fixed setting per stop, 1-2 pieces, front
  thread, rings 1-4, layout 12|34, canonical REVA reading only in the primary test. Other layouts,
  3-4 pieces, ruler, and a thread that moves with the word are outside this test (child briefs).
- Inventory spellability of a stop word does not model how the scribe chooses among the pieces at
  a setting; a richer choice rule at the reset setting is not excluded.
- The T2 pointer scan p=0.0297 (p=1, 12.18%) and the exploratory +4.00 pp enrichment are above
  the pre-registered 0.01 threshold and uncorrected for the 68 places; treat as a lead, not a finding.
- The v1 pre-registration had a stricter tie rule for the plant gate (home/pointer 0) and a 5 pp
  tolerance for the continuous plant; the v2 amendment, made after the pilot and before this run,
  is documented with the pilot numbers in `ledger/logs/W4.MACHINE.02/prereg_v2.json`.
- Two full runs give identical statistical output; they differ only in three timing lines (masks,
  null, runtime). The recorded output hash is of the first run.
- What would show it wrong: an arc-membership bug in the thread/turn frame (cross-checked against
  `box.wheel.compose.placements` on 45 types, 0 mismatches), stop/inside tags built wrongly (they
  follow word.before and paragraph/line structure), shuffle null changing more than piece readings
  among equal disc/length slots, or a setting whose inventory matches the observed stop shares and
  covers stop words above the shuffled-wheel null.

## Commands

```
# from the repository root
PYTHONPATH=scripts .venv/bin/python3 data/results/2026-12-27_w4_machine_stop_reset/stop_reset.py \
    > data/results/2026-12-27_w4_machine_stop_reset/stop_reset_run.txt
sha256sum data/results/2026-12-27_w4_machine_stop_reset/stop_reset.py \
          data/results/2026-12-27_w4_machine_stop_reset/stop_reset_run.txt
```

Recorded: script sha256 `62e2ec3669c4f3f90af08bd4f0369f54c2c515c758453c9ab90e4c327bf6e860`,
output sha256 `532cabfa475ba1db88e9ce7e14c55bf5df0bcfcb675127b4d12807f1851ecaed`,
runtime 58.2 s, exit 0. Pre-registration:
`voynich-ledger/logs/W4.MACHINE.02/prereg.json` (v1) and `prereg_v2.json` (v2, final).
Brick: `voynich-ledger/bricks/W4.MACHINE.02.json`.
