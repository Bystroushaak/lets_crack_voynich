# Pre-Registration Plan: Explicit Carried-State Model (`K = 2..4` HMM), 2-State Polyalphabetic SA Decryption, and State-Switched `f57v` `12|34` Wheel Phases (I618)

**Date:** 2026-12-21  
**Allocated fact code:** `I618`  
**Script to be written after this commit:** `data/results/2026-12-21_stateful_hidden_mode_and_decryption/stateful_hidden_mode_and_decryption.py`  
**Seed:** `20261221`

## 0. Disclosures and Scope
- **`box.wheel` usage:** Parts 1 and 2A are text-level analyses; **Part 2B explicitly calls `box.wheel.Wheel(discs="12|34")` and `box.wheel.dealt_items.dealt_rings(..., matched=True)`**.
- **Discovery honesty:** Prior to pre-registration, multi-lag within-page autocorrelations of six word axes (`kt`, `shch`, `qo`, `ee`, `oa`, `edy`) were inspected on `ZL_B` in a read-only probe, revealing strong multi-lag persistence in `k/t` (cf. `I479`), `edy`, and `sh/ch`. **The `odd -> even` multi-channel HMM fit, all held-out `even`-folio metrics, `IT_B`, `TOKEN_AGREED_B`, `ZL_A`/`IT_A`, Part 2A 2-state polyalphabetic SA decryption, and Part 2B `f57v` state-switched wheel phase tests were NOT run or inspected prior to this commit.**
- **Transcription independence:** `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication).
- **Relation to prior work (`remotefox/astra/machines.toml` & `docs/fakta/fakta.toml`):** Static single-axis codes have failed (`I610` A1, `I615`, `I616`), static 1-table decryption failed across five languages (`I609`, `I610`), and single-phase `12|34` wheel composition failed ring permutations (`I608`, `I614`). Meanwhile real cross-space traces exist (`I479` `k/t`, `I605`/`I615` `sh -> qo`, `I607` `-ol/-or -> ee`, `I609` 4-way seam, `I612` `sh.sh` dip). Prior HMMs tested fixed `+k` steps on Ring 2 (`I147`), 4 quadrants on 5 pages (`I166`), or single-word output-ring composition (`I211`, not cross-word state). `I618` puts carried state explicitly into the generative, decryption, and wheel-phase models.

## 1. Corpora, Fold Split, and Six Word Axes
- **Corpora:** `ZL_B`, `IT_B`, `TOKEN_AGREED_B` (identical clean token at matching `(folio, line_idx, word_idx)`), `ZL_A`, `IT_A`, plus Hand 2 and Hand 3 slices of `ZL_B` and `IT_B`. Uncertain tokens (`w.uncertain`) excluded.
- **Train / held-out fold split:** Strictly by numeric folio parity (`odd` vs `even`, keeping recto `r` and verso `v` of the same folio in the same fold). Primary direction: train on `odd`, evaluate strictly out-of-sample on `even`; reverse `even -> odd` also reported in Part 1.
- **Six binary word axes (`None` when absent/ambiguous, marginalized out cleanly):**
  1. `kt`: `1` if `'k' in w and 't' not in w`, `0` if `'t' in w and 'k' not in w`, else `None`.
  2. `shch`: `1` if `'sh' in w and 'ch' not in w`, `0` if `'ch' in w and 'sh' not in w`, else `None`.
  3. `qo`: `1` if `w.startswith('qo')`, `0` otherwise.
  4. `ee`: `1` if `'ee' in w`, `0` if `'e' in w`, else `None`.
  5. `oa`: `1` if `re.search(r'o[lrn]', w)` and not `re.search(r'a[lrni]', w)`, `0` if `re.search(r'a[lrni]', w)` and not `re.search(r'o[lrn]', w)`, else `None`.
  6. `edy`: `1` if `w.endswith(('edy', 'dy'))`, `0` if `w.endswith(('aiin', 'ain', 'al', 'ar', 'ol', 'or'))`, else `None`.

## 2. Part 1 — Multi-Channel `K`-State Hidden Markov Model (`K = 1, 2, 3, 4`)
- **Model:** Conditional-independence multi-channel HMM over the 6 binary axes, fitted by Baum-Welch EM (`5` random restarts, `40` EM iterations, Laplace floor `1e-3`, line sequences) strictly on `odd` folios.
- **De-confounded held-out metrics on `even` folios (bits per word):**
  - `H_iid(K)`: cross-entropy of a matched `K`-component i.i.d. mixture (`IID_MIX(K)`, identical emission parameters, `A[i,j] = pi[j]`, zero cross-word memory) — removes all within-word (`lag = 0`) co-occurrence between axes.
  - `H_hmm(K)`: cross-entropy of full forward `HMM(K)` (`P(x_t | x_{1..t-1})`).
  - `delta_H_seq(K) = H_iid(K) - H_hmm(K)`: total cross-word sequential gain.
  - `delta_H_mem(K) = H_1step(K) - H_hmm(K)`: **pure multi-word (`lag >= 2`) hidden-state memory**, where `H_1step(K)` resets the state prior to `pi` before word `t-1` (conditioning only on `x_{t-1}`). Evaluated both on all transitions and excluding exact adjacent word repeats (`w_{t-1} != w_t`).
- **Null controls (`100x` each on held-out `even` folios, scored by the same `odd`-trained HMM):**
  - `COL_SHUF`: within-page column-preserving shuffle across 5 line-position bins (`0 = start`, `1..3 = interior thirds`, `4 = end`) — preserves both page mean and line-position gradient (`I96`), destroys within-line and line-to-line state.
  - `WLINE_SHUF`: within-line word-order shuffle — preserves each line's exact word composition (line-level drift), destroys within-line sequential state.
  - `LINE_ORDER_SHUF`: within-page line-order shuffle scored on whole-page streams — isolates cross-line state continuity.
- **Diagnostics:** Per-axis leave-one-in `delta_H_mem(K=2)`, Viterbi `K=2` state emission profiles (`P(axis=1 | S=0)` vs `S=1`), mean dwell time (words), cross-line stay rate, and empirical transition/switch-trigger counts.
- **Four calibrated synthetic controls (on the real `ZL_B` folio/line/missingness skeleton):**
  1. `PLANT_2STATE_STICKY`: 2-state sticky Markov (`P(stay) = 0.85`, 6 axes separated by `+-0.25`) — must give `delta_H_mem(K=2) >= +0.02 b/word` and `>= 95/100` vs both `COL_SHUF` and `WLINE_SHUF`.
  2. `PLANT_4STATE_CYCLE`: 4-state sticky-cyclic (`P(stay) = 0.70, P(next) = 0.25`) — must give `H_hmm(4) < H_hmm(2)` and `>= 95/100`.
  3. `PLANT_M1_ONLY`: pure 1-step observable Markov chain over empirical word-axis vectors — must NOT show false-positive multi-word `delta_H_mem` (`<= 0.005 b/word`).
  4. `PLANT_LINE_POS_DRIFT`: i.i.d. draws from empirical `(folio, pos_bin)` marginals — must NOT beat `COL_SHUF` (`< 95/100`).
- **Pre-registered criterion (`H_hidden_state`):** Passes iff `delta_H_mem(K=2)` on held-out `even` folios clears `>= 95/100` against BOTH `COL_SHUF` AND `WLINE_SHUF` on BOTH `ZL_B` and `IT_B` (with all 4 synthetic controls passing).

## 3. Part 2A — Explicitly Stateful 2-Table Polyalphabetic SA Decryption (5 Languages)
- **Cipher representation:** Tokenize each word with `TOK_RE_17 = re.compile(r"(ch|sh|ckh|cth|cph|cfh|[a-z])")` and take the top 17 EVA units (computed on `odd` folios), mapping them bijectively to the 17 folded plaintext letters (`FOLD17`) via Table 0 in state `S_t = 0` and Table 1 in state `S_t = 1` (units outside the top 17 are dropped cleanly; `S_t` is constant within a word).
- **Five reference languages (`data/`):** `latin_caesar.txt`, `italian_boccaccio.txt`, `german_ackermann.html.txt`, `czech_dalimil.txt`, `spanish_lucanor.txt` (folded with `FOLD17`, smoothed character-bigram model `log2 P(b|a)` including word-boundary space `#`).
- **Five state assignments tested on `ZL_B` and `IT_B` (`odd` SA training: `6` restarts x `12,000` steps, scored strictly out-of-sample on `even` folios):**
  1. `STATIC_1STATE`: single 17-letter table (`K = 1`).
  2. `STATE_VITERBI_K2`: Viterbi 2-state sequence from the `odd`-trained Part 1 HMM (decoded independently on `odd` and `even`).
  3. `STATE_KT_CARRY`: carried `k/t` register (`S = 1` at line start; `k`-word sets `S = 1`, `t`-word sets `S = 0`, carried across intervening words).
  4. `STATE_SH_TOGGLE`: 1-bit parity register (`S = 0` at line start; `S ^= 1` after every `sh`-word, testing `I612`).
  5. `STATE_RAND_STICKY`: random sticky 2-state Markov sequence matched to `STATE_VITERBI_K2`'s switch rate (degrees-of-freedom negative control).
- **Metrics on held-out `even` folios:** `heldout_lift = LL_bigram(even) - LL_unigram(even)` (bits/char) and `delta_vs_rand = heldout_lift(state) - heldout_lift(STATE_RAND_STICKY)`.
- **Two calibrated 100%-round-trip positive planted controls (`latin_caesar.txt`, 17-letter `FOLD17`, matched word count and `odd/even` split):**
  1. `PLANT_DEC_2STATE_STICKY`: two random 17-letter permutations `(pi_0, pi_1)` switched by a sticky 2-state Markov chain (`P(stay) = 0.85`). Must verify `100%` round-trip, `heldout_lift >= +0.30 b/char` under `STATE_TRUE`, and `STATE_TRUE > STATIC_1STATE` and `STATE_TRUE > STATE_RAND_STICKY`.
  2. `PLANT_DEC_2STATE_TOGGLE`: two random 17-letter permutations toggling on `15%` of words. Same verification gates.
- **Pre-registered criterion (`H_stateful_decrypt`):** Passes iff any real stateful register achieves BOTH `heldout_lift > +0.05 b/char` AND `delta_vs_rand > +0.02 b/char` on BOTH `ZL_B` and `IT_B` in the same language (with both planted controls passing).

## 4. Part 2B — Physical `f57v` Wheel State-Switched Alignment (`box.wheel.Wheel(discs="12|34")`)
- **2B-i (Ring-affinity and quadrant separation of State 0 vs State 1):** For `STATE_VITERBI_K2` and `STATE_KT_CARRY` on held-out `even` folios of `ZL_B` and `IT_B`, measure exact contiguous substring coverage (`len >= 2`) by Ring 1, Ring 3, Ring 4 and by the 4 `90°` wheel quadrants (`Q1..Q4`) in State 0 vs State 1 (`L1` separation across rings and across quadrants), ranked against `100x` `dealt_rings(matched=True)` and `100x` `STATE_RAND_STICKY`.
- **2B-ii (State-switched relative disc phase `(Delta_0, Delta_1)` on `12|34`):** Over `36` coarse `10°` relative phase bins (`+-15°` window, `R1/R2` piece + `R3/R4` piece of `len >= 2`, matching `I608`), select the best phase `Delta_0` for `S=0` words and `Delta_1` for `S=1` words strictly on `odd` folios (for `STATE_VITERBI_K2`, `STATE_KT_CARRY`, `STATE_SH_TOGGLE`), and evaluate strictly out-of-sample on `even` folios:
  - `cov_2angle`: 2-piece coverage using `(Delta_0, Delta_1)`.
  - `gain_vs_1angle = cov_2angle - cov_1angle`: gain over the best single `odd`-selected phase `Delta*`.
  - Ranked against `100x` `dealt_rings(matched=True)` (with `(Delta_0, Delta_1)` re-selected on `odd` for every dealt wheel) and `100x` `STATE_RAND_STICKY`.
- **Positive planted control (`PLANT_WHEEL_2ANGLE`):** `70%` 2-piece words drawn from real `f57v` `12|34` at `Delta_0 = 0°` (`S=0`) and `Delta_1 = 180°` (`S=1`) + `30%` OOV random Voynich words on matched `odd/even` size. Must pass `>= 95/100` vs `dealt_rings(matched=True)` on both `cov_2angle` and `gain_vs_1angle`.
- **Pre-registered criterion (`H_wheel_2angle`):** Passes iff any real stateful register achieves `>= 95/100` vs `dealt_rings(matched=True)` on BOTH `cov_2angle` and `gain_vs_1angle` on held-out `even` folios in BOTH `ZL_B` and `IT_B` (with `PLANT_WHEEL_2ANGLE` passing).

## 5. Planned Output Files
- `plan.md` (this file, committed before code)
- `stateful_hidden_mode_and_decryption.py`
- `part1_hmm_memory.tsv`
- `part1_viterbi_profile.tsv`
- `part2a_stateful_sa.tsv`
- `part2b_wheel_2angle.tsv`
- `README.md`
