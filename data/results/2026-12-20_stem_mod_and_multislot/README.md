# Carrier-Stem vs. Modification Channel (`I290` + `dealt_rings(matched)`), Lossless 17-Unit Ring-2 Autokey, and Blind 3-Slot Decryption (I610 / WM16)

```toml
datum = "2026-12-20"
jmeno = "stem_mod_and_multislot"
rodina = "neon"
co = "Test four decryption and wheel-usage hypotheses with positive planted controls: (A1) whether a 5-axis word-modification vector (pref, bench, e_cls, i_cls, oa) carries a sequential plaintext message atop normalized carrier stems at lag+1..3 within page and at fixed stem pairs; (A2) whether physical f57v R1 + R3/R4 carrier-stem composition (generalizing the I290 single-line example f66r.5 with len>=2 cuts) beats 100x length-matched box.wheel.dealt_items.dealt_rings(..., matched=True) and a same-size top-N carrier-stem null on f66r, ZL_B, and IT_B; (B) lossless 99.87-99.98% 17-unit Ring-2 CT-autokey, PT-autokey, and Alberti progressive shifts across all 5! = 120 assignments of the five unwritten Ring-2 slots (closing I609 Test 2A's 35-39% dropped-char gap); and (C) a hand-built variable-length 2/3-slot word-expansion prototype (slot_expansion_wm16, WM16; Ring 2 used only for alphabet size 17) benchmarked on book-likeness plus a blind 3-slot SA bigram decoder verified on full and 30%-OOV planted WM16 Latin before running on ZL_B and IT_B across five natural languages."
otazka = "Does a 5-axis modification stream carry a standalone sequential message atop wheel carrier stems, does physical f57v R1+R3/R4 carrier-stem composition beat matched dealt rings on f66r and Currier B, do lossless 17-unit Ring-2 autokey or Alberti shifts survive once all 99.9% of characters are included, and does a static 3-slot (Naibbe-with-Seam) expansion cipher decrypt Currier B across five languages?"
mira = "Part A1: 100x within-page and within-(stem_i, stem_{i+k}) permutation-corrected CMI at lag+1..3 for full_mod and each axis (pref, bench, e_cls, i_cls, oa). Part A2: global and per-line coarse (+-15 deg) 2-piece carrier-stem coverage against 100x box.wheel.dealt_items.dealt_rings(..., matched=True) and a same-size top-N carrier-stem null. Part B: best-of-120 (5! special-slot assignments) Ring-2 mod-17 delta/sum H1, PT-autokey H1, and Alberti word-step/char-step H1 & IC against 100x shuffled-12 best-of-120. Part C: exact 44,998-letter Caesar round-trip, book-likeness (types, top50%, hapax%, H1, charH2, cross-seam MI), 3-slot coverage on ZL_B and f66r, and odd->even held-out 3-slot SA within_lift and cross_lift across five natural languages."
nula = "100x within-page and within-(stem_i, stem_{i+k}) shuffles plus planted 17-letter Caesar Latin in mod_i (A1); 100x length-matched dealt_rings(matched=True), same-size top-N ZL_B carrier-stem null, and planted 12|34 carrier-stem text (A2); 100x shuffled-12 best-of-120 Ring-2 permutations plus 30,000-letter planted CT-diff, PT-autokey, and Alberti k=3 Caesar Latin (B); matched-N ZL_B book statistics, within-page shuffled held-out Voynich, and both full and 30%-OOV planted WM16 Caesar Latin (C)."
kontrola = "Pre-registered plan.md committed before code. Tested on both ZL and IT (Currier B in A1/A2/C, plus f66r in A2 and Currier A in B), excluding adjacent exact repeats in A1. Every part passes its own positive planted Latin control at 100%: A1 planted full_mod +0.3453/+0.1158/+0.0593 b (100/100 at lag+1..3); A2 planted 12|34 stems 100/100 global (68.43% vs 35.06%) and 100/100 per-line (100.0% vs 56.11%); B planted ct_diff 100/100, pt_autokey 100/100, alberti exact k=3 (IC 0.0588->0.0773); C planted WM16 17/17+8/8+17/17 = 100% exact slot recovery on BOTH full (+0.4188 within / +0.5159 cross) and 30%-OOV masked (+0.4221 / +0.5014) runs. Limits: (1) Part A1 refutes a standalone sequential message in this specific 5-axis modification decomposition (full_mod retains the small lag+1 cross-space seam +0.068-0.074 b from I605/I607/I609, and the planted control encodes its 17 letters into (pref, e_cls, oa) leaving bench/i_cls unused). (2) Part A2 refutes whole-page/whole-book 2-piece (len>=2) R1+R3/R4 carrier-stem composition on f66r and Currier B without contradicting the isolated visual example f66r.5 (I290) or finer character-level rules. (3) Part B closes I609 2A's 35-39% dropped-char gap under a 17-unit lossless tokenization (0.02-0.13% dropped), assuming the 12 ordinary Ring-2 glyphs keep their physical order and 5 missing units occupy the 5 unwritten slots. (4) WM16 is a hand-built word-slot table using Ring 2 only for alphabet size 17 (independent of physical Ring-2 glyph order), and Part C's blind SA refutation holds for static monoalphabetic 3-slot expansion under this (S1, S2, S3) parser (70% coverage), not dynamic/homophonic or different word segmentations."
skript = "data/results/2026-12-20_stem_mod_and_multislot/stem_mod_and_multislot.py"
verdikt = "no"
vysledek = "All four hypotheses are refuted under their tested decompositions while every positive planted Latin control passes at 100%. (A1) Within-page modification CMI in Currier B (full_mod lag+1: +0.0735 b ZL / +0.0675 b IT, lag+2: +0.0119/+0.0117 b, lag+3: +0.0056/+0.0054 b) is ~5x smaller at lag+1 and ~10x smaller at lag+2..3 than a 17-letter Caesar stream planted into mod_i (+0.3453/+0.1158/+0.0593 b), reflecting the known 1-step cross-space seam (pref +0.015-0.016 b, e_cls +0.007 b) and flat local clustering (bench +0.011-0.014 b at lag+1 and lag+3); apparent o/a coupling at fixed stems (+0.022 b) collapses to zero within page (-0.0010 to +0.0007 b, 25-67/100). (A2) Physical f57v R1+R3/R4 carrier-stem composition (len>=2) falls below length-matched dealt_rings(matched=True) on f66r (2/100 global, 3/100 line), ZL_B (0/100, 0/100), and IT_B (0/100, 0/100) and below the same-size top-N carrier-stem null (42.9% vs 45.6% f66r; 46.5-47.4% vs 81.4-81.8% Currier B), while planted 12|34 carrier stems pass 100/100. (B) Lossless 99.87-99.98% 17-unit Ring-2 tokenization across all 5! = 120 assignments of the 5 unwritten slots fails across all 20 ZL/IT B&A rows for CT-diff (39-68/100), CT-sum (0-21/100), PT-autokey (12-50/100, flat ~4.086 b), and Alberti word/char shifts (destroying IC 0.083->0.059-0.061), whereas all three planted Latin controls pass (100/100, 100/100, exact k=3). (C) Hand-built 2/3-slot prototype slot_expansion_wm16 (44,998/44,998 round-trip, 70.0% ZL_B / 62.2% f66r 3-slot coverage) still under-produces hapax legomena (24.3% vs 68.4%; 1,645 vs 3,720 types) and over-produces cross-seam MI (0.842 b); blind 3-slot SA bigram decryption recovers 17/17+8/8+17/17 = 100% on both full and 30%-OOV planted WM16 Latin (+0.42 within / +0.50-0.52 cross lift) but gives strictly negative held-out cross_lift (-0.122 to -0.423 b) and gibberish across all 10/10 real ZL_B and IT_B x 5-language rows."
fakta = ["I610"]
skripty = ["data/results/2026-12-20_stem_mod_and_multislot/stem_mod_and_multislot.py"]
soubory = ["plan.md", "mod_channel.tsv", "i290_stem_matched.tsv", "ring2_full17_autokey.tsv", "wm16_summary.tsv", "blind_3slot_decrypt.tsv"]
data_v_gitu = true
vyplneno = "20 Dec 2026"
```

Pre-registered in [plan.md](plan.md) before placing [stem_mod_and_multislot.py](stem_mod_and_multislot.py) in this directory. Directly addresses open questions left by [I290](../../../docs/FAKTA.md), [I608](../2026-12-20_shift_and_wheel_1234/README.md), and [I609](../2026-12-20_state_layer_and_decryption/README.md).

## 1. Part A1 — Carrier-Stem vs. 5-Axis Modification Channel (`mod_channel.tsv`)

Testing RemoteFox's hypothesis of 4 Dec ("the wheel supplies a carrier stem, the message sits in its modification"): each word is decomposed into a normalized carrier stem (`qo-/o-` stripped before gallows, `sh->ch`, `e+->e`, `i+->i`, `a->o`) and a 5-axis modification vector `mod_i = (pref, bench, e_cls, i_cls, oa)`. Adjacent pairs with identical words (`w_i == w_{i+k}`) are excluded, and `100×` permutation-corrected CMI is computed both within page (`cond(page)`) and at fixed stem pairs (`cond(stem_i, stem_{i+k})`) at `lag+1..3`.

| Dataset | Axis | `lag+1` `page_ex` (`beat`) | `lag+2` `page_ex` (`beat`) | `lag+3` `page_ex` (`beat`) | `lag+1` `stems_ex` (`beat`) |
| --- | --- | ---: | ---: | ---: | ---: |
| `planted_latin_in_mod` | `full_mod` | **`+0.3453 b` (`100/100`)** | **`+0.1158 b` (`100/100`)** | **`+0.0593 b` (`100/100`)** | `+0.0494 b` (`100/100`) |
| `ZL_B` | `full_mod` | `+0.0735 b` (`100/100`) | `+0.0119 b` (`100/100`) | `+0.0056 b` (`88/100`) | `+0.0294 b` (`100/100`) |
| `IT_B` | `full_mod` | `+0.0675 b` (`100/100`) | `+0.0117 b` (`100/100`) | `+0.0054 b` (`93/100`) | `+0.0237 b` (`100/100`) |
| `ZL_B` / `IT_B` | `pref` (`qo-/o-/BARE`) | `+0.0148` / `+0.0160 b` | `+0.0080` / `+0.0109 b` | `+0.0088` / `+0.0028 b` | `+0.0399` / `+0.0391 b` |
| `ZL_B` / `IT_B` | `bench` (`sh`/`ch`) | `+0.0124` / `+0.0114 b` | `+0.0047` / `+0.0031 b` | `+0.0137` / `+0.0143 b` | `-0.0019` / `+0.0203 b` |
| `ZL_B` / `IT_B` | `e_cls` (`0/1/>=2`) | `+0.0071` / `+0.0071 b` | `+0.0030` / `+0.0033 b` | `+0.0006` / `+0.0022 b` | `+0.0057` / `+0.0031 b` |
| `ZL_B` / `IT_B` | `i_cls` (`0/1/>=2`) | `+0.0035` / `+0.0034 b` | `+0.0010` / `+0.0007 b` | `+0.0005` / `-0.0000 b` | `+0.0013` / `+0.0015 b` |
| `ZL_B` / `IT_B` | `oa` (`o` vs `a`) | **`-0.0007` / `-0.0010 b`** (`34/25`) | **`-0.0002` / `-0.0009 b`** (`50/25`) | **`+0.0007` / `-0.0014 b`** (`67/30`) | `+0.0223` / `+0.0215 b` (`100/100`) |

- **Key diagnostic:** Conditioning only on `(stem_i, stem_{i+1})` produces an apparent `o/a` signal (`+0.022 b`, `100/100`), **which collapses completely to zero once stratified by `page` (`-0.0010` to `+0.0007 b`)** — pure page/section mixture.
- Within page, `full_mod` retains a small `lag+1` signal (`+0.068–0.074 b`), roughly `5×` smaller than a 17-letter Latin stream planted into `mod_i` (`+0.345 b`), and drops `10×` below planted Latin at `lag+2..3` (`+0.012 / +0.005 b` vs `+0.116 / +0.059 b`). The per-axis breakdown shows this reflects the known 1-step cross-space seam (`pref`, `e_cls`, cf. `I605`/`I607`/`I609`) plus flat local clustering (`bench` at `lag+3 >= lag+1`), not a standalone sequential message carried in these five modification axes.

## 2. Part A2 — Physical `f57v` `R1 + R3/R4` Carrier-Stem Composition vs. `dealt_rings(matched=True)` (`i290_stem_matched.tsv`)

Normalizing `f57v` Ring 1 and Ring 3/4 pieces (whole items plus prefix/suffix cuts of length `>= 2`, no unconstrained single-letter Ring-4 tiling) to the same carrier-stem alphabet, we test coarse (`±15°`) single-position `12|34` composition on `f66r`, `ZL_B`, and `IT_B` against `100×` length-matched `box.wheel.dealt_items.dealt_rings(..., matched=True)` and a same-size top-N `ZL_B` carrier-stem null (matching the number of distinct stems hit by `f57v`):

| Target | `n_tokens` | `distinct_stems` | `cov2p%` | `topN_stem_null%` | `best_global%` vs `matched` (`beat`) | `best_line%` vs `matched` (`beat`) |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `planted_i290_stems` | `3,652` | `1,762` | `100.00%` | `NA` | **`68.43%` vs `35.06%` (`100/100`)** | **`100.00%` vs `56.11%` (`100/100`)** |
| `f66r_stems` | `294` | `49` | `42.86%` | `45.58%` | `21.09%` vs `25.91%` (**`2/100`**) | `33.67%` vs `35.99%` (**`3/100`**) |
| `ZL_B_stems` | `23,188` | `375` | `46.46%` | `81.81%` | `24.59%` vs `29.75%` (**`0/100`**) | `36.90%` vs `39.29%` (**`0/100`**) |
| `IT_B_stems` | `22,823` | `385` | `47.39%` | `81.38%` | `25.11%` vs `30.34%` (**`0/100`**) | `37.72%` vs `40.11%` (**`0/100`**) |

- Planted `12|34` carrier stems pass **`100/100`** on both global and per-line single-position coverage.
- Real `f57v` falls **below** both length-matched `dealt_rings(matched=True)` (`0–3/100`) and the same-size top-N carrier-stem null (`42.9%` vs `45.6%` on `f66r`; `46.5–47.4%` vs `81.4–81.8%` on Currier B). This refutes generalizing the `I290` (`f66r.5`) 2-piece carrier-stem composition to `f66r` or Currier B under `len>=2` pieces, without contradicting `f66r.5` as an isolated single-line example.

## 3. Part B — Lossless (`99.9%`) 17-Unit Ring-2 Autokey & Alberti Progressive Shifts (`ring2_full17_autokey.tsv`)

To close the `35.3–39.0%` dropped-character gap of `I609` Test 2A, we tokenize `99.87–99.98%` of `ZL/IT` Currier B and A into 17 units (`12` fixed physical Ring-2 signs `o, l, d, r, x, k, m, f, t, s, y, e` with `p->f`, `q->x`, plus the `5` missing units `ch, sh, a, i, n` searched exhaustively over **all `5! = 120` assignments** to the five unwritten Ring-2 slots `v, @169;v, @170;, @171;, @172;`; gallows-bench ligatures split as `ckh->ch+k`, `cth->ch+t`, `cph/cfh->ch+f`). Real fixed-12 best-of-120 is compared against `100×` shuffled-12 best-of-120:

| Dataset | Coverage | `ct_diff` (`beat`) | `ct_sum` (`beat`) | `pt_autokey` (`beat`) | `alberti_word` (`IC`) | `alberti_char` (`IC`) |
| --- | ---: | --- | --- | --- | --- | --- |
| `planted_latin` (30k) | `100.00%` | **`3.8434 vs 4.0171` (`100/100`)** | — | **`3.8446 vs 4.0868` (`100/100`)** | — | **`recovered k=3` (`0.0588 -> 0.0773`)** |
| `ZL_B` | `99.98%` | `3.7466 vs 3.7666` (`68/100`) | `3.8874 vs 3.7775` (`0/100`) | `4.0868 vs 4.0865` (`22/100`) | `4.0565` (`0.0827 -> 0.0614`) | `4.0873` (`0.0827 -> 0.0588`) |
| `IT_B` | `99.98%` | `3.7513 vs 3.7604` (`66/100`) | `3.8906 vs 3.7874` (`0/100`) | `4.0869 vs 4.0865` (`12/100`) | `4.0549` (`0.0827 -> 0.0615`) | `4.0872` (`0.0827 -> 0.0588`) |
| `ZL_A` | `99.87%` | `3.8613 vs 3.8477` (`39/100`) | `3.8665 vs 3.8428` (`17/100`) | `4.0860 vs 4.0860` (`50/100`) | `4.0457` (`0.0861 -> 0.0623`) | `4.0870` (`0.0861 -> 0.0588`) |
| `IT_A` | `99.89%` | `3.8624 vs 3.8507` (`39/100`) | `3.8660 vs 3.8420` (`21/100`) | `4.0864 vs 4.0859` (`16/100`) | `4.0444` (`0.0863 -> 0.0624`) | `4.0871` (`0.0863 -> 0.0588`) |

- All three 30,000-letter planted Latin controls pass cleanly (`100/100` on `ct_diff` and `pt_autokey`; exact `k = 3` recovery on Alberti with IC rising `0.0588 -> 0.0773`).
- All 20 real Voynich rows fail with `0.02–0.13%` dropped characters: `ct_diff` and `ct_sum` do not beat shuffled Ring-2 order (`0–68/100`), `pt_autokey` stays at uniform maximum entropy (`~4.086 b` vs `log2(17) = 4.0875 b`), and Alberti progressive shifts destroy IC (`0.083–0.086 -> 0.059–0.062`) and inflate `H1` to `4.04–4.09 b`.

## 4. Part C — Multi-Slot Prototype `slot_expansion_wm16` (`WM16`) & Blind 3-Slot SA Decryption (`wm16_summary.tsv`, `blind_3slot_decrypt.tsv`)

### 4.1 `slot_expansion_wm16` (`WM16`) benchmark
**Explicit classification:** `slot_expansion_wm16` is a hand-built variable-length 2- or 3-slot word-slot table (using Ring 2 **only** via the alphabet size 17, independent of physical Ring-2 glyph order), with deterministic spaces after every `S3` closing slot and a 1-step gallows-prefix seam.
- **Round-trip:** `44,998/44,998` exact Caesar Latin round-trip (`16,622` cipher words, `2.707` plaintext letters/word, `70.7%` 3-slot words, `7,395` unique `(state, word)` pairs).
- **3-slot coverage:** `70.0%` of `ZL_B` tokens and `62.2%` of `f66r` tokens fit the `(S1, optional S2, S3)` slot grammar (up from `WM15B`'s `39.7%` / `31.3%`).
- **Book-likeness vs. matched-N `ZL_B` (`N = 16,622`):** `WM16` produces `1,645` types vs `3,720` in `ZL_B`, `top50 = 155` vs `99`, **`hapax = 24.3%` vs `68.4%`**, `H1 = 9.477` vs `9.603`, `charH2 = 2.288` vs `1.998`, and `cross_seam_MI = 0.8422 b` (`within_MI = 0.3085 b`). Even with 3-slot expansion, a static single-table cipher still severely under-produces hapax legomena and over-produces cross-space MI compared to Currier B.

### 4.2 Blind 3-slot (Naibbe-with-Seam) SA bigram decryption (`odd → even` held-out)

| Source | Target language | Recovered / Mode | Held-out `within_lift` | Held-out `cross_lift` | Shuffled `cross_lift` | Sample decoded |
| --- | --- | --- | ---: | ---: | ---: | --- |
| `planted_wm16_latin` | `latin_caesar` | **`17/17+8/8+17/17`** | **`+0.4188 b`** | **`+0.5159 b`** | `NA` | `caesarbellumgallicumiciu` (exact) |
| `planted_wm16_30pct_oov` | `latin_caesar` | **`17/17+8/8+17/17`** | **`+0.4221 b`** | **`+0.5014 b`** | `NA` | `30%` words masked to `UNK` |
| `ZL_B` (5 languages) | `la / it / de / cs / es` | `blind_14+12+16` | `+0.1189` to `+0.3234 b` | **`-0.1217` to `-0.2501 b`** | `-0.3821` to `-0.5897 b` | `r?p e?l ne l?o i?e c?i en...` |
| `IT_B` (5 languages) | `la / it / de / cs / es` | `blind_14+12+16` | `+0.1537` to `+0.2751 b` | **`-0.1621` to `-0.4230 b`** | `-0.4938` to `-0.7963 b` | `c?l e?p ne d?o i?e r?i ec...` |

- The blind 3-slot SA solver recovers **`100.0%`** (`17/17 + 8/8 + 17/17`) of all three slot tables on planted `WM16` Latin **even when `30%` of ciphertext words are masked to `UNK`** (matching `ZL_B`'s `70.0%` 3-slot coverage), producing strong positive lift both within words (`+0.42 b`) and across word boundaries (`+0.50–0.52 b`).
- On real `ZL_B` and `IT_B` across all five natural languages (`10/10` rows), SA finds positive `within_lift` (`+0.12` to `+0.32 b`) by aligning Voynich internal slot phonotactics to language bigrams, **yet `heldout_cross_lift` is strictly negative across all 10/10 rows (`-0.122` to `-0.423 b`)** and produces unreadable output. (Real `heldout_cross_lift` remains above within-page shuffled `shuf_cross_lift`, `-0.382` to `-0.796 b`, because real word order retains the `S3[i] -> S1[i+1]` cross-space seam, without matching natural-language cross-word bigrams.)
- Together with `I609` Test 2D (`20/20` negative `within_lift` on 2-slot `VC`/`CV` decryption), this refutes static 2-slot and 3-slot monoalphabetic expansion ciphers under this word-slot segmentation across five European languages.
