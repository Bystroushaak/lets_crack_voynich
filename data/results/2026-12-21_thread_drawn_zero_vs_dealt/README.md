# Is the Drawn Relative Disc Position (`Δ = 0°`) Special on `box.wheel.thread` Against Dealt Wheels? (I639)

```toml
datum = "2026-12-21"
jmeno = "thread_drawn_zero_vs_dealt"
rodina = "thread_wheel"
co = "Direct test of whether the drawn relative disc position (Delta = 0 deg) on box.wheel.thread (12|34, PROTOTYPE_CUTS = {whole, left, right}, CLEAN, ALL_RINGS) stands out more strongly on drawn f57v than on three pre-registered wheel nulls (200x DEALT_MATCHED via box.wheel.dealt_items.install_at_source(matched=True, pooled=False), 200x DEALT_POOLED_MATCHED(matched=True, pooled=True), and 200x RING_ROT independent rigid rotations of Rings 1/3/4 with Ring 2 fixed) across 12 primary word classes in both ZL and IT (5 stripped o- remainder classes, 2 whole o- word classes, 5 non-o- / all-prose classes) plus a 16-bucket diagnostic prefix breakdown (Group D)"
otazka = "Under box.wheel.thread (12|34), does the drawn relative disc position Delta = 0 deg stand out more strongly on drawn f57v (both rank0_ty and width-adjusted excess ex0_ty) than on matched dealt wheels (DEALT_MATCHED, DEALT_POOLED_MATCHED) and rigidly rotated rings (RING_ROT) — for stripped o- remainders, whole o- words, and words not starting with o?"
mira = "Pre-registered H_drawn_zero_special: a (class, null) cell is evaluable iff exact real-density PLANT_100 clears >= 196/200 on both rank0_ty and ex0_ty (strict '<') and specificity control PLANT_ALT_100 (137 deg) stays < 196/200 on rank0_ty; an evaluable class passes a null iff drawn f57v clears >= 196/200 on both rank0_ty and ex0_ty in both ZL and IT"
nula = "200x DEALT_MATCHED (per-ring sign-length-matched dealt Rings 1,3,4 keeping knife.SPECIAL), 200x DEALT_POOLED_MATCHED (pooled sign-length-matched across Rings 1,3,4 keeping knife.SPECIAL), and 200x RING_ROT (independent uniform rigid rotations of Rings (1,5), 3, (4,0) with Ring 2 fixed at 0 deg)"
kontrola = "Pre-registered exact real-density controls (PLANT_100 at 0 deg, PLANT_50 sparse 50%, PLANT_ALT_100 at 137 deg) evaluated on the exact same 3 x 200 null wheels: DEALT_POOLED_MATCHED passes 12/12 PLANT_100 (10/12 PLANT_50, 12/12 PLANT_ALT clean -> 12/12 evaluable); RING_ROT passes 12/12 PLANT_100 (8/12 PLANT_50, 12/12 PLANT_ALT clean -> 12/12 evaluable); DEALT_MATCHED passes 4/12 PLANT_100 (o_lbl_rest_H12, o_lbl_whole_ALL, o_prose_whole_ALL, nono_lbl_whole_ALL -> 4/12 evaluable; 8/12 miss rank0_ty >= 196/200 at 170-193/200 due to Ring-4 fixed/pair length buckets and are marked not evaluable)"
skript = "data/results/2026-12-21_thread_drawn_zero_vs_dealt/thread_drawn_zero_vs_dealt.py"
verdikt = "partly"
vysledek = "Class (o- remainders) and angle (Delta = 0 deg) were chosen after seeing I638; only the wheel nulls are new. Under box.wheel.thread (12|34), on the primary pre-registered null DEALT_MATCHED only 4/12 primary classes are evaluable (8/12 miss PLANT_100 rank0_ty >= 196 due to Ring-4 fixed/pair length buckets), and 1/4 evaluable classes passes in both ZL and IT: o_lbl_rest_H12 (DM 200/200 & 199/200). On the two secondary nulls where all 12/12 classes pass PLANT_100 (DEALT_POOLED_MATCHED and RING_ROT), o_lbl_rest_H12 (200/200 both), o_lbl_rest_ALL (199-200/200), and o_lbl_rest_H4 (200/200) pass both nulls in ZL and IT, and o_prose_rest_H12 passes DP in both (198/199) and RR in ZL (197/199; IT 193/199). By contrast, 0/7 whole o- word and non-o- / all-prose primary classes pass any evaluable null in both ZL and IT (whole o_prose_whole_ALL is flat/negative at 0 deg: rk0 164/145, ex0 -0.07/-0.32 pp, whereas o- remainders without o peak — indicating leading o does not sit on the same thread in this reading; all_prose_whole_ALL rk0 303/261, DP 171/156, RR 172/145). What is measured is a property of the drawing, not yet a scribe procedure: on the rays through the k signs, the other rings carry pieces from which k-strings can be assembled (2 to 5 pieces from any rings including centre R0, any ring order — not a two-piece outer+inner copy like I290) more often than on dealt or rotated wheels, across a ~6 deg plateau (-3 to +3 deg, surviving +-2.6 deg redrawing error). Diagnostic Group D shows one unified k-ray phenomenon: strings beginning with k whether as remainders after o or as whole words (ok_prose_rest and k_prose share 111/255 ZL & 109/262 IT all types and 61/132 & 59/136 info types, 48.8-50.0% of k_prose: ok_prose_rest +20.98/+20.09 pp, ok_lbl_rest +26.91/+32.80 pp, k_prose +13.18/+13.71 pp), together with y_prose (+13.60/+10.21 pp; DM 197/196, DP 199/199, RR 199/198, of which 7/10 top holding types are yk- strings on the same k rays plus 3/10 yt-), whereas ot- remainders (rk0 183/155, +0.43/-0.70 pp), o_other-, t-, ch-, sh-, d-, s- are flat at 0 deg and q- words avoid 0 deg (rk0 51/44, -3.56/-3.60 pp, peaking at 326 deg = -34 deg, confirming I290/I425; none of the 13 non-k/y buckets beats dealt wheels on peak_ex_ty in both ZL and IT)."
fakta = ["I639"]
skripty = [
  "data/results/2026-12-21_thread_drawn_zero_vs_dealt/thread_drawn_zero_vs_dealt.py",
  "data/results/2026-12-21_thread_drawn_zero_vs_dealt/inspect_drawn_zero.py",
]
soubory = [
  "data/results/2026-12-21_thread_drawn_zero_vs_dealt/plan.md",
  "data/results/2026-12-21_thread_drawn_zero_vs_dealt/drawn_zero_main.tsv",
  "data/results/2026-12-21_thread_drawn_zero_vs_dealt/drawn_zero_prefixes.tsv",
  "data/results/2026-12-21_thread_drawn_zero_vs_dealt/drawn_zero_examples.tsv",
  "data/results/2026-12-21_thread_drawn_zero_vs_dealt/drawn_zero_peak_width.tsv",
]
data_v_gitu = true
vyplneno = true
```

Directly calls `box.wheel.thread` (`12|34`, `PROTOTYPE_CUTS = {whole, left, right}`, `CLEAN`, `ALL_RINGS`, `Composition.region`, `Region.holds`), `box.wheel.envelope`, `box.wheel.arcs`, `box.wheel.dealt_items.install_at_source`, `box.wheel.knife.SPECIAL`, and `box.sources.pages`. Pre-registration of the wheel nulls, controls, metrics, and gate: [plan.md](plan.md) (committed before code at `d106614e`, seed `20261221`, zero parameter deviations; only `N_WORKERS` was adjusted from `10` to `12` before the completed run). **Selection disclosure:** the tested class (stripped `o-` remainders) and angle (`Δ = 0°`) were chosen **after seeing `I638`** on the same corpus; only the wheel nulls (`DEALT_MATCHED`, `DEALT_POOLED_MATCHED`, `RING_ROT`) and non-`o-` controls are new. `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication).

## 1. Pre-Registered Verdict — By the Letter First

1. **Control Gate (`PLANT_100`, `PLANT_50`, `PLANT_ALT_100` on the exact same `3 × 200` null wheels):**
   - **`DEALT_POOLED_MATCHED`:** **12/12 classes PASS** `PLANT_100` (`rank0_ty 196–200/200`, `ex0_ty 200/200`) and `PLANT_ALT_100` (`rank0_ty 51–188/200 < 196`, `peak_ex_ty 200/200`); `10/12` also pass `PLANT_50` → **12/12 evaluable**.
   - **`RING_ROT`:** **12/12 classes PASS** `PLANT_100` (`rank0_ty 199–200/200`, `ex0_ty 200/200`) and `PLANT_ALT_100` (`rank0_ty 25–184/200`, `peak_ex_ty 200/200`); `8/12` also pass `PLANT_50` → **12/12 evaluable**.
   - **`DEALT_MATCHED` (`pooled=False`):** **4/12 classes PASS** `PLANT_100` (`o_lbl_rest_H12` `200/200`, `o_lbl_whole_ALL` `200/200`, `o_prose_whole_ALL` `199/200`, `nono_lbl_whole_ALL` `197/200`; all `12/12` pass `ex0_ty = 200/200` and `PLANT_ALT_100` `32–191/200`), while **8/12 miss `rank0_ty >= 196/200` (`170–193/200`) and are marked `not evaluable` on `DEALT_MATCHED` by the pre-registered gate** (on Ring `4`, `len=7` has `1` moving item `oteeody` and `len=4`/`len=6` have `2` each, shifting `DEALT_MATCHED`'s null mean `rank0_ty` to `207–234` and creating exact `359/359` ties on `PLANT_100`).
2. **Pre-Registered `H_drawn_zero_special` Verdict (`verdikt = "partly"`, `stav = "⚠"`):**
   - **Primary pre-registered null (`DEALT_MATCHED`, `pooled=False`):** only **`4/12`** primary classes pass the `PLANT_100` control gate and are evaluable (`o_lbl_rest_H12`, `o_lbl_whole_ALL`, `o_prose_whole_ALL`, `nono_lbl_whole_ALL`); of those `4`, **`1/4` passes** `>= 196/200` on BOTH `rank0_ty` and `ex0_ty` in BOTH `ZL` and `IT`: **`o_lbl_rest_H12`** (`200/200` `ZL` & `199/200` `IT`; token-weighted `197/200` both).
   - **Secondary nulls (`DEALT_POOLED_MATCHED` and `RING_ROT`, both `12/12` evaluable):**
     - `o_lbl_rest_H12` (`DP 200/200` & `200/200`; `RR 200/200` & `200/200`), `o_lbl_rest_ALL` (`DP 200/200` & `200/200`; `RR 199/200` & `200/200`), and `o_lbl_rest_H4` (`DP 200/200` & `200/200`; `RR 200/200` & `200/200`) pass both nulls in both `ZL` and `IT`.
     - `o_prose_rest_H12` passes `DEALT_POOLED_MATCHED` in both `ZL` and `IT` (`198/199` both) and clears `RING_ROT` in `ZL` (`197/199`) while missing `rank0_ty` in `IT` (`193/199`; token-weighted passes `197–200/200` on all 3 nulls in both `ZL` and `IT`).
   - **FAILS (`0/8` remaining primary classes pass any evaluable null in both `ZL` and `IT`):**
     - `o_prose_rest_ALL` passes `DP` in `ZL` (`196/200`) but misses in `IT` (`192/197`, `RR 184/189`; peaks at `278°`).
     - `o_lbl_whole_ALL` fails all 3 nulls (`DM 185/182`, `DP 187/187`, `RR 185/182`; peaks at `279°`).
     - `o_prose_whole_ALL` is flat/negative at `0°` (`rk0 164/145`, `ex0 -0.07/-0.32 pp`, `DM 81/66`, `DP 89/77`, `RR 85/82`). In this reading, leading `o` therefore does not sit on the same thread as the remainder (territory of Form (b) of `popisek_jako_radek` and step-wise word composition).
     - All `5` non-`o-` and all-prose classes (`nono_lbl_whole_ALL`, `nono_prose_whole_H1`, `nono_prose_whole_H2`, `nono_prose_whole_ALL`, `all_prose_whole_ALL`) fail every evaluable null in both `ZL` and `IT` (`all_prose_whole_ALL`: `rk0 303/261`, `ex0 +1.75/+1.18 pp`, `DP 171/177` `ZL` & `156/170` `IT`, `RR 172/177` & `145/161`).

## 2. Startup Sanity Checks

1. **Exact `I638` anchor:** `o_lbl_rest_ALL` matched `I638` identically — `ZL n=621` (`n_info=325`, `rk0=357`, `ex0=+10.29`), `IT n=519` (`n_info=279`, `rk0=359`, `ex0=+13.58`).
2. **Exact rasterizer verification:** `8,000` random `(word, angle)` checks matched `Region.holds` `100%` (`8` IEEE-754 `±1e-6°` boundary tolerance hits) + `I290` `qokeeody`/`qokeody` anchor verified.
3. **Null structural invariants:** verified in fresh spawned processes before any cut — `DEALT_MATCHED` moved `79` items preserving per-ring counts, slot sign counts, `knife.SPECIAL`, and Ring `2`; `DEALT_POOLED_MATCHED` swapped across all `3` rings preserving global sign-count buckets, `knife.SPECIAL`, and Ring `2`; `RING_ROT` preserved exact per-ring item angular spans and kept Ring `2` at `0.0°`.

## 3. Primary Results Summary (`drawn_zero_main.tsv`, `N_NULL = 200`)

Win counts are reported as `wins_rank0_ty / wins_ex0_ty` out of `200` (strict `<`); `*` marks cells `not evaluable` on `DEALT_MATCHED` (`PLANT_100 rank0_ty < 196`).

| Class | Corpus | `n_info_ty` | `rk0` (`/359`) | `ex0` (`pp`) | `pk@arg` | `DEALT_MATCHED` (`mRk`) | `DEALT_POOLED` (`mRk`) | `RING_ROT` (`mRk`) |
|---|---|---:|---:|---:|---|---|---|---|
| `o_lbl_rest_H12` | `ZL` / `IT` | 92 / 88 | `357` / `357` | +12.54 / +15.62 | 17.97@358 / 17.90@359 | **200/200** / **199/200** (164/191) | **200/200** / **200/200** (163/167) | **200/200** / **200/200** (161/164) |
| `o_lbl_rest_ALL` | `ZL` / `IT` | 229 / 210 | `357` / `359` | +10.29 / +13.58 | 12.03@359 / 13.58@0 | 199/200* / 198/200* (218/216) | **200/200** / **200/200** (186/182) | **199/200** / **200/200** (170/168) |
| `o_lbl_rest_H4` | `ZL` / `IT` | 164 / 143 | `358` / `359` | +13.08 / +14.77 | 13.08@0 / 14.77@0 | 194/200* / 198/200* (234/227) | **200/200** / **200/200** (194/195) | **200/200** / **200/200** (171/170) |
| `o_prose_rest_H12` | `ZL` / `IT` | 392 / 412 | `355` / `354` | +7.19 / +6.50 | 7.95@359 / 7.22@359 | 195/200* / 194/198* (208/207) | **198/199** / **198/199** (190/186) | 197/199 / 193/199 (176/178) |
| `o_prose_rest_ALL` | `ZL` / `IT` | 601 / 625 | `350` / `337` | +5.24 / +3.87 | 6.90@278 / 6.43@278 | 187/199* / 183/192* (215/194) | 196/200 / 192/197 (186/175) | 194/197 / 184/189 (172/174) |
| `o_lbl_whole_ALL` | `ZL` / `IT` | 249 / 217 | `336` / `329` | +5.78 / +5.70 | 10.20@279 / 13.07@279 | 185/191 / 182/189 (179/191) | 187/194 / 187/193 (186/173) | 185/190 / 182/186 (171/174) |
| `o_prose_whole_ALL` | `ZL` / `IT` | 639 / 654 | `164` / `145` | -0.07 / -0.32 | 6.34@104 / 6.71@279 | 81/84 / 66/71 (191/192) | 89/95 / 77/84 (187/186) | 85/97 / 82/99 (180/178) |
| `nono_lbl_whole_ALL` | `ZL` / `IT` | 157 / 151 | `316` / `329` | +4.13 / +5.26 | 9.23@244 / 11.89@244 | 172/171 / 175/182 (194/197) | 194/197 / 196/196 (145/157) | 189/189 / 191/192 (177/185) |
| `nono_prose_whole_H1` | `ZL` / `IT` | 823 / 797 | `344` / `327` | +3.92 / +3.14 | 5.38@297 / 5.77@247 | 187/190* / 175/186* (185/183) | 193/196 / 188/193 (181/175) | 192/195 / 185/190 (180/182) |
| `nono_prose_whole_H2` | `ZL` / `IT` | 732 / 737 | `339` / `332` | +3.20 / +2.98 | 4.84@201 / 4.34@299 | 183/181* / 182/185* (211/189) | 189/189 / 186/190 (177/170) | 187/183 / 182/184 (178/179) |
| `nono_prose_whole_ALL` | `ZL` / `IT` | 1857 / 1850 | `332` / `292` | +2.38 / +1.71 | 4.27@245 / 4.20@245 | 185/188* / 173/182* (188/167) | 186/193 / 173/188 (179/163) | 187/188 / 160/175 (179/178) |
| `all_prose_whole_ALL` | `ZL` / `IT` | 2496 / 2504 | `303` / `261` | +1.75 / +1.18 | 3.56@104 / 3.94@104 | 175/182* / 162/175* (195/178) | 171/177 / 156/170 (185/171) | 172/177 / 145/161 (180/179) |

## 4. Group D Diagnostic Prefix Breakdown (`drawn_zero_prefixes.tsv`)

Pre-registered as a diagnostic table (outside the primary pass/fail gate) to localize which word starts drive the `Δ = 0°` spike and check whether any other prefix class has a dealt-wheel-beating best turn anywhere on the circle (`wins_peak_ex_ty` across all 16 buckets):

| Prefix bucket | Corpus | `n_info_ty` | `rk0` (`/359`) | `ex0` (`pp`) | `DM` (`rk/ex`) | `DP` (`rk/ex`) | `RR` (`rk/ex`) | `peak@arg` & `wins_pk` (`DM/DP/RR`) |
|---|---|---:|---:|---:|---|---|---|---|
| **`ok_prose_rest`** | `ZL` / `IT` | 132 / 136 | `358` / `358` | **+20.98 / +20.09** | **199/200** / **199/200** | **197/200** / **198/200** | **199/200** / **199/200** | 20.98@0 (`198/198/195`) / 20.09@0 (`199/195/194`) |
| **`ok_lbl_rest`** | `ZL` / `IT` | 66 / 63 | `358` / `358` | **+26.91 / +32.80** | 198/200 / 195/200 | **198/200** / **197/200** | **199/200** / **199/200** | 28.43@359 (`196/200/198`) / 32.80@0 (`200/200/200`) |
| `ot_prose_rest` | `ZL` / `IT` | 158 / 160 | `183` / `155` | +0.43 / -0.70 | 93/96 / 71/72 | 123/128 / 106/106 | 106/114 / 90/88 | 10.56@48 (`34/46/52`) / 13.05@48 (`137/138/129`) |
| `ot_lbl_rest` | `ZL` / `IT` | 70 / 75 | `274` / `320` | +4.23 / +6.87 | 126/122 / 164/157 | 178/177 / 188/188 | 163/165 / 188/181 | 14.23@303 (`32/40/61`) / 12.20@299 (`10/8/10`) |
| `o_other_prose_rest` | `ZL` / `IT` | 311 / 329 | `224` / `145` | +1.00 / -0.61 | 163/164 / 124/121 | 155/156 / 116/114 | 122/128 / 77/71 | 8.07@281 (`130/109/114`) / 8.20@281 (`153/136/134`) |
| `o_other_lbl_rest` | `ZL` / `IT` | 93 / 72 | `257` / `259` | +3.04 / +3.75 | 178/182 / 182/183 | 169/172 / 178/180 | 157/160 / 164/169 | 10.57@295 (`60/63/53`) / 13.48@117 (`85/88/72`) |
| **`k_prose`** (whole) | `ZL` / `IT` | 125 / 118 | `353` / `354` | **+13.18 / +13.71** | 196/199 / 192/199 | 193/199 / 190/198 | **198/199** / **197/198** | 15.58@105 (`166/171/172`) / 15.41@81 (`167/161/152`) |
| **`y_prose`** (whole) | `ZL` / `IT` | 163 / 176 | `357` / `352` | **+13.60 / +10.21** | **197/200** / **196/199** | **199/200** / **199/200** | **199/200** / **198/200** | 15.44@359 (`196/198/198`) / 12.49@359 (`183/184/175`) |
| `q_prose` (whole) | `ZL` / `IT` | 198 / 199 | `51` / `44` | **-3.56 / -3.60** | 5/4 / 6/5 | 18/18 / 12/13 | 42/36 / 38/39 | 17.14@326 (`167/154/175`) / 17.00@326 (`154/153/160`) |
| `ch_prose` (whole) | `ZL` / `IT` | 221 / 206 | `192` / `214` | +0.26 / +0.87 | 116/124 / 133/144 | 121/131 / 140/147 | 103/107 / 115/121 | 12.02@207 (`134/122/116`) / 12.52@207 (`139/134/126`) |
| `sh_prose` (whole) | `ZL` / `IT` | 238 / 231 | `136` / `199` | -0.85 / +0.61 | 91/98 / 120/119 | 103/116 / 138/142 | 87/97 / 119/123 | 10.92@76 (`27/23/38`) / 9.70@76 (`9/5/12`) |
| `t_prose` (whole) | `ZL` / `IT` | 110 / 105 | `224` / `180` | +1.77 / +0.24 | 107/105 / 90/91 | 144/144 / 115/115 | 141/136 / 119/120 | 15.40@305 (`112/134/119`) / 15.48@305 (`129/139/122`) |
| `d_prose` (whole) | `ZL` / `IT` | 227 / 221 | `217` / `129` | +1.30 / -1.07 | 109/111 / 82/83 | 134/135 / 81/85 | 131/133 / 74/77 | 14.52@329 (`188/189/187`) / 13.86@329 (`192/188/178`) |
| `s_prose` (whole) | `ZL` / `IT` | 98 / 111 | `125` / `105` | -1.96 / -3.18 | 114/110 / 107/92 | 97/96 / 90/80 | 77/74 / 67/63 | 14.37@30 (`97/94/79`) / 13.03@56 (`48/73/43`) |
| `l_prose` (whole) | `ZL` / `IT` | 174 / 178 | `317` / `307` | +4.40 / +4.01 | 197/197 / 195/196 | 186/185 / 185/188 | 174/174 / 166/165 | 12.45@105 (`171/159/158`) / 14.13@106 (`196/188/191`) |
| `other_nono_prose` | `ZL` / `IT` | 303 / 305 | `219` / `180` | +1.15 / +0.00 | 100/105 / 100/99 | 119/126 / 113/109 | 133/137 / 108/102 | 6.43@350 (`16/17/17`) / 6.89@158 (`39/52/56`) |

Notably, on `wins_peak_ex_ty` (best turn anywhere on `360°`), **none of the other 13 non-`k`/`y` buckets beats the dealt/rotated nulls in both `ZL` and `IT`**: only `ok_lbl_rest` (`196–200/200` on all 3 nulls in both `ZL` & `IT`) and `ok_prose_rest` (`DM 198/199`, `DP 198/195`, `RR 195/194`) clear or hug the gate, with `y_prose` clearing in `ZL` (`196/198/198`) and missing in `IT` (`183/184/175`), while `q_prose @ 326°` sits at `153–175/200`, `d_prose @ 329°` at `178–192/200`, `ot_prose_rest @ 48°` at `34–138/200`, and `l_prose @ 105–106°` at `158–196/200`.

Three sharp empirical facts emerge from Group D:
1. **One `k-` phenomenon (not two separate ones):** `ok_*_rest` and `k_prose` are both **strings beginning with `k`** and overlap heavily in types — `ok_prose_rest` (`255` `ZL` / `262` `IT` all types; `132`/`136` informative) and `k_prose` (`272`/`251` all; `125`/`118` informative) share **`111` `ZL` (`40.8%` of `k_prose`, `43.5%` of `ok_prose_rest`) and `109` `IT` (`43.4%`/`41.6%`)** all types, and **`61` `ZL` (`48.8%`/`46.2%`) and `59` `IT` (`50.0%`/`43.4%`)** informative types (`ok_lbl_rest` shares `62`/`60` all and `36`/`36` info types with `ok_prose_rest`, and `50`/`46` all and `31`/`29` info types with `k_prose`). Inside stripped `o-` remainders, `ot-` and `o_other-` are completely flat at `Δ = 0°` (`ot_prose_rest` `rk0 183/155`, `+0.43/-0.70 pp`, peaking at `48°`); the entire `o-` remainder spike sits in strings beginning with `k` (`ok_prose_rest` `+20.98/+20.09 pp`, `ok_lbl_rest` `+26.91/+32.80 pp`, `k_prose` `+13.18/+13.71 pp`).
2. **A second class — whole `y-` words:** `y_prose` (`rk0 357/352`, `+13.60/+10.21 pp`) clears `>= 196/200` on **ALL THREE nulls** (`DM 197/196`, `DP 199/199`, `RR 199/198`) in both `ZL` and `IT`.
3. **Anti-aligned `q-` (`qo-`) confirms `I290` / `I425`:** `q_prose` strongly avoids `Δ = 0°` (`rk0 51/44`, `-3.56/-3.60 pp`, `DM 5/4` & `6/5`), peaking at `326°` (`-34°`, `+17.14/+17.00 pp`) — confirming the known `qokar`/`oteeody` alignment of `I290` and `I425` (`turn 65` in `I425`'s convention) by another route.

## 5. Supplementary Diagnostics on Drawn `f57v` (`inspect_drawn_zero.py`)

### 5.1 Top 10 Holding Types at `Δ = 0°` and Item-Pair Spread (`drawn_zero_examples.tsv`, `ZL`)

**What "holding at `Δ = 0°`" actually measures in `box.wheel.thread`:** As the examples below show (`kain` = 3 pieces from R2+R1+R4; `kedy` = 3 pieces from R3+R2+R1; `keol` = 4 pieces from R3+R2+R0+R4; `ykeol` = 5 pieces), a word is assembled from **2 to 5 pieces taken from any rings (including centre `R0`) lying on one ray, in any ring order** — not a simple two-piece outer+inner copy like `I290`. Dealt and rotated wheels have the exact same freedom, so the comparison is fair and the statistical result stands: **on the rays through the `k` signs, the other rings carry pieces from which `k`-strings can be assembled (2 to 5 pieces, any ring order) more often than on dealt or rotated wheels.** As a scribe procedure this is not yet anything; it is a property of the drawing.

The `+21 pp` (`ok_prose_rest`) and `+14 pp` (`y_prose`) spikes are **not** carried by 2–3 pairs alone — they spread across **~8 distinct radial alignments around the wheel** (the single most frequent item-combo covers at most `4/53 = 7.5%` of holding `ok_prose_rest` types, `4/37 = 10.8%` of `k_prose`, and `4/57 = 7.0%` of `y_prose`). Note also that `9/10` top holding types of `ok_prose_rest` and `k_prose` are the **exact same strings** (`kain, kedy, keol, kam, keody, kair, kchor, keeo, keeor`), and **`7/10` top holding `y_prose` types are `yk-` words** (`ykaiin, ykar, ykol, yky, ykain, ykal, ykeol`) formed on the **exact same `k` radial spots** with a leading `y` cut from the right end of `ofchey`, `sheky`, `dshdy`, `okeey` (or `R2@48:y`), making this one unified `k`-ray phenomenon (with `3/10` remaining `y_prose` top types `ytaiin, ytar, ytol` on `R4@32:oteeody[y] + R2@61:t + R3@27:aiin/R3@28:otal` and `R1@21:yty + R4@18:ar`).

**Top 10 holding `ok_prose_rest` types (`53/132` info types, `476/802` info tokens; `k_prose` shares 9/10, `37/125` info types):**

| # | String | `ZL` `ok-` (`k-`) | Mask width | Exact `12\|34` composition(s) at `Δ = 0°` |
|---:|---|---:|---:|---|
| 1 | `kain` | 122 (42) | 49° | `R2@6:k[k] + R1@4:ar[a] + R4@5:aiin[in]` |
| 2 | `kedy` | 100 (45) | 129° | `R3@16:k[k] + R2@32:e[e] + R1@26:dshdy[dy]` |
| 3 | `keol` | 56 (19) | 136° | `R3@16:k[k] + R2@32:e[e] + R0@1:oparairdly[o] + R4@23:l[l]` |
| 4 | `kam` | 29 (7) | 128° | `R4@13:k[k] + R1@16:rkedam[am]` |
| 5 | `keody` | 23 (16) | 76° | `R3@16:k[k] + R2@32:e[e] + R0@1:oparairdly[o] + R1@26:dshdy[dy]` |
| 6 | `kair` | 17 (12) | 10° | `R2@6:k[k] + R4@5:aiin[ai] + R1@4:ar[r]` |
| 7 | `kaly` | 16 (—) | 260° | `R1@48:k[k] + R0@3:otardaly[aly]` \| `R2@57:k[k] + R1@41:okal[al] + R4@31:sheky[y]` |
| 8 | `kchor` | 13 (13) | 55° | `R1@34:karody[k] + R3@21:tchor[chor]` |
| 9 | `keeo` | 13 (10) | 20° | `R3@23:kedar[ke] + R2@49:e[e] + R4@30:otodal[o]` |
| 10 | `keeor` | 10 (6) | 20° | `R3@23:kedar[ke] + R2@49:e[e] + R4@30:otodal[o] + R0@6:ocfhor[r]` |

*(In `k_prose`, `#9` is `koldy` `n=7, w=81°`: `R2@57:k + R0@6:ocfhor[o] + R1@41:okal[l] + R3@26:daiin[d] + R4@31:sheky[y]` \| `R3@16:k + R0@1:oparairdly[o] + R4@23:l + R1@26:dshdy[dy]`.)*

**Top 10 holding `y_prose` types (`57/163` info types, `264/563` info tokens):**

| # | String | `ZL` `n` | Mask width | Exact `12\|34` composition(s) at `Δ = 0°` |
|---:|---|---:|---:|---|
| 1 | `ykaiin` | 35 | 170° | `R3@2:ofchey[y] + R2@6:k[k] + R4@5:aiin[aiin]` \| `R4@31:sheky[y] + R2@57:k[k] + R3@26:daiin[aiin]` |
| 2 | `ytaiin` | 34 | 145° | `R4@32:oteeody[y] + R2@61:t[t] + R3@27:aiin[aiin]` |
| 3 | `ykar` | 26 | 223° | `R3@2:ofchey[y] + R2@6:k[k] + R1@4:ar[ar]` |
| 4 | `ytar` | 16 | 108° | `R1@21:yty[yt] + R4@18:ar[ar]` |
| 5 | `ytol` | 12 | 79° | `R4@32:oteeody[y] + R2@61:t[t] + R3@28:otal[o] + R1@45:shkeal[l]` |
| 6 | `ykol` | 11 | 164° | `R1@26:dshdy[y] + R3@16:k[k] + R0@1:oparairdly[o] + R4@23:l[l]` \| `R2@48:y[y] + R3@23:kedar[k] + R0@2:olkeedal[ol]` |
| 7 | `yky` | 11 | 188° | `R2@48:y[y] + R3@23:kedar[k] + R1@37:okeey[y]` |
| 8 | `ykain` | 10 | 15° | `R3@2:ofchey[y] + R2@6:k[k] + R1@4:ar[a] + R4@5:aiin[in]` |
| 9 | `ykal` | 10 | 189° | `R4@31:sheky[y] + R2@57:k[k] + R1@41:okal[al]` |
| 10 | `ykeol` | 9 | 7° | `R1@26:dshdy[y] + R3@16:k[k] + R2@32:e[e] + R0@1:oparairdly[o] + R4@23:l[l]` |

### 5.2 Peak Width Profile `ex_ty(Δ)` for `Δ = -10°..+10°` (`drawn_zero_peak_width.tsv`)

Physical redrawing tolerance check (half a row place ≈ `±2.6°`, RemoteFox 25 Nov 2026): the `ok-`/`k-` peak is a **`~6°`-wide plateau (`-3°` to `+3°`, FWHM `≈ 5–6°`)** that comfortably survives `±2.6°` redrawing error; `y_prose` is slightly asymmetric, centered at `-1°` (`359°`, FWHM `≈ 4–5°`, strong from `-4°` to `0°`, dropping faster on `+1°..+2°`). Note also that on drawn `f57v`, `0°` is **not** the only prominent peak for `ok-` remainders: a secondary peak sits near one quarter-turn away at **`81°`** (`ok_prose_rest`: `+17.95` `ZL` / `+17.89` `IT` vs `+20.98/+20.09` at `0°`, with `80°–82°` in the top 6 angles; `ok_lbl_rest`: `81°` and `278°` at `+20.85` `ZL` / `+21.69` `IT`; `k_prose` `IT` peaks at `81°` `+15.41` vs `+13.71` at `0°`). Checking which `k` spots hold at `81°` vs `0°` (`ok_prose_rest`: `53` types at `0°`, `49` at `81°` with `31` shared, `43` at `278°` with `34` shared; weak bump at `176°` `+7.34`) shows these are quarter-turns between **different** `k`, `aiin`, and `e+dy` places across several rings — not simply the same inner pieces moving under a neighbouring Ring-2 `k` (e.g. at `81°`, `kain`/`kair` still use `R2@6:k` now meeting `R3:daiin/aiin`, while `kedy`/`keol`/`keody`/`koldy`/`kary` switch from `R3@16:k` to `R4@13:k` meeting `R2@32:e + R1@26:dshdy`). Full null-wheel angle curves were not saved to disk, so how often dealt wheels show two peaks of this height was not measured.

| Class (`ZL` / `IT`) | `-6°` | `-4°` | `-3°` | `-2°` | `-1°` | **`0°`** | `+1°` | `+2°` | `+3°` | `+4°` | `+6°` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `o_lbl_rest_ALL` | -1.5/-3.6 | +3.3/+3.6 | +5.9/+4.5 | +11.6/+11.2 | +12.0/+12.6 | **+10.3/+13.6** | +6.4/+9.8 | +9.4/+13.1 | +6.8/+9.3 | +3.3/+3.6 | -4.6/-3.6 |
| `o_lbl_rest_H12` | -0.5/+0.9 | +7.1/+8.8 | +10.4/+9.9 | +18.0/+16.8 | +16.9/+17.9 | **+12.5/+15.6** | +9.3/+12.2 | +11.4/+14.5 | +8.2/+9.9 | +2.8/+0.9 | -1.6/-3.7 |
| `o_prose_rest_H12` | +1.3/+0.7 | +3.1/+2.6 | +3.9/+2.9 | +7.7/+7.0 | +8.0/+7.2 | **+7.2/+6.5** | +4.1/+4.1 | +2.6/+3.3 | +1.8/+2.1 | -0.7/-0.8 | -2.5/-2.5 |
| `ok_prose_rest` | -1.7/-2.0 | -1.0/-0.5 | +6.6/+6.1 | +14.2/+14.2 | +21.0/+20.1 | **+21.0/+20.1** | +15.7/+14.2 | +14.2/+14.9 | +8.9/+11.3 | -1.0/+1.0 | -4.8/-4.2 |
| `ok_lbl_rest` | -11.0/-13.2 | -3.4/+1.1 | +7.2/+9.0 | +20.9/+23.3 | +28.4/+32.8 | **+26.9/+32.8** | +14.8/+20.1 | +23.9/+29.6 | +11.8/+23.3 | +1.2/+5.8 | -14.0/-11.6 |
| `k_prose` | +0.4/+1.0 | +3.6/+3.5 | +7.6/+7.8 | +9.2/+10.3 | +14.0/+13.7 | **+13.2/+13.7** | +11.6/+12.9 | +13.2/+13.7 | +7.6/+8.6 | -0.4/-1.5 | -4.4/-4.9 |
| `y_prose` | -0.5/-1.2 | +6.9/+5.7 | +8.1/+6.8 | +11.8/+9.6 | +15.4/+12.5 | **+13.6/+10.2** | +6.2/+2.8 | +4.4/+1.1 | +3.2/+1.7 | +0.1/-0.6 | -3.0/-2.9 |

### 5.3 Drawn `f57v` Radial Spots Under `k` and `y` on Ring 2 (`Δ = 0°`, factual reading only)

Directly reading `box.sources.wheel.glyphs` on drawn `f57v` at `Δ = 0°` (factual observation, not a tested causal mechanism):
- Under Ring-2 **`k`**: `p=6` (`339.6–341.6°`) meets R3 `ofchey`, R4 `aiin`; `p=23` (`74.8–77.4°`) meets R3 `yf`, R4 `@1171;`; `p=40` (`164.3–167.4°`) meets R3 `deeodal`, R4 `as`; `p=57` (`242.7–246.0°`) meets R3 `daiin`, R4 `sheky`.
- Under Ring-2 **`y`**: `p=14` (`28.4–30.7°`) meets R3 `o`, R4 `y`; `p=31` (`119.9–122.0°`) meets R3 `chedaiin`, R4 `t`; `p=48` (`206.2–208.0°`) meets R3 `kedar`, R4 `otodal`; `p=65` (`289.9–291.9°`) meets empty gaps on R3/R4.

## 6. Honest Limits

- **Scope:** Tests `box.wheel.thread` (`12|34`, `PROTOTYPE_CUTS = {whole, left, right}`, `CLEAN`) at `Δ = 0°` only. Does **not** test `3-disc` or `4-disc` groupings, `INNER`/`SIGN` cuts, two-position thread words, or non-thread procedures, and does **not** establish why drawn `f57v` places `aiin`/`deeodal`/`daiin`/`sheky`/`ofchey` under Ring-2 `k` and `chedaiin`/`kedar`/`otodal` under Ring-2 `y` (whether intentional design of a resting/reference disc alignment, a shared scribe-lexicon coincidence on a small number of radial spots, or another mechanism requires a separate constructive test).
- **`DEALT_MATCHED` (`pooled=False`) control power:** Because Ring `4` has `1` moving item of length `7` (`oteeody`) and `2` each of lengths `4` (`aiin`, `sheky`) and `6` (`teodar`, `otodal`), `8/12` primary classes fail the strict `PLANT_100 rank0_ty >= 196/200` gate on `DEALT_MATCHED` (`170–193/200`) and are therefore `not evaluable` on that null alone; `DEALT_POOLED_MATCHED` and `RING_ROT` pass `12/12` `PLANT_100` cleanly and confirm the exact same split (`o_lbl_rest` & `o_prose_rest_H12` pass, whole `o-` and general non-`o-` fail).
- **Group D multiple-bucket status:** Group D (`16` prefix buckets) was pre-registered as a diagnostic breakdown without a planted-control gate or multiple-testing correction; its sharp localization (`ok-` remainders, whole `k-`, whole `y-` vs flat `ot-`/`t-`/`ch-`/`sh-`/`d-`/`s-` and anti-aligned `q-`) is therefore a concrete empirical target for follow-up, not a separate primary verdict.
- **Piece-count limit (follow-up `I641`):** Follow-up `I641` (`data/results/2026-12-21_ruler_opposite_two_piece/README.md`) shows via an exact 2×2 ablation on drawn `f57v` (strictly `2` vs `all` pieces × centre `R0` excluded vs included) that this `Δ = 0°` spike lives in **`3–5`-piece compositions primarily on Rings `1–4`**, not on centre `R0` (`allpc_noR0` keeps `ok_prose_rest +18.46/+15.53 pp`, `k_prose +14.45/+16.21 pp`, `y_prose +11.72/+9.45 pp`, `rk0 355–359/359`). Restricted strictly to `2` pieces on Rings `1–4` (`I641`), `y-` vanishes (`-0.47/-1.96 pp`, `rk0 150/108`) and `ok-` remainders shrink to roughly one third (`+7.51/+5.39 pp`, `rk0 330/324`), falling below the `196/200` gate against `DEALT_POOLED_MATCHED` and `RING_ROT`.
