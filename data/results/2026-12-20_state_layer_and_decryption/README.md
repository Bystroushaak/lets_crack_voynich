# Gallows Prefix State Law, Four Decryption-Class Benchmarks, and Ring-2 5-Operation Machine (I609)

```toml
datum = "2026-12-20"
jmeno = "state_layer_and_decryption"
rodina = "neon"
co = "Measure the 1-step cross-space state law governing gallows prefixes {qo-, o-, BARE} + sh override across ZL, IT, and ZL∩IT; benchmark four decryption classes each preceded by its own positive planted Latin control (Ring-2 mod-17 differential cipher, 4-quadrant END unwinding completing I606, pure-adjacent H<->E residual symmetry with SVD-rank decay, and blind VC/CV syllable SA decryption across five languages); and build Working Machine #15B (a 100% round-trip Ring-2 5-operation stateful cipher on box.wheel.Wheel)."
otazka = "Is the gallows prefix {qo-, o-, BARE} strictly a 1-step local state switch (without longer running memory), do any of four direct decryption classes survive positive-control-verified tests on Currier B/A, and how much of f66r/Currier B is covered by a full-flow Ring-2 5-operation reversible prototype?"
mira = "Part 1: odd->even held-out accuracy and cross-entropy H_ce for nested models M0..M9, 200x within-stratum permutation-corrected CMI I(prefix; target | prev_last, prev_sh, cur_gallows), and cross-space vs within-word MI drop after collapsing {qo-, o-, BARE} + sh->ch. Part 2: 200x Ring-2 slot permutations on mod-17 delta H and MI (2A); odd->even Hungarian END unwinding delta MI (2B); pure-adjacent R_within vs R_cross_adj cosine across drop_top_svd=0..4 and odd==even bijection agreement (2C); odd->even held-out VC/CV SA within-lift and cross-lift across 5 languages (2D). Part 3: exact round-trip over 40,000 folded Caesar letters, planted state-rule recovery, and direct f66r / ZL_B vocabulary hit rate."
nula = "200 within-stratum permutations (Part 1), 200 random Ring-2 slot permutations and 30,000-letter planted Ring-2 differential Latin (2A), planted cyclic END-shift control (2B), 8x column-shuffled page-mixture subtraction + 100 random permutations + planted 16-char continuous Latin (2C), page-shuffled held-out Voynich + planted VC and CV Caesar Latin (2D), and 40,000-letter round-trip + state-detector check on WM15B ciphertext (Part 3)."
kontrola = "Both transcriptions (ZL, IT), firm agreed lines (ZL∩IT), Currier B and A separately, line-initial gallows separated by letter (k/t/p/f), and positive planted controls verified for every test (2A: 200/200 lower H & higher MI; 2B: +0.0961 b; 2C: 16/16 odd==even through drop_top_svd=4; 2D: 26/26 exact recovery on both VC and CV Latin; Part 3: 40,000/40,000 round-trip and 3,979/3,979 = 100% state-rule hits). Limits: (1) Part 1 explains ~14% of prefix entropy (H_ce 1.48->1.27 b); the remaining ~1.27 b is not carried by prev_gal_pref, prev2, cur_END, or line_pos. (2) Part 2 refutes those four specific static/1-step decryption classes (not arbitrary multi-step stateful wheel readers). (3) Working Machine #15B's fixed 867-pair 2-slot vocabulary covers 39.7% of ZL B (31.3% of f66r) and does not generate longer multi-segment bodies (qokeeody, chckhedy) or decode the manuscript."
skript = "data/results/2026-12-20_state_layer_and_decryption/state_layer_and_decryption.py"
verdikt = "partial"
vysledek = "Part 1 establishes a strict 1-step cross-space state law for interior gallows prefixes {qo-, o-, BARE}: M4 (prev_last + prev_sh + cur_gallows) reaches held-out accuracy 59.35% ZL / 59.95% IT / 60.91% ZL∩IT (H_ce 1.273 / 1.284 / 1.247 b vs M0 1.481 / 1.476 / 1.445 b), while M6..M9 (prev_gal_pref, prev2_last, cur_END, line_pos) fail to improve H_ce; unbiased CMI on cur_END is +0.0174/+0.0186 b (1.2% of prefix entropy), and collapsing {qo-, o-, BARE} + sh->ch (+ qo->-) drops cross-space I(END[i-1]; HEAD[i]) by 34.7% ZL B / 35.0% IT B / 35.6% ZL∩IT B (29.0-29.9% A) vs 8.7-11.6% within words. Part 2 cleanly refutes four decryption classes with 100% verified positive controls: (2A) Ring-2 mod-17 differential cipher (11-28/200 lower H across all 8 ZL/IT rows vs planted 200/200), (2B) 4-quadrant END unwinding (-0.0021/+0.0016 b B, -0.0185/-0.0174 b A vs planted +0.0961 b, closing the counterpart to I606), (2C) 1:1 same-alphabet H<->E coding (odd==even 0-3/16 and 92.7% of pure-adjacent Rc energy in top 4 SVD modes vs planted 16/16), and (2D) static VC and CV syllable SA decryption across 5 languages (negative within_lift across all 20/20 ZL/IT rows vs planted 26/26 in both polarities). Part 3 verifies Working Machine #15B (ring2_ops_wm15b on box.wheel.Wheel Ring 2) at 40,000/40,000 round-trip and 3,979/3,979 (100%) planted state-rule recovery, hitting 39.7% of ZL B words (31.3% of f66r; 5/7 state-rule transitions on f66r.2)."
fakta = ["I609"]
skripty = ["data/results/2026-12-20_state_layer_and_decryption/state_layer_and_decryption.py"]
soubory = ["plan.md", "state_prefix_rules.tsv", "state_prefix_models.tsv", "state_prefix_cmi.tsv", "state_strip_mi.tsv", "ring2_diff.tsv", "end_unwinding.tsv", "bipartite_symmetry.tsv", "syllable_decrypt.tsv", "wm15b_prototype.tsv"]
data_v_gitu = true
vyplneno = "20 Dec 2026"
```

Pre-registered in [plan.md](plan.md) before placing [state_layer_and_decryption.py](state_layer_and_decryption.py) in this directory. Builds directly on [I605](../2026-12-19_sh_forward_qo/README.md), [I606](../2026-12-20_twotrack_quadrants/README.md), [I607](../2026-12-20_end_forward_e/README.md), and [I608](../2026-12-20_shift_and_wheel_1234/README.md).

## 1. Part 1 — Exact 1-Step Gallows Prefix State Law (`{qo-, o-, BARE}` + `sh` Override)

### 1.1 Transition law across `ZL_B`, `IT_B`, `ZLandIT_B`, and `ZL_A` (`state_prefix_rules.tsv`)
On interior gallows-headed words (`k, t, p, f`, excluding exact repeats), the preceding word's last character and `sh` opening select the prefix class `{qo-, o-, BARE}`:
- After `-y` or `-d`: **`qo-`** dominates in Currier B (`56.6–58.8%` ZL/IT/ZL∩IT; after `sh...-y`: **`67.3–69.8%`**).
- After `-n`, `-r`, or `-s`: **`o-`** dominates (`-n`: `74.8–77.2%` B, `56.4%` A; bare `k/t` after `-n` drops to **`3.7–4.1%`** in B; `-r`: `69.2–69.7%` B, `64.8%` A).
- After `-l` or `-o`: **`BARE`** leads (`-l`: `41.1–42.8%` ZL/IT B; `-o`: `42.7–54.6%` B, `70.6%` A).
- **`sh` override (`I605`):** initial `sh` overrides `-n`, `-r`, and `-l` alike, lifting `qo-` from `17–20%` (`oth`) to **`52.9–62.5%` after `sh...-n`**, **`43.4–48.4%` after `sh...-r`**, and **`48.6–60.8%` after `sh...-l`** in Currier B (and `60.0%` after `sh...-n`, `53.6%` after `sh...-r` in Currier A).
- **Line-initial split (`i = 0`, anti-illusion):** pooled line-initial gallows look `62–63% BARE`, but splitting by gallows shows `p` (`99.5–99.7% BARE`), `f` (`88.2–100% BARE`), and `t` (`76.0–76.1% BARE`) drive this, whereas line-initial **`k`** is **`67.1–71.4% qo-`** (`42.2%` in A).

### 1.2 Held-out `odd → even` model hierarchy `M0..M9` (`state_prefix_models.tsv`)
No feature beyond 1-step `M4 (prev_last + prev_sh + cur_gallows)` improves held-out cross-entropy `H_ce` (bits):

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
After `200×` within-stratum `(prev_last, prev_sh, cur_gallows)` permutation bias subtraction, the true excess CMI carried by `{qo-, o-, BARE}` about `cur_END` is only **`+0.0174 b` ZL / `+0.0186 b` IT** (`1.2%` of prefix entropy; `prev_gal_pref`: `+0.0112 / +0.0127 b`; `prev2_last`: `+0.0071 / +0.0066 b`; `next_HEAD | cur_END`: `+0.0293 / +0.0249 b`).

Collapsing `{qok,ok,k}->K`, `{qot,ot,t}->T`, `{qop,op,p}->P`, `{qof,of,f}->F`, `{ch,sh}->CH`, and `qo->-` removes **`34.7–35.6%`** of cross-space `I(END[i-1]; HEAD[i])` in Currier B (`29.0–29.9%` in A) versus only **`8.7–11.6%`** of within-word `I(HEAD[i]; END[i])`:

| Dataset | Cross raw (b) | Cross collapsed (b) | Cross drop% | Within raw (b) | Within collapsed (b) | Within drop% |
|---|---:|---:|---:|---:|---:|---:|
| `ZL_B` | 0.2844 | 0.1858 | **-34.7%** | 0.2903 | 0.2651 | -8.7% |
| `IT_B` | 0.2674 | 0.1737 | **-35.0%** | 0.2532 | 0.2286 | -9.7% |
| `ZLandIT_B` | 0.2803 | 0.1804 | **-35.6%** | 0.2779 | 0.2456 | -11.6% |
| `ZL_A` | 0.2215 | 0.1554 | **-29.9%** | 0.3316 | 0.3007 | -9.3% |
| `IT_A` | 0.1998 | 0.1419 | **-29.0%** | 0.2983 | 0.2686 | -9.9% |

## 2. Part 2 — Four Decryption-Class Benchmarks (All Positive Controls Verified, All Four Refuted `✖`)

### 2.1 Test 2A — Physical Ring-2 `mod 17` differential cipher (`ring2_diff.tsv`)
- **Planted 100% round-trip Latin (`30,000` letters on Ring 2):** `real_H = 3.8441` vs `perm 4.0328` (**`200/200` lower**), `real_MI = 0.4510` vs `perm 0.0572` (**`200/200` higher**).
- **Real Voynich (all 8/8 rows: `ZL/IT × B/A × continuous/within_word`):** `real_H` is *higher* than permuted Ring-2 order (`beat_lower_H = 11/200 to 28/200`; `beat_higher_MI = 102–172/200`) → **`✖`**.

### 2.2 Test 2B — 4-quadrant `END[i]` Hungarian unwinding, completing `I606` (`end_unwinding.tsv`)
- **Planted cyclic `END`-shift control:** `I_raw = 0.1168 → I_unwound = 0.2130` (**`+0.0961 b`**, `55/68` non-identity columns).
- **Real Voynich (`odd → even`):** `ZL_B -0.0021 b` (`5/68`), `IT_B +0.0016 b` (`6/68`), `ZL_A -0.0185 b`, `IT_A -0.0174 b` → **`✖`**. Together with `I606` (`HEAD`), both halves of 4-quadrant word-part polyalphabetic permutation are closed.

### 2.3 Test 2C — Pure-adjacent `H ↔ E` residual symmetry and SVD rank (`bipartite_symmetry.tsv`)
- **Planted 16-char continuous Latin:** `odd == even` bijection agrees **`16/16`** through `drop_top_svd = 4` (`heldout_cos = +0.872 to +0.965`, `100/100`; `svd4_Rc = 76.8%`).
- **Real Voynich B (`ZL_B`, `IT_B`):** `92.7%` of pure-adjacent `Rc_adj` energy lies in the top 4 SVD modes in both editions (4-state channel), `odd == even` bijection agreement is **`0–3/16`**, and after `drop_top_svd = 4` held-out cosine drops to `0.0952` (`91/100`) ZL and `0.0572` (`81/100`) IT → **`✖`** for 1:1 same-alphabet 2-letter-per-word coding.

### 2.4 Test 2D — Blind `VC` and `CV` syllable SA decryption across 5 languages (`syllable_decrypt.tsv`)
- **Planted positive controls (Caesar Latin):** **`VC`** recovers **`10/10 + 16/16` (`26/26`)** (`within_lift = +0.2158 b`, readable Latin); **`CV`** recovers **`10/10 + 16/16` (`26/26`)** (`within_lift = +0.1576 b`, readable Latin).
- **Real Voynich B (all 20/20 rows: `2 polarities × ZL/IT × 5 languages`):** `within_lift` is **negative in all 20/20 rows** (`-0.0705` to `-0.5431 b`), no language separates cleanly from the others, and decoded lines are gibberish → **`✖`** for static monoalphabetic `VC` or `CV` syllable coding after prefix stripping.

## 3. Part 3 — Working Machine #15B (`ring2_ops_wm15b`, `wm15b_prototype.tsv`)

Anchored directly to `box.wheel.Wheel(discs="12|34")` Ring 2 (`17` signs = `12` ordinary + `5` unwritten special signs `v, @169;v, @170;, @171;, @172;` mapped to missing manuscript chunks, with mechanical space after every `t_i` and strict 1-step carried state `S ∈ {BARE, o-, qo-}`):
- **Round-trip:** **`40,000/40,000`** folded Caesar Latin letters decoded exactly from ciphertext alone (`867` unambiguous `(state, word)` pairs).
- **End-to-end planted state check:** the Part-1 state-rule detector hits **`3,979/3,979` (`100.0%`)** on `ring2_ops_wm15b`'s own ciphertext (`sample`: `sham oar yey qofol ckhedy deey cpham ckhedy lain deey lain ldy`).
- **Direct manuscript check (honest ceiling):** exact 867-word vocabulary matches **`9,206/23,188` (`39.7%`)** of `ZL_B` tokens and **`92/294` (`31.3%`)** of `f66r` tokens (`5/7` gallows state transitions on `f66r.2`), leaving ~60% of longer multi-segment words (`qokeeody`, `chckhedy`, `otchedy`) outside this 2-slot vocabulary.

## 4. Open Limits and Next Construction Direction

- The 1-step gallows prefix rule captures `35%` of cross-space MI and `59–61%` held-out prefix accuracy (`-0.21 b`), leaving `~1.27 b` of prefix variation unexplained by `prev_gal_pref`, `prev2`, `cur_END`, or `line_pos`.
- Closing `2A–2D` rules out static 1:1 / `VC` / `CV`, `mod 17` differential, and 4-quadrant `END` (alongside `I606` `HEAD`) word-part permutations; a viable `f57v` machine must generate variable-length multi-segment bodies (`qokeeody`, `chckhedy`) from discrete Ring-2/Ring-4 steps rather than a fixed 2-slot table.
