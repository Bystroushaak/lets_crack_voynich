# Gallows Prefix Tendency, Four Decryption-Class Benchmarks, and Word-Table Prototype WM15B (I609)

```toml
datum = "2026-12-20"
jmeno = "state_layer_and_decryption"
rodina = "neon"
co = "Measure the 1-step cross-space tendency of gallows prefixes {qo-, o-, BARE} + sh override (and line-initial split by gallows letter) across ZL, IT, and ZL∩IT; benchmark four decryption classes each preceded by its own positive planted Latin control under a fixed word segmentation (Ring-2 mod-17 differential cipher, 4-quadrant END unwinding completing I606, pure-adjacent H<->E residual symmetry with SVD-rank decay, and blind VC/CV syllable SA decryption across five languages); and test a hand-built 17x17 word-table prototype (WM15B) against top-425 word coverage and book statistics."
otazka = "How much of the gallows prefix choice {qo-, o-, BARE} is explained by the preceding word (and what remains beyond 1 step), do four direct decryption classes survive positive-control-verified tests under this word segmentation, and how does a 17x17 deterministic-prefix word-table prototype compare against book statistics and a same-size top-word null?"
mira = "Part 1: odd->even held-out accuracy and cross-entropy H_ce for nested models M0..M9, 200x within-stratum permutation-corrected CMI I(prefix; target | prev_last, prev_sh, cur_gallows), and cross-space vs within-word MI drop after collapsing {qo-, o-, BARE} + sh->ch. Part 2: 200x Ring-2 slot permutations on mod-17 delta H and MI (2A); odd->even Hungarian END unwinding delta MI (2B); pure-adjacent R_within vs R_cross_adj cosine across drop_top_svd=0..4 and odd==even bijection agreement (2C); odd->even held-out VC/CV SA within-lift and cross-lift across 5 languages (2D). Part 3: exact round-trip over 40,000 folded Caesar letters, coverage vs top-425 ZL_B words, and book-likeness (types, top50%, hapax%, H1, char H2)."
nula = "200 within-stratum permutations (Part 1), 200 random Ring-2 slot permutations and 30,000-letter planted Ring-2 differential Latin (2A), planted cyclic END-shift control (2B), 8x column-shuffled page-mixture subtraction + 100 random permutations + planted 16-char continuous Latin (2C), page-shuffled held-out Voynich + planted VC and CV Caesar Latin (2D), and top-425 ZL_B words plus matched-N ZL_B book statistics (Part 3)."
kontrola = "Both transcriptions (ZL, IT), firm agreed lines (ZL∩IT), Currier B and A separately, line-initial gallows separated by letter (k/t/p/f), and positive planted controls verified for every Part-2 test (2A: 200/200 lower H & higher MI; 2B: +0.0961 b; 2C: 16/16 odd==even through drop_top_svd=4; 2D: 26/26 exact recovery on both VC and CV Latin; Part 3: 40,000/40,000 round-trip and 3,979/3,979 = 100% state-rule hits). Limits: (1) Part 1 explains ~14% of prefix entropy (86% is not determined by the preceding word); nothing beyond 1 step improves held-out H_ce due to sparsity on 3,800 training words, while unbiased CMI beyond 1 step is small but measurable (+0.005 to +0.013 b). (2) All four Part-2 refutations hold under this specific word segmentation (HEADS_17, canonical endings, stripped prefix), and 2A drops 35.3-39.0% of manuscript characters absent from Ring 2 (a, q, c, h, i, n). (3) WM15B is a hand-built 17x17 word table using Ring 2 only via the number 17 (independent of Ring-2 glyph order), covers 39.7% vs 70.9% for the top-425 ZL_B words, fails book-likeness (4.4% vs 67.7% hapax, 366 vs 4,225 types), and contradicts Part 1 by making the prefix 100% determined by the preceding word vs 59% (14% entropy) in the book."
skript = "data/results/2026-12-20_state_layer_and_decryption/state_layer_and_decryption.py"
verdikt = "partial"
vysledek = "Part 1 quantifies the 1-step cross-space tendency of interior gallows prefixes {qo-, o-, BARE} (cf. seam I90/I145; new here: sh overrides -n/-r/-l/-y endings, and line-initial gallows split by letter with k at 67.1-71.4% qo- vs p/f/t at 76-100% BARE): odd->even M4 (prev_last+sh+gal) reaches 59.35% ZL / 59.95% IT / 60.91% ZL∩IT (H_ce 1.273 / 1.284 / 1.247 b vs M0 1.481 / 1.476 / 1.445 b, ~14% of prefix entropy; 86% undetermined by the preceding word). Nothing beyond 1 step improves held-out H_ce, while residual unbiased CMI beyond 1 step is small but measurable (prev_gal_pref +0.011/+0.013 b 200/200, prev2_last +0.007 b 196-198/200, line_pos +0.005/+0.007 b 198-200/200; cur_END +0.017/+0.019 b); collapsing {qo-,o-,BARE}+sh->ch (+qo->-) drops cross-space I(END[i-1];HEAD[i]) by 34.7-35.6% in B (29.0-29.9% A) vs 8.7-11.6% within words. Part 2 refutes four decryption classes under this segmentation with 100%-verified positive Latin controls: (2A) Ring-2 mod-17 differential cipher on the 61-65% of chars present on Ring 2 (6-35/200 lower H vs planted 200/200), (2B) 4-quadrant END unwinding (-0.0021/+0.0016 b B, -0.0185/-0.0174 b A vs planted +0.0961 b, closing the counterpart to I606), (2C) 1:1 same-alphabet H<->E coding (odd==even 0-3/16, 92.7% top-4 SVD in Rc_adj vs planted 16/16), and (2D) static VC/CV syllable SA decryption across 5 languages (20/20 negative within_lift vs planted 26/26 in both polarities). Part 3 tests hand-built 17x17 word-table prototype WM15B (425 distinct words, Ring 2 used only for size 17): 40,000/40,000 Caesar round-trip, but below the top-425 ZL_B word null (39.7% vs 70.9% ZL_B; 31.3% vs 63.3% f66r), far from book statistics (366 vs 4,225 types, 4.4% vs 67.7% hapax), and 100%-determined prefix vs 59% in the book."
fakta = ["I609"]
skripty = ["data/results/2026-12-20_state_layer_and_decryption/state_layer_and_decryption.py"]
soubory = ["plan.md", "state_prefix_rules.tsv", "state_prefix_models.tsv", "state_prefix_cmi.tsv", "state_strip_mi.tsv", "ring2_diff.tsv", "end_unwinding.tsv", "bipartite_symmetry.tsv", "syllable_decrypt.tsv", "wm15b_prototype.tsv"]
data_v_gitu = true
vyplneno = "20 Dec 2026"
```

Pre-registered in [plan.md](plan.md) before placing [state_layer_and_decryption.py](state_layer_and_decryption.py) in this directory; wording, dropped-character rates in 2A, top-425 word null and book-likeness metrics in Part 3 refined after review. Builds on seam facts [I90](../../../docs/FAKTA.md) / [I145](../../../docs/FAKTA.md), [I605](../2026-12-19_sh_forward_qo/README.md), [I606](../2026-12-20_twotrack_quadrants/README.md), [I607](../2026-12-20_end_forward_e/README.md), and [I608](../2026-12-20_shift_and_wheel_1234/README.md).

## 1. Part 1 — Gallows Prefix Tendency (`{qo-, o-, BARE}` + `sh` Override)

### 1.1 Transition table (`state_prefix_rules.tsv`)
The last-character-to-next-opening dependence is part of the known seam (`I90`, `I145`). What Part 1 isolates beyond the general seam is (i) how initial `sh` overrides every ending class (`I605`) and (ii) how line-initial (`i = 0`) gallows split sharply by letter:
- **Interior gallows (`k, t, p, f`, no repeats):** `-y/-d` favors **`qo-`** (`56.6–58.8%` ZL/IT/ZL∩IT; `sh...-y`: **`67.3–69.8%`**); `-n/-r/-s` favors **`o-`** (`-n`: `74.8–77.2%` B, `56.4%` A; bare `k/t` after `-n` is `3.7–4.1%` in B; `-r`: `69.2–69.7%` B, `64.8%` A); `-l/-o` favors **`BARE`** (`-l`: `41.1–42.8%` ZL/IT B; `-o`: `42.7–54.6%` B, `70.6%` A).
- **`sh` override (`I605`):** initial `sh` overrides `-n`, `-r`, and `-l`, raising `qo-` from `17–20%` (`oth`) to **`52.9–62.5%` after `sh...-n`**, **`43.4–48.4%` after `sh...-r`**, and **`48.6–60.8%` after `sh...-l`** in Currier B (`60.0%` after `sh...-n`, `53.6%` after `sh...-r` in A).
- **Line-initial split (`i = 0`):** pooled line-initial gallows appear `62–63% BARE`, but splitting by letter shows `p` (`99.5–99.7% BARE`), `f` (`88.2–100% BARE`), and `t` (`76.0–76.1% BARE`) drive this, whereas line-initial **`k`** is **`67.1–71.4% qo-`** (`42.2%` in A).

### 1.2 Held-out `odd → even` model hierarchy `M0..M9` (`state_prefix_models.tsv`)
The preceding word explains **`~14%`** of gallows-prefix entropy (`H_ce`: `1.481 → 1.273 b` ZL, `1.476 → 1.284 b` IT, `1.445 → 1.247 b` ZL∩IT; accuracy `43–48% → 59–61%`); **`~86%`** of prefix entropy is not determined by the preceding word. Nothing beyond 1 step (`M6..M9`) improves held-out `H_ce` on 3,800 training words (expected under table sparsity):

| Model | `ZL_B` acc% / `H_ce` | `IT_B` acc% / `H_ce` | `ZLandIT_B` acc% / `H_ce` |
|---|---:|---:|---:|
| `M0_marginal` | 43.06% / 1.4813 | 44.23% / 1.4756 | 47.79% / 1.4450 |
| `M1_cur_gallows` | 52.86% / 1.4344 | 53.40% / 1.4266 | 55.81% / 1.3849 |
| `M2_prev_last` | 58.12% / 1.3268 | 58.76% / 1.3264 | 59.86% / 1.3063 |
| `M3_prev_last+gal` | 58.48% / 1.2784 | 59.38% / **1.2794** | 59.82% / 1.2467 |
| **`M4_prev_last+sh+gal`** | **59.35% / 1.2730** | **59.95%** / 1.2843 | **60.91% / 1.2465** |
| `M6_M4+prev_gal_pref` | 58.48% / 1.3018 | 57.78% / 1.3114 | 61.73% / 1.2692 |
| `M7_M4+prev2_last` | 59.07% / 1.3034 | 58.88% / 1.3084 | 60.14% / 1.2600 |
| `M8_M4+cur_END` | 57.73% / 1.3126 | 58.62% / 1.3114 | 61.05% / 1.2794 |
| `M9_M4+line_pos` | 58.56% / 1.2965 | 59.02% / 1.3020 | 60.50% / 1.2712 |

### 1.3 Unbiased CMI (`state_prefix_cmi.tsv`) and MI drop after prefix collapse (`state_strip_mi.tsv`)
After `200×` within-stratum `(prev_last, prev_sh, cur_gallows)` permutation bias subtraction, residual effects beyond 1 step are small but statistically measurable: `prev_gal_pref` **`+0.0112 b` ZL / `+0.0127 b` IT (`200/200`)**, `prev2_last` **`+0.0071 / +0.0066 b` (`198/200`, `196/200`)**, `line_pos` **`+0.0050 / +0.0071 b` (`198/200`, `200/200`)**, `cur_END` **`+0.0174 / +0.0186 b` (`200/200`)**, and `next_HEAD | cur_END` **`+0.0293 / +0.0249 b` (`200/200`)**.

Collapsing `{qok,ok,k}->K`, `{qot,ot,t}->T`, `{qop,op,p}->P`, `{qof,of,f}->F`, `{ch,sh}->CH`, and `qo->-` removes **`34.7–35.6%`** of cross-space `I(END[i-1]; HEAD[i])` in Currier B (`29.0–29.9%` in A) versus **`8.7–11.6%`** of within-word `I(HEAD[i]; END[i])`:

| Dataset | Cross raw (b) | Cross collapsed (b) | Cross drop% | Within raw (b) | Within collapsed (b) | Within drop% |
|---|---:|---:|---:|---:|---:|---:|
| `ZL_B` | 0.2844 | 0.1858 | **-34.7%** | 0.2903 | 0.2651 | -8.7% |
| `IT_B` | 0.2674 | 0.1737 | **-35.0%** | 0.2532 | 0.2286 | -9.7% |
| `ZLandIT_B` | 0.2803 | 0.1804 | **-35.6%** | 0.2779 | 0.2456 | -11.6% |
| `ZL_A` | 0.2215 | 0.1554 | **-29.9%** | 0.3316 | 0.3007 | -9.3% |
| `IT_A` | 0.1998 | 0.1419 | **-29.0%** | 0.2983 | 0.2686 | -9.9% |

## 2. Part 2 — Four Decryption-Class Benchmarks (`✖` under this segmentation, all positive controls verified)

All four benchmarks operate under the fixed word segmentation (`HEADS_17`, canonical endings, stripped gallows prefix) and refute these classes under that segmentation.

### 2.1 Test 2A — Physical Ring-2 `mod 17` differential cipher (`ring2_diff.tsv`)
Closest prior circumference-step tests are `lag` (`I339`, `I341`) and `return` through `sync` (`I555–I574`) in [machines.toml](../../../remotefox/astra/machines.toml). Here, characters absent from Ring 2 (`a, q, c, h, i, n`) are omitted, which drops **`35.5%` (`ZL_B`) / `35.3%` (`IT_B`)** and **`39.0%` (`ZL_A`) / `38.9%` (`IT_A`)** of manuscript characters (and merges `p` into slot 8 with `f`).
- **Planted 100% round-trip Latin (`30,000` letters on Ring 2):** `real_H = 3.8441` vs `perm 4.0328` (**`200/200` lower**), `real_MI = 0.4510` vs `perm 0.0570` (**`200/200` higher**).
- **Real Voynich (all 8/8 rows: `ZL/IT × B/A × continuous/within_word`):** `real_H` is *higher* than permuted Ring-2 order (`beat_lower_H = 6/200 to 35/200`; `beat_higher_MI = 99–172/200`) → **`✖`** on the 61–65% of characters physically written on Ring 2.

### 2.2 Test 2B — 4-quadrant `END[i]` Hungarian unwinding, completing `I606` (`end_unwinding.tsv`)
- **Planted cyclic `END`-shift control:** `I_raw = 0.1168 → I_unwound = 0.2130` (**`+0.0961 b`**, `55/68` non-identity columns).
- **Real Voynich (`odd → even`):** `ZL_B -0.0021 b` (`5/68`), `IT_B +0.0016 b` (`6/68`), `ZL_A -0.0185 b`, `IT_A -0.0174 b` → **`✖`**. Together with `I606` (`HEAD`), both halves of 4-quadrant word-part polyalphabetic permutation under this segmentation are closed.

### 2.3 Test 2C — Pure-adjacent `H ↔ E` residual symmetry and SVD rank (`bipartite_symmetry.tsv`)
- **Planted 16-char continuous Latin:** `odd == even` bijection agrees **`16/16`** through `drop_top_svd = 4` (`heldout_cos = +0.872 to +0.965`, `100/100`; `svd4_Rc = 76.8%`).
- **Real Voynich B (`ZL_B`, `IT_B`):** `92.7%` of pure-adjacent `Rc_adj` energy lies in the top 4 SVD modes in both editions (4-state channel), `odd == even` bijection agreement is **`0–3/16`**, and after `drop_top_svd = 4` held-out cosine drops to `0.0952` (`91/100`) ZL and `0.0572` (`81/100`) IT → **`✖`** for 1:1 same-alphabet 2-letter-per-word coding.

### 2.4 Test 2D — Blind `VC` and `CV` syllable SA decryption across 5 languages (`syllable_decrypt.tsv`)
- **Planted positive controls (Caesar Latin):** **`VC`** recovers **`10/10 + 16/16` (`26/26`)** (`within_lift = +0.2158 b`, readable Latin); **`CV`** recovers **`10/10 + 16/16` (`26/26`)** (`within_lift = +0.1576 b`, readable Latin).
- **Real Voynich B (all 20/20 rows: `2 polarities × ZL/IT × 5 languages`):** `within_lift` is negative in all 20/20 rows (`-0.0705` to `-0.5431 b`), no language separates cleanly, and decoded lines are gibberish → **`✖`** for static monoalphabetic `VC` or `CV` syllable coding under this segmentation.

## 3. Part 3 — Word-Table Prototype `WM15B` (`wm15b_prototype.tsv`)

**Honest classification:** Ring 2 enters `WM15B` only through the alphabet size `17`; `SLOT_CORE_HEAD` and `SLOT_TAIL` are hand-built 17-item word tables whose entries do not depend on the physical order of glyphs on `f57v` Ring 2 (analogous to the hand-grouped word classes in `I606`).

- **Round-trip and planted state check:** **`40,000/40,000`** folded Caesar Latin letters decoded exactly (`867` `(state, word)` pairs = **`425` distinct words**), and the Part-1 state-rule detector hits **`3,979/3,979` (`100.0%`)** on `WM15B` ciphertext.
- **Coverage vs same-size top-word null (`425` words):** `WM15B`'s 425 distinct words match **`39.7%`** of `ZL_B` (`9,206/23,188`) and **`31.3%`** of `f66r` (`92/294`), far below the top-425 most frequent `ZL_B` words (**`70.9%`** of `ZL_B`, **`63.3%`** of `f66r`).
- **Book-likeness (matched `N = 20,000` words):** `WM15B` gives `types = 366`, `top50 = 45`, `hapax = 4.4%`, `H1 = 7.498 b`, `charH2 = 2.108 b` versus real `ZL_B` `types = 4,225`, `top50 = 99`, `hapax = 67.7%`, `H1 = 9.669 b`, `charH2 = 1.989 b`.
- **Direct contradiction with Part 1:** In `WM15B`, the gallows prefix `{qo-, o-, BARE}` is `100%` determined by the preceding word and carries zero plaintext bits; in the manuscript (Part 1), the preceding word accounts for only `59%` accuracy (`~14%` of prefix entropy), leaving `~86%` of the prefix choice either in the message itself or in a state not visible on the preceding word.

## 4. Scope Limits and Next Direction

- The remaining `~86%` of gallows-prefix entropy points directly to a testable construction hypothesis: either the prefix carries plaintext information ("the wheel supplies a carrier stem, the message sits in its modification") or a state not visible on the preceding word.
- Closing `2A–2D` under this segmentation and exposing `WM15B`'s failure as a word table rules out fixed-order Ring-2 differential coding (with missing chars dropped), 4-quadrant `END` permutation, 1:1 `H↔E`, static `VC`/`CV`, and 100%-deterministic-prefix 2-slot tables.
