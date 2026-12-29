# Pre-registration Plan: `I643` — Standalone `o-` Labels as Start-Line Copying from `f57v` Ring 2 (`popisek_jako_radek`, Form b)

**Status:** Pre-registered before any test code is written or run on even folios or `IT`.
**Theory target:** `popisek_jako_radek`, **Form (b)** (RemoteFox, 26 Oct 2026: *"maybe the first letter is not a setting; maybe it is an artifact of how you copy from the wheel; the right thing is to ask what would produce `ok-` every time"*; form (b) in the theory registry: `o` + another sign is an artifact of copying starting at the start line `308°`, place `0` of Ring 2 = `o`, jumping to a nearby place of the row `ol od or ok ot` = `o` + places `1, 2, 3, 6, 10`, whereas `ov`/`ox` are unwritten).
**Nearest prior facts (non-overlapping):**
- `I210` (`⚠`): early pretest 2 of Form (b) compared pooled `{l, d, r, k, t}` share in `o-` labels (`0.765`) vs interior `o-` words (`0.767`) without planted controls, without separating hands cleanly, and mixing `l/d/r` with `k/t`; explicitly flagged in the registry as *"without a plant, apples with pears"*.
- `I637`, `I638` (`⚠`): tested **Form (a)** (first label sign as wheel-turn setting on `box.wheel.thread`) and explicitly stated that Form (b) (`o + X` start-line copying artifact at `308°`) was not tested there.
- `I639`, `I641` (`⚠`/`✖`): showed on `box.wheel.thread` that whole `o-` words are flat at `Δ = 0°` while stripped `ok-` remainders peak in `3–5`-piece compositions, motivating a direct check of why `o-` stands in front of labels and how the second unit behaves relative to physical Ring 2 (`308°`).

**Disclosure of prior odd-folio exploration (strictly `ZL` odd folios only; `EVEN` folios and all `IT` pages are 100% untouched):**
- Before writing this plan, a quick exploratory read on odd folios of `ZL` (`159` standalone `o-` labels: `68` Hand 1, `23` Hand 2, `68` Hand 4; `99` on pages that also have running prose, `60` on label-only pages) was inspected.
- On odd `ZL`, after exact length matching within each hand, `o-` labels showed a consistent shift toward `t` and away from `k` relative to interior `o-` prose across all three hands (`t/(k+t)`: Hand 1 `56.1%` vs `41.1%`, `+15.0 pp`; Hand 2 `64.3%` vs `51.1%`, `+13.2 pp`; Hand 4 `54.7%` vs `18.6%`, `+36.1 pp`), whereas `LSTR_u0` (1st unit of line starts) was very different (`k+t` only `10–14%`).
- Therefore, **confirmatory evaluation of the `t/(k+t)` shift in `o-` labels uses the untouched `EVEN` folios holdout (`EVEN` in both `ZL` and `IT`)**, alongside `SAME_PAGE` (labels vs prose on the **exact same page**, separating label nature from section/illustration `$I` differences) and `FULL` (`ZL` & `IT`).

---

## 1. Research Questions (Three Linked Parts)

1. **Part 1 — Text Distribution of 2nd Unit After Leading `o` (`FORM_B_TEXT`):**
   - Do standalone `o-` labels (`kind="L"`, single-word loci, canonical length `>= 2` units, `u0 == "o"`, excluding `f57v`) have a systematically different 2nd-unit distribution (`u1`) than **exact length + hand matched** interior `o-` prose words (`HAND_LEN_PROSE`, tested separately for `H1`, `H2`, `H4`, and pooled `H12` and `ALL`), AND than **exact same-page + length matched** interior `o-` prose words (`SAME_PAGE_LEN_PROSE`, eliminating section/topic confounding)?
   - **Pre-registered metrics:**
     - `JSD_LBL_PRS`: Jensen–Shannon divergence between `P(u1 | o-label)` and `P(u1 | matched o-prose)` over all canonical units.
     - `DELTA_T_KT`: `t/(k+t)[o-labels] - t/(k+t)[matched o-prose]` (confirmatory check of the odd-folio `+13..+36 pp` `t/(k+t)` shift on blind `EVEN`, `SAME_PAGE`, and `FULL` in `ZL` and `IT`).
     - `DELTA_NEAR5`: `P(u1 in {l, d, r, k, t} | o-labels) - P(u1 in {l, d, r, k, t} | matched o-prose)` (exact length+hand+page-controlled re-check of `I210`).
   - Also reports descriptive JSD distances from `o-labels` to `o-line-starts` (`LSTR_o2nd`) and to `line-start 1st units` (`LSTR_u0`, testing whether `o + X` = `o` + ordinary line start).

2. **Part 2 — Direct Physical `f57v` Ring-2 Proximity to the Start Line `308°` (`FORM_B_RING2_GEO`):**
   - Directly loads physical Ring-2 angles from `box.sources.wheel.glyphs(2)` (`68` places = `4` copies of the `17`-sign row starting at `o` at `309.3°`, place `0`).
   - For each of the `16` non-`o` row places `p in 1..16`, defines its exact physical forward angular distance `fwd_deg(0 -> p)` along Ring 2 from `o` (averaged across the `4` quadrants of `f57v`, in degrees `(ang(q, p) - ang(q, 0)) mod 360`, spanning `~4.5°` at `l` to `~86°` at `@172;`) and its physical rank `step(0 -> p) = p in 1..16`.
   - Restricting to `o-` labels whose 2nd unit `u1` lies on Ring 2 (`{l, d, r, v, x, k, m, f, t, s, y, e}` — recording exact coverage fraction), tests Form (b)'s core geometric prediction: **do `o-` labels favor signs closer along Ring 2 to the start line `o` (`308°`) than expected by chance?**
   - **Pre-registered geometric metrics:**
     - `MEAN_FWD_DEG_LBL`: token-weighted mean physical forward angle `fwd_deg(0 -> u1)` of `o-` labels (lower = closer to `308°` start line).
     - `DELTA_FWD_DEG`: `MEAN_FWD_DEG(o-labels) - MEAN_FWD_DEG(matched o-prose)` (more negative = `o-` labels sit closer to `308°` than length+hand-matched `o-` prose).
     - `MEAN_FWD_DEG_TYPE`: type-weighted mean `fwd_deg(0 -> u1)` over unique `o-` label types (prevents single frequent labels from dominating).
   - **Two independent nulls (`200×` each):**
     - **`RING2_PERM` (`200×`):** Keep `o` fixed at place `0` (`309.3°`) and randomly permute the `16` non-`o` row symbols across physical places `1..16` (preserving the exact physical angular grid of Ring 2). Tests whether the **actual drawn Ring-2 order on `f57v`** places the 2nd units of `o-` labels closer to `o` than random Ring-2 orders!
     - **`PROSE_MATCHED` (`200×`):** `1:1` draw of length + hand matched (or same-page + length matched) interior `o-` prose words. Tests whether `o-` labels are closer to `308°` than matched `o-` prose on the drawn Ring 2!
   - **Important note on `RING2_PERM`:** Only `10` of the `16` non-`o` Ring-2 signs are frequent manuscript letters (`l, d, r, k, m, f, t, s, y, e`; `v, x` are rare and `@169;v, @170;, @171;, @172;` are unwritten). Therefore we test BOTH:
     - **`RING2_PERM_ALL16`:** permuting all `16` places `1..16`, AND
     - **`RING2_PERM_WRITTEN12`:** permuting only the `12` written-alphabet signs `{l, d, r, v, x, k, m, f, t, s, y, e}` among their own `12` physical Ring-2 angles (so unwritten symbols `@169..@172` stay at their exact drawn angles — preventing an artefact where moving unwritten symbols away from `308°` inflates or deflates the null!).

3. **Part 3 — General Label `u0 -> u1` vs. `A23` Margin-Sign `sign -> u0` Table (`LABEL_VS_A23`):**
   - Across all standalone labels (`kind="L"`, single-word loci, `>= 2` units) starting with a sign `s` that also occurs in `A23` (`wd.sign` in `box.sources.pages`, i.e. `s in {y, t, d, p, s, k, f}` with `>= 5` occurrences in both labels and `A23`), computes the cosine similarity `cos_lbl_a23` between the row-centered transition matrices `P(next_u | label u0 = s)` and `P(first_u | A23 sign = s)`, tested against `200×` random permutations of the sign labels `s` (for `|S| >= 5`, `|S|! >= 120` distinct permutations; if `|S| <= 4`, exact exhaustive enumeration of all `|S|!` permutations is reported instead and marked `not evaluable` at the `196/200` gate).

---

## 2. Exact Definitions & Data Loading

- **Data source:** Directly calls `box.sources.pages(reading="zl", kind="L")` & `kind="P"`, plus `reading="it"` for both, and `box.sources.wheel.glyphs(2)` (canonical `CANON` reading, excluding `f57v` itself).
- **Standalone label definition:** Any `kind="L"` locus with exactly `1` word (`len(ln) == 1`) having `>= 2` canonical units (`first_units(wd)`). For `o-` labels, `first_units(wd)[0] == "o"`.
- **Interior prose `o-` word definition:** Any `kind="P"` word at word index `wi >= 1` (excluding line-initial `wi == 0`) having `>= 2` canonical units with `first_units(wd)[0] == "o"`.
- **Length matching:** Exact canonical unit length `L = len(first_units(wd))`. If a rare label length `L` (e.g. `L >= 8`) has `0` prose matches in the same hand/page, falls back strictly to nearest available length `L ± 1` within the same hand/page and logs the exact exact-length match fraction.
- **Hands & splits:**
  - `H1`, `H2`, `H4`, `H12` (Hands 1+2 combined, clean same-hand prose without Hand-4 prose scarcity), `ALL` (all hands), and `SAME_PAGE` (strictly pages containing both `o-` labels and interior `o-` prose).
  - Parity split: `ODD` (exploratory disclosure), **`EVEN` (untouched blind holdout)**, `FULL` (all folios).

---

## 3. Calibrated Planted Controls (100% Independent of Real Label Outcomes, Seed `20261221`)

To avoid any real-text anchor contamination, all planted label sets are generated cleanly **from scratch** on the exact `(page, hand, length)` skeleton of `ZL` labels:

- **Part 1 (`PLANT_TEXT_100` & `PLANT_TEXT_50`):**
  - Draws synthetic `o-` label 2nd units `u1` from the exact same-hand/length (or same-page/length) prose `o-` distribution, tilted cleanly by `+15 pp` toward `t` (drawn proportionally from `k` and other units) in `PLANT_TEXT_100` and `+7.5 pp` in `PLANT_TEXT_50`.
  - Evaluated on `H12`, `H1`, `H2`, `H4`, `SAME_PAGE` (`FULL` & `EVEN`) against `200× PROSE_MATCHED`.
- **Part 2 (`PLANT_GEO_100` & `PLANT_GEO_50`):**
  - Generates synthetic `o-` label 2nd units `u1` on the physical `f57v` Ring-2 angles by drawing from the `12` written Ring-2 signs with exponential proximity weight `w(u) ∝ exp(-fwd_deg(0 -> u) / 25°)` (in `PLANT_GEO_100`: `100%` start-line copier; in `PLANT_GEO_50`: `50%` start-line copier + `50%` matched prose `o-` distribution).
  - Evaluated against BOTH `200× RING2_PERM_ALL16`, `200× RING2_PERM_WRITTEN12`, and `200× PROSE_MATCHED`.
- **Part 3 (`PLANT_A23_100` & `PLANT_A23_50`):**
  - Generates synthetic label 2nd units `u1` from each sign `s`'s real `A23` distribution (`100%` in `PLANT_100`, `50%` mix with pooled label distribution in `PLANT_50`).

**Evaluability gate:** A cell/metric is **evaluable** only if `PLANT_100` clears `>= 196/200` (`p <= 0.025`) on every primary null for that cell. Non-passing cells are explicitly marked `not evaluable`.

---

## 4. Pre-registered Pass Criteria & Verdict Map

- **Part 1 (`H_form_b_text`):** Passes on a stratum (`SAME_PAGE`, `H12`, `H1`, `H2`, `H4`) if an evaluable metric (`JSD_LBL_PRS`, `DELTA_T_KT`, or `DELTA_NEAR5`) clears `>= 196/200` against `PROSE_MATCHED` in **both `ZL` and `IT`** (for `DELTA_T_KT`, confirmatory gate is the untouched **`EVEN` holdout** in both `ZL` and `IT`!).
- **Part 2 (`H_form_b_ring2_geo` — the wheel-specific claim of Form b):** Passes if `MEAN_FWD_DEG_LBL` (or `MEAN_FWD_DEG_TYPE` / `DELTA_FWD_DEG`) clears `>= 196/200` against **BOTH `RING2_PERM_WRITTEN12` (and `RING2_PERM_ALL16`) AND `PROSE_MATCHED`** in **both `ZL` and `IT`** on `H12` or `ALL` (or `SAME_PAGE`).
- **Part 3 (`H_label_a23`):** Passes if evaluable `cos_lbl_a23` clears `>= 196/200` in both `ZL` and `IT`.
- **Overall Verdict Mapping:**
  - `holds` (`✔`): Part 1 (`SAME_PAGE` & `H12`) AND Part 2 (physical Ring-2 proximity beats BOTH `RING2_PERM_WRITTEN12` and `PROSE_MATCHED` in `ZL` & `IT`) pass.
  - `partly` (`⚠`): Part 1 passes (genuine text difference in `o-` labels vs matched prose, e.g. on blind `EVEN` / `SAME_PAGE`) while Part 2 fails (physical Ring-2 proximity from `308°` does not explain it), OR Part 2 passes on one null only / key primary cells are `not evaluable`.
  - `no` (`✖`): Primary Part 1 and Part 2 controls are evaluable and `0` primary hypotheses pass in both `ZL` and `IT`.

---

## 5. Startup Sanity Checks & Deliverables

1. **Physical Ring-2 angle check:** Assert `len(wheel.glyphs(2)) == 68`, all `4` copies of place `0` are `'o'`, first `'o'` sits within `308° ± 2°`, and mean forward angles `fwd_deg(0 -> p)` are strictly increasing for `p = 1..16`.
2. **Exact length & same-page stratification check:** Verify zero `wi == 0` line starts enter interior prose pools, zero `f57v` labels enter label pools, and log exact length-match fraction (`> 95%`).
3. **Metric exactness check:** Batch null evaluators match independent naive scalar loops across `50` draws with `max_diff < 1e-12`.

**Deliverables:**
- `label_start_line_form_b.py` (standalone, deterministic seed `20261221`, directly calling `box.sources.pages` and `box.sources.wheel.glyphs(2)`).
- `form_b_text_results.tsv` (Part 1 results + controls across `FULL`, `EVEN`, `ODD`, `SAME_PAGE`, `H12`, `H1`, `H2`, `H4`, `ALL`).
- `form_b_ring2_geo_results.tsv` (Part 2 physical Ring-2 proximity results + controls vs `RING2_PERM_ALL16`, `RING2_PERM_WRITTEN12`, `PROSE_MATCHED`).
- `form_b_a23_results.tsv` (Part 3 `u0 -> u1` label vs `A23` transition comparison).
- `form_b_unit_table.tsv` (full per-unit table showing drawn Ring-2 place, mean forward angle from `308°`, and `o-` label vs matched `o-` prose shares in `ZL` and `IT`).
- `label_start_line_f57v.svg` (static 3-panel SVG diagram: physical Ring 2 from `308°` with label vs prose profiles, `t/(k+t)` across `ODD`/`EVEN`/`SAME_PAGE`, and Ring-2 forward angle vs observed excess).
- `README.md` (16-key TOML header), `docs/fakta/fakta.toml` (`I643`), `CHANGELOG.md`, and `remotefox/astra/machines.toml`.

---

## 6. Scope & Honest Limits (Pre-registered)

- Tests Form (b) of `popisek_jako_radek`: whether standalone `o-` labels reflect copying from the start line `308°` (`o`, place `0`) to a nearby place along physical Ring 2 of `f57v`, and whether `o-` labels differ from length/hand/page-matched `o-` prose.
- Does **not** re-test Form (a) (`I637`, `I638`), multi-word labels, or non-`o-` label copying from other ring sectors.
- `ZL` and `IT` are two transcriptions of the same sites (transcription independence, not independent replication).
