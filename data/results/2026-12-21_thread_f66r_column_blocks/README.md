# `f66r` Column-Word Blocks on `box.wheel.thread` (`slovo_sloupce_blok`) (I636)

```toml
datum = "2026-12-21"
jmeno = "thread_f66r_column_blocks"
rodina = "thread_wheel"
co = "One operationalization of slovo_sloupce_blok directly on box.wheel.thread (12|34 at 1-deg resolution and all 9 physical 3-disc page+block assignments across 1|2|34, 1|23|4, 12|3|4 at 5-deg 72x72 resolution; PROTOTYPE_CUTS = {whole, left, right}, CLEAN; physical Ring-2 angles from box.sources.wheel.glyphs(2)) on f66r's 15 canonical paper blocks (32 lines f66r.50-81; remotefox, zl, it) without I245's qokar/delta 60-67 artifact: Track 1 within-block turn sharing (12|34 exact +-0 deg, fine-tuned +-15 deg, leave-one-line-out, circular distance; plus 9 three-disc page+block assignments), Track 2 literal block turn + Ring-2 margin-sign fine-tuning (11 fully mapped blocks / 24 lines, FIXED_Q & ANY_Q), and Track 3 direct 12|34 arc overlap of the 8/15 strictly informative column words with their own blocks"
otazka = "On f66r's 15 column-word blocks, do lines grouped under the same column word share a box.wheel.thread wheel turn (directly, fine-tuned by their Ring-2 margin sign, or constrained by their column word's own 12|34 arc) more than under 200x BLOCK_SHUF, 31 exact CONTIG_SHIFT cyclic shifts, and 200x SIGN/COLWORD/ARC permutations?"
mira = "Pre-registered H_column_block: any evaluable cell/metric clears >= 196/200 against all 200x primary nulls (and >= 30/31 against exact CONTIG_SHIFT on Track 1) across all three f66r transcriptions (remotefox, zl, it)"
nula = "Track 1: 200x BLOCK_SHUF (dealing 32 lines into the exact block-size template [2,2,3,2,2,2,2,2,2,3,2,2,2,2,2]) + all 31 exact non-zero cyclic shifts CONTIG_SHIFT (preserving 31/32 line adjacencies); Track 2: 200x SIGN_SHUF + 200x SIGN_ANGLE_SHUF; Track 3: 200x COLWORD_SHUF + 200x ARC_SHIFT"
kontrola = "Pre-registered exact real-density matched controls (PLANT_MATCHED_100 and sparse 50%-signal PLANT_MATCHED_50 matching every f66r line's exact real n_info, n_joker, and n_zero): 13/18 cells/metrics pass the PLANT_MATCHED_100 gate — Track 1a 4/5 (pooled_tol0, pooled_tol15, lolo_tol0_diff, lolo_tol0_all: 199-200/200 SHUF & 31/31 CYC; pooled_tol0 & both lolo also pass 196-197/200 & 30/31 at 50% signal; circ_dist misses 192/200 & 29/31 -> not evaluable), Track 1b 6/9 (200/200 SHUF & 30-31/31 CYC; 3/9 miss CYC at 26-28/31 -> not evaluable), Track 2 2/2 (FIXED_Q & ANY_Q 200/200 SHUF & ANG), Track 3 1/2 (colword_max 199/200 SHUF & 200/200 ARC, also passing 198/200 & 200/200 at 50% signal; colword_mean misses 186/190 -> not evaluable)"
skript = "data/results/2026-12-21_thread_f66r_column_blocks/thread_f66r_column_blocks.py"
verdikt = "no"
vysledek = "Refutes this box.wheel.thread operationalization of slovo_sloupce_blok on f66r across all 13/18 real-density-evaluable cells/metrics in Tracks 1, 2, and 3 (without I245's qokar/delta 60-67 artifact): 0/4 evaluable Track 1a 12|34 within-block metrics pass (pooled_tol0 29-68/200 SHUF & 5-17/31 CYC, pooled_tol15 5-30/200 & 3-11/31, lolo_tol0_diff 86-138/200 & 25-28/31, lolo_tol0_all 74-124/200 & 19-26/31; circ_dist not evaluable), 0/6 evaluable Track 1b three-disc page+block assignments pass (0/27 real rows clear 196/200 SHUF or 30/31 CYC; 3/9 not evaluable on CYC), 0/2 Track 2 literal block+Ring-2-sign modes pass (FIXED_Q 49-149/200 SHUF & 55-141/200 ANG; ANY_Q 93-154/200 & 83-152/200), and Track 3 evaluable colword_max on the 8/15 informative column words sits below COLWORD_SHUF (31-63/200 SHUF, 88-120/200 ARC; colword_mean not evaluable). Does not test non-thread wheel procedures, 4-disc 1|2|3|4 reading, two-position thread words, or a second column-word witness outside f66r."
fakta = ["I636"]
skripty = ["data/results/2026-12-21_thread_f66r_column_blocks/thread_f66r_column_blocks.py"]
soubory = [
  "data/results/2026-12-21_thread_f66r_column_blocks/plan.md",
  "data/results/2026-12-21_thread_f66r_column_blocks/block_share_12_34.tsv",
  "data/results/2026-12-21_thread_f66r_column_blocks/block_share_3disc.tsv",
  "data/results/2026-12-21_thread_f66r_column_blocks/block_plus_sign.tsv",
  "data/results/2026-12-21_thread_f66r_column_blocks/block_colword_arc.tsv",
]
data_v_gitu = true
vyplneno = true
```

Directly calls `box.wheel.thread` (`12|34` and `TWO_TURN_GROUPINGS = ("1|2|34", "1|23|4", "12|3|4")`, `PROTOTYPE_CUTS = {whole, left, right}`, `CLEAN`, `ALL_RINGS`, `Composition.region`, `Region.holds`), `box.wheel.envelope`, `box.wheel.arcs`, `box.sources.wheel.glyphs(2)`, `box.sources.f66r`, and `box.sources.pages`. Pre-registration: [plan.md](plan.md) (committed before code at `4a069b0f`, seed `20261221`, zero parameter deviations). `remotefox`, `zl`, and `it` are three transcriptions of the same `f66r` sites (transcription independence, not independent replication).

**Scope (one operationalization of `slovo_sloupce_blok`):** Directly tests `f66r`'s `15` canonical paper blocks (`32` lines `f66r.50`–`f66r.81`) on `box.wheel.thread` (`PROTOTYPE_CUTS`, `CLEAN`) without `I245`'s `qokar`/`delta 60–67` artifact: within-block turn sharing (`12|34` exact `±0°`, fine-tuned `±15°`, leave-one-line-out, and `9` three-disc `page + block` assignments), literal block turn + Ring-2 margin-sign fine-tuning (`11` fully mapped blocks / `24` lines), and direct `12|34` arc overlap of the `8/15` strictly informative column words with their own blocks. Does **not** test non-thread wheel procedures, 4-disc `1|2|3|4` reading, two-position thread words, or a second column-word witness outside `f66r` (note `f49v` has single margin signs without column words).

## 1. Pre-Registered Verdict — By the Letter First

1. **Exact real-density control gate (`PLANT_MATCHED_100` matching every `f66r` line's exact real `n_info`, `n_joker`, and `n_zero`):** **`13/18` cells/metrics PASS and are evaluable; `5/18` miss the gate and are marked `not evaluable`.**
   - **Track 1a (`12|34` within-block sharing):** **`4/5` pass** (`pooled_tol0`, `pooled_tol15`, `lolo_tol0_diff`, `lolo_tol0_all`: `199–200/200` `BLOCK_SHUF` & `31/31` `CONTIG_SHIFT`; moreover `pooled_tol0`, `lolo_tol0_diff`, and `lolo_tol0_all` **also pass at `50%` sparse signal** `PLANT_MATCHED_50`: `196–197/200` & `30/31`). `circ_dist` misses (`192/200` & `29/31`) → **`not evaluable`**.
   - **Track 1b (`3-disc` `page + block`):** **`6/9` pass** (`1|2|34 D2`, `1|2|34 D0`, `1|23|4 D2`, `1|23|4 D1`, `12|3|4 D1`, `12|3|4 D0`: `200/200` `BLOCK_SHUF` & `30–31/31` `CONTIG_SHIFT`). Three assignments miss `CONTIG_SHIFT >= 30/31` (`1|2|34 D1` `197/200, 26/31`; `1|23|4 D0` `200/200, 26/31`; `12|3|4 D2` `200/200, 28/31`) → **`not evaluable`**. At `50%` sparse signal (`PLANT_MATCHED_50`), `0/9` pass both gates.
   - **Track 2 (`BLOCK_PLUS_SIGN` on `12|34`, `11` mapped blocks / `24` lines):** **`2/2` pass** (`FIXED_Q` and `ANY_Q` both `200/200` on `SIGN_SHUF` and `SIGN_ANGLE_SHUF`; `0/2` pass at `50%` sparse signal).
   - **Track 3 (`COLWORD_ARC` on `12|34`, `8` strictly informative column words / `18` lines):** **`1/2` pass** (`colword_max`: `199/200` `COLWORD_SHUF` & `200/200` `ARC_SHIFT`, and **also passes at `50%` sparse signal** `198/200` & `200/200`). `colword_mean` misses `PLANT_MATCHED_100` (`186/200` & `190/200`) → **`not evaluable`**.
2. **Pre-registered `H_column_block` verdict (`verdikt = "no"`):** **CLEANLY REFUTED (`0/13` evaluable cells/metrics pass; `0/18` overall).**
   - Not a single real row across `remotefox`, `zl`, or `it` in any track clears `196/200` on any primary null or `30/31` on `CONTIG_SHIFT`.

## 2. Startup Sanity Checks

1. **Block & column-word inventory:** `15` canonical `f66r` paper blocks (`32` lines, sizes `[2,2,3,2,2,2,2,2,2,3,2,2,2,2,2]`), `11` fully Ring-2-mapped blocks (`24` lines; excluding `B01, B04, B05, B11`), and `8` strictly `12|34`-informative column words (`rary 207°`, `sals 196°`, `qor 65°`, `dary 341°`, `ykeol 7°`, `salf 118°`, `ykaly 54°`, `qokal 114°`; `18` lines; `4` jokers: `saly, doly, saiin, raral`; `3` zero: `fary, qotesy, qolsa`).
2. **Exact rasterizer verification:** `8,000` checks (`100` sampled words × `20` random turns × `4` groupings) matched `Region.holds` `100%` identically (`5` IEEE-754 `±1e-6°` boundary tolerance hits); `I290` `qokeeody`/`qokeody` verified on `12|34 (-30°)`, `1|2|34 (0°, -30°)`, `12|3|4 (-30°, -30°)`.
3. **Scorer equivalence:** Circular rolling `±15°` max and Track 2 `FIXED_Q`/`ANY_Q` matched naive scalar loops `100%` identically (`max_diff = 0`).

## 3. Track 1a — `12|34` Within-Block Turn Sharing (`block_share_12_34.tsv`)

| Metric | Eval? | `PLANT_100` (`SHUF` / `CYC`) | `PLANT_50` (`SHUF` / `CYC`) | `remotefox` (`obs`, `SHUF` / `CYC`) | `zl` (`SHUF` / `CYC`) | `it` (`SHUF` / `CYC`) |
|---|---|---|---|---|---|---|
| `pooled_tol0` | yes | 100.00% (`200/200` / `31/31`) | 78.29% (`196/200` / `30/31`) | 61.18% (`68/200` [61.45] / `13/31` [61.06]) | 60.67% (`29` / `5`) | 59.60% (`40` / `17`) |
| `pooled_tol15` | yes | 100.00% (`199/200` / `31/31`) | 83.55% (`160/200` / `10/31`) | 68.42% (`5/200` [70.24] / `3/31` [68.68]) | 68.67% (`22` / `4`) | 67.55% (`30` / `11`) |
| `lolo_tol0_diff` | yes | 67.87% (`200/200` / `31/31`) | 46.02% (`197/200` / `30/31`) | 28.81% (`136/200` [27.65] / `25/31` [27.53]) | 29.19% (`138` / `28`) | 26.51% (`86` / `25`) |
| `lolo_tol0_all` | yes | 72.10% (`200/200` / `31/31`) | 47.49% (`197/200` / `30/31`) | 29.75% (`111/200` [29.37] / `20/31` [29.33]) | 30.61% (`124` / `26`) | 27.48% (`74` / `19`) |
| `circ_dist` (lower=closer) | **no** | 81.21° (`192/200` / `29/31`) | 75.97° (`195/200` / `24/31`) | 96.73° (`49/200` [90.94] / `25/31`) | 90.70° (`99` / `23`) | 80.62° (`182` / `29`) |

## 4. Track 1b — `3-disc` `page + block` (`block_share_3disc.tsv`, `n_info = 181–201`)

| Assignment | Eval? | `PLANT_100` (`SHUF` / `CYC`) | `PLANT_50` (`SHUF` / `CYC`) | `remotefox` (`hit%`, `SHUF` / `CYC`) | `zl` (`SHUF` / `CYC`) | `it` (`SHUF` / `CYC`) |
|---|---|---|---|---|---|---|
| `1\|2\|34 D2` (`page=1\|2;block=34`) | yes | 100.0% (`200` / `31`) | 70.7% (`143` / `21`) | 50.00% (`35` / `1`) | `42` / `0` | `103` / `4` |
| `1\|2\|34 D1` (`page=1\|34;block=2`) | **no** | 100.0% (`197` / `26`) | 71.7% (`76` / `19`) | 46.20% (`59` / `14`) | `47` / `2` | `56` / `19` |
| `1\|2\|34 D0` (`page=2\|34;block=1`) | yes | 100.0% (`200` / `31`) | 64.7% (`165` / `22`) | 50.00% (`105` / `8`) | `84` / `1` | `89` / `3` |
| `1\|23\|4 D2` (`page=1\|23;block=4`) | yes | 100.0% (`200` / `31`) | 71.4% (`199` / `24`) | 54.77% (`120` / `22`) | `117` / `18` | `65` / `20` |
| `1\|23\|4 D1` (`page=1\|4;block=23`) | yes | 100.0% (`200` / `31`) | 68.8% (`71` / `5`) | 54.27% (`122` / `15`) | `146` / `29` | `138` / `19` |
| `1\|23\|4 D0` (`page=23\|4;block=1`) | **no** | 100.0% (`200` / `26`) | 73.4% (`152` / `18`) | 54.77% (`144` / `22`) | `15` / `1` | `95` / `3` |
| `12\|3\|4 D2` (`page=12\|3;block=4`) | **no** | 100.0% (`200` / `28`) | 69.9% (`172` / `10`) | 55.78% (`136` / `20`) | `155` / `25` | `34` / `14` |
| `12\|3\|4 D1` (`page=12\|4;block=3`) | yes | 100.0% (`200` / `30`) | 74.4% (`167` / `17`) | 54.77% (`29` / `5`) | `60` / `22` | `107` / `11` |
| `12\|3\|4 D0` (`page=3\|4;block=12`) | yes | 100.0% (`200` / `31`) | 77.4% (`28` / `19`) | 56.28% (`28` / `0`) | `38` / `1` | `194` / `22` |

## 5. Track 2 (`block_plus_sign.tsv`) & Track 3 (`block_colword_arc.tsv`)

### Track 2 — Literal Block Turn + Ring-2 Margin-Sign Fine-Tuning (`11` blocks / `24` lines, `n_info = 117–120`)

| Mode | Eval? | `PLANT_100` (`SHUF` / `ANG`) | `PLANT_50` (`SHUF` / `ANG`) | `remotefox` (`hit%`, `SHUF` / `ANG`) | `zl` (`SHUF` / `ANG`) | `it` (`SHUF` / `ANG`) |
|---|---|---|---|---|---|---|
| `FIXED_Q` | yes | 100.00% (`200/200` vs 88.9/89.3%) | 79.17% (`60` / `94`) | 61.67% (`70` / `65`) | 63.56% (`149` / `141`) | 61.54% (`49` / `55`) |
| `ANY_Q` | yes | 100.00% (`200/200` vs 95.7/95.7%) | 79.17% (`115` / `93`) | 70.83% (`154` / `144`) | 71.19% (`93` / `83`) | 70.09% (`140` / `152`) |

### Track 3 — Direct `12|34` Column-Word Arc Constraint (`8` informative column words / `18` lines, `n_info = 86–90`)

| Metric | Eval? | `PLANT_100` (`SHUF` / `ARC`) | `PLANT_50` (`SHUF` / `ARC`) | `remotefox` (`obs%`, `SHUF` / `ARC`) | `zl` (`SHUF` / `ARC`) | `it` (`SHUF` / `ARC`) |
|---|---|---|---|---|---|---|
| `colword_max` | yes | 100.00% (`199/200` / `200/200`) | 71.11% (`198/200` / `200/200`) | 50.00% (`31` [51.58] / `118` [49.04]) | 48.84% (`47` / `88`) | 48.86% (`63` / `120`) |
| `colword_mean` | **no** | 49.30% (`186/200` / `190/200`) | 38.05% (`199/200` / `199/200`) | 24.49% (`103` / `182`) | 23.78% (`113` / `173`) | 22.43% (`73` / `141`) |

## 6. Honest Limits

- **Status of `I245`'s circular-distance hint (`10.9` vs `12.8` places):** `I245`'s unregistered within-block hint stood on a pairwise circular-distance metric (`circ_dist`). Here, at exact real `f66r` informative density, `circ_dist` itself misses the `PLANT_MATCHED_100` gate (`192/200` `BLOCK_SHUF`, `29/31` `CONTIG_SHIFT`) and is marked `not evaluable` (real `remotefox` `96.73°` `49/200`, `zl` `90.70°` `99/200`, `it` `80.62°` `182/200`). Thus `I245`'s hint is not refuted by the circular-distance metric itself, but is not confirmed by the four within-block sharing measures that do have full real-density power (`pooled_tol0`, `pooled_tol15`, `lolo_tol0_diff`, `lolo_tol0_all`).
- **Single-page sample size & sparse-signal power:** `f66r` has only `15` column-word blocks (`32` lines, `150–152` strictly informative `12|34` tokens; `8/15` informative column words). At exact real density, `Track 1a` (`pooled_tol0`, `lolo_tol0_diff`, `lolo_tol0_all`) and `Track 3` (`colword_max`) retain full power even at **`50%` sparse signal** (`196–200/200`), whereas `Track 1b` (3-disc `page + block`) and `Track 2` (`BLOCK_PLUS_SIGN`) pass `200/200` at `100%` real-density signal (`PLANT_MATCHED_100`) but lose power at `50%` sparse signal (`PLANT_MATCHED_50`). Five sub-metrics/cells (`circ_dist`, 3 Track-1b assignments on `CONTIG_SHIFT`, and `colword_mean`) missed `PLANT_MATCHED_100` and are explicitly marked `not evaluable`.
- **Operationalization scope:** Tests only `box.wheel.thread` (`PROTOTYPE_CUTS`, `CLEAN`) on `f66r`; does not test non-thread wheel procedures, 4-disc `1|2|3|4`, two-position thread words, column words acting as non-thread keys/cribs, or any second column-word witness outside `f66r`.
