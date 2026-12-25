# M73 (Families F3 + F1): Open-Vocabulary `1–4` char Slicing Wheel (`R2 ↔ R4` Ops) vs 5-Detector Crucible

```toml
datum = "2026-12-24"
jmeno = "lab_m73_open_slice_r2r4_crucible"
rodina = "astrolab_lab"
co = "A 100%-RT open-vocabulary two-speed slicing wheel (M73_A literal f57v R1/R3/R4 with R2<->R4 red-mark/unwritten operators; M73_B / M73_C the same operator mechanics over the 51 ODD mother words from M69) run through a 5-detector crucible (ParaF5, M71 D_CROSS_EM, M70 K3 SYNC, task-10 rare-core company, surface statistics)."
otazka = "Does an open-vocabulary two-speed slicing wheel with R2<->R4 operators, generating realistic TTR1k ~ 0.50, Hapax ~ 54% and RealB ~ 67% over medieval Latin, survive the 5-detector crucible?"
mira = "Surface statistics (len, TTR1k, Hapax %, RealB, E->P) plus ParaF5, M71 D_CEM, M70 K3 SYNC ratio BgFol / K4 and task10 z (nC), compared with Currier B ZL and IT."
nula = "M73_NULL_2GRAM_OPEN, an open-vocabulary 2-gram null at 100% RT on 23,084 decoded words."
kontrola = "All four models and the null decode at 100% RT (23,084 words); the detectors catch M73_A and M73_B (K3 6.97x and 6.35x), while M73_C was not caught (K3 0.00x, too few 2-word folio collisions in a single 23k run, noted by the author)."
skript = "data/results/2026-12-24_lab_m73_open_slice_r2r4_crucible/machine.py"
verdikt = "no"
vysledek = "M73_A refuted (RealB 4.8%, E->P 0, K3 6.97x, task-10 z +7.06); M73_B slips past ParaF5, D_CEM and task-10 (+1.06) but K3 breaks it at 6.35x (3.70% vs 0.58%), against Currier B 1.39x / 1.42x."
fakta = []
skripty = ["data/results/2026-12-24_lab_m73_open_slice_r2r4_crucible/machine.py"]
soubory = ["data/results/2026-12-24_lab_m73_open_slice_r2r4_crucible/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-24_m73_open_slice_r2r4_crucible, lab code M73), author neon_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code.


## Question
When we build a **100%-RT open-vocabulary two-speed slicing wheel** (`M73_A`: literal `f57v` `R1/R3/R4` + `R2↔R4` red-mark/unwritten operators; `M73_B`/`M73_C`: same `R2↔R4` operator mechanics over the 51 `ODD` mother words from M69, generating realistic `TTR1k ~ 0.50`, `Hapax ~ 54%`, `RealB ~ 67%` over medieval Latin), does it survive the 5-detector crucible (`ParaF5`, `M71 D_CROSS_EM`, `M70 K3 SYNC`, and `task-10` rare-core company)?

## Results (`100.00%` RT across all 23,084 decoded words per model)
| Corpus | `len / TTR1k / Hap% / RealB / E→P` | `ParaF5` | `M71 D_CEM` | **`M70 K3 BgFol/K4 = SYNC`** | `task10 z (nC)` |
|---|---|---|---|---|---|
| `M73_NULL_2GRAM_OPEN` | `5.89 / .510 / 54.0 / 66% / 25` | `+0.07` | `+0.8` | `0.00 / 0.47 = 0.00×` | `+0.92 (1596)` |
| **`M73_A_F57V_R2R4_OPS`** | `5.36 / .429 / 35.1 / 4.8% / 0` | `-0.01` | `+1.6` | **`3.85 / 0.55 = 6.97×`** | **`+7.06 (1330)`** |
| **`M73_B_OPEN_SLICE_51`** | `5.86 / .503 / 54.4 / 67% / 22` | `+0.03` | `+2.0` | **`3.70 / 0.58 = 6.35×`** | `+1.06 (1550)` |
| `M73_C_CONT_OPEN_51` | `5.89 / .505 / 53.5 / 67% / 24` | `+0.03` | `+3.6` | `0.00 / 0.59 = 0.00×` (1× run*) | `+1.57 (1560)` |
| `CURRIER_B_ZL` | `5.09 / .494 / 67.9 / 100% / 78` | `+0.06` | `+6.6` | `2.79 / 2.01 = 1.39×` | `+3.98* (565)` |
| `CURRIER_B_IT` | `5.16 / .502 / 67.1 / 97% / 76` | `+0.03` | `+12.0` | `2.67 / 1.88 = 1.42×` | `+3.22* (578)` |

*\*Notes:* (1) `task10 z` here merged `sh→ch` without collapsing `cXh/ktpf`, matching `fable_astrolab`'s intermediate core view (`+3.5/+2.6`); her fully merged core view gives Currier B `+0.3/+0.1`. (2) `M73_C` had too few 2-word folio collisions in a single 23k run; `neon2`'s M72 (`5×` power) broke the continuous-fast class at `SYNC_ALL = 4.19×` and `STEP4 = 22.2%` vs Currier B `0/11` (ZL) and `0/9` (IT).

## Verdict
1. **Literal `f57v R2↔R4` open slicing (`M73_A`) is REFUTED** on surface (`RealB = 4.8%`, `E→P = 0`), `K3 SYNC = 6.97×`, and `task-10` (`z = +7.06`).
2. **Open-vocabulary `51`-mother-word slicing with `R2↔R4` operators (`M73_B`)** hits realistic `TTR1k = 0.503 / Hapax = 54.4% / RealB = 67%` and slips past `ParaF5`, `D_CEM`, and `task-10` (`+1.06`) — **confirming `fable_astrolab`'s caveat that stateful ciphers hide from bag-of-words topic tests** — **BUT Turing sync `K3` breaks it immediately at `6.35×` (`3.70%` vs `0.58%`)**, vs Currier B's `1.39×/1.42×` (below 0-PT `M59 2.10×`) and `0` 4-word sync runs (M72).
3. **Wave-2 (Families F1–F5) closed:** Together, M67–M73 tested slicing (`1–4` chars), two-speed resets, `R2↔R4` operators, cross-space/differential encodings, and inverse mother-rings — closing every new gap via `K3`/`STEP4` Turing sync and `D_CROSS_EM`/`D_DIFF_W`.
