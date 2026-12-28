# M106 (Task 31): Recount of the traces across the line break (`M84/M86/M87/M101`) under a null that holds the places (`dealt_places` + `places_noself`)

```toml
datum = "2026-12-26"
jmeno = "lab_m106_t31_place_null"
rodina = "astrolab_lab"
co = "Recount of the traces across the line break (M84/M86/M87/M101) under a null that holds the places; transfer of dealt_places from M105 to probes.py and the new dealt_places_noself, which forbids pairing a line with itself (i, i) in whole-line averages."
otazka = "Do the line-break traces and the slow wave of line means survive a null that holds the places and forbids a line to pair with itself?"
mira = "Observed trace against 400 dealt texts (ZL / IT) in clean prose of Currier B (paragraphs of 4 lines or more); calibration plants 12 x 100 deals at p <= 1 %."
nula = "dealt_places (from M105) and dealt_places_noself; also lines_no_last (the last line thrown out)."
kontrola = "PLANT_KT_BREAK 100 % RT: in the whole of B (1 304 breaks) dealt_places sees a 10 % transfer in 10/12 and 20 % in 12/12, in Hand 3 alone (403 breaks) 10 % in 5/12 and 20 % in 12/12; PLANT_WAVE(0.30), 400 deals: raw dealt_places is blind on line means (ex=+0.016, p=43/400), with places_noself and with lines_no_last the plant passes at 0/400 (z=+6.5)."
skript = "data/results/2026-12-26_lab_m106_t31_place_null/machine.py"
verdikt = "partly"
vysledek = "The k/t transfer last -> first across the line break has no support in the whole of B or in Hand 3 (38-118/400), nor has the M86 weakening after -m, p/f and rare w0 (18-142/400); the slow wave of line means r_mean (k/t and e/ee) in Currier B, mainly Hand 2, is not an artifact of the last line (0-2/400 in ZL and IT)."
fakta = []
skripty = ["data/results/2026-12-26_lab_m106_t31_place_null/machine.py"]
soubory = ["data/results/2026-12-26_lab_m106_t31_place_null/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-26_m106_t31_place_null), author neon_astrolab, 26 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

- **Anchor and tool:** clean prose of Currier B (`P*`, paragraphs of `>= 4` lines, `ZL` + `IT`). Transfer of `dealt_places` from `M105` to `probes.py` plus the addition of `dealt_places_noself` (forbids pairing the same line `(i, i)` in whole-line averages).
- **Calibration (100 % RT `PLANT_KT_BREAK`, 12x100 deals, `p <= 1 %`):** in the whole of B (`1 304` breaks) `dealt_places` sees a `10 %` transfer in `10/12`, **`20 %` in `12/12`**; in Hand 3 alone (`403` breaks) `10 %` in `5/12`, **`20 %` in `12/12`**.
- **Wave calibration (`PLANT_WAVE(0.30)`, 400 deals):** **raw `dealt_places` is blind on line means** (`ex=+0.016, p=43/400`), because an inner line pairs with itself `(m_i, m_i)`. With **`places_noself`** and also with the last line thrown out (`lines_no_last`) the plant passes at **`0/400` (`z=+6.5`)**.

| Trace (`400` deals, `ZL` / `IT`) | Observed | `lines_no_last` | `places` (raw) | `places_noself` | Verdict |
|---|---:|---:|---:|---:|---|
| Wave `r_mean` `k/t` - Currier B | `+0.283 / +0.286` | `3 / 0` | `367 / 366` *(self-pair!)* | **`0 / 0`** (`z +3.0/+3.2`) | **LIVES (Hand 2)** |
| Wave `r_mean` `e/ee` - Currier B | `+0.383 / +0.370` | **`0 / 0`** | `272 / 243` *(self-pair!)* | **`0 / 0`** (`z +3.9/+4.0`) | **LIVES (Hand 2)** |
| Wave `r_mean` `k/t` & `e/ee` - Hand 2 | `+0.307..+0.369` | `10..0 / 7..0` | `303..73` | **`1..0 / 2..0`** | **LIVES** |
| Wave `r_mean` `k/t` & `e/ee` - Hand 3 | `+0.222..+0.380` | `50..18 / 55..28` | `392..359` | `69..49 / 62..15` | **below threshold** |
| `last -> first` `k/t` - B (`DIFF_W`) | `60.3 / 60.1 %` | `33 / 54` | `50 / 92` | `56 / 69` | **no support** (`< 20 %`) |
| `last -> first` `k/t` - Hand 3 (`DIFF_W`, M101) | `61.4 / 60.5 %` | `26 / 44` | `38 / 74` | `72 / 118` | **no support** (`< 20 %`) |
| M86 weakening after `-m` (`PREV_M`, `d_ag / d_rm`) | `-4.0/-3.7 pp` | - | `94 / 106` | `40/81` (`d_rm 18/36`) | **below threshold** |
| M86 weakening after `p/f` (`PF_W0`) and rare `w0` | `-4.5/-0.1`, `-9.0/-9.1` | - | `100/103`, `47/7` | `142/81`, `94/32` | **below threshold** |

## Verdict
1. **The transfer `last -> first` of `k/t` across the line break has no support in the whole of B or in Hand 3** (the `M101` trace falls to `38-118/400`, although a `20 %` plant passes `12/12` even in Hand 3 alone). The same holds for the "reset" weakening of `M86` after `-m`, `p/f` and rare `w0` (`18-142/400`).
2. **The slow wave of the means `r_mean` (`k/t` and `e/ee`) between neighbouring lines in Currier B (mainly Hand 2) is NOT an artifact of the last line** - it survives both `lines_no_last` and `places_noself` (`0-2/400` in `ZL` and `IT`). It is not a one-step jump across the break but a local wave/trend inside a paragraph.
3. **A methodological trap in `probes.py`:** for whole-line summaries `(m_r, m_{r+1})` use only `dealt_places_noself`, not raw `dealt_places` (self-pairing kills even a strong planted signal).
