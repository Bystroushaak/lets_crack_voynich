# Coarse `12|34` Two-Disc Composition (`box.wheel`) and Half-Word Boundary Shift Invariance (I608)

```toml
datum = "2026-12-20"
jmeno = "shift_and_wheel_1234"
rodina = "neon"
co = "Test coarse +-15 degree two-disc 12|34 piece composition (with a positive planted control) and Ring-3 proximity on box.wheel.Wheel(discs='12|34') alongside the physical f57v piece-inventory check, and benchmark half-word boundary shifts (H[i]|T[i] -> T[i].H[i+1]) across ZL, IT, ZL∩IT (both HEAD_RE and identical 1-char splits), six natural languages, column-position and lag+2 controls, alternating H->T->H Markov chains, and continuous vs word-aligned planted Latin controls."
otazka = "Does coarse (+-15 deg) two-disc 12|34 piece composition on f57v beat ring-item permutations and column shuffles (with power verified on planted 12|34 compositions), and how does Voynich compare against six natural languages and continuous/word-aligned plants under half-word boundary shifts?"
mira = "Part A: Ring-3 d<=2 proximity vs 200 within-page manuscript shuffles; box.wheel minimal piece counts and key chunk inventory; best 10-deg bin (+-15 deg) 2-piece coverage and adjacent bin sharing vs 100 ring-item angle permutations and 100 within-page column-position shuffles (plus positive planted 12|34 and R1|R3 controls). Part B: vocabulary growth (dTypes%), entropy shift dH = I(H_i;T_i) - I(T_i;H_{i+1}) on matched marginals, top50% growth, rare (3-10x) same-page burstiness, top-200 adjacent MI retention, 100 within-page column-position shuffles, and matched-slot lag+1 vs lag+2 shifted tokens."
nula = "Part A: 200 within-page manuscript word shuffles (Ring-3 proximity), 100 ring-item angle permutations per disc mode (note: permutes items of arbitrary length, unlike the length-matched box.wheel.dealt_items null in 2026-11-08_four_discs and 2026-11-09_fewer_discs), 100 within-page exact-column-position shuffles, and planted coarse 12|34 and R1|R3 2-piece controls. Part B: six natural languages under 1-char (21-26 heads) and onset splits compared against both HEAD_RE and identical 1-char Voynich splits, 100 within-page column-position shuffles, matched-slot lag+2 shifted pairs T[i]|H[i+2], global and page-local alternating H->T->H Markov chains, and 100% round-trip continuous vs word-aligned planted Latin controls."
kontrola = "Both transcriptions (ZL, IT), firm agreed lines (ZL∩IT), Currier B and A separately, raw and excluding adjacent exact repeats (w[i]!=w[i+1]), positive planted coarse 12|34 and R1|R3 controls (both 100/100 against ring permutations and column shuffles), and 100% round-trip planted Latin (40,000/40,000 letters across 21x21 prefix-free pairs). Limits: (1) Part A tests whole-book 2-piece concatenation under +-15 deg windows (consistent with the canon that benches ckh/cth sit outside the wheel, I137/I138, and not contradicting the single-line f66r.5 example I290); ring permutations mix arbitrary item lengths rather than length-matched box.wheel.dealt_items. (2) Part B dH = I(H_i;T_i) - I(T_i;H_{i+1}) measures the balance between within-word and cross-space seam coupling (I90, I145, I606); under an identical 1-char split Voynich narrows toward Czech/Catalan (dTypes +39-45%, dH +1.10-1.25 b), while the stronger drop (+16-27%, +0.36-0.53 b) depends on the Voynich HEAD_RE split. (3) Part B places Voynich between continuous (+0.3%/+5%) and word-aligned (+100%) plants (closer to continuous and matched by alternating H->T->H chains), without deciding whether spaces are mechanical pen-lifts or identifying plaintext language."
skript = "data/results/2026-12-20_shift_and_wheel_1234/shift_and_wheel_1234.py"
verdikt = "partial"
vysledek = "Part A refutes whole-book coarse +-15 deg 12|34 two-disc 2-piece composition with power verified on planted 12|34 and R1|R3 texts (planted 100/100 on both best-bin and adjacent sharing; real Voynich best-bin beats 28-61/100 ring permutations on 12|34 and 11-28/100 on R1|R3; adjacent sharing beats 11-44/100 ring permutations and 9-55/100 column shuffles in B; does not contradict the single-line I290 example), shows Ring-3 circular proximity is a ring-cluster artifact (0/200 to 70/200 vs within-page manuscript shuffles in ZL/IT ALL and B), and confirms zero contiguous f57v front pieces for edy (4034x), eedy (1183x), ain (1389x), and consistent with the canon (I137/I138) ckh (530x) and cth (320x). Part B shows that under HEAD_RE Voynich (no adjacent repeats) gives dTypes +24.2%/+25.1% B (+17.4%/+16.7% A), dH = I(H;T)-I(T;H_next) = +0.52-0.53 b B (+0.36-0.38 b A), and 93.6-96.7% adjMI retention (beating 100/100 column shuffles and lag+2), lying between continuous (+0.3%/+5%) and word-aligned (+100.2%) Latin plants and closer to continuous/H->T->H chains; under an identical 1-char split Voynich rises to dTypes +44.8-45.1% B (+39.0-40.3% A), dH +1.10-1.25 b, adjMI 74.1-83.7%, still below all six languages in dTypes (+48.9-100.2%) but near Czech on dH (+1.04 b) and Catalan on dTypes (+48.9%)."
fakta = ["I608"]
skripty = ["data/results/2026-12-20_shift_and_wheel_1234/shift_and_wheel_1234.py"]
soubory = ["plan.md", "wheel_r3_near.tsv", "wheel_piece_cov.tsv", "wheel_gap.tsv", "wheel_1234.tsv", "shift_invariance.tsv", "shift_languages.tsv", "shift_planted.tsv"]
data_v_gitu = true
vyplneno = "20 Dec 2026"
```

Pre-registered in [plan.md](plan.md) before writing [shift_and_wheel_1234.py](shift_and_wheel_1234.py); positive planted `12|34` / `R1|R3` controls (A1) and identical `1char` Voynich rows (B2) added on review. Part A tests direct coarse `box.wheel.Wheel(discs="12|34")` 2-piece composition alongside the closest prior multi-disc envelope tests ([2026-11-08_four_discs](../2026-11-08_four_discs/README.md), [2026-11-09_fewer_discs](../2026-11-09_fewer_discs/README.md)); Part B compares within-word vs cross-space seam binding (see [I90](../../../docs/FAKTA.md), [I145](../../../docs/FAKTA.md), [I605](../2026-12-19_sh_forward_qo/README.md), [I606](../2026-12-20_twotrack_quadrants/README.md), [I607](../2026-12-20_end_forward_e/README.md)).

## 1. Part A — Direct Physical `box.wheel.Wheel(discs="12|34")` Tests (`✖`, power verified)

### 1.1 Ring-3 circular proximity anti-illusion (`wheel_r3_near.tsv`)
Adjacent distinct manuscript words occurring verbatim on Ring 3 (`31` items) fall within circular distance `d <= 2` more often than random Ring-3 permutations (`150–163/200`), but fail against `200×` within-page shuffles of manuscript word order:

| Source | Currier | `near2` | Pairs | Real rate | MS shuf mean | Beat MS shuf | Ring perm mean | Beat ring perm |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| ZL | ALL | 60 | 238 | 0.2521 | 0.2660 | **70/200** | 0.1788 | 163/200 |
| ZL | B | 29 | 125 | 0.2320 | 0.2981 | **18/200** | 0.1843 | 150/200 |
| ZL | A | 28 | 107 | 0.2617 | 0.2363 | 142/200 | 0.1986 | 155/200 |
| IT | ALL | 36 | 139 | 0.2590 | 0.3558 | **0/200** | 0.1797 | 160/200 |
| IT | B | 18 | 66 | 0.2727 | 0.4568 | **1/200** | 0.1813 | 161/200 |
| IT | A | 15 | 68 | 0.2206 | 0.2754 | **35/200** | 0.1926 | 116/200 |

The apparent Ring-3 clustering comes from high-frequency words (`daiin, aiin, otey, otal, dal`) sitting in one Ring-3 arc, not from manuscript ordering.

### 1.2 Physical `f57v` piece-inventory check (`wheel_piece_cov.tsv`, `wheel_gap.tsv`)
Using all front pieces of `box.wheel.pieces(Wheel(discs="12|34"))`, `81.4%` of ZL B (`81.3%` IT B) and `79.2%` of ZL A (`78.9%` IT A) can be tiled in `1–3` pieces, while `13.6–13.7%` (B) and `16.1%` (A) are unreachable (`rings 1–4`: `14.2–14.3%` B, `16.7%` A). Consistent with the project canon (benches outside the wheel, I137/I138), `ckh` (`530×`) and `cth` (`320×`) have zero contiguous front pieces on `f57v`, as do core Currier B endings `edy` (`4,034×`), `eedy` (`1,183×`), and `ain` (`1,389×`):

| Chunk | ZL B substr | ZL B ends-with | ZL A substr | `f57v` front pieces | `f57v` rings |
|---|---:|---:|---:|---:|---|
| `edy` | 4,034 | 4,000 | 23 | **0** | none |
| `eedy` | 1,183 | 1,177 | 10 | **0** | none |
| `ain` | 1,389 | 1,372 | 248 | **0** | none |
| `ckh` *(canon I137/I138)* | 530 | 1 | 320 | **0** | none |
| `cth` *(canon I137/I138)* | 320 | 1 | 553 | **0** | none |
| `q` / `qo` / `qok` / `qokar` | 4,192 / 4,101 / 2,558 / 144 | 0 / 32 / 9 / 141 | 1,128 / 1,098 / 519 / 16 | **1** each | `1` |
| `ch` | 6,040 | 11 | 3,718 | 2 | `3` |
| `sh` | 2,819 | 12 | 1,340 | 6 | `1,3,4` |
| `aiin` | 2,338 | 2,317 | 1,301 | 7 | `1,3,4` |
| `al` / `ar` | 1,880 / 2,157 | 1,346 / 1,839 | 650 / 627 | 11 / 12 | `0,1,3,4(,5)` |

### 1.3 Coarse (`±15°`, `36 × 10°` bins) `12|34` two-disc 2-piece composition (`wheel_1234.tsv`)
Rotating disc `34` against disc `12` with drawing-error-tolerant `±15°` windows detects planted 2-piece coarse `12|34` and `R1|R3` texts at **`100/100`** on both best-bin coverage and adjacent bin sharing, while real Voynich fails both `100×` ring-item angle permutations and `100×` within-page column-position shuffles across `ZL` and `IT`:

| Mode | Source | Currier | 2-piece cov% | Best bin (all%) | Ring-perm mean | Beat ring-perm | Adj share% | Col-shuf mean | Beat col-shuf | Beat ring-perm (adj) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `ALL_12_vs_34` | **PLANTED** | P | 100.00 | **79.36** | 33.36 | **100/100** | **100.00** | 83.22 | **100/100** | **100/100** |
| `ALL_12_vs_34` | ZL | B | 52.34 | 36.97 | 36.81 | **61/100** | 95.13 | 95.17 | **43/100** | **40/100** |
| `ALL_12_vs_34` | ZL | A | 51.47 | 36.04 | 36.66 | **28/100** | 93.94 | 93.81 | **61/100** | **28/100** |
| `ALL_12_vs_34` | IT | B | 53.03 | 37.26 | 37.22 | **55/100** | 95.17 | 95.15 | **55/100** | **44/100** |
| `ALL_12_vs_34` | IT | A | 51.82 | 36.10 | 36.83 | **28/100** | 93.43 | 93.11 | **77/100** | **31/100** |
| `R1_vs_R3` | **PLANTED** | P | 100.00 | **81.45** | 31.61 | **100/100** | **100.00** | 80.56 | **100/100** | **100/100** |
| `R1_vs_R3` | ZL | B | 49.92 | 29.58 | 30.09 | **28/100** | 88.33 | 88.66 | **18/100** | **15/100** |
| `R1_vs_R3` | ZL | A | 49.61 | 30.81 | 32.19 | **12/100** | 89.47 | 88.88 | 87/100 | **14/100** |
| `R1_vs_R3` | IT | B | 50.56 | 29.85 | 30.40 | **26/100** | 88.24 | 88.68 | **9/100** | **17/100** |
| `R1_vs_R3` | IT | A | 49.93 | 30.95 | 32.48 | **11/100** | 88.93 | 88.65 | 70/100 | **11/100** |

**Methodological note and prior-test relation:** Closest prior multi-disc envelope tests are [2026-11-08_four_discs](../2026-11-08_four_discs/README.md) and [2026-11-09_fewer_discs](../2026-11-09_fewer_discs/README.md) (`pair` envelope), where the shuffled-wheel null used length-matched `box.wheel.dealt_items` (swapping items only onto slots with the same glyph count). Here our ring-item permutation swaps items of arbitrary length within each ring, and the positive planted control confirms `100/100` power under this exact null. This whole-book `✖` tests global coarse 2-piece composition and does not contradict the single-line `f66r.5` example (`I290`: `qok` from Ring 1 `qokar` + ending of Ring 4 `oteeody` across `12|34`).

## 2. Part B — Half-Word Boundary Shift (`H[i]|T[i]` → `T[i]·H[i+1]`)

Because `H(H_i, T_i) = H(H_i) + H(T_i) - I(H_i; T_i)` and `H(T_i, H_{i+1}) = H(T_i) + H(H_{i+1}) - I(T_i; H_{i+1})`, on matched marginals the entropy shift **`dH = H(T_i, H_{i+1}) - H(H_i, T_i) = I(H_i; T_i) - I(T_i; H_{i+1})`** measures how much stronger within-word binding is than cross-space seam binding (see seam facts `I90`, `I145`, and `I606`).

To control for split asymmetry (a Voynich-tuned `HEAD_RE` vs 1-char splits on natural languages), we report Voynich under **both** `HEAD_RE` (`36` heads) **and the exact same `1char` split** (`18–20` heads) used on the six natural languages (`21–26` heads):

### 2.1 Voynich (`ZL`, `IT`, `ZL∩IT`, `HEAD_RE` and `1char`) vs alternating Markov chains (`shift_invariance.tsv`)

| Dataset (`no_adj_rep=1`) | Split | `n_pairs` | Heads | `dTypes%` | `dH` (b) | `top50` N→S | `burst` N→S | `adjMI` N→S (`ratio`) | Beat col (T / H / B) | `L1−L2` (types / b) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `ZL_B` | `HEAD_RE` | 20,521 | 36 | **+24.24%** | **+0.528** | 97 → 145 | 2.396 → 2.396 | 0.907 → 0.855 (**0.943**) | 100 / 100 / 96 | -251 / -0.250 |
| `IT_B` | `HEAD_RE` | 20,170 | 36 | **+25.07%** | **+0.520** | 105 → 152 | 2.474 → 2.349 | 0.890 → 0.836 (**0.940**) | 100 / 100 / 93 | -252 / -0.235 |
| `ZLandIT_B` | `HEAD_RE` | 12,045 | 36 | **+26.70%** | **+0.525** | 89 → 130 | 2.549 → 2.038 | 1.148 → 1.077 (**0.938**) | 100 / 100 / 53 | -144 / -0.230 |
| `ZL_A` | `HEAD_RE` | 9,684 | 36 | **+17.43%** | **+0.383** | 119 → 152 | 3.529 → 3.007 | 1.108 → 1.072 (**0.967**) | 100 / 100 / 81 | -49 / -0.142 |
| `IT_A` | `HEAD_RE` | 9,474 | 36 | **+16.74%** | **+0.383** | 127 → 164 | 3.323 → 3.366 | 1.082 → 1.034 (**0.956**) | 100 / 100 / 99 | -55 / -0.134 |
| `ZLandIT_A` | `HEAD_RE` | 5,646 | 35 | **+16.20%** | **+0.361** | 112 → 144 | 3.152 → 3.234 | 1.392 → 1.303 (**0.936**) | 100 / 100 / 94 | -47 / -0.134 |
| **`ZL_B_1char`** | **`1char`** | 20,521 | 18 | **+44.82%** | **+1.254** | 97 → 298 | 2.396 → 2.192 | 0.907 → 0.759 (**0.837**) | 100 / 100 / 86 | -370 / -0.252 |
| **`IT_B_1char`** | **`1char`** | 20,170 | 18 | **+45.12%** | **+1.248** | 105 → 314 | 2.474 → 2.153 | 0.890 → 0.744 (**0.836**) | 100 / 100 / 69 | -349 / -0.244 |
| **`ZL_A_1char`** | **`1char`** | 9,684 | 20 | **+40.32%** | **+1.111** | 119 → 340 | 3.529 → 2.773 | 1.108 → 0.842 (**0.760**) | 100 / 100 / 93 | -150 / -0.135 |
| **`IT_A_1char`** | **`1char`** | 9,474 | 19 | **+39.04%** | **+1.102** | 127 → 358 | 3.323 → 2.452 | 1.082 → 0.802 (**0.741**) | 100 / 100 / 36 | -120 / -0.117 |
| `markov_global_ZL_B` | `HEAD_RE` | 20,633 | 36 | +20.60% | +0.441 | 111 → 159 | 1.034 → 0.967 | 0.804 → 0.771 (0.959) | 100 / 100 / 31 | -1351 / -0.454 |
| `markov_pagelocal_ZL_B` | `HEAD_RE` | 20,496 | 36 | +21.59% | +0.441 | 114 → 162 | 18.55 → 17.59 | 0.816 → 0.792 (0.971) | 100 / 100 / 100 | -1317 / -0.430 |
| `markov_global_ZL_A` | `HEAD_RE` | 9,722 | 35 | +13.96% | +0.324 | 123 → 158 | 0.906 → 0.943 | 1.031 → 0.997 (0.967) | 100 / 100 / 33 | -672 / -0.371 |
| `markov_pagelocal_ZL_A` | `HEAD_RE` | 9,598 | 36 | +13.44% | +0.304 | 133 → 166 | 23.22 → 25.19 | 1.044 → 1.006 (0.964) | 100 / 100 / 100 | -632 / -0.352 |

### 2.2 Six natural languages (`shift_languages.tsv`) and 100% round-trip planted Latin (`shift_planted.tsv`)

| Dataset (`no_adj_rep=1`) | Heads | `dTypes%` | `dH` (b) | `top50` N→S | `burst` N→S | `adjMI` N→S (`ratio`) | `L1−L2` (types / b) | Round-trip |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `latin_caesar_1char` | 21 | +100.23% | +2.023 | 278 → 1,862 | 3.061 → 1.916 | 0.754 → 0.247 (**0.328**) | -428 / -0.126 | — |
| `italian_boccaccio_1char` | 21 | +98.92% | +2.009 | 101 → 644 | 3.631 → 2.118 | 1.108 → 0.520 (**0.469**) | -333 / -0.120 | — |
| `spanish_lucanor_1char` | 25 | +90.22% | +2.049 | 50 → 262 | 7.168 → 3.936 | 1.517 → 0.990 (**0.652**) | -686 / -0.226 | — |
| `czech_dalimil_1char` | 22 | +79.14% | +1.038 | 58 → 103 | 4.676 → 3.134 | 1.438 → 1.102 (**0.767**) | -768 / -0.406 | — |
| `finnish_1char` | 21 | +70.67% | +1.639 | 116 → 603 | 4.395 → 2.517 | 1.139 → 0.694 (**0.609**) | -415 / -0.195 | — |
| `catalan_1char` | 26 | +48.89% | +1.536 | 69 → 342 | 5.108 → 5.313 | 1.120 → 0.778 (**0.694**) | -463 / -0.183 | — |
| *(all 6 `onset` splits)* | 58–210 | +50.68% to +105.59% | +1.074 to +2.105 | 1.9×–7.1× | drops in 5/6 | **0.318–0.768** | -348 to -697 | — |
| `planted_word_aligned_latin` | 20 | +100.21% | +2.023 | 278 → 1,861 | 3.061 → 1.916 | 0.754 → 0.247 (**0.328**) | -428 / -0.126 | 20,000/20,000 |
| `planted_cont_stateless` | 20 | **+0.33%** | **+0.015** | 43 → 43 | 1.235 → 1.500 | 2.408 → 2.393 (**0.993**) | -73 / -0.441 | 40,000/40,000 |
| `planted_cont_state1step` | 21 | **+5.00%** | **+0.433** | 104 → 179 | 1.385 → 0.000 | 1.530 → 1.013 (**0.662**) | 0 / -0.021 | 40,000/40,000 |

## 3. Summary and Scope Limits

- **What Part A closes (`✖`, power verified):** Whole-book coarse `±15°` 2-piece composition across `12|34` (or `R1|R3` alone) fails both ring-item permutations and column controls while planted `12|34` and `R1|R3` compositions pass `100/100`; Ring-3 circular word proximity is a ring-cluster artifact; and `f57v` has zero contiguous front pieces for `edy`, `eedy`, `ain`, and (consistent with the canon, I137/I138) `ckh`, `cth`. This whole-book test does not contradict the single-line `f66r.5` example (`I290`).
- **What Part B establishes (`⚠`):** Under the `HEAD_RE` split, Voynich (`+24–27%` types B, `+16–17%` A; `dH +0.36–0.53 b`; `94–97%` MI retention) lies **between** the continuous spaceless Latin plants (`+0.3%` / `+5.0%` types; `99%` / `66%` MI) and the word-aligned Latin plant (`+100.2%` types; `33%` MI), closer to the continuous/alternating `H→T→H` regime. Under an **identical `1char` split**, the separation narrows substantially (`+39.0–45.1%` types, `dH +1.10–1.25 b`, `74.1–83.7%` MI): Voynich still stays below all six languages on `dTypes` (`+48.9–100.2%`) and above all six in Currier B on `adjMI` retention (`0.836–0.837` vs `0.328–0.767`), but sits near Czech on `dH` (`+1.038 b`) and Catalan on `dTypes` (`+48.9%`).
- **Open limits:** Because `dH = I(H_i; T_i) - I(T_i; H_{i+1})` and alternating 1st-order `H→T→H` Markov chains (with independent word openings/endings) reproduce the same `dTypes`/`dH`/`adjMI` values as Voynich under `HEAD_RE`, Part B does **not** decide whether Voynich spaces are mechanical pen-lifts inside a continuous stream (that remains a working hypothesis), nor does it identify the plaintext language or construct a full `f57v` wheel reader.
