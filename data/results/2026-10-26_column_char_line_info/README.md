# 2026-10-26 column_char_line_info

```toml
name = "column_char_line_info"
date = 2026-10-26
datum_zdroj = "git: commit b6144143, which added the oldest file"
family = ""
what = "Sign before the line as a setting, and labels from the start line (I210)"
question = "FAKTA A23: the extra glyph in front of a line (508 in 174 paragraphs, hands 1 2 3) goes with the first glyph of the word behind it, 0.447 bit against 0.039 shuffled. An ordinary seam explains that. If the glyph is the setting of the wheel for the line, it must tell something about the words of the whole line; if it is a word of the text (or the seam), the information ends with the first word (words do not follow each other, F1)."
measure = "I(glyph; X) in bits with the Miller-Madow correction, X a feature of a word of the line from the second word on, pairs (glyph of the line, feature of word k) pooled over the words. \"Given the first word\" is carried by null (3), which keeps what the glyph says about the first word: the measure I(glyph; X | C) itself, with C the class of the first word, sits 9 sd BELOW null (1) on the manuscript and loses a planted setting of strength 0.20 (test run: a permutation cuts glyph <-> C and that changes the bias of the sparse cells, 43 classes x 5 glyphs), so it is printed once and not used. Features, fixed before the run: first the first unit of word 2 (only k = 2) front the front frame of words 2…"
null = "The glyphs permuted among the lines and the features left where they are, NULL_DRAWS times each: (1) among the lines of the same page (the main null: keeps page and hand, cuts glyph <-> line), (2) among the lines of the same hand across pages, (3) among the lines of the same hand with the same class C (keeps what the glyph says about the first word: the excess over it is what the glyph says beyond the first word), (4) among the lines of the same page with the same last unit of the first word (holds the seam and the colour of the page at once; added after the review of 26 Oct 2026, own random generator). Verdict per set: p = (1 + nulls >= real) / (1 + draws)."
control = "A planted setting in the real text: every glyph value has a target front frame (or a target core), drawn from the eight commonest; in a marked line every word from the second on is, with probability STRENGTH, replaced by a word of the same set whose front frame (core) is the target; the glyph that drives it is a random one in PLANT_NOISE of the lines. Measured with the same code against nulls (1) and (3)."
script = "scripts/analysis/f66r/column_char_line_info.py"
scripts = ["scripts/analysis/f66r/column_char_line_info.py"]
commit = "b6144143"
verdict = "with reservations"
result = "the sign before the line is indistinguishable behind the seam, with a hint at the first unit of the 2nd word (+3.2 sd); it does not support labels from the start line, weak. Frames of the 2nd word and from the 3rd word on nothing. Under null (4) page × last unit of the first word (holds the seam and the page): S +0.055 bit, +3.5 sd, p 0.002; S3 +1.4 sd, p 0.089; the excess is carried only by the first unit of the 2nd word (+0.042 bit, +3.2 sd), the front frame of the 2nd word dropped from +3.5 sd (page null) to +1.2, the rest of the profile ≤ +1.6. The check against null (4) passed (power 0.10 front frame S +4.5, S3 +3.0; core S +3.4, S3 +3.5; power 0.05 S3 +2.8 / +1.9). Under weaker nulls: S +5.1 sd (page), +3.9 sd (hand × class of the first word). Open: the hint is explained most cheaply by the path sign → beginning of the 1st word (A23, 0.45 bit) → beginning of the 2nd word (babble, 17 to 21 % of near neighbouring pairs), which the null page × last unit does not hold; the null page × first × last unit would close it, but with 508 lines it would move almost nothing; the flat rest (+1 to +1.6) is not to be read. A wave 1 machine with the setting from the sign must not give more: if it colours the whole line, the sign is not its setting, or the text drives the step. f66r (32 lines, plant 0.20 not found) and f49v (26 lines) are themselves below the resolution. Labels: does not support, weak; share of `l d r k t` after `o` for labels 0.765, words in `o` in mid-line 0.767, null 0.838 ± 0.014 (lies above both). · I210: Extra sign before the line (A23): indistinguishable behind the seam, with a hint at the first unit of the 2nd word (+3.2 sd); f66r and f49v themselves below the resolution. Open: the hint is explained most cheaply expl…"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Sign before the line as a setting, and labels from the start line (I210); docs/fakta/fakta.toml I210"
facts = ["I210"]
files = ["column_char_line_info_run.txt"]
data_in_git = true
filled = "auto"
```

Sign before the line as a setting, and labels from the start line (I210)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [column_char_line_info_run.txt](column_char_line_info_run.txt).
