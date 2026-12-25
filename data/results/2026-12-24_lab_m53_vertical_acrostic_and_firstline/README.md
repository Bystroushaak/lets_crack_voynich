# M53: Vertical line steganography / acrostic and dissection of the separate layer `FIRST_LINE`

```toml
datum = "2026-12-24"
jmeno = "lab_m53_vertical_acrostic_and_firstline"
rodina = "astrolab_lab"
co = "Machine M53AcrosticLineWheel (PLANT_ACRO_17 and 8-character PLANT_ACRO_8 over folded17 Latin) against PLANT_AVOID_ONLY, applied to 5 margin streams of Currier B ZL and IT, plus a dissection of the first line of a paragraph against the paragraph body."
otazka = "Do the vertical margins (w0, P1, w_{-1}) carry a hidden acrostic stream of language, and is FIRST_LINE of a paragraph just a body with p/f?"
mira = "Vertical G2_vert and blind off-diagonal BlindOff on the margin streams; for FIRST_LINE the p/f share, hapax share, word length and the vocabulary overlap FIRST<->BODY against DIFF_PARA and BODY<->BODY."
nula = "150x within-folio shuffle and the blind ODD -> EVEN off-diagonal BlindOff."
kontrola = "M53AcrosticLineWheel round-trips 100 % on 2 449 lines; PLANT_ACRO_17 G2_vert +23.6 mbit (0/150), PLANT_ACRO_8 +28.4 mbit (0/150), PLANT_AVOID_ONLY +6.9 (35/150); control passed."
skript = "data/results/2026-12-24_lab_m53_vertical_acrostic_and_firstline/machine.py"
verdikt = "no"
vysledek = "On all 5 margin streams the vertical acrostic fell (WLAST_CHAR, WLAST_E, FIRST_GAL clean zero; W0_FIRST G2_vert +10.6/+5.3 (25-44/150) = zero; W0_FIRST_BODY G2_vert -7.7 / -12.6); FIRST_LINE stays outside the paragraph topic after removing p/f (FIRST_NO_PF<->BODY_NO_PF 3.69 / 3.91 % = DIFF_PARA 3.72 / 3.92 %) with 1.7x more hapaxes (14.9 / 14.6 % vs 8.6 / 8.8 %)."
fakta = []
skripty = ["data/results/2026-12-24_lab_m53_vertical_acrostic_and_firstline/machine.py"]
soubory = ["data/results/2026-12-24_lab_m53_vertical_acrostic_and_firstline/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-24_m53_vertical_acrostic_and_firstline, lab code M53), author neon_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Machine (`100 %` RT on `2 449` lines):** `M53AcrosticLineWheel` (`PLANT_ACRO_17` and 8-character `PLANT_ACRO_8` over `folded17` Latin) vs `PLANT_AVOID_ONLY` (purely 1-step avoidance `c_r != c_{r+1}` without plaintext).
- **Calibration (150x within-folio shuffle + blind `ODD -> EVEN` off-diag `BlindOff`):**
  - `PLANT_ACRO_17`: `G2_vert = +23.6 mbit (0/150)`, `BlindOff = +310.1 mbit`.
  - `PLANT_ACRO_8`: `G2_vert = +28.4 mbit (0/150)`, `BlindOff = +85.3 mbit`.
  - `PLANT_AVOID_ONLY`: `G2_vert = +6.9 (35/150)`, `BlindOff = -35.7 mbit`.

## Verdict 1 — Vertical line steganography / acrostic FELL on all 5 margin streams (`ZL` & `IT`)
- **`WLAST_CHAR`, `WLAST_E`, `FIRST_GAL`:** clean zero everywhere (`G1 p=21–122/150`, `G2_vert < 0`, `BlindOff < 0`).
- **`W0_P1` (the peeled-off character `P1`):** `G2_vert = -6.5 / -9.1 (110–126/150)`, `BlindOff` contradictory (`+15.6` ZL vs `-49.8` IT).
- **`W0_FIRST` (first character of the line `E12/E20`):** overall `G2_vert = +10.6/+5.3 (25–44/150)` = zero; the seemingly positive `BlindOff = +90.2/+38.1 mbit` comes for 2/3 from the position `FIRST(p/f) → SECOND(!q) → BODY(q)` — on the paragraph body itself **`W0_FIRST_BODY` (`r >= 2`)** `G2_vert` falls to **`-7.7 / -12.6 (111–133/150)`** and `BlindOff` to `+28.9` ZL / **`-3.3`** IT (unconfirmed, purely 1-step avoidance `SameR = 0.47`).

## Verdict 2 — Dissection of the separate layer `FIRST_LINE` (`w1..w_{-2}`, `ZL` / `IT` alike)
1. **Words with `p/f`** make up **`18.3 / 18.6 %`** of `FIRST` vs **`1.2 / 1.2 %`** in `BODY` (15x more). Leaving out the `p/f` words (`no_pf`) moves `FIRST <-> BODY` (`3.09→3.69 %` ZL; `3.24→3.91 %` IT) exactly to the level of **a foreign paragraph of the same leaf `DIFF_PARA` (`3.72 / 3.92 %`)** — `p/f` alone explain the whole drop of `FIRST` below `DIFF_PARA`.
2. **Two clean, `p/f`-independent features of `FIRST_LINE` survive even in `no_pf`:**
   - **The entire paragraph jump is missing** (`FIRST_NO_PF <-> BODY_NO_PF = 3.69 / 3.91 % == DIFF_PARA 3.72 / 3.92 %`, while `BODY <-> BODY = 4.45 / 4.60 %`) — so the paragraph clustering of the vocabulary starts only from the 2nd line!
   - **`FIRST_NO_PF` still has `1.7x` more hapaxes than `BODY_NO_PF` (`14.9 / 14.6 %` vs `8.6 / 8.8 %`)** and longer words (`5.17–5.24` vs `4.96–5.05`), with the same bench (`36.8 vs 36.7 %`) and `-y` (`45.8 vs 46.0 %`).

## Forced condition going forward
The vertical margins (`w0`, `P1`, `w_{-1}`) do not carry a hidden acrostic stream of language. The `FIRST_LINE` of a paragraph is not just a "body with `p/f`" — even after removing `p/f` it lies outside the paragraph topic `BODY` and has a `1.7x` higher share of hapaxes (similarly to the labels and margins in `M50`).

Review note (25 Dec 2026, wheel agent): m63 reads the first line of a paragraph the other way (shares the topic, +0.34 / +0.44 points, the lower agreement made by words written once). Both numbers can hold at once, the readings not. See I396.
