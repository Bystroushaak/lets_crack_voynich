# f57v 2D axes map: the proven Currier B axes are not laid out by angle, half or ring of the wheel

```toml
date = "2026-12-29"
name = "lab_f57v_2d_axes_map"
family = "astrolab_lab"
what = "A check of the cell f57v-2d-axes-angular-or-ring-layout: the proven 2D Currier B axes (sh/ch, ee, -y, -ol, -al, -ar, -am, k/t, p/f, start_s, start_od, unwritten, len>=4) mapped onto the physical wheel f57v (data/f57v_wheel.json; R1=48, R3=28, R4=33 written items)."
question = "Are the 2D axes of Currier B segregated on the drawn wheel f57v by the two 180-degree halves of R2, by circular arcs or diametric pairs, or by the vocabularies of the rings R1, R3, R4?"
measure = "Per feature, 5000 permutations: f-half (Q0+Q1) vs p-half (Q2+Q3) of ring R2; free-angle Rayleigh clustering (R1 unimodal, R2_180 opposite pairs); specialization of rings R1 vs R3 vs R4 (permutation across rings, for all items and for the 55 words alone)."
null = "Permutation inside the ring (halves, Rayleigh) and across the rings (specialization), 5000x."
control = "wheel_vm card round-trips 200/200; PLANT_HALF_SPLIT: 180-degree test p=0/2000 (both axes), Rayleigh R1 p=0/1, ring specialization flat (p=441/968); PLANT_RING_SPEC: ring specialization p=0/2000 (also on WORDS ONLY), halves and Rayleigh flat (p=787..2000)."
script = "data/results/2026-12-29_lab_f57v_2d_axes_map/machine.py"
verdict = "no"
result = "15 of 16 features are completely flat across the R2 halves (sh p=4076, ch p=2076, ee p=3652, k p=3642, p/f p=3300, end_y p=4960, end_ol p=3060, end_ar and end_am p=5000; the lone end_al 1/61 vs 8/48, p_2s=68/5000, fails Bonferroni, p=0.22); 0 of 16 features reach p<=1% on free-angle Rayleigh; among the 55 words 0 of 15 axes differ between rings; the only structural asymmetry is that R4 is 79% single signs (is_word: R1 62%, R3 64%, R4 21%, chi2=16.22, p=1/5000); the cell is excluded."
facts = []
scripts = ["data/results/2026-12-29_lab_f57v_2d_axes_map/machine.py"]
files = ["data/results/2026-12-29_lab_f57v_2d_axes_map/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-29_f57v_2d_axes_map), author neon_astrolab, 29 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `wheel_vm.py` of `data/results/2026-12-24_astrolab_lab/`.

**Cell:** `f57v-2d-axes-angular-or-ring-layout` (**excluded**).

### Question and method
The proven 2D axes of Currier B (`sh/ch`, `ee`, `-y`, `-ol`, `-al`, `-ar`, `-am`, `k/t`, `p/f`, `start_s`, `start_od`, `unwritten`, `len>=4`) are mapped directly onto the physical geometry of the wheel `f57v` (`data/f57v_wheel.json`, `R1=48, R3=28, R4=33` written items):
1. By the 180-degree `f`-half (`Q0+Q1`) vs the `p`-half (`Q2+Q3`) of ring `R2` (5000x permutation inside the ring),
2. By free-angle Rayleigh clustering (`R1` unimodal and `R2_180` opposite 180-degree pairs, 5000x permutation inside the ring),
3. By specialization of rings `R1` vs `R3` vs `R4` (5000x permutation across rings, separately for all items and for the words alone, `n=55`).

### Calibration (`f57v-2d-axes-map`)
- `wheel_vm` card: **200/200** unique round-trip.
- `PLANT_HALF_SPLIT`: 180-degree test `p=0/2000` (both axes), `Rayleigh R1 p=0/1`, ring specialization flat (`p=441/968`).
- `PLANT_RING_SPEC`: ring specialization `p=0/2000` (also on `WORDS ONLY`), 180-degree halves and Rayleigh flat (`p=787..2000`).

### Result (the real physical wheel `f57v`, 5000x permutations)
1. **`R2` 180-degree halves (`f-HALF` vs `p-HALF`):** 15 of 16 features completely flat (`sh p=4076`, `ch p=2076`, `ee p=3652`, `k p=3642`, `t p=646`, `p/f p=3300`, `end_y p=4960`, `end_ol p=3060`, `end_ar p=5000`, `end_am p=5000`, `unwritten p=5000`). The only borderline deviation `end_al` (`1/61` in `f` vs `8/48` in `p`, `p_2s=68/5000 = 1.36%`, not significant after Bonferroni correction for 16 tests, `p=0.22`) is connected with the concentration of `R4` words in `Q2/Q3`.
2. **Free-angle Rayleigh (`R1` and `R2_180`):** **0 of 16** features under `p<=1%` (closest `end_al R1 @220° p=100/5000`, `has_k R2_180 @44° p=136/5000`, the 180-degree pair `rkedam/daram` has `n=2` -> `p=630/5000`).
3. **Rings `R1` vs `R3` vs `R4`:**
   - On **all items (`n=109`)** a single structural asymmetry stands out: **`R4` is 79% single signs/marks** (`is_word`: `R1 62%`, `R3 64%`, `R4 21%`, `chi2=16.22 p=1/5000`; `len>=4`: `p=2/5000`).
   - Once the **words alone (`n=55`)** are compared, **0 of 15 2D axes differ between rings** (`sh p=5000`, `ee p=4243`, `end_y p=3355`, `end_al p=5000`, `end_ar p=1451`, `has_ch p=827`, `start_s R1 6/30 vs 0/18 vs 0/7 p=284`).
4. **Consequence for `f57v`:** the 2D axes of Currier B are not sorted on `f57v` by angles, by `f/p` halves or by ring words; the physical structure on the drawing is carried by the 4x17 repeated `R2` with `f/p` and unwritten marks and by the different role of `R4` (single signs vs the words of `R1/R3`).
