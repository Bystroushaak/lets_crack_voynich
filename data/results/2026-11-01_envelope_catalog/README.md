# 2026-11-01 envelope_catalog

```toml
name = "envelope_catalog"
date = 2026-11-01
family = ""
what = "Envelope catalogue: every word of f49v, f58r, f85r1 (his reading) and of the text lines of f66r (paper) decomposed into pieces of rings 1–4 of f57v, all decompositions of all variants with the position of every piece; default wheel mode (sh, ch signs of the wheel), bench mode (canon) alongside"
question = "Into which pieces that physically stand on the wheel does every token fall apart, how much does it cost a human (pieces, cuts, cuts of the a family, whole items) and where does every piece stand (ring, place of the ring, item, angle, quadrant)? Which words do not decompose? What of it stands on ring 2 as output and how do the three readings of the bench gallows fare?"
measure = "None: counts of variants and decompositions, distribution of the smallest number of pieces per word, the cheapest decomposition with ring 2 and without it, the cheapest decomposition in every reading of the bench. A data product for finding rules of decomposition, not a measurement."
null = "None, on purpose (a catalogue to be read, no verdict)."
control = "tests/box/wheel/test_envelope.py on real wheel items: ytaipom = yt from yty (r1:21) + ai only as a cut of the a family + p + o + m; daiin the whole item r3:0 and r3:26 and also d + aiin; ain is not on the wheel; in wheel mode sh + sh + dar three whole items and ch only from pchchy, ofchey, soefchees, chedaiin, chety, tchor; every bench cth of the four pages has a decomposition by ligature through tchor or oteeody, cthor = the whole item tchor (r3:21); opener = place 16 of the row (r2:15, 32, 49, 66) and place 8 of ring 4 as a variant, without ring 2 a single opener; no gallows stands after ch / ee; bench mode gives exactly the catalogue of 1 Nov (598 pieces on 1,482 places, 4,300 variants, 408,258 decompositions, fewest pieces 270 / 583 / 244 / 31 / 6 / 1); f only in quadrants 1–2, p only 3–4; pieces compose a variant; every word of the four pages decomposed or listed; no discs."
script = "scripts/analysis/kolo/envelope_catalog.py"
scripts = ["scripts/analysis/kolo/envelope_catalog.py", "scripts/box/wheel/envelope.py"]
commit = "032ad8db"
verdict = "description"
result = "Wheel mode (default): all 1,135 words decompose (1,579 variants, 17,469 decompositions), fewest pieces per word 1 / 2 / 3 / 4 / 5 / 6 for 230 / 492 / 328 / 67 / 15 / 3 words; bench mode (canon) 4,300 variants, 408,258 decompositions, 270 / 583 / 244 / 31 / 6 / 1. Without ring 2 all words still decompose and neither the number of pieces nor of decompositions changes; only 27 words with p are dearer (a cut instead of a whole item; a whole p stands only on the row). Of the 53 words with a bench gallows the cheapest decomposition is reached by the canon for 46, by the ligature (X before ch / ee) for 42, by the opener for 7; the ligature with X after ch / ee goes nowhere."
facts = []
files = ["envelope_catalog_run.txt", "envelope_summary.json", "envelope_locations.tsv", "f49v_envelope.txt", "f58r_envelope.txt", "f85r1_envelope.txt", "f66r_envelope.txt", "bench/envelope_summary.json", "bench/envelope_locations.tsv", "bench/f49v_envelope.txt", "bench/f58r_envelope.txt", "bench/f85r1_envelope.txt", "bench/f66r_envelope.txt"]
data_in_git = true
filled = "by hand (agent envelope, 1 Nov 2026; modes, ring 2 and bench by agent bench, 1 Nov 2026)"
```

**Question.** RemoteFox 1 Nov: "if we take the text as ciphertext, then the tokens that make it up are the envelope of the cleartext"; "from those few folios, all variants … we list every line of text one under another in various variants". The inverse path ([envelope](../../../remotefox/remotefox_analyza_obalka.md)): without Latin and without a program, decompose every token into pieces of the wheel and say where each stands. Later the same night: "they are on the wheel so we will not solve them and they will not be ee" (default wheel mode), "I think wheel 2 is the input, but of course I am not sure about it" (ring 2 only as input as the second setting) and two explanations of the bench gallows, "it would be good to test both" (test: [bench_ligature_opener](../2026-11-01_bench_ligature_opener/README.md)).

**Text source.** f49v, f58r, f85r1: his reading, paragraph text (`box.sources.page`, the column of signs of f49v is locus `L`, left out). f66r: 32 lines of text from his reading on paper of 11 Oct (`box.sources.f66r.lines("paper")`), without both columns; in the readable file, at the first line of each block the column word and its signs.

**Pieces and alphabet.** A piece = a contiguous run of letters of one reading of one item of the output rings (`box.sources.wheel.glyphs`; centre and `dairal` not). Word and item by the same function (`box.wheel.envelope.unit_options`):

- **wheel mode** (default, main folder): `sh` and `ch` are signs of the wheel, each one letter. The bench gallows (`ckh`, `cth`, `cph`, `cfh`) has three readings, marked at the variant: canon (`e` X `e` in the order `tee` / `ete` / `eet`), opener (`c` = the sign of place 16 of the row, on band q1 at 34° an open `c` with a stroke; place 8 of ring 4 at 8° of the same shape as a variant + X; the closing half of the bench is not a piece of the wheel), ligature (X `ee` / X `ch` or `ee` X / `ch` X inside one piece). 306 pieces on 896 places.
- **bench mode** (canon up to 1 Nov, subfolder `bench/`): `ch` = `e e`, bench = `e` + sign + `e`, `sh` = bench with `s`, `r`, `d` or `y`. 598 pieces on 1,482 places; the printout is byte for byte the catalogue of 1 Nov.

In both the `a` family is one sign, a piece boundary inside it is allowed and counts as a cut of the `a` family; `k`/`t`, `f`/`p`, `r`/`s` separately. Place = the own index of the ring from 0; angle and quadrant of the row (zero 308.55°) only as an aid, the rings are not grouped into discs.

**Costs.** Pieces; cuts (a piece stands on the wheel only inside an item); cuts of the `a` family; whole items. Decompositions go from the cheapest: fewest pieces, then fewest cuts, cuts of `a`, most whole ones.

**Result.** See the header; the tables by page, modes, ring 2, readings of benches, the `a` family and `q` are in `envelope_summary.json` (directive `{obalka}`: tables `mody`, `prstenec2`, `lavice` and the view `radek` with the argument `lokus` for one line of the readable file). Ring 2 has only single-sign items and each of its letters stands elsewhere at least as a cut, so without it neither the number of pieces nor the number of decompositions changes; only what is a whole item (`p`) changes.

**Limits.** The readable file shows at most 12 lines per word (readings of benches that take the same places of the wheel in one line "xN readings", the reading of the bench in curly brackets); the full list is in the TSV. In wheel mode every word with a bench has variants that do not decompose (ligature with X after `ch` / `ee`), these are not counted among "variants without a decomposition"; only variants with a letter the wheel does not have (his `_`) are listed. The angle is from the drawn position; what the items of a ring differ in among themselves under a turn is carried only by the place.

**Files.** Main folder = wheel mode, `bench/` = bench mode: `<page>_envelope.tsv` (line = decomposition: locus, word, variant, letters, order, pieces, cuts, cuts `a`, whole, where the word cuts the `a` family, pieces `+`, kinds of pieces `w`/`c`/`a`, reading of the bench; places of the pieces through `envelope_locations.tsv` by piece, column `opener`; outside git, the script builds both modes in about a minute), `<page>_envelope.txt` (readable), `envelope_locations.tsv`, `envelope_summary.json`, `envelope_catalog_run.txt`. Loading for analyses: `box.wheel.envelope.catalog(page, mode, rings)`.
