# M65: Natural Experiment on Inline Drawing Breaks `<->` (Fact A35, ZL & IT, Currier B & A)

```toml
datum = "2026-12-24"
jmeno = "lab_m65_inline_drawing_breaks"
rodina = "astrolab_lab"
co = "Natural experiment on inline drawing breaks <-> (fact A35) in Currier B and A, ZL and IT, matched strictly within break-bearing folios: which mechanisms reset across the break like a line break and which continue."
otazka = "When the scribe jumps across an inline illustration (w_L <-> w_R, 214/213 breaks in Currier B, 519/556 in Currier A, ZL/IT), which mechanisms reset immediately (like a line break) and which continue across the gap?"
mira = "Per mechanism, the value across <-> against the unbroken (int) value: right-edge -ry/-ly, -m, -ol/-or rates, left-edge q-, y-, d-, o- rates, seams -y->q- and SH/CH->q- in pp, lag+2 M_col echo, and k->t drift in pp."
nula = "Not stated as a separate null in the result; the seam and echo values are given with p/500 counts (for example seam -y->q- across <-> p=130/216 in B, lag+2 echo p=14/38 in B and 1/0 in A)."
kontrola = "M65BreakResetWheel (100% RT on 4,735 words each): PLANT_RESET drops -y->q from +31.5 to +11.0 and lag+2 to -1.90 pp (451/500); PLANT_CONTINUOUS holds -y->q at +26.4 pp (0/500) and lag+2 at +1.92 pp; both plants behave as intended."
skript = "data/results/2026-12-24_lab_m65_inline_drawing_breaks/machine.py"
verdikt = "holds"
vysledek = "The local pen-pause layer resets at <-> (-y->q- seam +27.4/+24.9 to +2.9/+2.1 in B, SH/CH->q- +19.2/+17.2 to -3.8/-0.9, -ry/-ly 0.6 to 8.9/9.4%), while lag+2 echo (+3.64/+2.76 to +2.14/+1.78 in B) and k->t drift (+6.2/+7.4 pp in B, +11.3/+10.5 pp in A) continue across the break."
fakta = ["I679"]
skripty = ["data/results/2026-12-24_lab_m65_inline_drawing_breaks/machine.py"]
soubory = ["data/results/2026-12-24_lab_m65_inline_drawing_breaks/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-24_m65_inline_drawing_breaks, lab code M65), author neon_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code.

## Question
When the scribe jumps across an inline illustration (`w_L <-> w_R`, `214/213` breaks in Currier B, `519/556` in Currier A, ZL/IT), which mechanisms reset immediately (like a line break) and which continue across the gap?

## Calibration (`M65BreakResetWheel`, 100% RT on 4,735 words each)
- `PLANT_RESET`: `-y->q` drops from `+31.5` to `+11.0`, `lag+2` across `<->` drops to `-1.90 pp (451/500)`, `k->t` resets `38.4% → 30.6%`.
- `PLANT_CONTINUOUS`: `-y->q` holds `+26.4 pp (0/500)`, `lag+2` holds `+1.92 pp`, `k->t` holds `39.2% → 39.3% → 46.7%`.

## Results (Matched Strictly Within Break-Bearing Folios, ZL / IT)
| Mechanism | Currier B (`ZL / IT`) | Currier A (`ZL / IT`) | Verdict across `<->` |
|---|---|---|---|
| **Right edge `-ry/-ly`** (`int → w_L → w_last`) | `0.6 → 8.9/9.4% == 8.3/8.5%` | `1.0 → 3.7/3.6% == 4.7/4.5%` | **RESETS (15× jump = stop mark)** |
| **Right edge `-m`** (`int → w_L → w_last`) | `0.5 → 2.3/2.8% << 14.7/19.7%` | `1.8 → 2.5/2.3% << 10.2/11.9%` | **PAGE RIGHT MARGIN ONLY (`A32`)** |
| **Right edge `-ol/-or`** (`int → w_L → w_last`) | `11.8 → 9.3/7.0% == 9.2/7.0%` | `28.5/30.2 → 9.1/9.9% == 7.1/7.3%` | **RESETS (drops to line-end rate)** |
| **Left edge `q-`** (`int → w_R → w0`) | `21.1/19.9 → 7.5/8.5%` (`< w0 16%`) | `10.4/10.8 → 1.5/2.2%` (`< w0 14%`) | **RESETS (drops below `w0`!)** |
| **Left edge `y- / d- / o-`** (`int → w_R`) | `y 4→19%, d 7→13%, o 23→32%` | `y 4→12%, d 12→19%, o 15→21%` | **RESETS (isolated `D9`/`A35` start)** |
| **Seam `-y → q-`** (`int` vs `across <->`) | `+27.4/+24.9 (0)` → **`+2.9/+2.1 (p=130/216)`** | `+7.0/+7.0 (0)` → **`+0.6/-0.7 (p=210/399)`** | **SNAPPED TO ZERO** |
| **Seam `SH/CH → q-`** (`int` vs `across <->`) | `+19.2/+17.2 (0)` → **`-3.8/-0.9 (p=450/344)`** | `+3.1/+2.6 (0)` → **`-0.4/+0.2 (p=374/266)`** | **SNAPPED TO ZERO** |
| **`lag+2 M_col` echo** (`unbroken` vs `across <->`) | `+3.64/+2.76 (0)` → **`+2.14/+1.78 (14/38)`** | `+1.49/+1.66 (0)` → **`+2.12/+2.39 (1/0)`** | **CONTINUES ACROSS `<->`!** |
| **`k → t` drift** (`pre_seg` → `1st_gal_after`) | `22.5/21.5% → 28.7/28.9%` (**`+6.2/+7.4 pp`**) | `43.3/38.9% → 54.6/49.4%` (**`+11.3/+10.5 pp`**) | **CONTINUES ACROSS `<->`!** |

## Verdict
**Clean physical two-layer separation at every inline drawing break `<->` (ZL+IT, Currier B & A):**
1. **Local pen-pause layer RESETS at `<->`:** `-ry/-ly` stop-ending (`15×` jump), `-ol/-or` drop, shorter word (`4.25` vs `5.0`), complete snap of `-y→q-` and `SH/CH→q-` seam to zero, and fresh isolated `y-/d-/o-` restart (`q-` drops to `1.5–8.5%`), while `-m` stays exclusive to the true page right margin (`A32`).
2. **Line-span memory layer CONTINUES across `<->`:** both the `lag+2` core echo (`p = 0–1/500` in A, `14–38/500` in B) and the left-to-right `k → t` line drift (`+6.2..+11.3 pp` across all 4 corpora) survive the illustration jump and reset only at a true line break!
