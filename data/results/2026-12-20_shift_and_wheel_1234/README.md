# Coarse `12|34` Two-Disc Composition (`box.wheel`) and Half-Word Boundary Shift Invariance (I608)

```toml
datum = "2026-12-20"
jmeno = "shift_and_wheel_1234"
rodina = "neon"
co = "Test coarse +-15 degree two-disc 12|34 piece composition and Ring-3 proximity on box.wheel.Wheel(discs='12|34') alongside the physical f57v piece-inventory gap, and benchmark half-word boundary shift invariance (H[i]|T[i] -> T[i].H[i+1]) across ZL, IT, ZL∩IT, six natural languages, column-position and lag+2 controls, alternating H->T->H Markov chains, and a 100% round-trip continuous alternating Latin cipher."
otazka = "Does coarse (+-15 deg) two-disc 12|34 piece composition on f57v beat ring-item permutations and column shuffles, and do Voynich spaces behave like lexical word boundaries or like mechanical breaks inside a continuous alternating H, T stream?"
mira = "Part A: Ring-3 d<=2 proximity vs 200 within-page manuscript shuffles; box.wheel minimal piece counts and key chunk inventory; best 10-deg bin (+-15 deg) 2-piece coverage and adjacent bin sharing vs 100 ring-item angle permutations and 100 within-page column-position shuffles. Part B: vocabulary growth (dTypes%), token entropy shift (dH bits), top50% growth, rare (3-10x) same-page burstiness, top-200 adjacent MI retention, 100 within-page column-position shuffles, and matched-slot lag+1 vs lag+2 shifted tokens."
nula = "Part A: 200 within-page manuscript word shuffles (Ring-3 proximity), 100 ring-item angle permutations per disc mode, and 100 within-page exact-column-position shuffles. Part B: six natural languages under matched low-head-count 1-char (21-26 heads < Voynich 36) and onset splits, 100 within-page column-position shuffles, matched-slot lag+2 shifted pairs T[i]|H[i+2], global and page-local alternating H->T->H Markov chains, and 100% round-trip continuous vs word-aligned planted Latin controls."
kontrola = "Both transcriptions (ZL, IT), firm agreed lines (ZL∩IT), Currier B and A separately, raw and excluding adjacent exact repeats (w[i]!=w[i+1]), 100% round-trip verified on 40,000 folded Caesar letters across all 21x21 prefix-free pairs. Limits: (1) Part A tests direct 2-piece concatenation from f57v rings under +-15 deg windows, not character-level Ring-2 state stepping. (2) Part B characterizes how spaces sit inside the ciphertext stream and matches alternating H->T->H Markov chains on dTypes/dH/adjMI (while real Voynich differs from pure 1st-order Markov in lag+2 retention and moderate page burstiness); it does not by itself identify the plaintext language or construct a full f57v wheel reader."
skript = "data/results/2026-12-20_shift_and_wheel_1234/shift_and_wheel_1234.py"
verdikt = "partial"
vysledek = "Part A refutes coarse +-15 deg 12|34 two-disc 2-piece composition (best-bin beats 27-60/100 ring permutations on 12|34 and 7-22/100 on R1|R3; adjacent bin sharing beats 5-48/100 ring permutations and 11-66/100 column shuffles in B), shows Ring-3 circular proximity is a ring-cluster artifact (0/200 to 70/200 vs within-page manuscript shuffles in ZL/IT ALL and B), and documents zero contiguous f57v front pieces for core Currier B chunks edy (4034x), eedy (1183x), ain (1389x), ckh (530x), and cth (320x). Part B separates Voynich cleanly from all six word-delimited natural languages: shifting cuts across spaces (no adjacent repeats) grows types by +24.2%/+25.1% B (+17.4%/+16.7% A), dH by +0.52-0.53 b B (+0.38 b A), and retains 94-97% of adjacent MI, vs +48.9% to +105.6% types, +1.04 to +2.10 b, and 32-77% MI retention across all 12 natural-language rows; real T[i]|H[i+1] beats 100/100 column shuffles and matched lag+2 (-251/-252 types and -0.25/-0.23 b in B) and sits close to alternating H->T->H chains and continuous spaceless Latin streams (+0.3% stateless / +5.0% 1-step state vs +100.2% word-aligned Latin)."
fakta = ["I608"]
skripty = ["data/results/2026-12-20_shift_and_wheel_1234/shift_and_wheel_1234.py"]
soubory = ["plan.md", "wheel_r3_near.tsv", "wheel_piece_cov.tsv", "wheel_gap.tsv", "wheel_1234.tsv", "shift_invariance.tsv", "shift_languages.tsv", "shift_planted.tsv"]
data_v_gitu = true
vyplneno = "20 Dec 2026"
```

Pre-registered in [plan.md](plan.md) before writing [shift_and_wheel_1234.py](shift_and_wheel_1234.py). Part A closes two direct `box.wheel.Wheel(discs="12|34")` piece-composition branches and documents the exact Currier B chunk gap on `f57v`; Part B follows from the cross-space device-state traces in [I605](../2026-12-19_sh_forward_qo/README.md) and [I607](../2026-12-20_end_forward_e/README.md) to test whether spaces behave like lexical word boundaries or mechanical pen-lifts inside a continuous alternating stream.

## 1. Part A — Direct Physical `box.wheel.Wheel(discs="12|34")` Tests (`✖`)

### 1.1 Ring-3 circular proximity anti-illusion (`wheel_r3_near.tsv`)
Adjacent distinct manuscript words occurring verbatim on Ring 3 (`31` items) fall within circular distance `d <= 2` more often than random Ring-3 permutations (`150–163/200`), but **fail** against `200×` within-page shuffles of manuscript word order:

| Source | Currier | `near2` | Pairs | Real rate | MS shuf mean | Beat MS shuf | Ring perm mean | Beat ring perm |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| ZL | ALL | 60 | 238 | 0.2521 | 0.2660 | **70/200** | 0.1788 | 163/200 |
| ZL | B | 29 | 125 | 0.2320 | 0.2981 | **18/200** | 0.1843 | 150/200 |
| ZL | A | 28 | 107 | 0.2617 | 0.2363 | 142/200 | 0.1986 | 155/200 |
| IT | ALL | 36 | 139 | 0.2590 | 0.3558 | **0/200** | 0.1797 | 160/200 |
| IT | B | 18 | 66 | 0.2727 | 0.4568 | **1/200** | 0.1813 | 161/200 |
| IT | A | 15 | 68 | 0.2206 | 0.2754 | **35/200** | 0.1926 | 116/200 |

The apparent Ring-3 clustering comes from high-frequency words (`daiin, aiin, otey, otal, dal`) sitting in one Ring-3 arc, not from manuscript ordering.

### 1.2 Physical `f57v` piece-inventory gap (`wheel_piece_cov.tsv`, `wheel_gap.tsv`)
Using all front pieces of `box.wheel.pieces(Wheel(discs="12|34"))`, `81.4%` of ZL B (`81.3%` IT B) and `79.2%` of ZL A (`78.9%` IT A) can be tiled in `1–3` pieces, while `13.6–13.7%` (B) and `16.1%` (A) are completely unreachable (`rings 1–4`: `14.2–14.3%` B, `16.7%` A). Crucially, core Currier B chunks have **zero** contiguous front pieces anywhere on `f57v`:

| Chunk | ZL B substr | ZL B ends-with | ZL A substr | `f57v` front pieces | `f57v` rings |
|---|---:|---:|---:|---:|---|
| `edy` | 4,034 | 4,000 | 23 | **0** | none |
| `eedy` | 1,183 | 1,177 | 10 | **0** | none |
| `ain` | 1,389 | 1,372 | 248 | **0** | none |
| `ckh` | 530 | 1 | 320 | **0** | none |
| `cth` | 320 | 1 | 553 | **0** | none |
| `q` / `qo` / `qok` / `qokar` | 4,192 / 4,101 / 2,558 / 144 | 0 / 32 / 9 / 141 | 1,128 / 1,098 / 519 / 16 | **1** each | `1` |
| `ch` | 6,040 | 11 | 3,718 | 2 | `3` |
| `sh` | 2,819 | 12 | 1,340 | 6 | `1,3,4` |
| `aiin` | 2,338 | 2,317 | 1,301 | 7 | `1,3,4` |
| `al` / `ar` | 1,880 / 2,157 | 1,346 / 1,839 | 650 / 627 | 11 / 12 | `0,1,3,4(,5)` |

A physical `f57v` writer generating Currier B therefore cannot read off whole Currier B endings from Ring 1/3 pieces; output must be assembled at the character/unit level (e.g., via the 17 repeated signs of Ring 2).

### 1.3 Coarse (`±15°`, `36 × 10°` bins) `12|34` two-disc 2-piece composition (`wheel_1234.tsv`)
Rotating disc `34` against disc `12` with drawing-error-tolerant `±15°` windows fails both `100×` ring-item angle permutations and `100×` within-page column-position shuffles across `ZL` and `IT`:

| Mode | Source | Currier | 2-piece cov% | Best bin (all%) | Ring-perm mean | Beat ring-perm | Adj share% | Col-shuf mean | Beat col-shuf | Beat ring-perm (adj) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `ALL_12_vs_34` | ZL | B | 52.34 | 36.97 | 36.74 | **60/100** | 95.13 | 95.11 | **48/100** | **45/100** |
| `ALL_12_vs_34` | ZL | A | 51.47 | 36.04 | 36.64 | **27/100** | 93.94 | 93.86 | **56/100** | **34/100** |
| `ALL_12_vs_34` | IT | B | 53.03 | 37.26 | 37.15 | **58/100** | 95.17 | 95.10 | **65/100** | **48/100** |
| `ALL_12_vs_34` | IT | A | 51.82 | 36.10 | 36.81 | **27/100** | 93.43 | 93.22 | **66/100** | **38/100** |
| `R1_vs_R3` | ZL | B | 49.92 | 29.58 | 30.30 | **22/100** | 88.33 | 88.63 | **23/100** | **14/100** |
| `R1_vs_R3` | ZL | A | 49.61 | 30.81 | 32.33 | **7/100** | 89.47 | 88.80 | 91/100 | **6/100** |
| `R1_vs_R3` | IT | B | 50.56 | 29.85 | 30.64 | **20/100** | 88.24 | 88.72 | **11/100** | **13/100** |
| `R1_vs_R3` | IT | A | 49.93 | 30.95 | 32.59 | **7/100** | 88.93 | 88.61 | 76/100 | **5/100** |

Coarse `±15°` 2-piece composition across `12|34` (and `R1|R3` alone) is cleanly refuted (`✖`).

## 2. Part B — Half-Word Boundary Shift (`H[i]|T[i]` → `T[i]·H[i+1]`)

Splitting each word into `(H, T)` and shifting cuts by half a word across spaces (`T[i]|H[i+1]`, excluding adjacent exact repeats `w[i] != w[i+1]`) separates Voynich from all six natural languages even when the languages are given strictly fewer head types (`21–26` under `1char` vs `36` in Voynich):

### 2.1 Voynich (`ZL`, `IT`, `ZL∩IT`) vs alternating Markov chains (`shift_invariance.tsv`)

| Dataset (`no_adj_rep=1`) | `n_pairs` | Heads | `dTypes%` | `dH` (b) | `top50` N→S | `burst` N→S | `adjMI` N→S (`ratio`) | Beat col (T / H / B) | `L1−L2` (types / b) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `ZL_B` | 20,521 | 36 | **+24.24%** | **+0.528** | 97 → 145 | 2.396 → 2.396 | 0.907 → 0.855 (**0.943**) | 100 / 100 / 97 | **-251 / -0.250** |
| `IT_B` | 20,170 | 36 | **+25.07%** | **+0.520** | 105 → 152 | 2.474 → 2.349 | 0.890 → 0.836 (**0.940**) | 100 / 100 / 91 | **-252 / -0.235** |
| `ZLandIT_B` | 12,045 | 36 | **+26.70%** | **+0.525** | 89 → 130 | 2.549 → 2.038 | 1.148 → 1.077 (**0.938**) | 100 / 100 / 49 | **-144 / -0.230** |
| `ZL_A` | 9,684 | 36 | **+17.43%** | **+0.383** | 119 → 152 | 3.529 → 3.007 | 1.108 → 1.072 (**0.967**) | 100 / 100 / 73 | **-49 / -0.142** |
| `IT_A` | 9,474 | 36 | **+16.74%** | **+0.383** | 127 → 164 | 3.323 → 3.366 | 1.082 → 1.034 (**0.956**) | 100 / 100 / 97 | **-55 / -0.134** |
| `ZLandIT_A` | 5,646 | 35 | **+16.20%** | **+0.361** | 112 → 144 | 3.152 → 3.234 | 1.392 → 1.303 (**0.936**) | 100 / 100 / 95 | **-47 / -0.134** |
| `markov_global_ZL_B` | 20,629 | 36 | +22.17% | +0.471 | 111 → 164 | 1.104 → 0.881 | 0.786 → 0.763 (0.970) | 100 / 100 / 2 | -1328 / -0.423 |
| `markov_pagelocal_ZL_B` | 20,506 | 36 | +19.65% | +0.437 | 115 → 167 | 18.35 → 18.24 | 0.831 → 0.773 (0.930) | 100 / 100 / 100 | -1303 / -0.424 |
| `markov_global_ZL_A` | 9,729 | 35 | +14.67% | +0.303 | 132 → 163 | 1.038 → 0.935 | 1.014 → 0.970 (0.956) | 100 / 100 / 39 | -719 / -0.412 |
| `markov_pagelocal_ZL_A` | 9,608 | 36 | +13.87% | +0.317 | 128 → 162 | 25.38 → 25.30 | 1.043 → 1.005 (0.963) | 100 / 100 / 100 | -610 / -0.335 |

Raw rows (`no_adj_rep=0`) are nearly identical (`ZL_B +24.33%`, `dH +0.531 b`, `adjMI ratio 0.954`).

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

## 3. Construction Consequence and Scope Limit

- **What is closed (`✖`):** Direct 2-piece `12|34` (or `R1|R3`) composition under coarse `±15°` windows fails ring-item permutations and column controls; Ring-3 circular word proximity is a ring-cluster artifact; and `f57v` has zero contiguous front pieces for `edy`, `eedy`, `ain`, `ckh`, `cth`.
- **What constrains the next wheel machine (`⚠`):** Across `ZL`, `IT`, and `ZL∩IT`, Voynich sits far from all six word-delimited natural languages (`+16–27%` types, `+0.36–0.53 b`, `94–97%` MI retention vs `+49–106%`, `+1.04–2.10 b`, `32–77%` MI retention) and closely tracks an alternating `H → T → H → T` stream where spaces fall mechanically after `T_i` rather than at lexical plaintext word ends.
- **Open limits:** Half-word shift invariance characterizes how spaces sit inside the ciphertext stream (and is largely reproduced on `dTypes`/`dH`/`adjMI` by 1st-order alternating `H→T→H` Markov chains, which differ from Voynich on `lag+2` decay and burstiness); it does not by itself identify the plaintext language or build a working `f57v` reader.
