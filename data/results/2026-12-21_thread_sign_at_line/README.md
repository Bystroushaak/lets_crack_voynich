# Margin Sign-at-Line Setting on Physical `f57v` Ring 2 via `box.wheel.thread` (`f66r` & `f49v`) (`disky_radek_stranka` / `nastav_znakem`) (I635)

```toml
datum = "2026-12-21"
jmeno = "thread_sign_at_line"
rodina = "thread_wheel"
co = "One operationalization of the sign-at-line clause of disky_radek_stranka and nastav_znakem directly on box.wheel.thread (12|34 at 1-deg resolution and all 9 physical 3-disc assignments across 1|2|34, 1|23|4, 12|3|4 at 5-deg 72x72 resolution; PROTOTYPE_CUTS = {whole, left, right}, CLEAN; physical Ring-2 angles from box.sources.wheel.glyphs(2)) on f66r (28/32 mapped lines) and f49v (22/26 remotefox, 20/26 zl & it), testing d_line(l) = d_line_0 + dir * theta_R2(s_l, q) under both FIXED_Q (one quadrant per page) and ANY_Q (any of the 4 quadrants per line), plus non-parametric SIGN_GROUP_12_34 same-sign consistency"
otazka = "On f66r and f49v, when each line's margin sign s_l sets the rotating line disc to its exact physical Ring-2 angle (under 12|34 or any of the 9 three-disc page+line assignments, FIXED_Q or ANY_Q), does the true sign-to-line assignment explain more strictly informative tokens on box.wheel.thread than 200x SIGN_SHUF and 200x SIGN_ANGLE_SHUF?"
mira = "Pre-registered H_sign_at_line: any evaluable (config, mode) cell among 10 configs x 2 modes simultaneously >= 196/200 against both 200x SIGN_SHUF and 200x SIGN_ANGLE_SHUF across all three transcriptions (remotefox, zl, it) on f66r or f49v; plus secondary non-parametric SIGN_GROUP_12_34 (pooled and leave-one-line-out)"
nula = "200x SIGN_SHUF (permuting the page's mapped margin signs across its lines while keeping all lines and words fixed) and 200x SIGN_ANGLE_SHUF (holding the sign-to-line partition fixed while permuting the 17 Ring-2 places over the 68 physical Ring-2 angles), running the exact same global max optimization on every draw"
kontrola = "40 matched calibrated 85%-wheel / 15%-OOV PLANT controls (one per page x 10 configs x 2 modes on exact remotefox mapped-line skeletons) plus 2 matched PLANT_GROUP controls: all 40/40 pass 200/200 on both SIGN_SHUF (100.00% vs 64.26-95.15%) and SIGN_ANGLE_SHUF (100.00% vs 68.42-96.11%), and both PLANT_GROUP controls pass 200/200 on pooled (100.00% vs 81.98-88.03%) and lolo (88.32-94.31% vs 51.69-64.15%)"
skript = "data/results/2026-12-21_thread_sign_at_line/thread_sign_at_line.py"
verdikt = "no"
vysledek = "Refutes the Ring-2 sign-at-line operationalization of disky_radek_stranka and nastav_znakem on box.wheel.thread across all 40/40 evaluable (page, config, mode) cells on f66r and f49v (closing the sign-at-line thread gap left open by I634 without I245's qokar/delta 60-67 artifact): all 40/40 matched PLANT controls pass 200/200 on both SIGN_SHUF and SIGN_ANGLE_SHUF, whereas 0/20 cells on f66r and 0/20 cells on f49v pass H_sign_at_line (and 0/120 individual real rows clear >= 196/200 on both nulls; max on f66r is 179/200 SHUF & 182/200 ANG; on f49v only one single-reading row clears 196/200 on SHUF alone — 1|2|34 D0 FIXED_Q zl 198/200, yet ANG 174/200, remotefox 156/138, f66r 9/12). Secondary non-parametric SIGN_GROUP_12_34 (ignoring Ring-2 angles) also sits below null on both pages (f66r pooled 6-32/200, lolo 19-51/200; f49v pooled 43-63/200, lolo 48-162/200; both PLANT_GROUP 200/200). Does not test column-word block settings (slovo_sloupce_blok), 4-disc 1|2|3|4, two-position thread words, or any non-thread procedure."
fakta = ["I635"]
skripty = ["data/results/2026-12-21_thread_sign_at_line/thread_sign_at_line.py"]
soubory = [
  "data/results/2026-12-21_thread_sign_at_line/plan.md",
  "data/results/2026-12-21_thread_sign_at_line/sign_at_line_profiles.tsv",
  "data/results/2026-12-21_thread_sign_at_line/sign_at_line_results.tsv",
  "data/results/2026-12-21_thread_sign_at_line/sign_group_diag.tsv",
]
data_v_gitu = true
vyplneno = true
```

Directly calls `box.wheel.thread` (`12|34` and `TWO_TURN_GROUPINGS = ("1|2|34", "1|23|4", "12|3|4")`, `PROTOTYPE_CUTS = {whole, left, right}`, `CLEAN`, `ALL_RINGS`, `Composition.region`, `Region.holds`), `box.wheel.envelope`, `box.wheel.arcs`, `box.sources.wheel.glyphs(2)`, `box.sources.f66r`, and `box.sources.pages`. Pre-registration: [plan.md](plan.md) (committed before code at `7eccc6bf`, seed `20261221`, zero parameter deviations). `remotefox`, `zl`, and `it` are three transcriptions of the same manuscript sites (transcription independence, not independent replication).

**Scope (one operationalization of the sign-at-line clause of `disky_radek_stranka` and `nastav_znakem`):** Directly tests the sign-at-line setting left untested by `I634` (`d_line(l) = d_line_0 + dir · θ_R2(s_l, q)` using exact physical Ring-2 glyph midpoints of `f57v` on `box.wheel.thread`, across 2-disc `12|34` and all `9` physical 3-disc `(page_pair, line_disc)` assignments, under both `FIXED_Q` and `ANY_Q`, plus non-parametric `SIGN_GROUP_12_34` on `12|34`) on both column-signed pages (`f66r` and `f49v`) without `I245`'s `qokar`/`delta 60–67` scoring artifact. Does **not** test a column-word block setting (`slovo_sloupce_blok`), 4-disc `1|2|3|4` reading, two-position thread words, or any non-thread procedure.

## 1. Pre-Registered Verdict — By the Letter First

1. **Control gate (`40` matched `PLANT` controls + `2` `PLANT_GROUP` controls):** **40/40 PRIMARY CONTROLS AND 2/2 DIAGNOSTIC CONTROLS PASS `200/200` ON EVERY NULL.**
   - `f66r` (`20/20`): `100.00%` (`n_info = 208–223`) vs `SIGN_SHUF` `64.26–94.78%` (`200/200`) and `SIGN_ANGLE_SHUF` `68.42–95.55%` (`200/200`).
   - `f49v` (`20/20`): `100.00%` (`n_info = 87–104`) vs `SIGN_SHUF` `69.16–95.15%` (`200/200`) and `SIGN_ANGLE_SHUF` `74.18–96.11%` (`200/200`).
   - All `40/40` `(page, config, mode)` cells are therefore **evaluable**.
2. **Pre-registered `H_sign_at_line` verdict (`verdikt = "no"`):** **CLEANLY REFUTED (`0/20` cells pass on `f66r`; `0/20` cells pass on `f49v`).**
   - Across all `120` real `(page, config, mode, reading)` rows, **zero rows** simultaneously clear `>= 196/200` on both `SIGN_SHUF` and `SIGN_ANGLE_SHUF`.
   - On **`f66r` (`60` real rows):** zero rows reach `185/200` on either null (highest across all `60` rows: `12|34 ANY_Q it` `52.63%`, `SHUF 179/200`, `ANG 182/200`, where `remotefox` is `97/106` and `zl` is `123/145`; highest in `remotefox`: `12|3|4 D1 ANY_Q` `51.72%`, `SHUF 170/200`, `ANG 151/200`).
   - On **`f49v` (`60` real rows):** zero rows reach `196/200` on `SIGN_ANGLE_SHUF` (max `188/200` on `1|23|4 D0 ANY_Q zl`, where `remotefox` is `72/200`); only one single-reading row clears `196/200` on `SIGN_SHUF` alone (`1|2|34 D0 FIXED_Q zl`: `47.50%` vs `42.06%`, `SHUF 198/200`, yet `ANG 174/200`, `it 191/167`, `remotefox 156/138`, and on `f66r` the exact same config sits at `9/12` `remotefox`, `58/82` `zl`, `50/69` `it`).
3. **Secondary non-parametric diagnostic (`SIGN_GROUP_12_34`, ignoring Ring-2 angles completely):** **NEGATIVE ON BOTH PAGES.**
   - Both matched `PLANT_GROUP` controls pass `200/200` on pooled and leave-one-line-out (`lolo`): `f66r` `100.00%` (`200/200` vs `88.03%`) / `lolo 94.31%` (`200/200` vs `64.15%`); `f49v` `100.00%` (`200/200` vs `81.98%`) / `lolo 88.32%` (`200/200` vs `51.69%`).
   - Real `f66r` (`24` lines in repeated-sign groups, `n_info = 109–112`) sits below null across all three readings (`pooled 53.64–55.05%` `6–32/200` vs `57.8–58.3%`; `lolo 27.31–28.74%` `19–51/200` vs `31.7–32.6%`). Real `f49v` (`16–21` grouped lines, `n_info = 28–35`) likewise sits inside/below null (`pooled 57.14–64.29%` `43–63/200`; `lolo 21.13–31.73%` `48–162/200`).

## 2. Startup Sanity Checks

1. **Ring-2 physical angles & page sign mapping:** All `68` Ring-2 midpoint angles verified (`o@309.3°`, `y@29.6°`, `f/p` at place `8`); mapped lines verified: `f66r = 28/32` (`4` off-row: `(sh)` × 2, `air`, `195`), `f49v = 22/26` `remotefox` (`4` off-row: `@140;, @192;, @140;, @164;`), `20/26` `zl` and `it`.
2. **Exact rasterizer verification:** `8,000` checks (`100` sampled words × `20` random turns × `4` groupings) matched `Region.holds` `100%` identically (`10` IEEE-754 `±1e-6°` boundary tolerance hits).
3. **`I290` anchor check:** `qokeeody` and `qokeody` verified active on `12|34 (-30°)`, `1|2|34 (0°, -30°)`, and `12|3|4 (-30°, -30°)`.
4. **Vectorized scorer verification:** `score_fixed_q` and `score_any_q` matched naive scalar loops `100%` identically (`max_diff = 0`) on both `K = 360` (`12|34`) and `K = 72` (3-disc).

## 3. Part A — Profile Shares on Mapped Lines (`sign_at_line_profiles.tsv`)

| Page | Reading | Grouping | `n_mapped` | `n_tot` | `n_zero` (`%`) | `n_info` (`%`) | `n_joker` (`%`) |
|---|---|---|---:|---:|---:|---:|---:|
| `f66r` | `remotefox` | `12\|34` | 28 | 252 | 57 (22.62%) | 134 (53.17%) | 61 (24.21%) |
| `f66r` | `remotefox` | `1\|2\|34` | 28 | 252 | 31 (12.30%) | 161 (63.89%) | 60 (23.81%) |
| `f66r` | `remotefox` | `1\|23\|4` | 28 | 252 | 24 (9.52%) | 174 (69.05%) | 54 (21.43%) |
| `f66r` | `remotefox` | `12\|3\|4` | 28 | 252 | 26 (10.32%) | 174 (69.05%) | 52 (20.63%) |
| `f66r` | `zl` | `12\|34` / `1\|2\|34` / `1\|23\|4` / `12\|3\|4` | 28 | 256 | 23.1 / 12.9 / 10.6 / 11.3% | 133 / 159 / 170 / 171 | 25.0 / 25.0 / 23.1 / 21.9% |
| `f66r` | `it` | `12\|34` / `1\|2\|34` / `1\|23\|4` / `12\|3\|4` | 28 | 260 | 21.9 / 11.2 / 9.2 / 9.6% | 133 / 162 / 174 / 174 | 26.9 / 26.5 / 23.9 / 23.5% |
| `f49v` | `remotefox` | `12\|34` | 22 | 114 | 47 (41.23%) | 37 (32.46%) | 30 (26.32%) |
| `f49v` | `remotefox` | `1\|2\|34` | 22 | 114 | 36 (31.58%) | 48 (42.11%) | 30 (26.32%) |
| `f49v` | `remotefox` | `1\|23\|4` | 22 | 114 | 22 (19.30%) | 61 (53.51%) | 31 (27.19%) |
| `f49v` | `remotefox` | `12\|3\|4` | 22 | 114 | 20 (17.54%) | 70 (61.40%) | 24 (21.05%) |
| `f49v` | `zl` | `12\|34` / `1\|2\|34` / `1\|23\|4` / `12\|3\|4` | 20 | 107 | 35.5 / 29.9 / 16.8 / 15.0% | 34 / 40 / 54 / 62 | 32.7 / 32.7 / 32.7 / 27.1% |
| `f49v` | `it` | `12\|34` / `1\|2\|34` / `1\|23\|4` / `12\|3\|4` | 20 | 106 | 36.8 / 29.3 / 16.0 / 14.2% | 32 / 40 / 54 / 62 | 33.0 / 33.0 / 33.0 / 27.4% |

## 4. Part B & C — Primary Sign-at-Line Summary (`sign_at_line_results.tsv`, `200×` Nulls)

All `160` rows (`PLANT`, `remotefox`, `zl`, `it` across `2 pages × 10 configs × 2 modes`) are stored verbatim in [sign_at_line_results.tsv](sign_at_line_results.tsv). Compact summary showing every matched `PLANT` control and the `remotefox` reading plus the `(zl / it)` `SHUF` & `ANG` ranks:

### `f66r` (`28` mapped lines)

| Config (`assignment`) | Mode | `PLANT` (`SHUF` / `ANG`) | `remotefox` (`hit%`, `SHUF` / `ANG`) | `zl` (`SHUF` / `ANG`) | `it` (`SHUF` / `ANG`) |
|---|---|---|---|---|---|
| `12\|34 D1` (`line=34`) | `FIXED_Q` | 100.0% (`200/200` vs 66.0/69.0%) | 38.06% (`74` / `72`) | `149` / `168` | `98` / `108` |
| `12\|34 D1` (`line=34`) | `ANY_Q` | 100.0% (`200/200` vs 76.3/77.5%) | 51.49% (`97` / `106`) | `123` / `145` | `179` / `182` |
| `1\|2\|34 D2` (`page=1\|2;line=34`) | `FIXED_Q` | 100.0% (`200/200` vs 69.6/71.9%) | 32.92% (`0` / `0`) | `1` / `2` | `26` / `32` |
| `1\|2\|34 D2` (`page=1\|2;line=34`) | `ANY_Q` | 100.0% (`200/200` vs 77.6/78.6%) | 44.10% (`0` / `5`) | `3` / `5` | `13` / `23` |
| `1\|2\|34 D1` (`page=1\|34;line=2`) | `FIXED_Q` | 100.0% (`200/200` vs 90.7/92.4%) | 37.27% (`111` / `117`) | `140` / `134` | `113` / `135` |
| `1\|2\|34 D1` (`page=1\|34;line=2`) | `ANY_Q` | 100.0% (`200/200` vs 94.8/95.6%) | 40.99% (`5` / `4`) | `8` / `4` | `18` / `19` |
| `1\|2\|34 D0` (`page=2\|34;line=1`) | `FIXED_Q` | 100.0% (`200/200` vs 64.3/68.4%) | 34.16% (`9` / `12`) | `58` / `82` | `50` / `69` |
| `1\|2\|34 D0` (`page=2\|34;line=1`) | `ANY_Q` | 100.0% (`200/200` vs 80.0/81.2%) | 44.10% (`4` / `10`) | `3` / `3` | `94` / `123` |
| `1\|23\|4 D2` (`page=1\|23;line=4`) | `FIXED_Q` | 100.0% (`200/200` vs 78.1/80.4%) | 39.66% (`64` / `76`) | `11` / `19` | `35` / `29` |
| `1\|23\|4 D2` (`page=1\|23;line=4`) | `ANY_Q` | 100.0% (`200/200` vs 86.2/86.5%) | 48.85% (`82` / `80`) | `21` / `28` | `9` / `10` |
| `1\|23\|4 D1` (`page=1\|4;line=23`) | `FIXED_Q` | 100.0% (`200/200` vs 73.2/76.1%) | 40.23% (`87` / `89`) | `121` / `134` | `147` / `155` |
| `1\|23\|4 D1` (`page=1\|4;line=23`) | `ANY_Q` | 100.0% (`200/200` vs 83.3/84.2%) | 48.85% (`33` / `11`) | `94` / `82` | `142` / `126` |
| `1\|23\|4 D0` (`page=23\|4;line=1`) | `FIXED_Q` | 100.0% (`200/200` vs 78.0/80.0%) | 39.08% (`1` / `2`) | `24` / `32` | `52` / `55` |
| `1\|23\|4 D0` (`page=23\|4;line=1`) | `ANY_Q` | 100.0% (`200/200` vs 89.2/89.8%) | 48.85% (`11` / `11`) | `4` / `2` | `0` / `0` |
| `12\|3\|4 D2` (`page=12\|3;line=4`) | `FIXED_Q` | 100.0% (`200/200` vs 77.6/80.0%) | 40.80% (`25` / `36`) | `1` / `4` | `89` / `95` |
| `12\|3\|4 D2` (`page=12\|3;line=4`) | `ANY_Q` | 100.0% (`200/200` vs 85.0/85.6%) | 50.57% (`90` / `77`) | `96` / `99` | `6` / `5` |
| `12\|3\|4 D1` (`page=12\|4;line=3`) | `FIXED_Q` | 100.0% (`200/200` vs 76.0/77.8%) | 41.38% (`13` / `20`) | `17` / `26` | `54` / `60` |
| `12\|3\|4 D1` (`page=12\|4;line=3`) | `ANY_Q` | 100.0% (`200/200` vs 84.6/85.4%) | 51.72% (`170` / `151`) | `143` / `147` | `112` / `97` |
| `12\|3\|4 D0` (`page=3\|4;line=12`) | `FIXED_Q` | 100.0% (`200/200` vs 73.9/76.7%) | 39.08% (`0` / `0`) | `7` / `2` | `5` / `10` |
| `12\|3\|4 D0` (`page=3\|4;line=12`) | `ANY_Q` | 100.0% (`200/200` vs 87.7/88.1%) | 51.15% (`93` / `83`) | `60` / `62` | `63` / `51` |

### `f49v` (`22` mapped lines `remotefox`, `20` `zl`/`it`)

| Config (`assignment`) | Mode | `PLANT` (`SHUF` / `ANG`) | `remotefox` (`hit%`, `SHUF` / `ANG`) | `zl` (`SHUF` / `ANG`) | `it` (`SHUF` / `ANG`) |
|---|---|---|---|---|---|
| `12\|34 D1` (`line=34`) | `FIXED_Q` | 100.0% (`200/200` vs 69.2/74.2%) | 43.24% (`36` / `90`) | `7` / `4` | `2` / `2` |
| `12\|34 D1` (`line=34`) | `ANY_Q` | 100.0% (`200/200` vs 83.1/83.9%) | 62.16% (`144` / `170`) | `128` / `113` | `161` / `143` |
| `1\|2\|34 D2` (`page=1\|2;line=34`) | `FIXED_Q` | 100.0% (`200/200` vs 73.2/76.5%) | 39.58% (`125` / `161`) | `132` / `95` | `170` / `177` |
| `1\|2\|34 D2` (`page=1\|2;line=34`) | `ANY_Q` | 100.0% (`200/200` vs 88.7/89.0%) | 52.08% (`157` / `176`) | `170` / `181` | `8` / `5` |
| `1\|2\|34 D1` (`page=1\|34;line=2`) | `FIXED_Q` | 100.0% (`200/200` vs 87.9/90.8%) | 43.75% (`94` / `98`) | `3` / `4` | `4` / `0` |
| `1\|2\|34 D1` (`page=1\|34;line=2`) | `ANY_Q` | 100.0% (`200/200` vs 95.2/96.1%) | 47.92% (`146` / `125`) | `11` / `1` | `2` / `0` |
| `1\|2\|34 D0` (`page=2\|34;line=1`) | `FIXED_Q` | 100.0% (`200/200` vs 72.7/77.2%) | 41.67% (`156` / `138`) | `198` / `174` | `191` / `167` |
| `1\|2\|34 D0` (`page=2\|34;line=1`) | `ANY_Q` | 100.0% (`200/200` vs 87.6/88.5%) | 54.17% (`177` / `142`) | `166` / `107` | `177` / `111` |
| `1\|23\|4 D2` (`page=1\|23;line=4`) | `FIXED_Q` | 100.0% (`200/200` vs 83.3/85.6%) | 36.07% (`19` / `16`) | `13` / `4` | `62` / `46` |
| `1\|23\|4 D2` (`page=1\|23;line=4`) | `ANY_Q` | 100.0% (`200/200` vs 90.9/91.1%) | 45.90% (`118` / `98`) | `28` / `11` | `112` / `61` |
| `1\|23\|4 D1` (`page=1\|4;line=23`) | `FIXED_Q` | 100.0% (`200/200` vs 79.3/80.9%) | 36.07% (`96` / `51`) | `63` / `8` | `138` / `87` |
| `1\|23\|4 D1` (`page=1\|4;line=23`) | `ANY_Q` | 100.0% (`200/200` vs 88.2/91.1%) | 44.26% (`14` / `3`) | `174` / `159` | `90` / `49` |
| `1\|23\|4 D0` (`page=23\|4;line=1`) | `FIXED_Q` | 100.0% (`200/200` vs 77.6/81.8%) | 37.70% (`23` / `23`) | `119` / `92` | `174` / `134` |
| `1\|23\|4 D0` (`page=23\|4;line=1`) | `ANY_Q` | 100.0% (`200/200` vs 89.9/90.5%) | 47.54% (`122` / `72`) | `195` / `188` | `178` / `154` |
| `12\|3\|4 D2` (`page=12\|3;line=4`) | `FIXED_Q` | 100.0% (`200/200` vs 78.7/81.1%) | 41.43% (`40` / `30`) | `28` / `22` | `4` / `0` |
| `12\|3\|4 D2` (`page=12\|3;line=4`) | `ANY_Q` | 100.0% (`200/200` vs 91.7/91.6%) | 48.57% (`52` / `30`) | `118` / `80` | `156` / `109` |
| `12\|3\|4 D1` (`page=12\|4;line=3`) | `FIXED_Q` | 100.0% (`200/200` vs 75.0/76.7%) | 41.43% (`98` / `92`) | `22` / `1` | `0` / `0` |
| `12\|3\|4 D1` (`page=12\|4;line=3`) | `ANY_Q` | 100.0% (`200/200` vs 90.6/91.6%) | 50.00% (`148` / `147`) | `63` / `22` | `0` / `0` |
| `12\|3\|4 D0` (`page=3\|4;line=12`) | `FIXED_Q` | 100.0% (`200/200` vs 85.6/85.7%) | 44.29% (`125` / `149`) | `24` / `8` | `11` / `8` |
| `12\|3\|4 D0` (`page=3\|4;line=12`) | `ANY_Q` | 100.0% (`200/200` vs 91.7/92.0%) | 52.86% (`176` / `175`) | `151` / `89` | `91` / `72` |

### Secondary Diagnostic: `SIGN_GROUP_12_34` (`sign_group_diag.tsv`)

| Page | Reading | `n_lines` | `n_grouped` | `n_info_grp` | `pooled_pct` (`gt_pooled` vs null) | `lolo_pct` (`gt_lolo` vs null) |
|---|---|---:|---:|---:|---|---|
| `f66r` | `PLANT_GROUP` | 32 | 24 | 169 | 100.00% (`200/200` vs 88.03%) | 94.31% (`200/200` vs 64.15%) |
| `f66r` | `remotefox` | 32 | 24 | 112 | 54.46% (`16/200` vs 57.82%) | 28.74% (`44/200` vs 32.05%) |
| `f66r` | `zl` | 32 | 24 | 110 | 53.64% (`6/200` vs 58.28%) | 27.31% (`19/200` vs 32.55%) |
| `f66r` | `it` | 32 | 24 | 109 | 55.05% (`32/200` vs 57.86%) | 28.63% (`51/200` vs 31.70%) |
| `f49v` | `PLANT_GROUP` | 26 | 21 | 93 | 100.00% (`200/200` vs 81.98%) | 88.32% (`200/200` vs 51.69%) |
| `f49v` | `remotefox` | 26 | 21 | 35 | 60.00% (`59/200` vs 61.54%) | 21.13% (`48/200` vs 26.33%) |
| `f49v` | `zl` | 20 | 16 | 28 | 57.14% (`43/200` vs 60.29%) | 26.05% (`93/200` vs 26.21%) |
| `f49v` | `it` | 20 | 17 | 28 | 64.29% (`63/200` vs 64.43%) | 31.73% (`162/200` vs 27.27%) |

## 5. Honest Limits

- **Calibrated plant density vs. real `f49v` token count:** Each matched `PLANT` control drew `85%` strictly informative wheel tokens and `15%` OOV tokens (with zero jokers), yielding `n_info = 208–223` on `f66r` (vs `133–174` real) and `87–104` on `f49v` (vs `32–70` real, where Currier A `f49v` has `14–41%` OOV and `21–33%` jokers). The `200/200` control power therefore directly certifies high-wheel-share sign-driven turning on `f66r` and `f49v`, while sparse signals on `f49v` (only `32–37` real informative tokens on `12|34`) carry lower effective power.
- **Operationalization scope:** Together with `I634` (free per-line turns across Currier B), this closes both the free-line-turn and the Ring-2 sign-at-line thread operationalizations of `disky_radek_stranka` (and the Ring-2 sign-at-line thread operationalization of `nastav_znakem`). It does **not** test a column-word block setting (`slovo_sloupce_blok`, where each `f66r` column word sets its 2–3 line block), 4-disc `1|2|3|4` reading, two-position thread words, or any non-thread wheel procedure.
