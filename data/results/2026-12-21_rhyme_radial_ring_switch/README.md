# Radial Ring-Switching of 1-Substitution Rhyming Neighbors on Physical `f57v` (`rym_stridani_prstencu`) (I632)

```toml
datum = "2026-12-21"
jmeno = "rhyme_radial_ring_switch"
rodina = "rhyme_radial"
co = "Direct physical f57v test of open theory rym_stridani_prstencu (RemoteFox 31 Oct - 1 Nov 2026; box.sources.wheel.glyphs + box.wheel.arcs): whether 1-substitution rhyming neighbors on the same manuscript line draw their differing single unit (Track A) or contextual piece len >= 2 (Track B) from items standing radially above each other across different rings (r_1 != r_2) at drawn alignment (Delta=0) or at a single fixed relative rotation Delta* (Track C, odd->even)"
otazka = "Do 1-substitution rhyming neighbors on the same line (e.g. otar/okar, qokeedy/qoteedy, chedy/shedy) take their differing unit or contextual piece (len >= 2) from items standing radially above each other across different rings of physical f57v more often than under 200x RING_ROT, DEALT_MATCHED, and NON_ADJ_SAME_PAGE?"
mira = "Pre-registered H_rhyme_radial_switch (>=196/200 against all 3 nulls in both ZL_B and IT_B; Currier A reported alongside): Track A single-unit glyph_density, Track B contextual piece_density & piece_any5 (<=5 deg), Track C odd->even fixed Delta* piece_density & glyph_density across (R1,R3), (R1,R4), (R3,R4), and D12_34"
nula = "200x RING_ROT (independent uniform rotation of each ring), 200x DEALT_MATCHED (whole-item circular shuffle preserving item spans), 200x NON_ADJ_SAME_PAGE (same per-page count of non-adjacent 1-sub rhymes on the same page)"
kontrola = "Three 50%-wheel / 50%-noise controls on ZL_B per-page counts: PLANT_PIECE_0 passes Track B 200/200 on density (14.66% vs 5.23-5.50%) and 199-200/200 on any5 (79.86% vs 53.4-56.2%); PLANT_GLYPH_0 misses Track A gate (144-159/200 -> Track A marked not evaluable); PLANT_PIECE_90 blindly recovers exact Delta*=90 deg and passes DEAL 200/200 (20.85% vs 11.31%) but misses NA (10/200 vs 25.57% -> Track C against NA underpowered on R1_R4)"
skript = "data/results/2026-12-21_rhyme_radial_ring_switch/rhyme_radial_ring_switch.py"
verdikt = "partly"
vysledek = "Partial test of rym_stridani_prstencu: the theory's own single-sign form (k<->t on different rings at one angle) is not evaluable here (Track A control PLANT_GLYPH_0 fails its gate at 144-159/200; motivating k<->t sits at 4.38% ROT 81/200, DEAL 86/200); the contextual-piece form (Track B, len >= 2, drawn alignment Delta=0, where PLANT_PIECE_0 passes 199-200/200 on all 3 nulls) is cleanly refuted on Currier B (density 5.63%/5.71% ROT 124 DEAL 125-126 NA 141-159; any5 64.82%/64.66% ROT 148-157 DEAL 154-167 NA 196-199) and Currier A (4.61%/4.38%, 50-145/200); the free-Delta form (Track C, odd->even) is refuted against dealt rings (0/4 real Currier B ring pairs pass both transcriptions; PLANT_PIECE_90 passes DEAL 200/200 at exact Delta*=90 deg) and underpowered against non-adjacent pairs on R1_R4 (PLANT_PIECE_90 NA 10/200)."
fakta = ["I632"]
skripty = ["data/results/2026-12-21_rhyme_radial_ring_switch/rhyme_radial_ring_switch.py"]
soubory = [
  "data/results/2026-12-21_rhyme_radial_ring_switch/plan.md",
  "data/results/2026-12-21_rhyme_radial_ring_switch/rhyme_radial_tracks_ab.tsv",
  "data/results/2026-12-21_rhyme_radial_ring_switch/rhyme_radial_track_c.tsv",
]
data_v_gitu = true
vyplneno = true
```

Directly loads exact glyph-span intervals from `box.sources.wheel.glyphs(ring)` (`rings = 1, 2, 3, 4`) and uses `box.wheel.arcs`. Pre-registration: [plan.md](plan.md) (committed before code at `e111fde5`, seed `20261221`, zero parameter deviations). `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication). Directly tests the open theory `rym_stridani_prstencu` in `docs/teorie/teorie.toml` (left open by `I249` and `I304`).

## 1. Pre-Registered Verdicts — By the Letter First

Summary verdict (`verdikt = "partly"`): **the theory's own single-sign form (`k↔t` on different rings at one angle) is not evaluable here (Track A control fails its gate); the contextual-piece form (`len >= 2`, drawn alignment) is refuted; the free-`Delta` form is refuted against dealt rings and underpowered against non-adjacent pairs.**

1. **Track A (Single-Unit Glyphs `(a, b)` at drawn `Delta = 0°` — the theory's own single-sign form):** **`Not evaluable` (control gate missed).**
   - `PLANT_GLYPH_0` (`50%` wheel / `50%` noise on `n = 312` pairs) reaches only `4.41%` (`ROT 159/200`, `DEAL 144/200`, `NA 157/200` on `R134`), below the `196/200` gate because isolated single letters occur frequently all around all rings (`2,334` aligned cross-ring unit pairs), diluting single-unit density to `~4.2–4.3%`. For completeness, real Currier B sits below the null means (`ZL_B 4.17%` `76/79/42`, `IT_B 4.15%` `80/75/34`), and the motivating `k ↔ t` pair sits near median on `R134` (`4.38%`, `ROT 81/200`, `DEAL 86/200`, `n = 48–50`) and below median on `R1234` (`3.56%`, `29/200` & `30/200`).
2. **Track B (Contextual Pieces `len >= 2` on `{1, 3, 4}` at drawn `Delta = 0°`):** **CONTROL GATE 100% MET → CLEANLY REFUTED (`0/4` corpora).**
   - `PLANT_PIECE_0` (`50%` true cross-ring radially aligned `len >= 2` pieces / `50%` `ZL_B` non-adjacent noise) passes every gate decisively: `piece_density = 14.66%` (`ROT 200/200 [5.50%]`, `DEAL 200/200 [5.23%]`, `NA 200/200 [5.28%]`) and `piece_any5 = 79.86%` (`ROT 199/200 [53.73%]`, `DEAL 200/200 [53.42%]`, `NA 200/200 [56.17%]`).
   - Real Currier B fails both `RING_ROT` and `DEALT_MATCHED`: `ZL_B` (`n = 253`) `density = 5.63%` (`ROT 124/200`, `DEAL 125/200`, `NA 141/200`), `any5 = 64.82%` (`ROT 157/200`, `DEAL 167/200`, `NA 196/200`); `IT_B` (`n = 249`) `density = 5.71%` (`ROT 124/200`, `DEAL 126/200`, `NA 159/200`), `any5 = 64.66%` (`ROT 148/200`, `DEAL 154/200`, `NA 199/200`). Currier A (`ZL_A`, `IT_A`) fails all three nulls (`density 4.61%/4.38%`, `any5 38.89%/39.53%`).
3. **Track C (Fixed Relative Rotation `Delta*`, `odd → even`):** **Refuted against `DEALT_MATCHED` (`0/4` real Currier B ring pairs pass in both transcriptions; `PLANT_PIECE_90` passes `DEAL 200/200` at exact `Delta* = 90°`) and underpowered against `NON_ADJ_SAME_PAGE` on `R1_R4` (`PLANT_PIECE_90` `10/200`).**
   - `PLANT_PIECE_90` (`50%` aligned on `R1_R4` at `Delta = +90°`) blindly recovers exact **`Delta* = 90°`** (`88°` on `D12_34`) and passes `DEALT_MATCHED 200/200` (`20.85%` vs `11.31%`), but misses `NON_ADJ_SAME_PAGE` (`10/200` vs `25.57%`) because real `ZL_B` non-adjacent rhymes already cluster at `25.5–26.3%` on `R1_R4` at `Delta = 128°` (so Track C against `NA` on `R1_R4` is underpowered for a 50% mix).
   - On real Currier B (`ZL_B` and `IT_B`), no ring pair passes `>= 196/200` on `DEALT_MATCHED` in both transcriptions (best is `R1_R4` `PIECE` at `Delta* = 128°`: `IT_B 197/200` vs `ZL_B 182/200`, and both sit below `NON_ADJ_SAME_PAGE` `15/200` ZL & `58/200` IT; `D12_34` `PIECE` gives `ROT 122–143/200`, `DEAL 49–125/200`, `NA 77–131/200`). Note: for 2-ring pairs `(R1,R3)`, `(R1,R4)`, `(R3,R4)`, `RING_ROT` is mathematically invariant under free `Delta` optimization (`N/A_2RING_INV`), so `RING_ROT` applies only to 3-ring `D12_34`.

## 2. Startup Sanity Checks

1. **`teorie.toml` radial examples verified from `box.sources.wheel.glyphs`:**
   - `karody` (`R1: 182.7–192.2°`) vs `tchor` (`R3: 181.9–196.2°`) `gap = 0.00°`, vs `teodar` (`R4: 175.2–197.8°`) `gap = 0.00°`.
   - `kedar` (`R3: 207.2–220.3°`) vs `otodal` (`R4: 202.7–224.1°`) `gap = 0.00°`.
   - `dkals` (`R1: 133.3–141.9°`) vs `chety` (`R3: 130.9–141.6°`) `gap = 0.00°`.
2. **Geometry & prefix-sum equivalence:** `RING_ROT` preserved exact item counts and spans on all 4 rings; `arc_dist` and O(1) prefix-sum `add_delta_interval` matched `box.wheel.arcs` and `delta_hit_mask` `100%` identically on `500/500` random arc pairs.

## 3. Track A & Track B Summary (`rhyme_radial_tracks_ab.tsv`, `200×` nulls)

| Track | Corpus | `n_elig` | `density` | `RING_ROT` | `DEALT_MATCHED` | `NON_ADJ_PAGE` | `any5` (`ROT / DEAL / NA`) | Status |
|---|---|---:|---:|---:|---:|---:|---|---|
| `B_PIECE_R134` | `ZL_B` | 253 | 5.63% | 124/200 (5.42%) | 125/200 (5.40%) | 141/200 (5.37%) | 64.82% (`157 / 167 / 196`) | **refuted** |
| `B_PIECE_R134` | `IT_B` | 249 | 5.71% | 124/200 (5.41%) | 126/200 (5.39%) | 159/200 (5.27%) | 64.66% (`148 / 154 / 199`) | **refuted** |
| `B_PIECE_R134` | `ZL_A` | 126 | 4.61% | 118/200 (5.74%) | 118/200 (6.11%) | 50/200 (5.23%) | 38.89% (`145 / 135 / 118`) | **refuted** |
| `B_PIECE_R134` | `IT_A` | 129 | 4.38% | 116/200 (5.78%) | 115/200 (6.16%) | 57/200 (4.90%) | 39.53% (`134 / 126 / 136`) | **refuted** |
| `B_PIECE_R134` | `PLANT_PIECE_0` | 288 | **14.66%** | **200/200** (5.50%) | **200/200** (5.23%) | **200/200** (5.28%) | **79.86%** (`199 / 200 / 200`) | control PASS |
| `A_R134` | `ZL_B` | 304 | 4.17% | 76/200 (4.23%) | 79/200 (4.31%) | 42/200 (4.31%) | 94.74% (`107 / 97 / 4`) | *not evaluable* |
| `A_R134` | `IT_B` | 309 | 4.15% | 80/200 (4.24%) | 75/200 (4.31%) | 34/200 (4.30%) | 94.50% (`101 / 91 / 10`) | *not evaluable* |
| `A_R134` | `PLANT_GLYPH_0` | 312 | 4.41% | 159/200 (4.21%) | 144/200 (4.26%) | 157/200 (4.31%) | 97.12% (`140 / 150 / 126`) | control FAIL |

## 4. Track C Summary — Fixed Relative Rotation `Delta*` (`rhyme_radial_track_c.tsv`, `odd → even`, `200×` nulls)

| Mode | Rings | Corpus | `n_even` | `Delta*` (`odd`) | `even` | `RING_ROT` | `DEALT_MATCHED` | `NON_ADJ_PAGE` |
|---|---|---|---:|---:|---:|---|---|---|
| `PIECE` | `R1_R3` | `ZL_B` / `IT_B` | 120 / 120 | 236° / 323° | 8.27% / 9.31% | `N/A_2RING_INV` | 27 / 113 | 63 / 111 |
| `PIECE` | `R1_R4` | `ZL_B` / `IT_B` | 90 / 87 | 128° / 128° | 20.68% / 24.12% | `N/A_2RING_INV` | 182 / 197 | 15 / 58 |
| `PIECE` | `R3_R4` | `ZL_B` / `IT_B` | 86 / 82 | 115° / 115° | 17.18% / 17.55% | `N/A_2RING_INV` | 130 / 122 | 116 / 101 |
| `PIECE` | `D12_34` | `ZL_B` / `IT_B` | 123 / 122 | 236° / 27° | 8.82% / 9.63% | 122 / 143 | 49 / 125 | 77 / 131 |
| `PIECE` | `R1_R4` | `PLANT_PIECE_90` | 121 | **90°** | **20.85%** | `N/A_2RING_INV` | **200/200** (11.31%) | 10/200 (25.57%) |
| `PIECE` | `D12_34` | `PLANT_PIECE_90` | 133 | **88°** | 10.54% | 58/200 | 186/200 (8.03%) | 139/200 (9.69%) |
| `GLYPH` | `D12_34` | `ZL_B` / `IT_B` | 146 / 142 | 111° / 111° | 4.80% / 5.33% | 29 / 52 | 13 / 61 | 0 / 3 |

*(Note: on `B_PIECE_R134` `any5`, Currier B adjacent rhymes beat `NON_ADJ_SAME_PAGE` `196–199/200` [`64.8%/64.7%` vs `56.8%/56.2%`] while sitting inside `RING_ROT` `148–157/200` and `DEALT_MATCHED` `154–167/200` — showing that adjacent rhymes differ in piece composition from non-adjacent pairs, but this difference holds equally on rotated or dealt rings rather than being specific to `f57v`'s radial alignment.)*

## 5. Limits & Uncovered Scope

- **Why the single-sign form (Track A) cannot be decided by this class of measure:** Single-sign radial coincidence is so frequent on `f57v` (`2,334` aligned cross-ring unit pairs across `{1, 3, 4}`) that radial-alignment statistics cannot separate even a `50%`-planted single-sign cipher from chance (`PLANT_GLYPH_0` `144–159/200`). This is the same single-sign wall seen elsewhere on the wheel (free single signs can spell almost anything), meaning the single-sign form of `rym_stridani_prstencu` cannot be decided by radial-coincidence measures alone.
- Directly refutes drawn-alignment contextual-piece radial ring-switching (`len >= 2` on `{1, 3, 4}` within `<= 5°`, Track B) on Currier B and A, where `PLANT_PIECE_0` clears `199–200/200` on all three nulls.
- Track C (`odd → even` free `Delta*`) is well-powered against `DEALT_MATCHED` on `R1_R4` (`200/200` at exact `90°`, where `0/4` real Currier B ring pairs pass in both transcriptions) but underpowered against `NON_ADJ_SAME_PAGE` (`10/200`) due to real `ZL_B` non-adjacent clustering at `128°`; `RING_ROT` is mathematically invariant for any 2-ring pair under free `Delta`.
- Does not cover **the 1 Nov same-ring variant** (*"on row 4 `k -> t` is about 90°"*, where both words step along the same ring rather than switching rings), non-1-substitution rhyming neighbors (insertions/deletions like `qokeedy / qokedy`, cf. `I425`), or dynamic per-page/per-line `Delta` ring-switching.
