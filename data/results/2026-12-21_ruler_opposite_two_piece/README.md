# Strictly Two-Piece Straight Ruler Across Centre (`θ` and `θ + 180°`, `postup_tvar_cteni`) vs. Strictly Two-Piece Same-Ray Thread (`I639` Survival Check) on Drawn `f57v` (I641)

```toml
datum = "2026-12-21"
jmeno = "ruler_opposite_two_piece"
rodina = "ruler_two_piece"
co = "Direct strictly-2-piece physical test on drawn f57v (Rings 1, 2, 3, 4 only — NO centre R0, NO 3-5 piece salads; exact glyph-cut PROTOTYPE_CUTS intervals via box.wheel.thread.spot_index) comparing (A) straight ruler across the centre pin (RULER_180: piece 1 at theta, piece 2 at opposite end theta + 180 deg; one operationalization of postup_tvar_cteni) and (B) strictly-2-piece same-ray thread (THREAD_0: piece 1 & piece 2 at the same ray theta, testing whether I639's Delta=0 deg k-/y- alignment survives restriction to a 2-piece copy without R0), across CROSS_DISC (12|34) and ANY_RING (any 2 distinct items on R1-R4) on 9 word classes in ZL & IT against 200x DEALT_MATCHED, 200x DEALT_POOLED_MATCHED, and 200x RING_ROT"
otazka = "Under a strictly 2-piece copy on Rings 1-4 (NO centre R0, NO 3-5 piece salads), does (A) a straight ruler across the centre of drawn f57v (theta & theta+180 deg) outperform matched dealt and rotated wheels on core manuscript classes, and (B) does I639's Delta=0 deg k-/y- signal survive on a strictly 2-piece same-ray thread?"
mira = "Pre-registered gate: a cell is evaluable for Delta=0 deg iff exact real-density PLANT_100 clears >= 196/200 (strict '<') on both rank0_ty and ex0_ty and specificity PLANT_ALT_100 (137 deg) stays < 196/200 on rank0_ty (and for peak_ex_ty iff PLANT_100 >= 196/200); passes iff drawn f57v clears >= 196/200 across all evaluable nulls (DEALT_MATCHED, DEALT_POOLED_MATCHED, RING_ROT) in both ZL and IT"
nula = "200x DEALT_MATCHED (box.wheel.dealt_items.install_at_source matched=True, pooled=False), 200x DEALT_POOLED_MATCHED (matched=True, pooled=True), and 200x RING_ROT (independent uniform rigid rotations of Rings 1, 3, 4 with Ring 2 fixed at 0 deg)"
kontrola = "Exact real-density PLANT_100, PLANT_50, and specificity PLANT_ALT_100 (137 deg) evaluated on the exact same 3 x 200 null wheels: RING_ROT passes 9/9 PLANT_100 for Delta=0 deg (7-8/9 peak) in all 4 modes; DEALT_POOLED_MATCHED passes 8/9 PLANT_100 for Delta=0 deg (9/9 peak); DEALT_MATCHED passes 4-7/9 PLANT_100 (non-passing DM cells marked not evaluable). Sparse 50% signal (PLANT_50) is underpowered on strictly-2-piece masks (0/9 RULER_180, 2/9 THREAD_0 pass), so this test evaluates full-strength 2-piece alignment cleanly and has low power for sparse 50% mixtures"
skript = "data/results/2026-12-21_ruler_opposite_two_piece/ruler_two_piece.py"
verdikt = "no"
vysledek = "Refutes both (A) strictly-2-piece straight ruler reading across the centre of drawn f57v (one operationalization of postup_tvar_cteni: theta & theta+180 deg, Rings 1-4 only, 12|34) and (B) full survival of I639's Delta=0 deg k-/y- alignment when restricted to strictly 2 pieces on Rings 1-4: 0/9 classes pass across evaluable nulls in both ZL and IT in any of the 4 modes (RING_ROT 9/9 and DP 8/9 pass PLANT_100, DM 4-7/9 pass PLANT_100, sparse PLANT_50 underpowered 0-2/9). (A) Under RULER_180_CROSS and RULER_180_ANY, 0/5 core classes beat dealt/rotated wheels (all_prose_B cov0 7.0-10.6%, rk0 146-257, DM/DP/RR 36-161/200). (B) Under strictly 2-piece THREAD_0 (Rings 1-4, NO R0), y- vanishes (dropping from rk0 357/352, +13.6/+10.2 pp to negative rk0 120/73 CROSS, 150/108 ANY, ex0 -2.01/-3.37 pp, RR 74/47), while ok- remainders shrink to about a third (+7.23/+5.28 pp CROSS, rk0 339/327, peaking at 80 deg) and no longer clear 196/200 (DP 179/167, RR 192/188; k_prose rk0 336/296, DP 179/152, RR 189/175; o_lbl_rest_ALL CROSS misses IT on all 3 nulls, ANY clears DM 199/197 only while failing DP 188/186 & RR 182/181), under a test with low power at sparse signal. A 2x2 drawn-f57v ablation (piece count x centre R0) separates the two removed ingredients: piece count (3+ pieces on Rings 1-4), not centre R0, drives the effect (2pc+R0 stays weak: ok_prose_rest +8.56/+5.29, y_prose +1.91/+0.64; all-pieces without R0 restores nearly the full I639 peak: ok_prose_rest +18.46/+15.53 rk0 359/358, k_prose +14.45/+16.21 rk0 358/358, y_prose +11.72/+9.45 rk0 357/355)."
fakta = ["I641"]
skripty = ["data/results/2026-12-21_ruler_opposite_two_piece/ruler_two_piece.py"]
soubory = [
  "data/results/2026-12-21_ruler_opposite_two_piece/plan.md",
  "data/results/2026-12-21_ruler_opposite_two_piece/ruler_two_piece_results.tsv",
  "data/results/2026-12-21_ruler_opposite_two_piece/ruler_examples.tsv",
  "data/results/2026-12-21_ruler_opposite_two_piece/ruler_f57v.svg",
]
data_v_gitu = true
vyplneno = true
```

Directly calls `box.sources.wheel.glyphs`, `box.wheel.thread.spot_index` (`PROTOTYPE_CUTS = {whole, left, right}`, `CUT_RULE = Rule(GLYPH, BOTH)`, Rings `1, 2, 3, 4` only — **NO centre `R0`**), `box.wheel.envelope`, `box.wheel.arcs`, `box.wheel.dealt_items.install_at_source`, `box.wheel.knife.SPECIAL`, and `box.sources.pages`. Pre-registration: [plan.md](plan.md) (committed before code at `cd4f90ba`, seed `20261221`, zero parameter deviations; `RULER_180` and all 2-piece Rings-1–4-only tests are new, while the `ok_prose_rest`/`o_lbl_rest_ALL`/`k_prose`/`y_prose` classes at `Δ = 0°` were chosen after `I639`). `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication).

## 1. Pre-Registered Verdict — By the Letter First

1. **Control Gate (`PLANT_100`, `PLANT_50`, `PLANT_ALT_100` on the exact same `3 × 200` null wheels):**
   - `RING_ROT`: **`9/9` evaluable** for `Δ = 0°` (`7–8/9` for `peak_ex_ty`) across all `4` modes (`PLANT_ALT_100` `9/9` clean).
   - `DEALT_POOLED_MATCHED`: **`8/9` evaluable** for `Δ = 0°` (`9/9` for `peak_ex_ty`) across all `4` modes (only `all_prose_B` in `RULER_180_CROSS`, `ok_prose_rest` in `RULER_180_ANY`, and `q_prose` in `THREAD_0_*` sit at `192–195/200` on `PLANT_100 rank0`).
   - `DEALT_MATCHED`: **`4/9` (`RULER_180`) to `6–7/9` (`THREAD_0`) evaluable** for `Δ = 0°` (`7–9/9` for `peak_ex_ty`); non-passing `DEALT_MATCHED` cells are marked `not evaluable` (`*` in tables below).
   - **Sparse-signal caveat:** on strictly 2-piece Rings-1–4 masks, `PLANT_50` clears `>= 196/200` in only `0/9` (`RULER_180`) and `2/9` (`THREAD_0`) cells; the test has full power at `100%` 2-piece signal and low power for sparse `50%` mixtures.
2. **Pre-Registered Verdict (`verdikt = "no"`, `stav = "✖"`): `0/9` classes pass across evaluable nulls in both `ZL` and `IT` in any of the `4` modes.**
   - **(A) Straight Ruler Across Centre (`RULER_180_CROSS` & `RULER_180_ANY`):** `0/5` core corpus classes (`all_prose_B`, `all_prose_A`, `f58rv_prose`, `o_lbl_rest_ALL`, `o_prose_rest_H12`) clear `196/200` on `cov0_all_ty`, `rank0_ty & ex0_ty`, or `peak_ex_ty` in both `ZL` and `IT` on any evaluable null (`all_prose_B` `cov0 7.20/7.00%` `CROSS`, `10.55/10.22%` `ANY`; `DM/DP/RR 36–161/200`).
   - **(B) `I639` 2-Piece Survival (`THREAD_0_CROSS` & `THREAD_0_ANY`, strictly 2 pieces on Rings `1–4`, NO `R0`):**
     - **`y-` vanishes:** `y_prose` drops from `I639`'s `rk0 357/352` (`+13.60/+10.21 pp`, `196–199/200`) to negative excess (`rk0 120/73` `CROSS`, `150/108` `ANY`, `ex0 -2.01/-3.37 pp`, `RR 74/47`).
     - **`ok-` remainders shrink to about a third and no longer clear `196/200` (under a test with low power at sparse signal, `PLANT_50 2/9`):** `ok_prose_rest` drops from `I639`'s `rk0 358/358` (`+20.98/+20.09 pp`, `197–200/200`) to `rk0 339/327` (`+7.23/+5.28 pp` `CROSS`, peaking at `80°`, `DP 179/167`, `RR 192/188`; `ANY` `DP 165/172`, `RR 191/188`).
     - `k_prose` drops from `rk0 353/354` (`RR 198/197`) to `rk0 336/296` (`CROSS`: `DM 195/161`, `DP 179/152`, `RR 189/175`).
     - `o_lbl_rest_ALL` drops from `rk0 357/359` (`DP 200/200`, `RR 199–200/200`) to `rk0 341/322` (`CROSS` misses `IT` on all 3 nulls; `ANY` clears `DM 199/197` only while failing `DP 188/186` and `RR 182/181`).
     - Note: on `peak_ex_ty`, `THREAD_0_ANY q_prose` (`pk@327°` = `-33°`, `I290`'s exact 2-piece `qok + eeody` / `qok + eody` alignment) clears `DM 198/198` (`ZL` `DP/RR 198/198`, `IT` `190/192`), confirming the known `I290`/`I425` 2-piece anchor without beating `DP`/`RR` in `IT`.

## 2. Startup Sanity Checks

1. **Exact `box.wheel.thread` 2-spot agreement:** `500` random words matched `box.wheel.thread.compositions(..., cuts=PROTOTYPE_CUTS, rings=(1,2,3,4), same=CLEAN)` filtered to `len(comp.spots) == 2` with **`100%` bit-exact equality (`0` boundary hits)**, plus `I290` `qokeeody`/`qokeody` verified at `332°` (`THREAD_0_CROSS`) and `152°` (`RULER_180_CROSS`).
2. **Exact `180°` shift identity:** `RULER_180_CROSS(Δ) ≡ THREAD_0_CROSS((Δ + 180°) % 360)` verified across all `7,773` union types with `max_diff = 0`.
3. **Null structural invariants:** verified in fresh spawned processes for `DEALT_MATCHED`, `DEALT_POOLED_MATCHED`, and `RING_ROT` (`knife.SPECIAL`, sign-count buckets, Ring-2 angles preserved).

## 3. Straight Ruler Diagram & Concrete Opposite-End Examples (`ruler_f57v.svg`, `ruler_examples.tsv`)

![Straight ruler laid across the centre pin of drawn f57v showing top 6 Currier B 2-piece CROSS_DISC opposite-end pairs](ruler_f57v.svg)

At `Δ = 0°` on drawn `f57v`, a straight ruler across the centre pin does form common words (`chedy = R3@15:chedaiin[ched@110°] + R2@65:y[y@291°]`, `chey = R3@17:chety[che@137°] + R1@1:saly[y@319°]`, `shey = R3@22:sh[201°] + R1@12:okey[ey@24°]`, `daiin = R1@20:ddal[d@80°] + R3@27:aiin[260°]`, `dar = R1@13:defo[d@31°] + R3@23:kedar[ar@214°]`) — **yet matched dealt and rigidly rotated wheels form just as many (`cov0 = 7.0–10.6%` of Currier B types, `DM/DP/RR 47–161/200`)**.

## 4. Results Summary (`ruler_two_piece_results.tsv`, `N_NULL = 200`)

Win counts are shown as `cov0 / rk0 / ex0 / pk` out of `200` (strict `<`); `*` marks cells `not evaluable` for `Δ = 0°` on `DEALT_MATCHED`.

### 4.1 Straight Ruler Across Centre (`RULER_180_CROSS` & `RULER_180_ANY`)

| Mode | Class | Corpus | `n_info` (`jok`) | `cov0` (`%`) | `rk0` | `ex0` (`pp`) | `pk@arg` | `DM` (`c/r/e/p`) | `DP` (`c/r/e/p`) | `RR` (`c/r/e/p`) |
|---|---|---|---:|---:|---:|---:|---|---|---|---|
| `RULER_CROSS` | `all_prose_B` | `ZL` / `IT` | 1101/1088 (21/20) | 7.20 / 7.00 | 217 / 146 | +0.50 / -0.33 | 3.59/3.35@136 | 94/72/78/121* \| 47/41/36/100* | 115/90/96/132* \| 64/52/48/99* | 130/112/118/116 \| 89/76/75/92 |
| `RULER_CROSS` | `all_prose_A` | `ZL` / `IT` | 802/804 (13/14) | 7.85 / 7.96 | 206 / 179 | +0.35 / +0.06 | 5.09/4.17@136 | 111/95/95/188* \| 85/65/66/143* | 141/97/99/193 \| 120/83/85/138 | 121/104/108/189 \| 106/96/97/151 |
| `RULER_CROSS` | `f58rv_prose` | `ZL` / `IT` | 190/190 (4/3) | 15.62 / 16.01 | 194 / 288 | +0.66 / +3.20 | 6.97@71 / 7.94@147 | 95/93/94/46 \| 163/154/164/92 | 128/121/124/51 \| 179/166/178/98 | 115/113/117/38 \| 161/153/160/99 |
| `RULER_CROSS` | `o_lbl_rest_ALL` | `ZL` / `IT` | 172/154 (4/2) | 12.50 / 11.60 | 235 / 117 | +0.90 / -1.00 | 9.04@261 / 8.74@98 | 72/94/77/173* \| 22/26/27/118* | 69/77/61/169 \| 59/46/46/124 | 110/139/127/169 \| 60/76/77/121 |
| `RULER_CROSS` | `o_prose_rest_H12` | `ZL` / `IT` | 289/313 (6/10) | 13.40 / 14.51 | 334 / 340 | +4.41 / +4.21 | 7.18@103 / 5.81@100 | 181/161/174/153* \| 169/156/160/67* | 190/154/173/157 \| 187/160/173/83 | 188/186/192/145 \| 191/188/191/79 |
| `RULER_ANY` | `all_prose_B` | `ZL` / `IT` | 839/838 (287/274) | 10.55 / 10.22 | 257 / 194 | +1.08 / +0.27 | 4.06@167 / 3.85@306 | 161/124/131/116* \| 107/84/91/84* | 142/119/131/113 \| 74/78/81/97 | 154/140/155/119 \| 115/107/113/93 |
| `RULER_ANY` | `all_prose_A` | `ZL` / `IT` | 619/608 (197/210) | 11.32 / 11.68 | 273 / 270 | +1.59 / +1.48 | 4.50@136 / 3.95@134 | 121/136/149/98* \| 141/134/145/49* | 115/145/164/94 \| 143/143/161/49 | 134/157/167/74 \| 147/148/163/42 |
| `RULER_ANY` | `f58rv_prose` | `ZL` / `IT` | 130/131 (64/62) | 22.67 / 22.41 | 246 / 306 | +2.33 / +4.48 | 8.48/8.29@73 | 159/129/143/83 \| 183/165/173/61 | 164/144/157/56 \| 182/178/182/58 | 174/141/144/90 \| 194/167/179/53 |

### 4.2 `I639` Survival Check — Strictly 2-Piece Same-Ray Thread (`THREAD_0_CROSS` & `THREAD_0_ANY`, NO `R0`)

| Class | `I639` (2–5 pcs + `R0`) | `I641` `THREAD_0_CROSS` (`rk0`, `ex0`, `DM`/`DP`/`RR` `rk0`) | `I641` `THREAD_0_ANY` (`rk0`, `ex0`, `DM`/`DP`/`RR` `rk0`) |
|---|---|---|---|
| `ok_prose_rest` | `358/358`, +21.0/+20.1 (`DM 199, DP 197–198, RR 199`) | `339/327`, +7.23/+5.28 (`pk@80°`; `DM 194/197`, `DP 179/167`, `RR 192/188`) | `330/324`, +7.51/+5.39 (`pk@80°`; `DM 191/198`, `DP 165/172`, `RR 191/188`) |
| `o_lbl_rest_ALL` | `357/359`, +10.3/+13.6 (`DP 200, RR 199–200`) | `341/322`, +4.97/+4.19 (`pk@81/278°`; `DM 199/195`, `DP 197/186`, `RR 191/185`) | `325/321`, +4.63/+5.17 (`DM 199/197`, `DP 188/186`, `RR 182/181`) |
| `k_prose` | `353/354`, +13.2/+13.7 (`RR 198/197`) | `336/296`, +8.04/+4.87 (`pk@80°`; `DM 195/161`, `DP 179/152`, `RR 189/175`) | `326/267`, +6.83/+4.39 (`pk@80°`; `DM 194/144`, `DP 176/135`, `RR 183/159`) |
| `y_prose` | `357/352`, +13.6/+10.2 (`DM 197/196, DP 199, RR 199/198`) | **`120/73`, -2.01/-3.37** (`DM 130/112`, `DP 96/59`, `RR 74/47`) | **`150/108`, -0.47/-1.96** (`DM 138/120`, `DP 102/85`, `RR 91/65`) |
| `q_prose` (`pk`) | `rk0 51/44`, `pk@326°` (`153–175/200`) | `rk0 138/133`, `pk@327°` (`DM 197/195`, `DP 191/184`, `RR 190/180`) | `rk0 80/76`, `pk@327°` (`DM 198/198`, `DP 198/190`, `RR 198/192`) |

### 4.3 Drawn-`f57v` 2×2 Ablation: Piece Count (`2` vs `all`) × Centre `R0` (`noR0` vs `withR0`)

To separate the two ingredients removed together between `I639` (`allpc_R0`) and `I641` (`2pc_noR0`), we evaluated the two intermediate cells (`2pc_withR0` and `allpc_noR0`) on drawn `f57v` (`THREAD_0_ANY` / `box.wheel.thread 12|34`, drawn wheel only — null wheels were not re-run for the two intermediate cells):

| Class | `2pc_noR0` (`I641`) | `2pc_withR0` | `allpc_noR0` | `allpc_R0` (`I639`) |
|---|---|---|---|---|
| `ok_prose_rest` (`ZL` / `IT`) | `rk0 330/324`, `+7.51/+5.39` (`@80°`) | `rk0 339/323`, `+8.56/+5.29` (`@286°`) | **`rk0 359/358`, `+18.46/+15.53` (`@0°`)** | `rk0 358/358`, `+20.98/+20.09` (`@0°`) |
| `o_lbl_rest_ALL` (`ZL` / `IT`) | `rk0 325/321`, `+4.63/+5.17` | `rk0 320/335`, `+3.73/+5.66` | **`rk0 354/358`, `+8.24/+10.12` (`@359/0°`)** | `rk0 357/359`, `+10.29/+13.58` (`@359/0°`) |
| `k_prose` (`ZL` / `IT`) | `rk0 326/267`, `+6.83/+4.39` (`@80°`) | `rk0 305/245`, `+6.01/+3.54` | **`rk0 358/358`, `+14.45/+16.21` (`@359/0°`)** | `rk0 353/354`, `+13.18/+13.71` |
| `y_prose` (`ZL` / `IT`) | `rk0 150/108`, `-0.47/-1.96` | `rk0 198/174`, `+1.91/+0.64` | **`rk0 357/355`, `+11.72/+9.45` (`@358°`)** | `rk0 357/352`, `+13.60/+10.21` (`@359°`) |

**Result:** **Piece count (`3+` pieces on Rings `1–4`), not centre `R0`, drives the `I639` `Δ = 0°` spike.** Adding `R0` to strictly 2-piece words (`2pc_withR0`) leaves `y_prose` flat (`+1.91/+0.64`) and `ok_prose_rest` around `+5–9 pp`, whereas allowing `3+` pieces on Rings `1–4` without `R0` (`allpc_noR0`) immediately restores nearly the entire `I639` peak (`ok_prose_rest +18.46/+15.53`, `k_prose +14.45/+16.21`, `y_prose +11.72/+9.45`, `rk0 355–359/359`). Centre `R0` adds only a secondary `+2–4 pp` bump on top.

## 5. Honest Limits

- **Operationalization scope:** Tests one clean operationalization of `postup_tvar_cteni` (strictly 2 pieces `whole/left/right` on opposite ends `θ` and `θ + 180°` of a straight ruler on Rings `1–4` under `12|34`) and the strictly-2-piece Rings-1–4 core of `I639`. Does **not** test `3-disc`/`4-disc` rulers, `INNER`/`SIGN` cuts, `>= 3`-piece ruler words, or centre `R0` inscriptions.
- **Sparse-signal power (`PLANT_50`):** Because strictly 2-piece masks on Rings `1–4` leave many words unmapped (`2,229/7,773` union types have `>= 1` 2-piece split), `PLANT_50` passes `>= 196/200` in only `0/9` (`RULER_180`) and `2/9` (`THREAD_0`) cells; the refutation holds at full-strength (`PLANT_100`) 2-piece alignment and carries low power for a sparse `50%` 2-piece mixture.
- **Post-`I639` selection:** `RULER_180` and all 2-piece Rings-1–4-only tests are new; the `ok_prose_rest`/`o_lbl_rest_ALL`/`k_prose`/`y_prose` survival check at `Δ = 0°` was chosen specifically to test `I639`'s finding.
