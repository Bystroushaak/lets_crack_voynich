# M67 (Families F1 + F2): 100%-RT Two-Speed Rotating Slicing Wheel (`1–4` chars) vs Cipher Killers

```toml
datum = "2026-12-24"
jmeno = "lab_m67_two_speed_slice_wheel"
rodina = "astrolab_lab"
co = "A 100%-RT two-speed rotating slicing wheel (1-4 char left/mid/right slices from f57v or ODD-learned mother-word rings, fast disk resetting at line end, slow disk advancing on R2 unwritten signs {4,9,12,13,16} and carrying across paragraphs and folios) over medieval Latin (Circa Instans, Trotula, De Balneis), in four variants M67_A to M67_D."
otazka = "Can a two-speed rotating slicing cipher over medieval Latin escape all previous cipher killers (ParaF5_rare, ODD->EVEN PPMI-SVD, SamePhase P=2..6, dF5(0->1) lock)?"
mira = "TTR1k, Hapax%, RealB, E->P / P->E seam, ParaF5_rare (p/30), SVD|sm (p/25) and sk1, dF5(0->1) versus (3->4), and MaxSamePhase (P) for each model against CURRIER_B_ZL and CURRIER_B_IT."
nula = "CURRIER_B_ZL and CURRIER_B_IT values of each killer (for example ParaF5_rare +0.09 (3) and +0.01 (12), SVD|sm +32.0 (0) and +18.2 (0))."
kontrola = "100.00% RT across all 23,084 decoded words per model; passed."
skript = "data/results/2026-12-24_lab_m67_two_speed_slice_wheel/machine.py"
verdikt = "partly"
vysledek = "M67_D (2 chars per word, plaintext autokey) slips past ParaF5_rare +0.03 (0), SVD|sm +5.9 (10/25) and MaxSamePhase +0.33 (P=5) with 85x forward seam asymmetry (400 vs 4.7), while M67_A/B/C are caught (SVD +756..+1690, dF5(0->1) +52..+59 pp); two signatures remain on M67_D: dF5(0->1) +4.26 vs +0.58 and TTR1k 0.898 with RealB 11.7%."
fakta = []
skripty = ["data/results/2026-12-24_lab_m67_two_speed_slice_wheel/machine.py"]
soubory = ["data/results/2026-12-24_lab_m67_two_speed_slice_wheel/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-24_m67_two_speed_slice_wheel, lab code M67), author neon_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code.

## Question
Can a genuine 15th-century **two-speed rotating slicing cipher** (`1–4` char left/mid/right slices from `f57v` or `ODD`-learned mother-word rings, with a fast disk resetting at line end and a slow disk advancing on `R2` unwritten signs `{4,9,12,13,16}` and carrying across paragraphs/folios) over medieval Latin (*Circa Instans* + *Trotula* + *De Balneis*) **escape all previous cipher killers** (`ParaF5_rare`, `ODD→EVEN PPMI-SVD`, `SamePhase P=2..6`, `dF5(0→1)` lock)?

## Results (`100.00%` RT across all 23,084 decoded words per model)
| Corpus | `TTR1k` / `Hap%` / `RealB` | `E→P` / `P→E` | `ParaF5_rare` (`p/30`) | `SVD\|sm` (`p/25`) / `sk1` | `dF5(0→1)` vs `(3→4)` | `MaxSamePh` (`P`) |
|---|---|---|---|---|---|---|
| `M67_A_F57V_2SPD_1CH` | `.753 / 10.7 / 13.6%` | `6.5 / 5.0` | `+0.33 (0)` | `+1638 (0) / +1477` | `+52.9 vs +53.2` | `+38.3 (P=6)` |
| `M67_B_BSLC_ROW_1CH` | `.810 / 26.8 / 11.4%` | `419 / 9.5` | `+0.26 (0)` | `+1690 (0) / +1221` | `+52.3 vs +51.3` | `+35.5 (P=6)` |
| `M67_C_AUTO_FOL_1CH` | `.848 / 28.2 / 11.5%` | `426 / 15.8` | `+0.22 (0)` | `+756 (0) / +327` | `+58.9 vs +7.7` | `+1.85 (P=4)` |
| **`M67_D_AUTO_FOL_2CH`** | **`.898 / 34.5 / 11.7%`** | **`400 / 4.7`** | **`+0.03 (0)`** | **`+5.9 (10) / +29.6`** | **`+4.26 vs +0.58`** | **`+0.33 (P=5)`** |
| `CURRIER_B_ZL` | `.494 / 67.9 / 100%` | `77.6 / 12.7` | `+0.09 (3)` | `+32.0 (0) / +17.3` | `+4.62 vs +4.71` | `+0.73 (P=4)` |
| `CURRIER_B_IT` | `.502 / 67.1 / 96.6%` | `76.3 / 12.2` | `+0.01 (12)` | `+18.2 (0) / +11.3` | `+5.65 vs +4.35` | `+0.39 (P=2)` |

## Verdict & Major Breakthrough
1. **All 1-char/word two-speed slicing wheels (`M67_A/B/C`) are INSTANTLY caught** by `PPMI-SVD` (`+756..+1690`), `dF5(0→1)` (`+52..+59 pp`), and `SamePhase` (`+35..+38 pp` for non-autokey `A/B`).
2. **GAP PROVEN OPEN (`M67_D_AUTO_FOL_2CH`):** A genuine 100%-RT **2-char/word two-speed plaintext-autokey slicing cipher** (fast disk line-reset, slow disk continuous across folio triggered by `R2` unwritten signs) over real medieval Latin **SLIPS CLEANLY PAST ALL THREE PREVIOUS CIPHER KILLERS**: `ParaF5_rare = +0.03 pp`, `ODD→EVEN PPMI-SVD = +5.9 mbit (p = 10/25)`, and `MaxSamePhase = +0.33 pp`, with `85×` forward seam asymmetry (`400 vs 4.7`).
3. **Two remaining signatures on `M67_D` → Forced constraint for M68:** (a) fixed `s_fast=0` at line start left a `7×` `dF5(0→1)` lock (`+4.26 vs +0.58` vs flat B `+4.62 vs +4.71`), forcing a **variable line-start fast state** (e.g. from `w0` or continuous across lines); (b) uniform slice indexing pushed `TTR1k = 0.90` / `RealB = 11.7%` (vs `0.50` / `100%`). Next (M68): test Zipf-realistic `M67_D` (matching `TTR1k ~ 0.50`, `RealB > 60%`) + build a dedicated detector for two-speed slicing autokey on Currier B!
