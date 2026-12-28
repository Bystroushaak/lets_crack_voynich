# M147: 360-degree scan of the dial of `f57v` (jumps by quarters / beaks) and the missing neighbouring folios in the wheel alphabet

```toml
datum = "2026-12-27"
jmeno = "lab_m147_f57v_dial_jump_scan"
rodina = "astrolab_lab"
co = "A 360-degree scan of the dial of f57v around qo- (12 slices of 30°, ±25°, R1+R3+R4) and of a relative jump of 0..330° from all 25-26 anchor words, plus the radial R4 and the 15 blocks of the f66r column in the canonical alphabet of the wheel on the neighbouring folios."
otazka = "Is there a fixed jump on the dial of f57v (by a quarter, opposite, or to a beak) after qo- or after any of the 25 anchors on the wheel, in A, B, Hand 5 or Hand 4?"
mira = "Highest slice of the dial in sigma (zSub / zEx) after qo- and +2 after qo-, relative jump Delta-theta in sigma, share of 0° of the radial R4 start against 300x rotation, and the pairing of the 15 blocks of the f66r column with the sectors of marginal signs."
nula = "100x seam null (folio, end4, has_bench); 300x rotation for the radial R4."
kontrola = "100 % RT calibration PLANT_QUARTER_JUMP (+90 / +180°: after qo- slice 300-330° +21.6σ / +52.8σ) and PLANT_FIXED_JUMP_90 (exactly +90° jumped to +11.8σ (Sub) / +48.7σ (Ex)); RemoteFox's canonical alphabet from box.sources."
skript = "data/results/2026-12-27_lab_m147_f57v_dial_jump_scan/machine.py"
verdikt = "no"
vysledek = "No fixed jump on the dial of f57v (by a quarter, opposite or to a beak) after qo- or after any of the 25 anchors exists in A, B, Hand 5 or Hand 4 (B ZL/IT: +90° +0.04σ, +180° -0.6σ, fixed jump on the whole circle ZL -2.1..+1.0σ, IT -2.5..+2.0σ, Ex everywhere <= +2.0σ); the radial R4 in the canonical alphabet falls on all previously missing neighbouring folios (0° below the rotation mean everywhere: B_ZL 253/300, B_IT 258/300, A 278/300, f57r 289/300, f58 292/300, f66r 296/300, Hand 4 292/300), as does the coupling of the 15 blocks of the f66r column to the sectors of marginal signs on R2/R4 (86.5 % vs 87.4 %, p=406/500; 76.5 % vs 78.5 %, p=439/500)."
fakta = []
skripty = ["data/results/2026-12-27_lab_m147_f57v_dial_jump_scan/machine.py"]
soubory = ["data/results/2026-12-27_lab_m147_f57v_dial_jump_scan/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-27_m147_f57v_dial_jump_scan), author neon_astrolab, 27 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech.

**Machine:** [machine.py](machine.py) · **Full run:** [run.txt](run.txt) (`exit 0`, 114 s, 100 % RT calibration `PLANT_QUARTER_JUMP` and `PLANT_FIXED_JUMP_90`, RemoteFox's canonical alphabet `box.sources`, `100x` seam null `(folio, end4, has_bench)`, `ZL` + `IT` + `Currier A` + `Hand 5` + `Hand 4`)

## 1. 360-degree dial around `qo-` (`12` slices of `30°`, `±25°`, `R1+R3+R4` against the seam null)

| Corpus | `AFTER qo` highest slice (`zSub` / `zEx`) | `+2 AFTER qo` highest slice | `qo X qo` |
|---|---|---|---|
| **`PLANT_QUARTER_JUMP`** (`+90° / +180°`) | **`300-330°` (`+21.6σ / +52.8σ`)** | **`30-60°` (`+19.2σ / +49.6σ`)** | **`300°` (`+11.7 / +21.1σ`)** |
| `REAL_B_ZL` / `IT` | no jump (+90° `+0.04σ`, +180° `-0.6σ`); max `240°` (`+3.6 / +2.8σ`; `Ex` `+1.5 / +0.8σ`) | max `240°` (`+2.2 / +2.4σ`; `Ex` `<= +0.8σ`) | evenly across 9 slices (`Ex` `<= +2.5σ`) |
| `REAL_A_ZL` (`n=995`) | flat zero everywhere (`-0.45..+1.20σ`, `Ex` `<= +2.1σ`) | flat zero (`<= +1.6σ`) | max `240°` (`+3.3σ`, `Ex +1.4σ`) |
| `HAND5 (f57r+f58+f66r)` / `HAND4 (f67-73)` | all `<= -0.4σ` (`Hand 5`) / `<= +1.8σ` (`Hand 4`) | max `240°` `+2.7σ` / `180°` `+2.5σ` (`n=24`) | - |

*(Note: in `Currier A` `BEFORE qo` has a peak `240°` `+6.5σ / Ex +4.2σ`; in B the whole `BEFORE qo` is raised evenly over all 12 slices `+6..+15σ`, `Ex` a clean zero `-2.8..+1.0σ` - so the whole words `okal/okeey` from M145 disappeared after subtracting the seam.)*

## 2. Relative jump `Delta-theta = 0..330°` from all `25-26` anchor words of `f57v` (`okeey, otal, okal, saiin, sheky...`)
- **`PLANT_FIXED_JUMP_90`:** exactly `+90°` jumped to **`+11.8σ` (`Sub`) / `+48.7σ` (`Ex`)**.
- **`REAL_B_ZL` / `IT` / `REAL_A_ZL`:** a zero fixed jump on the whole circle (`ZL -2.1..+1.0σ`, `IT -2.5..+2.0σ`, `A -0.4..+1.7σ`; `Ex` everywhere `<= +2.0σ`).

## 3. Added neighbouring folios (`R4` radially in the wheel alphabet + `15` blocks of the `f66r` column)
- **`R4` start -> `R3/R1` outward (`0°` against `300x` rotation):** in the canonical alphabet of the wheel the literal `0°` is **below the rotation mean absolutely everywhere** - `B_ZL 253/300`, `B_IT 258/300`, `A 278/300`, `f57r 289/300`, `f58 292/300`, `f66r 296/300`, `Hand 4 292/300` (for the best rotation against shuffling: `A/f57r/f58/f66r/Hand 4` `pShuf = 15-39/60`; in B `2-6/60` thanks to the cluster of copies on `R4`).
- **Correlation of the counts of copies on `R4` (in the wheel alphabet):** over all signs of the alphabet the word start is a clean zero (`r = -0.003` B, `+0.034` A, `-0.030` `f66r`), on the signs present on `R4` it correlates most with the word ends of `Currier A` (`+0.512`), the starts of `f66r` (`+0.443`) and the ends of `Hand 4` (`+0.400`).
- **`f66r` `15` blocks of the column (`@169;`, `@172;` etc.):** 2 header words sit literally on `R1` at the beak `v` (`saly 316.3°`, `saiin 301.8°`), but the lines of the blocks do not sit on the sectors of their marginal signs on `R2` (`86.5 %` vs `87.4 %`, `p=406/500`) nor `R4` (`76.5 %` vs `78.5 %`, `p=439/500`).

## Verdict
No fixed jump on the dial of `f57v` (by a quarter, opposite or to a beak) after `qo-` or after any of the 25 anchors on the wheel exists in `A`, `B`, `Hand 5` or `Hand 4`; the radial `R4` in the canonical alphabet of the wheel falls on all previously missing neighbouring folios (`f57r`, `f58`, `f66r`, `Hand 4`, `A`), as does the coupling of the 15 blocks of the `f66r` column to the sectors of the marginal signs `R2/R4`.
