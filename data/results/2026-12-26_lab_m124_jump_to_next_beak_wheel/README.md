# M124 (Task 37): Jump to the next `v`-beak / 1-hit vernier `R1×R2` / seam jump of a quarter (`JumpToBeakWheel`, 100 % RT)

```toml
datum = "2026-12-26"
jmeno = "lab_m124_jump_to_next_beak_wheel"
rodina = "astrolab_lab"
co = "Three count-free jump machines over 15th-century Latin (vernier of `R1` and `R2`, text-driven jump to the next ending class, quarter jump after a hard boundary), tested against the local walls of Currier B and with a blind SA breaker."
otazka = "Do count-free jumps to the next beak reproduce the local walls, `K3/STEP4` and the periodic spectrum of Currier B, and does a blind breaker find a quarter jump after `-y/-n/-m` in B?"
mira = "Local walls (`E→P/P→E`, `SH→q`, `Hap%`, `TTR1k`, `AA / ABA`, `K3`, `STEP4`, `PF5r`, `LagPeak`, `LAG 3..17`) and a blind SA breaker of `J3_JUMP_Q_SEAM` on `probes.score()` (`EVEN` + 67 clean lines)."
nula = "`BaselineRulerModel` (`7.620` in the calibration) as the baseline of the ruler."
kontrola = "3x 100.0 % RT count-free machines (`assert read(write)==x`); `PLANT_J3_Q_SEAM` (100 % RT, true shift `sh=5`): the breaker recovers exactly `sh = 5` and beats `BaselineRulerModel` (`7.620`) by `-0.854 b/w` (`EVEN MDL = 6.767 b/w`)."
skript = "data/results/2026-12-26_lab_m124_jump_to_next_beak_wheel/machine.py"
verdikt = "no"
vysledek = "All 3 count-free jumps break the local walls of B (symmetric seam `1.0–1.3×`, `SH→q ≈ 0`, `Hapax 37–40 %`, `J1` has `AA=ABA=0`, `J2/J3` reverse `AA > ABA` and `J2` raises `K3=2.51×`), and the blind breaker of `J3` on B returns `sh = 0` and loses by `+0.23..+0.32 b/w` (against the calibration `sh=5, -0.854 b/w`)."
fakta = []
skripty = ["data/results/2026-12-26_lab_m124_jump_to_next_beak_wheel/machine.py"]
soubory = []
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-26_m124_jump_to_next_beak_wheel), author neon2, 26 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

- **3x 100.0 % RT count-free machines (no `+k` in the head) over 15th-century Latin (`assert read(write)==x`):**
  1. `J1_VERNIER_R1R2`: 3 beaks of `R1 (51)` against 4 beaks of `R2 (68)` (natural period 12 from M93, Zipf buckets of B).
  2. `J2_JUMP_NEXT_CH`: a text-driven uneven jump to the next occurrence of the ending class (`1..17` steps).
  3. `J3_JUMP_Q_SEAM`: a jump by a quarter (`+90°`) after a hard boundary `-y/-n/-m`.

## 1. Local walls, `K3/STEP4` and the periodic spectrum `LAG 3..17`

| Corpus | `E→P/P→E` | `SH→q` | `Hap%` | `TTR1k` | `AA / ABA` | `K3` | `STEP4` | `PF5r` | `LagPeak` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `J1_VERNIER_R1R2` | `11 (1.0×)` | `+0.8p` | `39.8%` | `0.530` | **`0.00 / 0.00`** | `1.52×` | `1/4` | `+0.30p` | `+0.41p (L4)` |
| `J2_JUMP_NEXT_CH` | `11 (1.3×)` | `-0.0p` | `39.7%` | `0.513` | **`1.17 / 0.54`** | **`2.51×`** | `2/12` | `-0.06p` | `+0.19p (L12)` |
| `J3_JUMP_Q_SEAM` | `11 (1.0×)` | `-1.4p` | `36.8%` | `0.514` | **`0.17 / 0.09`** | `0.94×` | `1/9` | `+0.18p` | `+0.24p (L12)` |
| `CURRIER_B_ZL / IT` | `249/234 (15×)` | `+16.5/+16.1p` | `67.9/67.1%` | `0.494/0.502` | **`0.92 / 1.02`** | `1.38×` | `0/15, 0/13` | `+0.45/+0.28p` | `+0.46 (L3)/+0.27 (L6)` |

## 2. Blind SA breaker `J3_JUMP_Q_SEAM` under the common ruler `probes.score()` (`EVEN` + 67 clean lines)
- **Calibration (`PLANT_J3_Q_SEAM`, 100 % RT, true shift `sh=5`):** the breaker recovers exactly **`sh = 5`** and beats `BaselineRulerModel` (`7.620`) by **`-0.854 b/w`** (`EVEN MDL = 6.767 b/w`)!
- **Currier B (`ZL` `LAT`/`ITA` & `IT` `LAT`):** in all runs the shift falls to **`sh = 0`** (no quarter jump after `-y/-n/-m`!) and it loses to `BaselineRulerModel` by **`+0.226..+0.251 b/w`** on `EVEN` and by **`+0.253..+0.319 b/w`** on the 67 clean lines.

## Verdict
**FAILED:** all 3 count-free jumps break the local walls of B (symmetric seam `1.0–1.3×`, `SH→q ≈ 0`, `Hapax 37–40 %`, `J1` has `AA=ABA=0`, `J2/J3` reverse `AA > ABA` and `J2` raises `K3=2.51×`), and the blind breaker of `J3` on B returns `sh = 0` and loses by `+0.23..+0.32 b/w` (against the calibration `sh=5, -0.854 b/w`).
