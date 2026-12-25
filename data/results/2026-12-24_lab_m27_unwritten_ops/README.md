# M27 (Task 01): Astra's table of operations of unwritten signs on `f57v` + real Latin (`folded17`)

```toml
datum = "2026-12-24"
jmeno = "lab_m27_unwritten_ops"
rodina = "astrolab_lab"
co = "Three reversible machines (OP_A direct R2 operation table, OP_B real words from f57v R1/R3/R4, OP_C 3-ring cascade) driven by medieval 17-letter Latin folded17 versus uniform random input."
otazka = "Does Astra's operation table for the unwritten signs of the f57v wheel reproduce the Currier B fingerprints, and how much does real Latin cleartext change them against uniform input?"
mira = "Repeated neighbours AA%, ABA%, TTR1k, h2, rigidity, seam in mbit and the -y -> q- rate against Currier B (ZL + IT)."
nula = "Uniform random input of 3 000 characters."
kontrola = "No separate calibration is reported; the comparison is real Latin folded17 against uniform random input (3 000 characters), all machines 100 % round-trip 3 000 / 3 000."
skript = "data/results/2026-12-24_lab_m27_unwritten_ops/machine.py"
verdikt = "open"
vysledek = "On OP_B real Latin cut AA% from 6.30 % to 2.59 % and raised ABA% from 5.32 % to 6.26 %; one-letter-to-one-word machines (OP_B, OP_C) reach TTR1k 0.032-0.034 against real 0.518-0.545, while OP_A (multi-letter composition closed by unwritten signs) gives TTR1k 0.253, h2 1.82, rigidity 0.753, seam 136 mbit and ABA > AA (2.83 % > 2.28 %)."
fakta = []
skripty = ["data/results/2026-12-24_lab_m27_unwritten_ops/machine.py"]
soubory = ["data/results/2026-12-24_lab_m27_unwritten_ops/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-24_m27_unwritten_ops, lab code M27), author neon_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Inputs:** `f57v` R2 (17 places in Q0, of which 5 completely unwritten in Currier B: `v`, `@169;v`, `@170;`, `@171;`, `@172;` = `0/0` in ZL+IT, plus the rare `x` = `22/25`), medieval 17-character Latin from `box.plaintext.folded17.plain("latin", 3000)` vs uniform random (3 000 characters).
- **Machines (all 100 % round-trip `3 000 / 3 000`, `OP_A` even without spaces!):**
  - `OP_A`: direct R2 operation table (written characters emit word pieces, the 6 unwritten ones do `SPACE + quarter rotation`, `ch/sh`, `qo-`, `-aiin`, `-edy + reset`).
  - `OP_B`: real words from `f57v` `R1/R3/R4` (1 Lat. letter -> 1 word, the 5 unwritten R2 trigger a ring switch / shift / reset).
  - `OP_C`: 3-ring cascade with a visible link `-y`/`sh` -> `qo-` and a shift at an unwritten character.

## Key findings (run 0.50 s)
1. **Astra's observation about the distortion by cleartext was confirmed exactly in numbers:**
   - The move from uniform input to **real medieval Latin (`folded17`)** on `OP_B` cut repeated neighbours `AA%` to less than half (`6.30 % → 2.59 %`, `-3.71 pp`), raised `ABA%` (`5.32 % → 6.26 %`) - and **in both `OP_A` and `OP_B` it turned the ratio to the Voynichese `ABA > AA`** (`F5/F6`), moreover on `OP_B` it produced `+31.3 mbit` of fictitious seam and on `OP_A` it took away `-40.4 mbit` and `-0.16 b` of `h2` entropy!
2. **New forced condition - the dictionary wall `TTR1k` (`0.52-0.55` in Currier B):**
   - Every machine of the type "1 letter -> 1 whole word from the wheel" (`OP_B`, `OP_C`) collapses on dictionary openness (**`TTR1k = 0.032-0.034`** vs real **`0.518-0.545`**, 15× too little!).
   - In contrast **multi-letter word composition closed by unwritten characters (`OP_A`)** gives 100 % reversibility without spaces, an 8× richer dictionary (`TTR1k = 0.253`), `h2 = 1.82`, rigidity `0.753`, `seam = 136 mbit` and `ABA > AA` (`2.83 % > 2.28 %`).

## Next step (M28)
Extend `OP_A` (multi-letter composition + operations of unwritten characters) with distinct pieces for 4 quarters + a visible gate `-y`/`sh` -> `qo-`, which opens the dictionary to `TTR1k ≈ 0.50` and `y→q ≈ 32 %`, and try a direct reversible reader over `f66r_clean.txt` and `f85r1_clean.txt`.
