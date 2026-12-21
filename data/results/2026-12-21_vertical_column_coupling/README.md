# Adjacent-Line Same-Column (`dl = 1, dj = 0`) Vertical Coupling in `sh/ch` and `ee/e` on Different-Stem Interior Words in Currier B (I617)

```toml
datum = "2026-12-21"
jmeno = "vertical_column_coupling"
rodina = "neon"
co = "Text-level vertical line-to-line measurement following up I616's unexplained active-bit lag-4 excess in Currier B (does not call box.wheel): on strictly interior words (1 <= j <= len-2) with different normalized stems (diff_stem), test adjacent-line same-column correlation r_col0 = r(dl=1, dj=0) and column-sharpness delta_col = r_col0 - r(dl=1, dj=+-1) on sh/ch and ee/e across ZL_B, IT_B, TOKEN_AGREED_B, EXACT_AGREED_B, ZL_A, IT_A, odd/even halves, and Hand 2/3 against 500x within-page line-order shuffles, left-vs-right margin alignment, word-index vs. physical char-x alignment, negative-control axes (qo/non-qo, ii/i, whole words, stems, endings, gallows), and three 5x synthetic controls."
otazka = "In Currier B (contrasted with Currier A), do strictly interior, different-stem words at the same left-counted word index on adjacent lines (line l, word j) and (line l+1, word j) show a sharp vertical dj=0 coupling on sh/ch and ee/e above within-page line-order shuffles, adjacent columns dj=+-1, dl=2, right-margin alignment, and physical char-x alignment?"
mira = "Within-page mean-centered binary correlation r_col0 = r(dl=1, dj=0), r_adj = 0.5*(r(dj=-1)+r(dj=+1)), delta_col = r_col0 - r_adj, full dj=-3..+3 and dl=1..3 profiles, left vs. right margin alignment, and word-index vs. physical char-x split (BOTH, widx_ONLY, char_ONLY), evaluated against 500x within-page line-order shuffles."
nula = "500x within-page line-order shuffles (preserving every line's words, length, and exact column positions j), adjacent-column shift dj=+-1, dl=2..3 line lags, negative-control axes (qo/non-qo, ii/i, eq_word, eq_stem, eq_end4, eq_gal), Currier A, and three 5x synthetic controls on the real ZL_B folio/line/word-length skeleton (PLANT_PARAGRAPH_DRIFT, PLANT_VERT_WIDX, PLANT_VERT_CHARX)."
kontrola = "Pre-registered plan.md committed before code (4f5cb57d); executed with zero parameter deviations (seed 20261221, 500x line shuffles, 5x synthetic controls, char tol 3.0). Text-level measurement only; does not call box.wheel. ZL and IT are two transcriptions of the same manuscript sites (transcription independence, not independent replication). Discovery honesty: prompted by I616's lag-4 observation and seen in a read-only probe prior to pre-registration, so full ZL_B/IT_B are not blind out-of-sample tests (odd/even folio halves, hand splits, and TOKEN_AGREED_B are reported explicitly). Synthetic control gate: 3/3 pass 100% (PLANT_PARAGRAPH_DRIFT |delta_col|<=0.0046; PLANT_VERT_WIDX widx_ONLY>char_ONLY 5/5; PLANT_VERT_CHARX char_ONLY>widx_ONLY 5/5). Pre-registration conjunction outcome: NOT MET on whole Currier B delta_col (obs_gt_null_delta is 420/500 ZL_B and 410/500 IT_B for sh_ch, 432/500 ZL_B and 476/500 IT_B for ee_e, because within-page line shuffles retain a small positive column-gradient null_delta_mean=+0.004..+0.019), whereas r_col0 passes >=475/500 across ZL_B, IT_B, and TOKEN_AGREED_B for both axes (and both r_col0 and delta_col clear >=475/500 in IT_B ee_e, ZL_B Hand 2 sh_ch 495/479, and IT_B Hand 3 ee_e 500/493). Open limits: (1) small effect size (r=+0.04..+0.08); (2) EXACT_AGREED_B (100%-matching whole adjacent lines) keeps sh_ch (+0.1316, 493/500) but drops ee_e (-0.0055, n=711, vs TOKEN_AGREED_B +0.0378, 492/500, n=1574); (3) within-paragraph vs cross-paragraph line pairs are not separated because box.sources line objects carry no paragraph-break attribute; (4) statistical vertical coupling does not identify whether the cause is a line-start-resetting mechanism, scribal column echoing, or a page-layout artifact."
skript = "data/results/2026-12-21_vertical_column_coupling/vertical_column_coupling.py"
verdikt = "partial"
vysledek = "Pre-registered whole-B delta_col conjunction not met (obs_gt_null_delta: sh_ch 420/500 ZL_B, 410/500 IT_B; ee_e 432/500 ZL_B, 476/500 IT_B, because line shuffles carry null_delta_mean=+0.004..+0.019), while all three synthetic controls pass 5/5 and r_col0 (dl=1, dj=0 on strictly interior diff_stem words) passes >=475/500 within-page line-order shuffles across ZL_B, IT_B, and TOKEN_AGREED_B on both sh/ch (+0.0587 486/500 ZL_B, +0.0743 494/500 IT_B, +0.0826 488/500 TOKEN_AGREED_B, +0.1316 493/500 EXACT_AGREED_B; Hand 2 +0.098/+0.117 495/500, Hand 3 +0.032/+0.037; widx_ONLY +0.037..+0.075 vs char_ONLY -0.049..-0.005) and ee/e (+0.0416 500/500 ZL_B, +0.0490 500/500 IT_B, +0.0378 492/500 TOKEN_AGREED_B, holding in both odd/even halves 488-498/500 and Hand 2/3 480-500/500, left 2-4x stronger than right margin, though EXACT_AGREED_B drops to -0.0055). Both vanish at dl=2 and in Currier A (-0.015..-0.063); qo/non-qo matches PLANT_PARAGRAPH_DRIFT (r0=+0.044/+0.051, adj=+0.048/+0.049, delta=-0.004/+0.002), and whole-word/stem/ending/gallows vertical col0-adj differences stay <=+0.51 pp."
fakta = ["I617"]
skripty = ["data/results/2026-12-21_vertical_column_coupling/vertical_column_coupling.py"]
soubory = ["plan.md", "vertical_core_tests.tsv", "vertical_widx_vs_charx.tsv", "vertical_slices_and_controls.tsv", "vertical_examples.tsv"]
data_v_gitu = true
vyplneno = "21 Dec 2026"
```

Pre-registered in [plan.md](plan.md) (`4f5cb57d`) before writing [vertical_column_coupling.py](vertical_column_coupling.py) and executed with zero parameter deviations. **Text-level vertical line-to-line measurement only; does not call `box.wheel` or test `f57v` geometry.** Follows up the unexplained Currier B active-bit lag-4 observation in [I616](../2026-12-21_mod_bitstream_bacon_period/README.md) (note: seen in a read-only probe prior to pre-registration, so full `ZL_B`/`IT_B` are not blind out-of-sample tests).

**Pre-registration outcome:** **Pre-registered whole-B `delta_col` conjunction (`>= 475/500` on BOTH `r_col0` AND `delta_col` in both `ZL_B` and `IT_B`) is NOT MET** (`obs_gt_null_delta`: `420/500` `ZL_B` and `410/500` `IT_B` for `sh_ch`; `432/500` `ZL_B` and `476/500` `IT_B` for `ee_e`, because even shuffled lines retain a positive column-gradient `null_delta_mean = +0.004..+0.019`). Meanwhile, `r_col0` (`dl = 1, dj = 0` on strictly interior different-stem words) passes `>= 475/500` across `ZL_B`, `IT_B`, and `TOKEN_AGREED_B` for both `sh/ch` and `ee/e`, vanishes at `dl = 2` and in Currier A, contrasts sharply with `qo/non-qo` (which matches `PLANT_PARAGRAPH_DRIFT` with `delta ≈ 0`), and all three synthetic controls pass `5/5`.

## 1. Core Vertical Line-to-Line Tests (`vertical_core_tests.tsv`)

Strictly interior columns (`1 <= j <= len - 2`), different normalized stems (`stem(l, j) != stem(l+1, j)`), within-page mean-centered correlations against `500×` within-page line-order shuffles (`ZL` and `IT` are two transcriptions of the same sites):

| Dataset | Axis | `n` | `r_col0` (`> 500 shuf`, null) | `r_adj` (`dj=±1`) | `delta_col` (`> 500 shuf`, null) | `r_dl2` (`> 500 shuf`) | `r_right` (right margin) |
| --- | --- | ---: | --- | ---: | --- | --- | ---: |
| `ZL_B` | `sh_ch` | `1,121` | **`+0.0587`** (`486/500`, `-0.003`) | `+0.0090` | `+0.0498` (`420/500`, `+0.013`) | `-0.0208` (`146/500`) | `+0.0406` |
| `IT_B` | `sh_ch` | `1,081` | **`+0.0743`** (`494/500`, `+0.003`) | `+0.0218` | `+0.0526` (`410/500`, `+0.019`) | `-0.0217` (`104/500`) | `+0.0633` |
| `TOKEN_AGREED_B` | `sh_ch` | `483` | **`+0.0826`** (`488/500`, `-0.005`) | `+0.0162` | `+0.0664` (`366/500`, `+0.029`) | `-0.0225` (`171/500`) | `+0.0614` |
| `EXACT_AGREED_B` | `sh_ch` | `213` | **`+0.1316`** (`493/500`, `-0.027`) | `+0.0427` | `+0.0890` (`395/500`, `+0.014`) | `-0.1374` (`35/500`) | `+0.1195` |
| `ZL_B` | `ee_e` | `3,609` | **`+0.0416`** (`500/500`, `-0.009`) | `+0.0095` | `+0.0321` (`432/500`, `+0.011`) | `+0.0068` (`423/500`) | `+0.0105` |
| `IT_B` | `ee_e` | `3,610` | **`+0.0490`** (`500/500`, `-0.012`) | `+0.0111` | **`+0.0378`** (`476/500`, `+0.004`) | `-0.0097` (`254/500`) | `+0.0181` |
| `TOKEN_AGREED_B` | `ee_e` | `1,574` | **`+0.0378`** (`492/500`, `-0.018`) | `+0.0177` | `+0.0201` (`351/500`, `+0.004`) | `-0.0023` (`361/500`) | `+0.0184` |
| `EXACT_AGREED_B` | `ee_e` | `711` | `-0.0055` (`271/500`, `-0.010`) | `-0.0144` | `+0.0090` (`200/500`, `+0.023`) | `+0.0057` (`321/500`) | `+0.0235` |
| `ZL_B` / `IT_B` | `qo_nonqo` | `1,970 / 1,957` | `+0.0441 / +0.0507` (`486 / 494`) | `+0.0478 / +0.0486` | **`-0.0037 / +0.0022`** (`240 / 274`) | `+0.0149 / +0.0385` | `+0.0461 / +0.0483` |
| `ZL_B` / `IT_B` | `ii_i` | `603 / 608` | `-0.0029 / +0.0015` (`275 / 268`) | `+0.0136 / +0.0243` | `-0.0165 / -0.0228` (`161 / 126`) | `+0.0529 / +0.0841` | `+0.0867 / +0.0871` |
| `ZL_A` / `IT_A` | `sh_ch` | `721 / 732` | `-0.0173 / -0.0149` (`320 / 377`) | `+0.0034 / -0.0142` | `-0.0207 / -0.0006` (`134 / 169`) | `-0.0929 / -0.0937` | `-0.0358 / -0.0551` |
| `ZL_A` / `IT_A` | `ee_e` | `672 / 664` | `-0.0631 / -0.0364` (`121 / 256`) | `-0.0347 / -0.0357` | `-0.0284 / -0.0007` (`125 / 265`) | `-0.0590 / -0.0470` | `-0.0433 / -0.0521` |

- **Negative-control axes (`vertical_slices_and_controls.tsv`):** Whole-word (`1.19%` vs `1.05%`, `+0.14 pp` ZL; `+0.08 pp` IT), normalized-stem (`2.81%` vs `2.72%`, `+0.09 / +0.15 pp`), different-stem ending (`+0.33 / +0.51 pp`), and different-stem gallows (`+0.39 / +0.40 pp`) match rates show no vertical `col0` peak. `qo/non-qo` matches `PLANT_PARAGRAPH_DRIFT` (`r0 = +0.044/+0.051`, `adj = +0.048/+0.049`, `delta = -0.004/+0.002`, with `dl = 2` still positive `+0.015/+0.039`).

## 2. Word-Index vs. Physical Character-X Alignment (`vertical_widx_vs_charx.tsv`) and Synthetic Controls (`vertical_slices_and_controls.tsv`)

Disentangling left-counted word index `j == j` from physical character-x overlap (`|mid_x(a) - mid_x(b)| <= 3.0` chars):

| Dataset / Control | Axis | `widx_all` | `char_all` | `BOTH` (`n`) | `widx_ONLY` (`j==j, \|Δx\|>3`) | `char_ONLY` (`\|Δx\|<=3, j!=jj`) |
| --- | --- | ---: | ---: | --- | --- | --- |
| `ZL_B` | `sh_ch` | `+0.0587` | `+0.0431` | `+0.0736` (`578`) | **`+0.0424`** (`543`) | `-0.0046` (`470`) |
| `IT_B` | `sh_ch` | `+0.0743` | `+0.0441` | `+0.1043` (`587`) | **`+0.0367`** (`494`) | `-0.0485` (`468`) |
| `TOKEN_AGREED_B` | `sh_ch` | `+0.0826` | `+0.0579` | `+0.0887` (`269`) | **`+0.0746`** (`214`) | `-0.0064` (`185`) |
| `ZL_B` | `ee_e` | `+0.0416` | `+0.0402` | `+0.0542` (`1,894`) | `+0.0275` (`1,715`) | `+0.0275` (`1,711`) |
| `IT_B` | `ee_e` | `+0.0490` | `+0.0358` | `+0.0529` (`1,977`) | **`+0.0442`** (`1,633`) | `+0.0202` (`1,650`) |
| `TOKEN_AGREED_B` | `ee_e` | `+0.0378` | `+0.0264` | `+0.0259` (`899`) | **`+0.0541`** (`675`) | `+0.0294` (`649`) |
| `PLANT_PARAGRAPH_DRIFT` (`5×`) | `sh_ch` / `ee_e` | `+0.049 / +0.055` | — | — | `+0.054 / +0.072` | `+0.036 / +0.048` (`delta -0.005/+0.003`) |
| `PLANT_VERT_WIDX` (`5×`) | `sh_ch` / `ee_e` | `+0.230 / +0.223` | — | — | **`+0.229 / +0.227`** (`5/5` `w>c`) | `-0.025 / -0.001` |
| `PLANT_VERT_CHARX` (`5×`) | `sh_ch` / `ee_e` | `+0.111 / +0.113` | — | — | `-0.015 / +0.001` | **`+0.193 / +0.226`** (`5/5` `c>w`) |

## 3. Folio Halves, Hands, and Concrete Agreed Examples (`vertical_slices_and_controls.tsv`, `vertical_examples.tsv`)

- **Hand 2 vs. Hand 3 contrast (mirroring `I615`!):**
  - `sh_ch` vertical coupling concentrates in **Hand 2** (`ZL_B`: `r0 = +0.0982`, `495/500`, `delta = +0.1073`, **`479/500`**; `IT_B`: `r0 = +0.1173`, `495/500`, `delta = +0.1033`, `466/500`), while Hand 3 is weak (`+0.0317 / +0.0365`, `366 / 357` of `500`) — the **opposite** hand split from `I615`'s horizontal `sh → sh` (which was absent in Hand 2 and concentrated in Hand 3!).
  - `ee_e` vertical coupling holds across **both** Hand 2 (`+0.0598` `499/500` ZL, `+0.0403` `480/500` IT) and Hand 3 (`+0.0376` `489/500` ZL, `+0.0633` **`500/500`** & `delta = +0.0612` **`493/500`** IT), and across **both `odd` and `even` folio halves** (`ZL_B`: `odd +0.0391` `489/500`, `even +0.0441` `488/500`; `IT_B`: `odd +0.0697` `498/500`, `even +0.0310` `493/500`).
  - For `sh_ch`, `odd` and `even` halves have the same positive direction (`ZL_B`: `odd +0.0800` `478/500`, `even +0.0397` `434/500`; `IT_B`: `odd +0.0943` `494/500`, `even +0.0545` `447/500`).
- **Concrete agreed `ZL == IT` examples (`vertical_examples.tsv`):**
  - `sh_ch`: `f50v.1–3` (`col j = 3`, Hand 2): `shotchdy` / `shedy` / `shckhy` across three consecutive lines; `f39r.8–10` (`col j = 1`, Hand 2): `shedy` / `shol` / `shedy`; `f66r.22–23` (`col j = 3`, Hand 5): `sheody` / `sheocthy`.
  - `ee_e`: `f26v.4–5` (`col j = 2`, Hand 2): `deey` / `qoteedy`; `f41r.5–7` (`col j = 2`, Hand 5): `yteedy` / `qokeey` / `yteedy`; `f66r.23–24` (`col j = 1`, Hand 5): `oteedy` / `qoteeod`.
- **Open limits:** (1) Whole-B `delta_col` does not clear `475/500` on `ZL_B` (`420–432/500`) due to positive null column-gradient mean; (2) `EXACT_AGREED_B` drops `ee_e` to `-0.0055` (`n = 711`) while `TOKEN_AGREED_B` (`n = 1,574`) holds at `+0.0378` (`492/500`); (3) paragraph breaks are not separated because `box.sources` lines carry no paragraph-break marker; (4) this text-level correlation does not identify whether the mechanism is a line-start-resetting state, scribal echoing, or a layout effect.
