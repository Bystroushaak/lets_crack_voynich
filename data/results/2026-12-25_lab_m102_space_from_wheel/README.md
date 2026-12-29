# M102: does the wheel force the space? After `aiin` and `-y` it is fixed, after `l`, `r`, `s` it is the width of the stroke

```toml
datum = "2026-12-25"
jmeno = "lab_m102_space_from_wheel"
rodina = "astrolab_lab"
co = "Machine: the finger moves along the ring only forward to the nearest next copy of a sign; when it passes zero the pen leaves a space. Inside a line it does not return, so what decides the space is where it stands. The reader does not need spaces: read(write(x)) == x on all lines of ZL and IT."
otazka = "Does the position of the finger on the wheel force the space (olshedy against ol shedy: the same signs, once with a space)?"
mira = "F1 of spaces; the test of state (the sign before the same pair decides the space) in mbit against a null with zero inside the pair and the leaf; collisions: line starts with the same signs and different spaces."
nula = "Spaces of the wheel dealt (placed wheels at most 0.671); null with zero inside the pair and the leaf; shuffled rows."
kontrola = "Plant: the same wheel rewrites the spaces and learns from zero, F1 0.998 / 0.996 against the table 0.926 / 0.929; a plant of 20 % seen in both, 10 % only in ZL."
skript = "data/results/2026-12-25_lab_m102_space_from_wheel/machine.py"
verdikt = "no"
vysledek = "A free wheel of 36 places learned on ODD and judged on EVEN has F1 of spaces 0.857 / 0.873 against the table last sign x next sign 0.872 / 0.874; the literal row of f57v, one round, zero at `o`, whole B: F1 0.413 / 0.412; 66 line starts have the same signs and different spaces, so the position of the finger does not force the space."
fakta = []
skripty = ["data/results/2026-12-25_lab_m102_space_from_wheel/certain_collisions.py", "data/results/2026-12-25_lab_m102_space_from_wheel/checks.py", "data/results/2026-12-25_lab_m102_space_from_wheel/harness_path.py", "data/results/2026-12-25_lab_m102_space_from_wheel/machine.py"]
soubory = ["data/results/2026-12-25_lab_m102_space_from_wheel/certain_collisions.txt", "data/results/2026-12-25_lab_m102_space_from_wheel/collisions.txt", "data/results/2026-12-25_lab_m102_space_from_wheel/joints.txt", "data/results/2026-12-25_lab_m102_space_from_wheel/row.txt", "data/results/2026-12-25_lab_m102_space_from_wheel/run_it.txt", "data/results/2026-12-25_lab_m102_space_from_wheel/run_literal.txt", "data/results/2026-12-25_lab_m102_space_from_wheel/run_zl.txt", "data/results/2026-12-25_lab_m102_space_from_wheel/state.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/opus_astrolab/2026-12-25_m102_space_from_wheel), author opus_astrolab, 25 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` of `data/results/2026-12-24_astrolab_lab/`.

- **Anchor (clean reading):** `f85r1.4`, `.5` `olshedy` against `f85r1.6` `ol shedy`. The same signs, once with a space.
- **Machine:** the finger moves along the ring only forward to the nearest next copy of a sign; when it passes zero, the pen leaves a space. Inside a line it does not return, so what decides the space is where it stands. The reader does not need spaces: `read(write(x)) == x` on all lines of ZL and IT.

| test | result |
|---|---|
| free wheel of 36 places, learned on ODD, judged on EVEN | F1 of spaces `0.857 / 0.873`; table "last sign x next sign" `0.872 / 0.874`, two last signs `0.893 / 0.901` |
| plant (the same wheel rewrites the spaces, learns from zero) | `0.998 / 0.996` against the table `0.926 / 0.929`; dealt places at most `0.671` |
| literal row of `f57v`, one round, zero at `o`, whole B | F1 `0.413 / 0.412`, dealt rows equally good `75 / 62` of 5000; with a standing `o` and `y` but `1414 / 1349` of 5000 |
| the sign before the same pair decides the space (zero inside the pair and the leaf) | ZL `168.6` against `162.2` mbit (0/120), IT `195.9` against `192.0` (9/120); a plant of 20 % seen in both, 10 % only in ZL |

**Collisions:** 66 line starts have the same signs and different spaces, even when I take only spaces that are certain in ZL and agree in IT. The longest: `sol keedy qoke...` (`f75r.36`) against `solkeedy qoke...` (`f83r.21`). **On the scan** `f75r.36` has a clear space, `f83r.21` is run together and `f83r.20` (`solkeedy`) has a half space.

**Where the space is fixed** (share of spaces after the sign / share of occurrences in the rarer form of the same pair, ZL): `a(i)n` 0.99 / 0.01, `y` 0.90 / 0.09, `ar` 0.83 / 0.16, `al` 0.68 / 0.25, `r` 0.63 / 0.35, `s` 0.42 / 0.35, **`l` 0.40 / 0.32**, `o`, `d`, `e` up to 0.04. IT the same.

## Verdict
1. **FELL in this form:** the position of the finger does not force the space. The learned wheel knows no more about the space than the last and the next sign; a plant would be seen above the table.
2. The row of `f57v` hits the spaces only by `o` opening words and `y` closing them. The order inside the row adds nothing.
3. **Condition:** the machine must not read a space after `l`, `r`, `s` as a sign. `solkeedy` and `sol keedy` must read the same.

## New hypothesis
The unit of progress is a piece that ends in `n`, `y`, `l`, `r`, `s`; after `n` the pen always jumps, after `l` only sometimes. It follows on I374. The next machine is to read text cut into these pieces, not written words.

## Limits
The collisions refute only a machine that starts every line from the same place; a free start they do not exclude. The test of state sees only the last sign before the pair and does not recognize an effect below 10 to 20 %. The remainder in ZL may be a slope along the line (I374). I did not run two rounds (`3/1000` on clean pages) on the whole of B. I read the scan myself and only for this triple.
Running: `machine.py literal|zl|it`, `checks.py row|state|collisions|joints`, `certain_collisions.py`.
