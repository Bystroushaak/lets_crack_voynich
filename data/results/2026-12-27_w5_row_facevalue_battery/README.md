# Battery test A on the face-value row-sign reading of the wheel alphabet, held-out folios (void: control failed; no language signal)

```toml
date = "2026-12-27"
name = "w5_row_facevalue_battery"
family = ""
what = "Box.battery test A only on the face-value row-sign reading of the canonical wheel alphabet (a word is read as places of the ring-2 row when every unit is a single row sign; every other word is a slip), across 27 MEDIEVAL languages on a pre-registered odd/even held-out folio split."
question = "Does the face-value row-sign reading of the canonical wheel alphabet carry a period-language signal in box.battery test A above the battery null on held-out folios?"
measure = "Per-language stage A log-ratio sum (bits) on each half and z = decrypt.z_against(value, nulls) against 40 dealt-place null draws; planted-Latin and uniform-noise max-z controls; scan size 27 languages x 34 ways x 2 orders = 1836 (primary trigram, 27 languages)."
null = "decrypt.Reading.dealt within each page (places dealt among read words, slips and lengths kept), 40 draws per half, seeds 20261227 (selection) and 20261228 (held-out); secondary chain (40 draws), inside and words nulls (20 draws each)."
control = "Planted held-out Latin in the same page/slip/word-length shape (start 5, direction +1): trigram latin z +64.02 / +60.02, rank 1 of 27, PASS on both halves; bigram latin z +43.52 / +42.05, rank 5 of 27, FAIL; noise 20 uniform readings max z over 27 languages +4.13 (selection, >=3 in 1/20) and +3.41 (held-out, >=3 in 2/20), below 5, PASS."
script = "data/results/2026-12-27_w5_row_facevalue_battery/row_facevalue_battery.py"
verdict = "undecided"
result = "Void (pre-registered control failed: the bigram plant ranked 5 of 27): the cell's stage-A z against dealt places is not discriminating for language (26 of 27 languages z >= 3 on held-out, median +19.50; 25 of 27 against inside), and only 5 of 27 pass against the words null with a different top language (francoitalian +6.59); no language is put above a structure-preserving null by this cell."
facts = []
scripts = ["data/results/2026-12-27_w5_row_facevalue_battery/row_facevalue_battery.py"]
files = ["data/results/2026-12-27_w5_row_facevalue_battery/row_facevalue_battery_run.txt"]
data_in_git = true
```

## What was done

This brick closes one cell of the `box.battery` grid: **stage A only (reference row alphabet, bigram and trigram; no key search, no solver) x face-value row-sign reading x 27 MEDIEVAL languages (primary; 75 bundled languages secondary) x held-out folio split**.

The reading is the simplest face-value baseline of the wheel alphabet: a word is read as places 0..16 of the ring-2 row iff every unit's canonical reading is a single sign of the row (`o->0, l->1, d->2, r->3, x->5, k->6, m->7, f->8, p->8, t->10, s->11, y->14, e->15`, map taken from `box.sources.wheel.row()` and verified equal to `box.battery.stem_runs.row_places()`); every other word is a slip (`None`). Sections are the 207 pages of `box.sources.pages()`. The split is pre-registered (odd 1-based page index = selection half, even = held-out half) and the rule was written to `voynich-ledger/logs/W5.BATTERY.01/preregistration.json` and the brick JSON before the run.

Why this cell was untested: FAKTA/families battery results read wheel-program or reader outputs or word-class chains (I258, I332, I359-I362, I398, I542, `2026-12-04_edit_sequence` chain battery); no result feeds the face-value row-sign-only reading of the canonical wheel alphabet to stage A with a selection/held-out folio split. The nearest facts are the warning that z above `dealt` is also reached by a rigid word interior (`2026-11-24_wordwise_units`, I398) and that raw language ratios are won by small sharp models (I258).

## Reading and controls

- Reading: 207 pages, 35,050 words; read at face value 7,099 words (20.25 %), 24,749 places; the other words are slips.
- Split: selection half 104 pages, 12,732 places; held-out half 103 pages, 12,017 places.
- Plant gate (held-out Latin `decrypt.latin_words`, same shape, fixed transform start 5, direction +1):
  - trigram: selection latin z **+64.02**, rank **1 of 27**, PASS; held-out latin z **+60.02**, rank **1 of 27**, PASS.
  - bigram: selection latin z +43.52, **rank 5 of 27**, FAIL; held-out latin z +42.05, **rank 5 of 27**, FAIL.
- Noise control (20 uniform-noise readings of the same shape, 10 dealt draws each, 27 languages): max z over 27 languages per draw on the selection half median +2.12, max +4.13 (>=3 in 1/20); held-out half median +2.16, max +3.41 (>=3 in 2/20); PASS (no draw reached 5).
- Because the pre-registered control required both orders to pass, **the control gate failed and the primary verdict is `undecided (control failed)`**.

## Primary cell (27 MEDIEVAL, trigram, odd -> even)

- Selection half: max-z language **northitalian**, z **+37.80**, value **-608.69** bits (null median -4384.22); next: catalan +37.39, italianmed +34.92, mhg +34.81, friulian +32.72.
- Held-out half: **northitalian** value **-753.40** bits, null median **-4072.23**, null max **-3940.59**, z **+44.57**, 0/40 null draws >= value (above all 40).
- But **26 of 27 languages** have z >= 3.0 against dealt on the held-out half (min -1.59, median +19.50): the threshold passes almost every language. The pre-registered rule would have printed `yes` for northitalian if the plant gate had required only the trigram order; that is rejected, because the z is the rigid word interior, not a language signal.

## Post-hoc diagnostics (not pre-registered, exploratory)

- Held-out against **inside** null (20 draws): 25/27 languages z >= 3, min -4.99, median +16.58, max +53.53 (northitalian), latin +26.06.
- Held-out against **words** null (20 draws): 5/27 languages z >= 3, min -2.38, median +1.59, max +6.59 (francoitalian), latin -1.97, northitalian +5.28.
- The top language changes with the null and the language set (northitalian vs dealt/inside/27, tibetan vs dealt/75, francoitalian vs words), which is the signature of a language model fitting structure, not of a language behind the text. No language is put above a structure-preserving null by this cell.

## Secondary rows (not the verdict)

- Bigram, 27 languages: selected northitalian (selection z +72.10); held-out z +68.71, value +3217.65 vs null max -1267.06.
- Trigram, 75 languages: selected **tibetan** (selection z +47.13); held-out z +52.45, value -671.03 vs null max -8158.99.
- Mirror split (even -> odd), 27: selected northitalian (selection z +45.56); held-out z +37.37, value -608.69 vs null max -4137.38.
- Chain null on held-out for northitalian: value -753.40, null median -2865.45, null max -2574.68, z +24.12.
- Reading ZL: 207 pages, 7112/35075 read (20.28 %), 24,774 places; selected northitalian; held-out z +58.06, value -765.23 vs null max -3846.05.
- Reading IT: 206 pages, 6651/34491 read (19.28 %), 24,767 places; selected northitalian; held-out z +41.11, value -1011.92 vs null max -4427.47; held-out max z +56.45.
- RS_HOOK strict (words with an ambiguous r/s unit are slips): 207 pages, 5207/35050 read (14.86 %), 19,365 places; selected northitalian; held-out z +36.44, value +446.01 vs null max -2418.09.
- All variants agree on the same picture; none turns the cell into a language test.

## Limits and what would show it was wrong

- Stage A alone on a natural structured reading is not a language test: with `dealt`/`inside` nulls almost every language model is beaten by the word-interior order; a real language claim needs stages B/C/E (key search + dictionary) and a null that holds word interior structure.
- The face-value reading drops 79.75 % of words as slips (only 20.25 % are pure single row-sign strings); a different reading definition (e.g. splitting non-row words into row-sign runs, or a wheel program) is a different cell, not covered here.
- The bigram plant failure (rank 5 of 27 despite z +43.52) shows that on this fragmented shape the raw ratio is won by other sharp models; the pre-registered gate was right to demand both orders and the verdict stays void.
- What would show this was done wrong: place map not from `box.sources.wheel.row()`; L* chosen on the held-out half; same RNG stream for selection and held-out nulls; slips counted as partial words; the plant or noise controls swapped; a reported "yes" from the counterfactual rule above.
- Every number above is in `row_facevalue_battery_run.txt`.

## Reproduce

From the repository root:

```
cd data && PYTHONPATH=../scripts ../.venv/bin/python results/2026-12-27_w5_row_facevalue_battery/row_facevalue_battery.py > results/2026-12-27_w5_row_facevalue_battery/row_facevalue_battery_run.txt
```

(Standard form: `cd data && PYTHONPATH=../scripts uv run --project .. --no-sync python results/2026-12-27_w5_row_facevalue_battery/row_facevalue_battery.py`.) Runtime about 62 s, one core. Output sha256 `dd579adfcfe194721f950ef65017efea60559e68f16bc6b854e81d623cdfa880`; script sha256 `db3caac23f943a6ddfabbeb59655061e59397f228f387bc682e336ba0d9cabf3`.
