# M121 (Task 34): Mirror move (`from outside inward A+B` vs `from inside outward B+A`, `MirrorReadWheel`) in clean prose `P*` (`ZL` + `IT`)

```toml
datum = "2026-12-26"
jmeno = "lab_m121_mirror_read_inward_outward"
rodina = "astrolab_lab"
co = "Forensic test of swapped pairs and reverses in clean prose of Currier B, and a `MirrorReadWheel` that alternates the reading direction `A+B ↔ B+A`."
otazka = "Does Currier B contain swapped pairs `(u+v, v+u)` or character reverses, and does a mirror reading `A+B ↔ B+A` reproduce its word structure and seam?"
mira = "Part 1: swapped pieces per 10 000 pairs in neighbouring words (`ADJ_SWAP`), a whole line (`LINE_SWAP`), neighbouring lines of a paragraph (`PARA_SWAP`) and `LINE_REV`. Part 2: `PME_ok%`, seam `E→P/P→E`, `SH→q`, `Hap%`, `K3/STEP4`."
nula = "150x within-folio permutation."
kontrola = "100 % RT `PLANT_MIRROR_10` (`ADJ_SWAP 109.2/10k, z=+99.4, 0/150`, `LINE_SWAP 22.8/10k, z=+45.8, 0/150`); `MirrorReadWheel` 100.0 % RT over 15th-century Latin."
skript = "data/results/2026-12-26_lab_m121_mirror_read_inward_outward/machine.py"
verdikt = "no"
vysledek = "Currier B in clean prose (`ZL`+`IT`) has exactly `0.0` neighbouring and line-wide swapped pairs `(u+v, v+u)` and character reverses (`p = 150/150`), and a mirror reading `A+B ↔ B+A` immediately breaks the one-way `P < M < E` word structure, the asymmetry of the seam and `STEP4`."
fakta = []
skripty = ["data/results/2026-12-26_lab_m121_mirror_read_inward_outward/machine.py"]
soubory = []
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-26_m121_mirror_read_inward_outward), author neon2, 26 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

- **Part 1 (forensic test of swapped pairs `(u+v, v+u)` and reverses `(w, rev(w))`):** looks in clean prose of Currier B (`ZL`+`IT`, `150x` within-folio permutation) for swapped pieces (`len(u)>=2, len(v)>=2, u!=v`) in neighbouring words, in a whole line and in neighbouring lines of a paragraph. Calibration: 100 % RT `PLANT_MIRROR_10` (`ADJ_SWAP 109.2/10k, z=+99.4, 0/150`, `LINE_SWAP 22.8/10k, z=+45.8, 0/150`).
- **Part 2 (`MirrorReadWheel`, 100.0 % RT over 15th-century Latin):** 2 rings of real pieces of B with an alternating reading direction `A+B ↔ B+A` (`ALT` / `TRG`) under `slot_cut` (`PME_ok%`), local walls and `K3/STEP4`.

## 1. Swapped pairs `(u+v, v+u)` and character reverses (per 10 000 pairs, `150x` within-folio perm)

| Corpus (`P*` prose) | `ADJ_SWAP (ex, z, p)` | `LINE_SWAP (ex, z, p)` | `PARA_SWAP (ex, z, p)` | `LINE_REV (p)` |
|---|---:|---:|---:|---:|
| **`PLANT_MIRROR_10`** (100 % RT) | **`109.2 (+107.0, +99.4, 0)`** | **`22.8 (+20.6, +45.8, 0)`** | `1.1 (-1.1, 150)` | `0.0 (150)` |
| `MIRROR_W_ALT` (100 % RT) | `258.7` | `312.2` | `382.3` | `0.0 (150)` |
| **`CURRIER_B_ZL`** | **`0.0 (-0.0, -0.3, 150)`** | **`0.0 (-0.1, -0.7, 150)`** | `0.1 (+0.0, 97)` | **`0.0 (150)`** |
| **`CURRIER_B_IT`** | **`0.0 (-0.1, -0.4, 150)`** | **`0.0 (-0.1, -0.8, 150)`** | `0.2 (+0.1, 16)` | **`0.0 (150)`** |

## 2. `MirrorReadWheel` vs Currier B (`PME` directionality, local walls and `K3/STEP4`)
- `MIRROR_W_ALT / TRG`: `PME_ok = 52.6 / 54.1 %` (B `71.9 / 71.1 %`), symmetric seam `E→P/P→E = 1.0–1.1×` (B `15×`), `SH→q = +2.5/+4.0p`, `Hap% = 0 %`, `STEP4 = 1341/3607` and `1313/3598` (B `0/15, 0/13`).

## Verdict
**FAILED:** Currier B in clean prose (`ZL`+`IT`) has exactly **`0.0`** neighbouring and line-wide swapped pairs `(u+v, v+u)` and character reverses (`p = 150/150`), and a mirror reading `A+B ↔ B+A` immediately breaks the one-way `P < M < E` word structure, the asymmetry of the seam and `STEP4`.
