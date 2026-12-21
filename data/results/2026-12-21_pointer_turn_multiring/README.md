# Multi-Ring Extension of Astra's Reversible 17-Input Turn-and-Read-Next-Pink-Pointer Machine (`I583`) to Rings 1, 3, and 4 on Physical `f57v` (I620)

```toml
datum = "2026-12-21"
jmeno = "pointer_turn_multiring"
rodina = "neon"
co = "Directly calls box.wheel.angle_rings.load() (exact scanned 0.1-deg glyph centers on Rings 1-4, A=3600, Ring-2 4x17 letter middles, pink v pointers at 329.7/65.1/155.0/235.5 deg) to extend Astra's I583 stateful turn-and-read-next-pink-pointer machine from Ring 1 alone (R1x4 sanity check) to six extra-ring assignments (R3x4, R4x4, R1_R3_alt, R1_R4_alt, R1_R3_R4_R3, R1_R1_R3_R4) across all 28,800 mark x schedule settings in Mode 1 (exact reversible 17-output 2-sign and 3-sign tables) and Mode 2 (flexible 1-3 clockwise signs per turn, odd->even folios on ZL_B and IT_B, Xch and literal, plus 20x within-line word-order shuffles), calibrated against 50x DEALT_MATCHED, 50x PERTURBED_CROSS, and two positive planted controls."
otazka = "Does extending Astra's stateful I583 turn-and-read-next-pink-pointer machine from Ring 1 alone to Ring 3, Ring 4, or cross-ring R1/R3/R4 pointer assignments overcome I583's qokee obstruction and read Currier B prose above length-matched dealt rings and perturbed crosses?"
mira = "Mode 1: count of reversible 17-output 2-sign (and 3-sign) settings across 28,800 mark x schedule combos, boundary-free factor admissibility of qokee/qokeedy/shedy/chedy/qokaiin/daiin, held-out even_run (exact aligned) and even_word (factor-admissible) on ZL_B and IT_B vs 50x DEALT_MATCHED and 50x PERTURBED_CROSS. Mode 2: odd-selected flexible 1-3 clockwise even_run and even_word coverage (Xch and literal) and recorded vs 20x within-line word-order shuffles vs both 50x nulls."
nula = "50x DEALT_MATCHED (length-matched item permutations within each of Rings 1, 3, 4 keeping exact scanned 0.1-deg glyph centers, Ring-2 M, and pink pointers fixed) and 50x PERTURBED_CROSS (real f57v rings with 4 uniform random arm angles), both with full 28,800-setting / odd-folio refitting per draw; plus 20x within-line word-order shuffles and two calibrated planted controls (PLANT_TWO_REV 8x1000 RT and PLANT_FWD_70)."
kontrola = "100% blind pre-registration (plan.md committed before code @ 90dd8e45, seed 20261221); executed with zero parameter deviations (exact table deduplication removed any truncation on null draws). Directly calls box.wheel.angle_rings.load(). Built-in I583 sanity check on R1x4 passed exactly: 5/28,800 reversible 2-sign settings (follow/0 at 77.2-77.5 deg and follow/1 at 14.3 deg), 0/5 admitting qokee. Both positive planted controls passed 50/50 against both nulls: PLANT_TWO_REV(R1_R3_alt) (RT=8x1000) reached 360/500 even_run vs DEALT_MATCHED mean 1.2 (50/50) and PERTURBED_CROSS mean 0.5 (50/50); PLANT_FWD_70(R1_R3_alt) recovered exact planted follow/1/d=+1/h=123.4 deg and reached 359/500 even_run vs DEALT_MATCHED mean 261.8 (50/50) and PERTURBED_CROSS mean 318.5 (50/50). ZL and IT are two transcriptions of the same sites (transcription independence, not independent replication). Pre-registered criterion outcomes by the letter: Mode 1 reversible two-sign word criterion PASSED on R1_R3_alt (fixed/Q2/h=109.8 deg, d=-1: admits qokee, ZL_B 5070/11564 49/50 dealt & 50/50 pert, IT_B 4854/11369 49/50 dealt & 50/50 pert; 45/46 nonzero dealt & 13/13 nonzero pert); Mode 2 flexible forward run criterion FAILED (0/6 extra-ring configs pass). Post-run forensic limits on the Mode 1 R1_R3_alt hit (motivating partial verdict): (1) whole-line reachability is effectively zero (0/1219 odd runs, 1/1216 even runs = isolated 4-sign word okar, vs 360/500 on PLANT_TWO_REV); (2) cross-word pair admissibility is zero-excess (479/10348 = 4.63% consecutive even pairs vs 484/10348 = 4.68% within-line word-order shuffled); (3) 56.2% of even words remain impossible (including qokaiin, daiin; 28.9% boundary-aligned even-length words; 2.0% of 8-sign and 0% of 9-10-sign words); (4) the word-level edge comes from a single 4-pointer chain (P0:qo -> P3:ke -> P2:ed/ey -> P1:y* plus P1:she -> P0:dy), still beaten by 1/50 dealt draws (5392, uncorrected across 6 extra-ring configs); (5) tests 7 named pointer-ring assignments without gaps/resets/around-contact widening (cf. I583-I604)."
skript = "data/results/2026-12-21_pointer_turn_multiring/pointer_turn_multiring.py"
verdikt = "partial"
vysledek = "Directly closes I583's 'extra rings' open door on physical f57v (box.wheel.angle_rings.load(), reproducing I583 R1x4 5/28,800 exactly; both planted controls 50/50 on both nulls). Pre-registered Mode 1 reversible 2-sign word criterion MET BY THE LETTER on R1_R3_alt (1,3,1,3): its sole reversible setting (fixed/Q2/h=109.8 deg, d=-1) overcomes I583's qokee obstruction (admitting qokee, qokeedy, shedy, chedy; still blocking qokaiin, daiin) and covers 5,070/11,564 (43.8%) held-out ZL_B even words (49/50 DEALT_MATCHED mean 3,882.8, 50/50 PERTURBED_CROSS mean 1,143.8; 45/46 nonzero dealt, 13/13 nonzero pert) and 4,854/11,369 (42.7%) IT_B (49/50, 50/50), while the other 5 extra-ring configs have 0/28,800 reversible 2-sign settings. However, post-run forensics show it fails completely as a continuous multi-word or line reader: 1/1,216 even runs (isolated 4-sign okar vs 360/500 on PLANT_TWO_REV), 479/10,348 (4.63%) consecutive 2-word pairs vs 484/10,348 (4.68%) shuffled, and 56.2% impossible words (2.0% at len 8, 0% at len 9-10). Pre-registered Mode 2 flexible 1-3 clockwise forward criterion FAILS across all 6 extra-ring configs (R1_R3_alt 196/1,216 even runs, 28/50 dealt mean 204.0, 32/50 pert mean 187.4, word-order real vs shuf 186/185.9)."
fakta = ["I620"]
skripty = ["data/results/2026-12-21_pointer_turn_multiring/pointer_turn_multiring.py"]
soubory = ["plan.md", "reversible_multiring.tsv", "forward_multiring.tsv"]
data_v_gitu = true
vyplneno = "21 Dec 2026"
```

Pre-registered blindly in [plan.md](plan.md) (`90dd8e45`, seed `20261221`) before writing [pointer_turn_multiring.py](pointer_turn_multiring.py) and executed with zero parameter deviations. **Directly calls `box.wheel.angle_rings.load()`** (`A = 3,600` `0.1°` cells, exact scanned glyph centers on Rings 1–4, Ring-2 `4×17` letter middles `M`, and exact pink `v` pointers at `329.7°`, `65.1°`, `155.0°`, `235.5°`). `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication).

Built-in `I583` sanity check passed on startup: `R1x4` `(1, 1, 1, 1)` reproduced Astra's exact `5/28,800` reversible 2-sign settings (`('follow', 0, 772..775)` = `77.2°–77.5°` and `('follow', 1, 143)` = `14.3°`), with `0/5` admitting `qokee` and `qokeedy`.

## 1. Pre-Registered Criteria Outcome (Reported by the Letter First)

- **Mode 1 — Reversible `two`-sign criterion (`H_multiring_turn`):** **MET BY THE LETTER** on `R1_R3_alt` `(1, 3, 1, 3)`. It yields `1/28,800` reversible 17-output setting (`fixed`, quarter `Q2`, `h = 109.8°`, direction `d = -1`), admits `qokee` (`True`, plus `qokeedy`, `shedy`, `chedy`), and beats `49/50` `DEALT_MATCHED` and `50/50` `PERTURBED_CROSS` on held-out `even_word` in both `ZL_B` (`5,070/11,564`) and `IT_B` (`4,854/11,369`). All other `5` extra-ring configs yield `0/28,800` reversible 2-sign settings. Positive control `PLANT_TWO_REV(R1_R3_alt)` passes `8×1,000` round-trip and `50/50` against both nulls (`360/500` `even_run` vs means `1.2` and `0.5`).
- **Mode 2 — Flexible `forward` (`1–3` clockwise signs/turn) criterion:** **FAILED (`0/6` extra-ring configs pass).** No extra-ring config reaches `>= 48/50` against both nulls on held-out `even_run` in `ZL_B` and `IT_B` (`R1_R3_alt` peaks at `196/1,216` runs, `28/50` dealt mean `204.0`, `32/50` pert mean `187.4`, with zero word-order sensitivity `186 / 185.9`). Positive control `PLANT_FWD_70(R1_R3_alt)` recovers the exact planted setting (`follow/1/d=+1/h=123.4°`) and passes `50/50` against both nulls (`359/500` vs means `261.8` and `318.5`).

## 2. Mode 1: Exact Reversible 17-Output Tables (`reversible_multiring.tsv`)

Across `28,800` `(schedule, h)` settings per configuration (`odd` selection -> `even` evaluation, `ZL_B even_run = 1,216`, `even_word = 11,564`; `IT_B even_run = 1,215`, `even_word = 11,369`; full exact table deduplication with zero truncation on all 50 null draws):

| Config | Rings | `rev2` (`max`) | `rev3` (`max`) | Core admits (`qokee`/`qokeedy`/`shedy`/`chedy`/`qokaiin`/`daiin`) | `ZL` `even_run` / `even_word` | vs `DEALT` (`mean`) | vs `PERT` (`mean`) | `IT` `even_word` (`dealt` / `pert`) |
| --- | --- | ---: | ---: | --- | ---: | --- | --- | --- |
| `R1x4` (sanity) | `1,1,1,1` | `5` (`17`) | `4,336` (`17`) | `0 / 0 / 5 / 0 / 0 / 1` | `1` / `4,327` | `40/50` (`3,766.6`) | `50/50` (`1,221.3`) | `4,106` (`44/50` / `50/50`) |
| `R3x4` | `3,3,3,3` | `0` (`16`) | `62` (`17`) | `0 / 0 / 0 / 0 / 0 / 0` | `0` / `0` | `0/50` (`2,747.5`) | `0/50` (`889.8`) | `0` (`0/50` / `0/50`) |
| `R4x4` | `4,4,4,4` | `0` (`15`) | `0` (`16`) | `0 / 0 / 0 / 0 / 0 / 0` | `0` / `0` | `0/50` (`0.0`) | `0/50` (`0.0`) | `0` (`0/50` / `0/50`) |
| **`R1_R3_alt`** | **`1,3,1,3`** | **`1` (`17`)** | **`475` (`17`)** | **`1 / 1 / 1 / 2 / 0 / 0`** | **`1` / `5,070`** | **`49/50` (`3,882.8`)** | **`50/50` (`1,143.8`)** | **`4,854` (`49/50` / `50/50`)** |
| `R1_R4_alt` | `1,4,1,4` | `0` (`15`) | `0` (`16`) | `0 / 0 / 0 / 0 / 0 / 0` | `0` / `0` | `0/50` (`0.0`) | `0/50` (`0.0`) | `0` (`0/50` / `0/50`) |
| `R1_R3_R4_R3` | `1,3,4,3` | `0` (`16`) | `0` (`16`) | `0 / 0 / 0 / 0 / 0 / 0` | `0` / `0` | `0/50` (`0.0`) | `0/50` (`0.0`) | `0` (`0/50` / `0/50`) |
| `R1_R1_R3_R4` | `1,1,3,4` | `0` (`16`) | `15` (`17`) | `0 / 0 / 0 / 0 / 0 / 0` | `0` / `0` | `0/50` (`0.0`) | `0/50` (`0.0`) | `0` (`0/50` / `0/50`) |
| `PLANT_TWO_REV` | `1,3,1,3` | `1` (`17`) | — | `RT = 8×1,000` | `360/500` / `1,235` | `50/50` (`1.2`) | `50/50` (`0.5`) | `360/500` (`50/50` / `50/50`) |

### Forensic Inspection of the Sole Extra-Ring Reversible Setting (`R1_R3_alt`, `fixed/Q2/h=109.8°`, `d=-1`)

The unique reversible `R1_R3_alt` setting (`fixed`, quarter `Q2`, `h = 109.8°`) reads the four alternating pointers (`P0(R1) → P3(R3) → P2(R1) → P1(R3)` for `d = -1`) as:

- `P0 (R1, Q2)`: `in sa er she ksh so da dy ea shk ol do al lo ok ar qo`
- `P1 (R3, Q2)`: `ee lk ol lo dl eo ok do od so es she ey fch of yo ot`
- `P2 (R1, Q2)`: `yd dsh ey ot ro da sy ys yt ly dd rd sa fo sho msh ed`
- `P3 (R3, Q2)`: `ed ke shk rsh or tch ot vo lv al eo de xd yx ty et kch`

Why the `d = -1` table met the pre-registered word-level criterion — and why post-run forensics still judge it **partial (`⚠`), not a continuous manuscript reader**:

1. **Conditional null check holds on isolated words:** Because `4/50` `DEALT_MATCHED` draws and `37/50` `PERTURBED_CROSS` draws have `0` reversible settings, conditioning strictly on draws with `>= 1` reversible setting leaves `46` `DEALT_MATCHED` draws (mean `4,220.4`, max `5,392`, top 5 `[5392, 5035, 4966, 4905, 4899]`) and `13` `PERTURBED_CROSS` draws (mean `4,399.4`, max `5,008`, top 5 `[5008, 4910, 4837, 4828, 4810]`). `5,070` still beats `45/46` nonzero `DEALT_MATCHED` and `13/13` nonzero `PERTURBED_CROSS` draws (`1/50` dealt draw still beats it at `5,392`, uncorrected across the 6 extra-ring configs).
2. **Whole-line reachability fails completely:** `0/1,219` `odd` runs and only `1/1,216` `even` runs pass exact reachability — and that lone hit is the single isolated 4-sign word `okar` (vs. `360/500` = `72%` on `PLANT_TWO_REV(R1_R3_alt)`).
3. **Cross-word coupling is zero:** Across `10,348` consecutive 2-word pairs on `even` lines (concatenated without space), only `479` (`4.63%`) are factor-admissible — below within-line word-order shuffling (`484/10,348` = `4.68%`).
4. **Word coverage collapses with length and misses core vocabulary:** `56.2%` of held-out `even` words (`6,494/11,564`) are impossible (including `qokaiin` and `daiin`); exact boundary-aligned even-length words reach only `1,684/5,831` (`28.9%`). By sign length (`d = -1` vs `d = +1`): `1: 98.1%`, `2: 94.4%`, `3: 77.3%`, `4: 49.2%`, `5: 28.5%`, `6: 22.9%` (vs `6.2%` for `d=+1`), `7: 21.8%` (vs `3.3%`), `8: 2.0%` (`5/255`), `9–10: 0.0%` (`0/112`).
5. **Single-chain mechanism of the word-level edge:** Almost the entire `+1,125` excess of `d = -1` (`5,070`) over `d = +1` (`3,945`) comes from one 4-pointer chain (`P0(R1):qo → P3(R3):ke → P2(R1):ed/ey → P1(R3):y*`, plus `P1(R3):she → P0(R1):dy`), which admits `shedy` (`211`), `qokeedy` (`163`), `qokeey` (`119`), `okeedy` (`63`), `okar` (`57`), `qokey` (`55`), and `okal` (`54`).

## 3. Mode 2: Flexible `forward` (`1–3` Clockwise Signs per Turn, `forward_multiring.tsv`)

Every config is selected strictly on `odd` folios across all `8` schedules × `2` directions × `3,600` marks `h` and evaluated out-of-sample on `even` folios (`1,216` `ZL_B` runs, `1,215` `IT_B` runs):

| Config | `ZL` selected (`g/o/d/h`) | `ZL` `even_run` (`lit`) | `ZL` `ord` (`real/shuf`) | `ZL` vs `DEALT` (`mean`) | `ZL` vs `PERT` (`mean`) | `IT` `even_run` (`dealt` / `pert`) |
| --- | --- | ---: | --- | --- | --- | --- |
| `R1x4` (sanity) | `follow/0/d=-1/h=206.9` | `189` (`154`) | `180 / 174.2` | `45/50` (`116.9`) | `32/50` (`177.1`) | `194` (`45/50` / `32/50`) |
| `R3x4` | `follow/3/d=-1/h=89.5` | `73` (`50`) | `64 / 63.6` | `13/50` (`93.2`) | `5/50` (`84.1`) | `70` (`12/50` / `4/50`) |
| `R4x4` | `fixed/0/d=+1/h=132.0` | `9` (`9`) | `6 / 4.2` | `48/50` (`5.3`) | `19/50` (`9.4`) | `9` (`47/50` / `18/50`) |
| `R1_R3_alt` | `fixed/0/d=+1/h=287.3` | `196` (`161`) | `186 / 185.9` | `28/50` (`204.0`) | `32/50` (`187.4`) | `195` (`26/50` / `32/50`) |
| `R1_R4_alt` | `follow/2/d=+1/h=32.6` | `59` (`54`) | `51 / 41.5` | `37/50` (`54.4`) | `8/50` (`87.8`) | `60` (`36/50` / `7/50`) |
| `R1_R3_R4_R3` | `follow/3/d=+1/h=89.5` | `55` (`44`) | `45 / 48.9` | `1/50` (`126.9`) | `1/50` (`117.3`) | `48` (`1/50` / `0/50`) |
| `R1_R1_R3_R4` | `follow/0/d=-1/h=218.7` | `90` (`71`) | `81 / 75.9` | `14/50` (`132.5`) | `7/50` (`135.3`) | `94` (`16/50` / `9/50`) |
| `PLANT_FWD_70` | `follow/1/d=+1/h=123.4` | `359/500` (`359`) | — | `50/50` (`261.8`) | `50/50` (`318.5`) | `359/500` (`50/50` / `50/50`) |

## 4. Scope and Open Limits

1. **What `I620` settles:** Extending Astra's `I583` turn-and-read-next-pink-pointer machine directly to Rings 3 and 4 does overturn the single-word `qokee` impossibility on `R1_R3_alt` (`fixed/Q2/h=109.8°`, `d=-1`, meeting Mode 1 by the letter on isolated words), while confirming that Ring 4 (`60` signs, `48` distinct pairs) cannot sustain a 17-output reversible table on any tested config (`0/28,800`), and refuting flexible `1–3` clockwise multi-ring reading (`0/6` in Mode 2; `PLANT_FWD_70` `50/50`).
2. **What remains open:** `I620` tests `7` fixed ring-per-pointer assignments with pure clockwise reads and no silent gaps, word-boundary resets, around-contact widening, or relative rotation between inner disc `34` and outer disc `12` (`Delta = 0` between Rings 1 and 3/4 as drawn in `box.wheel.angle_rings`).
