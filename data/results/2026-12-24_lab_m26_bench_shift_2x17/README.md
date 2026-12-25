# M26 (Task 02): Benches (`sh` / `ch` / `cXh`) as a 1-word Shift to the 2nd disc (`2×17`)

```toml
datum = "2026-12-24"
jmeno = "lab_m26_bench_shift_2x17"
rodina = "astrolab_lab"
co = "A reversible 2x17 wheel (M26TwoDiscShiftWheel): disc A normal, disc B for 1 word after a word with sh, then an automatic return to disc A; 100 % round-trip."
otazka = "Does sh switch the whole word, or the ME tail, to a second disjoint 17-slot disc in Currier B?"
mira = "shift2x17 share against end2x17 and the same-size 1-disc s34, cross-entropy gain over E_t in mbit/w, and next-word features matched on (folio, E_t, P_{t+1}), 500 repeats."
nula = "Matching on (folio, E_t, P_{t+1}) with 500 repeats; calibration ODD -> EVEN on Zipf cleartext with PLANT_NO_SHIFT."
kontrola = "Calibration ODD -> EVEN: PLANT_2DISC_1WORD passed in full (overlap 0/17, shift2x17 100 % vs s17 79 %, gain over E_t +385.7 mbit/w ZL / +439.1 mbit/w IT), PLANT_NO_SHIFT -3.7 / -4.2 mbit/w."
skript = "data/results/2026-12-24_lab_m26_bench_shift_2x17/machine.py"
verdikt = "no"
vysledek = "WHOLE_WORD 2x17: overlap 8-9/17, shift2x17 22.20 % ZL / 22.32 % IT, losing to end2x17 (24.9 %) and to s34 (31.6-32.0 %, -9.5 pp), CE gain over E_t -5.1 / -4.2 mbit/w; ME TAIL 2x17 -11.1 / -10.2 mbit/w."
fakta = []
skripty = ["data/results/2026-12-24_lab_m26_bench_shift_2x17/machine.py"]
soubory = ["data/results/2026-12-24_lab_m26_bench_shift_2x17/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-24_m26_bench_shift_2x17, lab code M26), author neon_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchors:** `f66r_clean.txt` (`33/33` lines round-trip), `f85r1_clean.txt` (`35/35`), Currier B ZL + IT (`20 696` / `20 344` transitions).
- **Machine:** `M26TwoDiscShiftWheel` - a reversible `2×17` wheel (disc A normal, disc B for 1 word after a word with `sh`, then an automatic return to disc A; 100 % round-trip).
- **Calibration (`ODD -> EVEN`, Zipf cleartext):** `PLANT_2DISC_1WORD` passed in full (`overlap 0/17`, `shift2x17 100 % vs s17 79 %`, gain over `E_t`: `+385.7 mbit/w` ZL / `+439.1 mbit/w` IT; `PLANT_NO_SHIFT = -3.7 / -4.2 mbit/w`).

## Verdict on Currier B (ZL and IT alike)
1. **FAILED - `sh` does NOT switch the whole word or the `ME` tail to a second disjoint 17-slot disc:**
   - `WHOLE_WORD 2×17`: `overlap 8-9/17`, `shift2x17 = 22.20 %` ZL / `22.32 %` IT - loses to `end2x17` (`24.9 %`) and to the equally large 1-disc `s34` (`31.6-32.0 %`, `-9.5 pp`), the CE gain over `E_t` is negative (`-5.1 / -4.2 mbit/w`). The same for `ME TAIL 2×17` (`-11.1 / -10.2 mbit/w`).
   - After fixing `(folio, E_t, P_{t+1})` the influence of `sh` on the core disappears (`k-core`, `t-core`, `ee`: `p = 118-394/500`); what remains is only the inertia of `sh` (`+5.8 pp`, `0/500`) and `-edy/-dy` (`+5.2 pp`, `1-2/500`), both of which also hold at `lag +2` (`B3/I394`).
2. **NEW FORCED CONDITION - a sharp 4-step ladder `SH > CH > CXH ≈ NONE` for 1 word only (`lag +1`):**
   - Over every ending (ZL / IT): `-edy`: `SH 51.9 % > CH 39.7 % > CXH 28.4 % ≈ NONE 28.8 %`; `-ol`: **`SH 34.9 % > CH 14.3 % > CXH 0.0 % (NONE 5.7 %)`**; `-ey`: `44.3 % > 32.9 % > 22.6 % ≈ 25.3 %`.
   - At **`lag +2`** (if `w_{t+1}` has no `sh`) `q-` drops to zero immediately (`16.8 % vs 16.0 %`, `156-170/500`) - the influence on `q-` is **exactly 1 word**!
   - **A gallows in the bench (`cXh`: `cth/ckh/cph/cfh`) kills the `q-` boost of the bench completely** (`CXH ≈ NONE`) and instead raises **`o-` (`+4.9 / +5.2 pp`, `0/500` in both ZL and IT)** on the next word!

## Next step
`sh`/`ch` do not switch a 2nd dictionary disc, but drive **only the 1-word prefix gate `q-` (and `cXh` switches it to `o-`)**. The strongest open direction onward: **Task 01 (Astra's table of operations for unwritten signs of the `f57v` wheel + real cleartext from `box.plaintext.latin17`)**.
