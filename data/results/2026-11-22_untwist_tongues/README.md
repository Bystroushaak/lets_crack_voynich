# 2026-11-22 untwist_tongues

```toml
name = "untwist_tongues"
date = 2026-11-23
what = "Rules of the rotating wheel with a visible turn and word cuts read again with a stronger search (letter triples) and in the 27 medieval languages of the battery (a family for the pool)"
question = "untwist_sweep evaluated the reading by pairs of Latin letters: a third of the pieces were not judged and the deciding step was Latin only. Does the text fall out of the manuscript when the search scores by triples and the language is any of the battery's 27 languages?"
measure = "As untwist_sweep (place in the row = row of the symbol − turn, the row of each symbol is searched), score by letter triples of the piece's language + homophone channel, half of the starts climb first by pairs. What stands at least 0.15 bit per symbol above the better of the two nulls, and the first piece of each part always, goes through the battery of tests (letters as places in the alphabet order, so that test A can determine the language) and what the search read is stored."
null = "Words of each line in a different order, twice; in the candidate check six times, plus words dealt only among places with the same turn."
control = "Each piece has its own text of its language on the row in a secret random order (Latin and enhg text outside the models, the other languages texts that the models saw); pieces with at least 0.9 letters back are judged. The first piece of a part goes with planted text all the way through. A verification run of Latin and Italian on all machines gave the same numbers. tests/analysis/test_untwist.py, test_untwist_tongues.py"
script = "scripts/analysis/slovo/untwist_tongues.py"
commit = "see git log"
verdict = "no: in none of the 27 languages does any rule or cut give text from the manuscript; pieces that came out in the pool 0.25 to 0.35 bit per symbol above their nulls do not stand above the nulls when repeated with six nulls (the score of the text itself differs between search runs by up to 0.4) and read a mixture of letters"
result = "73,276 pieces, 1,275 core-hours; planted text back for 21,760 of 33,652 Latin ones and for 433 to 1,099 of 1,524 in the other languages; above the 0.15 threshold in Latin 83 pieces, elsewhere 0 to 15, at most +0.353; check of the four highest: text inside the range of the nulls for all."
facts = ["I360"]
files = ["untwist_tongues_run.txt", "candidates_run.txt", "probe_run.txt", "probe.json"]
data_in_git = true
filled = "by hand (write-up, 23 Nov 2026)"
```

**Question.** RemoteFox on 22 Nov 2026 (wheel agent's chat): "ok, if you have any ideas, coordinate with the others and put it into the pool". Two ideas of the agent: letter triples instead of pairs as the measure of the search, and languages other than Latin.

**Verdict: ne.** Eight pages (four of his readings, four ZL), 1,451 parts.

| language | pieces | planted text back | text above the better null: median | maximum | pieces above 0.15 |
|---|---|---|---|---|---|
| Latin | 33,652 | 21,760 | +0.004 | +0.290 | 83 |
| Italian | 1,524 | 1,062 | +0.005 | +0.306 | 11 |
| Venetian | 1,524 | 1,068 | +0.005 | +0.288 | 10 |
| Sicilian | 1,524 | 1,056 | +0.002 | +0.327 | 9 |
| Occitan | 1,524 | 1,020 | −0.001 | +0.299 | 9 |
| Catalan | 1,524 | 959 | −0.003 | +0.218 | 5 |
| Castilian | 1,524 | 1,052 | +0.008 | +0.238 | 12 |
| Navarrese | 1,524 | 1,042 | +0.005 | +0.353 | 14 |
| Old French | 1,524 | 1,025 | +0.003 | +0.267 | 12 |
| Middle High German | 1,524 | 888 | −0.000 | +0.221 | 5 |
| Early New High German | 1,524 | 724 | −0.005 | +0.154 | 2 |
| Middle Low German | 1,524 | 1,081 | +0.004 | +0.219 | 15 |
| Middle Dutch | 1,524 | 1,099 | +0.001 | +0.230 | 10 |

The other 14 languages (Italian dialects, Sardinian, Friulian, Romansh, Aragonese, Leonese, Portuguese, Middle French) are in `untwist_tongues_run.txt`; none differs.

- **The text did not fall out in any language.** The pieces above the threshold read a mix of letters ("bath mh hg cgff mggh dm hd gmod…", "itet en im aetu enls ua li suth…"); the planted texts are read and test A determines their language (Latin from +17).
- **The highest pieces are search noise** (`candidates_run.txt`). Almost all have the same shape: cut `front,ending`, two discs with a step per word, the steps often complement each other to 17, and they come out in all languages. Repeated with six nulls: `front,ending one.sum.page.11@a+one.sum.page.6@b` (Navarrese; in the pool text −6.378 against nulls −6.731 and −6.739) gives text −6.758, line words in a different order −6.754 to −6.425, words dealt only among places with the same turn −6.644 to −6.430; planted text −5.624 (letters 1.000). The same for Latin (text −6.362, nulls −6.639 to −6.359), Venetian and for `high,end q.sum…`. So the score of the text differs by up to 0.4 bit per symbol between two runs of the same search: on the manuscript the search does not converge for these pieces, and the highest of tens of thousands of pieces is just the luckiest draw. The agent's hypothesis "the rule captures the position of the word in the line" was not confirmed: a null that keeps the position comes out the same as one that does not.
- **What the triples fixed:** cuts without a rule come back (10 of 10 basic ones, 71 of 106 `reader_sweep` schemes; in `untwist_sweep` 0 of 106).
- **What they did not fix:** rules whose turn takes few positions (`*.last`: gallows, last sign, ending on the `y` of the preceding word): planted text back for a fifth (`core` 210 of 1,040); two-symbol rules with those properties likewise. That is why 21,760 pieces are judged in Latin, almost as last time (21,466).

**Limits.**
- The threshold of 0.15 above the better of the two nulls is too low against the search noise on the manuscript; a candidate may be taken seriously only after a repeat with more nulls and with a different search seed.
- The solver and the dictionary of the battery are Latin; for other languages the score against the nulls, test A and the read text decide.
- The other languages got only cuts without a rule, `state_sweep` rules on `core` and two discs with a step on `front,ending`.
- Autokey on the plaintext letter is not covered; four of the eight pages are ZL; 17 classes `latin17` for every language.

**Commands** (from `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/untwist.py control --scheme front,ending --rule none --triples --language italian
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/untwist_tongues.py summary checkpoints/untwist_tongues_*.json
```
