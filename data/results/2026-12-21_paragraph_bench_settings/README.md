# I642: Paragraph Openers (`lines 2..N`) and Mid-Text Benched Gallows (`cXh`) as State Settings (`odstavec_nastaveni`)

```toml
code = "I642"
date = "2026-12-21"
verdict = "partly"
theory = "odstavec_nastaveni"
script = "data/results/2026-12-21_paragraph_bench_settings/paragraph_bench_settings.py"
plan = "data/results/2026-12-21_paragraph_bench_settings/plan.md"
input = "box.sources.pages (zl, it; Currier B FULL/ODD/EVEN & Currier A FULL; kind='P'); purely text-level (box.sources.wheel.glyphs(2) is used only to draw Panel C of the SVG and does not enter any measurement)"
output = "para_body_results.tsv, bench_switch_results.tsv, para_bench_align_results.tsv, bench_lag_profiles.tsv, paragraph_bench_profiles.svg"
nulls = "200x WITHIN_PAGE_PARA_SHUF (Part 1); 200x LABEL_SHUF, 200x BARE_MATCHED, 200x TIME_REV (Part 2); 200x para/bench shuffles (Part 3)"
control = "Exact real-skeleton PLANT_100 & PLANT_50 across all 3 parts (Part 2 plant retains real bare-gallows anchors, so nominal -15 pp realizes -0.102 on B FULL and -0.056 on EVEN); 3/3 startup sanity checks passed 100% (I255 anchor 13.59x, exact null invariance, max_diff=0)"
metrics = "S_PARA_6CH, delta_cos_vocab, delta_pf_body; delta_kt_cth, delta_kt_diff, delta_sh_cth, S_4G across W_3W/W_LAG2/W_LINE; cos_align"
threshold = "PLANT_100 >= 196/200 on every primary null (evaluability gate); real >= 196/200 in both ZL and IT"
seed = 20261221
transcription = "ZL & IT (two transcriptions of the same sites: transcription independence, not independent replication)"
limits = "Purely text-level test (wheel geometry does not enter any measure): tests only one surface consequence (a shift >= 5 pp in 6 word-feature proportions on paragraph bodies lines 2..N and realized >= 0.10 post-cth shift on W_3W B FULL), not the wheel-level 'move the beak to X' mechanism itself; Part 2 confirmatory EVEN-only, W_LAG2 (LS), W_LINE, S_4G, Currier A, and Part 3 W_3W are underpowered (not evaluable) under PLANT_100; Part 2 B FULL gate is not independent of real text (anchors retain real bare gallows and include the odd half)"
note = "Nothing passes (0/10 evaluable primary cells); verdict 'partly' (⚠) reflects lack of control power on pre-registered confirmatory EVEN cells, NOT that part of the theory holds"
```

## 1. Question & Pre-registration

This is a **purely text-level test** (wheel geometry does **not** enter any measurement; `box.sources.wheel.glyphs(2)` is used solely to draw decorative Panel C of `paragraph_bench_profiles.svg`). It tests a surface-proportion consequence of RemoteFox's `odstavec_nastaveni` hypothesis (1 Nov 2026: *"i have a suspicion that the first sign of a paragraph is actually a setting of the wheel"*; supplement: *"the bench tells you where to move the beak. and it is not 'i copy t', but 'i moved the beak to t'"*), not the wheel-level beak-moving mechanism itself, across three linked parts pre-registered in `plan.md` (`@ 61b40259`) before running any test code on `EVEN` folios or `IT`:

1. **Part 1 (`PARAGRAPH_SETTING`, lines `2..N`):** Strictly excluding line 0 (already covered by `E5` and `I255`), do paragraphs on the **same page** opening with different gallows (`GALLOWS4 = {p, f, t, k}`) or general first units (`OPENER6 = {p, f, t, k, o, OTHER}`) differ systematically on lines `2..N` across 6 surface channels (`k/(k+t)`, `qo-`, `sh-`, `ch-`, `-dy`, `-aiin`) or within-page vocabulary cosine similarity, against `200× WITHIN_PAGE_PARA_SHUF`?
2. **Part 2 (`BENCH_SWITCH`, mid-text `cXh` on `li >= 1`):** Does a benched gallows (`ckh, cth, cph, cfh`) induce a **time-asymmetric downstream state shift** (`AFTER − BEFORE`) across `W_3W` (`±3` words, line-interior), `W_LAG2` (`lag +2` minus `lag -2`), or `W_LINE` (`next line` minus `prev line`) that beats `200× LABEL_SHUF` (within-page stratified by ending and line-position quartile), `200× BARE_MATCHED` (1:1 page + ending + position-matched bare gallows `BARE X`), and `200× TIME_REV` (per-paragraph time reversal)?
   - **Disclosure (also in `plan.md`):** Prior odd-folio exploration on `ZL` Currier B showed an apparent `cth` drop (`-0.122` on `W_3W`, `-0.041` on `W_LINE`, and a `sh-` drop). The untouched `EVEN` folios (`41` folios in both `ZL` and `IT`) serve as the blind holdout alongside `FULL` Currier B and `FULL` Currier A.
3. **Part 3 (`PARA_BENCH_ALIGN`):** Do paragraph openers `{p, f, t, k}` on lines `2..N` and mid-text benches `{cph, cfh, cth, ckh}` push the 6 channels in the **same direction** (`cos_align`)?

Visual overview of all three panels (exploratory `ODD` vs blind `EVEN` `cth` curves, paragraph body residuals, and decorative Ring-2 gallows reference on `f57v`): [`paragraph_bench_profiles.svg`](paragraph_bench_profiles.svg).

---

## 2. Pre-registered Verdict (By the Letter of `plan.md`)

**Nothing passes (`0/10` evaluable primary cells pass). Verdict `partly` (`⚠`) is assigned strictly because the pre-registered confirmatory cells (`EVEN` holdout) and fine-stratum Part 2/3 cells miss `PLANT_100 >= 196/200` (`not evaluable`), NOT because any part of the theory holds:**

- **Part 1 (`S_PARA_6CH` on lines `2..N`): `✖` (`6/6` evaluable, `0/6` pass).** All `6/6` `PLANT_100` (`±10 pp`) cells (`GALLOWS4` & `OPENER6` × `B FULL`, `B EVEN`, `A FULL`) pass `200/200` (and half-strength `±5 pp` `PLANT_50` clears `193–200/200`). Real Currier B and Currier A fail everywhere (`GALLOWS4 B FULL`: `ZL 26/200`, `IT 63/200`; `OPENER6 B FULL`: `ZL 12/200`, `IT 30/200`; `A FULL`: `93–147/200`).
  - **Below-null anomaly (unknown cause):** Several Currier B cells sit markedly *below* `WITHIN_PAGE_PARA_SHUF` (`OPENER6 B EVEN`: `2/200` `ZL`, `9/200` `IT`; `OPENER6 B FULL`: `12/200` `ZL`; `GALLOWS4 B EVEN`: `7/200` `ZL`), meaning paragraphs with different openers on the same page are more similar to each other than random within-page relabellings. An untested candidate is that opener class correlates with paragraph length or position on the page, which `WITHIN_PAGE_PARA_SHUF` does not hold fixed.
  - **`p/f` rate on lines `2..N`:** The combined `p/f` rate on lines `2..N` is `13.33‰` against `181.17‰` on line 0 (non-first words, confirming `I255`); opener dependence of the remainder (`delta_pf_body`) and `delta_cos_vocab` miss `196/200` under the gentle `±10 pp` plant and are `not evaluable`.
- **Part 2 (`BENCH_SWITCH`, mid-text `cXh`): `0/3` evaluable primary cells pass; no post-`cth` shift of realized magnitude `>= 0.10`, while smaller shifts are not resolved by this test.**
  - **Plant power & anchor caveat:** Because the Part 2 plant keeps real bare-gallows words (`bare_gallows`, lines 296–304) in place for exact `BARE_MATCHED` stratification—and those words supply most of the `k`/`t` tokens in each window—the post-bench window is a mixture of real text and tilted words. Nominal `-15 pp` therefore realizes `-0.102` on `B FULL` and `-0.056` on `EVEN`, while `PLANT_50` realizes `-0.072` (`B FULL`, missing the gate at `163/168/198`) and `-0.061` (`EVEN`, slightly larger than `PLANT_100` from single-draw noise). Moreover, the `B FULL` gate is **not independent of real text**: the preserved bare-gallows anchors carry the real text's own signal, including the odd half where the drop was first noticed.
  - **Measured `W_3W B FULL` (`3/3` evaluable at realized `>= 0.10` / `-0.031` `sh`, `PLANT_100` `197–200/200` on all 3 nulls `LS / BM / TR`):** `0/3` pass in both `ZL` and `IT`:
    - `delta_kt_cth`: no post-`cth` shift of realized size `>= 0.10` (smaller shifts cannot be resolved by this test); observed `-0.065` `ZL` (`LS 111 / BM 186 / TR 196`) and `-0.051` `IT` (`79/162/191`), collapsing on the untouched blind `EVEN` half to `-0.024` `ZL` (`76/94/138`) and `+0.007` `IT` (`48/14/85`) (vs `ODD -0.122/-0.127`).
    - `delta_kt_diff`: observed `+0.061` `ZL` (`100/184/187`) and `+0.044` `IT` (`66/154/175`); blind `EVEN` `+0.040` `ZL` and `-0.002` `IT`.
    - `delta_sh_cth`: on `B FULL`, observed `-0.037` `ZL` and `-0.038` `IT` beat `BARE_MATCHED` and `TIME_REV` `200/200` in both transcriptions, while missing `LABEL_SHUF` (`192/200` `ZL`, `164/200` `IT`); `B FULL` includes the odd half where the drop was noticed (`-0.068/-0.076`), whereas on the blind `EVEN` half it is `-0.014` `ZL` (`178/190/171`) and `-0.009` `IT` (`123/184/143`).
  - **Underpowered (`not evaluable`) Part 2 cells:** `EVEN`-only, `W_LAG2` (`LS`), `W_LINE`, `S_4G`, and `Currier A` miss `PLANT_100 >= 196/200` (fine `(page, ending_class, pos_quartile)` stratification freezes `30.8%` of bench occurrences—`26.3%` same-type strata + `4.5%` singletons—in `LABEL_SHUF`, and a 6-word state only partially overlaps `W_LINE`). Descriptively, `W_LINE` reverses sign on blind `EVEN` (`+0.037` `ZL`, `+0.047` `IT` vs `ODD -0.041/-0.038`, leaving `FULL` flat at `+0.005/+0.010`).
- **Part 3 (`PARA_BENCH_ALIGN`): `0/1` evaluable cell passes.** On `W_LINE B FULL` (`PLANT_ALIGN_100` clears the gate right at `196/200` `w_P` and `199/200` `w_B` in one draw), real `cos_align` **fails** `w_P` in both `ZL` (`+0.2449`, `147/200`) and `IT` (`+0.0434`, `114/200`) and is negative on `EVEN` (`-0.2310` / `-0.1828`). `W_3W B FULL` and `A FULL` miss `PLANT_ALIGN_100` (`not evaluable`; real `EVEN` `-0.0857 / -0.3347`, `A FULL` `-0.1835 / -0.1703`).

---

## 3. Startup Sanity Checks (100% Passed)

1. **`I255` anchor & line-0 exclusion:** On `ZL` Currier B, non-first words of line 0 have `p/f = 181.17‰` vs `13.33‰` on lines `2..N` combined (`ratio = 13.59×`, confirming `I255` and strict separation of line 0 from Part 1 & Part 2 targets).
2. **`WITHIN_PAGE_PARA_SHUF` invariance:** Verified exact preservation of per-page opener multisets across all `82` eligible pages.
3. **Metric exactness:** Batch/vectorized Part 2 calculators matched independent naive scalar reference loops across `50` random shuffles with `max_diff = 0.000e+00`.

---

## 4. Detailed Results

### 4.1 Part 1 — Paragraph Opener → Body (`lines 2..N`, `para_body_results.tsv`)

All `S_PARA_6CH` cells are **evaluable** (`PLANT_100 = 200/200`); `delta_cos_vocab` and `delta_pf_body` are `not evaluable` under this plant (`*`).

| Mode | Corpus | Source | `n_paras` | `S_PARA_6CH` (null) | `wins/200` | `Δcos_vocab*` (`wins`) | `Δpf_body*` (`wins`) |
|---|---|---|---:|---:|---:|---:|---:|
| `GALLOWS4` | `B FULL` | `PLANT_100` | 359 | `0.3192` (`0.0457`) | **200/200** | `+0.0095` (155) | `-0.0014` (46) |
| `GALLOWS4` | `B FULL` | `PLANT_50` | 359 | `0.1404` (`0.0455`) | **200/200** | `+0.0212` (185) | `+0.0038` (180) |
| `GALLOWS4` | `B FULL` | **`ZL`** | 359 | `0.0230` (`0.0468`) | **26/200** | `+0.0061` (132) | `+0.0017` (142) |
| `GALLOWS4` | `B FULL` | **`IT`** | 360 | `0.0253` (`0.0450`) | **63/200** | `-0.0076` (38) | `+0.0037` (169) |
| `GALLOWS4` | `B EVEN` | `PLANT_100` | 173 | `0.2369` (`0.0886`) | **200/200** | `+0.0279` (160) | `-0.0020` (42) |
| `GALLOWS4` | `B EVEN` | **`ZL` / `IT`** | 173 / 174 | `0.0295` / `0.0540` | **7 / 77** | `+0.0218` / `-0.0011` | `+0.0024` / `+0.0057` |
| `GALLOWS4` | `A FULL` | `PLANT_100` | 116 | `0.5146` (`0.1306`) | **200/200** | `+0.0658` (185) | `+0.0043` (148) |
| `GALLOWS4` | `A FULL` | **`ZL` / `IT`** | 116 / 128 | `0.1386` / `0.0979` | **110 / 93** | `+0.0039` / `-0.0059` | `+0.0013` / `+0.0014` |
| `OPENER6` | `B FULL` | `PLANT_100` | 440 | `0.3076` (`0.0616`) | **200/200** | `+0.0149` (173) | `-0.0014` (54) |
| `OPENER6` | `B FULL` | **`ZL` / `IT`** | 440 / 441 | `0.0292` / `0.0340` | **12 / 30** | `+0.0181` / `+0.0037` | `+0.0017` / `+0.0037` |
| `OPENER6` | `B EVEN` | `PLANT_100` | 209 | `0.2400` (`0.1072`) | **200/200** | `+0.0408` (193) | `-0.0020` (46) |
| `OPENER6` | `B EVEN` | **`ZL` / `IT`** | 209 / 214 | `0.0402` / `0.0530` | **2 / 9** | `+0.0255` / `+0.0037` | `+0.0024` / `+0.0057` |
| `OPENER6` | `A FULL` | `PLANT_100` | 168 | `0.4866` (`0.1518`) | **200/200** | `+0.0677` (191) | `+0.0043` (152) |
| `OPENER6` | `A FULL` | **`ZL` / `IT`** | 168 / 180 | `0.1810` / `0.1448` | **147 / 116** | `+0.0664` (195) / `+0.0182` (154) | `+0.0013` / `+0.0014` |

### 4.2 Part 2 — Mid-Text Benched Gallows `cXh` (`AFTER − BEFORE`, `bench_switch_results.tsv`)

Wins reported as `LS / BM / TR` out of `200`. Only `W_3W B FULL` (`delta_kt_cth`, `delta_kt_diff`, `delta_sh_cth`, at realized `PLANT_100` magnitude `-0.102 / +0.151 / -0.031`) clears `>= 196/200` on all 3 nulls; cells where `PLANT_100 < 196/200` on a null are marked `not evaluable` on that null. `BARE_MATCHED` achieved `98.0–99.5%` same-page matching across all Currier B windows.

| Window | Corpus | Source | `n_b` (`t`/`k`) | `Δkt(cth)` (`LS/BM/TR`) | `Δkt(ckh−cth)` (`LS/BM/TR`) | `Δsh(cth)` (`LS/BM/TR`) | `S_4G` (`LS/BM/TR`) |
|---|---|---|---:|---:|---:|---:|---:|
| **`W_3W`** | `B FULL` | `PLANT_100` | 696 (242/429) | `-0.102` (**198/200/200**) | `+0.151` (**197/200/200**) | `-0.031` (**199/200/200**) | `0.0059` (193/198/200) |
| **`W_3W`** | `B FULL` | `PLANT_50` | 696 (242/429) | `-0.072` (163/168/198) | `+0.094` (165/185/200) | `-0.019` (200/200/190) | `0.0030` (134/120/187) |
| **`W_3W`** | `B FULL` | **`ZL`** | 696 (242/429) | `-0.065` (111/186/196) | `+0.061` (100/184/187) | `-0.037` (192/200/200) | `0.0015` (37/28/77) |
| **`W_3W`** | `B FULL` | **`IT`** | 695 (244/428) | `-0.051` (79/162/191) | `+0.044` (66/154/175) | `-0.038` (164/200/200) | `0.0015` (25/6/93) |
| `W_3W` | `B EVEN` | `PLANT_100` | 376 (138/225) | `-0.056` (166/186/185) | `+0.106` (157/198/198) | `-0.009` (192/199/133) | `0.0049` (152/98/183) |
| `W_3W` | `B EVEN` | **`ZL` (blind)** | 376 (138/225) | **`-0.024`** (76/94/138) | `+0.040` (61/83/161) | `-0.014` (178/190/171) | `0.0030` (78/5/145) |
| `W_3W` | `B EVEN` | **`IT` (blind)** | 372 (136/223) | **`+0.007`** (48/14/85) | `-0.002` (35/45/101) | `-0.009` (123/184/143) | `0.0020` (26/1/59) |
| `W_3W` | `B ODD` | `ZL` / `IT` (expl.) | 320 / 323 | `-0.122` / `-0.127` | `+0.093` / `+0.105` | `-0.068` / `-0.076` | `0.0032` / `0.0040` |
| `W_3W` | `A FULL` | `ZL` / `IT` | 653 / 656 | `-0.001` / `-0.003` | `-0.020` / `-0.015` | `-0.017` / `-0.009` | `0.0025` / `0.0018` |
| `W_LAG2` | `B FULL` | `PLANT_100` | 672 (233/415) | `-0.170` (179/200/200) | `+0.210` (177/200/200) | `-0.034` (154/194/198) | `0.0131` (176/187/198) |
| `W_LAG2` | `B FULL` | **`ZL` / `IT`** | 672 / 675 | `-0.195` (150/200/200) / `-0.224` (121/200/200) | `+0.184` (151/200/200) / `+0.192` (106/200/198) | `-0.034` / `-0.046` | `0.0093` / `0.0150` |
| `W_LAG2` | `B EVEN` | **`ZL` / `IT`** | 370 / 368 | `-0.140` (150/195/192) / `-0.078` (78/62/170) | `+0.185` (145/192/193) / `+0.089` (59/58/164) | `-0.007` / `-0.015` | `0.0146` / `0.0126` |
| `W_LAG2` | `A FULL` | `ZL` / `IT` | 636 / 634 | `+0.059` / `+0.038` | `-0.045` / `-0.072` | `+0.011` / `+0.008` | `0.0121` / `0.0134` |
| `W_LINE` | `B FULL` | **`ZL` / `IT`** | 670 / 664 | `+0.005` (189/175/87) / `+0.010` (192/181/74) | `+0.024` / `+0.021` | `-0.012` / `-0.010` | `0.0007` / `0.0005` |
| `W_LINE` | `B EVEN` | **`ZL` / `IT`** | 372 / 364 | `+0.037` / `+0.047` | `+0.000` / `-0.004` | `-0.002` / `+0.008` | `0.0017` / `0.0026` |

### 4.3 Lag Profile Note (`bench_lag_profiles.tsv`)

Inspection of the full `lag -4..+4` curve around `cth` on Currier B (`ZL FULL`, `n = 285`: `m4 0.672, m3 0.563, m2 0.651, m1 0.624 | [cth] | p1 0.577, p2 0.452, p3 0.604, p4 0.654`; `IT FULL`: `m2 0.670 -> p2 0.445, p3 0.615`) shows that the `k/(k+t)` dip is confined strictly to the single word at `lag +2` (`52k/63t` vs `66k/36t` at `m2`), immediately rebounds at `p3` (`0.604`), does not persist to the next line (`prv 0.637 -> nxt 0.641`), weakens on untouched `IT EVEN` (`0.594 -> 0.516`, `BM 62/200`), and reverses sign on Currier A (`+0.059/+0.038`). For `sh-` on `B FULL`, rates at `+1` and `+2` are `0.029` and `0.043` (`IT 0.025 / 0.034`) after `cth` (vs `0.08–0.10` before) compared with `0.072` and `0.075` (`IT 0.075 / 0.077`) after `ckh` (vs `0.07–0.09` before); on the blind `EVEN` half, `delta_sh_cth` drops to `-0.014` `ZL` and `-0.009` `IT`.

### 4.4 Part 3 — Paragraph ↔ Bench Alignment (`para_bench_align_results.tsv`)

| Window | Corpus | Source | Shared `g` | `cos_align` | `wins_para_shuf` | `wins_bench_shuf` |
|---|---|---|---|---:|---:|---:|
| `W_LINE` | `B FULL` | `PLANT_ALIGN_100` | `ptk` | `+0.5554` | **196/200** | **199/200** |
| `W_LINE` | `B FULL` | **`ZL` / `IT`** | `ptk` | `+0.2449` / `+0.0434` | **147 / 114** | 198 / 196 |
| `W_LINE` | `B EVEN` | **`ZL` / `IT`** | `ptk` | `-0.2310` / `-0.1828` | 48 / 79 | 52 / 25 |
| `W_3W` | `B FULL` | `PLANT_ALIGN_100` | `ptk` | `+0.5267` | 184/200* | 166/200* |
| `W_3W` | `B FULL` | `ZL` / `IT` | `ptk` | `+0.3451` / `+0.0432` | 174 / 96 | 200 / 187 |
| `W_3W` | `B EVEN` | `ZL` / `IT` | `ptk` | `-0.0857` / `-0.3347` | 74 / 37 | 148 / 84 |
| `W_3W` | `A FULL` | `ZL` / `IT` | `pftk` | `-0.1835` / `-0.1703` | 62 / 48 | 21 / 53 |

---

## 5. Honest Limits

- **Purely text-level scope (wheel geometry does not enter):** `box.sources.wheel.glyphs(2)` is used only to draw Panel C of `paragraph_bench_profiles.svg` and enters no measurement. This experiment tests only one surface consequence of `odstavec_nastaveni` (a shift of `>= 5 pp` in 6 word-feature proportions on paragraph bodies `lines 2..N` by opener, and a realized `>= 0.10` post-`cth` shift on `W_3W B FULL`), not the wheel-level "move the beak to sign X" mechanism itself (which remains untested).
- **Part 2 plant calibration & non-independence on `B FULL`:** Retaining real bare-gallows anchors inside the Part 2 plant dilutes nominal `-15 pp` to realized `-0.102` (`B FULL`) and `-0.056` (`EVEN`, where `PLANT_50` `-0.061` exceeds `PLANT_100` due to single-draw noise), so this test cannot separate shifts smaller than `~0.10`; moreover, the `B FULL` gate retains real bare-gallows anchors including the odd half where the `cth` drop was first seen.
- **Control power (`not evaluable` cells):** Part 1 `delta_cos_vocab`/`delta_pf_body`, Part 2 `EVEN`-only, `W_LAG2` (`LS`), `W_LINE`, `S_4G`, `Currier A`, and Part 3 `W_3W` miss `196/200` on `PLANT_100` (`30.8%` frozen strata in `LABEL_SHUF`; partial line overlap on `W_LINE`) and are marked `not evaluable`.
- **Part 1 below-null anomaly:** Several Currier B cells (`OPENER6 B EVEN` `2/200` `ZL` & `9/200` `IT`, `B FULL ZL` `12/200`, `GALLOWS4 B EVEN ZL` `7/200`) sit well below `WITHIN_PAGE_PARA_SHUF` for an unknown reason (untested candidate: opener class correlates with paragraph length or page position).
- **Transcription independence:** `ZL` and `IT` are two transcriptions of the same manuscript sites (not independent replication).
- **Non-overlap with prior facts:** Does not re-test the line-0 `p/f` excess (`E5`, `I255`) or the within-word unit break across a bench (`I252`).
