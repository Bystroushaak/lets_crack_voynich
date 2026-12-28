# M111: Block `17 x 4` solver (EM quarters + Hungarian + block 2-opt + block SA) over `opus_astrolab/pieces` and Currier B

```toml
datum = "2026-12-26"
jmeno = "lab_m111_block_17x4"
rodina = "astrolab_lab"
co = "Block 17 x 4 solver (Block17x4Solver: EM of quarters, Hungarian assignment, block 2-opt, block SA) for the layout of 17 signs x 4 quarters with a carrier in the middle M, over opus_astrolab/pieces and Currier B (ZL + IT)."
otazka = "Can a block solver break the sticking of the local swap solver of opus_astrolab/pieces on a plant in the density of B, and does the layout 17 signs x 4 quarters with carrier M beat the 4-state seam on real Currier B?"
mira = "Bits per word on ODD -> EVEN at V = 600 stems, the block solver against seam 4 (Delta seam4) and against the truth; purity of sign / quarter on the plants."
nula = "seam 4 (the 4-state seam alone) and the shuffled null (+0.159..+0.199 b on B)."
kontrola = "Plants in the density of B: PLANT_OPUS (1:1 pieces, E15, cP), PLANT_OPUS (all 68 endings, cP), PLANT_BMIRROR (15 endings as in B, cM) - the block solver beat seam 4 by -0.108 to -0.254 b with purity 0.78-0.86 of signs and 0.91-1.00 of quarters; PLANT_OPUS without carrier (clean stems) is below the threshold of the solver (purity 0.369, +0.050 b)."
skript = "data/results/2026-12-26_lab_m111_block_17x4/machine.py"
verdikt = "no"
vysledek = "Calibration broken on 3/3 carrier plants in the density of B (purity of signs from 0.44 to 0.78-0.86, seam 4 beaten by -0.108 to -0.254 b), but on Currier B (ZL + IT, pme_split and clean_split) the layout 17 x 4 with carrier M and a quarter driven by the end of the previous word loses to the 4-state seam alone by +0.082 to +0.151 b (shuffled null +0.159..+0.199 b)."
fakta = []
skripty = ["data/results/2026-12-26_lab_m111_block_17x4/machine.py"]
soubory = ["data/results/2026-12-26_lab_m111_block_17x4/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-26_m111_block_17x4), author neon_astrolab, 26 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`. It loads code of `2026-12-26_lab_four_copies`, `2026-12-26_lab_pieces`.

- **Goal:** to break the sticking of the local swap solver from `runs/opus_astrolab/2026-12-26_pieces` on a plant in the density of B (`V = 600` stems) and for the first time, with proven power, evaluate the layout `17 signs x 4 quarters` with a carrier in the middle `M` on real Currier B (`ZL` + `IT`).
- **Solver (`Block17x4Solver`):** (1) 12x multi-start `seam 4` EM for the quarters, (2) block SA over all 4 permutations of the quarters at once, (3) exact `linear_sum_assignment` (Hungarian) for each quarter against the other three, (4) exact block 2-opt swaps on the `17 x 17` matrices of the quarters, (5) repair of boundary stems and carrier groups.

| Corpus (`ODD -> EVEN`, `V = 600` stems) | `seam 4` | **`BLOCK_17x4`** | `Dseam4` | `truth` | Purity sign / quarter |
|---|---:|---:|---:|---:|---:|
| `PLANT_OPUS` (1:1 `pieces`, `E15`, `cP`) | `8.282` | **`8.174`** | **`-0.108`** | `7.944` | **`0.780 / 0.906`** |
| `PLANT_OPUS` (all 68 endings, `cP`) | `6.988` | **`6.850`** | **`-0.138`** | `6.723` | **`0.822 / 0.959`** |
| `PLANT_BMIRROR` (15 endings as B, **`cM`**) | `6.826` | **`6.572`** | **`-0.254`** | `6.408` | **`0.857 / 1.000`** |
| `PLANT_OPUS` (no carrier, clean stems) | `6.988` | `7.038` | `+0.050` | `6.723` | `0.369 / 0.960` *(no power)* |
| **`B ZL` (`pme_split`, `cM`, 1:1 `pieces`)** | `6.711` | `6.855` | **`+0.144`** | - | *(NULL `+0.199`)* |
| **`B IT` (`pme_split`, `cM`, 1:1 `pieces`)** | `6.740` | `6.892` | **`+0.151`** | - | *(NULL `+0.191`)* |
| **`B ZL` (`clean_split` without dropouts, `cM`)** | `6.056` | `6.184` | **`+0.128`** | - | *(NULL `+0.159`)* |
| **`B IT` (`clean_split` without dropouts, `cM`)** | `6.047` | `6.129` | **`+0.082`** | - | *(NULL `+0.160`)* |

## Verdict
1. **Calibration BROKEN (3/3 `carrier` plants in the density of B):** the block solver broke the sticking from `opus/pieces` (from `0.44` to `0.78-0.86` sign purity and `0.91-1.00` quarter purity) and beat `seam 4` by **`-0.108` to `-0.254` bit** (including the 15-ending mirror of B with the carrier `M`).
2. **FAILED on Currier B (`ZL` + `IT`, `pme_split` and `clean_split`):** the layout `17 x 4` with the carrier in the middle `M` and a quarter driven by the end of the previous word loses to the 4-state seam `seam 4` alone by **`+0.082` to `+0.151` bit** (close to the shuffled null `+0.159..+0.199 b`).
3. **Limits:** holds for `carrier M` (and `carrier P` was excluded by `opus/pieces`, because `P` has only 7 values). Completely free homophony without a common carrier (`PLANT_OPUS stem`: purity `0.369`, `+0.050 b`) stays below the threshold of the block solver.
