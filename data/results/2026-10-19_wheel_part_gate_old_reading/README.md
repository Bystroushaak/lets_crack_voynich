# 2026-10-19 wheel_part_gate_old_reading

```toml
name = "wheel_part_gate_old_reading"
date = 2026-10-19
datum_zdroj = "git: commit e3111cad, which added the oldest file"
family = ""
what = "Word parts from the items of the wheel: the wheel does not write more than a shuffled wheel (I137)"
question = "every word of the manuscript is cut by word_parts.split into start (prefix), core and ending. For every bin (starts, cores, endings), for every ring and the whole wheel: what share of the types and of the tokens of the bin is the text of some item, at three levels: exact the part equals the text of an item, the free variants merged on both sides (corpus `merged`: t = k, f = p, sh = ch, cth = ckh, cfh = cph, i runs = i, so ain = aiin) canon the same after the canon of the alphabet (canon_alphabet.to_wheel: ch = e e, bench gallows = k e e, g = m, bare c, h, I = e, j = d, b = i n, u = a n), as kostra / fingerprints use it pair canon, or the concatenation of two neighbouring items of one ring (…"
measure = "word coverage: the share of the tokens of the manuscript whose every non-empty part is in the inventory of the level (per ring all three parts from that ring; wheel = any ring per part). That is the upper bound of what a machine with this unit can write of the book. Also printed: the share of tokens with all three parts non-empty, and the cores the wheel does not hold, by tokens."
null = "the same wheel with the glyph units of every ring pooled, shuffled and dealt back into its items with their lengths (units: a-family groups ain / air / ar / al / am whole, bench gallows, ch, sh, i runs, numbered signs, else one glyph), NULLS draws. Chosen over shuffling the glyphs inside each item: the wheel's items are mostly one to three glyphs, and a shuffle inside such an item leaves it as it was or only reverses it, so the null would equal the wheel on exactly the short parts that dominate the tokens. Pooling per ring keeps the ring's glyph frequencies and its distribution of item lengths and asks only whether the particular strings of the items matter."
control = "a plant: the manuscript's own parts re-enciphered by a machine that uses exactly this unit (every type of start, core and ending of the book -> one random item of the wheel, starts only to items that word_parts reads as a prefix, endings to items it reads as an ending, cores to items that split back as the core whatever start and ending stand around them; the pair plant takes its cores from pairs of neighbouring items). The plant goes through the same split and the same inventories and must give coverage 1; with NOISE of its glyphs replaced by random glyphs of the wheel it shows how fast a true plant drops."
script = "scripts/archive/analysis/wheel_part_gate.py"
scripts = ["scripts/archive/analysis/wheel_part_gate.py"]
commit = "e3111cad"
verdict = "no"
result = "no. The whole wheel covers words A 0.334 / 0.336 / 0.485 (exact / canon / pairs) at null 0.359 / 0.365 / 0.523 (±0.05 to 0.08), B 0.363 / 0.363 / 0.433 at null 0.402 / 0.406 / 0.477, that is under the null; check 1.000, with 5% noised glyphs 0.857 to 0.910. By bins (wheel, canon): starts 4 of 6 types (`q`, `qo` missing), tokens 0.812 A / 0.673 B; cores types 0.032 / 0.026, tokens 0.431 / 0.601 only thanks to the one-sign `k`, `ch`=`sh` (null 0.448 / 0.615); endings types 0.333, tokens 0.512 / 0.527 (pairs 0.880 / 0.689); the wheel does not carry `kee` (`ckh`, `kch`; 1,206 A, 951 B), `eeo`, `eee`, `pee`, `ke`, `eekee`, endings `edy`, `eey`, `ey`. The only ring above the null is 3 (A 0.277 against 0.151, z 2.2; pairs 0.345, z 2.8; B z 1.6), weak."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Word parts from the items of the wheel: the wheel does not write more than a shuffled wheel (I137)"
facts = []
files = ["wheel_part_gate_old_reading_run.txt"]
data_in_git = true
filled = "auto"
```

Word parts from the items of the wheel: the wheel does not write more than a shuffled wheel (I137)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [wheel_part_gate_old_reading_run.txt](wheel_part_gate_old_reading_run.txt).
