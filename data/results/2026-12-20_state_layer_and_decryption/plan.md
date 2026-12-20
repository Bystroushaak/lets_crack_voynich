# Plan — Gallows Prefix State Law, Four Decryption-Class Benchmarks, and Ring-2 5-Operation Prototype (`2026-12-20_state_layer_and_decryption`, I609 / Working Machine #15)

Pre-registered before writing code in this directory.

## 1. Motivation and Relation to Prior Machines (`I585–I604`, `I606`, `I608`)

`I605`, `I607`, and `I608` established directional 1-word cross-space traces (`sh -> qo`, `-ol/-or -> e >= 2`), refuted word-level `HEAD` permutation (`I606`), and refuted whole-book coarse `12|34` 2-piece composition while confirming zero contiguous `f57v` front pieces for `edy`, `eedy`, `ain`, and (consistent with the canon `I137/I138`) `ckh`, `cth`. Physical Ring 2 of `f57v` (`box.wheel.Wheel(discs="12|34")`) carries 17 repeated signs (`o l d r v x k m f/p @169;v t s @170; @171; y e @172;`): 12 ordinary signs plus 5 unwritten special signs (`v`, `@169;v`, `@170;`, `@171;`, `@172;`), while 5 core text components (`q/qo`, `ch`, `sh`, `a`, `i/n`) are absent as single signs from Ring 2.

Explicit comparison of **Working Machine #15** (`ring2_ops_wm15b`) against Astra's pointer machines (`I585–I604`, `hold_last`) and `I606`:

| Axis | Pointer machines (`I585–I604`) | `I606` (`twotrack_quadrants`) | Working Machine #15 (`I609`) |
|---|---|---|---|
| **Input** | 1 plaintext letter per pointer step, word resets at spaces | Word-level `(HEAD, END)` pairs, 2 letters/word | Continuous spaceless 17-letter plaintext stream paired into `(p_{2k}, p_{2k+1})` mapped to Ring-2 indices `0..16` |
| **Motion** | Continuous angles (`17.5°` / `107.9°` / `202.3°` rays, fragile to `0.2°`) | Hand-grouped 4-quadrant cyclic permutation of `HEAD` | Pure discrete Ring-2 indices `0..16` (zero angle/thread dependence) + 3-state prefix switch `S in {0: BARE, 1: o-, 2: qo-}` |
| **Readout & Spaces** | Copy 1–3 glyphs from Ring 1/4 under active pointer; spaces from input or hidden-space rule | Prefix-free word from permuted `HEAD` + `END` | Each pair `(h_i, t_i)` writes `state_prefix(S) + core_head(h_i) + tail(t_i)`, where the 5 unwritten Ring-2 signs expand to missing manuscript chunks; **spaces are emitted deterministically after every `t_i`** (full reversible flow, zero filler) |
| **Carried state** | 68-state ring position + active pointer (`hold_last`) | 4-quadrant `END_QUAD[i-1]` + 2-state `sh` flag | Strict 1-step state `S_{i+1} = f(head_i, tail_i)` (`sh` or `-y/-d` -> `qo-`; `-n/-r/-s/-m` -> `o-`; `-l/-o` -> `BARE`) |

## 2. Three Linked Parts (Every Decryption Test Preceded by Its Own Positive Planted Control)

### Part 1 — Exact 1-Step Gallows Prefix State Law (`{qo-, o-, BARE}` + `sh` Override)
- Measure the transition table `(prev_last_char, prev_sh) -> {qo-, o-, BARE}` before `{k, t, p, f}` (separating interior words without exact repeats from line-initial `i = 0` per gallows `k, t, p, f`) across `ZL`, `IT`, and firm `ZL ∩ IT` (Currier B and A).
- Test a nested held-out (`odd -> even` folio) model hierarchy `M0..M9` (`M0` marginal through `M4: prev_last + prev_sh + cur_gallows`, plus `M5..M9` adding `prev_END`, `prev_gal_pref`, `prev2_last`, `cur_END`, and `line_pos`) to decide whether `{qo-, o-, BARE}` carries multi-word hidden state or is strictly 1-step local.
- Compute unbiased (`200×` within-stratum permutation-corrected) conditional MI `I(prefix ; target | prev_last, prev_sh, cur_gallows)` and measure cross-space `I(END[i-1]; HEAD[i])` vs within-word `I(HEAD[i]; END[i])` reduction after collapsing `{qo-, o-, BARE}` + `sh -> ch`.

### Part 2 — Four Decryption-Class Benchmarks (Each Verified on Its Own 100% Round-Trip Planted Latin Control)
1. **Test 2A (`ring2_diff`, `box.wheel.Wheel()`):** Physical Ring-2 `mod 17` differential cipher `delta = (pos(next) - pos(prev)) mod 17` on continuous lines and within words (`ZL`, `IT`, B & A) vs `200×` random Ring-2 slot permutations, verified first on a `30,000`-letter 100% round-trip differential Caesar Latin plant on Ring 2.
2. **Test 2B (`end_unwinding`, symmetric counterpart to `I606`):** Blind `odd -> even` Hungarian unwinding of `END[i]` conditioned on `END_QUAD[i-1]` (`ZL`, `IT`, B & A), verified first on a planted cyclic `END`-shift control.
3. **Test 2C (`bipartite_symmetry`):** Pure-adjacent residual symmetry between `R_within[H, E]` and `R_cross_adj[E, H]` (with both unigram marginals and column-shuffled page mixture removed) across `drop_top_svd = 0..4`, `odd == even` bijection stability, and top-4 SVD energy on `ZL_B` and `IT_B`, verified first on a planted 16-letter continuous Latin stream.
4. **Test 2D (`syllable_decrypt`, both `VC` and `CV` polarities):** Blind simulated-annealing bigram decryption of prefix-stripped `(H_core, E_core)` against five natural languages (`latin_caesar`, `italian_boccaccio`, `german_ackermann`, `czech_dalimil`, `spanish_lucanor`) on `odd -> even` held-out folios (`ZL_B` and `IT_B`), verified first on planted `VC` and `CV` Caesar Latin (`10V x 16C` and `10C x 16V`).

### Part 3 — Working Machine #15B (`ring2_ops_wm15b`, Full Reversible Flow on `box.wheel.Wheel()`)
- Build the exact 100% round-trip Ring-2 5-operation stateful cipher (`867` unambiguous `(state, word)` pairs anchored to `box.wheel.Wheel(discs="12|34")` Ring 2), verify `40,000/40,000` round-trip decryption on folded Caesar Latin, verify that the Part-1 state-law detector recovers the planted state transitions on the machine's own ciphertext, and measure direct vocabulary coverage and state-rule agreement on `f66r` and Currier B (`ZL`).

## 3. Pass / Falsification Criteria

- **Part 1:** Establishes a strict 1-step local state rule if `M4` beats `M0..M3` on held-out `odd -> even` `H_ce` across `ZL_B`, `IT_B`, and `ZL∩IT_B`, while `M6..M9` fail to improve `H_ce`, and prefix stripping reduces cross-space `I(END[i-1]; HEAD[i])` substantially more than within-word `I(HEAD[i]; END[i])`.
- **Part 2 (2A–2D):** Each decryption class passes only if its positive planted control passes cleanly AND real Voynich shows the matching positive signature (`>= 190/200` lower `H` in 2A; held-out `delta > 0` in 2B; stable `odd == even` bijection after `drop_top_svd >= 2` in 2C; positive held-out `within_lift` and readable decoded text in 2D). Otherwise cleanly refuted (`✖`, power verified).
- **Part 3:** Working Machine #15B is evaluated honestly both on exact round-trip reversibility (`40,000/40,000`) and on direct manuscript coverage (`f66r` and `ZL_B`), recording its exact coverage ceiling as an explicit limit.
