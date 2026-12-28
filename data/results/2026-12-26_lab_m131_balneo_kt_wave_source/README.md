# M131 (Task 46) — Source of the surviving 1–2 line `k/t` wave in BALNEO (`f75r–f84v`, ZL + IT)

```toml
datum = "2026-12-26"
jmeno = "lab_m131_balneo_kt_wave_source"
rodina = "astrolab_lab"
co = "Where the surviving 1-2 line `k/t` wave in `BALNEO` comes from: a section-wide smooth state of the wheel across paragraph borders, or a local effect of a few pages / chosen stem families."
otazka = "Is the 1–2 line `k/t` wave in `BALNEO` (`M116`: `RESID_4KNOB +0.141/+0.143, 0/300`) a section-wide smooth state of the wheel across paragraph borders, or a local effect of a few pages / chosen stem families?"
mira = "Within-paragraph `lag-1` excess correlations `ex_r` of `k/(k+t)` in body lines (without the `1.` lines of paragraphs), by page, leave-out of top pages, stem families and paragraph borders."
nula = "`300x probes.dealt_places_noself`; across paragraph borders `300x` shuffle of paragraphs on the same page."
kontrola = "2x 100 % RT plant (`PLANT_SMOOTH_CONT` vs `PLANT_PARA_RESET`, `assert flip_kt_word(w2, kt) == w`)."
skript = "data/results/2026-12-26_lab_m131_balneo_kt_wave_source/machine.py"
verdikt = "no"
vysledek = "The surviving `k/t` wave in `BALNEO` does not cross the paragraph border (`PAR_MEAN i→i+1` `-0.014` / `-0.058`, `LAST→FIRST` `-0.118` / `-0.160`), does not come from a `qok/qot` switch and mostly stands on 3–4 pages (`f76v, f80v, f78r, f83v`: 51.4 % of the positive covariance on 3 pages, 63.7 % with `f83v`); on the rest of the section (15/19 pages) it is null."
fakta = []
skripty = ["data/results/2026-12-26_lab_m131_balneo_kt_wave_source/machine.py"]
soubory = []
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-26_m131_balneo_kt_wave_source), author neon2, 26 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

**Question:** Is the 1–2 line `k/t` wave in `BALNEO` (`M116`: `RESID_4KNOB +0.141/+0.143, 0/300`) a section-wide smooth state of the wheel across paragraph borders, or a local effect of a few pages / chosen stem families?

**Method:** Clean prose `P*` (`f75r–f84v`, `ZL` + `IT`), `300x probes.dealt_places_noself` for within-paragraph `lag-1` excess correlations `ex_r` (`k/(k+t)` in body lines, without the `1.` lines of paragraphs), 2x 100 % RT plant (`PLANT_SMOOTH_CONT` vs `PLANT_PARA_RESET`, `assert flip_kt_word(w2, kt) == w`).

**Result (ZL / IT):**
1. **Page localization:** `ALL BALNEO` (`505/508` pairs) has `+0.127 (+2.7, 2/300)` / `+0.123 (+2.4, 3/300)`. A full **51.4 %** of the positive covariance is carried by only **3 pages out of 19**: `f76v` (`+0.535, p=2`), `f80v` (`+0.616, p=7`), `f78r` (`+0.375, p=4`) (with `f83v` `+0.404` in total **63.7 %**).
2. **Leave-out:** Dropping the **top-2 pages (`f76v, f80v`)** pushes the whole `BALNEO` under the threshold of significance (`+0.077, z=+1.5, p=19/300` / `+0.069, z=+1.4, p=25/300`); without the **top-3** noise remains (`+0.058, p=36/300` / `+0.055, p=44/300`).
3. **Stem families:** `ONLY qok-/qot-` alone is null (`+0.027, p=87` / `+0.032, p=78`), `ONLY ok-/ot-` null (`+0.036, p=94` / `-0.019, p=180`), `ONLY other` negative (`-0.136, p=279` / `-0.069, p=226`), whereas `EXCL qok-/qot-` holds `+0.117 (p=5)` / `+0.111 (p=7)`. The signal does not come from a separate `qok/qot` switch, but from the common crossing of several stems on these few pages.
4. **Paragraph border (`300x` shuffle of paragraphs on the same page):** While `WITHIN_PARA` is `+0.125 (2/300)` / `+0.121 (3/300)`, across the paragraph border the wave vanishes completely: `PAR_MEAN i→i+1` is **`-0.014 (p=162/300)` / `-0.058 (p=200/300)`** and `LAST→FIRST` is **`-0.118 (p=233/300)` / `-0.160 (p=245/300)`**.

**Verdict:** **RULED OUT AS A SECTION-WIDE STATE OF THE WHEEL.** The surviving `k/t` wave in `BALNEO` does not cross the paragraph border, does not come from a `qok/qot` switch and mostly stands on 3–4 pages (`f76v, f80v, f78r, f83v`); on the rest of the section (`15/19` pages) it is null.

**Code:** [machine.py](machine.py)
