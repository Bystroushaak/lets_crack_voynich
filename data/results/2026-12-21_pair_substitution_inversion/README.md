# I644: Pair-Level Substitution Inversion on Physical `f57v` (`inverze_substituci`)

```toml
code = "I644"
date = "2026-12-21"
verdict = "partly"
theory = "inverze_substituci"
script = "data/results/2026-12-21_pair_substitution_inversion/pair_substitution_inversion.py"
plan = "data/results/2026-12-21_pair_substitution_inversion/plan.md"
input = "box.sources.wheel.glyphs (Rings 1, 3, 4: 118 items, 150 written 2-unit pairs), box.sources.pages (zl & it, all non-f57v loci P/L/C/R, CANON alphabet)"
output = "hole_enrichment_results.tsv, pair_inversion_results.tsv, pair_inversion_contexts.tsv, hidden_spaces_results.tsv, pair_inversion_f57v.svg"
nulls = "200x BOOK_TYPE_SAMPLE & 200x WHEEL_UNIT_SHUF (Part 1); 200x ORDINARY_WHEEL_CTRL, 200x BOOK_PAIR_CTRL, 200x PAIR_LABEL_PERM (Part 2); 200x WHEEL_UNIT_SHUF (Part 3)"
control = "Purely synthetic controls: PLANT_HOLE_100/50 (Part 1: 200/200 vs BOOK_TYPE_SAMPLE), PLANT_SPACE_100/50 (Part 3: 200/200 vs WHEEL_UNIT_SHUF), PLANT_SUB_100/50 (Part 2: fails gate -> Part 2 marked not evaluable; confirmed by post-hoc 5-disjoint-pair check); 3/3 startup sanity checks passed 100%"
metrics = "MEAN_LOG_OE, HOLE_FRAC_025 (Part 1); MEAN_TOP1_SHARE, STABLE_70_FRAC, CROSS_ITEM_CONSIST (Part 2); MEAN_LOG_CR_RATIO, SEAM_DOM_FRAC (Part 3)"
threshold = "PLANT_100 >= 196/200 on primary nulls (evaluability gate); real >= 196/200 in both ZL and IT"
seed = 20261221
transcription = "ZL & IT (two transcriptions of the same sites: transcription independence, not independent replication)"
limits = "Tests one reading of inverze_substituci: adjacent written 2-unit canonical pairs inside physical f57v R1/R3/R4 items (excl. unwritten v, x, @169..@172 from I195). Does NOT test the reading in remotefox/remotefox_analyza_kola.md where standalone mark pairs (o d, s y, l m, f o, a r, v r, o k, l o) are the rules and adjacent missing wheel words are pre-substitution forms (standalone marks do not enter any measure here). Part 2 (L+XY+R -> L+Z+R frame inversion) is structurally not evaluable because rare/OOV wheel items' frames L_R are swamped by frequent ordinary book words even under a 100% deterministic pair rewrite; does not test non-contiguous rules, len>=3 rewrites, or state-switched multi-output rules"
note = "Nothing passes (0 primary hypotheses pass); stav ⚠ (partly) is because Part 2's L_R frame-inversion control lacks power (not evaluable), NOT because any part of inverze_substituci holds. Part 1 (our derived test) finds suppressed 2-unit pairs are not enriched on f57v (10.0% vs 13.0-13.1%); Part 3 (our alternative cross-space reading, cf. I192, I328) fails (log_cr -0.30/-0.79 vs WU +1.12/+0.91, 0/200)"
```

## 1. Question, Attribution & Pre-registration

This experiment tests **one specific reading** of RemoteFox's `inverze_substituci` thesis from `remotefox/remotefox_analyza_kola.md` (*"Substitution rules as an inversion: what was replaced is not in the text"*, 11 Oct 2026):

- **Verbatim source quote (`remotefox/remotefox_analyza_kola.md`, 11 Oct 2026):** *"We have those substitution rules wrong, that other thread was again looking for a generator. It looked for what is in the text, we are looking for the inversion. What was substituted is therefore no longer in the text. And they are pairs, never one sign."* (Theory registry note in `docs/teorie/teorie.toml`: *"A hole in the book determines the side of a pair = narrows the key."*)
- **What is tested here vs. what is NOT tested:**
  - **Tested here:** contiguous written 2-unit canonical pairs `(X, Y)` inside individual items of physical `f57v` Rings `1, 3, 4` (`box.sources.wheel.glyphs`, `118` items, `150` written 2-unit pairs in `CANON`, excluding unwritten `v, x, @169..@172` already examined in `I195`), evaluated against all non-`f57v` loci of `ZL` (`8,142` types / `38,828` tokens) and `IT` (`8,020` types / `37,725` tokens) via `box.sources.pages`.
  - **NOT tested here:** on `remotefox/remotefox_analyza_kola.md`, "pairs" refers to pairs of standalone marks on the wheel (`o d`, `s y`, `l m`, `f o`, `a r`, `v r`, `o k`, `l o`: *"the pair `f o` belongs to it entirely, and the question is what the book writes in its place"*) alongside adjacent missing wheel words (`soefchees`, `defo`, `rkedam`, `okeeod`, `dkedar`, `aros`, `deeodal`, plus `d`/`r` before a gallows). Standalone wheel marks do **not** enter any measurement in `I644`, so that reading remains untested.
  - Note also that **Part 1** (enrichment of suppressed 2-unit pairs inside wheel items) is our derived prediction, and **Part 3** (cross-space seam reading `XY -> X <space> Y`) is our alternative reading, not RemoteFox's thesis.

All three parts, nulls, and calibrated controls were pre-registered in `plan.md` (`@ d23d5045`) before writing any code (quote corrected after review with zero parameter changes). Visual overview: [`pair_inversion_f57v.svg`](pair_inversion_f57v.svg).

---

## 2. Pre-registered Verdict (By the Letter of `plan.md`)

**Nothing passes (`0` primary hypotheses pass). Overall verdict `partly` (`⚠`) is assigned strictly because Part 2's wheel-context frame-inversion test (`L + XY + R -> L + Z + R`) is structurally `not evaluable` under its planted controls, NOT because any part of `inverze_substituci` holds:**

1. **Part 1 — Are book-suppressed 2-unit pairs enriched on physical `f57v`? (`WHEEL_HOLE_ENRICHMENT`, our derived test): `✖` (`not enriched`, `200/200` control power).**
   - Both `PLANT_HOLE_100` (`50%` injected items) and `PLANT_HOLE_50` (`25%`) pass **`200/200`** against `BOOK_TYPE_SAMPLE` on `MEAN_LOG_OE` (`-1.379` / `-0.835` vs `+0.184`) and `HOLE_FRAC_025` (`36.2%` / `26.3%` vs `13.0%`).
   - On physical `f57v` (`150` written 2-unit pairs on `R1, R3, R4`), book-suppressed 2-unit pairs (`OE < 0.25`) are **not enriched**: `HOLE_FRAC_025 = 10.0%` (`15/150`) vs `13.0%` `ZL` (`w = 28/200`) and `13.1%` `IT` (`w = 23/200`), and `50.8%` for `WHEEL_UNIT_SHUF`. Mean `log2(OE)` is higher than uniformly sampled book types (`+0.530` `ZL` [`BT +0.193`, `w_low = 3/200`], `+0.545` `IT` [`BT +0.162`, `w_low = 0/200`]; weaker on halves: `ZL_ODD 15/200`, `ZL_EVEN 18/200`); an unmeasured possible cause is that `BOOK_TYPE_SAMPLE` draws unique types uniformly (weighting rare shapes heavily), so wheel items resembling common book words appear more cohesive already by frequency.
2. **Part 2 — Direct Pair-Substitution Inversion (`L + XY + R -> L + Z + R`, `PAIR_SUB_INVERSION`): `not evaluable` (structural power wall diagnosed).**
   - The pre-registered end-to-end 8-pair rewrite control `PLANT_SUB_100` missed `196/200` (`len >= 4`: `top1 = 0.397` [`ORD 32/200`, `BK 27/200`], `s70 = 0.118` [`181/36`], `cons = 0.257` [`PRM 165/200`]).
   - **Structural diagnosis (post-hoc 5-disjoint-pair check `k+al, d+ar, ch+e, sh+e, t+y`):** Even with zero overlap between rewritten pairs, `100%` deterministic rewriting STILL fails the gate (`len >= 4`: `nh = 16/23`, `top1 = 0.347` [`ORD 96`, `BK 6`], `s70 = 0.125` [`ORD 160`, `BK 35`], `cons = 0.187` [`PRM 91`]), because rare/OOV wheel items yield too few rewritten tokens inside short `L _ R` frames to outvote frequent unrelated book words (e.g. `daiin 847×`, `qoky 146×`, `oky 104×`, `keey 56×`, `kedy 47×`).
   - **Descriptive record for the words from RemoteFox's own list (explicitly `not evaluable`, no interpretation):** Our `11` hole contexts (`len >= 4`) lie inside `9` wheel items, `6` of which appear in RemoteFox's list (`soefchees`, `defo`, `rkedam`, `dkedar`, `deeodal`, `dkals`). In `ZL` (`pair_inversion_contexts.tsv`): `rkedam` (`_edam`) has `ch:6, ot:4, ok:3` of `23` (`top1 = 0.261`); `dkedar` (`_edar`) has `ch:34, ot:13, pch:11` of `113` (`0.301`); `deeodal` (`_eodal`) has `ch:7, ot:6, sh:4` of `34` (`0.206`); `dkals` (`_als`) has `d:9, Ø:5` of `25` (`0.360`); `soefchees` (`0`) and `defo` (`2`) have `< 5` tokens. Across all `8` (`ZL`) / `9` (`IT`) eligible contexts, there is no steady replacement (`top1` `0.21–0.36` on those items; `0/8` `ZL` and `1/9` `IT` [`soeos->sos`, `7/9`] at `>= 70%`; `top1` `0.327` `ZL` / `0.373` `IT`, nothing above `BOOK_PAIR_CTRL` `12/57`; note unmeasured: `ch, ot, ok` are likely simply the commonest openings before `e`), and the single repeated hole pair `d+k` (`dkals`/`dkedar`) disagrees (`d:9` vs `ch:34`, `cos 0.196/0.243`).
3. **Part 3 — Cross-Space Seam Reading of Wheel Holes (`XY -> X <space> Y`, our alternative reading; cf. `I192`, `I328`): `✖` (`fails`, `200/200` control power).**
   - Both `PLANT_SPACE_100` and `PLANT_SPACE_50` pass **`200/200`** against `WHEEL_UNIT_SHUF` on `MEAN_LOG_CR_RATIO` (`+3.51 / +3.49` vs `+2.10 / +2.04`) and `SEAM_DOM_FRAC` (`63.0% / 60.0%` vs `45.0% / 45.4%`).
   - Real `f57v`'s `15` written holes **fail** (`SEAM_DOM_FRAC 40.0%` vs `38.9–39.2%`, `w = 124/111`) and sit below all `200` unit-shuffled wheels on `MEAN_LOG_CR_RATIO` (`ZL -0.297` vs `WU +1.121`, `IT -0.792` vs `+0.910`, `0/200` both; `ZL_ODD -0.592`, `ZL_EVEN -0.593`). An unmeasured natural explanation for `0/200` below null is that holes created in randomly unit-shuffled wheels are arbitrary pairings of common word endings and word openings, which occur frequently across spaces.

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

- **Reading scope (`remotefox/remotefox_analyza_kola.md` vs. `I644`):** `I644` tests only contiguous written 2-unit pairs inside `R1/R3/R4` items (excluding unwritten `v, x, @169..@172` already in `I195`). It does **not** test the reading on RemoteFox's 11 Oct page in which standalone mark pairs (`o d, s y, l m, f o, a r, v r, o k, l o`) are the substitution rules and adjacent missing wheel words are pre-substitution forms; standalone marks do not enter any measure here.
- **Structural power wall in Part 2 (`not evaluable`):** Wheel-item frame lookup (`L + Z + R`) lacks power even against a `100%` deterministic pair rewrite (pre-registered 8-pair plant and post-hoc 5-disjoint-pair check), because rare/OOV wheel items produce too few rewritten tokens inside `L _ R` to outvote common manuscript neighbors.
- **Null interpretation notes (unmeasured):** In Part 1, uniform sampling over unique book types (`BOOK_TYPE_SAMPLE`) over-weights rare shapes compared to frequency-weighted words, which can make wheel items appear more cohesive (`w_low 3/0`; weaker on halves `15/18`). In Part 3 (`0/200` below `WHEEL_UNIT_SHUF`), random unit-shuffled holes pair common endings with common openings that naturally occur across spaces.
- **Further exclusions & transcription independence:** Does not test non-contiguous rules, length-3+ rewrites, or state-switched multi-output rules. `ZL` and `IT` are two transcriptions of the same sites (not independent replication).
