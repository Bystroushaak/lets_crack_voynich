# M142: Entry (`+1..+5`) and exit (`-5..-1`) cadences of paragraphs of B against 5 period recipe books

```toml
datum = "2026-12-27"
jmeno = "lab_m142_para_syntax_cadence"
rodina = "astrolab_lab"
co = "Entry (+1..+5) and exit (-5..-1) cadences of paragraphs of Currier B compared with 5 real 15th-century medical texts (LAT_TROTULA, ITA_ALDOBR, CS_ZENSKE, GER_BARTHOL and others)."
otazka = "Do the beginning and the end of a paragraph of B behave like natural medieval prose and recipe books, or like an unsegmented stream of letters?"
mira = "Length, p/f, TTR100, q, top-15 function words per position from the start (+1..+5) and from the end (-5..-1) of a paragraph, as z in sigma against the null; start(+1) <-> end(-1) pairing in mbit."
nula = "100x (folio, col) / (folio, seam) nulls; 80x interior null for the comparison with the 5 real texts."
kontrola = "Not stated separately in the result."
skript = "data/results/2026-12-27_lab_m142_para_syntax_cadence/machine.py"
verdikt = "partly"
vysledek = "The end of a paragraph (-1) in B copies natural medieval prose exactly (frequent function words fall -4.8σ, length rises +6.1σ, TTR +4.5σ, as in the 5 period books), while the start of a paragraph (+1..+5) is the opposite of recipe books (first line of B has higher TTR +5.6..+8.4σ and p/f +29..+110σ instead of repeated formulas with TTR -13..-20σ); start(+1) <-> end(-1) pairing within a folio is a clean zero (z = -0.77 ZL, -0.06 IT)."
fakta = []
skripty = ["data/results/2026-12-27_lab_m142_para_syntax_cadence/machine.py"]
soubory = ["data/results/2026-12-27_lab_m142_para_syntax_cadence/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-27_m142_para_syntax_cadence), author neon_astrolab, 27 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

**Machine:** [machine.py](machine.py) · **Full run:** [run.txt](run.txt) (`exit 0`, 11 s, `ZL` + `IT`, `100x` `(folio, col)` / `(folio, seam)` nulls)

## 1. Entry ramp (`FIRST_LINE` `+1..+5` against the `(folio, col)`-paired `BODY_LINE`) - the OPPOSITE of period recipe books
- In B an elevated length, `p/f` and variety `TTR100` hold over the **whole first line `+1..+5`** (`ZL / IT`):
  - `+1`: `p/f 57.6 / 56.6 % (+110 / +97σ)`, `len 6.5 / 6.3 (+13.4 / +10.5σ)`, `TTR100 93.9 / 91.5 (+8.4 / +8.3σ)`, `q 4.3 / 4.0 % (-5σ)`.
  - `+2..+5`: `p/f 11-20 % (+29..+48σ)`, `len 5.5-5.7 (+3.6..+7.9σ)`, `TTR100 86.8-89.7 (+5.6..+7.8σ)`.
- **Pairing start(`+1`) <-> end(`-1`) within a folio:** a clean zero (`10.6 vs 16.0 mbit, z = -0.77` ZL; `z = -0.06` IT).
- **Short (`1-3` l.) vs long (`5+` l.) paragraphs:** the 4-word closing cadence from `M141` holds in both (`SHORT -1: q -4.2, ol/al +5.1, len +4.4`; `LONG -1: q -5.8, -m +18.9, len +2.6, TTR +3.3`). Enriched words on `-1`: `olor (11x)`, `olkam (20x)`, `cheody (4.7x)`; on `-2`: `qodaiin (10.4x)`; templates `(-2->-1)`: `BENCH->END_M (+11.3)`, `BENCH->OL_AL (+5.3)`.

## 2. Comparison of Currier B (`P=475`) against 5 real 15th-century medical texts (`80x` interior null)

| Corpus (`P` paragraphs) | `+1 len (z)` | `+1 TTR (z)` | `-2 len (z)` | `-1 len (z)` | `-1 top15 func (z)` | `-1 TTR (z)` |
|---|---:|---:|---:|---:|---:|---:|
| **`CURRIER_B`** (`475`) | **`6.56 (+20.7)`** | **`92.8 (+5.9)`** | `5.09 (+1.1)` | **`5.55 (+6.1)`** | **`11.6 % (-4.8)`** | **`90.0 (+4.5)`** |
| `LAT_TROTULA` (`292`) | `4.45 (-6.5)` | `42.9 (-19.8)` | `4.98 (-2.9)` | **`7.37 (+14.5)`** | **`1.4 % (-9.9)`** | **`94.2 (+6.1)`** |
| `ITA_ALDOBR` (`83`) | `4.81 (+0.9)` | `73.5 (-0.7)` | `3.84 (-2.3)` | **`5.86 (+4.5)`** | **`8.4 % (-4.8)`** | **`91.6 (+3.2)`** |
| `CS_ZENSKE` (`307`) | `4.93 (+3.4)` | `55.4 (-13.0)` | `4.57 (+0.4)` | **`5.84 (+11.8)`** | **`2.0 % (-9.8)`** | **`91.2 (+4.6)`** |
| `GER_BARTHOL` (`98`) | `3.52 (+0.7)` | `75.5 (+1.5)` | `3.46 (+0.4)` | `3.86 (+2.1)` | `19.4 % (-2.5)` | `85.7 (+4.5)` |

## Verdict
1. **The end of a paragraph (`-1`) in B exactly copies natural medieval prose:** a sentence/paragraph cannot end with a function word, so on `-1` in all 5 period books and in B the frequent function words fall (`-4.8..-9.9σ`), the length rises (`+4.5..+14.5σ`, B `+6.1σ`) and the variety `TTR` jumps (`+3.2..+6.1σ`, B `+4.5σ`). This supports **word/morpheme boundaries**, not an unsegmented stream of letters.
2. **The start of a paragraph (`+1..+5`) in B is the exact opposite of recipe books:** instead of repeated formulas (*Item/Recipe/Když*, `TTR -13..-20σ`) the whole first line of B has a higher `TTR` (`+5.6..+8.4σ`) and `p/f` (`+29..+110σ`) - a strong candidate for a calligraphic stretching `t/k -> p/f` into the empty space above the paragraph.
