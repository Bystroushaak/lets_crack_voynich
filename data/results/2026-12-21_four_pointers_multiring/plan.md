# Pre-registration Plan: Multi-Ring Four-Pink-Arrow Simultaneous Copying on `f57v` (I614)

- **Date:** 2026-12-21
- **Fact code:** `I614`
- **Family:** `neon`
- **Extends:** Astra's `[simultaneous]` four-pink-`v`-pointer family ([I581–I583](../../../remotefox/astra/machines.toml), which tested the four pink `v` arrows on Ring 1 alone) to Ring 3 (`12|34` inner), Ring 4, and cross-ring combinations across `R1`, `R3`, and `R4`, both raw and with Currier-B `eody -> edy` / `eeody -> eedy` spelling normalization.

## 1. Wheel Disclosure
This measurement calls `box.wheel.Wheel(discs="12|34")` and `box.wheel.dealt_items.dealt_rings(..., matched=True)` directly. Both item identity and exact physical angular positions of the four pink `v` arrows (`Ring 2` slots `4, 21, 38, 55`: `329.77°, 65.17°, 155.02°, 235.50°`) and text-ring glyphs directly drive every metric.

## 2. Research Question
When the four pink `v` arrows of Ring 2 rotate across `68` discrete Ring-2 stops (`step * 360° / 68`) and copy `1–3` contiguous alphabetic glyphs per arm (in circular arm order from any starting arm, with `>= 2` active arms and word length `<= 10`), does extending the reading from Ring 1 alone (`R1x4`) to Ring 3 (`R3x4`), Ring 4 (`R4x4`), or cross-ring combinations (`R1_R1_R3_R4`, `R1_R3_R3_R4`, `R1_R3_R4_R4`) — raw or with `eody -> edy` / `eeody -> eedy` elision — cover `ZL_B`, `IT_B`, `ZL_A`, `IT_A`, or `f66r` above perturbed 4-arm crosses and length-matched dealt rings?

## 3. Exact Configuration, Nulls, and Controls
- **Seed:** `20261221`.
- **Six ring assignments × two spelling modes (`RAW` and `EODY_NORM`):**
  - `R1x4`: `(1, 1, 1, 1)` (discrete-stop Ring-1 baseline)
  - `R3x4`: `(3, 3, 3, 3)` (`12|34` inner Ring 3)
  - `R4x4`: `(4, 4, 4, 4)` (innermost Ring 4)
  - `R1_R1_R3_R4`: `(1, 1, 3, 4)`
  - `R1_R3_R3_R4`: `(1, 3, 3, 4)`
  - `R1_R3_R4_R4`: `(1, 3, 4, 4)`
- **Reading rule:** At each of `68` uniform turns (`shift = step * 360 / 68`), each arm finds the nearest alphabetic glyph on its assigned ring within `7.5°` (empty if none) and offers substrings of length `0..3` starting at that glyph (wrapping around the ring). Concatenating arms in circular order from any of the `4` starting arms with `>= 2` active arms and total length `<= 10` defines the configuration's producible word set.
- **Target corpora:** `ZL_B`, `IT_B`, `ZL_A`, `IT_A`, and `f66r` (ZL), reporting token coverage (`%`), matched word types, and explicit checklist hits on nine high-frequency Currier B core words (`qokedy, qokeedy, chedy, shedy, daiin, qokaiin, qokeey, ol, chol`).
- **Two nulls (`100×` draws each per configuration):**
  1. `100×` **perturbed 4-arm crosses:** `4` angles drawn uniformly on `[0, 360)` and sorted, keeping real `f57v` rings fixed (tests pink-`v` arrow geometry).
  2. `100×` **length-matched dealt rings:** `box.wheel.dealt_items.dealt_rings(..., matched=True)` on rings `(1, 3, 4)`, keeping the real pink `v` angles fixed (tests `f57v` item placement).
- **Positive planted controls (power verification):**
  - Three synthetic corpora (`2,000` tokens each) generated for `R1x4`, `R3x4`, and `R1_R3_R3_R4` (`RAW`), each combining `70%` tokens drawn from that configuration's real `f57v` producible vocabulary (weighted by length `2..7`) with `30%` unmodeled Currier B OOV tokens. Each planted control is evaluated against the exact same `100×` perturbed crosses and `100×` `dealt_rings(matched=True)`.

## 4. Pre-registered Pass / Refutation Criteria
- **Positive-control gate:** All three planted controls must beat `>= 95/100` of BOTH `100×` perturbed crosses AND `100×` `dealt_rings(matched=True)`.
- **Real-manuscript pass:** A configuration passes ONLY if on BOTH `ZL_B` and `IT_B` (or BOTH `ZL_A` and `IT_A`), it beats `>= 95/100` of BOTH `100×` perturbed crosses AND `100×` `dealt_rings(matched=True)` (regardless of whether it reaches `50%` coverage).
- If all three positive planted controls pass `>= 95/100` on both nulls while ZERO of the `12` real configurations pass both nulls on `ZL_B`/`IT_B` or `ZL_A`/`IT_A`, discrete 68-stop simultaneous 4-pink-`v`-arrow multi-ring copying across `R1/R3/R4` is **refuted** (`✖`).
