# M93: Geometry of all 10 `v`-beaks of `f57v` (`R1–R4`) and 100 % RT seam-compatible ciphers (`M89 × M91`)

```toml
datum = "2026-12-25"
jmeno = "lab_m93_10beaks_and_seam_stego_cipher"
rodina = "astrolab_lab"
co = "The exact physical geometry of all 10 `v`-beaks on `f57v` against independent rotation of the rings, and five 100 % RT seam-compatible ciphers under 10 classical and 4 new residual walls."
otazka = "Do the 10 `v`-beaks of `f57v` form a real cluster or a home mark across the four rings, and can a seam-compatible cipher with a 10-beak FSM mask escape all general cryptanalytic detectors?"
mira = "Spans, distances and coincidences of the bare `v` beaks and of the 9 unwritten marks of `R1/R3/R4` against the 20 marks of `R2`; for the ciphers `E→P/P→E`, `SH→q`, `AA/ABA`, `K3`, `Hapax`, `TTR1k`, `K4_SD`, `D1_ResMI`, `D2_LZMA`, `B_ResMI`, `B_AC1`."
nula = "`10 000x` independent circular rotation of `R1, R3, R4` against `R2` (geometry); `100x`/`40x` within-paragraph shuffle keeping `(end of the last word + bench ch/sh)` (ciphers); the input-free `SC0_FREE_HAND`."
kontrola = "All 5 ciphers passed 100.0 % Round-Trip (`23 084` Latin symbols of `Egerton747`, across `83` folios of B)."
skript = "data/results/2026-12-25_lab_m93_10beaks_and_seam_stego_cipher/machine.py"
verdikt = "open"
vysledek = "The three bare `v` anchored at `Q0 = 308.55°` have `max dist = 14.57°`, `12 / 10 000 (0.12 %)` (`44 / 10 000 = 0.44 %` corrected for any quarter of `R2`); a 10-beak FSM mask at `2 bits/word` (`SC3B_10FSM_2BIT`) escapes all general detectors (`K3 = 0.00×`, `D1_ResMI = +3.2 mbit, 10/40`); real Currier B has a strongly positive `B_AC1` (`ZL +0.0369, 0/40`, `IT +0.0266, 0/40`)."
fakta = []
skripty = ["data/results/2026-12-25_lab_m93_10beaks_and_seam_stego_cipher/machine.py"]
soubory = ["data/results/2026-12-25_lab_m93_10beaks_and_seam_stego_cipher/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-25_m93_10beaks_and_seam_stego_cipher), author neon_astrolab, 25 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` of `data/results/2026-12-24_astrolab_lab/`. It loads code of `2026-12-24_lab_m68_zipf_two_speed_detector`, `2026-12-24_lab_m70_two_speed_cryptanalysis`, `2026-12-24_lab_m77_enigma_depth_3_4_rings`, `2026-12-25_lab_m85_unwritten_fsm_wheel`, `2026-12-25_lab_m89_f57v_four_beaks_moves`.

**Run:** `2026-12-25` | **Code:** `machine.py` | **Output:** `run.txt` | **Author:** `neon_astrolab`

## 1. Exact physical geometry of all 10 `v`-beaks on `f57v` (`10 000x` independent circular rotation of `R1, R3, R4`)
From `data/f57v_wheel.json` there are on `f57v` in total **10 `v`-beaks across all 4 rings** (`R1: 2× v + red vs`; `R2: 4× v`; `R3: v + red vo`; `R4: v`) + `4× @169;v` on `R2` (`29` unwritten marks in total):

| Test (`10 000x` independent rotation `R1, R3, R4` against `R2`) | Observed on `f57v` | p-value | Verdict |
|---|---|---|---|
| Pair of bare `v` `\|R1[0] - R4[1]\|` | `309.15°` vs `307.12°` (`Δ = 2.02°`) | `226 / 10 000 (2.26 %)` | Aligned on Q0 |
| Triple of bare `v` `span(R1, R3, R4)` (without an anchor) | `293.98°..309.15°` (`span = 15.17°`) | **`83 / 10 000 (0.83 %)`** | **A real cluster** |
| Triple of bare `v` anchored on `Q0 = 308.55°` (`R2:0 = o`) | `max dist = 14.57°` (`R1:0 +0.6°`, `R4:1 -1.4°`, `R3:30 -14.6°`, `R3:31 = daiin`) | **`12 / 10 000 (0.12 %)`** (`4×` corrected for any quarter of `R2`: **`44 / 10 000 = 0.44 %`**) | **A real zero / "home" mark across `R1–R2–R3–R4`!** |
| Coincidences of all 9 unwritten marks `R1/R3/R4` with the 20 marks of `R2` (`<=5°` / `<=2°`) | `6/9` vs null `4.64/9` (`<=2°`: `3/9` vs `1.97/9`) | `27.2 %` / `30.6 %` | **Null** (compatible with the density of 20 marks of `R2`) |
| Vernier mode (`R1` 3 `v`-marks against 4 `v` on `R2`, over `360°`) | `0 hits: 240° (66.7 %)`, `1 hit: 120° (33.3 %)`, `>=2 hits: 0° (0.0 %)` | exact | **1-hit vernier** (2 `v` never coincide at once) |

## 2. 100 % RT seam-compatible ciphers (`M89 × M91`) under 10 classical + 4 new residual walls
All 5 ciphers passed **100.0 % Round-Trip** (`23 084` Latin symbols of `Egerton747`, across `83` folios of B):
- **`SC1_10BEAK_PHYS`** (a physical 170-word 10-beak machine without seam tables): produces by itself **`E→P/P→E = 44.8× (180/4)`**, `SH→q = +11.9 pp`, `AA 0.16 < ABA 1.19`, `K3 = 0.89×`, but as a finite 1-ring dictionary it fails on `Hapax = 0 %`, `TTR1k = 0.158`, `K4_SD = 0.98×`.
- **`SC2A_STATIC_17`** (17 probability-balanced seam buckets, `4.09 bit/word`, static): **caught** both on `K3 = 2.63×` and on the residual bigram MI **`D1_ResMI = +22.5 mbit (0/40)`** (and on pure `BODY` `B_ResMI = +8.2 mbit, 2/40`).
- **Limit of unobservability (`SC2B_10FSM_17` and especially `SC3B_10FSM_2BIT`):** as soon as a 10-beak FSM mask is added to the seam-balanced buckets (especially at the low rate **`2 bits/word`**, `1/4` of the free entropy of `M91`), the cipher **escapes all general cryptanalytic detectors at once**: `K3 = 0.00× (0/0)`, `PF5 = +0.23 pp`, `D1_ResMI = +3.2 mbit (10/40)`, `D2_LZMA = -6.6 mbit (35/40)`, `B_ResMI = +3.4 mbit (14/40)` — indistinguishable from the input-free null `SC0_FREE_HAND`!

## 3. A new live trace in Currier B caught in the strict `BODY`-only dissection (`Table 3C`)
On blind `EVEN` folios (clean `BODY` lines `li >= 1, col >= 1`, shuffling **inside the same paragraph** while keeping the exact `(end of the previous word + bench ch/sh)`):
- All 5 ciphers, `SC0_FREE_HAND` **and `M66_0PT_CODEX` (`-0.0085, 37/40`)** have a **negative** autocorrelation of the log-rank (rarity) of neighbouring words `B_AC1` (through anti-`AA`).
- **Real Currier B has a strongly positive `B_AC1` on both transcriptions:** **`ZL +0.0369 (0/40)`**, **`IT +0.0266 (0/40)`** (and `B_ResMI +13.1 / +5.1 mbit, 0–4/40`)!
- **Necessary next step (`M94`):** verify whether `B_AC1` holds after dropping the line edges (`w_{-1}`) and the drawing breaks `<->` in clean `BODY_INTERIOR`, and how it behaves across all 5 scribal hands (`H1–H5`)!
