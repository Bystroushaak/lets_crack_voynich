# Pre-Registration Plan: Line-Initial & Paragraph-Initial Word/Sign as `12|34` Thread Turn Setting vs. Atypical-Target Artifact on `box.wheel.thread` (I631)

**Date:** 2026-12-21  
**Allocated fact code:** `I631`  
**Script to be written after this commit:** `data/results/2026-12-21_thread_line_initial_setting/thread_line_initial_setting.py`  
**Seed:** `20261221`

## 0. Disclosures and Scope
- **`box.wheel` usage:** Directly calls `box.wheel.thread` (`PROTOTYPE_CUTS = {whole, left, right}`, `grouping = "12|34"`, `same = CLEAN`, `RINGS = ALL_RINGS`) and `box.wheel.arcs` (`meet`, `shifted`, `merged`) — exact glyph-span geometry of `I290`/`I296`/`I628`–`I630`.
- **Discovery honesty:** Prompted directly by `I630`'s diagnostic finding that dropping `j = 0` eliminated `DIAMETER_180`'s `S = 0°` and `S = 355°` excess over `WLINE_SHUF`, and by prior theory `odstavec_nastaveni` (line/paragraph initial sign as wheel setting; cf. `A21`, `E3`, `E14`, `I59`, `I159`, `I255`, `I423`, `I459`, `I549`, `I589`). None of the three separation tests below (parity-flip `ODD_TO_EVEN`, direct `w_0 → rest` with same-word interior pairing, or `odd → even` `c_0 → delta*(c_0)` on `box.wheel.thread`) has been computed before this commit.
- **Transcription independence:** `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication).
- **Single focused question:** Does the first word (`w_0`) or first EVA unit (`c_0`) of a Currier B line or paragraph predict a physical `12|34` turn `delta` on `box.wheel.thread` (`BASELINE_1T` or `DIAMETER_180`) for the rest of the line or paragraph (Reading 2), or is `I630`'s `j = 0` excess entirely an atypical-target artifact of line-initial words (Reading 1)?

## 1. Profiles, Positional Profile Shares, and Built-In Sanity Checks
Both sharp `box.wheel.thread` (`12|34`, `PROTOTYPE_CUTS`, `CLEAN`) profiles from `I629`/`I630` are evaluated:
- `BASELINE_1T` (single-thread `12|34`)
- `DIAMETER_180` (`phi = 180°` straight diameter)

**Part A (Positional profile shares):** Report exact token shares (`0°` impossible, `1–359°` `delta`-informative with mean arc width `mean_w`, `360°` joker) broken down by line position (`para_first` `p_l=0, j=0`; `line_first` `p_l>0, j=0`; `interior` `1 <= j <= len-2`; `line_last` `j = len-1`) in `ZL_B` and `IT_B`.

**Built-in startup sanity checks:**
1. Exact `I290` & rasterizer check (`qokeeody` and `qokeody` active at `delta = -30°`; fast rasterizer 100% exact against `thread.holds_at`).
2. Exact parity-flip algebra check on `100` lines: verify that under `WLINE_SHUF`, `EVEN_TO_ODD` and `ODD_TO_EVEN` have symmetric null expectations (matching within sampling noise on shuffled lines).

## 2. Three Direct Tests Separating Reading (1) vs. Reading (2)

### Test 1 — Parity-Flip Test at Stationary `S = 0°` (Separating Reading 1 vs. Reading 2)
On `ZL_B` and `IT_B` lines (`len >= 2`), evaluate tie-averaged `line_carry_diff(S = 0°)` against **`100× WLINE_SHUF`** (within-line word permutation) under three splits:
1. **`EVEN_TO_ODD`:** `split A = {j % 2 == 0}` (always contains `j = 0`) `→` `split B_diff = {j % 2 == 1, type not in A}`.
2. **`ODD_TO_EVEN` (flipped parity):** `split A = {j % 2 == 1}` `→` `split B_diff = {j % 2 == 0, type not in A}` (`j = 0` always sits in the *evaluation* split `B_diff`).
   - **Signature of Reading 1 (atypical target):** `EVEN_TO_ODD` sits *above* `WLINE_SHUF` while **`ODD_TO_EVEN` drops *below* `WLINE_SHUF`** (because atypical `j = 0` sits in `B_diff` and drags the real score down).
   - **Signature of Reading 2 (`j = 0` sets line turn):** `EVEN_TO_ODD` sits above `WLINE_SHUF` and `ODD_TO_EVEN` does NOT drop below `WLINE_SHUF` (and Test 2 passes).
3. **`INTERIOR_E2O` and `INTERIOR_O2E`:** Both parities on strictly interior words `ln[1:-1]` (excluding both `j = 0` and line-final `j = len - 1`, checking whether any residual asymmetry comes from line-final words).

### Test 2 — Direct One-Word Turn Carry (`w_0 → rest`) & Matched Same-Word Interior Control
- **Line level (`line_w0_to_rest`):** For every line with a `delta`-informative first word `w_0`, compute the mean hit rate across `d ∈ M(w_0)` on all `delta`-informative words `w_j` (`j >= 1`, `w_j != w_0`) of the same line: `score = mean_{d in M(w_0)} hit(w_j, d)`.
  - Compare against **`100× LINE_W0_SHUF_PAGE`** (permute `w_0` among lines of the same page, excluding the permuted `w_0'` from `rest(l)` — symmetric conditioning) and **`100× ARC_SHIFT`**.
  - **Matched same-word interior control (`w0_minus_interior`):** Restrict to word types `w` that appear at least once at `j = 0` AND at least once at an interior position `1 <= j <= len - 2` (with informative remaining words in the line). For each shared word type `w`, compute `diff(w) = mean_hit(w at j=0 → rest) - mean_hit(w at interior → other words of line)` and report the occurrence-weighted mean `delta_w0_vs_int` (weighted by `min(n_j0(w), n_int(w))`), tested against `100×` within-type position label permutations (`100× TYPE_POS_PERM`).
- **Paragraph level (`para_w0_to_rest` — testing `odstavec_nastaveni` for whole first word):** For every paragraph (`len >= 2` lines) whose first word `w_0 = p[0][0]` is `delta`-informative, evaluate `w_0 → rest_of_paragraph` strictly on lines `l >= 1` (excluding line `0` to avoid `I255` first-line vocabulary effects, and excluding word type `w_0`) against **`100× PARA_W0_SHUF`** (symmetric cross-paragraph permutation of `w_0`) and **`100× ARC_SHIFT`**.

### Test 3 — First EVA Unit (`c_0`) as `12|34` Turn Key (`odd → even` Folios, Testing `odstavec_nastaveni` & 10 Nov Hypothesis)
Extract the first EVA unit `c_0 = UNIT_RE.findall(w_0)[0]` (matching `c[ktpf]h|ch|sh|.`).
- **Line level (`line_c0_key`):** On `odd` folios, for each `c_0` occurring at least `10` times, fit `delta*(c_0) = argmax_d sum_{lines starting with c_0} sum_{w in rest(l)} M(w)[d]` (tie-averaged; excluding `w_0`). Evaluate hit rate on `even` folios across all lines whose `c_0` was trained on `odd` folios (`rest(l) = ln[1:]`).
- **Paragraph level (`para_c0_key`):** On `odd` folios, for each paragraph-initial `c_0` occurring at least `5` times, fit `delta*(c_0)` on lines `l >= 1` of paragraphs starting with `c_0` (excluding line `0` for `I255`). Evaluate on `even` folios on lines `l >= 1`.
- Compare both against **`100× SIGN_SHUF`** (permuting `c_0` among lines of the same page for lines; among paragraphs of the same folio-parity split for paragraphs, with identical `odd → even` refitting of `delta*(c_0)`), **`100× ARC_SHIFT`**, and report **`SINGLE_DELTA_GAIN`** (`even_hit(delta*(c_0)) - even_hit(delta_global*)`).

## 3. Calibrated Synthetic Controls (Exact `ZL_B` Skeleton)
1. **`PLANT_ATYPICAL_J0` (mechanistic Reading 1 control):** No wheel turn is shared along lines; every `j = 0` token is sampled independently from real `ZL_B` `j = 0` frequencies and every `j >= 1` token from real `ZL_B` `j >= 1` frequencies. **Expected signature:** reproduces `EVEN_TO_ODD > WLINE_SHUF` and `ODD_TO_EVEN < WLINE_SHUF` while Test 2 sits near null (`~50/100`).
2. **`PLANT_J0_SETTING` (positive Reading 2 control for Test 1 & Test 2):** Each line gets an independent uniform random `delta_l ∈ {0..359}`; `w_0` (`j = 0`) is `100%` drawn active at `delta_l` (`50% BASELINE_1T + 50% DIAMETER_180`) and `85%` of `j >= 1` words are drawn active at `delta_l` (`15%` OOV). **Control gate:** MUST clear **`>= 98/100`** on `line_w0_to_rest` against both `LINE_W0_SHUF_PAGE` and `ARC_SHIFT` for BOTH profiles, AND MUST NOT drop below `WLINE_SHUF` on `ODD_TO_EVEN`.
3. **`PLANT_C0_SETTING` (positive control for Test 3 — both line and paragraph levels):** Each frequent `c_0` is assigned a fixed random `delta_true(c_0) ∈ {0..359}`; `85%` of words in `rest(line)` (for line plant) or `l >= 1` of paragraph (for paragraph plant) are drawn active at `delta_true(c_0)` (`15%` OOV). **Control gate:** MUST clear **`>= 98/100`** against BOTH `SIGN_SHUF` and `ARC_SHIFT` (with positive `SINGLE_DELTA_GAIN`) for BOTH profiles at BOTH line and paragraph levels.

## 4. Pre-Registered Decision Criteria (`H_initial_word_setting` & `H_initial_sign_setting`)
- **`H_initial_word_setting` (Reading 2 via whole first word `w_0`):** Passes iff `PLANT_J0_SETTING` passes its full control gate AND on real Currier B either `BASELINE_1T` or `DIAMETER_180` clears **`>= 98/100`** against BOTH nulls (`LINE_W0_SHUF_PAGE` & `ARC_SHIFT` for lines, OR `PARA_W0_SHUF` & `ARC_SHIFT` for paragraphs) in BOTH `ZL_B` and `IT_B` (with `w0_minus_interior > 0` at `>= 98/100` for line level).
- **`H_initial_sign_setting` (Reading 2 via first EVA unit `c_0`):** Passes iff `PLANT_C0_SETTING` passes its full control gate AND on real Currier B either `BASELINE_1T` or `DIAMETER_180` clears **`>= 98/100`** against BOTH `SIGN_SHUF` and `ARC_SHIFT` (with `SINGLE_DELTA_GAIN > 0`) on `even` folios in BOTH `ZL_B` and `IT_B` (either line level or paragraph level).

## 5. Planned Output Files
- `plan.md` (this file, committed before code)
- `thread_line_initial_setting.py`
- `positional_profiles.tsv`
- `parity_flip_results.tsv`
- `initial_word_and_sign_results.tsv`
- `README.md`
