# Drawn f57v: whole items in any ring order and two-disc radial slices

```toml
date = "2026-12-31"
name = "lab_drawn_f57v_rotating_discs"
family = "astrolab_lab"
what = "A check of two cells proposed for exclusion on the really drawn wheel (data/f57v_wheel.json; transitions across 0 degrees fixed: R1:8 -> 3.075 degrees, R4:7 -> 2.000 degrees; no SAT): drawn-f57v-whole-items-any-ring-order and drawn-f57v-two-disc-radial-slice-and-beaks."
question = "How many clean words can whole drawn pieces write on 4 completely free rings 1|2|3|4 (all 24 ring orders), and do the 4 physical two-disc slices of the drawn f57v (12|34, 1|234, 123|4, 13|24) over 360 degrees (step 2 degrees) and 10 v-beaks carry any angular signal above randomly dealt inscriptions?"
measure = "Coverage of 640 clean words (f66r+f85r1) and of all of Currier B (ZL & IT) by whole pieces in all 24 ring orders (raw and after undoing the forced bench_state), and by the WHOLE and SLICE modes (pref4(R1)+opt(R2)+sub4(R3)+suff4(R4)) under FIXED_DELTA, PER_LINE, BEAK_ALIGNED and FREE_WORD; blind transfer to the rest of B."
null = "60x DEALT_F57V, including the width-preserving (WIDTH_PRESERVED_DEALT) and the kind-stratified (KIND_STRATIFIED_DEALT) dealing."
control = "3 Latin plants (Egerton 747; 200/200 exact RT directly on the drawn f57v): PLANT_12|34_FIXED_134deg, PLANT_12|34_PER_LINE, PLANT_13|24_FIXED_88deg return the exact angle (134 == 134, 88 == 88) with coverage 640/640 (100.0%) against 341-373 on the dealt wheel (p = 0/40, z = +4.2..+11.3)."
script = "data/results/2026-12-31_lab_drawn_f57v_rotating_discs/machine.py"
verdict = "no"
result = "Whole pieces on 4 free rings write at best 241/640 (37.7%) of the clean words (drawn order 1-2-3-4: 227/640 = 35.5%), the core B words are missing (-edy/-eedy is not on the wheel at all), and the real prose in the two-disc slices covers only 38-64% with no angular signal above the dealt null (0/32 tests clear it after the width-preserving and kind-stratified dealing); both cells are proposed for exclusion."
facts = []
scripts = ["data/results/2026-12-31_lab_drawn_f57v_rotating_discs/machine.py", "data/results/2026-12-31_lab_drawn_f57v_rotating_discs/verify_width_dealt.py"]
files = ["data/results/2026-12-31_lab_drawn_f57v_rotating_discs/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-31_drawn_f57v_rotating_discs), author neon_astrolab, 31 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

**Cell:** `drawn-f57v-whole-items-any-ring-order` + `drawn-f57v-two-disc-radial-slice-and-beaks` - proposed for exclusion (`f66r.51`, `f66r.54`, `f85r1.3`, `f85r1.8`)

**What was measured (the really drawn wheel `data/f57v_wheel.json`, transitions across `0°` fixed `R1:8 -> 3.075°` and `R4:7 -> 2.000°`, without SAT):**
1. **Ceiling of whole drawn pieces (`4` completely free rings `1|2|3|4`, without an angular bond):** an exhaustive check of all **24 ring orders** (`0..4` rings per word, raw and after undoing the forced `bench_state`) on 640 clean words (`f66r`+`f85r1`) and all of Currier B (`ZL` & `IT`), plus a comparison with free 4-ring slicing (`SLICE_A/B`).
2. **All 4 physical two-disc slices of the drawn `f57v` (`12|34`, `1|234`, `123|4`, `13|24`) over `360°` (step `2°`) and 10 `v`-beaks:** modes `WHOLE` and `SLICE` (`pref4(R1)+opt(R2)+sub4(R3)+suff4(R4)`) under `FIXED_DELTA`, `PER_LINE`, `BEAK_ALIGNED`, `FREE_WORD` and blind transfer to the rest of B, against `60x DEALT_F57V` (including the width-preserving and kind-stratified dealing!).
3. **Calibration with 3 Latin plants (`Egerton 747`, `200/200` exact RT directly on the drawn `f57v`):** `PLANT_12|34_FIXED_134deg`, `PLANT_12|34_PER_LINE`, `PLANT_13|24_FIXED_88deg`.

**Results:**
- **Whole pieces on 4 completely free rings (24 orders):** the best order (`3-2-1-4`) writes only **`241/640 (37.7 %)`** of the clean words and **`34.2 % ZL / 33.0 % IT`** of all B (the drawn `1-2-3-4`: **`227/640 = 35.5 %`**, `33.0 % ZL / 31.7 % IT`; `undo_bench` unchanged). All core words of B are missing (`chedy 491, qokeedy 307, qokain 275, qokedy 274, qokeey 262, chey 247, qokaiin 243, otedy 140` - `-edy/-eedy` is not on the wheel at all). Only free 4-ring slicing raises the ceiling to `530/640 (82.8 %)` (`SLICE_A`) and `583/640 (91.1 %)` (`SLICE_B`).
- **Two-disc slices `12|34`, `1|234`, `123|4`, `13|24` (`WHOLE` & `SLICE`):**
  - All 3 calibration Latin plants (`200/200` RT) return the exact angle (`134°==134°`, `88°==88°`) with coverage **`640/640 (100.0 %)`** against the dealt wheel `341-373` (`p = 0/40`, `z = +4.2..+11.3`).
  - Real B prose in `WHOLE`: only `100-105/640 (15.6-16.4 %)` with a fixed `Δ`, `117-125` by lines - below the dealt wheel (`p = 39-60/60`).
  - Real B prose in `SLICE`: only `242-262/640 (37.8-40.9 %)` with a fixed `Δ`, `317-343 (49.5-53.6 %)` by lines, `238-262` on `v`-beaks, `361-409 (56.4-63.9 %)` even with a free `Δ` for every word.
  - **Correction of a methodological confound:** the naive `DEALT` gave a false `z=+1.5..+2.0` (`p=1..5/60`), because long words on `f57v` lie in wide arcs (`10-15°`) over several rays of `R2`. After preserving the physical angular width of the inscriptions (`WIDTH_PRESERVED_DEALT`) and after a kind-stratified dealing (`KIND_STRATIFIED_DEALT`) **0/32 tests** fall to null or below (`WIDTH`: `z = -0.7..-3.5`, `p = 48-60/60`; `KIND`: `z = -0.9..+0.5`, `p = 22-48/60`).

**What remains for the drawn `f57v`:**
- The drawn `f57v` under one straight thread in all 4 two-disc slices (whole pieces and 1-4 character slicing, fixed/line/beak/free `Δ`) carries no angular signal above randomly dealt inscriptions and covers only `38-64 %` of the clean prose.
- **Where to go on the drawn wheel:** either **a different role of the drawn rings** (`R1/R3` are not direct sources of word syllables but a table of operations / rewrite frames or keys, or a word is not composed under one ray but from **3-4 independently rotated rings `1|2|3|4` with a continuous cut across item boundaries** or with **several strokes per word**).
- Limits: tested two-disc slices under one radial ray (`R2` centres) in the order `1->2->3->4`; not tested are 3-disc/4-disc rotations with a fixed gear ratio, opposite reading (`+180°` with slicing) nor continuous slicing across the boundaries of neighbouring inscriptions of the same ring.

**Files:** `machine.py`, `verify_width_dealt.py`, `run.txt` (run 64 s + 52 s, clean output without SAT).
