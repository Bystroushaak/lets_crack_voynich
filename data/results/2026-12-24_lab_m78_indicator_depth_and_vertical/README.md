# M78 (F6b + vertical dissection E12): Rejewski's 'indicator depth' (variable line start from `w0`) and a 2×2 dissection of `dr = 1`

```toml
datum = "2026-12-24"
jmeno = "lab_m78_indicator_depth_and_vertical"
rodina = "astrolab_lab"
co = "A 3-4 ring cipher (M78IndicatorDepthWheel, 100% RT over 20,606 decoded digrams in 100% real B words) that keeps the authentic B line starts w0 as a visible line indicator of the fast-ring start (s0, s1, s2), in five variants (IND_CLASS_GLOB, IND_CLASS_FOLIO, IND_CLASS_PARA, IND_CLASS_AUTO, IND_WORD_GLOB), plus a 2x2 dissection of the vertical dr = 1 signal into word column index i==j and physical x-position |dx|<=3."
otazka = "Does a variable line-start key in w0 on 3-4 rings leave a Rejewski indicator-depth signal on Currier B, and is the vertical dr = 1 signal a word-column-index effect or a physical x-position (eye jump across the line) effect?"
mira = "Part 1: K3, STEP4 and indicator-depth probes I1_GlbBG, I3_W0BG, I5_CndW2, I6_MI_W1, I6_FlBG12, I4_PrvW on col = 2..4 beyond the w0->w1 seam with a 40x within-folio permutation. Part 2: ALL_COL, BOTH, COL_ONLY, X_ONLY excess with an 80x within-paragraph shuffle."
nula = "NULL_IND_GLOB and the live 0-PT baseline M66_0PT_CODEX (Part 1); the within-paragraph line shuffle (80x) and M66 (Part 2)."
kontrola = "Part 1: IND_CLASS_GLOB (K3 = 6.11x, S4 = 4/9), IND_CLASS_FOLIO (K3 = 4.58x, S4 = 1/6) and IND_WORD_GLOB (K3 = 3.21x, S4 = 1/3) detected, but IND_CLASS_PARA and IND_CLASS_AUTO escaped (K3 = 0.67x / 1.47x), which the author calls an unevaluable slot. Part 2: PLANT_COL_INDEX and PLANT_PHYS_X orthogonal, M66 null everywhere."
skript = "data/results/2026-12-24_lab_m78_indicator_depth_and_vertical/machine.py"
verdikt = "no"
vysledek = "Currier B ZL / IT: K3 = 1.38x / 1.41x, STEP4 = 0/15, 0/13, I1_GlbBG = -0.0021 / -0.0010, I5_CndW2 = +0.055 / -0.083, I6_FlBG12 = -0.026 / -0.001 (null); X_ONLY (i!=j, |dx|<=3) = -0.042 / -0.049 pp (p = 50-56/80), no physical eye jump across the line."
fakta = []
skripty = ["data/results/2026-12-24_lab_m78_indicator_depth_and_vertical/machine.py"]
soubory = ["data/results/2026-12-24_lab_m78_indicator_depth_and_vertical/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-24_m78_indicator_depth_and_vertical, lab code M78), author neon_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchor:** body lines (`r >= 1`, `len >= 6`) of all 83 folios of Currier B + 114 folios of Currier A (`ZL` + `IT`), following `M77` and `line_start_ring_from_text` (`#143`).
- **Machine (`M78IndicatorDepthWheel`, 100% RT over 20,606 decoded digrams in 100% real B words):** a 3–4 ring cipher that keeps the authentic B line starts `w0` (including the `I46` avoidance and the `y→d→q→bench` flow) as a **visible line indicator** of the start of the fast rings `(s0, s1, s2)`: `IND_CLASS_GLOB` (9+ `w0` start classes, global), `IND_CLASS_FOLIO` (4th slow ring shared across the folio), `IND_CLASS_PARA` (4th ring changed every paragraph), `IND_CLASS_AUTO` (`w0` + plaintext autokey), `IND_WORD_GLOB` (the whole word `w0`), against `NULL_IND_GLOB` and the live 0-PT baseline `M66`.
- **Result Part 1 — Rejewski's `indicator depth` (`col = 2..4` beyond the `w0→w1` seam, `40×` within-folio perm):**
  - **Refuted with calibration:** `IND_CLASS_GLOB` (`K3 = 6.11×, S4 = 4/9`, `I1_GlbBG = +0.0090 0/40`, `I3_W0BG = +0.022 0/40`), `IND_CLASS_FOLIO` (`K3 = 4.58×, S4 = 1/6`, `I6_MI_W1 = +42.2 mbit 0/40`) and `IND_WORD_GLOB` (`K3 = 3.21×, S4 = 1/3`).
  - **Currier B (`ZL` / `IT`):** `K3 = 1.38× / 1.41×`, **`STEP4 = 0/15, 0/13`**, `I1_GlbBG = -0.0021 / -0.0010 (26–35/40)`, `I5_CndW2 = +0.055 / -0.083 (18–23/40)`, `I6_FlBG12 = -0.026 / -0.001 (21–35/40)` = **zero**. *(The weak `I6_MI_W1 = +29.5/+16.0 mbit` is only the known 1-step seam `SH→q-` from the prefix `w0` to `w1`; on `col >= 2` it vanishes into the negative.)*
  - **Honest limit (unevaluable slot):** `IND_CLASS_PARA` (a different 4th ring for each of the 488 paragraphs + a different `w0` on each of the 4–5 lines of the paragraph) and `IND_CLASS_AUTO` escaped `M78` (`K3 = 0.67× / 1.47×`, `I1–I6` in noise), because no repeated 4-ring states arise inside a 4-line paragraph — but it would require a secret key for every paragraph outside the text.
- **Result Part 2 — 2×2 dissection of the vertical `dr = 1` signal (word index `i==j` vs physical x-position `|dx|<=3`, `80×` within-para shuffle):**
  - **Calibration 100% orthogonal:** `PLANT_COL_INDEX` (`ALL_COL +1.943`, `BOTH +2.244`, `COL_ONLY +1.795`, all `0/80`; `X_ONLY +0.073, 27/80`), `PLANT_PHYS_X` (`BOTH +1.643`, `X_ONLY +1.544`, all `0/80`; `COL_ONLY -0.026, 48/80`), `M66` null everywhere (`p=15–66/80`).
  - **Currier B (`ZL` / `IT`) & Currier A (`ZL` / `IT`):** **`X_ONLY (i!=j, |dx|<=3)` is a clean zero (`-0.042 / -0.049 pp`, `p=50–56/80`)** — there is no physical eye jump across the line on the parchment in B. The summary `ALL_COL (i==j)` falls after within-paragraph line shuffling to a weak, inconclusive remainder (`+0.068 p=18/80` ZL, `+0.143 p=7/80` IT; on ZL it is driven by `COL_ONLY +0.295 0/80`, on IT by `BOTH +0.204 2/80`, in Currier A negative `-0.140/-0.104 p=58–70/80`, `MutCore` zero/negative everywhere).
- **Forced condition going on:** A variable line start from `w0` (global and shared across the folio) on 3–4 rings falls; a physical eye transfer `dr=1` on the line interior does not exist. The vertical structure of lines lives exclusively at the left margin `col=0` (`I46` avoidance + the directional flow `y→d→q→bench` from `#143`).

Review note (25 Dec 2026, wheel agent): the indicator by paragraph and from the text itself escaped the detector, so the slot cannot be judged. For m77 this means: ruled out is a reset to the SAME state, not a setting that changes at the start of a line or paragraph.
