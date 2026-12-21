# Left vs. Right Predictability of the `sh` Hook (Continuing `I604` / `I605`) and Adjacent `sh → sh` Coupling (I615)

```toml
datum = "2026-12-21"
jmeno = "sh_hook_direction"
rodina = "neon"
co = "Text-level directional measurement continuing Astra II's masked-hook test (I604, f76v.13-14) and I605 (does not call box.wheel): (A) compare held-out (odd->even folios) prediction of masked interior initial sh vs. ch hooks from strictly equal-complexity left (w_{i-1}), right (w_{i+1}), and body (w_i[2:]) contexts across ZL_B, IT_B, ZLandIT_B, ZL_A, and IT_A with 500x folio-block bootstrap and 5x backward/forward synthetic polarity controls; and (B) test page-and-ending-stratified sh->sh adjacency at lag+1 vs. lag+2 across corpora, hands, and predecessor endings."
otazka = "On interior initial sh/ch bench words, does out-of-sample predictability of the sh hook come from the left neighbor (as in I604's backward wheel-hand mark) or from the right neighbor (forward influence), how much of the hook's entropy stays free, and does initial sh raise next-word sh/(sh+ch) at lag+1?"
mira = "Part A: held-out odd->even accuracy (%), cross-entropy gain H0 - H_ce (bits), residual entropy share H_ce/H0 (%), and 500x paired folio-block bootstrap of R - L across strictly equal-complexity model pairs (L_start vs R_start 6 cells; L_start_merged vs R_start_merged 5 cells removing symmetric sh*sh; L_end vs R_end 5 cells; L_start_end vs R_start_end 30 cells; plus BODY_rem). Part B: exact Mantel-Haenszel difference P(w_{i+lag}=sh | sh/ch) after sh vs ch stratified by (page, w_i_end4) with 500x within-stratum permutations at lag+1 and lag+2."
nula = "Always-ch majority baseline and training-set H0 (Part A), calibrated against 5x PLANT_BACKWARD and 5x PLANT_FORWARD synthetic corpora on the real ZL_B folio/line skeleton; 500x within-(page, w_i_end4) permutations and lag+2 locality control (Part B)."
kontrola = "Pre-registered plan.md committed before code (2a1a0e6f); executed with zero deviations (seed 20261221, alpha=5.0, 500x folio bootstrap, 500x within-stratum permutations, 5x backward/forward synthetic controls). Text-level measurement only; does not call box.wheel or test f57v geometry. ZL and IT are two transcriptions of the same manuscript sites (transcription independence, not independent replication). Limits: (1) Part A tests only 1-step neighbor start/end classes and exact word body, not arbitrary multi-word or device-internal state; (2) Part B pre-registered whole-B lag+1 threshold (p<=0.01 in both ZL_B and IT_B) is narrowly missed in ZL_B (p=0.0120, IT_B p=0.0100), and hand stratification shows sh->sh is absent in Hand 2 (+0.20..+2.15 pp, p=0.78-1.00) and agreed ZLandIT_B (-3.79 pp, p=0.74) while concentrating in Hand 3 (+19.1/+22.7 pp, p=0.004/0.002) and Currier A / Hand 1 (+18.9-21.1 pp, p=0.002-0.004, where lag+2 also stays elevated at +10.2-12.9 pp); (3) forward statistical asymmetry (R >> L) alone still does not distinguish a state switch set at w_i from a lookahead mark for w_{i+1}."
skript = "data/results/2026-12-21_sh_hook_direction/sh_hook_direction.py"
verdikt = "partial"
vysledek = "Part A passes pre-registered Criterion 1 (forward asymmetry): on held-out odd->even folios, strictly symmetric 5-cell right-neighbor start class (R_start_merged, removing symmetric sh*sh) beats left-neighbor start class (L_start_merged) across all five corpora — ZL_B +0.0246 vs +0.0025 b (500/500 folio bootstrap), IT_B +0.0255 vs -0.0055 b (500/500), ZLandIT_B +0.0309 vs -0.0117 b (500/500), ZL_A +0.0151 vs +0.0011 b (482/500), IT_A +0.0131 vs +0.0028 b (461/500) — with opposite-polarity synthetic controls passing 5/5 each (PLANT_BACKWARD L=+0.0332 vs R=-0.0018 b; PLANT_FORWARD R=+0.0406 vs L=-0.0006 b) and 95.9-98.5% of sh/ch entropy remaining unpredicted by neighbors or body (explaining why I604's backward predictor failed). Part B narrowly misses pre-registered Criterion 2 on whole Currier B (lag+1 MH +11.85 pp p=0.0120 ZL_B, +12.04 pp p=0.0100 IT_B; lag+2 p=0.95/0.47): hand splits show sh->sh is absent in Hand 2 (+2.15/+0.20 pp, p=0.78/1.00) and ZLandIT_B (-3.79 pp, p=0.74), concentrating instead in Hand 3 (+19.14/+22.66 pp, p=0.004/0.002; lag+2 +6.87/+7.70 pp, p=0.16/0.08) and Currier A / Hand 1 (+21.06/+18.86 pp, p=0.002/0.004, where lag+2 also persists at +12.87/+10.21 pp)."
fakta = ["I615"]
skripty = ["data/results/2026-12-21_sh_hook_direction/sh_hook_direction.py"]
soubory = ["plan.md", "masked_sh_prediction.tsv", "sh_to_sh_coupling.tsv", "sh_examples.tsv"]
data_v_gitu = true
vyplneno = "21 Dec 2026"
```

Pre-registered in [plan.md](plan.md) (`2a1a0e6f`) before writing [sh_hook_direction.py](sh_hook_direction.py) and executed with zero parameter deviations. **Text-level directional measurement only; does not call `box.wheel` or test `f57v` geometry.** Directly continues Astra II's final masked-hook test ([I604](../2026-12-19_pointer_marked/README.md), `f76v.13–14`: `sheedy qol sheedy` vs. `qokeedy qol cheedy`) and [I605](../2026-12-19_sh_forward_qo/README.md).

**Pre-registration outcome:** **Criterion 1 (Part A, forward asymmetry of the `sh` hook) is met; Criterion 2 (Part B, whole Currier B `sh → sh` `p <= 0.01` in both ZL and IT) is narrowly missed (`ZL_B` `p = 0.0120`), with hand stratification revealing that `sh → sh` is absent in Hand 2 and concentrates in Hand 3 and Currier A.**

## 1. Part A — Left vs. Right Held-Out Predictability of the `sh` Hook (`masked_sh_prediction.tsv`)

On interior initial `[sh/ch]` bench words (`pos >= 1`, not line-final, `len >= 3`, `w_{i-1} != w_i != w_{i+1}`, odd folios train → even folios test, Laplace `alpha = 5.0`), strictly equal-complexity right-context models consistently beat left-context models across all five corpora (`ZL` and `IT` are two transcriptions of the same sites):

| Dataset (`n_test`) | `always_ch` / `H0` | `L_start` (6) `ΔH_ce` | `R_start` (6) `ΔH_ce` (`boot`) | `L_start_merged` (5) `ΔH_ce` | `R_start_merged` (5) `ΔH_ce` (`boot`) | `BODY_rem` `ΔH_ce` | Min residual `H_ce / H0` |
| --- | --- | ---: | --- | ---: | --- | ---: | ---: |
| `ZL_B` (`2,435`) | `63.04%` / `0.9508 b` | `+0.0081 b` | **`+0.0301 b`** (`500/500`) | `+0.0025 b` | **`+0.0246 b`** (`500/500`) | `+0.0144 b` | `96.84%` |
| `IT_B` (`2,514`) | `62.17%` / `0.9568 b` | `+0.0003 b` | **`+0.0318 b`** (`500/500`) | `-0.0055 b` | **`+0.0255 b`** (`500/500`) | `+0.0088 b` | `96.64%` |
| `ZL∩IT_B` (`1,009`) | `62.14%` / `0.9587 b` | `-0.0057 b` | **`+0.0395 b`** (`500/500`) | `-0.0117 b` | **`+0.0309 b`** (`500/500`) | `+0.0003 b` | `95.88%` |
| `ZL_A` (`1,210`) | `71.90%` / `0.8660 b` | `+0.0120 b` | **`+0.0294 b`** (`489/500`) | `+0.0011 b` | **`+0.0151 b`** (`482/500`) | `+0.0127 b` | `96.60%` |
| `IT_A` (`1,195`) | `71.38%` / `0.8735 b` | `+0.0132 b` | **`+0.0278 b`** (`490/500`) | `+0.0028 b` | **`+0.0131 b`** (`461/500`) | `+0.0150 b` | `96.81%` |
| `PLANT_BACKWARD` (`5×`) | — | — | — | **`+0.0332 b`** | `-0.0018 b` (`0/5` `R>L`) | — | — |
| `PLANT_FORWARD` (`5×`) | — | — | — | `-0.0006 b` | **`+0.0406 b`** (`5/5` `R>L`) | — | `95.77%` |

- **Why `I604` failed to predict the hook from the left:** Once symmetric `sh·sh` adjacency is merged into `bench` (`L_start_merged` vs `R_start_merged`, `5` cells each), left-neighbor start class yields essentially zero held-out gain (`-0.0117..+0.0028 b`), whereas right-neighbor start class yields `+0.0246–0.0309 b` in Currier B (`500/500` folio bootstrap, accuracy `+1.35` to `+2.77 pp` above `always_ch`) and `+0.0131–0.0151 b` in Currier A (`461–482/500`). The `30`-cell `L_start_end` vs `R_start_end` comparison matches identically (`-0.0192..+0.0078 b` left vs `+0.0220..+0.0321 b` right; full table in `masked_sh_prediction.tsv`).
- **Free entropy of the `sh` hook:** Even with the best neighbor or word-body predictor, **`95.9–98.5%`** of the hook's entropy (`~0.92 b` of `0.95 b` in B; `~0.84 b` of `0.87 b` in A) remains unpredicted. This matches the `PLANT_FORWARD` profile (`95.77%` residual entropy): the `sh` hook behaves as a largely free choice at `w_i` whose measurable cross-space trace points **forward** onto `w_{i+1}`, not as a deterministic record of the preceding word (note that forward statistical asymmetry alone still does not distinguish a state switch set at `w_i` from a lookahead mark for `w_{i+1}`).

## 2. Part B — Page-and-Ending-Stratified `sh → sh` Coupling (`sh_to_sh_coupling.tsv`, `sh_examples.tsv`)

Mantel-Haenszel difference `P(w_{i+lag} = sh | w_{i+lag} ∈ {sh, ch})` after interior `sh` vs `ch` (`pos >= 1`, `w_i != w_{i+lag}`), stratified by `(page, w_i_end4)` (`500×` within-stratum permutations):

| Slice | `lag+1` `sh` / `ch` rate | `lag+1` MH (`p`) | `lag+2` `sh` / `ch` rate | `lag+2` MH (`p`) |
| --- | --- | --- | --- | --- |
| `ZL_B` (all) | `106/239` (`44.4%`) vs `101/349` (`28.9%`) | `+11.85 pp` (`p=0.0120`) | `140/386` (`36.3%`) vs `155/504` (`30.8%`) | `+0.36 pp` (`p=0.9521`) |
| `IT_B` (all) | `105/242` (`43.4%`) vs `95/339` (`28.0%`) | `+12.04 pp` (`p=0.0100`) | `150/410` (`36.6%`) vs `158/526` (`30.0%`) | `+2.56 pp` (`p=0.4671`) |
| `ZL∩IT_B` | `35/76` (`46.1%`) vs `43/101` (`42.6%`) | `-3.79 pp` (`p=0.7365`) | `54/149` (`36.2%`) vs `66/178` (`37.1%`) | `-4.47 pp` (`p=0.4870`) |
| `ZL_B` Hand 2 | `44/102` (`43.1%`) vs `50/130` (`38.5%`) | `+2.15 pp` (`p=0.7844`) | `73/179` (`40.8%`) vs `76/188` (`40.4%`) | `-3.04 pp` (`p=0.6208`) |
| `IT_B` Hand 2 | `42/104` (`40.4%`) vs `49/126` (`38.9%`) | `+0.20 pp` (`p=1.0000`) | `76/187` (`40.6%`) vs `80/200` (`40.0%`) | `-1.26 pp` (`p=0.8383`) |
| `ZL_B` Hand 3 | `54/118` (`45.8%`) vs `41/179` (`22.9%`) | **`+19.14 pp`** (`p=0.0040`) | `62/181` (`34.3%`) vs `64/275` (`23.3%`) | `+6.87 pp` (`p=0.1577`) |
| `IT_B` Hand 3 | `55/117` (`47.0%`) vs `36/175` (`20.6%`) | **`+22.66 pp`** (`p=0.0020`) | `65/194` (`33.5%`) vs `63/285` (`22.1%`) | `+7.70 pp` (`p=0.0798`) |
| `ZL_A` (all / Hand 1) | `61/129` (`47.3%`) vs `53/202` (`26.2%`) | **`+21.06 pp`** (`p=0.0020`) | `61/142` (`43.0%`) vs `48/173` (`27.8%`) | **`+12.87 pp`** (`p=0.0259`) |
| `IT_A` (all / Hand 1) | `61/132` (`46.2%`) vs `56/205` (`27.3%`) | **`+18.86 pp`** (`p=0.0040`) | `61/146` (`41.8%`) vs `50/172` (`29.1%`) | `+10.21 pp` (`p=0.0958`) |

- **Hand 2 vs. Hand 3 split (and `f76v.13–14`):** Whole-B `sh → sh` misses pre-registered Criterion 2 in `ZL_B` (`p = 0.0120 > 0.01`) because **Hand 2 shows zero `sh → sh` coupling** (`+2.15 / +0.20 pp`, `p = 0.78 / 1.00`) — explaining why `ZL∩IT_B` (heavily Hand 2) is null (`-3.79 pp`, `p = 0.74`) and why Astra II's `f76v.13–14` pair (`Hand 2`, `saiin sheedy qol sheedy` vs `qokeedy qol cheedy`) sits in a hand without `lag+2` `sh` persistence (`-3.04 / -1.26 pp`). By contrast, **Hand 3** (`f103r–f116v`, recipes/stars) shows strong `lag+1` `sh → sh` (`+19.14 / +22.66 pp`, `p = 0.004 / 0.002`; `lag+2` non-significant `+6.87 / +7.70 pp`), and **Currier A / Hand 1** shows both `lag+1` (`+18.9–21.1 pp`, `p = 0.002–0.004`) and persistent `lag+2` (`+10.2–12.9 pp`), indicating multi-word regional `sh` clustering in Currier A.
- **Predecessor-ending breakdown in Currier B (`lag+1`):** Weak after `-y` (`+3.76 / +3.90 pp`, `p = 0.55 / 0.46`), largest after `-r` (`+38.42 / +42.87 pp`, `p = 0.018 / 0.026`, `n = 19–21` `sh` vs `30–33` `ch`) and `-l` (`+16.04 / +27.65 pp`, `p = 0.24 / 0.042`; concrete agreed examples in `sh_examples.tsv`, e.g. `f103r.35` `kain sheol shedain qokeedy`, `f104v.27` `pchoror shor sheol sheol`, `f83r.4` `daiin shetar shedy qekaiin`).
