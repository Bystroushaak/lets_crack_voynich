# 2026-10-26 abbreviation_law_a_glyphs

```toml
name = "abbreviation_law_a_glyphs"
date = 2026-10-26
datum_zdroj = "git: commit c3b7e8c8, which added the oldest file"
family = ""
what = "Abbreviation law on the manuscript (I207)"
question = "Does frequency buy shortness in the manuscript (the law of abbreviation)? A code book with code words of a fixed shape gives the common words no shorter spelling; a language and every letter or syllable substitution of it does. codeword_grammar (7d74e12f): code words assigned by Zipf to the shortest come out short (2.8 to 3.4 units) with an independent frame; the hands write 4.3 to 4.5 units and choose the front and the back frame together."
measure = "not written"
null = "not written"
control = "POS every Latin text in letters has rho below its null (z < -3): the measure sees a law of abbreviation. NEG the null's mean rho is within 0.01 of 0 on every text: a length independent of the count gives 0."
script = "scripts/analysis/slovo/abbreviation_law.py"
scripts = ["scripts/analysis/slovo/abbreviation_law.py"]
commit = "c3b7e8c8"
verdict = "holds"
result = "holds, the prediction voynich-24 not met; this does not speak for a language. The manuscript has the abbreviation law like Latin: ρ of the hands −0.308 / −0.244 / −0.273 (z −16.1 / −10.7 / −13.6), Latin in letters −0.277 [−0.366 −0.175], in syllables −0.256 [−0.337 −0.140], italianmed −0.257 / −0.244. Frequent words are short and without a back frame (`daiin` and `ol` of 2 units each, `aiin` 1), rare ones long with a full frame (decile 1: 0.000 / 0.167 / 0.310; decile 10: 0.49 to 0.56). Without hapaxes the abbreviation is weaker (hands −0.18 to −0.20 against Latin −0.23 to −0.42); sd / mean of length 0.44 to 0.45 against Latin 0.49 [0.38 0.55]. With the family `a` by glyphs (`--a-glyphs`, `aiin` = 4, `daiin` 5) ρ strengthens to −0.335 / −0.294 / −0.334, without hapaxes −0.230 / −0.231 / −0.217 (at the edge of Latin): the abbreviation law is a property of the text, not of the canon. · I207: The manuscript has the abbreviation law like Latin, like a substitution of Latin and like generators without content: ρ(log frequency, length) −0.24 to −0.31, Latin −0.18 to −0.37, substitution of Latin (garbled) −0.29, unit bigram −0.42, dealt units of the plant −0.35. The law is given by every product generator (short strings are more probable, hence frequent words are short); it rules out only a code where the length of the code word is unrelated to frequency (fixed shape), it does not speak for a language. What the manuscript shares with a language and not with the monkey is the shape of the length distribution: sd / mean of token length of the hands 0.44 / 0.44 / 0.45, Latin 0.49 [0.38 0.55], unit bigram 0.82 [0.81 0.83]; dealt units inherit the length (0.48 = base). With the family `a` by glyphs the abbreviation strengthens, a property of the tex…"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Abbreviation law on the manuscript (I207); docs/fakta/fakta.toml I207"
facts = ["I207"]
files = ["abbreviation_law_a_glyphs_run.txt"]
data_in_git = true
filled = "auto"
```

Abbreviation law on the manuscript (I207)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [abbreviation_law_a_glyphs_run.txt](abbreviation_law_a_glyphs_run.txt).
