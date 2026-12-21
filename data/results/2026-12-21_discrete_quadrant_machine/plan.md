# Pre-Registration Plan: Discrete Two-Step-Per-Word Quadrant-Carry Machine on `f57v` and Zero-Parameter Quadrant-Transition Test (`I640`)

- **Date:** 2026-12-21
- **Fact code:** `I640`
- **Status:** 100% blind pre-registration (committed BEFORE any code, machine build, or quadrant-transition measurement).
- **Direction:** Constructive continuation of Astra I's `working_machines.md` (#1–#13) and `requiem_for_astra.md` Part IV: stepping past BOTH walls that closed the Dec 13–18 branch — (1) the 1-letter-per-unit Latin capacity wall (`I579`/`I580`/`I585`) via **2 plaintext letters per Voynich word**, and (2) the `0.2°` angular-slit wall (`I586`–`I603`) via **100% discrete ring items and drawn quadrants/beaks** — with zero mental arithmetic, space-free reversibility (`assert read_joined(write_joined(x)) == x`), and a zero-parameter physical test of drawn `f57v`'s quadrant/beak layout against word-order shuffles, ending-matched shuffles, and matched dealt wheels.
- **Wheel engine:** Directly calls `box.sources.wheel.glyphs`, `box.wheel.dealt_items.dealt_rings`, `box.wheel.knife.SPECIAL`, and `box.sources.pages` (does NOT use `box.wheel.thread` or continuous angular slits).

## 1. The One Focused Question

1. **Part 1 (Constructive Working Machine #14 — `machine14.py` + `machine14_diagram.svg`):** Can a 100% discrete, zero-mental-arithmetic, two-letters-per-word quadrant-carry wheel cipher built strictly from drawn `f57v` item cuts (`Q1..Q4`) losslessly encode and decode `10,000` folded letters of Latin (`data/latin_caesar.txt`) **both with spaces and completely space-free**, avoid `I579`/`I580`'s 4–5-letter exact echo wall — and how much of real `f58v` / Currier B prose can this constructed key actually write/read?
2. **Part 2 (Zero-Parameter Physical `f57v` Quadrant/Beak-Carry Test — `quadrant_carry_test.py`):** Without any fitted key, does `f57v`'s **drawn** discrete partition of Rings `1, 3, 4` items into four Ring-2 quadrants (`Q1..Q4`) or two Ring-1 beak halves (`Arc A: 308.2°–195.5°` vs `Arc B: 195.5°–308.2°`) carry stronger adjacent cross-word sector transitions (`I_HH` head→head, `I_TH` tail→next-head, `SAME_HH` excess stay rate) in real Voynich prose (`f58r+f58v`, Currier B, Currier A; `ZL` & `IT`) than `200× PAGE_SHUF`, `200× END_MATCH_SHUF`, `200× DEALT_MATCHED`, and `200× DEALT_POOLED_MATCHED`?

## 2. Part 1 Specification — Working Machine #14 (`machine14.py`)

- **Plaintext alphabet:** Astra's exact 17-letter folded Latin alphabet `abcdefghilmnorstu` (`j→i, k→c, q→c, p→b, v→u, w→u, x→s, y→i, z→s`), mapped to Ring 2's 17 signs per quadrant.
- **Physical state:** One carried quadrant `q ∈ {1, 2, 3, 4}` (the four drawn quadrants of Ring 2, boundaries at places `0, 17, 34, 51`: `308.6°, 46.2°, 135.2°, 219.8°`).
- **Two discrete moves per word for plaintext pair `(L1, L2)`:**
  1. **Head (`L1` in active quadrant `q`):** Select one of `17` distinct **prefix-free** left-cut heads drawn strictly from non-special `f57v` items lying in quadrant `q` (no head in quadrant `q` is a prefix of another head in quadrant `q`).
  2. **Tail (`L2`):** Select one of `17` distinct **prefix-free** right-cut tails drawn strictly from non-special `f57v` items (`-dy, -y, -ey, -eey, -aiin, -ain, -in, -ar, -or, -al, -ol, -am, -s, -r, -l, -d, -o` or equivalent uniquely decodable set derived strictly from `f57v` right cuts, verified so every `head(q, L1) + tail(L2)` sequence decodes **uniquely without word spaces** via deterministic greedy/lookahead decoding).
  3. **Quadrant carry (`q_next`):** Determined purely by the drawn `f57v` quadrant of the item supplying `L2`'s tail (zero mental arithmetic).
- **Mandatory Part 1 Verification & Honest Audit:**
  - `assert read(write(pt)) == pt` AND `assert read_joined(write_joined(pt)) == pt` across `10,000` folded letters (`5,000` words) of `data/latin_caesar.txt`.
  - Report word-length distribution, unique-word count, entropy, and absence of `I579` 5-letter echo walls on Caesar Latin.
  - Honest manuscript audit (exact `working_machines.md` standard): report exact token coverage, adjacent-pair coverage, and longest uninterrupted space-free run on `f58r+f58v` and Currier B (`ZL` & `IT`), plus an explicit line trace on `f58v L30–L31` showing exact hits and exact failure words.
  - Static standalone SVG diagram `machine14_diagram.svg` illustrating the 4 discrete quadrants of `f57v` and a 5-word hand-traceable Latin example.

## 3. Part 2 Specification — Zero-Parameter Physical Quadrant/Beak-Carry Test

- **Corpus:** Running-text prose (`kind="P"`, excluding `f57v, f66r, f49v, f76r`; certain tokens `not w.uncertain and w.written`) in BOTH `ZL` and `IT`, evaluated on `3` scopes:
  1. `Currier_B` (all Currier B prose pages)
  2. `Currier_A` (all Currier A prose pages)
  3. `f58rv` (`f58r` and `f58v`, immediately facing `f57v`)
  - Adjacent pairs `(w_j, w_{j+1})` taken strictly from **interior positions** (`j >= 1`, excluding line-initial words).
- **Two Purely Physical Partitions of Non-Special Items on Rings `(1, 3, 4)`:**
  1. **`QUAD4`:** Ring 2's four drawn quadrants `Q1..Q4` (item midpoint relative to Ring 2 places `0, 17, 34, 51`).
  2. **`BEAK2`:** Ring 1's two bare beaks `v` (`308.2°` and `195.5°`) splitting the circle into `Arc A` (`[308.2°, 195.5°)`) and `Arc B` (`[195.5°, 308.2°)`).
- **Zero-Parameter Sector Assignment on Any Wheel $W$ (Drawn or Dealt):**
  - Collect all non-special items (`not holds_mark(it, knife.SPECIAL)` and `"@" not in it.text`) on Rings `(1, 3, 4)` of wheel $W$.
  - **`S_head(w, W)`:** Find the longest left-cut prefix `p` of `w` (`len(p) >= 2`) matching at least one item on wheel $W$. If ALL items on wheel $W$ starting with `p` belong to a **single** sector `s`, set `S_head(w, W) = s`; otherwise `None`.
  - **`S_tail(w, W)`:** Symmetrically, find the longest right-cut suffix `t` of `w` (`len(t) >= 2`) matching at least one item on wheel $W$. If ALL items on wheel $W$ ending with `t` belong to a **single** sector `s`, set `S_tail(w, W) = s`; otherwise `None`.
- **Metrics (3 pre-registered metrics per `(partition, scope)`):**
  1. **`I_HH`:** Plug-in mutual information `I(S_head(w_j); S_head(w_{j+1}))` (bits) over all interior adjacent pairs where both `S_head` are non-`None`.
  2. **`I_TH`:** Plug-in mutual information `I(S_tail(w_j); S_head(w_{j+1}))` (bits) over all interior adjacent pairs where `S_tail(w_j)` and `S_head(w_{j+1})` are non-`None`.
  3. **`SAME_HH`:** Excess same-sector repeat rate `P(S_head(w_{j+1}) == S_head(w_j)) - sum_s P_1(s) P_2(s)` (percentage points).
- **Four Pre-Registered Nulls (`N_NULL = 200` each, `SEED = 20261221`):**
  1. **`PAGE_SHUF`:** Within-page shuffle of interior words (exact `I603` word-order control; fixes wheel = drawn `f57v`).
  2. **`END_MATCH_SHUF`:** Within-page shuffle of interior words **within identical ending buckets** (`{-dy, -y, -n, -l, -r, oth}`) preserving every position's exact ending class (Astra Invariant #3; fixes wheel = drawn `f57v`).
  3. **`DEALT_MATCHED`:** `box.wheel.dealt_items.dealt_rings(..., rings=(1,3,4), kept=knife.SPECIAL, pooled=False, matched=True)` evaluated on true manuscript word order.
  4. **`DEALT_POOLED_MATCHED`:** `dealt_rings(..., rings=(1,3,4), kept=knife.SPECIAL, pooled=True, matched=True)` evaluated on true manuscript word order.

## 4. Pre-Registered Exact Real-Density Planted Controls

Evaluated on `Currier_B` (`ZL`) exact page/line counts and exact real mapped/unmapped word density, against all `4` nulls (`200` draws each):
- **`PLANT_HH_100` / `PLANT_HH_50`:** `100%` (or `50%`) of mapped interior pairs follow a deterministic cyclic drawn-`f57v` sector carry `S_head(w_{j+1}) = next_sector(S_head(w_j))` (sampling real Voynich words from drawn `f57v`'s `S_head` buckets, matching exact real unmapped-word density!).
- **`PLANT_TH_100` / `PLANT_TH_50`:** `100%` (or `50%`) of mapped interior pairs follow `S_head(w_{j+1}) = S_tail(w_j)` (sampling real Voynich words from drawn `f57v`'s `S_head` buckets conditioned on `S_tail(w_j)`!).
- **Control Gate:** A `(partition, metric, null)` cell is **evaluable** iff the corresponding `PLANT_100` clears `>= 196/200` (strict `<`). `PLANT_50` pass rates are reported across all cells. Any cell failing `PLANT_100` is marked `not evaluable`.

## 5. Pre-Registered Decision Rules (`H_quadrant_carry`)

- Strict win count `wins = sum(null_val < real_val)` out of `200`; pass threshold `wins >= 196/200` (`p <= 0.025`, one-sided) in **BOTH `ZL` and `IT`**.
- **Verdict mapping:**
  - **`holds` (`✔`):** At least one physical partition (`QUAD4` or `BEAK2`) on `Currier_B` (or `Currier_A`) clears `>= 196/200` on an evaluable metric (`I_HH` or `I_TH`) against **ALL FOUR** nulls (`PAGE_SHUF`, `END_MATCH_SHUF`, `DEALT_MATCHED`, `DEALT_POOLED_MATCHED`) in **BOTH `ZL` and `IT`**.
  - **`partly` (`⚠`):** Drawn `f57v` clears word-order nulls (`PAGE_SHUF` & `END_MATCH_SHUF`) in both `ZL` and `IT` while failing dealt-wheel nulls (showing text-level seam structure captured by the partition, not drawn-wheel specificity), OR clears dealt-wheel nulls without word-order nulls, OR Part 1 passes space-free Latin round-trip while Part 2 splits across nulls/scopes.
  - **`no` (`✖`):** Part 2 fails all evaluable nulls across `Currier_B`, `Currier_A`, and `f58rv` in both `ZL` and `IT` (and Part 1 fails space-free reversibility or fails on manuscript lines).

## 6. Startup Sanity Checks

1. Verify `Machine #14` lossless round-trip (`assert read(write(pt)) == pt` AND `assert read_joined(write_joined(pt)) == pt`) on `10,000` folded Caesar Latin letters (`5,000` words) plus `1,000` random 17-letter strings.
2. Verify `PAGE_SHUF` preserves exact per-page word multisets; `END_MATCH_SHUF` preserves exact per-position ending buckets (`-dy, -y, -n, -l, -r, oth`); `DEALT_MATCHED` & `DEALT_POOLED_MATCHED` preserve `knife.SPECIAL` and sign-count buckets.
3. Verify mutual information non-negativity (`I >= 0`) and exact match to naive contingency-table formula (`max_diff < 1e-12`).

## 7. Output Files

- `plan.md` — this blind pre-registration plan (committed before code).
- `machine14.py` — standalone reversible Working Machine #14 (`--write`, `--read`, `--read-joined`, `--demo`, `--audit`) + SVG generator.
- `machine14_diagram.svg` — clean static SVG diagram of `f57v`'s 4 discrete quadrants and a 5-word hand-traceable Latin example.
- `quadrant_carry_test.py` — Part 2 zero-parameter quadrant/beak-carry test script.
- `quadrant_carry_results.tsv` — full Part 2 results table (`PLANT_100`, `PLANT_50`, `ZL`, `IT` × `QUAD4`/`BEAK2` × `Currier_B`/`Currier_A`/`f58rv` × `4` nulls).
- `machine14_audit.tsv` — Part 1 Latin benchmark + `f58v` & Currier B audit table.
- `README.md` — pre-registered verdict by the letter first, worked hand-traceable example, tables, and honest limits.
