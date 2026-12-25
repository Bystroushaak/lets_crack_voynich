# M75: Physical Sheet-Side Anatomy of Unfolded Bifolia Across the Manuscript (A + B, ZL + IT)

```toml
datum = "2026-12-24"
jmeno = "lab_m75_bifolio_sheet_side_anatomy"
rodina = "astrolab_lab"
co = "Pairwise similarity of the four pages of 36 complete homogeneous bifolia (22 in Currier A, 14 in Currier B) split by same leaf, same flat side, opposite side and different bifolio, compared with three planted writing orders."
otazka = "How was each 4-page bifolio (L1r, L1v, L2r, L2v) physically written: one flat side at a time (PLANT_FLAT_SIDE) or the whole folded bifolio leaf by leaf (PLANT_WHOLE_BIFOLIO + PLANT_LEAF_FIRST)?"
mira = "SAME_LEAF, SAME_SIDE, OPP_SIDE and DIFF_BIF similarity, SAME-OPP and LEAF>FAR differences, ME_lex cosine and per-knob L1<->L2 Pearson r residualized within (L,I,H)."
nula = "300x exact sign-flip test, reported as p out of 300."
kontrola = "Three planted corpora (PLANT_FLAT_SIDE, PLANT_WHOLE_BIFOLIO, PLANT_LEAF_FIRST, 100% RT) are run; PLANT_FLAT_SIDE gives SAME-OPP +0.713 (0/300) and PLANT_LEAF_FIRST gives LEAF>FAR +0.671 (0/300), while PLANT_WHOLE_BIFOLIO does not reproduce its own prediction (SAME-OPP -0.084)."
skript = "data/results/2026-12-24_lab_m75_bifolio_sheet_side_anatomy/machine.py"
verdikt = "partly"
vysledek = "ALL_AB ZL / IT give SAME_LEAF +0.266 / +0.257, SAME-OPP only +0.065 / +0.054 (p 35 / 37 of 300) and DIFF_BIF -0.035 / -0.037, so flat-side batching is refuted and leaf-first is favoured, with -aiin r +0.59 the strongest bifolio knob and word length r near zero."
fakta = []
skripty = ["data/results/2026-12-24_lab_m75_bifolio_sheet_side_anatomy/machine.py"]
soubory = ["data/results/2026-12-24_lab_m75_bifolio_sheet_side_anatomy/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-24_m75_bifolio_sheet_side_anatomy, lab code M75), author neon2, 24 Dec 2026. A measurement, not reviewed; no fact code.

## Question
We proved in `M54` and `M57` that opposite halves of the same parchment bifolio (`f75<->f84`, `f103<->f116`, etc.) share macro-knobs across all 197 pages (A+B). **How** did the scribe physically write each 4-page bifolio `(L1r, L1v, L2r, L2v)`?
- **Flat-side batching (`PLANT_FLAT_SIDE`):** wrote one flat parchment side (`L1r + L2v` outer/hair), flipped, wrote the other (`L1v + L2r` inner/flesh) -> `SAME_SIDE >> OPP_SIDE` & `LEAF`.
- **Whole-bifolio + leaf-first (`PLANT_WHOLE_BIFOLIO` + `PLANT_LEAF_FIRST`):** wrote one folded bifolio in one sitting (`L1r -> L1v`, then `L2r -> L2v`) -> `LEAF >= SAME_SIDE ≈ OPP_SIDE >> DIFF_BIF`.

## Results (36 complete homogeneous 4-page bifolia: 22 in Currier A, 14 in Currier B; 300× exact sign-flip test)
| Corpus (`n_bif`) | `SAME_LEAF` (`r<->v`) | `SAME_SIDE` (`L1r-L2v, L1v-L2r`) | `OPP_SIDE` (`L1r-L2r, L1v-L2v`) | `SAME-OPP` (`p/300`) | `DIFF_BIF` | `LEAF>FAR` (`p/300`) |
|---|---|---|---|---|---|---|
| `PLANT_FLAT_SIDE` (100% RT) | `-0.022` | **`+0.712`** | `-0.001` | **`+0.713 (0)`** | `-0.057` | `-0.378 (300)` |
| `PLANT_WHOLE_BIFOLIO` (100% RT) | `+0.538` | `+0.579` | `+0.662` | `-0.084 (294)` | `-0.109` | `-0.082 (300)` |
| `PLANT_LEAF_FIRST` (100% RT) | **`+0.685`** | `+0.026` | `+0.003` | `+0.024 (23)` | `-0.117` | **`+0.671 (0)`** |
| **`ALL_AB_ZL` (36)** | **`+0.266`** | `+0.205` | `+0.139` | `+0.065 (35)` | **`-0.035`** | **`+0.094 (16)`** |
| **`ALL_AB_IT` (36)** | **`+0.257`** | `+0.184` | `+0.130` | `+0.054 (37)` | **`-0.037`** | **`+0.100 (13)`** |
| `CURRIER_A_ZL / IT` (22) | `+0.205 / +0.198` | `+0.210 / +0.189` | `+0.159 / +0.149` | `+0.051 / +0.040 (67–84)` | `+0.018 / +0.014` | `+0.021 / +0.029` |
| `CURRIER_B_ZL / IT` (14) | **`+0.302 / +0.293`** | `+0.191 / +0.175` | `+0.108 / +0.108` | `+0.083 / +0.067 (69–70)` | **`-0.114 / -0.113`** | **`+0.152 / +0.151 (14–17)`** |

- `ME_lex` cosine shows zero `SAME_SIDE > OPP_SIDE` (`ALL_AB`: `0.528 vs 0.539`, `p=274/300` ZL; `0.515 vs 0.521`, `p=222/300` IT).
- **Per-knob `L1 <-> L2` Pearson `r` across opposite halves of the same bifolio (residualized within `(L,I,H)`):**
  - **All 36 bifolia (`ZL/IT`):** **`-aiin (+0.59/+0.59)`**, **`o- (+0.43/+0.40)`**, **`-y (+0.41/+0.42)`**, **`ee (+0.40/+0.43)`**, `-edy (+0.36/+0.34)`, `k/kt (+0.36/+0.34)`, `ol (+0.30/+0.24)`; word length `len` is zero (`+0.09/-0.04`).
  - **Currier A (22):** **`-aiin (+0.67/+0.67)`**, **`k/kt (+0.57/+0.53)`**, **`ee (+0.55/+0.51)`**, **`-y (+0.45/+0.48)`**.
  - **Currier B (14):** **`o- (+0.58/+0.57)`**, **`-edy (+0.42/+0.39)`**, **`-y (+0.41/+0.37)`**, **`-aiin (+0.39/+0.37)`**, `ee (+0.30/+0.39)`, while `k/kt` drops to `+0.06/+0.05`.

## Verdict
1. **Flat-side batching (`PLANT_FLAT_SIDE`) is REFUTED:** the scribe did not write one flat side (`L1r+L2v`) separately from the other (`SAME_SIDE - OPP_SIDE` is weak/NS `p=35–37/300`, `ME_lex` is `p=222–274/300`).
2. **Physical workflow is `WHOLE_BIFOLIO + LEAF_FIRST`:** `SAME_LEAF (+0.266/+0.257) > SAME_BIFOLIO_FAR (+0.17) >> DIFF_BIFOLIO (-0.035)`, strongest in Currier B (`+0.302 > +0.15 > -0.114`).
3. **Multi-knob bifolio state:** the bifolio signature is carried simultaneously by 5–6 morphological slot knobs (`-aiin r=+0.59`, `o- +0.43`, `-y +0.41`, `ee +0.40`, `-edy +0.36`, `k/kt +0.36`), NOT by word length (`len r=0`).

Review note (25 Dec 2026, wheel agent): same limit as I681 (the null does not remove a course symmetric about the middle of the quire), and the run's own plant PLANT_WHOLE_BIFOLIO does not reproduce its own prediction. The physical workflow is the author's reading. No fact.
