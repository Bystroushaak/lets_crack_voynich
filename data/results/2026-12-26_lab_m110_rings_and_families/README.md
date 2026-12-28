# M110: Choice inside the families (`A/Y/O`), RemoteFox's reduced alphabet sign by sign and 17-class clustering of reduced bodies

```toml
datum = "2026-12-26"
jmeno = "lab_m110_rings_and_families"
rodina = "astrolab_lab"
co = "Three parts: the choice of a member inside the families A/Y/O within a line, the reduced 16-sign alphabet of RemoteFox read sign by sign (LAT / ITA / GER), and unsupervised 17-class clustering of reduced bodies."
otazka = "Does the neighbourhood decide the member inside a family, is the text written sign by sign in the reduced alphabet, and do 17 classes of reduced bodies add anything over the known seam?"
mira = "Part 1: bits per word of position, previous word, next word (seam forward) and stem inside a family (MID, blind ODD -> EVEN, ZL / IT); part 2: bits per sign against the empirical 3-gram of reduced B; part 3: H(c_t | prev) of Class17 against Seam12."
nula = "Part 1: residual freedom in b/word of B; part 2: empirical 3-gram of reduced B (2.31 b/sign); part 3: the unigram and the shuffle in the sheet, and the known 12-state seam Seam12(end + ch/sh)."
kontrola = "Part 2: 100 % RT PLANT RF16_DIRECT (16/16) and the line rotating wheel PLANT RF16_WHEEL (16/16, sh=(0,5,11,14) exactly; H_char = 3.102 b/sign); part 3: 100 % RT PLANT BODY17 at the exact density of reduced B has full power, class purity 0.81, EVEN -0.287 b under the unigram (6.286 -> 6.000)."
skript = "data/results/2026-12-26_lab_m110_rings_and_families/machine.py"
verdikt = "partly"
vysledek = "Inside the family A the seam to the next word explains only -0.06 b (about 3 %) and the stem nothing, a strong forward seam lives in O (-0.185 / -0.126 b) and in Y the stem leads (-0.46 b); sign by sign in the reduced alphabet everything failed (best match 3.70-3.92 b/sign against 2.31 b/sign of the empirical 3-gram), and 17 classes (3.7186 b, -0.058) are worse than the known Seam12 (3.6969 b, -0.080)."
fakta = []
skripty = ["data/results/2026-12-26_lab_m110_rings_and_families/machine.py"]
soubory = ["data/results/2026-12-26_lab_m110_rings_and_families/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-26_m110_rings_and_families), author neon_astrolab, 26 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

- **Anchor:** clean prose of Currier B (`ZL` + `IT`, paragraph bodies without `FIRST_LINE` for Part 1; blind `ODD -> EVEN` + `f66r.50` for Parts 2-3). A direct follow-up to `fable_astrolab` (`margin_form`) and `opus_astrolab` (`four_copies`).

## 1. Choice of the member inside the families `A / Y / O` within a line (`MID`, blind `ODD -> EVEN`, `ZL / IT`)
| Family (share in B) | Position `ALL->\|pos` | `MID H0` | `\|prev` | `\|next_P` (seam forward) | `\|stem` | Residual freedom (b/word of B) |
|---|---:|---:|---:|---:|---:|---:|
| **`A`** (`aiin/ain/ar/al/am`, 34.4 %) | `-0.127 / -0.130 b` | `2.05 b` | `-0.014` | **`-0.060 / -0.062 b`** | `+0.010 / 0.000` | **`0.71 / 0.72 b/w`** |
| **`Y`** (`y/ey/eey/dy/edy/eedy`, 43.4 %) | `-0.032 / -0.035 b` | `2.52 b` | `-0.030` | `-0.023 / -0.022 b` | **`-0.467 / -0.455 b`** | `0.96 / 0.97 b/w` |
| **`O`** (`o/ol/or/os/om`, 14.4 %) | `-0.025 / -0.038 b` | `1.54 b` | `-0.010` | **`-0.185 / -0.126 b`** | `-0.072 / -0.046 b` | `0.20 / 0.20 b/w` |

- The hypothesis `margin_form` inside a line: in the family `A` the seam to the next word explains only `-0.06 b` (`~3 %`; after `aiin/ain` more `ch/sh`, after `al` fewer `o-`) and the stem nothing - almost `2.0 b` in the family `A` is not determined by the surroundings. A strong forward seam inside a family lives in **`O`** (`-0.185 / -0.126 b`), in **`Y`** the members are governed mainly by the stem (`-0.46 b`).

## 2. Sign by sign in the 16-sign reduced alphabet (`remotefox_abeceda.md`, `LAT / ITA / GER`)
- **Calibration (100 % RT):** `PLANT RF16_DIRECT` (`16/16`) and the line rotating wheel `PLANT RF16_WHEEL` (`16/16`, `sh=(0,5,11,14)` exactly; `H_char = 3.102 b/sign`).
- **Currier B (`ZL` + `IT`, full `RF16` and `RF16_NOQ` without `q-`, 24 runs):** everything failed hard - the best match with `LAT/ITA/GER` stayed at **`3.70-3.92 b/sign`** (empirical 3-gram of reduced B `2.31 b/sign`, i.e. `+1.28..+1.52 b/sign`; all `WHEEL` shifts fell to `sh=(0,0,0,0)`). Example `f66r.50`: `LAT ori esura eocura cgo cubca prra`.

## 3. Unsupervised 17-class clustering of reduced bodies (`Reduced_noP`, `top-200 = 81.8 %` of tokens)
- **Calibration (100 % RT `PLANT BODY17` at the exact density of reduced B):** unlike 812 raw stems (`four_copies`) the test has full power: class purity **`0.81`**, `EVEN` `-0.287 b` under the unigram (`6.286 -> 6.000`).
- **Currier B (`ZL / IT`):** `Class17` does beat the unigram on the real order (`8.888 -> 8.763`, vanishing at `8.995` when shuffled in the sheet), but **a direct comparison of the transition `H(c_t | prev)` on the same emission shows that 17 classes (`3.7186 b`, `-0.058`) are worse than the already known 12-state seam `Seam12(end + ch/sh)` (`3.6969 b`, `-0.080`)**. Over the seam the reduced clustering adds nothing.
