# M55: Physical anatomy of the `f57v` wheel (`R1..R4`) vs the 3-slot `P|M|E` and the margin column `f66r.16..49`

```toml
datum = "2026-12-24"
jmeno = "lab_m55_f57v_geometry_and_f66r_column"
rodina = "astrolab_lab"
co = "Machine M55WheelAzimuthComposer composing words from azimuthally aligned (R3, R4) on f57v, used to test the rings R1..R4 of f57v as sources for the 3-slot P|M|E grammar of Currier B and the margin column f66r.16..49 against the text lines f66r.50..81 and f57v R2."
otazka = "Do the drawn rings R1..R4 of f57v, aligned azimuthally (0, 90, 180, 270 deg), generate the words of Currier B or of the f66r lines, and does the f66r margin column follow R2 or pair with the lines?"
mira = "Hits, tokens and seam counts of azimuthally aligned ring pairs; for the f66r column the R2 cyclic adjacency (dist==1, dist<=2) and the pairing with the 32 lines (w0_start, occurrence of the character in the line, f57v cores under R2 = sym)."
nula = "500x DEALT for the azimuth, 1 000x permutation of the lines and 1 000x shuffle for the column order."
kontrola = "PLANT_AZIMUTH (R3xR4 0 deg, 100 % RT) crushes 500x DEALT, w_hits = 18 vs 3.0 and w_tok = 2 000 vs 329.9, both 0/500; control passed."
skript = "data/results/2026-12-24_lab_m55_f57v_geometry_and_f66r_column/machine.py"
verdikt = "no"
vysledek = "Azimuth alignment lies in noise (p = 34-466/500; R1xR4 at 0 deg hits 22 vs 22.5, p = 293/500); 30 / 34 margin characters of f66r lie in the 17-character R2, but the column order (dist==1: 2 vs 1.99, p = 643/1000) and the pairing with the 32 lines (p = 106-918) are a clean zero."
fakta = []
skripty = ["data/results/2026-12-24_lab_m55_f57v_geometry_and_f66r_column/machine.py"]
soubory = ["data/results/2026-12-24_lab_m55_f57v_geometry_and_f66r_column/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-24_m55_f57v_geometry_and_f66r_column, lab code M55), author neon_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchors & data:** corrected `data/f57v_wheel.json` (`R3:23 = tedar`), manually verified `data/f66r_clean.txt` (`34` margin characters `f66r.16..49` + `32` text lines `f66r.50..81`), all of Currier B ZL & IT.
- **Machine & calibration (`100 %` RT):** `M55WheelAzimuthComposer` composing words from azimuthally aligned `(R3, R4)` on `f57v` → `PLANT_AZIMUTH` crushes `500x DEALT` (`w_hits = 18 vs 3.0`, `w_tok = 2 000 vs 329.9`, both `0/500`).

## Results
1. **Anatomy of `f57v` (`R1..R4`) as sources for the 3-slot grammar `P | M | E` of Currier B:**
   - `R1`: `51` items (`30` words, `21` marks), `R2`: `68` marks (`4x17`), `R3`: `31` items (`18` words, `13` marks), `R4`: `36` items (`7` words, `29` marks).
   - In total 55 words from `R1+R3+R4` (`37–38/55` exist in B, exact token coverage only `8.3 %`) cover as slots **`94.9 %` of the prefixes `P`** and **`74.9 %` of the endings `E`**, but only **`47.0 %` of the cores `M`** (and only **`31.7–32.1 %` of whole words `P*M*E`**) — on the drawn `f57v` itself more than half of the Currier B cores are missing (and the quarters `Q0..Q3` in `R1/R3/R4` are not symmetric copies).
2. **Azimuthal alignment of the `f57v` rings (`0°/90°/180°/270°`) vs `500x DEALT` FELL:**
   - `R1×R3` and `R3×R4` lie in noise at all 4 angles (`p = 34–466/500` on `hits`, `tok` and `seam` in both ZL and IT).
   - `R1×R4 @ 0°` has `hits = 22 vs 22.5 (p = 293/500)` (zero), only `tok` jumps (`p = 6/500` ZL, `11/500` IT) because of 1 of the 7 words on `R4` (inconclusive after correcting for 12 tests).
3. **Margin column `f66r.16..49` (`34` characters) vs `32` lines `f66r.50..81` and `f57v R2`:**
   - **Inventory:** **`30 / 34` margin characters of `f66r`** lie directly in the 17-character `R2` of the `f57v` wheel (including the unwritten `(169)`, `(172)` and `x`; outside `R2` there are only `sh, air, sh, (195)`).
   - **Order and line pairing FELL:** the column order does not follow the cyclic adjacency of `R2` (`dist==1: 2 vs 1.99, p = 643/1000`), and direct pairing with the 32 lines `f66r.50..81` (shifts `0, +1, +2`, `1 000x` line permutation) is a clean zero for `w0_start` (`p = 667–918`), the occurrence of the character in the line (`p = 106–436`) and the `f57v` cores under the same azimuth `R2 = sym` (`p = 132–738`).

## Forced condition going forward
The `f66r` column demonstrably shares the same 17-character mark set as `R2` on `f57v` (`30/34`, incl. `(169)` and `(172)`), but neither the column order nor the azimuthal alignment of the drawn inscriptions `R1/R3/R4` on `f57v` indirectly generates the words of the `f66r` lines or of Currier B.
