# Pre-Registration Plan: Multi-Ring Extension of Astra's Reversible 17-Input Turn-and-Read-Next-Pink-Pointer Machine (`I583`) to Rings 1, 3, and 4 on Physical `f57v` (I620)

**Date:** 2026-12-21  
**Allocated fact code:** `I620`  
**Script to be written after this commit:** `data/results/2026-12-21_pointer_turn_multiring/pointer_turn_multiring.py`  
**Seed:** `20261221`

## 0. Disclosures and Scope
- **`box.wheel` usage:** Directly calls `box.wheel.angle_rings.load()` (exact scanned `0.1°` glyph centers on Rings 1–4, `A = 3,600`, exact Ring-2 68-sign letter middles `M = RINGS[2].middles.reshape(4, 17)`, and exact pink `v` pointer angles `PINK = (3297, 651, 1550, 2355)`).
- **Discovery honesty:** 100% blind pre-registration. Only static ring sign and unique n-gram counts (`R1: 157 signs / 80 pairs`, `R3: 101 / 60`, `R4: 60 / 48`) were inspected before this commit; zero reversible-setting scans and zero manuscript runs were executed prior to this commit.
- **Transcription independence:** `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication).
- **Single focused question (closing `I583`'s explicit `"extra rings"` open door):** In `I583` (`pointer_turn`), Astra rotated Ring 2 to each of 17 input letters against a fixed reference `h` (`3,600` marks × `8` fixed/follow quarter schedules = `28,800` settings), copied `2` contiguous clockwise signs from **Ring 1 only** under the active pink pointer `P`, and advanced `P` by `±1 mod 4`. On Ring 1 alone, only `5/28,800` settings distinguished all `17` inputs at all `4` pointers, and `0/5` admitted `qokee`; flexible `1–3` clockwise copies reached `416` (`872` around contact) of `2,114` even runs, tied or beaten by `5/39` perturbed crosses. `I583` explicitly left `"extra rings"` open; `I614` only tested stateless single-turn copying at `Delta = 0` on a uniform `5.29°` grid. `I620` tests whether extending Astra's exact stateful `I583` turn-and-read-next-pink-pointer machine to Ring 3, Ring 4, and cross-ring `R1/R3/R4` assignments overcomes `I583`'s `qokee` obstruction and reads Currier B prose above length-matched dealt rings and perturbed crosses.

## 1. Seven Ring-per-Pointer Configurations and Built-In `I583` Sanity Check
Assign each of the four pink pointers `(P0, P1, P2, P3)` a ring from `{1, 3, 4}`:
1. `R1x4` = `(1, 1, 1, 1)` — **built-in sanity check:** MUST reproduce Astra's exact `I583` count of `5` reversible 2-sign settings across `28,800` mark×schedule combos (`77.2°–77.5°` and `14.3°`), `0/5` admitting `qokee`.
2. `R3x4` = `(3, 3, 3, 3)`
3. `R4x4` = `(4, 4, 4, 4)`
4. `R1_R3_alt` = `(1, 3, 1, 3)`
5. `R1_R4_alt` = `(1, 4, 1, 4)`
6. `R1_R3_R4_R3` = `(1, 3, 4, 3)`
7. `R1_R1_R3_R4` = `(1, 1, 3, 4)`

## 2. Corpora, Fold Split, and Two `I583` Modes
- **Corpora:** `ZL_B` and `IT_B` (Currier B prose lines from `box.sources.pages`, excluding `f57v` and `f66r` and uncertain words, split strictly by numeric folio parity `odd` vs `even` keeping recto and verso together). Primary spelling mode: `Xch` bench expansion (`c([ktpf])h -> \1ch`, matching `I583`); `literal` bench spelling also reported on the selected settings. Tokenized by `SPLIT = re.compile("ch|sh|.")` matching `I583`.
- **Mode 1 — Exact Reversible Fixed-Length (`two` primary, `three` reported for completeness):**
  - Scan all `3,600` reference marks `h` × `8` schedules (`family ∈ {fixed, follow} × offset ∈ {0..3}`) = `28,800` settings.
  - At pointer `p` reading ring `r_p`, input `x ∈ {0..16}` contacts `NEAR[r_p][(h + arm_p - M[k, x]) % 3600]` and copies `2` contiguous clockwise signs from `SIGNS[r_p]` (wrapping modulo `N_{r_p}`).
  - A setting is reversible iff all `4` pointers have `17` distinct outputs (`min_p distinct(p) == 17`).
  - For every reversible `two` setting (both pointer advance directions `d ∈ {+1, -1}`): check boundary-free factor admissibility of `qokee`, `qokeedy`, `shedy`, `chedy`, `qokaiin`, and `daiin` (any starting pointer `p_0` and pair-boundary phase `0/1`), and evaluate held-out `even`-folio complete words and runs (selecting the best reversible setting on `odd` folios by `(odd_run, odd_word)`).
- **Mode 2 — Flexible `forward` (`1–3` contiguous clockwise signs per turn, matching `I583` `turn.py`):**
  - Using exact `3,600`-bit parallel DP across all `3,600` marks `h`, for each of the `8` schedules × `2` directions (`d ∈ {+1, -1}`), select the best `(family, offset, d, h)` strictly on `odd` folios by `(odd_run, odd_word)` and score strictly out-of-sample on `even` folios (`even_run`, `even_word`, plus recorded-order vs `20×` within-line word-order shuffle on `even` runs).

## 3. Null Controls (`50x` Each, Full Fair Refitting on `odd` Folios)
1. **`DEALT_MATCHED` (`50x`):** Within each ring `r ∈ {1, 3, 4}`, randomly permute items of identical sign-length (`len(RINGS[r].signs[k])`) while keeping exact scanned `0.1°` glyph middles, Ring-2 `M`, and pink pointers fixed (exact `matched=True` counterpart on `angle_rings`). On every draw, re-run the full `28,800`-setting scan for reversible `two` count/coverage and full `odd`-folio refitting for `forward` `even_run`/`even_word`.
2. **`PERTURBED_CROSS` (`50x`):** Keep real `f57v` rings fixed; draw 4 uniform random arm angles on `[0, 3600)` (sorted clockwise) and run the exact same full `28,800`-setting scan and `odd`-folio refitting on every draw.

## 4. Calibrated Positive Planted Controls
1. **`PLANT_TWO_REV` (100% round-trip reversible 2-sign multi-ring control):** Select the first reversible `two`-sign setting found on real `f57v` (preferring a cross-ring config, falling back to `R1x4` if none exists in cross-ring). Verify `100%` exact round-trip decoding on `8 × 1,000` random 17-letter strings (4 starts × 2 directions). Generate `500` odd + `500` even synthetic lines (`70%` wheel lines of `6–8` turns + `30%` Currier B OOV lines). Must clear `>= 48/50` against BOTH `50x DEALT_MATCHED` and `50x PERTURBED_CROSS` on held-out `even_run`.
2. **`PLANT_FWD_70` (flexible `1–3` clockwise cross-ring `R1_R3_alt` control):** Generate `500` odd + `500` even synthetic lines (`70%` real `f57v` `R1_R3_alt` `forward` runs at a chosen `h` + `30%` Currier B OOV runs). Must clear `>= 48/50` against BOTH `50x DEALT_MATCHED` and `50x PERTURBED_CROSS` on held-out `even_run`.

## 5. Pre-Registered Decision Criteria (`H_multiring_turn`)
- **Reversible `two` criterion:** Passes iff any extra-ring config (`R3x4..R1_R1_R3_R4`) yields `>= 1` reversible 17-output setting admitting `qokee` AND beats `>= 48/50` of BOTH `DEALT_MATCHED` and `PERTURBED_CROSS` on held-out `even_word` in BOTH `ZL_B` and `IT_B`.
- **Flexible `forward` criterion:** Passes iff any extra-ring config beats `>= 48/50` of BOTH `DEALT_MATCHED` and `PERTURBED_CROSS` on held-out `even_run` in BOTH `ZL_B` and `IT_B` (with both planted controls passing `>= 48/50`).

## 6. Planned Output Files
- `plan.md` (this file, committed before code)
- `pointer_turn_multiring.py`
- `reversible_multiring.tsv`
- `forward_multiring.tsv`
- `README.md`
