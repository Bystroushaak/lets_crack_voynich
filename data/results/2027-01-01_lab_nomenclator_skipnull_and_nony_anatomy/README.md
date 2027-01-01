# Nomenclator skip-null falsification and anatomy of the non-y pairs in Currier B

```toml
date = "2027-01-01"
name = "lab_nomenclator_skipnull_and_nony_anatomy"
family = "astrolab_lab"
what = "A test of the cell fifteenth-century-nomenclator-homophones-plus-nulls: a formal ADJ (gap=0) vs BRIDGED (gap>=1) skip-null snap-back falsification of the open cell H8 on 12 natural null-word classes in Currier B (ZL and IT), and a forensic 2x2 anatomy of directly adjacent (gap=0) pairs."
question = "Does any natural class of words in Currier B behave as a skippable filler null of a 15th-century nomenclator, and what carries the apparent d1|fe jump after deleting -y?"
measure = "BRIDGED (gap>=1) skip-null snap-back in mbit with z and R3 in pp per class; d1|fe over the quadrants (-y / non-y) x (-y / non-y), ablation ladder (drop len<=3, drop top-10, drop top-20 bigrams, BOTH len>=5), top-15 PMI x count pairs."
null = "Within-folio permutation preserving the exact positions of the dropped words, against SEAM_ONLY."
control = "3 calibration Latin nomenclator plants (35 % disjoint skippable nulls + 65 % homophonic Latin K<=4), all 200/200 RT, all pass BRIDGED (gap>=1) at p = 0/35: PLANT_NULL_TOP80 +21.3 mbit (z=+4.3, R3=+5.44pp), PLANT_NULL_ENDY +16.6 mbit (z=+4.8, R3=+4.41pp), PLANT_NULL_F57V +16.9 mbit (z=+2.8, R3=+5.02pp)."
script = "data/results/2027-01-01_lab_nomenclator_skipnull_and_nony_anatomy/machine.py"
verdict = "no"
result = "0 / 12 natural null classes passed BRIDGED (gap>=1) in both transcriptions (top-40: +7.3/+6.0 z=+1.7; top-80: +1.7/+2.0 z=+0.4/+0.6; end -y: +8.4/+1.4 z=+1.4/+0.2), so the cell is proposed for exclusion. The apparent jump after deleting -y was 100 % directly adjacent Q4 (non-y -> non-y) pairs (ZL +21.6 mbit z=+7.4, IT +15.5 mbit z=+5.7), which fall to a clean null after dropping len<=3 words (ZL +1.6 mbit z=+0.6, IT -1.8 mbit z=-0.6). The top-15 PMI drivers are literally torn soft spaces before aiin/ain/al/l (or aiin 44/41x, s aiin 35/18x, ar aiin 24/23x)."
facts = []
scripts = ["data/results/2027-01-01_lab_nomenclator_skipnull_and_nony_anatomy/machine.py", "data/results/2027-01-01_lab_nomenclator_skipnull_and_nony_anatomy/run_part1b_and_2.py"]
files = ["data/results/2027-01-01_lab_nomenclator_skipnull_and_nony_anatomy/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/neon_astrolab/2027-01-01_nomenclator_skipnull_and_nony_anatomy), author neon_astrolab, 1 Jan 2027. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `wheel_vm.py` of `data/results/2026-12-24_astrolab_lab/`. Further scripts of the run: `run_part1b_and_2.py`.

**Cell:** `fifteenth-century-nomenclator-homophones-plus-nulls` — proposed for exclusion (`f66r.51`, `f66r.54`, `f85r1.3`, `f85r1.8`)

**What was measured (without SAT, 100 % authentic 15th-century Latin `Egerton 747 + Trotula + De Balneis`):**
1. **Part 1 — Formal `ADJ (gap=0)` vs `BRIDGED (gap>=1)` `skip-null snap-back` falsification of the open cell `H8`:**
   - 3 calibration `200/200` RT Latin nomenclator plants (`35 %` disjoint skippable nulls + `65 %` homophonic Latin `K≤4`): `PLANT_NULL_TOP80` (frequent words), `PLANT_NULL_ENDY` (ending `-y`) and `PLANT_NULL_F57V` (literal words of the drawn `f57v`).
   - All 12 natural candidate classes of null words (`top-40/80/150`, `len<=3`, `end -y`, `end -n/-m`, `end -l/-r`, `front qo-`, `ch-/sh-`, `o-`, literal words and bodies from `f57v`) on Currier B (`ZL` & `IT`) vs `SEAM_ONLY` against the within-folio permutation preserving the exact positions of the dropped words.
2. **Part 2 — Forensic 2×2 anatomy of directly adjacent (`gap=0`) pairs in Currier B (`ZL` & `IT`):** breakdown of `d1|fe` over the quadrants `(-y / non-y) × (-y / non-y)`, an ablation ladder (`drop len<=3`, `drop top-10`, `drop top-20 bigrams`, `BOTH len>=5`) and the top-15 PMI×count pairs.

**Results:**
- **Part 1A (calibration of 3 Latin plants, all `200/200` RT):** all 3 pass `BRIDGED (gap>=1)` at **`p = 0/35`**: `PLANT_NULL_TOP80` `+21.3 mbit (z=+4.3, R3=+5.44pp)`, `PLANT_NULL_ENDY` `+16.6 mbit (z=+4.8, R3=+4.41pp)`, `PLANT_NULL_F57V` `+16.9 mbit (z=+2.8, R3=+5.02pp)`.
- **Part 1B (12 classes on real Currier B `ZL` & `IT`):** **0 / 12 classes** passed `BRIDGED (gap>=1)` in both transcriptions (`top-40`: `+7.3/+6.0 z=+1.7`; `top-80`: `+1.7/+2.0 z=+0.4/+0.6`; `top-150`: `-3.4/-4.4`; `len<=3`: `-10.5/+3.3`; `end -y`: `+8.4/+1.4 z=+1.4/+0.2`; `end -n/-m`: `+0.9/+6.2`; `end -l/-r`: `+7.0/+3.1`; `qo-`: `-12.6/-22.3`; `ch-/sh-`: `-0.5/-0.5`; `o-`: `+1.3/+4.1`; `f57v words`: `-24.3/-3.3`; `f57v bodies`: `-2.8/-10.1`). None of the 12 natural classes behaves as a skippable filler *null*.
- **Part 2 (2×2 anatomy of `gap=0` `d1|fe` in Currier B):**
  - The apparent jump upon deleting `-y` was 100 % made of **directly adjacent `Q4 (non-y -> non-y)` pairs** (`ZL +21.6 mbit z=+7.4`, `IT +15.5 mbit z=+5.7`).
  - After dropping the short words `len<=3`, **`Q4 (non-y -> non-y)` immediately falls to a clean null (`ZL +1.6 mbit z=+0.6`, `IT -1.8 mbit z=-0.6`; with `BOTH len>=5` even `-3.2 / -5.6 mbit`, `R3 = +0.80 / -0.24pp`)**!
  - The top-15 PMI drivers in `ZL` and `IT` alike are literally torn soft spaces before `aiin/ain/al/l`: **`or aiin` (`44/41×`), `s aiin` (`35/18×`), `ar aiin` (`24/23×`), `ar al` (`14/18×`), `o l` (`13×`), `r aiin` (`18×`), `r ain` (`11/5×`), `or aiiin` (`9/8×`), `okeeo l` (`6×`)**.
  - Across the whole of Currier B, after dropping `len<=3` the seam `d1|fe` halves (`ZL +14.5 → +6.1`, `IT +11.3 → +5.4`; for `BOTH len>=5` only `+5.2/+4.1 mbit`, `z=+1.8/+2.1`).

**Conclusion and limits:**
- It closes the open cell `fifteenth-century-nomenclator-homophones-plus-nulls` for all 12 natural word/morphological/`f57v` classes of disjoint filler words; at the same time it shows that the `Q4 (non-y -> non-y)` inter-word link is 100 % a tearing of short `len<=3` particles (`s/or/ar/r + aiin/ain/al`).
- Limits: it tests stateless disjoint word/class *nulls*; it does not exclude position-state nulls (e.g. every k-th word without a surface mark) or non-disjoint semantic fillers.

**Files:** `machine.py`, `run_part1b_and_2.py`, `run.txt` (clean output without SAT).
