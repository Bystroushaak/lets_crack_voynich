# Drawn f57v: mixed letter + chunk multistep encoders

```toml
date = "2026-12-31"
name = "lab_drawn_f57v_mixed_letter_chunk"
family = "astrolab_lab"
what = "A check of the cell drawn-f57v-mixed-letter-chunk-multistep (proposed for exclusion) on the really drawn f57v (100% authentic 15th-century Latin Egerton 747 + Trotula + De Balneis, everything 200/200 RT, no SAT)."
question = "Part 1: how do B words decompose into letters (R2/R4) + pieces (R1/R3/R4), and does the geometry of in-word steps on R2 (17 places) and R4 (36 places) show a walk? Part 2: does any of 5 reversible mixed encoders (sometimes letters, sometimes word pieces; all literal pieces of f57v) reproduce Currier B on 9 walls?"
measure = "Part 1: 22 literal pieces + 13 single letters from data/f57v_wheel.json; transitions of neighbouring single letters inside B words (raw and after stripping the pieces) against 200x DEALT_R2/R4 and the calibration walk-plant PLANT_R2_WALK. Part 2: M1a 17-place prefix-free mix (10 letters + 7 pieces, word boundaries of Latin), M1b the same in a stream with a cut after y/l/r/n, M1c 4-quarter homophonic mix (Q0-Q3), M2 Latin shorthand (14 most frequent Latin bigrams -> pieces of f57v, the rest letters R2/R4), M3 slot-disciplined P | R2/R4-stem | E mix; 9 walls against Currier B (ZL/IT) and SEAM_ONLY."
null = "200x DEALT_R2/R4 (Part 1); SEAM_ONLY and the 9 walls of Currier B (Part 2)."
control = "PLANT_R2_WALK (200/200 RT) crushes 200x DEALT_R2 on all 3 metrics (p_lo = 0/200); all 5 mixed encoders 200/200 RT."
script = "data/results/2026-12-31_lab_drawn_f57v_mixed_letter_chunk/machine.py"
verdict = "no"
result = "The literal mix of letters and pieces decomposes 84.4% of the clean prose (540/640) and 81.8/81.5% of all B, but R2 is pure null up to counter-signal in real B (raw R2_dist = 4.53 vs 4.59, p_lo=81/200; R2_H = 3.613 vs 3.366, p_lo=198/200) and R4 is only insignificantly shorter after correction (p_lo=7-17/200); all 5 mixed encoders overshoot the in-word character entropy h2 by +0.52..+0.90 b/char (2.52-2.90 b vs B 2.00 b), and the slot-disciplined M3 overshoots TTR1k to 0.677, H(W) to 11.30, XFol to +14.2 sigma and ParaBurst to 1.54x; the cell is proposed for exclusion."
facts = []
scripts = ["data/results/2026-12-31_lab_drawn_f57v_mixed_letter_chunk/machine.py"]
files = ["data/results/2026-12-31_lab_drawn_f57v_mixed_letter_chunk/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-31_drawn_f57v_mixed_letter_chunk), author neon_astrolab, 31 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

**Cell:** `drawn-f57v-mixed-letter-chunk-multistep` - proposed for exclusion (`f66r.51`, `f66r.54`, `f85r1.3`, `f85r1.8`)

**What was measured (the really drawn `f57v`, 100 % authentic 15th-century Latin `Egerton 747 + Trotula + De Balneis`, everything `200/200` RT without SAT):**
1. **Part 1 - a mixed decomposition of B words into letters (`R2`/`R4`) + pieces (`R1`/`R3`/`R4`) and the geometry of in-word steps on `R2` (17 places) and `R4` (36 places):** 22 literal pieces + 13 single letters from `data/f57v_wheel.json`; transitions of neighbouring single letters inside B words (raw and after stripping the pieces) against `200x DEALT_R2/R4` and the calibration walk-plant (`PLANT_R2_WALK`, `200/200` RT).
2. **Part 2 - 5 reversible mixed encoders ("sometimes letters, sometimes word pieces", all literal pieces from `f57v`, `200/200` RT):** `M1a` a 17-place prefix-free mix (10 letters + 7 pieces, word boundaries of Latin), `M1b` the same in a stream with a cut after `y/l/r/n`, `M1c` a 4-quarter homophonic mix (`Q0-Q3`), `M2` Latin shorthand (14 most frequent Latin bigrams -> pieces of `f57v`, the rest letters `R2`/`R4`), `M3` a slot-disciplined `P | R2/R4-stem | E` mix - on 9 walls against Currier B (`ZL`/`IT`) and `SEAM_ONLY`.

**Results:**
- **Part 1 (`R2`/`R4` steps):** the literal mix of letters + pieces decomposes `84.4 %` of the clean prose (`540/640`, `2.72` steps/word: `62.1 %` pieces, `37.9 %` letters) and `81.8/81.5 %` of all B. `PLANT_R2_WALK` crushes `200x DEALT_R2` on all 3 metrics (`p_lo = 0/200`). In real B **`R2` is pure null up to counter-signal**: raw `R2_dist = 4.53 vs 4.59 (p_lo=81/200)`, `R2_H = 3.613 vs 3.366 (p_lo=198/200)`, `CW = 54.4 % (p2=152/200)`; after stripping the pieces even longer jumps (`R2_dist = 5.78 vs 4.61`, `p_lo=195/200`). On **`R4`** the raw distance is shorter only insignificantly (`3.48 vs 4.81`, `p_lo=17/200`; after pieces `3.30/3.24`, `p_lo=10/200` ZL, `7/200` IT - inconclusive after correction for 8 tests; it is driven by the neighbourhoods `d-y-d`, `o-s-y-t-l`, `l-k` on `R4`).
- **Part 2 (9 walls against Currier B `h2=2.00b`, `TTR=0.493/0.502`, `Hap=67.9/67.1%`, `inMI=3359`, `R3=+6.7/+7.0pp`, `XFol=+2.5/+1.9`, `PB=1.20x`, `IB=1.10/1.08x`, `d1=+14.4/+11.8`):**
  - **All 5 mixed encoders overshoot the in-word character entropy `h2` by `+0.52..+0.90 b/char` (`2.52-2.90 b` against B `2.00 b`)!**
  - Free/shorthand mixes (`M1a/M1c/M2`): break `inMI` (`1295-2460`), explode in `R3` (`+21.3..+22.3pp`), `XFol` (`+10.2..+11.9σ`), `ParaBurst` (`1.53-1.55x`, `+19..+22σ`) and `d1|fe` (`+55.7..+74.5 mbit`, `+47..+74σ`); the stream `M1b` explodes in `R3` (`+31.2pp`) and `d1` (`+28.4`) and loses hapaxes (`41.0 %`) and `InflBurst` (`1.03x`).
  - Even the slot-disciplined **`M3_PME_SLOT_MIX`** (hits `inMI=3556`, `Hap=67.8 %`, `d1=+8.2`) overshoots by spelling the stem `h2` to **`2.64 b`**, `TTR1k` to **`0.677`**, `H(W)` to **`11.30`**, `XFol` to **`+14.2σ`** and `ParaBurst` to **`1.54x (+18.6σ)`**.

**Conclusion and limits:**
- Any reversible spelling of Latin characters from `R2`/`R4` inside a word - even mixed with literal pieces of `f57v`, with a 14-bigram shorthand, with 4 quarters or with the slot discipline `P|M|E` - raises `h2` from `2.00 b` to `2.52-2.90 b` and, with word boundaries, overshoots `ParaBurst` (`1.53-1.55x`) and `XFol` (`+10..+14σ`).
- Limits: tests stateless and 4-quarter prefix-free mixes over 17-letter Latin; does not exclude a low-entropy slot grammar with a contextual homophonic spreading (which would keep `h2 ~ 2.00 b` and dilute `ParaBurst 1.54x -> 1.20x`) nor dynamic switches between the rings.

**Files:** `machine.py`, `run.txt` (run 62 s, clean output without SAT).
