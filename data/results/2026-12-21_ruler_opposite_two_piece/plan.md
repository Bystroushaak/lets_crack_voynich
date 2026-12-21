# Pre-Registration Plan: Strictly Two-Piece Straight Ruler Across Centre (`θ` and `θ + 180°`, `postup_tvar_cteni`) vs. Strictly Two-Piece Same-Ray Thread (`I639` Survival Check) on Drawn `f57v` (`I641`)

- **Date:** 2026-12-21
- **Fact code:** `I641`
- **Status:** 100% blind pre-registration for `RULER_180` and the 2-piece `THREAD_0` restriction (committed BEFORE any code or measurement; note that `ok_prose_rest`, `o_lbl_rest_ALL`, `k_prose`, `y_prose` at `Δ = 0°` were motivated by `I639`, while `RULER_180` and all 2-piece Rings-1–4-only tests are new).
- **Direct motivation:**
  1. **RemoteFox's untested `postup_tvar_cteni`** (26 Oct: *"put a thread into the center of the wheel, or a ruler, and copy what is on the other side, and a half of that word"*): a straight ruler laid across the centre pin of `f57v` touches **both opposite sides (`θ` and `θ + 180°`)** at once — a humanly simple 2-piece copy (left/whole piece on one end + right/whole piece on the opposite end) never tested against matched dealt wheels on physical `f57v` glyph angles.
  2. **The `I639` 2-piece survival question:** `I639` showed `k`-strings peak at `Δ = 0°` on drawn `f57v` under `box.wheel.thread`, where words were assembled from **2 to 5 pieces across any rings including centre `R0` in any ring order** ("a property of the drawing, not yet a scribe procedure"). Testing **strictly 2 pieces (`left/whole + right/whole`) from Rings `1, 2, 3, 4` only (NO centre `R0`, NO 3–5 piece salads)** directly checks whether `I639`'s `Δ = 0°` `k-` signal survives as a simple human 2-piece copy.
- **Wheel engine:** Directly calls `box.sources.wheel.glyphs`, `box.wheel.cut` (`Rule(GLYPH, BOTH)`, `where` exact glyph-cut intervals), `box.wheel.arcs`, `box.wheel.dealt_items.dealt_rings`, `box.wheel.knife.SPECIAL`, and `box.sources.pages`.

## 1. The Focused Question

Under a **strictly 2-piece human copy** (`piece_1` = `whole` or `left` cut of item A, `piece_2` = `whole` or `right` cut of item B, strictly on **Rings `1, 2, 3, 4`**, **NO centre `R0`**, **NO 3–5 piece compositions**, exact glyph-cut intervals from `box.wheel.cut.where`):

1. **Straight Ruler Across Centre (`RULER_180`: `piece_1` at ray `θ`, `piece_2` at opposite ray `θ + 180°`, `12|34` relative disc turn `Δ`):** does drawn `f57v` outperform `200× DEALT_MATCHED`, `200× DEALT_POOLED_MATCHED`, and `200× RING_ROT` on total 2-piece coverage at `Δ = 0°` (`cov0_all_ty`), drawn-`0°` prominence (`rank0_ty`, `ex0_ty`), or best-turn excess across all `360°` (`peak_ex_ty`)?
2. **Strictly-2-Piece Same-Ray Thread (`THREAD_0`: `piece_1` at ray `θ`, `piece_2` at the same ray `θ`, Rings `1–4` only, NO `R0`):** does `I639`'s `Δ = 0°` `k-` alignment (`ok_prose_rest`, `o_lbl_rest_ALL`, `k_prose`, `y_prose`) survive restriction to strictly 2 pieces without `R0`?

- **Scope boundary:** Tests one clean operationalization of `postup_tvar_cteni` (2 pieces `whole/left + whole/right` on opposite ends `θ` and `θ + 180°` of a straight ruler on `12|34`, Rings `1–4` only) and the strictly-2-piece Rings-1–4 core of `I639`. Does **not** test `3-disc`/`4-disc` rulers, `INNER`/`SIGN` cuts, `>= 3`-piece ruler words, or centre `R0` inscriptions.

## 2. Two Exact 2-Piece Pairing Variants (Both Tested for `RULER_180` and `THREAD_0`)

1. **`CROSS_DISC` (`12|34` outer+inner, like `I290`):** one piece lies on outer disc `12` (Ring `1` or `2`) and the other on inner disc `34` (Ring `3` or `4`), in either order `(12, 34)` or `(34, 12)`. Every composite word has a pure `Δ`-dependent mask (no fixed same-disc jokers!).
   - *Exact mathematical identity (verified as Startup Sanity Check 2):* under `CROSS_DISC`, `RULER_180(Δ) ≡ THREAD_0((Δ + 180°) % 360)` — so at `Δ = 0°` (`cov0_all_ty`, `rank0_ty`, `ex0_ty`) `RULER_180` and `THREAD_0` test distinct physical geometries (`180°` opposite vs `0°` same-side), while across all `360°` their `peak_ex_ty` is identical with `arg_ruler = (arg_thread + 180°) % 360`.
2. **`ANY_RING` (any two distinct items on Rings `1, 2, 3, 4`):** includes both cross-disc `(12, 34)` pairs AND same-disc pairs `(1, 2)` or `(3, 4)` that sit at `180°` opposite (for `RULER_180`) or `0°` same ray (for `THREAD_0`). Under `ANY_RING`, `RULER_180` and `THREAD_0` are genuinely distinct at EVERY angle `Δ` and in total coverage `cov0_all_ty`.

- **Cut rule:** For every item on Rings `1, 2, 3, 4` (`"@" not in item.text`), a piece is a `whole` item (arc = `[item.start, item.end]`), a `left` prefix `item[:b]` (`1 <= b < len`), or a `right` suffix `item[a:]` (`0 < a < len`) whose exact glyph-cut interval comes directly from `box.wheel.cut.where` under `CUT_RULE = Rule(GLYPH, BOTH)` (matching `box.wheel.thread`'s exact `PROTOTYPE_CUTS` geometry; bench-gallows/non-1:1 unit cuts excluded identically to `thread.py`).

## 3. Corpus & Word Classes (`ZL` and `IT`)

Both `ZL` and `IT` (excluding `f57v, f66r, f49v, f76r`; certain `len >= 2` tokens; interior `j >= 1` for `kind="P"`, standalone `kind="L"` for labels):

- **Core Corpus Classes (`5` — primary test of `RULER_180`):**
  1. `all_prose_B` (all Currier B interior prose words)
  2. `all_prose_A` (all Currier A interior prose words)
  3. `f58rv_prose` (`f58r` + `f58v` interior prose words)
  4. `o_lbl_rest_ALL` (all standalone `o-` label remainders `w[1:]`)
  5. `o_prose_rest_H12` (Hands 1+2 interior `o-` prose remainders `w[1:]`)
- **`I639` 2-Piece Survival Classes (`4` — primary test of 2-piece `THREAD_0` vs `I639`):**
  6. `ok_prose_rest` (stripped `ok-` prose remainders)
  7. `k_prose` (whole `k-` prose words)
  8. `y_prose` (whole `y-` prose words)
  9. `q_prose` (whole `q-` prose words, `I290`/`I425` anchor)

## 4. Metrics & Three Complementary Pre-Registered Wheel Nulls (`N_NULL = 200` each)

Over unique types in each class on the `360`-degree integer grid `Δ ∈ {0..359}`:
1. **`cov0_all_ty`:** `%` of ALL unique types in class $C$ formable in strictly 2 pieces at `Δ = 0°` (direct fixed-wheel ruler/thread coverage!).
2. **`rank0_ty` & `ex0_ty`:** exact `I639` angle rank (`0..359`, strict `<`) and width-adjusted excess (`pp`) at `Δ = 0°` over strictly informative types (`0 < sum(mask) < 360`).
3. **`peak_ex_ty` & `arg_ty`:** maximum width-adjusted excess across all `360°` and its angle (tests whether ANY single disc turn `Δ*` beats dealt wheels!).
4. Secondary diagnostics: `n_info_ty`, `n_joker_ty`, `n_zero_ty`, `mean_w_ty`, `cov_any_ty` (`%` of types formable at *at least one* turn `Δ`), and token-weighted `ex0_tok` / `rank0_tok`.

**Three Wheel Nulls (`N_NULL = 200` each, `SEED = 20261221`):**
1. **`DEALT_MATCHED`:** `box.wheel.dealt_items.dealt_rings(..., rings=(1,3,4), kept=knife.SPECIAL, pooled=False, matched=True)` (Ring 2 fixed).
2. **`DEALT_POOLED_MATCHED`:** `dealt_rings(..., rings=(1,3,4), kept=knife.SPECIAL, pooled=True, matched=True)` (Ring 2 fixed).
3. **`RING_ROT`:** Ring 2 fixed at `0°`; independent uniform rigid rotations `phi_1` (Ring 1), `phi_3` (Ring 3), `phi_4` (Ring 4) in `[0, 360)`.

## 5. Pre-Registered Exact Real-Density Planted Controls

Evaluated on the **exact same** `3 × 200` null wheels using `ZL`'s exact class sizes (`n_info`, `n_joker`, `n_zero`) for all `9` classes × `{RULER_180, THREAD_0}` × `{CROSS_DISC, ANY_RING}`:
- **`PLANT_100`:** `100%` of informative tokens sampled from real `ZL` class-$C$ types holding at `Δ = 0°` on drawn `f57v` (keeping exact `n_zero` and `n_joker`).
- **`PLANT_50`:** `50%` from types holding at `Δ = 0°` + `50%` uniform from all informative types in class $C$.
- **`PLANT_ALT_100` (Specificity control at `Δ_p = 137°`):** `100%` from types holding at `Δ = 137°` on drawn `f57v`.
- **Control Gate:** A cell is **evaluable** for `Δ = 0°` iff `PLANT_100` clears `>= 196/200` on BOTH `rank0_ty` & `ex0_ty` AND `PLANT_ALT_100` stays `< 196/200` on `rank0_ty`; evaluable for `peak_ex_ty` iff `PLANT_100` clears `>= 196/200` on `peak_ex_ty`. Any cell failing the gate is marked `not evaluable`.

## 6. Pre-Registered Decision Rules

- Strict win count `wins = sum(null_val < real_val)` out of `200`; pass threshold `>= 196/200` in **BOTH `ZL` and `IT`**.
- **Verdict mapping:**
  - **`holds` (`✔`):** `RULER_180` passes across all evaluable nulls on a core corpus class (`all_prose_B`, `all_prose_A`, `f58rv_prose`, `o_lbl_rest_ALL`, `o_prose_rest_H12`) in both `ZL` and `IT` (on `cov0_all_ty`, or `rank0_ty & ex0_ty`, or `peak_ex_ty`).
  - **`partly` (`⚠`):** `RULER_180` fails on core corpus classes, while 2-piece `THREAD_0` survives `I639`'s `Δ = 0°` `k-` alignment (passing `rank0_ty & ex0_ty >= 196/200` across evaluable nulls in both `ZL` and `IT`), OR `RULER_180` passes only on a subset of classes/nulls.
  - **`no` (`✖`):** Neither `RULER_180` (on core classes) nor 2-piece `THREAD_0` (on `I639` classes) clears `>= 196/200` across evaluable nulls in both `ZL` and `IT` (showing both straight-ruler 2-piece copying and the 2-piece Rings-1–4 core of `I639` fail against dealt/rotated wheels).

## 7. Startup Sanity Checks

1. **Exact `box.wheel.thread` agreement:** verify on `500` random words that our `THREAD_0` (`CROSS_DISC` & `ANY_RING`) 2-piece masks match `box.wheel.thread.compositions(..., cuts=PROTOTYPE_CUTS, rings=(1,2,3,4), same=CLEAN)` filtered strictly to `len(comp.spots) == 2` with `100%` bit-exact equality across all `360°` (up to `1e-6°` boundary tolerance) + `I290` `qokeeody`/`qokeody` anchor check (`qok + eeody` / `qok + eody` at `332°`).
2. **Exact `CROSS_DISC` `180°` shift identity:** verify `RULER_180_CROSS_DISC(Δ) == THREAD_0_CROSS_DISC((Δ + 180) % 360)` bit-identically across all `8,000+` types (`max_diff == 0`).
3. **Null structural invariants:** verify `DEALT_MATCHED`, `DEALT_POOLED_MATCHED`, and `RING_ROT` preserve `knife.SPECIAL`, sign-count buckets, and exact Ring-2 angles.

## 8. Output Files

- `plan.md` — this blind pre-registration plan (committed before code).
- `ruler_two_piece.py` — self-contained measurement script + top-10 concrete opposite-end examples + static SVG generator.
- `ruler_two_piece_results.tsv` — full table across `{RULER_180, THREAD_0}` × `{CROSS_DISC, ANY_RING}` × `9` classes × `{PLANT_100, PLANT_50, PLANT_ALT_100, ZL, IT}` × `{DEALT_MATCHED, DEALT_POOLED_MATCHED, RING_ROT}`.
- `ruler_examples.tsv` — concrete top-10 real Voynich words formed at `Δ = 0°` under `RULER_180` and `THREAD_0` (strictly 2 pieces, Rings 1–4) with exact physical item pairs.
- `ruler_f57v.svg` — clean static SVG diagram showing a straight ruler laid across `f57v` with real opposite-end pairs.
- `README.md` — pre-registered verdict by the letter first, worked ruler diagram & examples, tables, and honest limits.
