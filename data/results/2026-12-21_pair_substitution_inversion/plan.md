# Pre-registration Plan: `I644` — Pair-Level Substitution Inversion on Physical `f57v` (`inverze_substituci`)

**Status:** Pre-registered before any test code is written or run.
**Theory target:** `inverze_substituci` — verbatim quote from `remotefox/remotefox_analyza_kola.md` (11 Oct 2026, quote corrected after review, no parameter changed): *"We have those substitution rules wrong, that other thread was again looking for a generator. It looked for what is in the text, we are looking for the inversion. What was substituted is therefore no longer in the text. And they are pairs, never one sign."* Theory registry note (`docs/teorie/teorie.toml`): *"A hole in the book determines the side of a pair = narrows the key."* (Note: this plan tests one operationalization — adjacent 2-unit pairs inside wheel items — not the page's mark-pair-plus-adjacent-word reading.)
**Nearest prior facts (non-overlapping):**
- `I194` (`✖`): tested single-sign substitution inversion (`X -> Y` stability `18/34` vs `58/103`, `p = 0.84`) under the pre-7-Nov alphabet (`ch = ee`, `sh = e+s/r/d+e`), without `IT`, without planted controls, and explicitly noted in the theory registry: *"only as a substitution of one sign: no … but the theory does not claim that … in the form of pairs not tested"*.
- `I195` (`⚠`): tested `"nothing"` at single unwritten wheel signs (`v`, `x`, `@169..@172`, `p = 0.11`, weak).

**Disclosure of prior odd-folio exploration (strictly `ZL` odd folios only; `EVEN` folios and all `IT` pages are untouched):**
- Before writing this plan, a brief exploratory listing on odd `ZL` folios inspected the rarest 2-unit wheel bigrams (`R1, R3, R4`) and showed several suppressed within-word pairs (`ch+ch`, `d+d`, `d+k`, `e+r`, `r+k`, `d+e`, `o+e`, `y+d`, `ar+o`, `obs/exp = 0.02–0.21`), with `y+d` and `ar+o` frequent across spaces (`24.7×`, `19.3×`). No stability statistics, nulls, or planted controls were run.
- Because the entire physical wheel (`118` items on `R1, R3, R4`, `55` of length `>= 2`, `44` of length `>= 3`, `30` of length `>= 4`) is fixed and finite, all three parts are evaluated on full `ZL` and full `IT` (all non-`f57v` loci, matching `I194`'s scope), with strict `ODD`/`EVEN` split stability reported alongside.

---

## 1. Research Questions (Three Linked Parts)

Directly using the current canonical wheel alphabet (`CANON`: `ch`/`sh` single units, `a`-family single units) on physical `f57v` Rings `1, 3, 4` (`box.sources.wheel.glyphs`) and full non-`f57v` manuscripts (`box.sources.pages`, `ZL` and `IT`):

1. **Part 1 — Are suppressed/missing 2-unit pairs enriched on physical `f57v` items? (`WHEEL_HOLE_ENRICHMENT`):**
   - Excluding trivial unwritten signs (`v`, `x`, `@169..@172`, already covered by `I195`), compute for every adjacent 2-unit pair `(a, b)` inside `R1, R3, R4` items (`len >= 2`) its manuscript observed-to-expected ratio `OE(a, b) = (obs(a, b) + 0.5) / (exp(a, b) + 0.5)`, where `exp(a, b) = N_pairs * P(a) * P(b)` is computed on all non-`f57v` manuscript tokens.
   - **Pre-registered metrics:**
     - `MEAN_LOG_OE`: mean `log2(OE(a, b))` across all written adjacent 2-unit pairs on `R1, R3, R4` (lower = more suppressed pairs / holes).
     - `HOLE_FRAC_025`: fraction of written 2-unit pairs on `R1, R3, R4` with `OE(a, b) < 0.25` (higher = more holes).
   - **Two complementary nulls (`200×` each):**
     - **`BOOK_TYPE_SAMPLE` (`200×`):** draw a length-matched (in canonical units) random sample of unique manuscript word types (excluding `f57v`) of the exact same item count and length distribution as `R1, R3, R4`. Tests whether `f57v` items carry significantly more book-suppressed pairs than real manuscript words of the same length.
     - **`ITEM_UNIT_PERM` (`200×`):** randomly permute canonical units within each `f57v` item (preserving exact item lengths and per-item unit multisets, or globally across `R1, R3, R4` multi-unit items: we run **global unit permutation across multi-unit items**, `WHEEL_UNIT_SHUF`, preserving exact wheel unigram counts and item lengths!). Tests whether `f57v` items have *more* or *fewer* holes than random juxtapositions of the wheel's own units.

2. **Part 2 — Direct Pair-Substitution Inversion (`XY -> Z` Stability & Cross-Item Consistency, `PAIR_SUB_INVERSION`):**
   - Directly tests RemoteFox's pair-inversion claim: when a wheel item `L + XY + R` contains a book-suppressed pair `XY` (`OE(X, Y) < 0.25`, written units, primary context `len(item) >= 4` so `|L| + |R| >= 2`; secondary check `len(item) >= 3` so `|L| + |R| >= 1`), look up all manuscript words matching `L + Z + R` where `Z` is any replacement of `0, 1, or 2` canonical units (`Z != XY`, excluding exact identity `XY`).
   - **Pre-registered metrics (evaluated on all hole contexts with total replacement tokens `>= 5`):**
     - `MEAN_TOP1_SHARE`: unweighted mean across eligible hole contexts of `max_Z count(Z) / sum_Z count(Z)` (higher = steadier single replacement `Z*` per hole context).
     - `STABLE_70_FRAC`: fraction of eligible hole contexts whose top replacement accounts for `>= 70%` of replacement tokens (direct pair-level analogue of `I194` stability).
     - `CROSS_ITEM_CONSIST`: across all distinct hole pairs `XY` that have `>= 2` eligible contexts on `f57v`, mean pairwise cosine similarity of their replacement distributions `P(Z | L_1 _ R_1)` vs `P(Z | L_2 _ R_2)` (tests whether the *same* missing pair `XY` maps consistently to the *same* `Z*` across different wheel items!).
   - **Two matched nulls (`200×` each):**
     - **`ORDINARY_WHEEL_CTRL` (`200×`):** for each eligible hole context `(L, XY, R)`, draw 1 length-matched (`(|L|, |R|)` or `|L|+|R|` matched) **ordinary wheel pair context** (`OE >= 0.50`) from `R1, R3, R4` with `>= 5` replacement tokens (`Z != XY`). Direct pair-level analogue of `I194`'s ordinary-wheel-glyph control!
     - **`BOOK_PAIR_CTRL` (`200×`):** for each eligible hole context `(L, XY, R)`, draw 1 exact `(|L|, |R|)`-matched pair context from manuscript word types (excluding `f57v`, with `>= 5` replacement tokens `Z != XY`).
     - For `CROSS_ITEM_CONSIST`, **`200× PAIR_LABEL_PERM`** randomly permutes the hole-pair labels `XY` across the eligible repeated-hole contexts (tests whether contexts sharing the same `XY` agree more than contexts of different hole pairs).

3. **Part 3 — Hidden Word-Boundary / Cross-Space Seam Reading of Wheel Holes (`XY -> X <space> Y`, `WHEEL_HIDDEN_SPACES`):**
   - Tests the constructive alternative reading of wheel holes: are book-suppressed pairs `(X, Y)` inside `f57v` items actually **cross-space word seams `X <space> Y`** (wheel items composed by concatenating the end of one word and the start of the next without a space)?
   - **Pre-registered metrics (over all written `HOLE_PAIRS` with `OE < 0.25` on `R1, R3, R4`):**
     - `MEAN_LOG_CR_RATIO`: mean `log2((cross_rate(X, Y) + 1e-5) / (within_rate(X, Y) + 1e-5))`, where `cross_rate(X, Y)` is the frequency of `(last_unit(w_i) == X, first_unit(w_{i+1}) == Y)` across adjacent words within lines, and `within_rate(X, Y)` is the frequency of `(X, Y)` inside words.
     - `SEAM_DOM_FRAC`: fraction of `HOLE_PAIRS` with `cross_rate(X, Y) > 3 * within_rate(X, Y)` and `cross_count(X, Y) >= 10`.
   - **Null (`200× WHEEL_UNIT_SHUF`):** randomly permute units across multi-unit `f57v` items, filter each shuffled wheel to its own written `OE < 0.25` hole pairs, and recompute `MEAN_LOG_CR_RATIO` and `SEAM_DOM_FRAC`. Tests whether the real `f57v` holes align with cross-space seams more often than arbitrary low-`OE` pairs made from the wheel's own units.

---

## 2. Calibrated Purely Synthetic Planted Controls (Seed `20261221`)

1. **Part 1 (`PLANT_HOLE_100` & `PLANT_HOLE_50`):**
   - Take real length-matched manuscript word types (`len >= 2` matching `R1, R3, R4`) and inject into `50%` (`PLANT_100`) or `25%` (`PLANT_50`) of multi-unit items one genuine book-suppressed written pair (`OE < 0.10`, drawn from written units). Evaluated against `200× BOOK_TYPE_SAMPLE` and `200× WHEEL_UNIT_SHUF`.
2. **Part 2 (`PLANT_PAIR_SUB_100` & `PLANT_PAIR_SUB_50` — end-to-end simulation of RemoteFox's 11 Oct hypothesis!):**
   - Pick `8` frequent repeated pairs standing on `f57v` items (`len >= 4`, `>= 2` items each: `k+e, o+k, o+t, o+d, e+o, e+y, d+ar, ch+e`).
   - Transform the real `ZL` manuscript by deterministically rewriting every occurrence of each chosen pair `XY` to a distinct rare 2-unit substitute `Z*(XY)` (`100%` of tokens in `PLANT_100`, `90%` of tokens in `PLANT_50`, so `XY` drops below `OE < 0.25` and becomes a genuine hole in the transformed book!).
   - Run the **exact same blind Part 2 pipeline** on physical `f57v` against the transformed manuscript — verifying that `MEAN_TOP1_SHARE`, `STABLE_70_FRAC`, and `CROSS_ITEM_CONSIST` blindly detect the hidden pair-substitution rule at `>= 196/200`!
3. **Part 3 (`PLANT_SPACE_100` & `PLANT_SPACE_50`):**
   - Construct synthetic wheels of the exact `R1, R3, R4` length distribution by concatenating real adjacent manuscript words `(w_i + w_{i+1})` across spaces (`100%` of `len >= 4` items in `PLANT_100`, `50%` in `PLANT_50`), verifying that `MEAN_LOG_CR_RATIO` and `SEAM_DOM_FRAC` clear `>= 196/200` against `200× WHEEL_UNIT_SHUF`.

**Evaluability gate:** A cell/metric is **evaluable** only if `PLANT_100` clears `>= 196/200` (`p <= 0.025`) on its primary nulls. Non-passing control cells are marked `not evaluable`.

---

## 3. Pre-registered Pass Criteria & Verdict Map

- **Part 1 (`H_wheel_holes`):** Passes if `MEAN_LOG_OE` (lower) or `HOLE_FRAC_025` (higher) clears `>= 196/200` against `BOOK_TYPE_SAMPLE` in both `ZL` and `IT` (note: against `WHEEL_UNIT_SHUF`, real words naturally have *fewer* holes than random unit shuffles; both directions are reported transparently!).
- **Part 2 (`H_pair_inversion` — core claim of `inverze_substituci`):** Passes if an evaluable primary metric (`MEAN_TOP1_SHARE`, `STABLE_70_FRAC`, or `CROSS_ITEM_CONSIST`) on `len >= 4` (or `len >= 3`) clears `>= 196/200` against `ORDINARY_WHEEL_CTRL` AND `BOOK_PAIR_CTRL` (or `PAIR_LABEL_PERM` for `CROSS_ITEM_CONSIST`) in **both `ZL` and `IT`**.
- **Part 3 (`H_hidden_spaces`):** Passes if an evaluable metric (`MEAN_LOG_CR_RATIO` or `SEAM_DOM_FRAC`) clears `>= 196/200` against `WHEEL_UNIT_SHUF` in **both `ZL` and `IT`**.
- **Overall Verdict Mapping:**
  - `holds` (`✔`): Part 2 (`H_pair_inversion`) passes cleanly in both `ZL` and `IT` with evaluable controls.
  - `partly` (`⚠`): Part 1 (`BOOK_TYPE_SAMPLE`) OR Part 3 passes while Part 2 fails, OR key Part 2 controls are `not evaluable`.
  - `no` (`✖`): Primary Part 2 controls pass (`evaluable`) and `0` primary hypotheses (Part 1 vs `BOOK_TYPE_SAMPLE`, Part 2, Part 3) pass in both `ZL` and `IT`.

---

## 4. Startup Sanity Checks & Deliverables

1. **Physical `f57v` inventory check:** Assert `118` items on `R1, R3, R4` (`55` `len >= 2`, `44` `len >= 3`, `30` `len >= 4`), `141` pair contexts in `len >= 3` (`113` in `len >= 4`), and zero `f57v` tokens in the manuscript corpus.
2. **Replacement search exactness check:** Fast indexed `L + Z + R` lookup matches brute-force scan over all manuscript types with `0` discrepancies on `50` wheel contexts.
3. **Null structural invariance check:** `BOOK_TYPE_SAMPLE` preserves exact item length histogram; `WHEEL_UNIT_SHUF` preserves exact wheel unit multiset and item lengths.

**Deliverables:**
- `pair_substitution_inversion.py` (standalone, deterministic seed `20261221`, using `box.sources.wheel.glyphs` and `box.sources.pages`).
- `hole_enrichment_results.tsv` (Part 1 results + controls).
- `pair_inversion_results.tsv` (Part 2 results + controls across `len >= 4` and `len >= 3`).
- `pair_inversion_contexts.tsv` (complete human-readable table of every `f57v` hole context `L [XY] R`, its `OE`, and its top manuscript replacements `Z` in `ZL` and `IT`).
- `hidden_spaces_results.tsv` (Part 3 cross-space seam results + controls).
- `pair_inversion_f57v.svg` (static 3-panel SVG diagram: `f57v` `log2(OE)` vs book types & random unit shuffles, Part 2 replacement stability vs `PLANT_PAIR_SUB_100` & ordinary wheel pairs, and Part 3 cross-space seam ratio of each wheel hole).
- `README.md` (16-key TOML header), `docs/fakta/fakta.toml` (`I644`), `CHANGELOG.md`, and `remotefox/astra/machines.toml`.

---

## 5. Scope & Honest Limits (Pre-registered)

- Tests pair-level (`2`-unit) substitution inversion (`L + XY + R -> L + Z + R`, `|Z| in {0, 1, 2}`) and cross-space seam alignment (`XY -> X <space> Y`) on physical `f57v` Rings `1, 3, 4` under the canonical wheel alphabet (`CANON`).
- Does **not** test non-contiguous substitutions, length-3+ rule rewrites (`|XY| >= 3`), context-dependent state-switched rules that map the same `XY` to 3+ equally frequent outputs, or wheel items read across adjacent ring boundaries (`I194` Q2 seam table).
- `ZL` and `IT` are two transcriptions of the same sites (transcription independence, not independent replication).
