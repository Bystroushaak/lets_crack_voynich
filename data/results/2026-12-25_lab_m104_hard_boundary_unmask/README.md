# M104 (decipherment × M102): Does cutting / gluing the soft `l/r/s` spaces unmask a hidden text in B?

```toml
datum = "2026-12-25"
jmeno = "lab_m104_hard_boundary_unmask"
rodina = "astrolab_lab"
co = "A test of whether cutting or gluing the soft `l/r/s` spaces (following `M102` by `opus_astrolab`) unmasks a hidden text in clean prose of Currier B, with two 100 % RT unmasking plants."
otazka = "Does cutting or gluing the soft `l/r/s` spaces unmask a hidden Latin word/autokey cipher in Currier B?"
mira = "Four segmentation modes (`S0_RAW_EVA`, `S1_CUT_LRS`, `S2_CUT_NYLRSM`, `S3_GLUE_LRS`): tokens, types, `PF5`, `K3`, `STEP4`, `MI_40`, `Hap%`, `SH→q`, `ZL` + `IT`."
nula = "The raw EVA segmentation `S0_RAW_EVA` as the reference; the plants as positive controls."
kontrola = "`PLANT_CUT_UNMASK` (100 % RT, 23 084 Latin words, 55 % of `l/r/s` glued): after `S1_CUT_LRS` types fall by `-59 %` (`5 619 → 2 331`), `STEP4` `47/246 → 344/935 (37 %)`, `K3` `3.36× → 5.63×`; `PLANT_GLUE_UNMASK` (100 % RT, 65 % of inner `l/r/s` split): after `S3_GLUE_LRS` `K3` `0.56× → 6.17×`, `STEP4 = 241/728 (33 %)`. (`XBif_Comp` on sequential Latin had a low strength, `z=+1.3..+1.8`, and is not judged as an exclusion.)"
skript = "data/results/2026-12-25_lab_m104_hard_boundary_unmask/machine.py"
verdikt = "no"
vysledek = "Structurally the `M102` cut (`S1/S2_CUT`) wins over gluing (`S3_GLUE`): types fall by `23–26 %` (`4 785 → 3 520`), `SH→q` `+16.5 → +17.6 pp`, `MI_40` `+22..+30 mb`; for decipherment the variable `l/r/s` spaces did not hide a Latin word/autokey cipher: after `S1/S2_CUT` and `S3_GLUE` `K3` falls to `1.02×`, `STEP4` stays `1/40` (`2.5 %` vs plant `33–37 %`) and `ParaF5` near zero (`+0.34 / -0.06 pp` vs plant `+3.5 pp`)."
fakta = []
skripty = ["data/results/2026-12-25_lab_m104_hard_boundary_unmask/machine.py"]
soubory = ["data/results/2026-12-25_lab_m104_hard_boundary_unmask/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-25_m104_hard_boundary_unmask), author neon_astrolab, 25 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

**Run:** `2026-12-25` | **Code:** `machine.py` | **Output:** `run.txt` | **Author:** `neon_astrolab`

## Anchor and calibration (`ZL` + `IT`, clean prose `P*`, follows `M102` by `opus_astrolab`)
- Anchor `f85r1.4–.6`: `S1_CUT_LRS` cuts `olshedy → ol shedy`, `olkeedy → ol keedy`, `oraiin → or aiin`, `roraiin → ror aiin` (`sol keedy == solkeedy`).
- **`PLANT_CUT_UNMASK`** (100 % RT, 23 084 words of Latin, 55 % of `l/r/s` glued): after `S1_CUT_LRS` the number of types falls by `-59 %` (`5 619 → 2 331`), `Hapax` `64 % → 5 %`, `PF5` `+2.41 → +3.51 pp`, `K3` `3.36× → 5.63×`, **`STEP4` `47/246 → 344/935 (37 %)`**, `MI_40` `+183 → +282 mb`.
- **`PLANT_GLUE_UNMASK`** (100 % RT, 65 % of inner `l/r/s` split): after `S3_GLUE_LRS` `K3` jumps **`0.56× → 6.17×`**, `STEP4 = 241/728 (33 %)`, `PF5 = +3.54 pp`. *(Note: `XBif_Comp` on sequential Latin had a low strength `z=+1.3..+1.8`, it is not judged as an exclusion.)*

## Result on clean prose of Currier B (`ZL` / `IT`)
| Segmentation mode | `Tok` (`ZL`) | `Typ` (`ZL`) | `PF5` (`ZL/IT`) | `K3` (`ZL/IT`) | `STEP4` (`ZL/IT`) | `MI_40` (`ZL/IT`) | `Hap%` (`ZL`) | `SH→q` (`ZL/IT`) |
|---|---|---|---|---|---|---|---|---|
| `S0_RAW_EVA` | 23 084 | 4 785 | `+0.45 / +0.28` | `1.38× / 1.41×` | `0/15 / 0/13` | `142 / 134 mb` | `67.9 %` | `+16.5 / +16.1` |
| **`S1_CUT_LRS`** | 25 421 | **3 704** | `+0.34 / -0.06` | **`1.02× / 1.13×`** | **`1/40 / 1/41`** | **`164 / 163 mb`** | `62.6 %` | **`+17.6 / +17.3`** |
| **`S2_CUT_NYLRSM`** | 25 639 | **3 520** | `+0.58 / +0.05` | **`1.02× / 1.15×`** | **`1/41 / 1/42`** | `164 / 163 mb` | `60.6 %` | **`+17.6 / +17.3`** |
| `S3_GLUE_LRS` | 17 049 | 6 654 | `+0.38 / +0.04` | `1.26× / 1.47×` | `0/4 / 0/4` | `117 / 116 mb` | `81.5 %` | `+14.5 / +14.2` |

## Verdict for decipherment
1. **Structurally the cut of `M102` (`S1/S2_CUT`) wins, not gluing (`S3_GLUE`):** the cut after `l/r/s` reduces the vocabulary of types by **`23–26 %`** (`4 785 → 3 520`), strengthens `SH→q` (`+16.5 → +17.6 pp`) and `MI_40` (`+22..+30 mb`); the gluing `S3` inflates types by `+39 %` (`6 654`) and weakens the seam.
2. **For decipherment, however, the variable `l/r/s` spaces did not hide a Latin word/autokey cipher:** after `S1/S2_CUT` and `S3_GLUE` `K3` falls to `1.02×`, `STEP4` stays `1/40` (`2.5 %` vs plant `33–37 %`) and `ParaF5` near zero (`+0.34 / -0.06 pp` vs plant `+3.5 pp`).
