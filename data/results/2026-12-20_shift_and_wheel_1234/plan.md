# Plan — Coarse `12|34` Two-Disc Piece Composition (`box.wheel`) and Half-Word Shift Invariance (`2026-12-20_shift_and_wheel_1234`, I608)

Pre-registered before writing code.

## 1. Two Linked Questions

### Part A — Direct Physical `box.wheel.Wheel()` (`f57v`) Tests
1. **Ring-3 circular proximity anti-illusion check:** Test whether exact adjacent manuscript words occurring on Ring 3 (`31` items) lie within circular distance `d <= 2` more often than in `200×` within-page shuffled manuscript word order (controlling for the cluster of high-frequency words `dal, daiin, aiin, otal, otey` in Ring-3 arc `24..2`).
2. **Coarse-window (`±15°`) `12|34` two-disc 2-piece composition (`box.wheel.Wheel()`):** Unlike `0.2°`-fragile pointer slits (`I586–I603`), test whether rotating disc `34` against disc `12` into `36` coarse `10°` bins (`±15°` window, drawing-error-tolerant) composes more real 2-piece Voynich words (`ZL` and `IT`, Currier B and A) on the true `f57v` ring item order than on `100×` circular permutations of the ring items, both for all `12|34` rings (`1+2` vs `3+4`) and for word rings only (`Ring 1` vs `Ring 3`, removing Ring 2's `4×` single-sign saturation), and whether adjacent words share a coarse bin more often than under `100×` within-page column-position shuffles. Record the exact `box.wheel.pieces(w)` Currier B inventory gap (`edy`, `eedy`, `ain`, `ckh/cth`).

### Part B — Half-Word Boundary Shift (`H[i]|T[i]` → `T[i]·H[i+1]`)
Because `I(END_i; HEAD_{i+1}) > I(HEAD_i; END_i)` in Currier B and `I605`/`I607` show directional traces across spaces, test what happens to vocabulary size (`types`), token entropy (`H`), `top50%` coverage types, rare-token (`3–10×`) same-page burstiness, and top-200 adjacent token MI when word boundaries are shifted by half a word across spaces (`H[i]|T[i]` → `T[i]·H[i+1]`):
- **Manuscript data:** `ZL`, `IT`, and firm agreed boundaries (`ZL ∩ IT`) in both Currier B and Currier A, both raw and **excluding adjacent exact repeats (`w[i] != w[i+1]`)**.
- **Controls:**
  1. **Six natural languages** (`latin_caesar`, `italian_boccaccio`, `czech_dalimil`, `spanish_lucanor`, `catalan`, `finnish`) using a **matched low-head-count 1-char `HEAD` split** (`~21–26` head types, strictly fewer than Voynich's `36` heads) and an onset-cluster split (`~40–60` heads).
  2. **`100×` within-page column-position-preserving shuffles** (preserving exact line position, line lengths, and page vocabulary) AND **`lag+2` shifted pairs** (`T[i]·H[i+2]`) to separate strict cross-space binding from line/paragraph locality.
  3. **Global and page-local alternating 1st-order `H → T → H → T` Markov chains** fitted to Voynich B and A (matching exact `P(T|H)` and `P(H_{i+1}|T_i)`).
  4. **100% round-trip reversible planted continuous alternating cipher on Latin** (`assert read(write(x)) == x`) where spaces are inserted mechanically after every `T_i` (not at lexical word boundaries) to verify whether a continuous alternating stream reproduces low `dTypes`/`dH` and stable `adj_MI`.

## 2. Pass / Falsification Criteria

- **Part A (`box.wheel` `12|34`):** Passes only if true `f57v` ring order beats `>= 95/100` ring-item permutations on best-bin coverage AND beats `>= 95/100` within-page column-position shuffles on adjacent bin sharing in both `ZL` and `IT`. Otherwise cleanly refuted (`✖` for coarse `12|34` 2-piece composition).
- **Part B (Half-word shift):** Documents a clean structural separation from word-delimited natural languages only if Voynich (`ZL`, `IT`, `ZL ∩ IT`, no adjacent repeats) shows substantially lower `dTypes` / `dH` and stronger real-vs-column-shuffle shifted gain (`T[i]·H[i+1]` beating both `100/100` column shuffles AND `lag+2` `T[i]·H[i+2]`) than all six natural-language word baselines.
- **Honest scope limit:** Half-word shift invariance characterizes how spaces sit inside the ciphertext stream; it does not by itself identify the plaintext language or construct a full `f57v` wheel reader.
