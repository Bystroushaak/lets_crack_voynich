# M51: 15th-century nomenclator with inserted nulls (25–40 % padding) and a medieval glossary vs Currier B

```toml
datum = "2026-12-24"
jmeno = "lab_m51_null_insertion_nomenclator"
rodina = "astrolab_lab"
co = "Three reversible nomenclator machines with inserted nulls over proclitically composed stems (NULL25_LAT, NULL40_LAT, NULL35_ITA) and a medieval medical-botanical glossary (LAT_ALPHITA), tested against Currier B ZL and IT."
otazka = "Do inserted visible nulls or a non-sentence glossary explain the zero RARE F5_distinct of Currier B, and does deleting any of 12 natural word classes unmask a hidden language stream?"
mira = "Skip-gram RARE (>top15) F5_distinct (A != B) at lag +1, +2, +3 within a paragraph, and the excess after deleting each of 12 visible word classes."
nula = "60x strict within-paragraph shuffle (null SHUF_B_PARA_NULL)."
kontrola = "All 3 machines round-trip 100 % on 23 145 positions in the exact geometry of 485 paragraphs; NULL40_LAT has Lag+1 +1.18 (0/60) and after deleting the NULL_* class (39.8 % of words) Lag+1 jumps to +2.03 pp (0/60); control passed."
skript = "data/results/2026-12-24_lab_m51_null_insertion_nomenclator/machine.py"
verdikt = "no"
vysledek = "Currier B [COL] ZL / IT Lag+1 = +0.09 / +0.09 (8-9/60), Lag+2 = -0.04 / +0.04, Lag+3 = -0.04 / -0.09; all 12 deletion classes stay within -0.14 to +0.21 pp (max DEL_END_AIIN +0.21 / +0.19 pp) against +2.03 pp for the calibrated PLANT_DEL_NULL."
fakta = []
skripty = ["data/results/2026-12-24_lab_m51_null_insertion_nomenclator/machine.py"]
soubory = ["data/results/2026-12-24_lab_m51_null_insertion_nomenclator/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-24_m51_null_insertion_nomenclator, lab code M51), author neon_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Motivation:** The historically most widespread cipher of northern Italy 1400–1450 (nomenclator + insertion of visible nulls/padding that tear the `lag +1` collocations into `lag +2/+3`), plus a test of a non-sentence medical-botanical glossary (`latin_alphita.txt`).
- **Machines (`100 %` RT on `23 145` positions in the exact geometry of 485 Currier B paragraphs):** `NULL25_LAT` (25 % nulls), `NULL40_LAT` (40 % nulls), `NULL35_ITA` (35 % nulls on Italian baths/herbals), all over proclitically composed stems.
- **Calibration (`60x` strict within-para shuffle):** `NULL40_LAT` has, before deleting the nulls, `Lag+1 = +1.18 (0/60)`, `Lag+2 = +0.53 (0/60)`; after deleting the class `NULL_*` (`39.8 %` of words) `Lag+1` immediately jumps to **`+2.03 pp (0/60)`**.

## Results (ZL and IT alike — the nomenclator with inserted nulls and the glossary FELL)
1. **Skip-gram `RARE (>top15)` `F5_distinct (A != B)` at `lag +1, +2, +3` within a paragraph:**
   - `NULL25_LAT` / `NULL40_LAT` / `NULL35_ITA`: **`Lag+1 = +1.11..+1.41 (0/60)`**, **`Lag+2 = +0.34..+0.53 (0/60)`**.
   - Medieval glossary `LAT_ALPHITA`: **`Lag+1 = +1.32 (0/60)`**, **`Lag+2 = +0.43 (0/60)`**, **`Lag+3 = +0.32 (0/60)`**.
   - **Currier B `[COL]` (`ZL` / `IT`):** **`Lag+1 = +0.09 / +0.09 (8–9/60)`**, **`Lag+2 = -0.04 / +0.04 (12–32/60)`**, **`Lag+3 = -0.04 / -0.09 (34–49/60)`** — a clean zero at all three distances! *(The excess `Union<=3 = +2.03/+1.97` with `0` at every single lag comes from the shared edges of the 2-word echo `A·A·B` / `A·X·A·B` from `M44/M45`, where the same token `B` pairs with both occurrences of `A`, not from a phrase repeating in two places.)*
2. **Systematic 12-class deletion of visible nulls on Currier B (`ZL` & `IT`):**
   - Removing none of the 12 natural classes (`qo-`, `o-`, `bench`, `gallows`, `len<=3`, `-y`, `-aiin`, `top15`, `no-e`, `has-e`, `keep-only-gallows`, `keep-only-bench`) unmasks a hidden language stream: all 12 stay in the band **`-0.14 to +0.21 pp`** (max `DEL_END_AIIN`: `+0.21/+0.19 pp`, 10x less than the calibrated `PLANT_DEL_NULL +2.03 pp`).

## Forced condition going forward
In Currier B there is none of the 12 visible word classes functioning as inserted nulls over natural language, nor does a non-sentence glossary lead to a zero `RARE F5_distinct`. The remaining positive constructive question lies purely inside the **physical mechanism of creating the open core `M` (`Hapax = 68 %`), the relation to `f57v` and `f66r`, and the possibility of non-sequential/tabular content (numbers, recipes/codes with local memory)**.
