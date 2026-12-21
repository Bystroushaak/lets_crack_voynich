# Pre-Registration Plan: Testing the Word-to-Word Differential Change Reader (`I446` Unmeasured Hypothesis) Against Exact Seam-Preserving Triple Shuffles (I619)

**Date:** 2026-12-21  
**Allocated fact code:** `I619`  
**Script to be written after this commit:** `data/results/2026-12-21_word_diff_reader/word_diff_reader.py`  
**Seed:** `20261221`

## 0. Disclosures and Scope
- **`box.wheel` usage:** Text-level differential cipher test only; **does not call `box.wheel` or test `f57v` geometry.**
- **Discovery honesty:** 100% blind pre-registration. Neither the differential change metrics nor the triple-shuffle nulls nor the differential SA decryption have been run or inspected on any manuscript corpus prior to this commit.
- **Transcription independence:** `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication).
- **Single focused question (`I446` unmeasured hypothesis):** At the end of `I446`, the unmeasured stateful hypothesis was noted: *"the list of output words is real (`I443`), but an entry is not chosen by the plaintext alone; what is written is a pair (state left by the word before, content) and the repeated neighbours `qokeedy qokeedy` are the state standing still. A reader for it would read the CHANGE between neighbouring words (which unit changed, from what to what) as the symbol, the repeated word as 'no change', and would be judged against `seam` first."* Compare `I36` (`end[i-1] -> word[i+1] | word[i]`), `I448` (`0.8-1.8%` exact adjacent repeats), `I213` (edit-distance 1-2 babble), `I609`/`I610` (character-level Ring-2 differential), and `I618` (2-state polyalphabetic EVA substitution). `I619` tests directly whether the word-to-word change stream `d_t = diff(w_{t-1} -> w_t)` carries sequential plaintext information beyond any 1-step word Markov / seam process.

## 1. Corpora, Fold Split, and Two Differential Change Encodings
- **Corpora:** `ZL_B`, `IT_B`, `TOKEN_AGREED_B` (exact matching token at `(folio, line_idx, word_idx)`), `ZL_A`, `IT_A`, plus Hand 2 and Hand 3 slices of `ZL_B` and `IT_B`. Uncertain tokens (`w.uncertain`) excluded.
- **Fold split:** Strictly by numeric folio parity (`odd` vs `even`, keeping recto and verso of the same folio in the same fold). Primary evaluation: fit transition tables / SA keys on `odd` folios, score strictly out-of-sample on `even` folios (reverse `even -> odd` also reported for Part A).
- **Deterministic 4-slot word decomposition `(pref, core, ei, end)`:**
  1. `pref`: `"qo"` if starts with `"qo"`, `"sh"` if `"sh"`, `"ch"` if `"ch"`, `"o"` if starts with `"o"` and `len > 1`, else `""`.
  2. `core`: first matching anchor in the remainder after `pref` from `("ckh", "cth", "cph", "cfh", "sh", "ch", "k", "t", "p", "f", "d", "s", "l", "r", "y")`, else `"NONE"`.
  3. `ei`: `(min(2, w.count("e")), min(2, w.count("i")))`.
  4. `end`: longest matching suffix from `("edy", "dy", "ey", "y", "aiin", "ain", "in", "ol", "or", "al", "ar", "am", "om", "s", "l", "r", "n", "d", "o")`, else `"OTHER"`.
- **Two differential change alphabets on every within-line adjacent pair `(w_{t-1}, w_t)`:**
  1. **`DIFF_MASK16` (`16` symbols, `0..15`):** `0` iff `w_{t-1} == w_t` (`SAME`); otherwise 4-bit mask `(pref_chg << 3) | (core_chg << 2) | (ei_chg << 1) | end_chg` (if `w_{t-1} != w_t` yet all 4 parsed slots match, set `ei_chg = 1` so `0` strictly means exact repeat).
  2. **`DIFF_OP17` (`17` directional symbols):** `"SAME"` if `w_{t-1} == w_t`; if exactly 1 slot changes, directional op (`"P_"+pref2`, `"C_"+core2`, `"E_UP"/"E_DN"/"I_UP"/"I_DN"/"EI_CHG"`, or `"D_"+end2`); if `>= 2` slots change, `"M"+str(mask)+"_"+end2`; mapped to the top 16 labels on `odd` folios plus `"OTHER"`.

## 2. Exact Seam-Preserving Triple-Shuffle Nulls (`TRIPLE_SHUF`)
- On every within-line consecutive word triple `(w_{t-1}, w_t, w_{t+1})` whose middle word `w_t` occurs `>= 2` times in the held-out fold, define incoming change `d_in = diff(w_{t-1}, w_t)` and outgoing change `d_out = diff(w_t, w_{t+1})`.
- **Two exact seam-preserving nulls (`200x` each on held-out `even` folios):**
  1. **`TRIPLE_SHUF_CORPUS`:** Randomly permute outgoing successors `w_{t+1}` among all triples sharing the exact same middle word `w_t` across the held-out fold. Preserves `100%` of every adjacent pair `(w_{t-1}, w_t)` and `(w_t, w_{t+1})`, `100%` of the seam, `100%` of `I448` repeats, `100%` of `I605`/`I607` lag-1 pairs, and `100%` of `P(d_in | w_t)` and `P(d_out | w_t)` — destroying ONLY cross-word differential dependence `I(d_in; d_out | w_t)`.
  2. **`TRIPLE_SHUF_PAGE`:** Randomly permute `w_{t+1}` ONLY among triples sharing the exact same `(folio, w_t)` — additionally preserving `100%` of page/folio vocabulary drift (`I112`)! (Evaluated on the subset of triples where `(folio, w_t)` occurs `>= 2` times.)

## 3. Measurements
- **Metric 1 — Model-free held-out differential predictability (`odd -> even`, Laplace `alpha = 1.0`, bits per triple):**
  - `H_base = H(d_out)` (held-out unigram entropy of `d_out` on `even` triples, using `odd` probabilities).
  - `H_bg = H(d_out | d_in)` (held-out bigram cross-entropy of `d_out` given `d_in`, learned on `odd` folios).
  - `gain_bg = H_base - H_bg` on real `even` triples vs `200x TRIPLE_SHUF_CORPUS` (`excess_corpus = gain_bg_real - mean(gain_bg_shuf)`, rank `/200`) and vs `200x TRIPLE_SHUF_PAGE` (`excess_page`, rank `/200`).
  - Also report reverse fold `even -> odd` and direct plug-in / bias-corrected conditional mutual information `CMI_excess = I(d_in; d_out) - mean_shuf(I(d_in; d_out))`.
- **Metric 2 — Calibrated blind SA decryption of the differential stream (`ZL_B`, `IT_B`, 5 reference languages, `odd -> even`):**
  - For both `DIFF_MASK16` (16 symbols -> top 16 folded letters) and `DIFF_OP17` (17 symbols -> top 17 folded letters), run deterministic `zlib.crc32`-seeded, event-scaled SA (`6` restarts x `12,000` steps) on `odd` `(d_in, d_out)` bigrams for `latin_caesar`, `italian_boccaccio`, `german_ackermann`, `czech_dalimil`, and `spanish_lucanor`.
  - Score `heldout_lift = (LL_bg - LL_ug) / n_triples` on real `even` triples AND on `10x TRIPLE_SHUF_CORPUS` (refitting SA on `10x` shuffled `odd` triples or scoring the real-trained key on `10x` shuffled `even` triples — specifically, refit SA cleanly on `10x` `TRIPLE_SHUF_CORPUS` pairs so `delta_sa_vs_trshuf = lift_real - mean(lift_trshuf_10)` controls 100% for both symbol-frequency `h2` and SA optimization!).
  - Inspect decoded sample text on the highest-scoring row.

## 4. Calibrated Synthetic Controls
All built on the real `ZL_B` folio/line skeleton (`odd`/`even` parity preserved):
1. **`PLANT_DIFF_LATIN_CLEAN` (100% round-trip positive control):** Encrypt continuous 16-letter folded Caesar Latin (`latin_caesar.txt`) as `DIFF_MASK16` operations applied sequentially to 4-slot Voynich-like words (`600` possible types, `m = 0` -> exact repeat). Verify `100%` exact round-trip `DIFF_MASK16(w_{t-1}, w_t) == m`. Must clear `>= 190/200` on BOTH `TRIPLE_SHUF_CORPUS` and `TRIPLE_SHUF_PAGE` with `excess_corpus >= +0.15 b/triple`, AND SA decryption must recover Latin with `delta_sa_vs_trshuf >= +0.20 b/triple`.
2. **`PLANT_DIFF_LATIN_15NOISE` (15% symbol noise positive control):** Same differential Latin encryption with `15%` independent random symbol corruptions. Must still clear `>= 190/200` vs `TRIPLE_SHUF_CORPUS` and `TRIPLE_SHUF_PAGE`.
3. **`PLANT_M1_WORD` (negative control):** 1-step Markov chain over real `ZL_B` words within each folio (preserving seam and adjacent-pair frequencies, zero differential plaintext). Must NOT pass `>= 190/200` vs `TRIPLE_SHUF_CORPUS` or `TRIPLE_SHUF_PAGE`.
4. **`PLANT_PAGE_SHUF` (negative control):** Words shuffled randomly within each `ZL_B` folio (preserving page/folio vocabulary drift `I112`, zero sequential order). Must NOT pass `>= 190/200` vs `TRIPLE_SHUF_PAGE`.

## 5. Pre-Registered Decision Criteria
- **`H_diff_signal` (model-free differential memory above seam & `M1_word`):** Passes iff either `DIFF_MASK16` or `DIFF_OP17` clears `>= 190/200` against BOTH `TRIPLE_SHUF_CORPUS` AND `TRIPLE_SHUF_PAGE` on BOTH `ZL_B` and `IT_B`, with `excess_page >= +0.01 b/triple` and the same positive direction on the reverse fold `even -> odd` (with all 4 synthetic controls passing their calibrated gates).
- **`H_diff_decrypt` (differential SA decryption):** Passes iff either `DIFF_MASK16` or `DIFF_OP17` achieves `delta_sa_vs_trshuf >= +0.05 b/triple` (`>= 3 SD` of `10x TRIPLE_SHUF_CORPUS`) on BOTH `ZL_B` and `IT_B` in the same language (with `PLANT_DIFF_LATIN_CLEAN` passing `>= +0.20 b/triple` and readable output).

## 6. Planned Output Files
- `plan.md` (this file, committed before code)
- `word_diff_reader.py`
- `diff_triple_tests.tsv`
- `diff_sa_decryption.tsv`
- `README.md`
