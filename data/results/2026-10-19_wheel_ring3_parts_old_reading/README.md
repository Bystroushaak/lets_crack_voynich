# 2026-10-19 wheel_ring3_parts_old_reading

```toml
name = "wheel_ring3_parts_old_reading"
date = 2026-10-19
datum_zdroj = "git: commit e3111cad, which added the oldest file"
family = ""
what = "What the trace of ring 3 in the word-part gate carries (I138)"
question = "1. Which parts (starts, cores, endings; word_parts.split) make the excess, written by which items of ring 3 (index on the ring, text), and is it a few items or spread over the ring? 2. Does it hold under a second null, in both halves of the pages, in all five forms of the corpus? 3. Are the parts ring 3 covers the parts of the seam (ending of a word -> start of the next, I90)? Prediction (written before the first run) The excess is three to five one-glyph items, the I90 marks `k`, `sh` (= `ch`), `y`, `l`, `o`, `d`, plus the item `aiin`: they give the cores `k`, `ch` and the endings `y`, `l`, `ain` that dominate the tokens. The I137 null loses them because it deals the glyphs of ring 3's lon…"
measure = "word coverage as in I137 (wheel_part_gate.word_coverage): the share of tokens whose every non-empty part is the text of an item of ring 3 (level canon) or of an item or two neighbouring items (level pair). Excess = coverage minus the null mean, z in null standard deviations. Contribution of a part p: the tokens lost when p is taken out of the inventory (words otherwise covered that have p as a part), minus the same loss averaged over the null inventories, as a share of all tokens. Contributions do not add up to the excess exactly (a word needs all its parts); the sum is printed beside it. Knock-out of an item: coverage with the item (and the pairs touching it) left out."
null = "1. I137: the glyph units of ring 3 pooled, shuffled, dealt back with the item lengths (wheel_part_gate.shuffled_rings), NULLS draws. 2. Ring 3 replaced item by item by items of rings 1, 2, 4 of the same length in glyph units (drawn without replacement inside a draw; when a length runs out, the nearest length), NULLS draws: asks whether ring 3 is special or any wheel items of its lengths would do. Added after the first run (null 2 came out far below the real ring, against the prediction): every ring under both nulls, null 2 drawn from the other three rings, to see whether ring 3 is the only one above them. Halves: the pages of the form in their order, alternately into two halves (held out fr…"
control = "a planted ring: ring 3 with its one-unit items replaced by the commonest parts of form B (as many as there are one-unit items). It must stand above both nulls in both halves; that shows the nulls and the halves can see a ring that really carries parts of the book."
script = "scripts/archive/analysis/wheel_ring3_parts.py"
scripts = ["scripts/archive/analysis/wheel_ring3_parts.py"]
commit = "e3111cad"
verdict = "partly"
result = "partly. The trace holds, but it is trivial: it is made by eight one-sign items, seven marks of I90 (`l` 7, `d` 5, `y` 14, `o` 4 and 8, `s` 13, `k` 16, `sh` 22) and the item `aiin` 27; contributions (careful transcription, canon, A / B) `ain` +0.062 / +0.059, `y` +0.044 / +0.020, `l` +0.023 / +0.064, `o` +0.028 / +0.042, `d` +0.040 / +0.011, `s`, `ch`, `k` +0.009 to +0.020, by the pair `ol` (items 8 + 7) +0.065 / +0.015; 90% of the excess in 6 to 8 parts, removing `aiin` brings z down to 0.1 / −0.1, long words of the ring (19 items) carry nothing (each ≤ 0.002). Null 1: A z 1.8 to 2.6, B 1.2 to 1.4 in all five forms and in both halves (the halves differ by ≤ 0.1); null 2: A z 4.5 to 7.2, B 2.5 to 4.2 (the prediction \"it will fall\" did not come out, ring 1 z 0.7 to 1.7, ring 4 z 1.2 to 2.2), but the raw coverage is higher for ring 4 (0.290 / 0.348 against 0.277 / 0.264). Check: the planted ring in A only z 2.2 to 2.9 above null 1 (null 1 is wide), in B 4.0 to 6.5. Seam: no, the cells (ending → start) that ring 3 covers carry A 0.263 of seam information at 0.477 of pairs (z −1.3), B 0.549 at 0.411 (z 0.6); it does not cover the strongest seam cells (`edy`, `eedy`, `ey`, `y` → `qo`), `qo` is not on the ring."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: What the trace of ring 3 in the word-part gate carries (I138)"
facts = []
files = ["wheel_ring3_parts_old_reading_run.txt"]
data_in_git = true
filled = "auto"
```

What the trace of ring 3 in the word-part gate carries (I138)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [wheel_ring3_parts_old_reading_run.txt](wheel_ring3_parts_old_reading_run.txt).
