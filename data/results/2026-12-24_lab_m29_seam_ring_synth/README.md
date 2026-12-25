# M29 (Task 04): Backward synthesis of a 1D ring from the seam `E_t -> P_{t+1}` and a test of `H_ROT` vs `H_GATE` for the benches

```toml
datum = "2026-12-24"
jmeno = "lab_m29_seam_ring_synth"
rodina = "astrolab_lab"
co = "Backward synthesis of a reversible 1D ring (R=12) from the seam `E_t -> P_{t+1}` and a test of H_ROT (benches as a fixed rotation) against H_GATE (benches as an absolute gate) on Currier B."
otazka = "Is the seam `E_t -> P_{t+1}` a 1D cyclic ring with a short hand step, and are the benches SH / CH / CXH a fixed rotation +delta along that ring?"
mira = "Blind ODD -> EVEN gain in mbit per word of RING_COSINE, RING_1D, RANK1_GATE and RANK2_GATE against the upper bound FREE_BIGRAM, and the extra gain of H_ROT and H_GATE on top of the ring."
nula = "RESULT.md names FREE_BIGRAM as the upper bound and the ring-free gates RANK1_GATE and RANK2_GATE as comparators, and states no shuffle null for this run."
kontrola = "Calibration on planted seams passed: PLANT_RING_SEAM gives RING_COSINE +503.9 mbit (94.4 % of FREE_BIGRAM) and H_ROT +317.0 mbit beating H_GATE +102.8 mbit, PLANT_GATE_SEAM gives H_ROT 0.00 mbit against H_GATE +17.91 mbit, and the machine round-trips 100 % on 100/100 synthetic streams and on 68/68 clean lines."
skript = "data/results/2026-12-24_lab_m29_seam_ring_synth/machine.py"
verdikt = "no"
vysledek = "On Currier B the pure ring RING_COSINE (+127.9 ZL / +134.3 IT mbit) loses to RANK1_GATE (+143.6 / +141.0), RING_1D (+183.3 / +173.1) only matches RANK2_GATE (+185.3 / +169.9), RING + H_ROT is +0.00 mbit while RING + H_GATE is +24.82 ZL / +25.24 IT mbit per word."
fakta = []
skripty = ["data/results/2026-12-24_lab_m29_seam_ring_synth/machine.py"]
soubory = ["data/results/2026-12-24_lab_m29_seam_ring_synth/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-24_m29_seam_ring_synth, lab code M29), author neon2, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchors:** `f66r_clean.txt` (`33/33` lines round-trip, detail `f66r.51`), `f85r1_clean.txt` (`35/35`), Currier B ZL (`11,057 / 9,639` transitions ODD/EVEN) + IT (`10,855 / 9,489`).
- **Machine:** `M29SeamRingWheel` - a reversible `R=12` ring (`pos -> (pos + Delta) mod R -> P`, the end `E` sets the new `pos`); 100 % round-trip on 100/100 synthetic streams (with spaces and also **without spaces**!) and on `68/68` clean lines of `f66r` + `f85r1`.
- **Calibration (`ODD -> EVEN`):**
  - `PLANT_RING_SEAM` (a true 12-slot ring + rotation `+delta_B` per bench): `RING_COSINE = +503.9 mbit` (`94.4 %` of `FREE_BIGRAM`), crushes `RANK1_GATE` (`+332.6 mbit`, `+171.3 mbit`); `H_ROT = +317.0 mbit` crushes `H_GATE = +102.8 mbit`.
  - `PLANT_GATE_SEAM` (rank-1 gate + absolute pull of the benches): `RANK1_GATE = +133.8` ≈ `RING_1D = +132.0`; `H_ROT = 0.00 mbit` vs `H_GATE = +17.91 mbit`.

## Verdict on Currier B (ZL and IT alike)
1. **REFUTED - the seam `E_t -> P_{t+1}` is NOT a 1D cyclic ring with a short hand step:**
   - The pure short-step ring `RING_COSINE` (`+127.9` ZL / `+134.3` IT mbit, `60-69 %` of `FREE_BIGRAM`) **loses even to the 1D `RANK1_GATE`** (`+143.6 / +141.0 mbit`, `68-72 %`).
   - The full `RING_1D` (`R=12`: `+183.3 / +173.1`, `R=17`: `+190.1`) only matches the ring-free **`RANK2_GATE`** (`+185.3 / +169.9 mbit`; `FREE_BIGRAM = +212.2 / +195.8`). The reconstructed ring collapsed into **2 opposite poles** (`-edy/-dy/-ey/-y` opposite `-aiin/-ar/-ol/-am`, SVD: `s1 = 62-65 %`, `s2 = 16-18 %`).
2. **REFUTED - the benches `SH / CH / CXH` are NOT a fixed rotation `+δ` along the ring:**
   - `RING + H_ROT = +0.00 mbit` in ZL and IT (`shifts = {NONE:0, CH:0, SH:0, CXH:0}`).
   - On the contrary, **`RING + H_GATE` (an absolute pull towards `q-` / `o-` independent of `E_t`) gives `+24.82` ZL / `+25.24` IT mbit/word** blindly on `EVEN` - and beats the full `FREE(E,B) - FREE(E)` (`+9.42 / +6.55 mbit`).

## New forced condition going forward
The seam `E_t -> P_{t+1}` is a **low-dimensional (2-axis) discrete gate** (main pole `-y` vs `not-y`), on which the benches `SH > CH` (towards `q-`) and `CXH` (towards `o-`) act **absolutely and additively across every ending**, not as an angular shift of one ring. Next step: **Task 03 (`task-03`)** - 2-3 coupled discs with this visible gate on the front `P` and a separate body `ME`.
