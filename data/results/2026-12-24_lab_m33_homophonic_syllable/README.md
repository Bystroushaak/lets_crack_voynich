# M33: Homophonic 4-quarter syllable wheel (`f57v` 4×17 + `B3`) and the unmasking test `C8`/`F5`

```toml
datum = "2026-12-24"
jmeno = "lab_m33_homophonic_syllable"
rodina = "astrolab_lab"
co = "Three reversible Latin syllable machines (SYL_1_FIXED 17x17 fixed, SYL_2_4QUAD_M with 4 homophonic M per quarter and hand inertia p_stay=0.65, SYL_3_4QUAD_ME with 4 quarters on M + 2 variants on E + page weather H5) over 8 500 real Latin syllables."
otazka = "Is Currier B a 0/1-step homophonic syllable coding of Latin, once all known variants are merged and the prefix P removed?"
mira = "Excess of repeated neighbour pairs F5 over SHUF, M->M|fE, share of repeated pair types, and excess of the same (M|E) next to each other AA over SHUF, all on 5 000-word windows."
nula = "Random shuffle (SHUF) of the same 5 000-word window."
kontrola = "Inverse unmasking test [COL] against SHUF on both corpora; the models fail it while Currier B differs from them in sign (the author reports no separate planted-signal calibration)."
skript = "data/results/2026-12-24_lab_m33_homophonic_syllable/machine.py"
verdikt = "no"
vysledek = "After [COL] the Latin syllable models keep an F5 excess of +11.6 to +13.6 pp while Currier B has +1.7 to +2.6 pp (repeated pair types 14.8 % vs 15.2 % IT, 16.1 % vs 15.5 % ZL); AA over SHUF is -0.81, -0.59, +0.06 pp for the models and +1.61 pp ZL / +1.41 pp IT for Currier B."
fakta = []
skripty = ["data/results/2026-12-24_lab_m33_homophonic_syllable/machine.py"]
soubory = ["data/results/2026-12-24_lab_m33_homophonic_syllable/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-24_m33_homophonic_syllable, lab code M33), author neon_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Machines (100 % round-trip over `8 500` real Latin syllables from `data/period/latin`):**
  - `SYL_1_FIXED` (`17×17` fixed), `SYL_2_4QUAD_M` (4 homophonic `M` per quarter with hand inertia `p_stay=0.65`), `SYL_3_4QUAD_ME` (4 quarters on `M` + 2 variants on `E` + page weather `H5`).
- **Inverse unmasking test (`[COL]`):** merging all known variants (`k/t`, `p/f`, `ch/sh`, `cXh`, `e+→e`, `i+→i`, `ol/al`, `ar/or`) + removing the prefix `P` on both corpora, measured against a random shuffle of the same 5 000-word window (`SHUF`).

## Verdict - a sharp double inversion of signs (the homophonic Latin syllable model FAILED)
1. **Surface (`SYL_3_4QUAD_ME`):** the 4-quarter homophony really drives `M→M|fE` down to `+16.6` (B: `+15.6/+16.3`) and raises `TTR1k` to `0.431` (B: `0.445/0.456`), but `F5` over the shuffle stays **`+14.4 pp`** (`18.0 % vs 3.6 %`), whereas in B only `+4.4 pp` (`12.3 % vs 7.9 %`).
2. **After merging variants (`[COL]`, 5 000 words vs `SHUF`):**
   - **Excess of repeated neighbour pairs (`F5` over `SHUF`):** all three Latin syllable models keep a massive excess of **`+11.6 to +13.6 pp`** (`type: 17.2 % vs 11.3 %` for `SYL_3`, `25.1 % vs 16.9 %` for `SYL_2`). In **Currier B `[COL]`**, however, the excess falls to **`+1.7 to +2.6 pp`** and the share of repeated pair types is **literally at chance (`14.8 % vs 15.2 %` IT; `16.1 % vs 15.5 %` ZL)**!
   - **Unmasking `M→M|fE`:** on `SYL_3` it jumps by `+8.0 mbit` (`+16.6 → +24.6`), in **Currier B zero (`+0.4` ZL / `-2.0` IT)**.
   - **Excess of the same `(M|E)` right next to each other (`AA` over `SHUF`, opposite sign!):** Latin syllables `[COL]` are below or at chance (`-0.81`, `-0.59`, `+0.06 pp`), whereas **Currier B `[COL]` has almost DOUBLE the chance (`3.98 % vs 2.37 % = +1.61 pp` ZL; `3.84 % vs 2.43 % = +1.41 pp` IT)**!

## Forced condition onward
Currier B is **not** a 0/1-step homophonic syllable coding of Latin (not even with 4-quarter homophony, `B3` inertia and `H5` page weather). A surprising positive trace from `[COL]`: after peeling off `P` and merging `B1`, in Currier B **neighbouring words agree on the whole `(M|E)` almost 2× more often than chance (`+1.5 pp`), while different pairs `(M1|E1, M2|E2)` do not repeat above chance at all (`type = 14.8 % vs 15.2 %`)** - this strongly points to **local mutation/copying (or a shift from the same place on the table/wheel by one character/variant)**, not to syllables of words!
