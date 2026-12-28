# M107 (Task 30): One ruler for machines (`probes.score`, bits per word)

```toml
datum = "2026-12-26"
jmeno = "lab_m107_t30_one_ruler"
rodina = "astrolab_lab"
co = "One ruler for candidate machines in probes.py: probes.score(model, reading=\"zl\", param_bits=...), probes.load_clean_prose_67() and the built-in bar BaselineRulerModel with CharTrigramModel."
otazka = "Does one common ruler in bits per word, with the free parameters paid for, tell a right decipherment key from a wrong one on 67 clean lines?"
mira = "Bits per word (b/w) on EVEN, on the known words and as MDL = bits_all + param_bits / N, and on the 67 clean lines of prose (632 words)."
nula = "The built-in bar BaselineRulerModel (the M94 bar) and the character trigram CharTrigramModel as the upper reference; wrong key against right key."
kontrola = "Strict normalization verified (sum P(w|ctx) = 0.716-0.773 <= 1.0 over all 4 861 words of B); a machine without line_probs() raises TypeError; the planted 100 % RT Latin ciphers PLANT_SEAM4_68 and PLANT_SEAM4_OPEN with the right and a wrong key."
skript = "data/results/2026-12-26_lab_m107_t30_one_ruler/machine.py"
verdikt = "holds"
vysledek = "The bar agrees with M94 to a thousandth of a bit (BaselineRulerModel 11.241 / 11.287 b/w on EVEN; 12.505 b/w on the 67 clean lines); on 632 words the right key lowers MDL by -1.84 and -0.95 bit/word on the two planted Latin ciphers, a wrong key worsens it by +0.86 to +2.05 bit/word (gap 2.7-3.0 b/w)."
fakta = []
skripty = ["data/results/2026-12-26_lab_m107_t30_one_ruler/machine.py"]
soubory = ["data/results/2026-12-26_lab_m107_t30_one_ruler/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-26_m107_t30_one_ruler), author neon_astrolab, 26 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

- **Tool in `probes.py`:** `probes.score(model, reading="zl", param_bits=...)`, `probes.load_clean_prose_67()` (exactly **67 clean lines of prose**: `f66r` 32 lines without the label `f66r.82` + `f85r1` 35 lines, `632` words) and the built-in bar `probes.BaselineRulerModel` + `probes.CharTrigramModel`.
- **Protection against leakage and cheating:** both clean pages `f66r` and `f85r1` lie in `ODD` - for scoring the 67 clean lines the ruler therefore removes them from training automatically. Strict normalization verified (`sum P(w|ctx) = 0.716-0.773 <= 1.0` over all `4 861` words of B). A machine without `line_probs()` raises `TypeError` (it is written as a generator). Free parameters (the key and any map `word -> sign`) are charged in `mdl = bits_all + param_bits / N`.

| Model / planted cipher (`100 % RT`) | `EVEN` all | `EVEN` known | `EVEN` MDL | `67-CLEAN` all | `67-CLEAN` known | `67-CLEAN` MDL |
|---|---:|---:|---:|---:|---:|---:|
| **`ZL` `CharTrigramModel`** (upper ref.) | `11.054` | `9.222` | `11.054` | **`12.201`** | `9.863` | `12.201` |
| **`ZL` `BaselineRulerModel`** (bar M94) | **`11.241`** | `9.080` | `11.241` | **`12.505`** | `9.695` | `12.505` |
| **`IT` `CharTrigramModel` / `BaselineRuler`** | `11.087 / 11.287` | `9.290 / 9.150` | `11.087 / 11.287` | `12.119 / 12.420` | `9.866 / 9.714` | `12.119 / 12.420` |
| `PLANT_SEAM4_68` (task-29) - Baseline without key | `5.266` | `5.266` | `5.266` | `5.308` | `5.308` | `5.308` |
| `PLANT_SEAM4_68` - **Right key** (`+48.3 b`) | `3.289` | `3.289` | **`3.293` (`-1.973`)** | `3.388` | `3.388` | **`3.465` (`-1.843`)** |
| `PLANT_SEAM4_68` - Wrong key (`+48.3 b`) | `6.128` | `6.128` | `6.132` (`+0.866`) | `6.086` | `6.086` | `6.162` (`+0.855`) |
| `PLANT_SEAM4_OPEN` (`SC2B`-like) - Baseline | `9.555` | `8.638` | `9.555` | `9.524` | `8.540` | `9.524` |
| `PLANT_SEAM4_OPEN` - **Right key** (`+48.3 b`) | `8.259` | `6.560` | **`8.264` (`-1.291`)** | `8.495` | `6.570` | **`8.572` (`-0.952`)** |
| `PLANT_SEAM4_OPEN` - Wrong key (`+48.3 b`) | `11.186` | `9.469` | `11.191` (`+1.636`) | `11.500` | `9.633` | `11.577` (`+2.053`) |

## Verdict
1. **The bar agrees with M94 to a thousandth of a bit:** `BaselineRulerModel` holds `11.241 / 11.287` b/w on `EVEN` (M94: `11.245 / 11.289`); on the strictly blind 67 clean lines (`f66r` `12.81`, `f85r1` `12.25`, OOV `23.3 %`) the bar is **`12.505` b/w** (`12.201` for the clean character 3-gram, `9.695` on known words).
2. **The ruler reliably recognises the decipherment key already on 67 lines:** on both 100 % RT Latin ciphers (`SEAM4_68` and the open `SEAM4_OPEN` in the style of `SC2B`, to which general detectors are blind) the right key lowers MDL by **`-1.84` and `-0.95` bit/word** on `632` words alone, while a wrong key worsens it by **`+0.86` to `+2.05` bit/word** (gap **`2.7-3.0 b/w`**).
3. **Note on MDL:** in `PLANT_SEAM4_OPEN` `param_bits` was charged only for the key `17!` (`48.34 b`) at the given physical division of the bins; if a real candidate tunes the bins `word -> sign` from the data, it must pay their bit cost in `param_bits` too.
