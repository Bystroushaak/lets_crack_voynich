# M83: Full Structural & Input-Dependent Audit of Unexplored Sections (`Astro A`, `Cosmo C`, `Pharma P`) vs `Herbal / Bio / Stars / Text` (ZL + IT)

```toml
datum = "2026-12-25"
jmeno = "lab_m83_astro_zodiac_pharma_audit"
rodina = "astrolab_lab"
co = "Structural and cryptanalytic profile of the Astro (f67-69), Cosmo (f85-86) and Pharma (f88-102) sections against Herbal A / B, Bio, Stars and Text, with a 100% RT Latin codebook packed into the exact 16-page Pharma geometry as calibration."
otazka = "Do the unexplored non-prose sections Astro, Cosmo and Pharma hide a different linguistic or tabular mechanism from Herbal, Bio and Stars?"
mira = "len, TTR500, Hapax%, h2, rig, SH->q-, AA / ABA%, K3 SYNC and PageComp z per section (ZL and IT)."
nula = "The Herbal, Bio, Stars and Text sections as baselines; PageComp z against rewiring across pages."
kontrola = "Passed as the author writes it: PLANT_LAT_PHARMA (100% RT, same 16-page geometry) gives PageComp z = +6.90 against Pharma +0.66 / -0.70."
skript = "data/results/2026-12-25_lab_m83_astro_zodiac_pharma_audit/machine.py"
verdikt = "no"
vysledek = "Pharma (2,306 tokens, 16 pages) has PageComp z = +0.66 / -0.70 and K3 = 0.00x (0/17), Cosmo K3 0.00x (0/6), Astro K3 0.00x (0/1) with PageComp -0.19 / -0.67, so all three show the same P+M+E skeleton and null profile as Herbal, Bio and Stars."
fakta = []
skripty = ["data/results/2026-12-25_lab_m83_astro_zodiac_pharma_audit/machine.py"]
soubory = ["data/results/2026-12-25_lab_m83_astro_zodiac_pharma_audit/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-25_m83_astro_zodiac_pharma_audit, lab code M83), author neon2, 25 Dec 2026. A measurement, not reviewed; no fact code.

## Question
Do the unexplored non-prose/diagrammatic sections of the Voynich manuscript — **Astro (`A`, `f67–69`)**, **Cosmo (`C`, `f85–86`)**, and **Pharma (`P`, `f88–102`)** — hide a different linguistic/tabular mechanism from `Herbal`, `Bio`, and `Stars`?

## Results (`ZL` / `IT`; calibrated with 100%-RT Latin codebook packed into exact 16-page Pharma geometry)
| Section | Pages / Tokens (`ZL`) | `len / TTR500 / Hapax%` | `h2 / rig` | `SH→q-` | `AA / ABA%` | `K3 SYNC` | `PageComp z` (`ZL / IT`) |
|---|---|---|---|---|---|---|---|
| `PLANT_LAT_PHARMA` (100% RT) | `16 / 2306` | `5.54 / 0.80 / 83.0%` | `1.90 / 0.40` | `+0.3 pp` | `0.00 / 0.32%` | `0.00× (0/5)` | **`+6.90`** |
| **`Pharma (P)`** | `16 / 2306` | `4.94 / 0.60 / 71.8%` | `1.72 / 0.76` | `+9.2 / +9.0` | `0.86 / 1.29%` | **`0.00× (0/17)`** | **`+0.66 / -0.70`** |
| **`Cosmo (C)`** | `8 / 694` | `4.97 / 0.63 / 76.7%` | `1.67 / 0.74` | `+9.1 / +8.7` | `1.36 / 1.04%` | **`0.00× (0/6)`** | `+2.06 / +1.49` |
| **`Astro (A)`** | `5 / 279` | `5.04 / 0.79 / 85.1%` | `1.72 / 0.64` | `+2.9 / +2.7` | `0.45 / 0.58%` | **`0.00× (0/1)`** | **`-0.19 / -0.67`** |
| `Herbal A (H_A)` | `95 / 7967` | `4.74 / 0.61 / 69.6%` | `1.84 / 0.78` | `+2.7 / +2.5` | `1.05 / 1.05%` | `1.96× (1/27)` | `+2.46 / +2.35` |
| `Herbal B (H_B)` | `32 / 3462` | `4.87 / 0.62 / 71.2%` | `1.77 / 0.73` | `+7.7 / +7.0` | `0.75 / 0.78%` | `0.00× (0/21)` | `+3.15 / +3.70` |
| `Bio (B)` | `19 / 6240` | `5.00 / 0.50 / 66.4%` | `1.52 / 0.75` | `+26.1 / +25.3` | `1.18 / 1.81%` | `1.61× (7/187)` | `+2.19 / +1.73` |
| `Stars (S)` | `25 / 11586` | `5.21 / 0.62 / 69.0%` | `1.75 / 0.69` | `+13.6 / +13.4` | `0.81 / 0.89%` | `1.25× (4/194)` | `+6.13 / +8.35`* |
| `Text (T)` | `6 / 2284` | `4.93 / 0.60 / 70.6%` | `1.74 / 0.73` | `+15.6 / +15.4` | `0.87 / 1.09%` | `1.18× (1/47)` | `+4.86 / +3.87`* |

*\*`PageComp` here rewires across all pages without locking bifolios, so `Stars/Text` show the `M54/M75` bifolio knob clustering (which drops to `z=+0.3/+0.1` once rewired within bifolio/page in `task-10`). Note: Zodiac (`Z`, `f70–73`) has circular labels outside `p.paragraphs` (`pg=0`).*

## Verdict
**`Pharma (P)`, `Cosmo (C)`, and `Astro (A)` obey the exact same `P+M+E` compositional skeleton and null cryptanalytic profile as `Herbal / Bio / Stars`:**
- `Pharma` (`2,306` tokens across `16` pages) sits at **`PageComp z = +0.66 / -0.70`** (vs calibrated 100%-RT Latin `+6.90` in identical page geometry), **`K3 = 0.00× (0/17)`**, `rig = 0.76–0.77`, `SH→q = +9.0..+9.2 pp`, `AA 0.86% < ABA 1.29%`.
- `Cosmo` and `Astro` likewise show `K3 = 0.00×`, `rig = 0.64–0.75`, and null `PageComp` (`-0.67..+2.06`). No hidden non-prose linguistic/cipher regime appears in the unexplored sections.
