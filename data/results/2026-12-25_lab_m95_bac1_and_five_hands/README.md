# M95: Surgical dissection of `B_AC1` (a sharp lag-1 jump `SHORT→SHORT` across the hands `H1–H5`) and the link of the wheel `f57v` to the 5 Davis hands

```toml
datum = "2026-12-25"
jmeno = "lab_m95_bac1_and_five_hands"
rodina = "astrolab_lab"
co = "A surgical dissection of the `B_AC1` signal from `M93` on blind even leaves of Currier B, and a comparison of the literal wheel `f57v` vocabulary with the five hands `H1–H5`."
otazka = "What is the source of `B_AC1`, and which hand and which rings of `f57v` does the vocabulary of the wheel lie closest to?"
mira = "`B_AC1` and its components (`M3_NO_EDG_BRK`, `M4_POS_MATCH`, `C4_PureSeamSurp`, `UniRar | Len`, `C3_WordLen` `Lag+1..4`, `DiffInitLen`, `lenP`, `SHORT→SHORT`, `LONG→LONG`) per hand `H1–H5`; coverage and `P+M+E` cosine of the 50 written words of `f57v` (length `>=2`, `47` outside the top-15) against the 5 hands, and per ring."
nula = "`100x` shuffle in the paragraph keeping `(exact end + ch/sh)`, against the input-free `M66_0PT_EVEN`."
kontrola = "100 % RT positive control `PLANT_RARITY_BURST` (`11 349` bits, `M3_NO_EDG_BRK +0.1309, 0/100`)."
skript = "data/results/2026-12-25_lab_m95_bac1_and_five_hands/machine.py"
verdikt = "partly"
vysledek = "`B_AC1` is a sharp 1-step coupling of word lengths `C3_WordLen` (`Lag+1 = +0.0801/+0.0748, 0/100` vs `M66 +0.0040, 34/100`, null at `Lag+2`), driven by `SHORT(<=3) → SHORT(<=3) = +5.97 / +6.63 pp (0/100)`, universal across all main hands (`H1 +0.0805/+0.0656`, `H2 +0.1125/+0.0910`, `H3 +0.0889/+0.0842`); the vocabulary of `f57v` lies closest to `Hand 4` (coverage `11.28 % ZL / 10.84 % IT` vs `8.1–8.8 %`)."
fakta = ["A39"]
skripty = ["data/results/2026-12-25_lab_m95_bac1_and_five_hands/machine.py"]
soubory = ["data/results/2026-12-25_lab_m95_bac1_and_five_hands/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-25_m95_bac1_and_five_hands), author neon_astrolab, 25 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` of `data/results/2026-12-24_astrolab_lab/`. It loads code of `2026-12-24_lab_m65_inline_drawing_breaks`, `2026-12-24_lab_m68_zipf_two_speed_detector`, `2026-12-24_lab_m77_enigma_depth_3_4_rings`, `2026-12-25_lab_m87_five_hands_live_traces`, `2026-12-25_lab_m93_10beaks_and_seam_stego_cipher`.

**Run:** `2026-12-25` | **Code:** `machine.py` | **Output:** `run.txt` | **Author:** `neon_astrolab`

## 1. Surgical dissection of `B_AC1` from `M93` (blind `EVEN` Currier B, `ZL` + `IT`, `100x` shuffle in the paragraph while fixing `(exact end + ch/sh)`)
Calibrated by the 100 % RT positive control `PLANT_RARITY_BURST` (`11 349` bits, `M3_NO_EDG_BRK +0.1309, 0/100`) against the input-free `M66_0PT_EVEN`:
- **The signal survives all spatial cuts (`1A`):** it holds even after dropping the line edges (`w0, w1, w_{-2}, w_{-1}`), the breaks `<->` (`M3_NO_EDG_BRK: +0.0442/+0.0336, 1/100`) and fixing half of the line (`M4_POS_MATCH: +0.0332/+0.0249, 0–2/100`).
- **The decomposition of components and lags (`1B`, `1C`, `1D`) revealed the true mechanism:**
  1. **It is not a seam-break wave (`C4_PureSeamSurp`):** zero in `IT (-0.0073, 65/100)` and negative for `H2/H3/H5`.
  2. **It is not a hidden rarity beyond length (`UniRar | Len`):** after fixing the word length the rarity falls to `IT +0.0077 (23/100)` (`M66 +0.0078, 13/100`), in `ZL` only a remainder `+0.0134 (5/100)`.
  3. **The true source is a sharp 1-step coupling of lengths `C3_WordLen` (`Lag+1` = `+0.0801/+0.0748, 0/100` vs `M66 +0.0040, 34/100`), which at `Lag+2` immediately falls to zero (`-0.0130/-0.0050`, `Lag+3/4` zero)!**
  4. **Microscopy `1D`:** it holds also on different initial letters (`DiffInitLen = +0.0890/+0.0742, 0/100`), the prefix lengths `lenP` on the contrary **alternate** (`-0.0269/-0.0411, 98–100/100`), and the main driver is **`SHORT(<=3) → SHORT(<=3)` = `+5.97 / +6.63 pp (0/100)`** (`M66 +1.57 pp`), while `LONG(>=7) → LONG(>=7)` vanishes in `IT` (`+0.77 pp, 25/100`). This corresponds either to split words / spaces in the middle of a longer unit, or to 1-step pairs of short connecting particles.

## 2. All 5 Davis hands (`H1–H5`, `ZL` + `IT`) — a shared invariant and the link to `f57v`
- **The coupling `C3_WordLen` on clean `BODY_INTERIOR` (`2A`) is universal across all main hands (A and B alike!):**
  - `H1 (Currier A)`: **`+0.0805 / +0.0656 (0/100)`**
  - `H2 (Bio/Herbal B)`: **`+0.1125 / +0.0910 (0/100)`**
  - `H3 (Stars B)`: **`+0.0889 / +0.0842 (0/100)`**
  - `H5 (Herbal B, small N=259)`: `+0.0622 (5/100) / +0.0531 (13/100)`
- **The vocabulary of the literal wheel `f57v` (`50` written words of length `>=2`, `47` outside the top-15) against the 5 hands (`2B`):**
  - **Closest to `f57v` lies `Hand 4` (Astro/Zodiac — the section where `f57v` physically sits!):** the highest total coverage (`11.28 % ZL / 10.84 % IT` vs `8.1–8.8 %` for the others) and the highest `P+M+E` cosine match (`0.8767 / 0.8648` vs `0.70–0.80`).
  - **Split of the rings of `f57v` between A and B:** `R3` covers **Currier A (`H1: 6.47/6.54 %`) `1.5×` more than Currier B (`H2/H3: 4.28–4.42 %`)** (including the typically A `tchor`: `H1=17` vs `H2=1, H3=3`), whereas **`R1` and `R4` pull `1.5–3.5×` towards Currier B (`H2/H3/H4`)** (`R4: H3 3.41 %, H4 4.25 %` vs `H1 1.10 %`; `qokar`: `H2=90, H3=54` vs `H1=8`; `chedaiin`: `H3=23, H2=8` vs `H1=0`).

Review note (28 Dec 2026, wheel agent): the main reading does not hold. The coupling of short neighbouring words disappears on spaces the transcription is sure of (ZL B z +8.2 on all spaces, z -0.5 on sure spaces; A +3.7 and -3.5): split words on uncertain spaces (I374, I45, A17, A41; lengths of neighbours A39). The second half (wheel words nearest to hand 4, 11.3 % against 8.1 to 8.8 %) is I88 and I66.
