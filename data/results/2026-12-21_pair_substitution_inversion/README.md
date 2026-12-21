# I644: Pair-Level Substitution Inversion on Physical `f57v` (`inverze_substituci`)

```toml
kod = "I644"
datum = "2026-12-21"
verdikt = "partly"
teorie = "inverze_substituci"
skript = "data/results/2026-12-21_pair_substitution_inversion/pair_substitution_inversion.py"
plan = "data/results/2026-12-21_pair_substitution_inversion/plan.md"
vstup = "box.sources.wheel.glyphs (Rings 1, 3, 4: 118 items, 150 written 2-unit pairs), box.sources.pages (zl & it, all non-f57v loci P/L/C/R, CANON alphabet)"
vystup = "hole_enrichment_results.tsv, pair_inversion_results.tsv, pair_inversion_contexts.tsv, hidden_spaces_results.tsv, pair_inversion_f57v.svg"
nuly = "200x BOOK_TYPE_SAMPLE & 200x WHEEL_UNIT_SHUF (Part 1); 200x ORDINARY_WHEEL_CTRL, 200x BOOK_PAIR_CTRL, 200x PAIR_LABEL_PERM (Part 2); 200x WHEEL_UNIT_SHUF (Part 3)"
kontrola = "Purely synthetic controls: PLANT_HOLE_100/50 (Part 1: 200/200 vs BOOK_TYPE_SAMPLE), PLANT_SPACE_100/50 (Part 3: 200/200 vs WHEEL_UNIT_SHUF), PLANT_SUB_100/50 (Part 2: fails gate -> Part 2 marked not evaluable; confirmed by post-hoc 5-disjoint-pair check); 3/3 startup sanity checks passed 100%"
metriky = "MEAN_LOG_OE, HOLE_FRAC_025 (Part 1); MEAN_TOP1_SHARE, STABLE_70_FRAC, CROSS_ITEM_CONSIST (Part 2); MEAN_LOG_CR_RATIO, SEAM_DOM_FRAC (Part 3)"
prah = "PLANT_100 >= 196/200 on primary nulls (evaluability gate); real >= 196/200 in both ZL and IT"
seed = 20261221
prepis = "ZL & IT (two transcriptions of the same sites: transcription independence, not independent replication)"
meze = "Tests 2-unit canonical pairs inside physical f57v R1/R3/R4 items (excl. unwritten v, x, @169..@172 already tested in I195). Part 2 (L+XY+R -> L+Z+R frame inversion) is structurally not evaluable because rare/OOV wheel items' frames L_R are swamped by much more frequent ordinary book words even under a 100% deterministic pair rewrite; does not test non-contiguous rules, len>=3 rewrites, or state-switched multi-output rules"
poznamka = "Nothing passes (0 primary hypotheses pass); stav ⚠ (partly) is because Part 2's L_R frame-inversion control lacks power (not evaluable), NOT because any part of inverze_substituci holds. Both evaluable parts fail cleanly: Part 1 shows f57v has FEWER suppressed 2-unit pairs than random book types of the same length (10.0% vs 13.0-13.1%, logOE +0.53/+0.55 vs +0.19/+0.16), and Part 3 shows wheel holes are not cross-space seams (log_cr -0.30/-0.79 vs WU +1.12/+0.91, 0/200)"
```

## 1. Question & Pre-registration

This experiment tests the **pair form** of RemoteFox's `inverze_substituci` theory (11 Oct 2026: *"what was substituted is no longer in the text, and they are pairs"*; *"a hole in the book determines the side of a pair = narrows the key"*), addressing the explicit gap left by `I194` (which tested single-sign substitutions `X -> Y` under the pre-7-Nov alphabet, without `IT` and without planted controls).

All three parts, nulls, and calibrated controls were pre-registered in `plan.md` (`@ d23d5045`) before writing any code, directly using physical `f57v` Rings `1, 3, 4` (`box.sources.wheel.glyphs`, `118` items, `150` written 2-unit pairs in the current `CANON` alphabet) and all non-`f57v` loci of `ZL` (`8,142` types / `38,828` tokens) and `IT` (`8,020` types / `37,725` tokens) via `box.sources.pages`.

Visual overview of all three parts: [`pair_inversion_f57v.svg`](pair_inversion_f57v.svg).

---

## 2. Pre-registered Verdict (By the Letter of `plan.md`)

**Nothing passes (`0` primary hypotheses pass). Overall verdict `partly` (`⚠`) is assigned strictly because Part 2's wheel-context frame-inversion test (`L + XY + R -> L + Z + R`) is structurally `not evaluable` under its planted controls, NOT because any part of `inverze_substituci` holds:**

1. **Part 1 — Are book-suppressed 2-unit pairs enriched on physical `f57v`? (`WHEEL_HOLE_ENRICHMENT`): `✖` (cleanly refuted with `200/200` control power; goes in the opposite direction).**
   - Both `PLANT_HOLE_100` (`50%` injected items) and `PLANT_HOLE_50` (`25%`) pass **`200/200`** against `BOOK_TYPE_SAMPLE` on `MEAN_LOG_OE` (`-1.379` / `-0.835` vs `+0.184`) and `HOLE_FRAC_025` (`36.2%` / `26.3%` vs `13.0%`).
   - Real `f57v` (`150` written 2-unit pairs on `R1, R3, R4`) has **fewer** book-suppressed pairs than random manuscript word types of the same length (`HOLE_FRAC_025 = 10.0%` [`15/150`] vs `13.0%` `ZL` [`w = 28/200`] and `13.1%` `IT` [`w = 23/200`]) and **higher** within-word bigram cohesion (`MEAN_LOG_OE = +0.530` `ZL` [`BT +0.193`, `w_low = 3/200`] and `+0.545` `IT` [`BT +0.162`, `w_low = 0/200`]; `ZL_ODD +0.525`, `ZL_EVEN +0.527`). Against `WHEEL_UNIT_SHUF` (random juxtapositions of the wheel's own units: `50.8%` holes, `logOE = -2.34`), `f57v` is far more book-like (`0/200`).
2. **Part 2 — Direct Pair-Substitution Inversion (`L + XY + R -> L + Z + R`, `PAIR_SUB_INVERSION`): `not evaluable` (structural power wall diagnosed).**
   - The pre-registered end-to-end 8-pair rewrite control `PLANT_SUB_100` (`100%` deterministic rewrite of `8` frequent wheel pairs in `ZL`) missed the `196/200` evaluability gate (`len >= 4`: `top1 = 0.397` [`ORD 32/200`, `BK 27/200`], `s70 = 0.118` [`181/36`], `cons = 0.257` [`PRM 165/200`]).
   - **Structural diagnosis (post-hoc check with 5 completely non-overlapping wheel pairs `k+al, d+ar, ch+e, sh+e, t+y`):** Even with zero overlap between rewritten pairs, `100%` deterministic rewriting STILL misses the gate (`len >= 4`: `nh = 16/23`, `top1 = 0.347` [`ORD 96`, `BK 6`], `s70 = 0.125` [`ORD 160`, `BK 35`], `cons = 0.187` [`PRM 91`]). The reason is concrete and instructive: individual wheel items (`dkals`, `ofchey`, `chedaiin`, `kedar`, `teodar`, `sheky`) are rare or absent in the book, so their rewritten tokens `L + Z* + R` are swamped inside the short frame `L _ R` by far more frequent unrelated manuscript words (e.g., `daiin` `847×` swamps rewritten `chedaiin`; `qoky 146×` and `oky 104×` swamp rewritten `sheky`; `keey 56×` and `kedy 47×` swamp rewritten `kedar`). Thus **wheel-item `L _ R` frame lookup cannot reliably invert a pair substitution even if a 100% deterministic rule existed**.
   - **Descriptive real `f57v` record (`pair_inversion_contexts.tsv`):** On real `f57v` (`len >= 4`), only `11` written hole contexts (`OE < 0.25`) exist in total, of which `8` (`ZL`) / `9` (`IT`) have `>= 5` replacement tokens (`0/8 = 0.0%` reach `>= 70%` top-1 share in `ZL`, `1/9 = 11.1%` in `IT` [`soeos -> sos`, `7/9`]; `top1 = 0.327` `ZL` [`ORD 153`, `BK 12`], `0.373` `IT` [`ORD 197`, `BK 57`]). Only `1` hole pair (`d+k`, in `dkals` and `dkedar`) repeats across `>= 2` eligible `len >= 4` items, and its top replacements disagree (`d:9` in `dkals` vs `ch:34` in `dkedar`, `cos = 0.196` `ZL` [`PRM 78/200`], `0.243` `IT` [`105/200`]; on `len >= 3`, `rep = 2`, `cos = 0.092/0.112` [`14/38`]).
3. **Part 3 — Hidden Word-Boundary / Cross-Space Seam Reading (`XY -> X <space> Y`, `WHEEL_HIDDEN_SPACES`): `✖` (cleanly refuted with `200/200` control power).**
   - Both `PLANT_SPACE_100` (`100%` concatenated adjacent manuscript words on `len >= 4`) and `PLANT_SPACE_50` (`50%`) pass **`200/200`** against `WHEEL_UNIT_SHUF` on both `MEAN_LOG_CR_RATIO` (`+3.51 / +3.49` vs `+2.10 / +2.04`) and `SEAM_DOM_FRAC` (`63.0% / 60.0%` vs `45.0% / 45.4%`).
   - Real `f57v`'s `15` written holes sit **below** `200/200` unit-shuffled wheels on `MEAN_LOG_CR_RATIO` (`ZL -0.297` vs `WU +1.121` [`0/200`]; `IT -0.792` vs `+0.910` [`0/200`]; `ZL_ODD -0.592`, `ZL_EVEN -0.593`) and at the random median on `SEAM_DOM_FRAC` (`40.0%` vs `38.9–39.2%`, `w = 124/111`): while individual items such as `dydas` (`y+d`) and `karody`/`aros`/`daro` (`ar+o`) align with frequent cross-space seams, the set of wheel holes as a whole is not cross-space dominated.

---

## 3. Startup Sanity Checks (100% Passed)

1. **Physical `f57v` inventory (`box.sources.wheel.glyphs`):** Verified `118` items on `R1, R3, R4` (`55` `len >= 2`, `44` `len >= 3`, `30` `len >= 4`; `141` pair contexts in `len >= 3`, `113` in `len >= 4`) and zero `f57v` tokens in the manuscript corpora.
2. **Replacement lookup exactness:** Indexed `L + Z + R` (`|Z| in {0, 1, 2}`) lookup matched brute-force scans over all `8,142` `ZL` types across `50` wheel contexts with `0` mismatches.
3. **Null structural invariance:** Verified exact preservation of item length histograms in `BOOK_TYPE_SAMPLE` and exact wheel unit multiset + item lengths in `WHEEL_UNIT_SHUF`.

---

## 4. Detailed Results

### 4.1 Part 1 — Wheel Hole Enrichment (`hole_enrichment_results.tsv`, `200× BT / WU`)

| Source | `n_pairs` | `MEAN_LOG_OE` (`BT` mean, `w_low`) | `WU` mean (`w_low`) | `HOLE_FRAC_025` (`BT` mean, `w_hi`) | `WU` mean (`w_hi`) |
|---|---:|---:|---:|---:|---:|
| `PLANT_HOLE_100` | 152 | `-1.379` (`+0.184`, **200**) | `-2.694` (0) | `36.2%` (`13.0%`, **200**) | `55.4%` (0) |
| `PLANT_HOLE_50` | 152 | `-0.835` (`+0.188`, **200**) | `-2.811` (0) | `26.3%` (`12.9%`, **200**) | `56.2%` (0) |
| **`ZL_FULL`** | 150 | **`+0.530`** (`+0.193`, **3**) | `-2.339` (0) | **`10.0%`** (`13.0%`, **28**) | `50.8%` (0) |
| **`IT_FULL`** | 150 | **`+0.545`** (`+0.162`, **0**) | `-2.302` (0) | **`10.0%`** (`13.1%`, **23**) | `49.4%` (0) |
| `ZL_ODD` / `ZL_EVEN` | 150 | `+0.525` / `+0.527` (15 / 18) | `-2.328` / `-2.324` | `10.0%` / `10.7%` (68 / 82) | `50.5%` / `51.4%` |

### 4.2 Part 2 — Pair-Substitution Inversion (`pair_inversion_results.tsv`, **not evaluable** under `PLANT_SUB_100`)

| `min_len` | Source | `n_hole` (`all`, `rep`) | `top1` (`ORD`, `BK` `w`) | `s70` (`ORD`, `BK` `w`) | `cross_cons` (`PRM` `w`) |
|---:|---|---:|---:|---:|---:|
| 4 | `PLANT_SUB_100` | 17 (51, 4) | `0.397` (32*, 27*) | `0.118` (181*, 36*) | `0.257` (165*) |
| 4 | `PLANT_SUB_50` | 10 (15, 3) | `0.416` (188*, 48*) | `0.200` (193*, 77*) | `0.323` (170*) |
| 4 | **`ZL_FULL`** | 8 (11, 1) | `0.327` (153, 12) | `0.000` (0, 0) | `0.196` (78) |
| 4 | **`IT_FULL`** | 9 (11, 1) | `0.373` (197, 57) | `0.111` (150, 69) | `0.243` (105) |
| 3 | `PLANT_SUB_100` | 27 (61, 7) | `0.344` (34*, 13*) | `0.111` (198, 67*) | `0.407` (188*) |
| 3 | **`ZL_FULL`** | 12 (15, 2) | `0.321` (161, 41) | `0.000` (0, 0) | `0.092` (14) |
| 3 | **`IT_FULL`** | 13 (15, 2) | `0.348` (192, 69) | `0.077` (124, 57) | `0.112` (38) |

(`*` = `PLANT_SUB_100` missed `196/200` -> Part 2 `not evaluable`.)

### 4.3 Part 3 — Cross-Space Seam Reading of Wheel Holes (`hidden_spaces_results.tsv`, `200× WHEEL_UNIT_SHUF`)

| Source | `n_holes` | `MEAN_LOG_CR_RATIO` (`WU` mean, `w`) | `SEAM_DOM_FRAC` (`WU` mean, `w`) |
|---|---:|---:|---:|
| `PLANT_SPACE_100` | 27 | `+3.512` (`+2.100`, **200/200**) | `63.0%` (`45.0%`, **200/200**) |
| `PLANT_SPACE_50` | 15 | `+3.487` (`+2.038`, **200/200**) | `60.0%` (`45.4%`, **200/200**) |
| **`ZL_FULL`** | 15 | **`-0.297`** (`+1.121`, **0/200**) | `40.0%` (`38.9%`, 124/200) |
| **`IT_FULL`** | 15 | **`-0.792`** (`+0.910`, **0/200**) | `40.0%` (`39.2%`, 111/200) |
| `ZL_ODD` / `ZL_EVEN` | 15 / 16 | `-0.592` / `-0.593` (**0 / 0**) | `40.0%` / `31.2%` (182 / 132) |

---

## 5. Honest Limits

- **Structural power wall in Part 2 (`not evaluable`):** Wheel-item frame lookup (`L + Z + R`) lacks power even against a `100%` deterministic pair rewrite (both in the pre-registered 8-pair plant and a post-hoc 5-disjoint-pair check), because rare/OOV wheel items produce too few rewritten tokens inside `L _ R` to outvote common manuscript neighbors. Testing pair-level substitution directly would therefore require a corpus-level model (not conditioned on rare wheel-item frames) — though Part 1 already shows `f57v` items are *depleted*, not enriched, in book-suppressed 2-unit pairs (`10.0%` vs `13.0–13.1%`).
- **Scope:** Covers adjacent written 2-unit canonical pairs inside physical `f57v` `R1, R3, R4` items (excluding unwritten `v`, `x`, `@169..@172` already examined in `I195`). Does not test non-contiguous substitutions, length-3+ rewrites, or state-switched multi-output rules.
- **Transcription independence:** `ZL` and `IT` are two transcriptions of the same sites (not independent replication).
