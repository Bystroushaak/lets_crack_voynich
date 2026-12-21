# Pre-registration Plan: Left vs. Right Predictability of the `sh` Hook (Continuing `I604` / `I605`) and Adjacent `sh → sh` Coupling (I615)

- **Date:** 2026-12-21
- **Fact code:** `I615`
- **Family:** `neon`
- **Continues:** Astra II's final masked-hook experiment ([I604](../2026-12-19_pointer_marked/README.md), `f76v.13–14`: `sheedy qol sheedy` vs. `qokeedy qol cheedy`, where backward wheel-hand prediction scored `632/1382` vs. `891` always `ch`) and [I605](../2026-12-19_sh_forward_qo/README.md) (`sh → qo-` forward trace).

## 1. Wheel Disclosure
This is a **text-level directional measurement** continuing `I604` and `I605`; it does **not** call `box.wheel` or test `f57v` geometry.

## 2. Research Questions
1. **Part A (Masked `sh` vs. `ch` directionality):** On held-out (`odd → even`) folios, how much information about a masked interior initial bench hook (`sh` vs. `ch`) comes from strictly equal-complexity **left** (`w_{i-1}`), **right** (`w_{i+1}`), and **word-body** (`w_i[2:]`) contexts — both including and removing symmetric `sh·sh` adjacency?
2. **Part B (Adjacent `sh → sh` coupling):** Controlling for `(page, w_i_end4)` strictly inside lines (`pos >= 1`, `w_i != w_{i+lag}`), does initial `sh` vs. `ch` raise next-word `sh/(sh+ch)` at `lag+1`, and does that excess vanish at `lag+2` in Currier B (contrasted with Currier A)?

## 3. Exact Design, Corpora, and Controls
- **Seed:** `20261221`.
- **Corpora:** `ZL_B`, `IT_B`, `ZL∩IT_B` (agreed lines), `ZL_A`, `IT_A` (noting `ZL` and `IT` are two transcriptions of the same manuscript sites — transcription independence, not independent replication).

### Part A — `masked_sh_prediction.tsv`
- **Sites:** Interior initial `sh` or `ch` words (`1 <= i <= len(line) - 2`, `len(w_i) >= 3`, `w_{i-1} != w_i`, `w_{i+1} != w_i`).
- **Held-out split:** Odd-indexed folios train, even-indexed folios test (fixed folio order).
- **Smoothing & metrics:** Laplace smoothing `alpha = 5.0` toward training `P(sh)`; report held-out accuracy (`%`), baseline `always_ch` (`%`), baseline entropy `H0` (bits), held-out `H_ce` (bits), gain `ΔH_ce = H0 - H_ce` (bits), and residual entropy share `H_ce / H0`.
- **Strictly symmetric model pairs:**
  - `L_start` vs. `R_start` (`6` cells each: `{qo, o, BARE, sh, ch, oth}`)
  - `L_start_merged` vs. `R_start_merged` (`5` cells each, merging `sh/ch -> bench` to remove symmetric `sh·sh` and isolate pure directional asymmetry)
  - `L_end` vs. `R_end` (`5` cells each: `{-y, -l, -r, -n, oth}`)
  - `L_start_end` vs. `R_start_end` (`30` cells each)
  - `BODY_rem` (exact remainder `w_i[2:]`)
- **Uncertainty:** `500×` paired folio-block bootstrap over test folios for `Δ(R_start_merged - L_start_merged)` and `Δ(R_start - L_start)`.
- **Synthetic polarity controls (`5×` replicates each on the real `ZL_B` folio/line skeleton):**
  1. `PLANT_BACKWARD`: `sh` at `w_i` is driven by `w_{i-1}`'s non-bench start class (`+25 pp` after `qo-`), while `w_{i+1}` is independent of `sh` -> verifies `L_start_merged > R_start_merged` (`5/5`).
  2. `PLANT_FORWARD`: `sh` at `w_i` is an independent 1-bit choice (`P = 0.37`) that raises `w_{i+1}` `qo-` by `+20 pp` and `sh` by `+15 pp`, independent of `w_{i-1}` -> verifies `R_start_merged > L_start_merged` (`5/5`) and `H_ce / H0 ≈ 95–97%`.

### Part B — `sh_to_sh_coupling.tsv` and `sh_examples.tsv`
- Exact Mantel-Haenszel difference `P(w_{i+lag} = sh | w_{i+lag} ∈ {sh, ch})` after `w_i = sh` vs. `w_i = ch` (`pos >= 1`, `w_i != w_{i+lag}`), stratified by `(page, w_i_end4)`, at **`lag+1`** and **`lag+2`** with `500×` within-stratum permutations (two-sided `p = (1 + count(|perm| >= |obs|)) / 501`).
- Evaluated on `ZL_B`, `IT_B`, `ZL∩IT_B`, `ZL_A`, `IT_A`, by hand (`Hand 2`, `Hand 3` in Currier B; `Hand 1` in Currier A), and broken down by `w_i_end4` (`-y, -l, -r, -n`) in Currier B.
- Concrete agreed `ZL∩IT_B` examples (`sh_examples.tsv`) including Astra II's `f76v.13–14` pair and interior `sh → sh` examples after `-l`, `-r`, `-n`.

## 4. Pre-registered Pass Criteria
1. **Forward asymmetry (Part A):** `R_start_merged` held-out `ΔH_ce` exceeds strictly symmetric `L_start_merged` across all four full corpora (`ZL_B`, `IT_B`, `ZL_A`, `IT_A`), with `>= 475/500` (`>= 95%`) positive folio-bootstrap draws in both `ZL_B` and `IT_B`, while `PLANT_BACKWARD` (`5/5` `L > R`) and `PLANT_FORWARD` (`5/5` `R > L`) confirm opposite polarity.
2. **Adjacent `sh → sh` in Currier B (Part B):** Page-and-ending-stratified `lag+1` `sh → sh` reaches `MH >= +8.0 pp` and `p <= 0.01` in both `ZL_B` and `IT_B`, while `lag+2` remains non-significant (`p > 0.05`) in both `ZL_B` and `IT_B`.
