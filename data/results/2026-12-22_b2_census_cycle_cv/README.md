# Stage B2 Follow-Up: Track 1 Reversal, 87-Language Census, Currier B 3-State Cycle & 180-Folio MS 408 CV

```toml
datum = 2026-12-22
jmeno = "b2_census_cycle_cv"
rodina = "audit"
co = "Follow-up to PR #17 adding Track 1 raw-word Skip-PPMI reversal, normalized real-line genre controls, Currier A vs B sparsity control, a 598-text / 87-language empty-quadrant census, Currier B 3-state Markov-1 cycle anatomy, an Arabic Ibn Sina Qanun falsification, a 22-folio Mirador checksheet, and automated ink-geometry CV across 180/183 Yale Beinecke MS 408 IIIF folios."
otazka = "Do normalized real-line historical texts match Currier B's joint signature, what produces Currier B's Lag-2 y/n tent peak, is Currier A's F~0 drop sparsity, and do I534 headroom, <-> breaks, and ',' commas hold in physical MS 408 ink across the codex?"
mira = "Skip-PPMI excess_sv_mass (G/F/F:NoEd/l8-16), skip_pos0 cross-line MI z, word-length clustering z (<=3 vs >=6 and <=median), Lag-2 ending tent peak z, position-preserving 3-edge directed cycle z (ALL, EXCL_TOP20, unique types), and CV ink headroom/gap/pigment metrics vs ZL3b-n."
nula = "100-400 within-folio, within-line, or position-preserving permutations; 10-seed zero-duplication B->A matched-size resampling; Mann-Whitney U and Spearman rank tests on 180 MS 408 folios."
kontrola = "Dual transcriptions (ZL3b-n strict merge-,/split-<-> and IT2a-n split-<->), 598 valid texts across 87 languages (all 79 skipped <2,000w), Arabic Ibn Sina Qanun EXCL_TOP20 collapse, non-pigment blank-gap negative control, 22 manual Yale Mirador spot-checks (incl. 2 unbiased median H1 folios f49r/f88r), and discarded buggy v1 sparsity script excluded."
skript = "data/results/2026-12-22_b2_census_cycle_cv/verify_b_3state_cycle.py"
verdikt = "partly"
vysledek = "0/598 texts (87 languages) match 3/4 or 4/4 Currier B coordinates. Currier A's F~0 drop is real (20/20 matched-size B resamples beat A). Currier B's Lag-2 y/n tent collapses under qo- compaction; its underlying 1-way Markov-1 cycle (non-qo -n -> -edy/-ey/-dy -> qo-* -> -n) survives EXCL_TOP20 (+3.32/+11.82/+6.44z ZL; +2.71/+10.97/+5.88z IT), unique-pair deduplication, and 45/62 >=100-token ZL folios (18/19 in Q13), whereas Arabic Ibn Sina Qanun collapses under EXCL_TOP20 into 'fasl fi al-'. Across 180/183 Yale IIIF folios, <-> breaks track pigment-occupied big gaps (rho=+0.349, p=2.41e-6 vs non-pigment -0.195), all three scribes put extra gallows ink above paragraph openers (H1/H2/H3 med +0.036/+0.045/+0.045, MW H3 vs H1 p=0.661; aligns with I255/I642 while showing pixel density alone cannot separate p/f from k/t), and ',' comma rate is null at 1200px whole-line projection (p50 rho=+0.058, p=0.451)."
fakta = ["I646"]
skripty = [
  "data/results/2026-12-22_b2_census_cycle_cv/full_period_census_88langs.py",
  "data/results/2026-12-22_b2_census_cycle_cv/test_a_vs_b_sparsity_v2.py",
  "data/results/2026-12-22_b2_census_cycle_cv/deep_dissect_b_mechanisms.py",
  "data/results/2026-12-22_b2_census_cycle_cv/probe_non_qo_alternation.py",
  "data/results/2026-12-22_b2_census_cycle_cv/test_2register_b_theory.py",
  "data/results/2026-12-22_b2_census_cycle_cv/verify_b_3state_cycle.py",
  "data/results/2026-12-22_b2_census_cycle_cv/inspect_b_cycle_anatomy.py",
  "data/results/2026-12-22_b2_census_cycle_cv/test_arabic_qanun_vs_voynich_b.py",
  "data/results/2026-12-22_b2_census_cycle_cv/voynich_ink_geometry_cv.py",
]
soubory = [
  "tracks_123_out.json",
  "semitic_agglut_out.json",
  "path_a_local_audit_out.json",
  "path_a_normalized_controls_out.json",
  "a_vs_b_sparsity_v2_out.json",
  "full_period_census_out.json",
  "deep_dissect_b_out.json",
  "non_qo_alternation_out.json",
  "test_2register_b_out.json",
  "verify_b_3state_cycle_out.json",
  "b_cycle_anatomy_out.json",
  "arabic_qanun_and_synth_v3_out.json",
  "full_ms408_ink_geometry.json",
  "ms408_cv_statistical_summary.json",
  "yale_folio_catalog.json",
  "path_a_20folio_iiif_checksheet.md",
  "fig2_ms408_hypotheses_3panel.png",
  "fig3_ms408_gap_width_forensics.png",
]
data_v_gitu = true
vyplneno = "22 Dec 2026"
```

> **Follow-up to PR #17 (`2026-12-19_synthesis_replications`)** — everything held back from PR #17 pending normalized lineated controls and physical MS 408 checks is reported symmetrically here, **including null results and falsifications**. Zero words are decoded.

## Disclosures & Prior Art
- **AI-assistance & feature-anchoring:** Scripts, audits, and prose were prepared with LLM assistance and verified programmatically against raw JSON outputs. Exploratory feature selection can reflect priors baked into LLM weights.
- **Holdout & look-elsewhere status:** No blind 125-page holdout split exists locally (`arXiv:2612.17262` seals all 125 holdout IDs). Treat all z-scores and p-values as exploratory effect sizes.
- **Materiality:** Digital transcriptions (`ZL3b-n`, `IT2a-n`) drive all textual statistics; physical evidence combines a **22-folio manual Mirador check** (`path_a_20folio_iiif_checksheet.md`, web zoom only; microscopic pen-lift stroke order unresolved) and **automated `1200px` classical CV across `180/183` Yale Beinecke MS 408 IIIF folios** (3 skipped: `f69v`, `f71v`, `f88v`).
- **Prior art:** Positive word-length autocorrelation in Voynichese (vs. negative in European prose, and also seen in human-produced gibberish) was documented by **Gaskell & Bowern (2022)**. Prefix/suffix positional constraints and `-y → qo-` tendencies in Currier B are long noted (Currier; Stolfi; Landini & Zandbergen; Bowern & Lindemann; Timm & Schinner). Notice also upstream **`I642`** (`2026-12-21_paragraph_bench_settings`): paragraph openers (`lines 2..N`) and mid-text `cXh` failed blind EVEN-folio state-setting shifts (`0/10` evaluable), while confirming `I255`'s line-0 `p/f` anchor (`13.59×`).
- **License & hygiene:** MIT-licensed (matching `Bystroushaak/lets_crack_voynich` and `JF10R/voynich` `695b2a4eb6bd04c2026e54ae8028bcd301228eb8`). Zero code copied from unlicensed external repositories. Discarded buggy `v1` sparsity script (`page duplication` + Skip-PPMI bug) is excluded; only clean `v2` is included.

---

## 1. Track 1 Raw-Word Skip-PPMI Reversal (`tracks_123_out.json`, `n_shuf=200`)

| Corpus (Unicode raw words) | `G:l1–4` | `F:l1–4` | `F:NoEd` | `F:l8–16` | `drop%` | `ddE1_8` (pp) |
|---|---:|---:|---:|---:|---:|---:|
| `Voynich_ZL_B_raw` (`n=12,985`) | 8.59 | 1.69 | 1.37 | 0.04 | 80.4% | +3.19 |
| `Voynich_IT_B_raw` (`n=12,539`) | 10.03 | 2.21 | 2.14 | 0.41 | 78.0% | +2.96 |
| `Voynich_ZL_A_raw` (`n=5,885`) | 4.68 | **0.00** | 0.05 | 0.00 | **100.0%** | +2.92 |
| `Voynich_IT_A_raw` (`n=5,694`) | 5.46 | **0.00** | 0.11 | 0.00 | **100.0%** | +2.44 |
| `Hebrew_Maimonides_Astro` (`n=7,697`) | 12.93 | 3.13 | 2.96 | **0.00** | **75.8%** | **+4.64** |
| `Turkish_DedeKorkut` (`n=6,946`) | 5.38 | 1.68 | 2.11 | **0.03** | **68.8%** | **+4.59** |
| `Persian_Mansuri_Med` (`n=12,492`) | 4.18 | 0.34 | 0.76 | 0.04 | 91.8% | +0.96 |
| `Arabic_IbnBaytar_Herbal` (`n=7,802`) | 3.25 | 1.48 | 1.44 | 0.00 | 54.3% | +1.66 |
| `Greek_Dioscorides_Herbal` (`n=9,851`) | 6.07 | 3.02 | 2.87 | 0.00 | 50.3% | -0.79 |
| `OldCzech_Herbar` (`n=9,271`) | 4.67 | 2.22 | 1.89 | 0.06 | 52.4% | +1.44 |
| `Occitan_Herbal_Cont` (`n=5,968`) | 6.49 | 3.32 | 2.99 | 0.08 | 48.9% | +0.23 |
| `Latin_Egerton747_Cont` (`n=9,827`) | 17.83 | 6.35 | 6.53 | 1.61 | 64.4% | +1.21 |
| `Latin_Alphita_Glossary` (`n=6,455`) | 0.98 | 0.44 | 0.18 | 0.03 | 55.8% | +4.01 |

*(Note: `Hebrew_Maimonides` also had `skip_pos0 = +0.04` in `semitic_agglut_out.json` when prose was synthetically sliced to `line_len=9`; Section 2 fixes that with real line breaks and mark normalization.)*

## 2. Normalized Real-Line Genre Showdown (`path_a_normalized_controls_out.json`, `0/12` joint match)
- **Self-corrections:** (1) `skip_pos0 ≈ 0` is **not** unique to Voynich B (`306/598` texts hit `|sk0| ≤ 2.0`, incl. verse herbals, hexameters, quatrains, Hebrew commentary). (2) Currier A cross-line unmasking is fragile under strict `<->` split + `,` merge (`ZL_A` `+2.69 → +0.97`, `IT_A` `+2.36 → +1.07`). (3) `Tamil_Tirukkural` flips `+10.05` (`≤3 vs ≥6`) → `-4.18` (`≤ median`).
- **Currier B strict** (`<->` split, `,` merged on `ZL`): `sk0 = -0.89 / -1.17`, `len 3v6 L1 = +11.86 / +15.61`, `len med L1 = +12.26 / +15.25`, `end2 y/n` `+4.69→+8.43→+4.20` (`ZL`) / `+4.41→+8.57→+3.20` (`IT`), `L1 Δe1 = +0.86 / +0.75`, `pref% = 42.7% / 44.1%`.

## 3. Currier A vs. B Sparsity Control (`a_vs_b_sparsity_v2_out.json`)
Zero-duplication matched-size resampling calling `tracks_123_local.eval_raw_word_skip_ppmi` directly (`l1_4 = ((1,0.35),(2,0.30),(3,0.20),(4,0.15))`):
- `A_full`: `G = 5.24 → F = 0.074` (`ZL`, `F_join = 0.078`); `G = 5.08 → F = 0.001` (`IT`, `F_join = 0.154`).
- `B` chopped to A's exact token count & page-line shape (`10` seeds): `ZL` `F_mean = 1.405 [0.361, 2.102]`; `IT` `F_mean = 1.788 [0.950, 2.563]` — **20/20 seeds beat A decisively** (dense half-pages: `0.638 / 0.475`, still far above `IT_A = 0.001`).

## 4. `598`-Text / `87`-Language Empty-Quadrant Census (`full_period_census_out.json`)
Scanned `677` files across `88` language dirs: **`598` valid** (`79` skipped, all `<2,000` words; Manchu sole excluded language at `525w`; `581/598` plottable on both `medL1` & `tent`; `403/598` real lines).
- **`0/598`** hit `4/4` or `3/4` Currier B coordinates (`19/598` hit `2/4`).
- `both_len_ge_8`: `3/598` (`arabic_ibn_jazla_taqwim_abdan` `+16.69/+12.43` tabular chart, `drop=5.0%`; `yoruba_bible_nt` `+15.42/+13.36` ASCII tone encoding; `arabic_ibn_sina_qanun` `+13.72/+12.28, tent=-6.43`). Closest real-line neighbor: `hebrew_rashi_torah` (`medL1=+6.35, extL1=+4.72, tent=+2.86, sk0=-0.87, dE1=+1.34, pref=84.6%`).

## 5. Two-Register Length Clustering, `qo-` Interleaving & Productive 3-State Cycle
Files: `deep_dissect_b_out.json`, `non_qo_alternation_out.json`, `test_2register_b_out.json`, `verify_b_3state_cycle_out.json`, `b_cycle_anatomy_out.json`, `arabic_qanun_and_synth_v3_out.json`.
- **Two-register length clustering:** `len_med` survives `within_line` shuffle (`+8.95 ZL / +12.89 IT`; `interior_only_within_line` `+7.39 / +9.87`) and all 4 sections, driven by sticky short `≤3` tokens (`ol, ar, or, dar, al`; `S→S = 1.595× ZL / 1.493× IT`) vs. long `≥6` cores (`L→L = 1.116× / 1.180×`).
- **Lag-2 `y/n` tent peak = `qo-` interleaving:** Masking `qo-` with `-1` creates a spurious `L1 = -7.91/-10.04` shuffle artifact; **compacting** `qo-` out collapses `ZL_B` `+4.76→+8.27→+4.23` to monotonic **`+3.85→+3.23→+0.94`** (`IT_B`: `+3.84→+3.24→+0.76`; `Sec B`: `-0.21→-0.30→-0.53`).
- **Productive 1-way Markov-1 cycle (`non-qo -n → non-qo -y → qo-* → non-qo -n`):**
  - All tokens (`400` perms): `ZL_B` `+11.38 / +21.01 / +10.21σ` (`1214:776 / 2218:1509 / 397:191`); `IT_B` `+10.97 / +20.63 / +9.91σ`.
  - **`EXCL_TOP20` (`300` perms):** `ZL_B` **`+3.32 / +11.82 / +6.44σ`**; `IT_B` **`+2.71 / +10.97 / +5.88σ`** — coherent in both.
  - **Unique word pairs:** `ZL_B` `1035:715 / 1716:1148 / 343:178` (`16,314` pairs); `IT_B` `990:693 / 1671:1125 / 348:177` (`16,899` pairs).
  - **Markov-1 exactness:** 3-gram obs/exp = `1.002× / 0.990× / 1.012×` (`ZL`), `1.015× / 0.958× / 1.008×` (`IT`).
  - **Sub-family specificity:** `edy/ey → qok/qot/qo_oth` (`1.64–2.32×`), whereas `y_oth → qok/qot` is **`0.78×`**; `qo-` overrides its own ending (`qo_n → qo_y = 29:117 [0.25×]`).
  - **Per-folio (`≥100` tok):** `ZL_B` `56/62 (90.3%)`, `56/62 (90.3%)`, `52/62 (83.9%)`, **`45/62 (72.6%)` all-3 forward** (`Sec B Q13`: `18/19, 19/19, 19/19`; `Sec H`: `8/32`). Currier A lacks the cycle (`+1.45 / +5.34 / -1.61σ`).
  - **Line slots (`ZL_B`):** `-n` doubles at `pos0` (`20.6%` vs `10.0% last`); `qo-` peaks in `interior` (`21.9%` vs `12.4% pos0`, `12.3% last`); short `≤3` doubles at `last` (`21.5%` ZL / `28.1%` IT).
- **Decisive falsification — Arabic *Ibn Sīnā Qānūn*:** Raw scores looked uncanny (`drop=73.0%`, `wl_z=+16.99σ`, raw `-l → -y → a-` cycle `+29.11 / +14.97 / +5.04σ`), **but `EXCL_TOP20` shatters it** (`1335:79 → 10:9 [+0.77σ]`, `927:271 → 73:95 [-0.84σ]`, `20:02 → -3.27σ`; type-level `20:29`, `493:210`, `146:211`). It was 100% the Arabic heading formula `فصل في الـ` ("Chapter on the…").
- **Generative target (`synth_v3`):** Pure 2-register + edit-1 morphological families + empirical Markov-1 `y↔qo` bounce + page-topic subsets hits `sk0=+1.34`, `tent=+1.43`, `G_raw=9.04`, `F_l8_16=0.15`, `cycle=+13.39/+14.74/+10.52σ` — **but lands on `F_raw=0.00` (`drop=100%`, matching Currier A)**, isolating the extra ingredient in Currier B as modest **within-page local repetition/cohesion** (local clauses or Timm–Schinner-style self-citation).

## 6. Physical Parchment Validation: 22 Manual Mirador Scans + `180/183`-Folio Yale IIIF CV
Files: `path_a_20folio_iiif_checksheet.md`, `full_ms408_ink_geometry.json`, `ms408_cv_statistical_summary.json`, `yale_folio_catalog.json`, `voynich_ink_geometry_cv.py`, `fig2_ms408_hypotheses_3panel.png`, `fig3_ms408_gap_width_forensics.png`.

- **Manual Mirador check (`22/22`, incl. unbiased median H1 `f49r`/`f88r`):** `<->` breaks split real drawings (`7/7` hard breaks); `,` gaps sit tighter than `.` (`9/9`); `I534` headroom visible on H3 (`6/6`) and quantitative vs. H1; `I576` `cXh` bridged arches visible (microscopic stroke order unresolved at web zoom); `d-/s-/y-` openers plain (`3/3`).
- **Automated `1200px` classical CV (`180/183` valid matched folios; `f69v`, `f71v`, `f88v` skipped):**
  1. **`<->` drawing breaks confirmed codex-wide:** Pigment-occupied big gaps vs. `ZL3b-n` `<->`: **`ρ = +0.349, p = 2.41 × 10⁻⁶`** (`n=174`); non-pigment blank-gap negative control: **`ρ = −0.195, p = 9.93 × 10⁻³`**.
  2. **`I534` physical headroom (`para-top − body`) nuance:** **All three scribes** elevate paragraph-opening headroom (**H1** med `+0.0361`, `65.7% > 0`, `n=99`; **H2** `+0.0445`, `67.5% > 0`, `n=40`; **H3** `+0.0452`, `75.0% > 0`, `n=28`). Mann–Whitney `H3 vs H1` **`p = 0.661`** (clean `≥15`-line subset: `p = 0.693`); physical headroom vs. digital `ZL3b-n Δ(p/f)`: **`ρ = −0.053, p = 0.491`**. Raw pixel height treats plain tall `k/t` identically to looped `p/f`, aligning with `I255`/`I642` (headroom triggers tall gallows across all scribes; separating `p/f` vs. `k/t` requires glyph-class recognition).
  3. **`,` uncertain-comma forensics — null at `1200px` whole-line projection (`n=170`):** `comma_rate` vs. median gap width `ρ = +0.058 (p=0.451)`, narrow share `[0.07–0.20]` `ρ = +0.013 (p=0.867)`, Sarle bimodality `ρ = −0.125 (p=0.104)`. Separating `,` pairs from cursive slant/kerning requires full-resolution (`2582×3787`) glyph-level segmentation.

![MS 408 Automated Ink-Geometry Validation](fig2_ms408_hypotheses_3panel.png)
![Uncertain-Comma Gap-Width Forensics](fig3_ms408_gap_width_forensics.png)

## Reproducing
Run any script from this directory (`python3 verify_b_3state_cycle.py`, `python3 full_period_census_88langs.py`, `python3 voynich_ink_geometry_cv.py --mode full --max-minutes 60 --delay 0.20`). Text scripts resolve `../../ZL3b-n.txt`, `../../IT2a-n.txt`, and `../../period/` automatically; `voynich_ink_geometry_cv.py` fetches public `1200px` JPEGs via `yale_folio_catalog.json` (Yale Beinecke Library MS 408 IIIF v2). Pure Python stdlib + NumPy / SciPy / Pillow / Matplotlib.
