# Pre-Registration Plan: Is the Drawn Relative Disc Position (`Δ = 0°`) Special on `box.wheel.thread` Against Dealt Wheels? (`I639`)

- **Date:** 2026-12-21
- **Fact code:** `I639`
- **Status:** Blind pre-registration (committed BEFORE any experiment code or dealt-wheel measurement).
- **Direct motivation:** Side finding of `I638` (`2026-12-21_thread_o_labels_fixed_turn`): on drawn `f57v` under `box.wheel.thread` (`12|34`), stripped remainders of `o-` words (standalone labels in all hands and running-text prose in Hands 1 and 2) peaked near the drawn relative disc position `Δ = 0°` (angle rank `353` to `359` of `359`). As recorded in `I638`'s limits, `ARC_SHIFT` is not the right null to test whether the drawn relative disc position is special — that requires matched dealt wheels (`dealt_rings(matched=True)`) and the same test on words that do **not** start with `o`.
- **Wheel engine:** Directly calls `box.wheel.thread` (`12|34`, `PROTOTYPE_CUTS = {whole, left, right}`, `CLEAN`, `ALL_RINGS`, `Composition.region`, `Region.holds`), `box.wheel.envelope`, `box.wheel.arcs`, `box.wheel.dealt_items.install_at_source`, `box.wheel.knife.SPECIAL`, and `box.sources.pages`.

## 1. The One Focused Question

Under `box.wheel.thread` (`12|34`, `PROTOTYPE_CUTS = {whole, left, right}`, `CLEAN`, `ALL_RINGS`), does the **drawn relative disc position `Δ = 0°`** of `f57v` stand out more strongly on drawn `f57v` than on matched dealt wheels (`200× DEALT_MATCHED`, plus secondary `200× DEALT_POOLED_MATCHED` and `200× RING_ROT`) — both for **stripped `o-` word remainders** (labels & running-text prose) AND for **whole `o-` words** and **words not starting with `o`**?

- **Scope boundary:** Tests `box.wheel.thread` (`12|34`, `PROTOTYPE_CUTS`, `CLEAN`) at the drawn relative disc phase `Δ = 0°` (plus `peak_ex_ty` across all `360°` as a secondary diagnostic). Does **not** test `3-disc` or `4-disc` groupings, `INNER`/`SIGN` cuts, two-position thread words, or non-thread wheel procedures.

## 2. Corpus & Word Classes (`ZL` and `IT`)

- Both `ZL` (`sources.pages("zl", kind=...)`) and `IT` (`sources.pages("it", kind=...)`), excluding `f57v`, `f66r`, `f49v`, `f76r` (exact `I637`/`I638` exclusions). `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication).
- Token filter (exact `I637`/`I638` filter): `not w.uncertain`, non-empty `w.written`, `len(w.written) >= 2`.
  - Labels (`kind="L"`): all qualifying tokens on label loci.
  - Running-text prose (`kind="P"`): interior tokens only (`j >= 1`, excluding line-initial words).
- **12 Primary Word Classes** (evaluated identically on `ZL` and `IT`):
  - **Group A — Stripped `o-` remainders (`w[1:]` for `w[0] == "o"`):**
    1. `o_lbl_rest_ALL` (all standalone `o-` labels)
    2. `o_lbl_rest_H12` (Hands 1+2 standalone `o-` labels)
    3. `o_lbl_rest_H4` (Hand 4 standalone `o-` labels)
    4. `o_prose_rest_H12` (Hands 1+2 running-text interior `o-` words)
    5. `o_prose_rest_ALL` (all running-text interior `o-` words)
  - **Group B — Whole `o-` words (`w` for `w[0] == "o"`):**
    6. `o_lbl_whole_ALL`
    7. `o_prose_whole_ALL`
  - **Group C — Words NOT starting with `o` (`w` for `w[0] != "o"`) and all prose combined:**
    8. `nono_lbl_whole_ALL` (standalone labels not starting with `o`)
    9. `nono_prose_whole_H1` (Hand 1 running-text interior non-`o-` words)
    10. `nono_prose_whole_H2` (Hand 2 running-text interior non-`o-` words)
    11. `nono_prose_whole_ALL` (all running-text interior non-`o-` words)
    12. `all_prose_whole_ALL` (all running-text interior words combined)
- **Diagnostic Prefix Breakdown (Group D — reported in a separate diagnostic TSV, NOT part of the primary pass/fail gate):**
  - `o_prose_rest_ALL` split by first character of `rest`: `ok_prose_rest` (`k`), `ot_prose_rest` (`t`), `o_other_prose_rest` (other).
  - `o_lbl_rest_ALL` split identically: `ok_lbl_rest` (`k`), `ot_lbl_rest` (`t`), `o_other_lbl_rest` (other).
  - `nono_prose_whole_ALL` split by initial unit (`ch`/`sh` first, else first char): `q_prose`, `ch_prose`, `sh_prose`, `k_prose`, `t_prose`, `d_prose`, `s_prose`, `l_prose`, `y_prose`, `other_nono_prose`.

## 3. Metrics (Exact Definitions)

On any wheel $W$ (drawn `f57v` or a null wheel) and word class $C$, rasterize each unique word string's `12|34` region onto the `360`-degree integer grid $\Delta \in \{0^\circ, 1^\circ, \dots, 359^\circ\}$.
- Strictly informative unique types on wheel $W$: $I(W, C) = \{w \in \text{types}(C) : 0 < \sum_{\Delta=0}^{359} m_W(w, \Delta) < 360\}$.
- **Type-level curves (PRIMARY — prevents a single hyper-frequent token from dominating):**
  - `raw_ty(Δ)` $= \frac{100}{|I(W, C)|} \sum_{w \in I(W, C)} m_W(w, \Delta)$ (in `%`).
  - `mean_ty` $= \frac{1}{360} \sum_{\Delta=0}^{359} \text{raw\_ty}(\Delta)$ (width baseline of wheel $W$ for class $C$).
  - `ex_ty(Δ)` $= \text{raw\_ty}(\Delta) - \text{mean\_ty}$ (**width-adjusted excess** in percentage points; zero-mean across `360°`).
- **Primary Statistics (BOTH required for a pass):**
  1. `rank0_ty`: number of angles $\Delta \in \{1^\circ, \dots, 359^\circ\}$ strictly below `ex_ty(0°)` (`sum(ex_ty[d] < ex_ty[0] for d in 1..359)`, range `0..359`).
  2. `ex0_ty`: `ex_ty(0°)` (width-adjusted excess at `Δ = 0°`, in percentage points).
- **Secondary Diagnostics (reported alongside, NOT part of primary pass/fail gate):**
  - `raw0_ty` (`%` informative types holding at `0°`), `cov0_all_ty` (`%` of ALL unique types including jokers/zeros holding at `0°`), `z0_ty` (`ex0_ty / std(ex_ty)`), `peak_ex_ty` (`max_Δ ex_ty(Δ)`), `arg_ty` (`argmax_Δ ex_ty(Δ)`), `n_info_ty`, `n_joker_ty`, `n_zero_ty`, `mean_w_ty`, plus token-weighted `rank0_tok`, `ex0_tok`, `peak_ex_tok`, `arg_tok`.

## 4. Three Complementary Pre-Registered Wheel Nulls (`N_NULL = 200` each)

Fixed master seed `SEED = 20261221`; every null wheel runs in a fresh worker process (`maxtasksperchild=1`) via `box.sources.wheel.glyphs` replacement BEFORE any `box.wheel` cut/cache, honoring `dealt_items.py`'s exact contract.

1. **Null 1 (PRIMARY canonical null per `I286`/`I329`/`I363`/`I364`): `DEALT_MATCHED`**
   - `box.wheel.dealt_items.install_at_source(seed, rings=(1, 3, 4), kept=knife.SPECIAL, pooled=False, matched=True)`.
   - Permutes items within each ring `(1, 3, 4)` inside exact sign-count buckets, keeping `knife.SPECIAL` marks and Ring `2` (the row) fixed as drawn.
   - *Documented structural property (verified prior to pre-registration):* on Ring `4`, `len=7` has `1` moving item (`oteeody`, stays fixed in 100% of deals), and `len=4` (`aiin`, `sheky`) & `len=6` (`teodar`, `otodal`) have `2` moving items each (50% chance of staying in place); on Ring `3`, `len=7` (`chedaiin`, `deeodal`) has `2` moving items.
2. **Null 2 (Secondary matched null freeing Ring-4 singletons/pairs): `DEALT_POOLED_MATCHED`**
   - `box.wheel.dealt_items.install_at_source(seed, rings=(1, 3, 4), kept=knife.SPECIAL, pooled=True, matched=True)`.
   - Same exact sign-count matching per slot so arc widths per sign remain calibrated, while pooling slots across Rings `(1, 3, 4)` (`len=4`: 19 slots, `len=6`: 8 slots, `len=7`: 3 slots) so `aiin`, `teodar`, `oteeody`, `deeodal` move freely.
3. **Null 3 (Pure inter-ring angular phase null, zero slot swapping): `RING_ROT`**
   - Keeps Ring `2` (the row) fixed at `0°`; rigidly rotates Rings `(1, 5)` by `phi_1`, Ring `3` by `phi_3`, and Rings `(4, 0)` by `phi_4`, with `phi_1, phi_3, phi_4` drawn independently `Uniform(0, 360)`.
   - Preserves 100% of every ring's drawn item order, gaps, item widths, and sign widths; destroys ONLY the drawn inter-ring angular phase alignment.

## 5. Pre-Registered Exact Real-Density Planted Controls

Evaluated on the **exact same** `200` `DEALT_MATCHED`, `200` `DEALT_POOLED_MATCHED`, and `200` `RING_ROT` wheels as real `ZL` and `IT`, using `ZL`'s exact class counts `(n_info, n_joker, n_zero)` for all `12` primary classes:

1. **`PLANT_100` (100% drawn-`0°` signal):** Keep exact `n_zero` zero tokens and `n_joker` joker tokens; sample `n_info` informative tokens uniformly from the pool of real `ZL` informative types in class $C$ that hold at `Δ = 0°` on drawn `f57v`.
2. **`PLANT_50` (50% sparse drawn-`0°` signal):** Keep exact `n_zero` and `n_joker`; sample `50%` of informative tokens from class-$C$ types holding at `Δ = 0°` on drawn `f57v` and `50%` uniformly from all informative types in class $C$.
3. **`PLANT_ALT_100` (Specificity control — 100% signal planted at non-zero turn `Δ_p = 137°`):** Keep exact `n_zero` and `n_joker`; sample `n_info` informative tokens from class-$C$ types holding at `Δ = 137°` on drawn `f57v`. Verifies that `rank0_ty` / `ex0_ty` do NOT falsely fire for a non-zero turn, while `peak_ex_ty` DOES fire.

- **Control Gate:** A `(class, null)` cell is **evaluable** iff `PLANT_100` beats `>= 196/200` null wheels (strict `<`) on **BOTH `rank0_ty` AND `ex0_ty`** AND `PLANT_ALT_100` does NOT pass `rank0_ty >= 196/200`. Any cell failing the control gate is marked `not evaluable`. `PLANT_50` pass rates are reported across all cells.

## 6. Pre-Registered Decision Rules (`H_drawn_zero_special`)

- Every null comparison uses strict count `wins = sum(null_val < real_val)` out of `N_NULL = 200` (ties never inflate `wins`).
- Threshold: `wins >= 196/200` (`p <= 0.025`, one-sided) in **BOTH `ZL` and `IT`**.
- **Class pass on a null:** Class $C$ passes `H_drawn_zero_special` against a null iff it clears `>= 196/200` on **BOTH `rank0_ty` AND `ex0_ty`** in **BOTH `ZL` and `IT`**.
- **Verdict mapping:**
  - **`holds` (`✔`):** `o-` remainder classes (and/or non-`o-` classes) pass `H_drawn_zero_special` across ALL THREE nulls (`DEALT_MATCHED`, `DEALT_POOLED_MATCHED`, `RING_ROT`) in both `ZL` and `IT`.
  - **`partly` (`⚠`):** At least one evaluable class passes `H_drawn_zero_special` on a subset of classes or nulls (e.g., `o-` remainders pass while non-`o-` words fail; or passes `RING_ROT` / `DEALT_POOLED_MATCHED` while tying `DEALT_MATCHED` due to Ring-4 fixed/pair buckets; or passes one of `rank0_ty`/`ex0_ty` consistently in both `ZL` & `IT` without the other).
  - **`no` (`✖`):** `0/12` evaluable classes pass `H_drawn_zero_special` against `DEALT_MATCHED`, `DEALT_POOLED_MATCHED`, and `RING_ROT` in both `ZL` and `IT`.

## 7. Startup Sanity Checks

1. Exact `I638` anchor reproduction on drawn `f57v`: `o_lbl_rest_ALL` has `ZL = 621` / `IT = 519` tokens, `n_info = 325` / `279`, `rank0_ty = 357` / `359`, `ex0_ty = +10.29` / `+13.58 pp` (exact match to `I638`).
2. `8,000` random `(word, angle)` rasterizer checks against `Region.holds` (`100%` match up to `1e-6°` boundary tolerance) + `I290` `qokeeody`/`qokeody` anchor.
3. Structural null invariants: verify `DEALT_MATCHED` preserves per-ring item counts, per-slot sign counts, and `knife.SPECIAL` positions; `DEALT_POOLED_MATCHED` preserves global sign-count buckets and `knife.SPECIAL` positions; `RING_ROT` preserves per-ring item angular spans and keeps Ring `2` untouched (`0.0°`).

## 8. Output Files

- `plan.md` — this blind pre-registration plan (committed before code).
- `thread_drawn_zero_vs_dealt.py` — self-contained measurement script.
- `drawn_zero_main.tsv` — all `12` primary classes × `{PLANT_100, PLANT_50, PLANT_ALT_100, ZL, IT}` × `{DEALT_MATCHED, DEALT_POOLED_MATCHED, RING_ROT}` with `rank0_ty`, `ex0_ty`, `raw0_ty`, `cov0_all_ty`, `z0_ty`, `peak_ex_ty`, `arg_ty`, `rank0_tok`, `ex0_tok`, `peak_ex_tok`, `arg_tok`, and null means/win counts.
- `drawn_zero_prefixes.tsv` — Group D diagnostic prefix breakdown (`ok/ot/o_other` remainders + non-`o-` initial units `q/ch/sh/k/t/d/s/l/y/other`) on `ZL` & `IT` against all 3 nulls.
- `README.md` — pre-registered verdict by the letter first, tables, and honest limits.
