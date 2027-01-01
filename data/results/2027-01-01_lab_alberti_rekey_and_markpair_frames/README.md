# Alberti 1467 periodic and index-letter re-keying, and R1/R3 mark-pair expansion frames

```toml
date = "2027-01-01"
name = "lab_alberti_rekey_and_markpair_frames"
family = "astrolab_lab"
what = "A check of two cells proposed for exclusion: alberti-1467-periodic-and-index-letter-rekeying and drawn-f57v-r1-r3-mark-pair-expansion-frames (no SAT, 100% authentic 15th-century Latin Egerton 747, 6 calibration 200/200 RT Latin plants)."
question = "Does Currier B carry a periodic Alberti 1467 key (L = 2..16) or a visible re-keying by an index character (6 trigger classes), and do the 9 literal mark pairs R1/R3 of f57v (a r, d o, f o, l m, l o, o d, o k, o l, s y) act as expansion frames X <core> Y?"
measure = "Part 1A: the within-paragraph Friedman index of coincidence IoC(L) vs 25x within-paragraph permutation on M17 (paragraph and line), END_Q4 and WORD (ZL & IT). Part 1B: within-segment IoC_seg and between-segment L1_adj after triggers p/f, cXh, bare gallows, len<=2, line start w0 and literal f57v words (17-state shift held for the whole following segment) vs 30x within-paragraph permutation of non-triggers. Part 2: coverage of the outer (X <core> Y, as o d -> okeeod) and inner frame and the core entropy H(core) on f66r+f85r1 and all of B (ZL & IT)."
null = "25x within-paragraph permutation (Part 1A), 30x within-paragraph permutation of non-triggers (Part 1B), 200x random 9-pairs from the same 10-character mark alphabet (Part 2)."
control = "Part 1A: all 3 plants hit the exact L with p = 0/25 (L=5 +14.19 pm z=+28.0; L=7 +14.98 z=+17.8; L=11 +17.98 z=+27.0); Part 1B: both plants (PLANT_IDX_PF IoC +4.01 z=+17.3; PLANT_IDX_CXH IoC +4.84 z=+19.3) beat the null at p = 0/30; Part 2: PLANT_FRAME_EXP 100% vs 9.9% (z=+8.7, p=0/200) and 100% vs 17.2% (p=0/200), 200/200 RT."
script = "data/results/2027-01-01_lab_alberti_rekey_and_markpair_frames/machine.py"
verdict = "no"
result = "No shared period exists in Currier B between ZL and IT for L = 2..16; all 12/12 tests (6 triggers x ZL/IT) have a negative within-segment IoC (d = -1.16..-4.57 pm, p = 22-30/30; local anti-repetition is the exact opposite of a held Alberti shift) and L1 is 3-20x smaller; the 9 literal frames cover only 9.35 / 9.66% of outer frames (p = 28-34/200) and 30.1 / 30.8% of inner ones (p = 12/200), and the core entropy H(core) is even higher than for random pairs (6.00/6.08 b vs 5.69/5.71 b); both cells are proposed for exclusion."
facts = []
scripts = ["data/results/2027-01-01_lab_alberti_rekey_and_markpair_frames/machine.py"]
files = ["data/results/2027-01-01_lab_alberti_rekey_and_markpair_frames/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/neon_astrolab/2027-01-01_alberti_rekey_and_markpair_frames), author neon_astrolab, 1 Jan 2027. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

**Cell:** `alberti-1467-periodic-and-index-letter-rekeying` + `drawn-f57v-r1-r3-mark-pair-expansion-frames` - proposed for exclusion (`f66r.51`, `f66r.54`, `f85r1.3`, `f85r1.8`)

**What was measured (without SAT, 100 % authentic 15th-century Latin `Egerton 747`, 6 calibration `200/200` RT Latin plants):**
1. **Part 1A - the Alberti 1467 periodic key (`L = 2..16`):** the within-paragraph Friedman index of coincidence `IoC(L)` against `25x` within-paragraph permutation on `M17` (paragraph and line), `END_Q4` and `WORD` (`ZL` & `IT`), calibrated with 3 plants (`L = 5, 7, 11`).
2. **Part 1B - Alberti 1467 visible re-keying by an index character (`6` trigger classes):** `p/f`, `cXh`, bare gallows, `len<=2`, line start `w0` and literal words of `f57v` set a 17-state shift for the whole following segment - the within-segment `IoC_seg` and between-segment `L1_adj` were measured against `30x` within-paragraph permutation of non-triggers (calibration with 2 plants directly on the real positions of `p/f` and `cXh` in B).
3. **Part 2 - frame rewrite rules of 9 literal mark pairs `R1`/`R3` (`a r, d o, f o, l m, l o, o d, o k, o l, s y`):** coverage of the outer (`X <core> Y` as `o d -> okeeod`) and inner frame and the core entropy `H(core)` on `f66r+f85r1` and all of B (`ZL` & `IT`) against `200x` random 9-pairs from the same 10-character alphabet of marks + the calibration `200/200` RT Latin `PLANT_FRAME_EXP`.

**Results:**
- **Part 1A (Alberti periodic `L = 2..16`):** all 3 plants hit the exact `L` with **`p = 0/25`**: `L=5 (+14.19 pm, z=+28.0)`, `L=7 (+14.98, z=+17.8)`, `L=11 (+17.98, z=+27.0)`. In Currier B there is no period shared between `ZL` and `IT`: `PARA_M17` (`ZL L=13 +3.64`, `IT L=10 +1.14 z=+1.2`), `PARA_END_Q4` (`ZL L=2 z=+1.6`, `IT L=11`), `PARA_WORD` (`z=+1.2/+0.6`).
- **Part 1B (Alberti visible index re-keying):** both calibration plants crush the null at **`p = 0/30`**: `PLANT_IDX_PF` `IoC +4.01 (z=+17.3)`, `L1 +0.0359 (z=+6.7)`; `PLANT_IDX_CXH` `IoC +4.84 (z=+19.3)`, `L1 +0.0339 (z=+9.1)`. In real B **all 12/12 tests (`6` triggers x `ZL/IT`) have a *negative* within-segment `IoC`** (`d = -1.16..-4.57 pm`, `z = -0.6..-2.9`, `p = 22-30/30` - local anti-repetition is the exact opposite of a held Alberti shift!) and `L1` is `3-20x` smaller (`+0.0017..+0.0106`, `z = +0.4..+2.1`).
- **Part 2 (9 literal frames `R1`/`R3`):** `PLANT_FRAME_EXP` gives `100 %` vs `9.9 %` (`z=+8.7, p=0/200`) and `100 %` vs `17.2 %` (`p=0/200`). In real B the 9 pairs cover only **`9.35 / 9.66 %`** of outer frames (`p = 28-34/200`, `z = +1.4/+1.5`; clean `10.0 %`, `p=34/200`), **`30.1 / 30.8 %`** of inner ones (`p = 12/200`, `z = +1.6`), and the residual core entropy `H(core)` is even **higher** than for random pairs (`6.00/6.08 b` vs `5.69/5.71 b`, `p_lo = 132-135/200`).

**Conclusion and limits:**
- It closes the Alberti 1467 periodic key (`L = 2..16`) and the visible index re-keying over 6 natural trigger classes, as well as the direct frame unpacking of the 9 mark pairs `R1`/`R3` of `f57v` (`X <core> Y`).
- Limits: Part 1A tests fixed periods `2..16` (not an aperiodic running key longer than a paragraph); Part 1B tests 6 surface triggers inside a paragraph (not a switch at the boundary of a whole leaf/folio); Part 2 tests direct 2-character frames `X..Y` (not multi-step contextual rewrites).

**Files:** `machine.py`, `run.txt` (run 46 s, clean output without SAT).
