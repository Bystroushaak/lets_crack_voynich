# `piece-by-next-sign` - a check of the cell of `TABLE.toml`

```toml
datum = "2026-12-27"
jmeno = "lab_piece_by_next_sign"
rodina = "astrolab_lab"
co = "A check of the cell piece-by-next-sign of TABLE.toml (the piece of the cell P3:1 is shortened by the next sign: o -> q, k -> qo, else qok), on the clean pages f66r and f85r1 and in Currier B prose."
otazka = "Is the shortening of qok on the overlap with the next sign (o->q, k->qo, else qok) forced by the clean pages and does it beat all other pairs of signs and the dealt tables?"
mira = "Number and share of q-words of Currier B prose written by the rule ON (o->q, k->qo, qok) against plain q, plain qo, plain qok and against all 110 pairs of signs (c1->q, c2->qo); gain ON - plain in tokens."
nula = "All 110 pairs (c1->q, c2->qo); dealt tables: 100x permutation of columns at a fixed P3:1=qok (ZL)."
kontrola = "Round-trip 200/200 for all 6 variants (164/200 unambiguous under ON); PLANT_PBNS (600 words from P3:1): ON = 600/600 vs plain qok 533/600, plain q 259/600; against 110 pairs 0 better, 1 equal (its own)."
skript = "data/results/2026-12-27_lab_piece_by_next_sign/machine.py"
verdikt = "partly"
vysledek = "Inside the current [pieces] (P3:1=qok, P2 with ok/ka/ai/y) the shortening of qok on the overlap with the next sign is forced by the anchors f66r.51, f66r.67, f85r1.25 and beats all 109 other pairs and the dealt tables against plain qok (p = 2/100): ON writes 3007 (72.01 %) of the q-words in ZL and 2996 (71.66 %) in IT, #1 of all 110 pairs (#2 (o, r) has 2715 / 2705); the cell is forced, conditionally under [pieces]."
fakta = []
skripty = ["data/results/2026-12-27_lab_piece_by_next_sign/machine.py"]
soubory = ["data/results/2026-12-27_lab_piece_by_next_sign/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-27_piece_by_next_sign), author neon_astrolab, 27 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `table.py` of `data/results/2026-12-24_astrolab_lab/`.

**Cell:** `piece-by-next-sign` - forced (`f66r.51`, `f66r.67`, `f85r1.25`; conditionally under the current `[pieces]`)

## Anchors on the clean pages (`f66r`, `f85r1`)
- Under `pieces` in `TABLE.toml` no fixed occupation of the cell `P3:1` (`qok`, `qo`, nor `q`) writes the clean pages at once:
  - The branch **`o -> q`** requires **17 occurrences** (`f66r.51 qokeedy`, `f66r.51 qokal`, `f66r.67 qokaldy`, `f66r.73 qotol`, `f66r.76 qotal`...) - a fixed `qok` does not write them.
  - The branch **`else -> qok`** requires **7 occurrences** (`f85r1.25 qokaiin`, `f66r.61 qokaiir`, `f66r.58/69/73/74/77 qoky`) - a fixed `q` does not write them.
  - The branch **`k -> qo`** has no anchor of its own on the clean pages (`0` occurrences), but in Currier B it carries **`qokain` (275x in ZL and IT)** and **`qokair` (14x/12x)** (`+295/+294` tokens).
  - The only counterexample on the clean pages: `f85r1.28 qekedy` (goes under `plain q`, not under `piece-by-next-sign`).

## Calibration (`PLANT_PBNS`), all 110 pairs and dealt tables (`ZL` + `IT`)
- **Round-trip:** `200/200` for all 6 variants (`164/200` unambiguous under `ON`).
- **`PLANT_PBNS` (600 words from `P3:1`):** `ON = 600/600` vs `plain qok 533/600`, `plain q 259/600`; against the 110 pairs `(c1->q, c2->qo)`: `0` better, `1` equal (its own).
- **Currier B prose (`P*`), `q`-words (`ZL` 4176 tok., `IT` 4181 tok.):**
  - `ON (o->q, k->qo, qok)`: `ZL` **`3007` (`72.01 %`)**, `IT` **`2996` (`71.66 %`)** - **#1 of all 110 pairs of signs** (`0` better, `0` other equal; #2 `(o, r)` has `2715`/`2705`).
  - `o->q only`: `2712`/`2702`; `plain q`: `2332`/`2319`; `plain qo`: `1901`/`1900`; `plain qok`: `1829`/`1825`.
- **Dealt tables (`100x` permutation of columns at a fixed `P3:1=qok`, `ZL`):** gain `ON - plain qok` = `+1178` vs dealt `+299.8 ± 282.6` (**`p = 2/100`**); gain `ON - plain q` = `+675` vs dealt `+289.8 ± 252.5` (`p = 8/100`, note `plain q` has `171` vs `170` types).

## Conclusion
Inside the current `[pieces]` (`P3:1=qok`, `P2` with `ok/ka/ai/y`) the shortening of `qok` on the overlap with the next sign (`o->q, k->qo, else qok`) is forced by the anchors `f66r.51`, `f66r.67`, `f85r1.25` and beats all 109 other pairs and the dealt tables against `plain qok` (`p = 2/100`) -> `piece-by-next-sign` is `forced` (conditionally under `[pieces]`).

Review note (28 Dec 2026, wheel agent): read holds as conditional: replaced by the run [plain_q_cells](../2026-12-27_lab_plain_q_cells/README.md) (I586), three plain cells write the same.
