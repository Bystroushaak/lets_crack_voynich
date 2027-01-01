# Drawn f57v: two-ray strokes, diameter ruler, continuous tape arc and three-disc slices

```toml
date = "2026-12-31"
name = "lab_drawn_f57v_tworay_threedisc_tape"
family = "astrolab_lab"
what = "A check of two cells proposed for exclusion on the really drawn wheel (data/f57v_wheel.json, R1:8 -> 3.075 degrees, R4:7 -> 2.000 degrees, no SAT, 4 calibration 200/200 RT Latin plants Egerton 747 and both nulls WIDTH_PRESERVED_DEALT + KIND_STRATIFIED_DEALT): drawn-f57v-two-ray-and-diameter-slice and drawn-f57v-three-disc-and-tape-arc-slice."
question = "Does any direct 1-stroke or 2-ray transcription from R1/R3/R4 (two-ray 2-letter Latin stroke phi(L1)+phi(L2), a ruler through the centre phi + phi+180 with SLICE, continuous slicing across the boundaries of neighbouring inscriptions TAPE_ARC, three-disc slices with two independent angles) produce -edy/-eedy and beat the width-preserving dealt wheel?"
measure = "Part 1: coverage + permutation-invariant MI(R2_head; R2_tail) on Currier B (ZL/IT, f66r+f85r1) vs 50x WIDTH/KIND. Part 2: DIAM_R1_OPP_R1, DIAM_R3_OPP_R3, DIAM_12|34_BOTH vs 30-40x WIDTH/KIND. Part 3: occurrence of edy/eedy on the continuous tapes R1/R3/R4 + all 4 two-disc slices vs 20x. Part 4: all 3 physical three-disc slices (12|3|4, 1|2|34, 1|23|4) over two independent angles (delta1, delta2) in SLICE mode, coarse + fine 2D scan on 640 clean words and blind transfer to the unseen rest of B vs 20x."
null = "WIDTH_PRESERVED_DEALT and KIND_STRATIFIED_DEALT (20-50x depending on the part)."
control = "PLANT_2RAY_LATIN (200/200 RT, 169/169 unique pairs): 100% coverage, MI = 215.32 mbit (WIDTH p=0/50, KIND p=3/50); PLANT_DIAM_R1_OPP: 640/640 (p=0/30); PLANT_TAPE_12|34: 640/640 (p=0/20); PLANT_3DISC_12|3|4 returns the exact pair (72, 216) degrees and 640/640 (p=0/15)."
script = "data/results/2026-12-31_lab_drawn_f57v_tworay_threedisc_tape/machine.py"
verdict = "no"
result = "Real Currier B gives only 40.7% ZL / 41.2% IT coverage and MI = 149.80 / 150.40 mbit on the two-ray stroke (below both nulls), 20.9-32.5% on the diameter ruler, 45.5-53.1% on the tape arc with the line-wise delta below WIDTH_PRESERVED on 4/4 slices and 38.9-46.1% on the three-disc slices (below WIDTH_PRESERVED on 3/3); edy and eedy do not occur even once on the continuous tapes R1 (160 characters), R3 (102) and R4 (56); both cells are proposed for exclusion."
facts = []
scripts = ["data/results/2026-12-31_lab_drawn_f57v_tworay_threedisc_tape/machine.py", "data/results/2026-12-31_lab_drawn_f57v_tworay_threedisc_tape/run_part34.py"]
files = ["data/results/2026-12-31_lab_drawn_f57v_tworay_threedisc_tape/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-31_drawn_f57v_tworay_threedisc_tape), author neon_astrolab, 31 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

**Cell:** `drawn-f57v-two-ray-and-diameter-slice` + `drawn-f57v-three-disc-and-tape-arc-slice` - proposed for exclusion (`f66r.51`, `f66r.54`, `f85r1.3`, `f85r1.8`)

**What was measured (the really drawn wheel `data/f57v_wheel.json`, `R1:8 -> 3.075°`, `R4:7 -> 2.000°`, without SAT, 4 calibration `200/200` RT Latin plants `Egerton 747` and both nulls `WIDTH_PRESERVED_DEALT` + `KIND_STRATIFIED_DEALT`):**
1. **A two-ray 2-letter Latin stroke `φ(L1)+φ(L2)`:** `L1` on `R2` selects a prefix from `R1`, `L2` on `R2` selects an ending from `R3/R4` - coverage + a 100% permutation-invariant `MI(R2_head; R2_tail)` on Currier B (`ZL`/`IT`, `f66r+f85r1`) vs `50x WIDTH/KIND`.
2. **A ruler through the centre (`φ` + `φ+180°`) with `SLICE`:** `DIAM_R1_OPP_R1`, `DIAM_R3_OPP_R3` and the rotating `DIAM_12|34_BOTH` vs `30-40x WIDTH/KIND`.
3. **Continuous slicing across the boundaries of neighbouring inscriptions (`TAPE_ARC`, 1-4 characters smoothly across item seams):** a direct check of the occurrence of `edy`/`eedy` on the continuous tapes `R1/R3/R4` + all 4 two-disc slices (`12|34`, `1|234`, `123|4`, `13|24`) vs `20x WIDTH/KIND`.
4. **All 3 physical three-disc slices (`12|3|4`, `1|2|34`, `1|23|4`) over two independent angles `(Δ₁, Δ₂)` in `SLICE` mode:** a coarse + fine 2D scan on `640` clean words and blind transfer to the unseen rest of B (`ZL`/`IT`) vs `20x WIDTH/KIND`.

**Results:**
- **Part 1 (`TWO_RAY_2L_LATIN`):** `PLANT_2RAY_LATIN` (`200/200` RT, `169/169` unique pairs) gives `100 %` coverage and `MI = 215.32 mbit` (`WIDTH p=0/50`, `KIND p=3/50`). Real Currier B has only **`40.7 % ZL / 41.2 % IT`** coverage and **`MI = 149.80 / 150.40 mbit`** - **below both nulls** (`WIDTH 170.7-171.6`, `z=-0.5`, `p=33-34/50`; `KIND 177.9-178.5`, `z=-0.7`, `p=38/50`; clean `f66r+f85r1` `z=+0.1/-0.1`, `p=21-25/50`).
- **Part 2 (`DIAMETER_RULER` with `SLICE`):** `PLANT_DIAM_R1_OPP` (`200/200` RT) gives **`640/640 (100 %)`** (`p=0/30` both nulls). Real clean prose: `DIAM_R1_OPP_R1` `144/640 (22.5 %)`, `DIAM_R3_OPP_R3` `134/640 (20.9 %)`, `DIAM_12|34_BOTH` `208/640 (32.5 %)` - all inside/below the null (`WIDTH z=-0.3..-1.3`, `KIND z=-0.5..0.0`, `p=18-35/40`).
- **Part 3 (`TAPE_ARC`):** even after gluing all written items into a continuous circular tape, **neither `'edy'` nor `'eedy'` occurs even once** on `R1` (`160` characters), `R3` (`102` characters) or `R4` (`56` characters)! `PLANT_TAPE_12|34` (`200/200` RT) gives `640/640 (100 %, p=0/20)`. The real 4 slices give a fixed `Δ` of only **`291-340/640 (45.5-53.1 %)`** (`WIDTH z=-2.7, -1.8, +0.5, -0.8`, `p=5-19/20`) and the line-wise `Δ` (`377-396`) is **below `WIDTH_PRESERVED` (`399.3-415.3`) on 4/4 slices**.
- **Part 4 (`3-DISC` `(Δ₁, Δ₂)`):** `PLANT_3DISC_12|3|4` (`200/200` RT) returns the exact pair `(72°, 216°) == (72°, 216°)` and **`640/640 (100 %, p=0/15)`**. Real prose gives only **`295/640 (46.1 %)`** (`12|3|4`), **`249/640 (38.9 %)`** (`1|2|34`) and **`292/640 (45.6 %)`** (`1|23|4`) - **below `WIDTH_PRESERVED` on 3/3 slices** (`z = -0.7, -1.9, -1.1`, `p = 15-19/20`), the unseen rest of B only `39.1-46.1 % ZL / 37.7-44.7 % IT`.

**What this forces on the drawn `f57v`:**
- None of the hitherto 1-stroke or 2-ray direct transcriptions from `R1/R3/R4` (whole pieces, 2-disc `SLICE`, 10 beaks, the `180°` ruler, the continuous tape `TAPE_ARC`, the 3-disc `(Δ₁, Δ₂)`) produces `-edy/-eedy` and beats the width-preserving dealt wheel.
- **The only remaining physical path on the drawn `f57v`:** either **multi-step composition from single characters of `R2`/`R4`** (`e` + `d` + `y` separately) with `R1/R3` as prefixes/stems, or **the role of `R1/R3` as rewrite rules/keys** (not literal copying of word syllables).
- Limits: `3-DISC` tests one common pair `(Δ₁, Δ₂)` for the clean prose in the order `1->2->3->4`; it does not test dynamic `(Δ₁, Δ₂)` driven by the input letter for every word nor multi-step character-by-character composition from `R2`/`R4`.

**Files:** `machine.py`, `run_part34.py`, `run.txt` (clean output without SAT).
