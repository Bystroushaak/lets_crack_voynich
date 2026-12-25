# M56: Seam-driven large disjoint homophonic cipher (15th-c. Italian / Naibbe) over 100 % of the real Currier B vocabulary

```toml
datum = "2026-12-24"
jmeno = "lab_m56_large_homophonic_naibbe"
rodina = "astrolab_lab"
co = "Four reversible machines (HOM1_CHAR17, HOM2_NAIBBE12, HOM3_SYL60 and the 0-plaintext control HOM4_IID_NULL): a large disjoint homophonic table where each Latin letter, digram or syllable has 4 to 600 unconnected real Currier B words, and the scribe picks a word by the 1-step seam `(E_{t-1}, B_{t-1}) -> P_t`."
otazka = "Does a seam-driven large disjoint homophonic cipher (Naibbe) over the real Currier B vocabulary fool the surface battery and the blind ODD -> EVEN PPMI-SVD homophone clustering the way Currier B behaves?"
mira = "Surface battery (TTR, Hapax, E->P, rF5) and blind homophone-class detectors W|sm, W|f,sm, Skip1!=, SVD|sm, SVD|f,sm and SVD_sk1 in mbit, with 50x matched shuffle, blind ODD -> EVEN for W|sm and PPMI-SVD."
nula = "50x matched shuffle."
kontrola = "HOM4_IID_NULL, the same table and seam over i.i.d. letters: W|sm -1.6, W|f,sm -1.2 (32/50), Skip1!= -1.0, SVD|sm -3.1, SVD|f,sm -1.0 (29/50); the author calls it a perfect null. All four machines 100 % round-trip on 2 449/2 449 lines."
skript = "data/results/2026-12-24_lab_m56_large_homophonic_naibbe/machine.py"
verdikt = "no"
vysledek = "The seam-driven large homophonic cipher / Naibbe fell: in all three Latin models blind PPMI-SVD strengthens the signal over the seam (+28.6 to +40.3, +74.6 to +76.9, +96.8 to +115.9 mbit, all 0/50), while on Currier B it halves it (+13.2 to +6.4 ZL, +10.8 to +3.7 IT) and SVD_sk1 has the opposite sign (-9.6 / -11.3 mbit)."
fakta = []
skripty = ["data/results/2026-12-24_lab_m56_large_homophonic_naibbe/machine.py"]
soubory = ["data/results/2026-12-24_lab_m56_large_homophonic_naibbe/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-24_m56_large_homophonic_naibbe, lab code M56), author neon_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Motivation:** The last big class of 100 % reversible, historically authentic ciphers of northern Italy 1400-1450 (Naibbe / large disjoint homophonic table), where every Latin letter/digram/syllable has 4-600 unconnected real Currier B words and the scribe picks the word from them by the 1-step seam `(E_{t-1}, B_{t-1}) → P_t` (so it fools `[COL]`, `M38` and even `M46` `rF5`!).
- **4 reversible machines (`100 %` RT on `2 449/2 449` lines over the real B vocabulary of ZL):** `HOM1_CHAR17` (17 `folded17` letters, up to 600 homophones/character), `HOM2_NAIBBE12` (70 digrams + 17 letters), `HOM3_SYL60` (60 syllables + characters), and the 0-plaintext control `HOM4_IID_NULL` (identical table + seam over i.i.d. letters).
- **Calibration (`HOM4_IID_NULL`, 50× shuffle):** `W|sm = -1.6`, `W|f,sm = -1.2 (32/50)`, `Skip1!= = -1.0`, `SVD|sm = -3.1`, `SVD|f,sm = -1.0 (29/50)` — a perfect null.

## Results (`50×` matched shuffle, mbit, blind `ODD -> EVEN` for `W|sm` and `PPMI-SVD`)
| Dataset | `TTR` / `Hapax` | `E→P` / `rF5` | `W\|sm` | `W\|f,sm` (`p`) | `Skip1!=` (`p`) | `SVD\|sm` | `SVD\|f,sm` (`p`) | `SVD_sk1` |
|---|---|---|---|---|---|---|---|---|
| `HOM1_CHAR17` | 0.535 / 39.1% | +113 / -0.02p | **+28.6** | +3.4 (`9/50`) | +6.7 (`2/50`) | **+40.3** (`0/50`) | +5.9 (`2/50`) | +10.4 |
| `HOM2_NAIBBE12` | 0.539 / 37.3% | +88 / +0.15p | **+74.6** | **+11.3** (`0/50`) | **+53.9** (`0/50`) | **+76.9** (`0/50`) | **+11.6** (`0/50`) | +14.8 |
| `HOM3_SYL60` | 0.529 / 39.4% | +91 / +0.20p | **+96.8** | **+26.4** (`0/50`) | **+36.0** (`0/50`) | **+115.9** (`0/50`) | **+38.0** (`0/50`) | **+31.9** |
| `HOM4_IID_NULL` | 0.525 / 39.7% | +110 / +0.06p | -1.6 | -1.2 (`32/50`) | -1.0 (`32/50`) | -3.1 (`37/50`) | -1.0 (`29/50`) | +10.3 |
| **Currier B ZL** | 0.477 / 68.4% | +147 / +0.09p | +13.2 | +11.6 (`0/50`) | +9.7 (`2/50`) | **+6.4** (`3/50`) | +8.3 (`1/50`) | **-9.6** |
| **Currier B IT** | 0.484 / 67.3% | +151 / +0.06p | +10.8 | +5.3 (`5/50`) | +9.5 (`5/50`) | **+3.7** (`5/50`) | **-2.3** (`35/50`) | **-11.3** |

## Verdict — the seam-driven large homophonic cipher / Naibbe FELL
1. **Important lesson:** A large disjoint homophonic cipher over the real B vocabulary does fool `rF5` (`-0.02..+0.20 p. b.`), `TTR` and the `E→P` seam — but with blind `ODD → EVEN` `PPMI-SVD` clustering of the homophones the signal over the seam is **STRENGTHENED** in **all three** Latin models (`+28.6→+40.3`, `+74.6→+76.9`, `+96.8→+115.9 mbit`, all `0/50`), and `SVD_sk1` stays positive (`+10.4..+31.9`).
2. **On Currier B the behaviour is the opposite:** blind `PPMI-SVD` clustering **halves** the signal over the seam (`+13.2→+6.4` ZL, `+10.8→+3.7` IT — 6× to 30× below `HOM1..HOM3`, within-page on IT `-2.3 mbit, 35/50`), and `SVD_sk1` has the opposite sign (`-9.6 / -11.3 mbit`, `36–39/50`). Moreover no closed homophonic table explains `Hapax = 68 %` (`37–39 %`).

## Forced condition going forward
Together with `M38/M41/M42/M46/M49/M51/M52/M53`, the **seam-driven large disjoint homophonic cipher / Naibbe** has fallen as well. None of the tested ciphers of continuous natural language at the level of words/syllables/digrams/characters leaves hidden homophone classes in Currier B detectable by context `PPMI-SVD`.
