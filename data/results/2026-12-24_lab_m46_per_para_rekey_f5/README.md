# M46: Per-folio / per-paragraph re-keyed wheel and strict within-paragraph `F5_distinct (A != B)`

```toml
datum = "2026-12-24"
jmeno = "lab_m46_per_para_rekey_f5"
rodina = "astrolab_lab"
co = "Five reversible re-keyed machines (per-folio and per-paragraph wheels over medieval Latin, Italian and Hebrew corpora fitted to the geometry of 83 folios and 485 paragraphs of Currier B ZL), tested against Currier B ZL and IT."
otazka = "What if the wheel key changes with every folio or every paragraph, so that the global dF5_typ and ODD -> EVEN drop?"
mira = "Within-folio and within-paragraph F5_distinct (A != B) dTok / dTyp, RARE (>top15) pairs within a paragraph, and the dictionary overlap of neighbouring paragraphs XPara15."
nula = "100x matched shuffle (null SHUF_B_PARA_NULL)."
kontrola = "5 re-keyed machines round-trip 100 % on 485/485 paragraphs; authentic medieval corpora keep RARE (>top15) within a paragraph at +1.38 to +4.68 pp (0/100), control passed."
skript = "data/results/2026-12-24_lab_m46_per_para_rekey_f5/machine.py"
verdikt = "no"
vysledek = "Currier B [COL] RARE (>top15) within a paragraph 0.29% vs 0.17% (+0.12 pp, 6/100) ZL and 0.25% vs 0.15% (+0.09 pp, 8/100) IT, XPara15 31.1 % / 30.7 % against 0.2-1.3 % for the per-paragraph re-keyed machines."
fakta = []
skripty = ["data/results/2026-12-24_lab_m46_per_para_rekey_f5/machine.py"]
soubory = ["data/results/2026-12-24_lab_m46_per_para_rekey_f5/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-24_m46_per_para_rekey_f5, lab code M46), author neon_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Motivation:** The last unclosed escape route for natural language after `M38/M41/M42` — what if the wheel key changes with every folio or every paragraph (so that the global `dF5_typ` and `ODD -> EVEN` drop)?
- **Geometry & machines:** 3 authentic medieval corpora (`LAT_MED`: *Circa Instans* + *Trotula* + *De Balneis*; `ITA_MED`: Crescenzi + *Bagni di Pozzuoli*; `HEB_AST`: Maimonides) fitted 1-to-1 to the exact geometry of **83 folios and 485 paragraphs** of Currier B ZL. 5 reversible re-keyed machines were built (`100 %` RT on `485/485` paragraphs): `RK1_FOLIO_LAT`, `RK2_PARA_LAT`, `RK2_PARA_PROC` (proclitics in `P`), `RK3_PARA_SYL`, `RK4_PARA_4Q_LAT`.
- **Key invariant:** Any per-folio / per-paragraph bijection preserves the within-paragraph repetition of distinct pairs `F5_distinct (A != B)` and, separately, of content pairs outside the top-15 (`RARE > top15`, with no seam influence on the frequent skeletons).

## Results (100x matched shuffle, ZL and IT alike)
| Dataset | `Glob 5k dTyp` | `Folio dTok / dTyp` | `Para dTok / dTyp` | **`RARE (>top15)` in paragraph** | `XPara15` |
|---|---|---|---|---|---|
| **Currier B ZL `[COL]`** | `-0.21 pp` | `+3.94 / +1.62` (`0/100`) | `+1.93 / +0.88` (`0/100`) | **`0.29% vs 0.17% (+0.12 pp, 6/100)`** | **31.1 %** |
| **Currier B IT `[COL]`** | `-0.36 pp` | `+3.87 / +1.53` (`0/100`) | `+2.11 / +0.97` (`0/100`) | **`0.25% vs 0.15% (+0.09 pp, 8/100)`** | **30.7 %** |
| `SHUF_B_PARA_NULL` | `-0.27 pp` | `-0.02 / +0.03` (`45–53/100`) | `+0.06 / +0.04` (`30–38/100`) | — | 33.2 % |
| `LAT_PROC_CORES` / `RK2_PARA_PROC` | `+6.30` → `+1.58` | `+6.27` → `+2.82` | `+2.68 / +1.20` (`0/100`) | **`2.63% vs 0.11% (+2.51 pp, 0/100)`** | 7.7% → **0.2%** |
| `ITA_PROC_CORES` | `+4.95 pp` | `+6.64 / +3.08` | `+2.57 / +1.26` (`0/100`) | **`1.48% vs 0.10% (+1.38 pp, 0/100)`** | 8.5 % |
| `RAW_HEB_AST` | `+9.11 pp` | `+10.42 / +4.87` | `+5.21 / +2.49` (`0/100`) | **`4.88% vs 0.21% (+4.68 pp, 0/100)`** | 8.7 % |
| `RK3_PARA_SYL` (syllables) | `+6.38 pp` | `+8.85 / +4.26` | **`+8.46 / +4.07`** (`0/100`) | — | 1.3 % |

## Verdict — per-folio / per-paragraph re-keyed natural language FELL twice
1. **Dictionary overlap between neighbouring paragraphs (`XPara15`):** re-permutation per paragraph (`RK2/RK3/RK4`) knocks `XPara15` down to **`0.2–1.3 %`**, while Currier B holds **`31.1 %` (`COL`) / `11.5 %` (`SURF`)** — the paragraphs share the same dictionary.
2. **Absolute absence of content phrases within a paragraph (`RARE > top15`):** authentic medieval herbals, baths and astronomy hold, within the same paragraph, a massive **15x–24x chance** on repeated rare pairs (`+1.38 to +4.68 pp`, `0/100`: *aque calide, ligni aloes, acqua rosata, caldo secco*). Currier B `[COL]` has a **clean zero on rare pairs (`+0.09 to +0.12 pp`, `6–8/100`, max. occurrence 2)** — the entire within-paragraph `+1.93..2.11 pp` is made only by the 15 most frequent skeletons joined by the seam `E→P→M`.

## Forced condition going forward
Not even changing the key on every page or paragraph saves sequential natural language (within a paragraph the content collocations `A != B` are missing, even though the rare bodies `A` themselves return in the `lag 1..2` window in `M44`). The positive direction now lies directly in **a constructive synthesis of a real machine** that, without language text, explains all 4 remaining residuals from `M43` + 2 clocks of the hand from `discs_in_turn` + `E→M` from `M40` + the `2-word window` from `M44` — or in **a code with a key changed inside the word / non-linear composition on the `f57v` wheel itself**!
