# M98 (Task 26): The literal `f57v` (10 `v`-beaks + `308°` + slicing of `1–4` signs) against `Hand 4` (Astro/Zodiac)

```toml
datum = "2026-12-25"
jmeno = "lab_m98_f57v_10beaks_vs_hand4_astro"
rodina = "astrolab_lab"
co = "The literal `f57v` (10 `v`-beaks, mark `308°`, slicing of 1-4 signs) tested against `Hand 4` (Astro/Zodiac), the Zodiac and Astro sections and Currier B, by radial 2-piece alignment and 10-beak alignment."
otazka = "Does the radial 2-piece and 10-beak alignment of the literal `f57v` hold on `Hand 4`, `Zodiac` and `Astro`, and which part of the book does the vocabulary of `f57v` belong to?"
mira = "`RAD2P_Tok`, `RAD2P_Typ`, `BEAK10` (excess in pp and p/300) on `Hand 4`, `Zodiac` rings and `Astro`; then a whole-book scan (`f1r..f116v`) by distance and `PME` match of the vocabulary of `f57v`."
nula = "`300x` pure circular rotation of `R1, R3, R4` (the independent rotation of the rings keeps the geometry of the gaps and the size of the tables, `1 411` vs `1 327`)."
kontrola = "100 % RT `PLANT_F57V` (`Hand 4`, `1 768` tokens): `RAD2P_Tok` sees `100 %` (`0/300`), `30 %` (`0/300`) and `10 %` (`6/300`); `RAD2P_Typ` and `BEAK10` see `100 %` (`0–2/300`) and `30 %` (`12–17/300`); `RAD_PME` and `ADJ_PR` are weak at `≤30 %` (`56–122/300`) = not assessable at a low share."
skript = "data/results/2026-12-25_lab_m98_f57v_10beaks_vs_hand4_astro/machine.py"
verdikt = "no"
vysledek = "The radial 2-piece and 10-beak alignment of the literal `f57v` fails at `≥30 %` strength on `Hand 4`, `Zodiac` and `Astro` as well (`ZOD_RINGS` type coverage under the rotation null, `196/300`; `AST_ALL` negative, `178–186/300`), yet the vocabulary of `f57v` codicologically belongs to Astro/Zodiac `f68–f72` and the neighbouring `f58r/v` (nearest leaf `f70v1`, `Dist 12.9/10.5 %`, `PME 0.865`)."
fakta = []
skripty = ["data/results/2026-12-25_lab_m98_f57v_10beaks_vs_hand4_astro/machine.py"]
soubory = ["data/results/2026-12-25_lab_m98_f57v_10beaks_vs_hand4_astro/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-25_m98_f57v_10beaks_vs_hand4_astro), author neon_astrolab, 25 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

**Run:** `2026-12-25` | **Code:** `machine.py` | **Output:** `run.txt` | **Author:** `neon_astrolab`

## Calibration and the trap of the measurement (`300x` pure circular rotation `R1, R3, R4`, `ZL` + `IT`)
- **An important correction of the null (the `DEALT` trap on `f57v`):** shuffling the items of `R4` at uneven angles (a continuous 4-word arc `186°–259°` vs crowded 1-sign signs) shrinks the table `RAD_2P` from `1 411` to `1 158 (0/300)` and produces a false hit `1/300` on `ZOD_RINGS`. A pure **independent rotation of the rings (`300x`)** keeps both the geometry of the gaps and the size of the tables (`1 411` vs `1 327`).
- **Strength of the 100 % RT `PLANT_F57V` (`Hand 4`, `1 768` tok.):** `RAD2P_Tok` sees `100 %` (`0/300`), `30 %` (`0/300`) and `10 %` (`6/300`); `RAD2P_Typ` and `BEAK10` see `100 %` (`0–2/300`) and `30 %` (`12–17/300`). `RAD_PME` and `ADJ_PR` are weak at `≤30 %` (`56–122/300`) = **not assessable** at a low share.

## Result (`300x` pure rotation of the rings, `ZL` + `IT`)
| Target | `Tok` | `RAD2P_Tok (ex, p)` | `RAD2P_Typ (ex, p)` | `BEAK10 (ex, p)` |
|---|---|---|---|---|
| `PLANT_30% (H4)` | 1 768 | `+7.30 pp (0/300)` | `+1.98 pp (12/300)` | `+5.72 pp (17/300)` |
| `HAND4_ALL (ZL/IT)` | 1 768 / 1 204 | `+1.45/+0.70 (68/107)` | `+1.03/+0.26 (37/130)` | `+2.68/+3.01 (59/40)` |
| `ZOD_RINGS (ZL/IT)` | 1 189 / 1 181 | `+3.37/+3.26 (27/20)` | **`-0.29/-0.20 (196/174)`** | `+1.32/+1.88 (113/94)` |
| `AST_ALL (ZL/IT)` | 1 403 / 1 359 | **`-0.35/-0.58 (178/186)`** | `+0.29/+0.07 (120/147)` | `+2.34/+1.67 (55/69)` |
| `CURRIER_B (ZL)` | 22 566 | `+2.20 pp (47/300)` | `+0.43 pp (29/300)` | `+3.44 pp (54/300)` |

## Whole-book scan (`f1r..f116v`, `ZL` + `IT`) and the forced condition
- **The radial 2-piece and 10-beak alignment of the literal `f57v` failed (at `≥30 %` strength) on `Hand 4`, `Zodiac` and `Astro` as well:** the type coverage of `ZOD_RINGS` is under the rotation null (`196/300`), `AST_ALL` negative (`178–186/300`).
- **The vocabulary of `f57v` nevertheless codicologically belongs to Astro/Zodiac `f68–f72` and to the neighbouring `f58r/v`:** the nearest leaf of the whole book is **`f70v1`** (`Dist 12.9/10.5 %`, `PME 0.865`, shares the rare `oteeody` and `otodal` from `R4`), then **`f70v2` (`PME 0.892/0.908`)**, `f68v1/v2`, `f69r` (`0.896`), `f72r2` and the immediate neighbour **`f58v`** (`#7`, `374` tok., `Dist 8.6/8.8 %`, against the back `f57r` `4.6 %`, `PME 0.597`).
