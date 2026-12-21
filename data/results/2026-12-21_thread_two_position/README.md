# Two-Position Thread Words (`12|34`, `qo/qok` Anchor + General Two-Position Profile) on `box.wheel.thread` (I628)

```toml
datum = "2026-12-21"
jmeno = "thread_two_position"
rodina = "neon"
co = "Directly calls box.wheel.thread (PROTOTYPE_CUTS = {whole, left, right}, grouping = '12|34', same = CLEAN, RINGS = ALL_RINGS — exact glyph-span width of I290/I296) across all Currier B paragraphs (ZL_B 82 pages / 22,894 tokens; IT_B 81 pages / 22,526 tokens, excluding f57v and f66r) to close I296's open limit on two-position thread words: evaluates (1) QO_ONLY (qo- words decomposed as qo or qok from position 1 plus 1-thread 12|34 remainder at turn delta), (2) JOINT_QO_1T (non-qo 1-thread words combined with qo/qok 2-position words), (3) GENERAL_2POS (unconstrained nonempty split w = head + tail intersecting two 1-thread 12|34 masks), and BASELINE_1T (I296 reference), using strict alternating-line within-paragraph out-of-sample carry excluding repeated word types (para_carry_diff, primary) and adjacent-line carry (adj_carry_diff) against 100x ARC_SHIFT, 100x LINE_DEAL, 100x PARA_SHUF, and a calibrated two-position paragraph-turn planted control (PLANT_TWO_POS_PARA) on the exact same thread width."
otazka = "Closing I296's open limit on box.wheel.thread (distinct from I425/I426), does allowing I296's qo/qok two-position mechanism (QO_ONLY and JOINT_QO_1T) or general two-position splits (GENERAL_2POS) recover a shared physical 12|34 disc turn delta that carries across lines of a Currier B paragraph on non-repeated word types above ARC_SHIFT, LINE_DEAL, and PARA_SHUF?"
mira = "Token share breakdown (0 deg impossible, 1-359 deg delta-informative with mean arc width, 360 deg joker) plus within-paragraph out-of-sample carry on alternating lines (split A -> split B) excluding repeated word types (para_carry_diff, primary), adjacent-line diff_word carry (adj_carry_diff), para_best_cov, and line_best_cov across ZL_B and IT_B vs 100x ARC_SHIFT, 100x LINE_DEAL, and 100x PARA_SHUF."
nula = "100x ARC_SHIFT (independent uniform circular shift of each word type's 360-deg delta mask, preserving word repetitions and arc widths), 100x LINE_DEAL (dealing tokens among lines of the same page preserving exact paragraph/line lengths), 100x PARA_SHUF (permuting split-A-fitted paragraph turns delta_p* across paragraphs), plus calibrated positive control PLANT_TWO_POS_PARA (85% wheel words at an independent random turn delta_p per paragraph matching Currier B's 17.5% qo- rate + 15% OOV on the exact ZL_B paragraph/line skeleton)."
kontrola = "100% blind pre-registration (plan.md committed before code @ 4a53953e, seed 20261221); zero parameter deviations. Directly calls box.wheel.thread and box.wheel.envelope. Built-in I290 sanity check passed identically: qokeeody (10 deg) and qokeody (9 deg) both active at delta=-30 deg (330). Calibrated positive control PLANT_TWO_POS_PARA (360/360 valid deltas, qo_rate=17.51%) passed every control gate 100/100 on all three nulls for both bound two-position profiles (QO_ONLY para_carry_diff=63.41% vs ARC 40.85% [100/100], DEAL 48.75% [100/100], PS 49.66% [100/100], adj_diff=56.38% [100/100, 99/100]; JOINT_QO_1T para_carry_diff=88.14% vs 47.14%/55.12%/47.76% [100/100 all three], adj_diff=76.74% [100/100 both]), whereas GENERAL_2POS failed the control gate (PS=47/100, DEAL=92/100, ARC=97/100) because 75.6-76.9% of tokens collapse to 360-deg jokers (marked not evaluable, quantitatively confirming I296's blindness diagnosis for unconstrained two-position splits). ZL and IT are two transcriptions of the same sites (transcription independence, not independent replication). Limits: closes I296's qo/qok + 1-thread paragraph-turn hypothesis on 12|34 PROTOTYPE_CUTS; unconstrained two-position splits without a rule binding the second position are underpowered (not evaluable), and other explicit two-position binding rules (e.g. fixed angular offset between thread 1 and thread 2) are untested here."
skript = "data/results/2026-12-21_thread_two_position/thread_two_position.py"
verdikt = "refuted"
vysledek = "Closing I296's open limit on box.wheel.thread (12|34, PROTOTYPE_CUTS, CLEAN): bound two-position qo/qok + 1-thread paragraph turn carry is cleanly refuted on Currier B prose across both QO_ONLY and JOINT_QO_1T (while PLANT_TWO_POS_PARA passes 100/100 against all three nulls on both profiles: 63.41% and 88.14% para_carry_diff vs 40.9-55.1% nulls), whereas unconstrained GENERAL_2POS is not evaluable because 75.60% (ZL_B) / 76.93% (IT_B) of tokens collapse to 360-deg jokers and PLANT_TWO_POS_PARA misses the PARA_SHUF gate (47/100). Notably, QO_ONLY deviates in the opposite direction below all 100/100 PARA_SHUF draws in both transcriptions: alternating lines within a paragraph share turns for non-repeated qo- remainders LESS often than when paragraph turns are permuted across paragraphs (26.50% vs 30.56% ZL_B, 0/100; 26.93% vs 31.86% IT_B, 0/100; two untested readings left open in limits: either a diff_word conditioning artifact or genuine alternation). On JOINT_QO_1T (n=3,776/3,813, reducing unreadable 0-deg tokens from 22.7% to 16.2%), para_carry_diff gives 30.61% ZL_B (ARC 99/100, DEAL 79/100 [30.08%], PARA_SHUF 22/100 [31.04%]) and 29.87% IT_B (ARC 97/100, DEAL 38/100 [30.01%], PARA_SHUF 6/100 [31.03%]); BASELINE_1T reproduces I296's null carry (27.76%/27.84%, DEAL 54-55/100, PARA_SHUF 6-7/100). Apparent carry on all tokens including exact repeats (carry_all PS 100/100) vanishes completely once words repeated from split A are excluded."
fakta = ["I628"]
skripty = ["data/results/2026-12-21_thread_two_position/thread_two_position.py"]
soubory = ["plan.md", "two_position_profiles.tsv", "two_position_carry.tsv"]
data_v_gitu = true
vyplneno = "21 Dec 2026"
```

Pre-registered blindly in [plan.md](plan.md) (`4a53953e`, seed `20261221`) before writing [thread_two_position.py](thread_two_position.py) and executed with zero parameter deviations. Exact profile definitions implemented in the script (resolving the phrasing draft on line 21 of `plan.md`): `QO_ONLY` evaluates strictly the `qo`/`qok`-stripped remainder `T_1T(w[2:]) | T_1T(w[3:])` on `qo-` words that are not already `360°`-trivial under `T_1T(w)`; `JOINT_QO_1T` evaluates `T_1T(w)` on `non-qo` words and `T_1T(w) | T_QO_strip(w)` on `qo-` words. **Directly calls `box.wheel.thread` and `box.wheel.envelope`** (`PROTOTYPE_CUTS = {whole, left, right}`, `grouping = "12|34"`, `same = CLEAN`, `RINGS = ALL_RINGS` — the exact glyph-span geometry of `I290`/`I296`). `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication).

## 1. Startup Check and Calibrated Positive Control (`PLANT_TWO_POS_PARA`)

- **Built-in `I290` sanity check:** `qokeeody` (`10°` total width) and `qokeody` (`9°` total width) are both active at `delta = -30°` (`330°`) in `box.wheel.thread`, matching `I290`/`I296` identically.
- **`PLANT_TWO_POS_PARA`** (`85%` wheel tokens sampled at an independent random physical turn `delta_p` per paragraph matching Currier B's `17.51%` `qo-` rate + `15%` OOV on the exact `ZL_B` paragraph/line skeleton, `360/360` valid deltas):
  - **`QO_ONLY` — PASSED (`100%`):** `para_carry_diff = 63.41%` (`n = 910`) vs `ARC_SHIFT` `40.85%` (**`100/100`**), `LINE_DEAL` `48.75%` (**`100/100`**), `PARA_SHUF` `49.66%` (**`100/100`**); `adj_carry_diff = 56.38%` (`100/100`, `99/100`).
  - **`JOINT_QO_1T` — PASSED (`100%`):** `para_carry_diff = 88.14%` (`n = 6,014`) vs `ARC_SHIFT` `47.14%` (**`100/100`**), `LINE_DEAL` `55.12%` (**`100/100`**), `PARA_SHUF` `47.76%` (**`100/100`**); `adj_carry_diff = 76.74%` (`100/100`, `100/100`).
  - **`BASELINE_1T` — PASSED (`100%`):** `para_carry_diff = 77.52%` (`100/100` all three).
  - **`GENERAL_2POS` — NOT EVALUABLE (control gate missed):** `para_carry_diff = 61.99%` (`n = 755`) misses `PARA_SHUF` (`47/100`, mean `62.05%`), `LINE_DEAL` (`92/100`), and `ARC_SHIFT` (`97/100`) because `75.6–76.9%` of tokens collapse to `360°` jokers and the remaining `16.6–17.2%` have `162–165°` mean arc width — quantitatively confirming `I296`'s diagnosis that unconstrained two-position splits lose sensitivity to `delta`.

## 2. Pre-Registered Verdict (`H_two_pos_thread`): **REFUTED on `QO_ONLY` & `JOINT_QO_1T`; `GENERAL_2POS` NOT EVALUABLE**

Reported strictly by the letter against the pre-registered `>= 98/100` gate on ALL THREE nulls (`ARC_SHIFT`, `LINE_DEAL`, `PARA_SHUF`) on **`para_carry_diff`** in BOTH `ZL_B` and `IT_B`:
- **`QO_ONLY` (`0/3` nulls cleared):** `26.50%` (`ZL_B`, `n = 400`) vs `ARC_SHIFT` `86/100` (`23.54%`), `LINE_DEAL` `88/100` (`24.20%`), **`PARA_SHUF` `0/100` (`30.56%`)**; `26.93%` (`IT_B`, `n = 401`, `84/100`, `82/100`, **`0/100` [`31.86%`]**). Even `para_best_cov` sits inside nulls (`41–48/100` `ARC_SHIFT`, `47–75/100` `LINE_DEAL`).
- **`JOINT_QO_1T` (`1/3` nulls cleared in `ZL_B`, `0/3` in `IT_B`):** `30.61%` (`ZL_B`, `n = 3,776`) vs `ARC_SHIFT` `99/100` (`28.15%`, global wheel attractors such as `I298`'s `-113°`), **`LINE_DEAL` `79/100` (`30.08%`)**, **`PARA_SHUF` `22/100` (`31.04%`)**; `29.87%` (`IT_B`, `n = 3,813`, `ARC 97/100`, **`DEAL 38/100` [`30.01%`]**, **`PS 6/100` [`31.03%`]**).
- **`BASELINE_1T` (reproduces `I296` across all Currier B):** `27.76%` (`ZL_B`, `DEAL 55/100`, `PS 7/100`) and `27.84%` (`IT_B`, `DEAL 54/100`, `PS 6/100`).
- **Opposite-direction deviation on `QO_ONLY` (`0/100` vs `PARA_SHUF` in both transcriptions):** On `para_carry_diff`, real `QO_ONLY` sits *below* all `100/100` `PARA_SHUF` draws (`26.50%` vs `30.56%` `ZL_B`; `26.93%` vs `31.86%` `IT_B`) — alternating lines of a paragraph share turns for non-repeated `qo-` remainders *less* often than when turns are permuted across paragraphs. Two untested readings remain open: (a) a conditioning artifact of the `diff_word` filter (excluding types repeated from `split A` selectively removes the exact types `delta_p*` was fitted to, while leaving those frequent types available to permuted turns from other paragraphs), or (b) genuine within-paragraph alternation of `qo-` remainders across lines. (Apparent carry on `carry_all` including repeats passes `PARA_SHUF` `100/100` and vanishes once repeated types are excluded.)

## 3. Part A: Profile Token Shares (`two_position_profiles.tsv`)

| Corpus | Profile | Total tokens | `0°` impossible | `1–359°` `delta`-informative (`n`, mean arc width) | `360°` joker |
| :--- | :--- | ---: | ---: | ---: | ---: |
| `ZL_B` | `BASELINE_1T` | `22,894` | `22.66%` | `47.50%` (`10,875`, `94.4°`) | `29.84%` |
| `ZL_B` | `QO_ONLY` | `22,894` | `84.31%` | `6.88%` (`1,575`, `78.9°`) | `8.81%` |
| `ZL_B` | `JOINT_QO_1T` | `22,894` | `16.24%` | `45.10%` (`10,325`, `101.7°`) | `38.66%` |
| `ZL_B` | `GENERAL_2POS` | `22,894` | `7.78%` | `16.62%` (`3,805`, `161.9°`) | **`75.60%`** |
| `IT_B` | `BASELINE_1T` | `22,526` | `22.91%` | `48.81%` (`10,994`, `94.8°`) | `28.29%` |
| `IT_B` | `QO_ONLY` | `22,526` | `84.00%` | `6.98%` (`1,572`, `80.1°`) | `9.03%` |
| `IT_B` | `JOINT_QO_1T` | `22,526` | `16.43%` | `46.26%` (`10,420`, `102.3°`) | `37.31%` |
| `IT_B` | `GENERAL_2POS` | `22,526` | `5.90%` | `17.17%` (`3,868`, `164.6°`) | **`76.93%`** |

## 4. Part B & C: Paragraph Coherence and Carry (`two_position_carry.tsv`, `100×` Nulls)

| Corpus | Profile | `para_best` (`A`/`D`) | `carry_all` (`A`/`D`/`PS`) | **`carry_diff`** (`n`) | `carry_diff` `A` (mean) | `carry_diff` `D` (mean) | `carry_diff` `PS` (mean) | `adj_diff` (`A`/`D`) |
| :--- | :--- | :---: | :---: | ---: | :---: | :---: | :---: | :---: |
| `ZL_B` | `BASELINE_1T` | `53.11%` (`100`/`100`) | `34.97%` (`99`/`87`/`100`) | `27.76%` (`3,938`) | `99/100` (`26.13%`) | `55/100` (`27.72%`) | `7/100` (`28.76%`) | `27.40%` (`79`/`48`) |
| `ZL_B` | `QO_ONLY` | `76.32%` (`48`/`75`) | `43.71%` (`68`/`84`/`100`) | `26.50%` (`400`) | `86/100` (`23.54%`) | `88/100` (`24.20%`) | `0/100` (`30.56%`) | `25.40%` (`89`/`82`) |
| `ZL_B` | `JOINT_QO_1T` | `55.52%` (`100`/`100`) | `37.34%` (`99`/`99`/`100`) | `30.61%` (`3,776`) | `99/100` (`28.15%`) | `79/100` (`30.08%`) | `22/100` (`31.04%`) | `29.96%` (`93`/`83`) |
| `IT_B` | `BASELINE_1T` | `53.06%` (`100`/`100`) | `35.19%` (`100`/`95`/`100`) | `27.84%` (`3,998`) | `98/100` (`25.90%`) | `54/100` (`27.70%`) | `6/100` (`28.87%`) | `27.86%` (`92`/`80`) |
| `IT_B` | `QO_ONLY` | `76.23%` (`41`/`47`) | `42.51%` (`58`/`64`/`100`) | `26.93%` (`401`) | `84/100` (`24.04%`) | `82/100` (`24.93%`) | `0/100` (`31.86%`) | `25.00%` (`83`/`52`) |
| `IT_B` | `JOINT_QO_1T` | `55.40%` (`100`/`99`) | `36.78%` (`99`/`93`/`100`) | `29.87%` (`3,813`) | `97/100` (`28.09%`) | `38/100` (`30.01%`) | `6/100` (`31.03%`) | `30.28%` (`99`/`91`) |
| `PLANT` | `BASELINE_1T` | `85.07%` (`100`/`100`) | `80.65%` (`100`/`100`/`100`) | `77.52%` (`5,521`) | `100/100` (`44.72%`) | `100/100` (`49.88%`) | `100/100` (`45.72%`) | `63.30%` (`100`/`100`) |
| `PLANT` | `QO_ONLY` | `96.67%` (`100`/`100`) | `78.72%` (`100`/`100`/`100`) | `63.41%` (`910`) | `100/100` (`40.85%`) | `100/100` (`48.75%`) | `100/100` (`49.66%`) | `56.38%` (`100`/`99`) |
| `PLANT` | `JOINT_QO_1T` | `94.75%` (`100`/`100`) | `92.37%` (`100`/`100`/`100`) | `88.14%` (`6,014`) | `100/100` (`47.14%`) | `100/100` (`55.12%`) | `100/100` (`47.76%`) | `76.74%` (`100`/`100`) |
| `PLANT` | `GENERAL_2POS`* | `96.64%` (`100`/`100`) | `69.00%` (`97`/`99`/`100`) | `61.99%` (`755`) | `97/100` (`56.47%`) | `92/100` (`59.47%`) | `47/100` (`62.05%`) | `59.20%` (`92`/`67`) |

\* `GENERAL_2POS` is **not evaluable** (missed control gate due to `75.6–76.9%` `360°` joker collapse; real `ZL_B`/`IT_B` `carry_diff` rows are `51.41%`/`52.42%`, `PS 36–37/100`, recorded in `two_position_carry.tsv`).

## 5. Limits

- Closes `I296`'s specific two-position mechanism (`qo`/`qok` from position 1 + 1-thread `12|34` remainder under a shared paragraph turn `delta`) on `box.wheel.thread` (`PROTOTYPE_CUTS`, `CLEAN`), distinct from `I425` (`o`-omission) and `I426` (per-word turn at fixed `qokar`).
- **Open observation (`QO_ONLY` below `100/100` `PARA_SHUF`):** Real `QO_ONLY` `para_carry_diff` sits below all `100/100` permuted-paragraph draws in both `ZL_B` (`26.50%` vs `30.56%`) and `IT_B` (`26.93%` vs `31.86%`). Neither of the two candidate readings (`diff_word` conditioning artifact vs. real line-to-line alternation) was tested here; symmetric `PARA_SHUF_SYM` in `I629` removes the downward shift on `BASELINE_1T` (`4/100 → 50/100` `ZL_B`, `2/100 → 31/100` `IT_B`), while `QO_ONLY` itself was not re-run under the symmetric null.
- Unconstrained two-position splits (`GENERAL_2POS`) collapse `76–77%` of Currier B tokens into `360°` jokers and are underpowered even on `PLANT_TWO_POS_PARA` (`not evaluable`); other explicit geometric constraints binding the second thread position (e.g. a fixed angular step between thread 1 and thread 2, or a turn per line with a different 3-disc grouping) are not tested here.

## 6. Files

- [plan.md](plan.md) — blind pre-registration committed before code (`4a53953e`).
- [thread_two_position.py](thread_two_position.py) — `box.wheel.thread` two-position profile builder + `100×` nulls + `PLANT_TWO_POS_PARA` (`191.2s`).
- [two_position_profiles.tsv](two_position_profiles.tsv) — Part A token share breakdown (`0°` / `1–359°` / `360°`).
- [two_position_carry.tsv](two_position_carry.tsv) — Part B & C paragraph coherence, out-of-sample carry, and planted control table.
