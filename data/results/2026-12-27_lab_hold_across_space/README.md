# `hold-across-space` - a check of the cell of `TABLE.toml`

```toml
datum = "2026-12-27"
jmeno = "lab_hold_across_space"
rodina = "astrolab_lab"
co = "A check of the cell hold-across-space of TABLE.toml (the pointer is held across the space), on the clean pages f66r and f85r1 and in Currier B prose."
otazka = "Does the hand hold the pointer across the space, with a deterministic function (last_pointer, first_input) -> next_start under the pieces of the clean pages?"
mira = "Share of right neighbouring writable pairs on the clean pages; on Currier B prose the share of hold+fix against line_shuffle and against seam_matched, with z and p out of 200."
nula = "line_shuffle and seam_matched (a null paired by the seam), ZL + IT."
kontrola = "Round-trip 200/200 for all 6 variants of the transition across the space (delta in {0, -1, +1, +2}, with and without pointer-before-inputs); positive control PLANT_HOLD from write(): 100.00 % vs line_shuffle 66.40 % ± 1.47 % (z = +22.90, p = 0/200) and vs seam_matched 74.57 % ± 1.14 % (z = +22.36, p = 0/200)."
skript = "data/results/2026-12-27_lab_hold_across_space/machine.py"
verdikt = "no"
vysledek = "The apparent signal of hold-across-space over line_shuffle (+7.1σ) is entirely the general seam E_t -> P_{t+1}: under the seam-paired null it is z = -1.43 (ZL, p = 186/200) and z = -2.05 (IT, p = 195/200), no other fixed constant across the space passes (z = -1.76..+1.90), and on the clean pages only 97/180 (53.9 %) of neighbouring pairs pass, with 16/31 unambiguous pairs in direct collision; the cell is excluded."
fakta = []
skripty = ["data/results/2026-12-27_lab_hold_across_space/machine.py"]
soubory = ["data/results/2026-12-27_lab_hold_across_space/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-27_hold_across_space), author neon_astrolab, 27 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `table.py` of `data/results/2026-12-24_astrolab_lab/`.

**Cell:** `hold-across-space` - excluded (`f66r.51`, `f85r1.3`, `f85r1.5`, `f85r1.24`)

## Anchors and collisions on the clean pages (`f66r`, `f85r1`)
- Under the `pieces` of `TABLE.toml`, `hold-across-space` + `pointer-before-inputs` passes only `97/180` (`53.9 %`) of neighbouring writable pairs.
- `16/31` unambiguous pairs `(final pointer, first input of the next word)` have a direct collision:
  - `(P2, input 1)`: `f66r.51 okedy->qokeedy` and `qokeedy->qokal` force `P3`, whereas `f66r.51 okedy->qokshd`, `f85r1.3 qotedy->qokchdy` and `f85r1.24 sheekeey->qokedy` force `P2`.
  - `(P2, input 14)`: `f85r1.5 kedy->tedy->tdam` forces `P1`, whereas `f66r.61 chedy->lkarol` forces `P4`.
- No deterministic function `(last_pointer, first_input) -> next_start` writes the clean page under these pieces.

## Machine, calibration (`PLANT`) and an honest null (`ZL` + `IT`)
- **Round-trip:** `200/200` for all 6 variants of the transition across the space (`delta in {0, -1, +1, +2}`, with and without `pointer-before-inputs`).
- **Positive control (`PLANT_HOLD` from `write()`):** `100.00 %` vs `line_shuffle` `66.40 % ± 1.47 %` (`z = +22.90`, `p = 0/200`) and vs `seam_matched` `74.57 % ± 1.14 %` (`z = +22.36`, `p = 0/200`).
- **Currier B prose (`P*`), `hold+fix` (`TABLE.toml`):**
  - `ZL` (`n = 6627`): `55.18 %` vs `line_shuffle` `51.57 %` (`z = +7.09`), but vs **`seam_matched`** `55.51 % ± 0.23 %` (`z = -1.43`, `p = 186/200`).
  - `IT` (`n = 6232`): `55.01 %` vs `line_shuffle` `51.07 %` (`z = +7.30`), but vs **`seam_matched`** `55.51 % ± 0.25 %` (`z = -2.05`, `p = 195/200`).
- **Clean test with a fixed last sign:** after `-y`, `end P2` (`n = 2089`) gives the distribution `P1..P4 = [19.6, 30.4, 36.4, 13.5] %` and `end P4` (`n = 26`) `[19.2, 30.8, 38.5, 11.5] %` (the same for `-l` and in `IT`).
- Not a single other fixed constant across the space (`step -1`, `+1`, `+2`) passes over the `seam_matched` null (`z = -1.76..+1.90`).

## Conclusion
The apparent signal of `hold-across-space` over `line_shuffle` (`+7.1σ`) is 100 % only the general seam `E_t -> P_{t+1}`. Holding the pointer across the space alone is below the seam-paired null (`ZL` and `IT`) and in direct conflict with `f66r.51`, `f85r1.3`, `f85r1.5`, `f85r1.24` -> the cell `hold-across-space` is `excluded`.
