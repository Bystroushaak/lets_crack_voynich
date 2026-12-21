# Multi-Ring Four-Pink-Arrow Simultaneous Copying on `f57v` (I614)

```toml
datum = "2026-12-21"
jmeno = "four_pointers_multiring"
rodina = "neon"
co = "Extend Astra's four-pink-arrow simultaneous pointer copying (I581-I582, Ring 1 only) on box.wheel.Wheel(discs='12|34') at drawn relative disc phase (Delta=0, uniform 5.29 deg grid of 68 equal steps) to Ring 3, Ring 4, and cross-ring combinations across R1, R3, and R4 (both RAW and with Currier-B eody->edy / eeody->eedy elision), evaluated against 100x perturbed 4-arm crosses, 100x box.wheel.dealt_items.dealt_rings(..., matched=True), and three 70%-wheel / 30%-OOV positive planted controls."
otazka = "When the four pink v arrows of Ring 2 (slots 4, 21, 38, 55) rotate on a uniform 5.29 deg grid (68 equal steps) at drawn relative disc phase (Delta=0, R1 and R3/R4 fixed to each other) and copy 1-3 contiguous alphabetic glyphs per arm (>=2 active arms, circular arm order), does extending reading from Ring 1 (confirming I581-I582) to Ring 3, Ring 4, or cross-ring R1/R3/R4 combinations — raw or with eody->edy elision — cover Currier B, Currier A, or f66r above perturbed 4-arm crosses and length-matched dealt rings?"
mira = "Token coverage (%), distinct matched types, and hit counts on nine core Currier B words (qokedy, qokeedy, chedy, shedy, daiin, qokaiin, qokeey, ol, chol) across ZL_B, IT_B, ZL_A, IT_A, and f66r for 6 ring assignments x 2 spelling modes (12 configurations total)."
nula = "100x perturbed 4-arm crosses (4 uniform random angles on [0, 360) with real f57v rings fixed) and 100x length-matched box.wheel.dealt_items.dealt_rings(..., matched=True) (with real pink v angles fixed), calibrated against three 2,000-token positive planted controls (70% real wheel vocabulary + 30% Currier B OOV) for R1x4, R3x4, and R1_R3_R3_R4."
kontrola = "Pre-registered plan.md committed before code (302d5868); executed with zero parameter deviations (seed 20261221, uniform 5.29 deg grid of 68 equal steps, tol 7.5 deg, 1-3 glyphs/arm, 100x perturbed crosses, 100x matched dealt rings); wording refined on review. Calls box.wheel.Wheel(discs='12|34') and box.wheel.dealt_items.dealt_rings directly; both item text and exact scanned angular coordinates of pink v arrows and text-ring glyphs drive every metric (EODY_NORM drops only the o glyph inside eody on R4:oteeody, preserving exact scanned glyph angles everywhere else). ZL and IT are two transcriptions of the same manuscript sites (transcription independence, not independent replication). Positive planted controls pass 100/100 against BOTH nulls on all three tested geometries. Limits: (1) R1x4 confirms Astra's I581-I582 finding on perturbed crosses, while R3, R4, and cross-ring combinations are new; stateful multi-step pointer walks (I585-I604) are not tested here. (2) Uses a uniform 5.29 deg grid (68 equal steps), not actual Ring-2 glyph centers (whose quarters span 97.7, 88.95, 84.65, and 88.7 deg, differing by up to several degrees from a uniform grid). (3) Cross-ring combinations are tested ONLY at drawn relative disc phase (Delta=0, R1 and R3/R4 fixed to each other); in drawn position R1:qokar (222-231 deg) and R4:oteeody (249-269 deg) lie ~32 deg apart (mid(R34)-mid(R12)=+32.05 deg, aligning radially when inner disc 34 is turned back by -32 deg, as in I290 — distinct from I611 bin 33 at 330 deg in the R34-R12 convention, which pairs different normalized-stem items such as sher+oteeody), which is untested here."
skript = "data/results/2026-12-21_four_pointers_multiring/four_pointers_multiring.py"
verdikt = "negative"
vysledek = "Refuted (single-turn simultaneous fixed-cross copying at drawn relative disc phase Delta=0 on a uniform 5.29 deg grid; does not test stateful pointer walks I585-I604 or non-zero disc turns Delta!=0): all three positive planted controls (70% wheel + 30% OOV) pass 100/100 against both perturbed 4-arm crosses (mean 9.1-10.2%) and dealt_rings(matched=True) (mean 7.9-10.1%), whereas 0/12 real configurations (R1x4 confirming I581-I582 plus new R3, R4, and cross-ring R1/R3/R4 x RAW/EODY_NORM) beat >=95/100 of perturbed 4-arm crosses in any corpus (ZL_B/IT_B 1-71/100, ZL_A/IT_A 5-86/100, f66r 1-72/100). Real token coverage stays at 16.5-26.9% in Currier B (14.4-34.8% in A, 14.3-27.9% on f66r), hitting only 1-3/9 core Currier B words and 0/12 producing qokedy, qokeedy, shedy, qokaiin, or qokeey (R3x4 on Currier A reaches 95-97/100 vs dealt rings at 34.7-34.8% but only 79-80/100 vs perturbed crosses)."
fakta = ["I614"]
skripty = ["data/results/2026-12-21_four_pointers_multiring/four_pointers_multiring.py"]
soubory = ["plan.md", "multiring_4pointers.tsv", "planted_controls.tsv"]
data_v_gitu = true
vyplneno = "21 Dec 2026"
```

Pre-registered in [plan.md](plan.md) (`302d5868`) before writing [four_pointers_multiring.py](four_pointers_multiring.py) and executed with zero parameter deviations; scope and geometry limits refined on review. `R1x4` confirms Astra's Ring-1 simultaneous finding ([I581–I582](../../../remotefox/astra/machines.toml): perturbed crosses match the pink arrows) on a uniform `5.29°` grid, while Ring 3, Ring 4, and cross-ring `R1/R3/R4` combinations at drawn relative disc phase (`Δ = 0`) are new; stateful multi-step pointer walks (`I585–I604`) are not touched. Uses `box.wheel.Wheel(discs="12|34")` and `box.wheel.dealt_items.dealt_rings(..., matched=True)` directly; item text and exact scanned angular positions of the four pink `v` arrows (`Ring 2` slots `4, 21, 38, 55`: `329.77°, 65.17°, 155.02°, 235.50°`) and text-ring glyphs drive every metric.

## 1. Positive Planted Controls (`planted_controls.tsv`)

Three `2,000`-token planted corpora (`70%` real `f57v` uniform-grid 4-arm vocabulary + `30%` Currier B OOV tokens, `RAW`) verify `100%` detection power against both nulls:

| Config | Planted cov | `100×` perturbed crosses mean (`obs > pert`) | `100×` `dealt_rings(matched)` mean (`obs > dealt`) |
| --- | ---: | --- | --- |
| `R1x4` | `70.00%` | `9.12%` (**`100/100`**) | `7.85%` (**`100/100`**) |
| `R3x4` | `70.00%` | `10.17%` (**`100/100`**) | `9.54%` (**`100/100`**) |
| `R1_R3_R3_R4` | `70.00%` | `9.95%` (**`100/100`**) | `10.11%` (**`100/100`**) |

## 2. Real Manuscript Results (`multiring_4pointers.tsv`)

All `12` configurations (`6` ring assignments × `RAW` / `EODY_NORM`, where `EODY_NORM` drops only the `o` glyph inside `eody` on `R4:oteeody` while preserving exact scanned glyph angles everywhere else) fail the pre-registered criterion (`0/12` reach `>= 95/100` against both nulls in Currier B or Currier A). Currier B (`ZL_B`, `IT_B` nearly identical) and Currier A (`ZL_A`) summary:

| Mode | Config (`arm_rings`) | `ZL_B` cov (`>pert` / `>dealt`) | `IT_B` cov (`>pert` / `>dealt`) | `ZL_A` cov (`>pert` / `>dealt`) | `f66r` cov (`>pert` / `>dealt`) | Core B hits (`/9`) |
| --- | --- | --- | --- | --- | --- | --- |
| `RAW` | `R1x4` (`1,1,1,1`) | `23.13%` (`57` / `77`) | `23.06%` (`53` / `76`) | `26.53%` (`86` / `87`) | `23.81%` (`61` / `70`) | `2`: `daiin, ol` |
| `RAW` | `R3x4` (`3,3,3,3`) | `26.34%` (`53` / `44`) | `26.43%` (`55` / `46`) | `34.75%` (`79` / `96`) | `25.51%` (`57` / `55`) | `3`: `daiin, ol, chol` |
| `RAW` | `R4x4` (`4,4,4,4`) | `16.62%` (`17` / `50`) | `16.75%` (`17` / `52`) | `14.83%` (`9` / `60`) | `14.29%` (`7` / `30`) | `1`: `ol` |
| `RAW` | `R1_R1_R3_R4` | `19.82%` (`2` / `2`) | `19.81%` (`2` / `2`) | `22.95%` (`7` / `18`) | `19.73%` (`1` / `13`) | `1`: `ol` |
| `RAW` | `R1_R3_R3_R4` | `26.33%` (`43` / `48`) | `26.57%` (`45` / `53`) | `28.94%` (`26` / `28`) | `26.53%` (`58` / `64`) | `3`: `chedy, ol, chol` |
| `RAW` | `R1_R3_R4_R4` | `26.56%` (`71` / `92`) | `26.64%` (`71` / `92`) | `24.17%` (`22` / `27`) | `26.19%` (`72` / `80`) | `2`: `chedy, ol` |
| `EODY_NORM` | `R1x4` (`1,1,1,1`) | `23.13%` (`56` / `77`) | `23.06%` (`53` / `76`) | `26.53%` (`85` / `87`) | `23.81%` (`49` / `66`) | `2`: `daiin, ol` |
| `EODY_NORM` | `R3x4` (`3,3,3,3`) | `26.43%` (`53` / `44`) | `26.52%` (`55` / `46`) | `34.82%` (`79` / `95`) | `25.85%` (`51` / `50`) | `3`: `daiin, ol, chol` |
| `EODY_NORM` | `R4x4` (`4,4,4,4`) | `16.49%` (`9` / `46`) | `16.60%` (`8` / `47`) | `14.52%` (`8` / `55`) | `14.63%` (`7` / `26`) | `1`: `ol` |
| `EODY_NORM` | `R1_R1_R3_R4` | `19.81%` (`1` / `1`) | `19.82%` (`1` / `1`) | `22.75%` (`5` / `18`) | `19.73%` (`1` / `11`) | `1`: `ol` |
| `EODY_NORM` | `R1_R3_R3_R4` | `26.65%` (`37` / `46`) | `26.90%` (`43` / `52`) | `29.07%` (`27` / `28`) | `27.89%` (`61` / `74`) | `3`: `chedy, ol, chol` |
| `EODY_NORM` | `R1_R3_R4_R4` | `26.76%` (`61` / `92`) | `26.84%` (`58` / `92`) | `24.33%` (`23` / `28`) | `26.87%` (`54` / `76`) | `2`: `chedy, ol` |

- **Perturbed-cross test refutes pink-`v` arrow geometry at `Δ = 0`:** Across all `12` configurations and all `5` corpora (`60` rows in `multiring_4pointers.tsv`), real `f57v` pink `v` arrows never reach `>= 95/100` against random 4-arm crosses (`1–71/100` in Currier B, `5–86/100` in Currier A, `1–72/100` on `f66r`). On `R1x4`, this confirms Astra's `I581–I582` finding on a uniform `5.29°` grid; `R3`, `R4`, and cross-ring combinations extend it to the inner rings at drawn disc phase `Δ = 0`.
- **Currier A `R3x4` nuance:** `R3x4` beats `95–97/100` `dealt_rings(matched=True)` on `ZL_A`/`IT_A` (`34.7–34.8%` vs `30.6–31.1%`), but only `79–80/100` perturbed crosses (`32.1–32.5%`), showing the effect comes from Ring 3's vocabulary/local layout rather than the four pink `v` arrows.
- **Core vocabulary failure:** None of the `12` configurations — even with `eody -> edy` / `eeody -> eedy` elision on `R4:oteeody` — produces `qokedy`, `qokeedy`, `shedy`, `qokaiin`, or `qokeey` at a single uniform-grid step (`1–3/9` core Currier B words hit; total B coverage `16.5–26.9%`).
- **Limits:** (1) Refutes single-turn simultaneous fixed-cross copying (`>= 2` active arms, `1–3` glyphs/arm) on a **uniform `5.29°` grid** (68 equal steps) rather than actual Ring-2 glyph centers (whose four quarters span `97.7°, 88.95°, 84.65°, 88.7°`, differing by up to several degrees from a uniform grid); (2) cross-ring combinations are tested **only at drawn relative disc phase (`Δ = 0`, `R1` and `R3/R4` fixed to each other)** — in drawn position `R1:qokar` (`222.3–231.4°`) and `R4:oteeody` (`248.8–269.0°`) sit `~32°` apart (`mid(R34) - mid(R12) = +32.05°`, aligning radially when inner disc `34` is turned backward by `-32°`, as in `I290` — distinct from `I611` bin 33 at `330°` in the same `R34 - R12` convention, which pairs different normalized-stem items such as `sher + oteeody`), which is not tested here; (3) does not touch stateful multi-step pointer walks (`I585–I604`) or continuous `0.2°` scanning.
