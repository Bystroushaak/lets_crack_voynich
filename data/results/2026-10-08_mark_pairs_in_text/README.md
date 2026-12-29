# 2026-10-08 mark_pairs_in_text

```toml
name = "mark_pairs_in_text"
date = 2026-10-08
datum_zdroj = "git: commit c6788551, which added the oldest file"
family = ""
what = "Is anything happening to the pairs of marks from the wheel in the text of the same scribe?"
question = "Does the text of one scribe do something with the pairs of marks of the wheel of f57v that it does not do with other pairs of glyphs? (RemoteFox, hypothesis 9 of remotefox_analyza_kola.md, 8 Oct 2026)"
measure = "For every ordered pair of glyphs (a, b) that stand FLOOR times and more in the text, 56 numbers: - a next to b inside a word, as the last two glyphs of a word, as the first two glyphs of a word, on the seam (a ends a word, b starts the next one in the line), on the two edges of one word (a first, b last), the first glyphs of two words in a row, the last glyphs of two words in a row, the first glyphs of two lines one under the other, the first and the last glyph of a line; each as log2 of seen against the product of the two margins, in both orders. A pair has a number when EXPECTED are expected or RARE are seen; - inside a word, the seam and the edges again as a difference between a place an…"
null = "A pair is ranked among the pairs of glyphs that are about as common (within FREQ times) and stand at like places of the word (the shares start / inside / end / alone differ by PLACE at most); the rank is a share between 0 and 1. The pairs of the wheel as a group: the mean share (level) and the mean distance of the share from the middle (spread), against the same set of pairs moved onto other glyphs (every glyph of the set replaced by another glyph of the text, the same one in all the pairs), DEALS times. That keeps how the pairs of the set share glyphs. The margins hold what is known: the frequencies of glyphs at the edges of words, the seam, the first word of a line and the first line of a…"
control = "The rules of a set of pairs are planted in the text of hand 1: in a share of the lines (or pages, or first lines of paragraphs) a rule is followed KEPT of the times. Two sets: the pairs of the wheel themselves (would the test see the wheel if its pairs were rules of that strength?) and the wheel moved onto like glyphs (a false wheel). Every measure has its own plant. The plant starts at a fifth of the units; when the measure sees it (the median p of the level or of the spread under SAW), a twentieth is tried, otherwise the whole (half of the pages). Shown: the set on the text as it is, on the planted text, and on the planted text with its words dealt anew among the places (where the measure…"
script = "scripts/archive/analysis/mark_pairs_in_text.py"
scripts = ["scripts/archive/analysis/mark_pairs_in_text.py"]
commit = "c6788551"
verdict = "weak / with reservations"
result = "weak. The text does nothing with the pairs from the wheel that it would not do with other pairs of similar signs, except that both signs stand in words side by side (`ol`, `ok`, `od`, `ar`): level 0.74 to 0.79 for hand 1 (p 0.004 to 0.036), 0.74 to 0.77 for hand 2, whole text 0.68 to 0.76. The written order does not differ from the reversed (p 0.17 to 0.85); the difference of hand 1 against hands 2 and 3 the test does not tell. · I76: Pairs of marks from the wheel of f57v are neighbours inside words in the text, in both orders; whether more for hand 1 the test does not tell; as a substitution, the seam and the clothing they do not stand out (weak) (56 measures × 2 sets (wheel, f66r) × 5 texts × 6 forms, 5,951 cells, 1,288 families; against pairs of similarly frequent signs. Side by side in a word in the written order: level 0.74 to 0.79 for hand 1 (p 0.004 to 0.036), 0.74 to 0.77 for hand 2, 0.70 to 0.75 for hand 3, 0.68 to 0.76 in the whole text; the only measure that holds in six forms; it was named in the prediction, so it is not multiplied (among all 1,288 families it would not survive); against false wheels from similar signs only 0.0 to 0.7 % for hands 1 and 2; written minus reversed order p 0.17 to 0.85 (both review, own count). Hand 1: `ol` 1,970 against 572.1, `ok` 1,169 against 384.5, `od` 886 against 300.8, `ar` 504 against 177.4. Hand 1 minus hand 2: −0.02 to +0.05 (p 0.598 to 0.814; without power: a rule planted in a fifth of the lines of hand 1 gives +0.10, p 0.231). Seam 0.66 to 0.73 (p 0.077 to 0.183). Trace: the groups from f66r stand in for each other in words (substitution anywhere 0.68 to 0.77 in the whole text, hand 3 median p 0.025; not predicted))"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Is anything happening to the pairs of marks from the wheel in the text of the same scribe?; docs/fakta/fakta.toml I76"
facts = ["I76"]
files = ["mark_pairs_in_text_run.txt", "mark_pairs_in_text_run_first.txt"]
data_in_git = true
filled = "auto"
```

Is anything happening to the pairs of marks from the wheel in the text of the same scribe?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [mark_pairs_in_text_run.txt](mark_pairs_in_text_run.txt), [mark_pairs_in_text_run_first.txt](mark_pairs_in_text_run_first.txt).
