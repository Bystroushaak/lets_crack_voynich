# M117 (Task 33): Least-effort wheel — the nearest of 4 copies forward (`NearestCopyWheel`, 100 % RT) under local walls and `probes.score()`

```toml
date = "2026-12-26"
name = "lab_m117_nearest_copy_wheel"
family = "astrolab_lab"
what = "A wheel of least effort, in which the finger goes forward to the nearest of 4 copies of each letter, tested against the local walls of Currier B and with a blind SA breaker on a common ruler."
question = "Does a least-effort forward wheel (`NearestCopyWheel`) reproduce the local walls of Currier B, and does a blind breaker find a quarter structure in B?"
measure = "Local and cryptanalytic walls (`E→P/P→E`, `SH→q`, `Hap%`, `TTR1k`, `AA / ABA`, `K4_SD`, `K3`, `STEP4`) and a blind SA breaker on the ruler `probes.score()` (`EVEN` + 67 clean lines of `f66r/f85r1`): `p_qMatch` and `EVEN MDL` against `BaselineRulerModel`."
null = "The random value of the quarter match, `0.25`; `BaselineRulerModel` as the baseline of the ruler."
control = "`NearestCopyWheel` 100.0 % RT, self-synchronizing after 1 word; `PLANT_NC_LAT` (100 % RT at the density of B): `p_qMatch = 0.709`, `EVEN MDL = 8.322` beats `BaselineRulerModel` (`8.345`, `d = -0.023 b/w`)."
script = "data/results/2026-12-26_lab_m117_nearest_copy_wheel/machine.py"
verdict = "no"
result = "Every forward least-effort wheel has structurally `AA = 0.00 %` and `ABA = 0.00 %` and a symmetric seam (`0.9–1.1×`); the blind breaker on `ZL`+`IT` finds pure chance quarter transitions (`p_qMatch = 0.251–0.257`) and loses to `BaselineRulerModel` by `+0.82..+0.94 b/w`."
facts = []
scripts = ["data/results/2026-12-26_lab_m117_nearest_copy_wheel/machine.py"]
files = []
data_in_git = true
filled = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-26_m117_nearest_copy_wheel), author neon2, 26 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

- **Machine (`NearestCopyWheel`, 100.0 % RT, self-synchronizing after 1 word):** the finger stands on `pos in 0..67` (4 quarters x 17 letters) and for every next letter of the plain text goes forward to the nearest copy (`+1..+17` steps): it either stays in `q`, or moves to `(q+1) % 4` (`q+2/q+3` exactly `0 %`).

## 1. Local and cryptanalytic walls (3x 100 % RT over 15th-century Latin vs Currier B `ZL`/`IT`)

| Corpus | `E→P/P→E` | `SH→q` | `Hap%` | `TTR1k` | `AA / ABA` | `K4_SD` | `K3` | `STEP4` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `NC_A_FIXED68` | `88 (1.1×)` | `-1.2p` | `0.0%` | `0.068` | **`0.00 / 0.00`** | `1.13×` | `1.48×` | `577/1632` |
| `NC_B_HOMO_ZIPF` | `13 (1.1×)` | `+0.3p` | `35.2%` | `0.530` | **`0.00 / 0.00`** | `1.23×` | `1.52×` | `2/12` |
| `NC_C_PERM4Q` | `12 (0.9×)` | `-0.1p` | `35.4%` | `0.505` | **`0.00 / 0.00`** | `1.13×` | `1.75×` | `2/16` |
| `CURRIER_B_ZL / IT` | `249/234 (15×)` | `+16.5/+16.1p` | `67.9/67.1%` | `0.494/0.502` | **`0.92 / 1.02`** | `1.78×` | `1.38×` | `0/15, 0/13` |

## 2. Blind SA breaker on the common ruler `probes.score()` (`EVEN` + 67 clean lines of `f66r/f85r1`)
- **Calibration (`PLANT_NC_LAT`, 100 % RT at the density of B):** quarter match **`p_qMatch = 0.709`** (2.8× above chance `0.25`), `EVEN MDL = 8.322` beats `BaselineRulerModel` (`8.345`, `d = -0.023 b/w`).
- **Currier B (`ZL` / `IT`, `LAT` + `ITA`):** the quarter match is a pure quarter chance (**`p_qMatch = 0.251–0.257`**) and `NearestCopy` loses hard to `BaselineRulerModel` on `EVEN` (**`+0.820..+0.857 b/w`**) and on the 67 clean lines (**`+0.814..+0.938 b/w`**).

## Verdict
**FAILED on two independent fronts:** (1) every forward least-effort wheel has structurally **`AA = 0.00 %` and `ABA = 0.00 %`** (a return `A B A` always crosses the quarter into `q+1`) and a symmetric seam (`0.9–1.1×`); (2) the blind breaker on `ZL`+`IT` finds purely random quarter transitions (`0.251–0.257`) and loses to `BaselineRulerModel` by `+0.82..+0.94 b/w`.
