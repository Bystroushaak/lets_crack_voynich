# Plan — Cross-Space Ending Trace & `ol/or` vs `al/ar` → `e >= 2` (`2026-12-20_end_forward_e`, I607)

Pre-registered before writing code.

## 1. Questions

1. **Resolution of the open `I606` secondary observation:** Does the model-free conditional mutual information `I(END_i; END_QUAD[i-1] | HEAD_i)` in Currier B survive a **within-line column-position-preserving null** (shuffling words strictly within `(page, column index i)` across lines of the same page) **and** exclusion of adjacent exact repeats (`w[i] == w[i-1]`), exclusion of adjacent same-`HEAD` repeats (`HEAD[i] == HEAD[i-1]`, removing e.g. `qokeedy qokeedy`), and restriction strictly to later interior gaps (`i >= 2`, comparing directly against `I603`, where excess lived only on the first gap)?
2. **Specific directional trace (`ol/or` vs `al/ar` → `e >= 2`):** On Currier B words `w[i]` containing at least one `e` (`e_run >= 1`), does a preceding word ending in `-ol/-or` vs `-al/-ar` leave a directional one-word device-state trace across the space raising `P(e_run(w[i]) >= 2)` — even after stratifying by `(page, line position, HEAD[i])`, excluding exact repeats, restricting to `e_run(w[i-1]) == 0` (eliminating `ee -> ee` persistence), testing `ol vs al` and `or vs ar` separately, and checking `ZL`, `IT`, and firm agreed boundaries (`ZL ∩ IT`)?
3. **Physical `f57v` ring inventory check (`box.wheel`):** Report the exact counts and ring slots of `o`, `e`, `l`, `r`, `al`, `ar` in `box.wheel.Wheel()` to ground any future wheel hypothesis in actual ring data.

## 2. Controls & Pass Criteria

- **Part 1 (`I(END_i; END_QUAD[i-1] | HEAD_i)`):** `200×` exact-column-position shuffles within each page across both `ZL` and `IT` (Currier B and A). Passes only if `real > col_shuf` in `>= 190/200` (`p <= 0.05`) on **both** `NO same-HEAD repeat` and `ONLY interior (i >= 2)` in **both** `ZL` and `IT`.
- **Part 2 (`ol/or` vs `al/ar` → `e >= 2`):** Mantel-Haenszel risk difference stratified by `(page, line_pos_bucket, HEAD[i])` with `500×` exact within-stratum permutations across `ZL`, `IT`, and `ZL ∩ IT`. Mandatory checks:
  - `e_run(w[i-1]) == 0` slice (eliminates `ee -> ee` carryover),
  - `ol vs al` and `or vs ar` separately,
  - `i == 1` vs `i >= 2` separately,
  - hand-by-hand breakdown (`H2`, `H3`, `H5`),
  - negative direction controls: backward (`w[i-1]` given `w[i]` ending in `ol/or` vs `al/ar`), `lag+2` (`w[i-2]` → `w[i]`), and cross-line.
- **Part 3 (Reversible planted Latin control):** 100% round-trip verified two-step Latin cipher (`assert read(write(x)) == x`) with `o/a → ee` switch ON vs OFF to confirm detector specificity (positive forward `z`, near-zero backward and `lag+2` when ON; near-zero forward when OFF).
- **Honest scope limit:** Even if both parts pass, this documents a directional device-state trace across the space; it does not decide between a one-word carried state switch and a mark written looking ahead, and does not yet establish a full `f57v` wheel reader.
