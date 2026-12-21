# Same-Ring Angular Stepping of 1-Substitution Rhyming Neighbors on Physical `f57v` (1 Nov Variant of `rym_stridani_prstencu`) (I633)

```toml
datum = "2026-12-21"
jmeno = "rhyme_same_ring_step"
rodina = "rhyme_radial"
co = "Partial physical f57v test of the 1 Nov same-ring variant of rym_stridani_prstencu (RemoteFox 1 Nov 2026; box.sources.wheel.glyphs + box.wheel.arcs): whether 1-substitution rhyming neighbors on the same line take differing contextual pieces (len >= 2) from the same output ring (r_1 == r_2 in {1, 3, 4}) separated by a constant directed angular step S in {1..359 deg} (Track 1 blind odd->even) or canonical quarter/half steps S in {+90, -90 [270], 180 deg} (Track 2, tol=10 & 5 deg), plus 1-substitution-only t->k vs k->t directional counts"
otazka = "Do 1-substitution rhyming neighbors on the same line take differing contextual pieces (len >= 2) from the same output ring {1, 3, 4} separated by a constant angular step (~90 deg, -90 deg, 180 deg, or any blind S* in 1..359 deg) more often than under 200x DEALT_MATCHED and NON_ADJ_SAME_PAGE, and do t->k adjacent rhymes outnumber k->t?"
mira = "Pre-registered H_same_ring_step: same_ring_density(S) >= 196/200 (Track 1 blind odd->even S*) or >= 198/200 (Track 2 canonical {+90, 270, 180 deg}) against both DEALT_MATCHED and NON_ADJ_SAME_PAGE in both ZL_B and IT_B (Currier A reported alongside), plus PAIR_ORDER_SWAP directional check and exact t->k vs k->t counts"
nula = "200x DEALT_MATCHED (whole-item circular shuffle per ring preserving exact item spans and drawn gaps), 200x NON_ADJ_SAME_PAGE (same per-page count of reading-order non-adjacent 1-sub rhymes), and 200x PAIR_ORDER_SWAP (random 0.5 swap of w_1 <-> w_2)"
kontrola = "Calibrated 50%-wheel / 50%-noise PLANT_SAME_RING_90 (+90+-10 deg same-ring pieces on {1,3,4}): passes primary pooled SAME_RING_134 200/200 on all nulls in Track 1 (blindly recovers S*=91 deg, 17.55% vs 9.84/9.43%) and Track 2 (S=+90 deg: 16.81% vs 7.81/7.15/11.31% at 10 deg, 12.22% at 5 deg; 200/200 on DEAL/NA/SWAP), and passes Track 2 on R1 alone (200/200); individual R3 and R4 (and Track 1 R1) miss the 196/200 DEAL gate due to smaller pool share -> marked not evaluable individually"
skript = "data/results/2026-12-21_rhyme_same_ring_step/rhyme_same_ring_step.py"
verdikt = "partly"
vysledek = "Partial test of the 1 Nov same-ring variant of rym_stridani_prstencu: the literal 1 Nov observation (single signs k -> t along Ring 4) is not evaluated here and Ring 4 alone is not evaluable (only 9 pairs in plant pool, DEAL 162/200; individual R3 also not evaluable); the contextual-piece form (len >= 2, pooled over rings 1, 3, 4, where PLANT_SAME_RING_90 blindly recovers S*=91 deg and passes 200/200 on all nulls, plus Track 2 R1 200/200) is refuted on both tracks on Currier B and A (Track 1 SAME_RING_134 ZL_B S*=262 deg 8.52% DEAL 16/200 NA 58/200, IT_B S*=39 deg 9.20% DEAL 58/200 NA 98/200; Track 2 +90/-90/180 deg DEAL 12-141/200, SWAP 79-121/200; R1 DEAL 148-180/200). Among 1-substitution rhyming pairs only (not general words containing t and k; cf. I249, I479), t->k vs k->t counts are balanced (24 vs 26 ZL_B, 22 vs 26 IT_B, 9 vs 10 ZL_A, 10 vs 9 IT_A)."
fakta = ["I633"]
skripty = ["data/results/2026-12-21_rhyme_same_ring_step/rhyme_same_ring_step.py"]
soubory = [
  "data/results/2026-12-21_rhyme_same_ring_step/plan.md",
  "data/results/2026-12-21_rhyme_same_ring_step/same_ring_track1.tsv",
  "data/results/2026-12-21_rhyme_same_ring_step/same_ring_track2.tsv",
]
data_v_gitu = true
vyplneno = true
```

Directly loads exact glyph-span angular intervals from `box.sources.wheel.glyphs(ring)` (`rings = 1, 3, 4`) and verifies interval math against `box.wheel.arcs`. Pre-registration: [plan.md](plan.md) (committed before code at `dcd2792d`, seed `20261221`, zero parameter deviations). `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication). Partial test of the **1 Nov same-ring variant** of `rym_stridani_prstencu` (contextual pieces `len >= 2` pooled over `{1, 3, 4}` plus 1-substitution-only `t → k` vs `k → t` counts).

## 1. Pre-Registered Verdicts — By the Letter First

Summary verdict (`verdikt = "partly"`): **the literal 1 Nov observation (single signs `k -> t` along Ring 4) is not evaluated here and Ring 4 alone is not evaluable; the contextual-piece form (`len >= 2`, pooled over rings 1, 3, 4) is refuted on both tracks.**

1. **Control gate (`PLANT_SAME_RING_90`, `50%` genuine `+90° ± 10°` same-ring `len >= 2` pieces / `50%` `ZL_B` non-adjacent noise):**
   - **Primary pooled `SAME_RING_134`:** **100% MET.**
     - Track 1 (`odd → even`): blindly recovers **`S* = 91°`** (within `1°` of `90°`) and passes **`200/200` `DEALT_MATCHED`** (`17.55%` vs `9.84%`) and **`200/200` `NON_ADJ_SAME_PAGE`** (`17.55%` vs `9.43%`).
     - Track 2 (`S = +90°`): passes **`200/200` on `DEALT_MATCHED`, `NON_ADJ_SAME_PAGE`, and `PAIR_ORDER_SWAP`** at both `tol = 10°` (`16.81%` vs `7.81 / 7.15 / 11.31%`) and `tol = 5°` (`12.22%` vs `5.06 / 4.53 / 8.20%`).
   - **Individual rings (`R1`, `R3`, `R4`):** `R1` passes Track 2 `200/200` on all three nulls (`15.96%` at `10°`, `10.84%` at `5°`), and misses Track 1 narrowly (`DEAL 195/200`, `NA 175/200` at `S* = 85°` → Track 1 `R1` marked `not evaluable`). Because the `+90° ± 10°` pool has only `51` pairs on `R3` and `9` on `R4` (vs `125` on `R1`), individual `R3` (Track 1 `138/179`, Track 2 `DEAL 192/200`) and `R4` (Track 1 `17/2`, Track 2 `DEAL 162/200`) miss the `196/200` `DEAL` gate and are marked **`not evaluable` individually** (for completeness, real `R4` gives only `0.96–1.36%` at `±90°`, `tol = 10°`, and `0.00%` at `tol = 5°`).
2. **Pre-registered `H_same_ring_step` verdict:** **CLEANLY REFUTED (`0` evaluated scopes pass on Track 1 or Track 2 in Currier B or Currier A).**
   - **Track 1 (`SAME_RING_134`, blind `odd → even` over `S ∈ {1..359°}`):** `ZL_B` (`S* = 262°`, `8.52%`, `DEAL 16/200`, `NA 58/200`; undirected `|S*| = 99°`, `DEAL 10/200`, `NA 54/200`), `IT_B` (`S* = 39°`, `9.20%`, `DEAL 58/200`, `NA 98/200`; undirected `|S*| = 100°`, `DEAL 75/200`, `NA 93/200`), `ZL_A` (`DEAL 60/200`, `NA 125/200`), `IT_A` (`DEAL 59/200`, `NA 114/200`).
   - **Track 2 (`SAME_RING_134` & `R1`, canonical `S ∈ {+90°, 270° [-90°], 180°}`):** Real Currier B beats `NON_ADJ_SAME_PAGE` (`197–200/200`) symmetrically at *both* `+90°` and `-90°` (`PAIR_ORDER_SWAP 79–121/200`, zero directionality), yet sits squarely inside `DEALT_MATCHED` (`SAME_RING_134 tol = 10°`: `+90°` `8.82%/8.80%` `DEAL 135–139/200`; `-90°` `8.91%/8.93%` `DEAL 139–141/200`; `180°` `4.69%/4.93%` `DEAL 12–13/200`; identical at `tol = 5°` `DEAL 134–157/200`; `R1` alone `DEAL 134–180/200`). Currier A also fails `DEALT_MATCHED` everywhere (`17–192/200`).
   - **1-substitution-only `t → k` vs `k → t` directional balance:** Restricted to adjacent 1-substitution rhyming pairs (`n = 48–50` in B, `19` in A; does NOT test the broader 1 Nov claim about arbitrary adjacent words containing `t` followed by words containing `k` — cf. `I249` on `ot- → ok-` [`361` vs `365.1`] and `I479` on `k`/`t` follow-up), counts are balanced: `ZL_B` `24 vs 26`, `IT_B` `22 vs 26`, `ZL_A` `9 vs 10`, `IT_A` `10 vs 9`.

## 2. Startup Sanity Checks

1. **Ring 4 `k` and `t` positions (`box.sources.wheel.glyphs(4)`):** `k` (`2` occurrences): bare `k@44.0°`, `sheky@237.4°`; `t` (`4` occurrences): bare `t@117.7°` (`+73.7°` clockwise from `k@44.0°`, matching `teorie.toml`'s `74°` note), `teodar@175.2°`, `otodal@205.8°`, `oteeody@251.3°`.
2. **O(1) prefix-sum step equivalence:** `add_step_interval` matched direct `box.wheel.arcs` `arc_dist` `100%` identically on `500` random arc pairs × `6` test angles (`0, 1, 90, 180, 270, 359°`).

## 3. Track 1 & Track 2 Tables (`same_ring_track1.tsv`, `same_ring_track2.tsv`, `200×` nulls)

### Track 1 — Blind Full-Circle `S*` (`odd → even`, `tol = 10°`, pooled `SAME_RING_134`)

| Corpus | `n_even` | Dir `S*` (`odd`) | `even` | `DEALT_MATCHED` | `NON_ADJ_PAGE` | Undir `|S*|` (`DEAL / NA`) | Status |
|---|---:|---:|---:|---|---|---|---|
| `ZL_B` | 120 | 262° | 8.52% | 16/200 (10.83%) | 58/200 (9.44%) | 99° (`10 / 54`) | **refuted** |
| `IT_B` | 116 | 39° | 9.20% | 58/200 (10.40%) | 98/200 (9.30%) | 100° (`75 / 93`) | **refuted** |
| `ZL_A` | 49 | 225° | 21.82% | 60/200 (24.02%) | 125/200 (19.75%) | 135° (`30 / 165`) | **refuted** |
| `IT_A` | 50 | 225° | 21.56% | 59/200 (23.87%) | 114/200 (20.75%) | 135° (`25 / 141`) | **refuted** |
| `PLANT_SR_90` | 134 | **91°** | **17.55%** | **200/200** (9.84%) | **200/200** (9.43%) | 85° (`174 / 178`) | control PASS |

### Track 2 — Canonical Steps (`+90°`, `-90° [270°]`, `180°`; `tol = 10°`, evaluated scopes `SAME_RING_134` & `R1`)

| Scope | Corpus | Step | `n` | Obs | `DEALT_MATCHED` | `NON_ADJ_PAGE` | `PAIR_ORDER_SWAP` |
|---|---|---:|---:|---:|---|---|---|
| `SAME_RING_134` | `ZL_B` | +90° / -90° / 180° | 246 | 8.82 / 8.91 / 4.69% | 135 / 139 / 12 (8.0–8.2%) | 197 / 200 / 17 | 98 / 102 / 120 |
| `SAME_RING_134` | `IT_B` | +90° / -90° / 180° | 243 | 8.80 / 8.93 / 4.93% | 139 / 141 / 13 (8.0–8.1%) | 198 / 200 / 24 | 79 / 121 / 133 |
| `SAME_RING_134` | `ZL_A` | +90° / -90° / 180° | 111 | 7.03 / 6.90 / 4.00% | 152 / 140 / 24 (7.8–8.5%) | 181 / 199 / 4 | 116 / 84 / 0 |
| `SAME_RING_134` | `IT_A` | +90° / -90° / 180° | 115 | 7.57 / 6.84 / 3.70% | 166 / 146 / 17 (7.8–8.5%) | 188 / 198 / 1 | 149 / 51 / 0 |
| `SAME_RING_134` | `PLANT_SR_90` | **+90°** / -90° / 180° | 277 | **16.81** / 5.79 / 5.40% | **200** / 8 / 10 (7.8%) | **200** / 10 / 92 | **200** / 0 / 99 |
| `R1` | `ZL_B` / `IT_B` | +90° / -90° | 206 / 209 | 8.91–8.55 / 10.30–10.10% | 160–148 / 180–176 (7.5%) | 191–186 / 200–200 | 28–17 / 172–183 |
| `R1` | `PLANT_SR_90` | **+90°** | 243 | **15.96%** | **200/200** (7.33%) | **200/200** (7.58%) | **200/200** (10.99%) |

*(Notice the exact parallel with `I632` Track B: real Currier B adjacent rhymes beat `NON_ADJ_SAME_PAGE` `197–200/200` symmetrically at both `+90°` and `-90°` [`SWAP 79–121/200`], yet sit inside `DEALT_MATCHED` [`135–141/200`] — showing that adjacent rhymes differ from non-adjacent pairs in ways that hold equally on dealt rings rather than being specific to `f57v`'s `90°` item spacing.)*

## 4. Limits & Uncovered Scope

- **Scope vs. literal 1 Nov observation:** The literal 1 Nov observation in `teorie.toml` (*"on row 4 `k -> t` is about 90°"*, referring to single signs `k@44°` and `t@118°` on Ring 4) is not evaluated here (consistent with `I632`'s single-sign wall, isolated single-letter stepping without `len >= 2` context was not tested), and Ring 4 alone is not evaluable (`PLANT_SAME_RING_90` drew only `9` pairs from `R4`, missing `DEALT_MATCHED` at `162/200`; real `R4` gives `0.96–1.36%` at `±90°`, `tol = 10°`, and `0.00%` at `tol = 5°`). Individual `R3` (and Track 1 `R1`) also missed the `196/200` `DEAL` gate under the pooled plant (`not evaluable` individually).
- Directly refutes the contextual-piece (`len >= 2`) same-ring stepping form pooled across `{1, 3, 4}` (Track 1 and Track 2) and on `R1` alone (Track 2).
- The `t → k` vs `k → t` balance (`24 vs 26` / `22 vs 26`) covers **1-substitution rhyming pairs only** (`n = 48–50` in B), not the broader 1 Nov remark about arbitrary adjacent words containing `t` followed by a word containing `k` (cf. `I249` `ot- → ok-` `361` vs `365.1`, and `I479`). Insertion/deletion rhymes and multi-word stepping remain outside scope.
