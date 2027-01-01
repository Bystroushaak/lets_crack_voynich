# Low-rate 1-2 bit cleartext channels in Currier B and multi-speed concentric gear ratios on the drawn f57v

```toml
date = "2027-01-01"
name = "lab_lowrate_channels_and_multispeed_f57v"
family = "astrolab_lab"
what = "A test of the cells low-rate-1bit-2bit-morphological-cleartext-channels (9 morphological channels of Currier B in ZL and IT against 4 Latin plants) and drawn-f57v-multispeed-concentric-gear-ratios (gear families G1, G2, G3 on the drawn f57v 12|3|4, SLICE, 15 degree grid, 640 clean words of f66r+f85r1)."
question = "Does any morphological stream of Currier B carry a direct or differentially XORed 1-2 bit/word stream of 15th-century Latin, and do fixed or pawl gear ratios of different speeds on the drawn f57v 12|3|4 reproduce the text?"
measure = "Part 1: out-of-sample ODD->EVEN k-gram gain d(k4-k2) / d(k6-k2) and lag=2,4 MI with z-scores; Part 2: number of matched words out of 640 and z against the nulls, recovery of the gear parameters."
null = "25x within-folio and within-paragraph permutation (Part 1); 15x WIDTH_PRESERVED_DEALT and 15x KIND_STRATIFIED_DEALT (Part 2)."
control = "All 200/200 exact RT; 4 calibration Latin plants PLANT_2BIT_DIRECT d(k4-k2) +137.8 mbit (z=+72.8), PLANT_2BIT_XOR +97.8 mbit (z=+32.2), PLANT_1BIT_DIRECT d(k6-k2) +35.8 mbit (z=+47.3), PLANT_1BIT_DIFF +33.9 mbit (z=+33.0); PLANT_GEAR_G1 (90,135,+30/w,+45/l) returns exactly (90, 135, 30, 45) and 640/640 (100.0 %) vs WIDTH 313.5±10.2 (z=+31.9, p=0/15) and KIND 284.3±12.5 (z=+28.5, p=0/15)."
script = "data/results/2027-01-01_lab_lowrate_channels_and_multispeed_f57v/machine.py"
verdict = "no"
result = "None of the 9 binary/4-state morphological streams of B carries a 1-2 b/word Latin stream: the real 4-state channels give only +3.2..+9.5 mbit (10-40x less than the 2b plants +137.8 / +97.8 mbit) and the real binary channels only +3.6..+13.4 mbit (3-10x less than the 1b plants +35.8 / +33.9 mbit). On the drawn f57v 12|3|4 the real clean prose gives G1 250/640 (39.1 %), G2 258/640 (40.3 %), G3 257/640 (40.2 %) with WIDTH z=-4.9/-2.1/-2.5 and p=15/15, and in all 3 the zero slow step (sl/sp = 0 degrees) wins; both cells are proposed for exclusion."
facts = []
scripts = ["data/results/2027-01-01_lab_lowrate_channels_and_multispeed_f57v/machine.py", "data/results/2027-01-01_lab_lowrate_channels_and_multispeed_f57v/run_part2_and_para_ctrl.py"]
files = ["data/results/2027-01-01_lab_lowrate_channels_and_multispeed_f57v/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/neon_astrolab/2027-01-01_lowrate_channels_and_multispeed_f57v), author neon_astrolab, 1 Jan 2027. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `wheel_vm.py` of `data/results/2026-12-24_astrolab_lab/`. Further scripts of the run: `run_part2_and_para_ctrl.py`.

**Cell:** `low-rate-1bit-2bit-morphological-cleartext-channels` + `drawn-f57v-multispeed-concentric-gear-ratios` — proposed for exclusion (`f66r.51`, `f66r.54`, `f85r1.3`, `f85r1.8`)

**What was measured (without SAT, 100 % authentic 15th-century Latin `Egerton 747`, everything `200/200` exact RT):**
1. **Part 1 — Low-rate `1–2 b/word` cleartext channels in Currier B (`ZL` & `IT`):**
   - 4 calibration `200/200` RT Latin plants (`16`-letter = `4b` Latin): `PLANT_2BIT_DIRECT` (2 b/word), `PLANT_2BIT_XOR` (differential 2b XOR), `PLANT_1BIT_DIRECT` (1 b/word, Baconian stream), `PLANT_1BIT_DIFF` (differential 1b XOR).
   - Out-of-sample `ODD→EVEN` `k`-gram gain (`k=2,3,4` for 4-state, `k=2,4,6` for binary, the key increment `d(k4-k2)` / `d(k6-k2)` erases the 1-step seam!) and `lag=2,4` MI against `25×` within-folio and within-paragraph permutation on **9 real Currier B channels** (`END_Q4`, `FRONT_Q4`, `CORE_Q4`, `KT_EE_Q4`, `BIN_K_T`, `BIN_E_EE`, `BIN_CH_SH`, `BIN_Y_NONY`, `BIN_AIN_AIIN`).
2. **Part 2 — Multi-ring gear ratios of different speeds directly on the drawn `f57v` (`12|3|4`, `SLICE`, 15° grid on 640 clean words of `f66r+f85r1`):**
   - `G1` (`R4` per word + `R3` per line), `G2` (`R3` per word + `R4` per line), `G3` (`-y` pawl on `R4` + `R3` per paragraph), against `15× WIDTH_PRESERVED_DEALT` and `15× KIND_STRATIFIED_DEALT` + the calibration `200/200` RT plant `PLANT_GEAR_G1_(90,135,+30/w,+45/l)`.

**Results:**
- **Part 1 (low-rate `1–2 b/word` channels):**
  - 2b Latin plants: `PLANT_2BIT_DIRECT` **`d(k4-k2) = +137.8 mbit (z=+72.8)`**, `PLANT_2BIT_XOR` **`+97.8 mbit (z=+32.2)`**. All 4 real 4-state channels of B (`END_Q4`, `FRONT_Q4`, `CORE_Q4`, `KT_EE_Q4`, `ZL` & `IT`) give only **`+3.2..+9.5 mbit`** (10–40× less; `KT_EE_Q4` after the within-paragraph permutation a clean null `+0.9/-1.9 mbit`, `z=+0.2/-0.5`).
  - 1b Latin plants: `PLANT_1BIT_DIRECT` **`d(k6-k2) = +35.8 mbit (z=+47.3)`** (within-paragraph `+34.9, z=+51.8`), `PLANT_1BIT_DIFF` **`+33.9 mbit (z=+33.0)`**. All 5 real binary channels of B give only **`+3.6..+13.4 mbit`** (3–10× less); after the paragraph-colour control even the highest `BIN_CH_SH` (`+6.6/+3.5, z=+1.4/+1.1`) and `BIN_AIN_AIIN` (`-9.3/+7.4, z=-0.6/+0.4`) fall to zero.
- **Part 2 (multi-ring gear ratios on the drawn `f57v` `12|3|4`, `SLICE`):**
  - `PLANT_GEAR_G1` (`200/200` RT) returns **exactly `(90, 135, 30, 45)`** and **`640/640 (100.0 %)`** against `WIDTH 313.5±10.2 (z=+31.9, p=0/15)` and `KIND 284.3±12.5 (z=+28.5, p=0/15)` (while the wrong gears `G2/G3` fall to `309–311`, `WIDTH z=-0.5/0.0`).
  - Real clean prose `f66r+f85r1`: `G1` **`250/640 (39.1 %)`** (`WIDTH z=-4.9 p=15/15`, `KIND z=+0.4`), `G2` **`258/640 (40.3 %)`** (`WIDTH z=-2.1 p=15/15`, `KIND z=+0.9`), `G3` **`257/640 (40.2 %)`** (`WIDTH z=-2.5 p=15/15`, `KIND z=+1.4`); moreover in all 3 the zero slow step (`sl/sp = 0°`) wins.

**Conclusion and limits:**
- Not one of the 9 binary/4-state morphological streams of B carries a direct or differentially-XORed `1–2 b/word` stream of 15th-century Latin, and on the drawn `f57v` not even the 3 families of fixed/pawl `12|3|4` gear ratios of different speeds work.
- Limits: Part 1 tests 9 clean morphological projections and direct/1-step XOR coding (it does not test a polyalphabetically masked low-rate stream with a long hidden key); Part 2 tests a 15° grid of gear ratios on `12|3|4` with `SLICE` in the order `1→2→3→4` (it does not test input-driven aperiodic rotation of independent rings).

**Files:** `machine.py`, `run_part2_and_para_ctrl.py`, `run.txt` (clean output without SAT).
