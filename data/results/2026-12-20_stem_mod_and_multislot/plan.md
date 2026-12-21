# Plan — Carrier-Stem vs. Modification Channel (`I290` + `dealt_rings(matched)`), Lossless 17-Unit Ring-2 Autokey, and Blind 3-Slot Decryption (`2026-12-20_stem_mod_and_multislot`, I610 / WM16)

Pre-registered before writing code in this directory.

## 1. Motivation and Relation to `I609` and `I290`

`I609` showed that only `~14%` of gallows-prefix entropy (`{qo-, o-, BARE}`) is explained by the preceding word (`59–61%` accuracy), leaving `~86%` either in the plaintext message itself or in a state not visible on the preceding word. That connects directly to a summary he confirmed on 4 Dec: the wheel supplies a carrier stem and the message sits in its modification, and to the `I290` single-line example (`f66r.5`: `qokeeody qokeody qokeody qokar` from one `12|34` wheel position). Meanwhile, `I609` Test 2A omitted `35–39%` of manuscript characters absent from Ring 2 (`a, q, c, h, i, n`), and `WM15B` used a fixed 2-slot table covering only `39.7%` of `ZL_B`.

## 2. Three Linked Parts (Every Test Verified on Its Own Positive Planted Control)

### Part A — Carrier-Stem vs. Modification Channel & Physical `f57v` `12|34` Position (`dealt_rings(matched=True)`)
1. **Part A1 (Modification stream `mod_i` vs carrier stem `stem_i`):** Decompose every word of `ZL_B` and `IT_B` into a normalized carrier stem (`stem_i`: removing `qo-/o-` before gallows, `sh->ch`, `e+->e`, `i+->i`, `a->o`) and a 5-axis modification vector `mod_i = (pref, bench, e_cls, i_cls, oa)`. Measure within-page (`cond(page)`) and fixed-stem (`cond(s0, s1)`) adjacent MI at `lag+1`, `lag+2`, and `lag+3` (`100×` within-stratum permutations) to test whether modifications carry a sequential message signal independent of page locality and carrier stems. **Positive planted control:** plant a 17-letter folded Caesar Latin stream directly into the 5-axis modification vector atop the real `ZL_B` carrier stems and verify that within-page `I(mod_i; mod_{i+1} | page)` detects it (`100/100`).
2. **Part A2 (Physical `f57v` `R1` + `R3/R4` carrier-stem composition vs `box.wheel.dealt_items.dealt_rings(matched=True)`):** Taking `I290` (`f66r.5`) as the motivating acceptance example, normalize `f57v` Ring 1 and Ring 3/4 pieces (whole items and prefix/suffix cuts of length `>= 2`, no unconstrained single-letter Ring-4 tiling) to the same carrier-stem alphabet and test global and per-line coarse (`±15°`) single-position coverage on `f66r`, `ZL_B`, and `IT_B` against:
   - `100×` length-matched **`box.wheel.dealt_items.dealt_rings(..., matched=True)`**,
   - a **same-size top-N carrier-stem null** (top-N most frequent `ZL_B` carrier stems matching the wheel's distinct-stem vocabulary size),
   - and a **positive planted `12|34` carrier-stem control** drawn from true single-position `R1 + R3/R4` compositions (`100/100` power check).

### Part B — Lossless (`99.9%`) 17-Unit Ring-2 Autokey & Alberti Progressive Shifts
- Close the `35–39%` dropped-character gap of `I609` Test 2A by tokenizing `99.87–99.98%` of `ZL/IT` Currier B and A into 17 units (`12` fixed Ring-2 signs + `5` missing units `ch, sh, a, i, n` mapped across **all `5! = 120` assignments** to the 5 unwritten Ring-2 slots `v, @169;v, @170;, @171;, @172;`; `p->f`, `q->x`).
- Test CT-autokey diff `(u[t+1]-u[t]) mod 17`, CT-autokey sum `(u[t+1]+u[t]) mod 17`, PT-autokey, and Alberti progressive word-step and char-step shifts (`k = 1..16`), comparing real fixed-12 best-of-120 against `100×` shuffled-12 best-of-120 and verifying `100/100` / exact `k` recovery on 30,000-letter planted Caesar Latin controls.

### Part C — Multi-Slot Expansion Machine (`slot_expansion_wm16`, WM16) & Blind 3-Slot Decryption
- **Explicit classification:** `slot_expansion_wm16` is a hand-built variable-length 2- or 3-slot word-expansion cipher (using Ring 2 only for alphabet size 17, not physical Ring-2 glyph order), with deterministic spaces after every `S3` closing slot and a 1-step gallows-prefix seam. Benchmark `44,998`-letter exact round-trip, book-likeness (`types`, `top50%`, `hapax%`, `H1`, `charH2`), and 3-slot coverage on `ZL_B` and `f66r` against a same-size top-word null.
- **Blind 3-slot (Naibbe-with-Seam) SA bigram decoder:** Verify first on `WM16`'s own Caesar ciphertext (both full and with **30% of words masked to `UNK`** to match `ZL_B`'s `70%` 3-slot coverage), then run identically on real `ZL_B` and `IT_B` (`odd -> even` held-out) against five natural languages (`latin_caesar`, `italian_boccaccio`, `german_ackermann`, `czech_dalimil`, `spanish_lucanor`).

## 3. Pass / Falsification Criteria

- **Part A1:** Supports a modification-carried sequential message only if within-page `I(mod_i; mod_{i+1} | page)` (especially at `lag+1 >> lag+2`) reaches a substantial fraction of the planted-Latin modification control across `ZL_B` and `IT_B`.
- **Part A2:** Passes only if real `f57v` carrier-stem composition beats `>= 95/100` `dealt_rings(matched=True)` draws on `f66r`, `ZL_B`, and `IT_B` (with planted control verified at `>= 95/100`).
- **Part B & Part C:** Pass only if real Voynich shows the positive decryption signature established by each part's own planted Latin control (`>= 95/100` lower `H` or IC recovery in Part B; positive held-out `within_lift` and `cross_lift` plus readable output in Part C). Otherwise cleanly refuted (`✖`, power verified).
