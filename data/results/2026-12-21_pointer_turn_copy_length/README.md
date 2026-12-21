# Copy-Length Reversibility Curve (`L = 2, 3, 4`, `to-item-end`), Ring-1 Collision Forensics, and 3-Sign Reversible Pointer-Turn Evaluation on Currier B (I622)

```toml
datum = "2026-12-21"
jmeno = "pointer_turn_copy_length"
rodina = "neon"
co = "Directly calls box.wheel.angle_rings.load() (exact scanned 0.1-deg glyph centers on Rings 1-4, A=3600, Ring-2 4x17 letter middles, pink v pointers at 329.7/65.1/155.0/235.5 deg) for two linked measurements extending I620 and I621: (Part A) copy-length reversibility curve across L=2, 3, 4 contiguous clockwise signs, physical item-end copying (to_end), and minimum prefix-free disambiguating length (min_pf_len) on R1x4, R3x4, R1_R3_alt, R1_R1_R3_R4, Half_R1_02, and Half_R3_13 vs 100x DEALT_MATCHED and 100x PERTURBED_CROSS, plus exact Ring-1 colliding-string attribution (L=2 and L=3) and antipodal okal|okal swap ablation (R1_SWAP_OKAL); (Part B) exact out-of-sample Currier B evaluation (odd->even folios, ZL_B and IT_B, zero truncation across all unique reversible L=3 tables) of consecutive 2-word pairs (even_2word_fac3), 20x within-line word-order shuffles, and exact 3-sign aligned whole runs (even_run_exact3) vs 50x DEALT_MATCHED, 50x PERTURBED_CROSS, and calibrated positive control PLANT_THREE_REV (RT=8x1,000)."
otazka = "At what copy length (L=2, 3, 4, or to-item-end) does drawn f57v Ring 1 recover reversibility into the length-matched dealt band, which exact Ring-1 sign strings drive the L=2/L=3 collision excess, and do the untested reversible 3-sign pointer tables from I620 read continuous Currier B consecutive 2-word pairs and whole lines?"
mira = "Part A: reversible 17-output setting count n_rev(L) across 28,800 (schedule, h) settings at L=2, 3, 4 and to_end, minimum mean prefix-free length min_pf_len, and total/per-string colliding input pairs across 14,400 single-pointer sweeps on Ring 1 vs 100x DEALT_MATCHED and 100x PERTURBED_CROSS. Part B: odd-selected even_2word_fac3, 20x within-line word-order rank (plus 5 spot-checked PERTURBED_CROSS draws), and even_run_exact3 on ZL_B and IT_B vs 50x DEALT_MATCHED and 50x PERTURBED_CROSS."
nula = "100x (Part A) and 50x (Part B) DEALT_MATCHED (length-matched item permutations per ring keeping exact scanned 0.1-deg sign middles fixed) and PERTURBED_CROSS (real f57v rings with 4 uniform random arm angles), with full exact odd_2word_fac3 refitting on every draw in Part B; plus 20x within-line word-order shuffles and calibrated positive control PLANT_THREE_REV (8x1,000 exact round-trip)."
kontrola = "100% blind pre-registration (plan.md committed before code @ 0140717f, seed 20261221); executed with zero parameter deviations (Part B accelerated via exact 64-bit uint64 bitpacking with built-in reference equivalence check). Directly calls box.wheel.angle_rings.load(). Built-in sanity checks passed 100%: (1) L=2 and L=3 real-wheel counts reproduced I620 identically (R1x4 5/4336, R3x4 0/62, R1_R3_alt 1/475, R1_R1_R3_R4 0/15); (2) bitpacked L=3 scorer matched unfactored reference 100% on 500 2-word pairs x 70 tables (best=68). Calibrated positive control PLANT_THREE_REV (R1_R3_alt fixed/0/d=+1/h=1.8 deg, RT=8x1,000) passed every gate: exact blind recovery of all 4 parameters from 28,800 settings, even_2w=987/2,363 (41.77%, 20/20 word-order vs 370.4, 50/50 DEALT_MATCHED mean 82.7, 50/50 PERTURBED_CROSS mean 193.0), and even_run=329/500 (50/50 dealt mean 0.4, 50/50 pert mean 7.9). ZL and IT are two transcriptions of the same sites (transcription independence, not independent replication). Open limits: Part B tests fixed 3-sign clockwise copies at drawn relative ring alignment (Delta=0) without silent gaps, word resets, or variable prefix-free lengths."
skript = "data/results/2026-12-21_pointer_turn_copy_length/pointer_turn_copy_length.py"
verdikt = "refuted"
vysledek = "Part A (box.wheel.angle_rings.load(), 100x DEALT_MATCHED): drawn f57v Ring 1 stays decisively below length-matched dealt rings at the informative copy lengths — L=2 (R1x4: 5 vs 100/100 dealt higher, mean 221.1; Half_R1_02: 168 vs 100/100), minimum prefix-free length (R1x4: 1.559 vs 100/100 dealt shorter, mean 1.436, range 1.309-1.544), and STILL at L=3 (R1x4: 4,336 vs 98/100 dealt higher, mean 9,721.5; Half_R1_02: 10,351 vs 97/100) — whereas at L=4 both real and dealt saturate (about two thirds of all 28,800 settings: R1x4 19,156 vs 51/100, med 19,188.5; Half_R1_02 23,391 vs 49/100), so the gap closes automatically. Stopping copy at physical item boundaries (to_end) places Half_R1_02 at the dealt median (211 vs med 195.0, 46/100; R1x4 has only single-digit settings — 1 vs med 4.0, 65/100 — uninformative on its own). Ring-1 collision attribution replaces I613's shared-start ok/qok candidate and rules out adjacent okal|okal as the main cause (antipodal swap R1_SWAP_OKAL moves R1x4 L=2 only 5->6 and leaves min_pf_len unchanged at 1.559): 61.4% of L=2 collisions (21,551/35,112) and 65.6% of L=3 collisions (5,155/7,856) cross item boundaries — led by ro (4,251 vs 628.7, 100/100), yd (4,178 vs 753.6, 100/100 from y|daiir, otey|dshdy, dshdy|dkals), fo/ofo (1,388/863, 100/100 from defo|f|o + sh|ofol), vs/vsa (1,122, 100/100 from v|saly + vs|ar), aro/rok (1,144/941 from a|r|opaiin, r|okeey, qokar|okal, ar|okees), plus item-initial so (6,187 vs 2,643.9, 98/100 from soeos, soefchees, sos). Part B cleanly refutes 3-sign reversible pointer-turn reading on Currier B (0/4 configs pass H_three_rev; PLANT_THREE_REV passes 50/50 on both nulls and 20/20 word order with 329/500 whole runs): all 4 real configs achieve 0/1,216 whole runs, 3.30-3.69% consecutive 2-word pairs (R1x4 374/10,348 = 0/50 vs perturbed crosses mean 419.5; R1_R3_alt 382 = 27/50 dealt, 19/50 pert), and their 20/20 word-order excess is matched by 5/5 perturbed crosses via the 1-step seam."
fakta = ["I622"]
skripty = ["data/results/2026-12-21_pointer_turn_copy_length/pointer_turn_copy_length.py"]
soubory = ["plan.md", "copy_length_curve.tsv", "r1_collision_pairs.tsv", "three_sign_currier_b.tsv"]
data_v_gitu = true
vyplneno = "21 Dec 2026"
```

Pre-registered blindly in [plan.md](plan.md) (`0140717f`, seed `20261221`) before writing [pointer_turn_copy_length.py](pointer_turn_copy_length.py) and executed with zero parameter deviations (Part B accelerated via exact 64-bit `uint64` bitpacking verified against the unfactored reference). **Directly calls `box.wheel.angle_rings.load()`** (`A = 3,600` `0.1°` cells, exact scanned glyph centers on Rings 1–4, Ring-2 `4×17` letter middles `M`, and exact pink `v` pointers at `329.7°`, `65.1°`, `155.0°`, `235.5°`). `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication).

Built-in startup sanity checks passed `100%`:
1. **`I620` `L = 2` and `L = 3` reproduction:** `R1x4 = 5 / 4,336`, `R3x4 = 0 / 62`, `R1_R3_alt = 1 / 475`, `R1_R1_R3_R4 = 0 / 15` (exact match).
2. **`L = 3` bitpacked scorer verification:** Matched the unfactored reference `100%` on `500` `ZL_B` 2-word pairs across `70` unique tables (`best = 68`).

## 1. Part A: Copy-Length Reversibility Curve (`copy_length_curve.tsv`)

Reversible 17-output setting counts across all `28,800` `(schedule, h)` settings vs `100× DEALT_MATCHED` and `100× PERTURBED_CROSS` (plus `R1_SWAP_OKAL`: antipodal swap of `R1[40]=okal` at `236.1°` with `R1[18]=ofol` at `64.2°`, `171.9°` apart):

| Config | Mode | Drawn `f57v` | `R1_SWAP_OKAL` | `DEALT > real` | `DEALT` `mean` / `med` (`min–max`) | `PERT > real` (`mean`) |
| --- | --- | ---: | ---: | --- | --- | --- |
| `R1x4` | `L=2` | `5` | `6` | **`100/100`** | `221.1` / `165.0` (`8–1,382`) | `1/100` (`0.9`) |
| `R1x4` | `L=3` | `4,336` | `7,620` | **`98/100`** | `9,721.5` / `9,712.0` (`2,683–17,061`) | `0/100` (`3,347.8`) |
| `R1x4` | `L=4` | `19,156` | `21,486` | **`51/100`** | `18,734.6` / `19,188.5` (`8,703–22,924`) | `2/100` (`18,837.0`) |
| `R1x4` | `to_end` | `1` | `2` | `65/100` (`9` eq) | `10.7` / `4.0` (`0–121`) | `24/100` (`1.4`) |
| `R1x4` | `min_pf_len` | `1.559` | `1.559` | **shorter `100/100`** | `1.436` / `1.441` (`1.309–1.544`) | shorter `22/100` (`1.572`) |
| `Half_R1_02` | `L=2` | `168` | `398` | **`100/100`** | `1,555.5` / `1,433.5` (`316–3,688`) | `8/100` (`134.2`) |
| `Half_R1_02` | `L=3` | `10,351` | `14,422` | **`97/100`** | `15,943.9` / `16,360.0` (`7,611–21,916`) | `2/100` (`9,470.3`) |
| `Half_R1_02` | `L=4` | `23,391` | `24,805` | **`49/100`** | `22,897.3` / `23,262.0` (`14,762–25,631`) | `5/100` (`23,204.6`) |
| `Half_R1_02` | `to_end` | `211` | `239` | **`46/100`** | `225.6` / `195.0` (`21–688`) | `9/100` (`163.4`) |
| `R3x4` | `L=2 / 3 / 4` | `0 / 62 / 177` | — | `73 / 68 / 62` of `100` | `6.4 / 97.1 / 191.5` | `17 / 32 / 4` of `100` |
| `R3x4` | `min_pf_len` | `1.574` | — | shorter `66/100` | `1.535` / `1.529` (`1.324–1.721`) | shorter `63/100` (`1.554`) |
| `R1_R3_alt` | `L=2 / 3 / 4` | `1 / 475 / 1,259` | — | `74 / 66 / 55` of `100` | `9.7 / 617.3 / 1,227.5` | `16 / 4 / 9` of `100` |
| `R1_R1_R3_R4` | `L=2 / 3 / 4` | `0 / 15 / 97` | — | `0 / 90 / 24` of `100` | `0.0 / 39.1 / 86.6` | `0 / 45 / 8` of `100` |
| `Half_R3_13` | `L=2 / 3 / 4` | `155 / 1,134 / 1,592` | — | `49 / 54 / 62` of `100` | `168.9 / 1,122.8 / 1,587.9` | `0 / 1 / 2` of `100` |

**Key answer on Ring-1 copy length:** At the informative lengths (`L = 2`, `L = 3`, and `min_pf_len`), drawn Ring 1 stays decisively below dealt rings (`L = 2`: `5` vs `100/100` higher; `L = 3`: `4,336` vs `98/100` higher, mean `9,721.5`; `Half_R1_02` `10,351` vs `97/100`; and `min_pf_len = 1.559` worse than `100/100` dealt rings, range `1.309–1.544`). At `L = 4`, both real and dealt rings saturate (about two thirds of all `28,800` settings: `R1x4` `19,156` vs `51/100`, median `19,188.5`; `Half_R1_02` `23,391` vs `49/100`), so the gap closes automatically by saturation rather than indicating a 4-sign natural piece width. By contrast, when copying stops at physical item boundaries (`to_end`), `Half_R1_02` sits at the dealt median (`211` vs median `195.0`, `46/100`), showing that reading *across* item boundaries is specifically what collides (consistent with the canon that words are composed from steps emitting items; on `R1x4`, `to_end` yields only single-digit settings — `1` vs median `4.0`, `65/100` — uninformative on its own).

## 2. Part A2: Ring-1 Collision Attribution (`r1_collision_pairs.tsv`)

Across all `4 × 3,600 = 14,400` single-pointer sweeps on drawn Ring 1:
- **`L = 2` total colliding pairs:** `35,112` (`R1_SWAP_OKAL`: `31,932`) vs `100× DEALT_MATCHED` mean `22,077.5` (`100/100` dealt lower). Breakdown by item position: **`21,551` (`61.4%`) involve a cross-item boundary**, `6,334` (`18.0%`) `both_init`, `4,841` (`13.8%`) `both_internal`, `2,386` (`6.8%`) `init_plus_internal`.
- **`L = 3` total colliding pairs:** `7,856` (`R1_SWAP_OKAL`: `5,169`) vs `100× DEALT_MATCHED` mean `4,549.6` (`96/100` dealt lower). Breakdown: **`5,155` (`65.6%`) involve a cross-item boundary**, `1,645` (`20.9%`) `both_init`, `752` (`9.6%`) `init_plus_internal`, `304` (`3.9%`) `both_internal`.

Top excess colliding strings on drawn Ring 1 (real vs `100× DEALT_MATCHED` mean) and their exact physical source items on `f57v`:

| Width | Piece | Drawn `f57v` | `DEALT` mean | Excess (`dealt < real`) | Physical Ring-1 source items (angles) |
| --- | --- | ---: | ---: | --- | --- |
| `L=2` | **`ro`** | `4,251` | `628.7` | `+3,622.3` (`100/100`) | Cross-item `a\|r\|opaiin` (`163°`), `r\|okeey` (`199°`), `qokar\|okal` (`230°`), `ar\|okees` (`340°`) |
| `L=2` | **`so`** | `6,187` | `2,643.9` | `+3,543.1` (`98/100`) | Item-initial cluster `soeos` (`325°`), `soefchees` (`359°`), `sos` (`17°`) within `55°` |
| `L=2` | **`yd`** | `4,178` | `753.6` | `+3,424.4` (`100/100`) | Three consecutive `-y\|d-` seams: `y\|daiir` (`101°`), `otey\|dshdy` (`119°`), `dshdy\|dkals` (`129°`) |
| `L=2` | **`ar`** | `2,302` | `850.1` | `+1,451.9` (`99/100`) | `a\|r` (`159–163°`), `karody` (`185°`), `daram` (`214°`), `qokar` (`228°`) |
| `L=2` | **`fo`** | `1,388` | `150.8` | `+1,237.2` (`100/100`) | Cross-item `defo\|f\|o` (`33–41°`) + `sh\|ofol` (`63°`) within `30°` |
| `L=2` | `ok` | `4,358` | `3,150.8` | `+1,207.2` (`83/100`) | `okeey` (`203°`), `qokar` (`225°`), `okal\|okal` (`234–246°`), `o\|k` (`282–286°`) |
| `L=2` | **`vs`** | `1,122` | `133.2` | `+988.8` (`100/100`) | Cross-item `v\|saly` (`309–313°`) + `vs\|ar` (`333–339°`) only `24°` apart |
| `L=3` | **`vsa`** | `1,122` | `10.4` | `+1,111.5` (`100/100`) | Cross-item `v\|saly` + `vs\|ar` (`309–340°`) |
| `L=3` | **`aro`** | `1,144` | `92.9` | `+1,051.1` (`100/100`) | Cross-item `a\|r\|opaiin` (`159°`), `qokar\|okal` (`228°`), `ar\|okees` (`339°`) |
| `L=3` | **`ofo`** | `863` | `10.1` | `+852.9` (`100/100`) | Cross-item `defo\|f\|o` (`35–41°`) + `ofol` (`62–66°`) |
| `L=3` | **`rok`** | `941` | `96.5` | `+844.5` (`97/100`) | Cross-item `r\|okeey` (`199°`), `qokar\|okal` (`230°`), `ar\|okees` (`340°`) |
| `L=3` | `oka` | `1,001` | `477.2` | `+523.8` (`92/100`) | `qokar` (`225°`), `okal\|okal` (`234–246°`) |
| `L=3` | **`shof`** | `254` | `0.0` | `+254.0` (`100/100`) | Cross-item `sh\|ofol` (`57–64°`) |

**What this settles:** This replaces `I613`'s shared-start (`ok`/`qok`) neighbor candidate for the pointer-collision deficit and rules out adjacent `okal|okal` as the primary cause (`R1_SWAP_OKAL` moves `R1x4` `L=2` only from `5` to `6` and leaves `min_pf_len` unchanged at `1.559`, while partially relieving `L=3` from `4,336` to `7,620`). The `L=2` and `L=3` collision deficit on drawn Ring 1 is dominated (`61–66%`) by **repeated cross-item boundary strings** created by short single-letter/beak items (`v`, `r`, `f`, `o`, `y`, `a`) standing next to longer items (`v|saly` + `vs|ar`, `defo|f|o` + `sh|ofol`, `y|daiir` + `otey|dshdy` + `dshdy|dkals`, `a|r|opaiin` + `r|okeey` + `qokar|okal`) plus the `so-` cluster (`soeos`, `soefchees`, `sos`). Stopping copy at item boundaries (`to_end`) immediately eliminates those cross-item seams and returns `Half_R1_02` to the dealt median (`46/100`). Cross-reference with `I328` (`2026-11-16_ring_windows`): Ring-1 cross-item boundary pairs do not act as word seams (`ratio 1.05`, `221/1,000`), but occur `2.17×` above single-sign expectation *inside* words (`3/1,000`), so reading Ring 1 across item boundaries produces repeated word-internal pieces (`aro`, `rok`, `yd`).

## 3. Part B: 3-Sign Reversible Pointer-Turn Evaluation on Currier B (`three_sign_currier_b.tsv`)

Pre-registered criterion **`H_three_rev`** (`>= 48/50` vs BOTH `DEALT_MATCHED` and `PERTURBED_CROSS` on `even_2word_fac3` in BOTH `ZL_B` and `IT_B`, plus `>= 19/20` word-order exceeding spot-checked perturbed crosses): **FAILED (`0/4` real configs pass; `PLANT_THREE_REV` passes `100%` on every gate).**

| Config | `rev3` (`uniq`) | `ZL` selected (`g/o/d/h`) | `ZL` `even_2w` (`%`, `ord`) | `ZL` vs `DEALT` (`mean`) | `ZL` vs `PERT` (`mean`) | `ZL` `run` / `w_fac` | `IT` `even_2w` (`dealt` / `pert` / `ord`) |
| --- | ---: | --- | --- | --- | --- | ---: | --- |
| `R1x4` | `4,336` (`4,120`) | `fixed/2/d=1/152.7` | `374` (`3.61%`, `20/20` vs `265.6`) | `42/50` (`349.1`) | **`0/50`** (`419.5`) | `0` / `4,165` | `301` (`47/50` / **`9/50`** / `20/20`) |
| `R3x4` | `62` (`56`) | `fixed/0/d=-1/272.1` | `355` (`3.43%`, `20/20` vs `294.5`) | `35/50` (`330.2`) | `34/50` (`335.8`) | `0` / `4,025` | `250` (`32/50` / `35/50` / `20/20`) |
| `R1_R3_alt` | `475` (`423`) | `fixed/0/d=1/176.4` | `382` (`3.69%`, `20/20` vs `295.6`) | `27/50` (`378.4`) | `19/50` (`390.3`) | `0` / `4,102` | `277` (`24/50` / `14/50` / `20/20`) |
| `R1_R1_R3_R4` | `15` (`12`) | `follow/1/d=1/358.9` | `341` (`3.30%`, `20/20` vs `269.6`) | `21/50` (`356.4`) | `39/50` (`286.3`) | `0` / `3,911` | `269` (`27/50` / `45/50` / `20/20`) |
| `PLANT_THREE` | `423` (`RT=8×1,000`) | `fixed/0/d=1/1.8` (exact) | `987/2,363` (`41.77%`, `20/20` vs `370.4`) | **`50/50`** (`82.7`) | **`50/50`** (`193.0`) | **`329/500`** / `1,811` | `run` `50/50` dealt (`0.4`) / `50/50` pert (`7.9`) |

- **Zero whole-line reachability:** Every real `L = 3` config achieves **`0/1,216`** whole `even` runs in both `ZL_B` and `IT_B` (vs. `329/500` on `PLANT_THREE_REV`).
- **Perturbed crosses outperform real `R1x4`:** On `R1x4`, real `f57v` (`374`) ranks **`0/50`** against `PERTURBED_CROSS` (`mean 419.5`), even though perturbed crosses have *fewer* reversible `L = 3` tables (`mean 3,347.8` vs `4,336`).
- **Seam-driven `20/20` word-order check:** Spot-checking the first `5` `PERTURBED_CROSS` draws confirms the exact same 1-step seam artifact found in `I621`: `5/5` perturbed crosses on `R1x4` (`436/366`, `403/304`, `426/335`, `397/347`, `414/351`; all `20/20`) and `5/5` on `R1_R3_alt` (`393/317`, `401/291`, `435/342`, `411/286`, `395/283`; all `20/20`, excesses `+76` to `+125` matching or beating real `R1_R3_alt`'s `+86.4`) beat `20/20` within-line word-order shuffles.

## 4. Scope and Open Limits

- **Settled:** (1) Drawn Ring 1's reversible-setting deficit under fixed-width cross-item pointer copying persists across the informative lengths `L = 2` (`100/100`), `L = 3` (`98/100`), and `min_pf_len` (`100/100` longer than dealt), while at `L = 4` both real and dealt saturate (~two thirds of all `28,800` settings) so the gap closes; stopping copy at physical item boundaries (`to_end`) puts `Half_R1_02` at the dealt median (`46/100`; `R1x4` has single-digit counts `1` vs median `4`), because `61–66%` of collisions are cross-item seams (`ro/aro/rok`, `yd`, `fo/ofo`, `vs/vsa`); (2) fixed 3-sign reversible pink-pointer tables at `Delta = 0` are cleanly refuted on Currier B (`0/4` pass, `0/1,216` whole runs, `PLANT_THREE_REV` `50/50`).
- **Open:** Applies to fixed 3-sign clockwise copies at `Delta = 0` without silent gaps, word-boundary resets, or variable prefix-free / item-bounded (`to_end`) codebooks on Currier B.
