# `pointer-before-inputs` - a check of the cell of `TABLE.toml`

```toml
datum = "2026-12-27"
jmeno = "lab_pointer_before_inputs"
rodina = "astrolab_lab"
co = "A check of the cell pointer-before-inputs of TABLE.toml (the rule inputs [10, 13] -> P1 after the space), on the clean pages f66r and f85r1 and in Currier B prose."
otazka = "Does the rule inputs [10, 13] -> P1 after the space write the clean pages, and does it add anything over the seam-paired null in Currier B?"
mira = "Number of mid-line words (col >= 1) forbidden by the rule on the clean pages and in Currier B prose; pair_pass and z against the seam_matched null (200x) with and without fix[10,13]."
nula = "seam_matched null (200x), ZL + IT."
kontrola = "Round-trip 200/200 for all 6 variants (switching off pointer-before-inputs raises unambiguity from 138/200 to 168/200); positive control PLANT_FIX from Frame.write: forbidden mid-line words (col >= 1) exactly 0/754 (0.00 %) (col = 0: 6/88 = 6.82 %); pair_pass against the seam_matched null 100.00 % vs 76.14 % ± 1.12 % (z = +21.34, p = 0/200)."
skript = "data/results/2026-12-27_lab_pointer_before_inputs/machine.py"
verdikt = "no"
vysledek = "The rule inputs [10, 13] -> P1 forbids 17 mid-line words on the clean pages (15 on input 10, 2 on input 13: daiin, dy, ypchdy, ypchdar, rotaiin) and in Currier B 450 / 462 direct counterexamples (ZL 450/11701 = 3.85 %, IT 462/11319 = 4.08 %, against 0 in PLANT_FIX), and over the seam-paired null it adds nothing (across=1: ZL z = +1.67 vs no-fix +1.59, IT z = +0.95 vs +1.17); the cell is excluded."
fakta = []
skripty = ["data/results/2026-12-27_lab_pointer_before_inputs/machine.py"]
soubory = ["data/results/2026-12-27_lab_pointer_before_inputs/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-27_pointer_before_inputs), author neon_astrolab, 27 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `table.py` of `data/results/2026-12-24_astrolab_lab/`.

**Cell:** `pointer-before-inputs` - excluded (`f66r.68`, `f85r1.31`)

## Anchors on the clean pages (`f66r`, `f85r1`)
- The rule `inputs [10, 13] -> P1` after the space directly forbids writing **17 words in the middle of a line** (`15` on input 10, `2` on input 13):
  - `f66r.68`: `ol daiin daiin` - with `pointer-before-inputs` it has `0` readings, **without it `1` reading** (`d(P3)->ai(P2)->i(P1)->n(P4)` and `after(P4)=P3`). It blocks `daiin` in the same way in `f66r.61`, `f66r.62`, `f66r.74`, `f85r1.4`, `f85r1.8`, `dy` in `f85r1.20` and `rotaiin` in `f66r.55`.
  - `f85r1.31`: `shdar ypchdar` and `dar ypchdy` - both require input 13 on `P4` in the middle of a line, so neither narrowing to input 13 alone (nor the narrowing `I594` for `daiin`/`dy`) holds.

## Machine, calibration (`PLANT_FIX`) and an honest null (`ZL` + `IT`)
- **Round-trip:** `200/200` for all 6 variants; switching off `pointer-before-inputs` raises unambiguity from `138/200` to `168/200`.
- **Positive control (`PLANT_FIX` from `Frame.write`):** forbidden words in the middle of a line (`col >= 1`) are exactly **`0/754` (`0.00 %`)** (at `col = 0`: `6/88` = `6.82 %`); `pair_pass` against the `seam_matched` null `100.00 %` vs `76.14 % ± 1.12 %` (`z = +21.34`, `p = 0/200`).
- **Currier B prose (`P*`):**
  - Forbidden words at `col >= 1` are in `ZL` **`450/11701` (`3.85 %`)** (`440` input 10, `10` input 13) and in `IT` **`462/11319` (`4.08 %`)** (`450` input 10, `12` input 13).
  - Against the `seam_matched` null (`200x`) `fix[10,13]` (nor `10` or `13` alone) adds nothing over `no-fix`:
    - `across=1`: `ZL` `z = +1.67` (`11/200`) vs `no-fix` `+1.59` (`14/200`); `IT` `z = +0.95` (`32/200`) vs `no-fix` `+1.17` (`24/200`).
    - `across=0`: `ZL` `z = -1.29` (`185/200`); `IT` `z = -2.21` (`198/200`).

## Conclusion
`pointer-before-inputs` (`[10, 13] -> P1`) forbids mid-line frequent words of the clean pages (`daiin`, `dy`, `ypchdy`, `ypchdar`), in Currier B (`ZL` and `IT`) has `450`/`462` direct counterexamples (vs `0` in `PLANT_FIX`) and adds nothing over the seam-paired null -> the cell `pointer-before-inputs` is `excluded`.
