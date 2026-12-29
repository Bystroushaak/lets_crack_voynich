# 2026-11-06 word_grammar

```toml
name = "word_grammar"
date = 2026-11-06
what = "Composition of a word by steps (`A:B:Z`): the first letter of a word is copied by one operation, the middle one by a second, the last by a third; operation = a cut of the item under the thread on its own output ring (1, 3, 4). A VM operation, a plant without filler by the same grammar, a check, f58r and f66r on a sample of 96 grammars with a family null; then a wave of the whole list of 4,962 grammars in the pool (w5abz) with a positional and a family null."
question = "Does any grammar `A:B:Z` (input q1–q4, 0–1 common step, A and Z narrowed by an inventory, B from all) read f58r or f66r better than the best grammar of the same family reads a text with the units dealt among the words?"
measure = "dW = words read of the text − of its units dealt among the words (I281); full via `scoring.score_program` (with dV), flat from the flat reading (the best setting per paragraph, without the straightener, ±0.02 from the full)."
null = "Family: the best grammar of the sample on 4 texts with dealt units. Free (`atoms`, units anywhere in the words) and positional (units only within a position in the word: first, middle, last, sole)."
control = "Plants without filler written by the true grammar (2 grammars, favourable and valid draw, clean and with 4 % of scribe errors) against false grammars of the same base; plants written without a grammar; the true grammar mixed among the 96 (family measure), free and positional null. Registration `box.control` at `word_grammar_control.py`."
script = "scripts/bruteforcers/short_programs/word_grammar.py, word_grammar_control.py, word_grammar_family.py"
commit = "a9b4aee5"
verdict = "no in the space: all 4,962 grammars `A:B:Z` with q1–q4 and 0–1 step, roles `first1`/`first2`/`sign`/`item`/`before`/`after` on rings 1, 3, 4; the band \"nothing\" on both pages, above the family null 0 grammars on both, the best grammar reads only 0.24–0.31 words"
result = "Check: the true grammar on a plant dW +0.60 to +0.89 against `atoms`, above all false grammars; in the family of 96 first (+0.82 free, +0.65 positional null; the best null +0.06 / +0.04). The manuscript with the positional null: f58r best +0.040 (nulls up to +0.032), f66r +0.070 (nulls up to +0.038), a different grammar on each page, nothing above +0.2. With the free null the same grammar won on both pages, `q2+opposite+abz1z:first1.r1:sign.r4:after.r4` (+0.18 / +0.31), the positional null knocks it down to +0.02 / +0.05: it was collecting how Voynichese words start and end. The wave (4,962 grammars, positional null): f58r best +0.056 (nulls up to +0.075), f66r +0.115 (nulls up to +0.066, z +5.4), both under the band +0.2; above the family null on both pages 0; the best read 0.24–0.31 of the words, the Latin almost all gaps."
facts = ["I284"]
files = ["word_grammar_control_clean_run.txt", "word_grammar_control_slips_run.txt", "word_grammar_family_plant_run.txt", "word_grammar_family_f58r_run.txt", "word_grammar_family_f66r_run.txt", "word_grammar_family_plant_positional_run.txt", "word_grammar_family_f58r_positional_run.txt", "word_grammar_family_f66r_positional_run.txt", "word_grammar_wave_floor_run.txt"]
data_in_git = true
```

**Hypothesis** (RemoteFox 6 Nov: "the first sign, that forms the first part of the bucket of the ciphertext word, say you copy just one letter from the start. the second say you copy the letter under the thread. the third half of the word"). A word is 2–4 letters, each is copied by a different operation depending on which one in the word it is. The reader sees the word boundaries, so it knows the position. The grammar `A:B:Z`: the first letter A, the middle B, the last Z, a one-letter word A (`abz`) or Z (`abz1z`). Operations: the thread from the sign of the letter on the row to the output ring of the role and from the item it crosses, `item` (the whole), `sign` (the sign under the thread), `first1` / `first2`, `before` (the start up to the thread), `after` (the thread to the end). Without filler: every sign of the word is produced by one of the roles.

**VM operation** (`word_grammar.py`). The role is a VM2 reading register: at the start of a word the choice A / the sole letter, after A and B the choice "the next letter is the last", a word that does not end with the role Z (or a sole letter) does not exist (`FAIL` in the block `word`), a slip closes the word. A book of three role books; the same code reads (Viterbi), the plant writes and the straightener straightens. `reading.py`, `steps.py`, `plant.py` unchanged. A plant: a word of the length of the word of the page in units; A, then B until the piece Z of the letter reaches the length, then Z; a letter whose piece in the role falls into a gap drops out. Tests `tests/bruteforcers/test_word_grammar.py` (round trip up to duplicates, the order of roles, another grammar reads less, a positional dealing).

**Check of the gauge I281** (`word_grammar_control_*_run.txt`, the rule written in advance):

| plant | truth dW / dV against `atoms` | false grammars of the same base dW |
|---|---|---|
| G1 `q1+abz:first1.r3:sign.r1:item.r4` favourable / valid, clean | +0.796 / +6,783, +0.601 / +4,609 | −0.13 to +0.72 / −0.04 to +0.55 |
| G1 valid, 4 % of errors | +0.845 / +7,043 | +0.09 to +0.76 |
| G2 `q2+opposite+abz:before.r3:first2.r4:after.r4` favourable / valid, clean | +0.764 / +7,115, +0.831 / +7,777 | −0.10 to +0.73 / −0.04 to +0.67 |
| G2 valid, 4 % of errors | +0.885 / +8,790 | +0.12 to +0.58 (one dropped) |

The truth reads the most words and has the highest V in all six plants. Nearest are the relatives: a one-letter word as Z instead of A (+0.55 to +0.76) and B and Z swapped at G2 (+0.37 to +0.73). The null `words` is blind for grammars (dW 0 everywhere: it deals only the words read).

**A failed null plant (a limit of the measure, not an error of the tool).** A plant written without a grammar `q2+opposite+thread3+before` is read by G2 at dW +0.257 (rule in advance: no grammar above +0.15). The role A of the grammar G2 is exactly that program, so it reads the one-letter words (140 of 373) and the first letters. The same the other way: on the plant G1 the program without a grammar `q1+thread4+item` (= role Z) reads +0.21. The plant `q1+thread4+item` is read by G1 at +0.003. A grammar with a shared role thus gives +0.2 to +0.45, the whole truth +0.6 to +0.9. Bands for the manuscript (wheel agent, in advance): ≥ +0.6 and above the family null = a candidate for the whole grammar; +0.2 to +0.45 = possibly one role (then the roles alone as programs); under +0.2 nothing.

**Family measure** (`word_grammar_family.py`): 96 grammars drawn from the list of the wave (4,962 after merging identical books; input q1–q4, no common step, `opposite`, `find1`, `find3`, `find4`; A ∈ {`first1` r3, `before` r3, `first1` r1, `sign` r1}, Z ∈ {`item` r4, `after` r4, `sign` r4, `first1` r1}, B from all 18). The statistic = the best flat dW of the sample; the null = the same on 4 texts with dealt units, each against its own dealing. On the plant G1 (valid draw, 4 % of errors) the truth is first: free null +0.823 against the best null +0.062, positional +0.649 against +0.043.

| text | free null: the best grammar, dW, the best of 4 nulls | positional null: the same |
|---|---|---|
| plant G1 | truth +0.823, +0.062 | truth +0.649, +0.043 |
| f58r (373 words) | `q2+opposite+abz1z:first1.r1:sign.r4:after.r4` +0.169 (full +0.177, dV +1,235), +0.040 | `q3+opposite+abz1z:sign.r1:sign.r3:after.r4` +0.040, +0.032 |
| f66r (287 words) | `q2+opposite+abz1z:first1.r1:sign.r4:after.r4` +0.296 (full +0.310, dV +1,246), +0.045 | `q1+abz:before.r3:first2.r1:item.r4` +0.070, +0.038 |

With the free null the same grammar won on both pages (the first letter = the first sign of the item on 1, the middle = the sign under the thread on 4, the last = from the thread to the end of the item on 4). Its roles alone as programs on f66r: A dropped (reads < 50 letters), B −0.038, Z −0.042; on the plant G1 it was second (+0.50). The positional null knocks it down to +0.019 (f58r) and +0.045 (f66r). The free null destroys how words start and end, and a grammar that writes the end of a word by the end of an item of ring 4 and the start by one sign collects that. It is the structure of Voynichese words, not a trace of the wheel. For programs that distinguish the position in the word the correct null is the positional one. Under the positional null the best grammar on the manuscript is different on each page and only by +0.008 / +0.031 above the best of four nulls, deep under +0.2.

**The wave of the whole list** (w5abz, 4,962 grammars, f58r and f66r, flat dW with the positional null, family null from 4 dealt texts; `scripts/bruteforcers/short_programs_wordgrammar.py`, registration `box.control` with the bands in advance, `word_grammar_wave_floor_run.txt`):

| page | the best grammar, dW | median | the best of 4 nulls | the best − the maximal null | words read by the best | band |
|---|---|---|---|---|---|---|
| f58r | `q1+abz:before.r3:sign.r4:item.r4` +0.056 | −0.008 | +0.037 / +0.037 / +0.075 / +0.029 | −0.019 (z +0.6) | 0.29–0.31 | nothing |
| f66r | `q1+abz:before.r3:first2.r3:item.r4` +0.115 | 0.000 | +0.049 / +0.045 / +0.031 / +0.066 | +0.049 (z +5.4) | 0.24–0.28 | nothing |

Above the family null on both pages: 0 grammars. f66r is above the four nulls (z +5.4), but by +0.05 with a trace band from +0.2; one role would give +0.2 to +0.45 (check above). The best grammars of both pages start with `q1+abz:before.r3:…` and end with a role from ring 4: that is the inventory of the starts and ends of words (`step_ops`: starts from ring 3, ends from ring 4), not a reading. Without filler the true grammar must write almost every word; the best read 0.24–0.31, so they fail also on the necessary condition of coverage (I287). The Latin of the best three (the full measure with the free null I281, dW +0.08 to +0.17): f58r `retu et … as … retu`, `fie … s … asin de … tp … mfa asme o`, f66r `neet … net`, `tsi … ti`; almost all gaps.

**Babble of the pages** (neighbouring words the same / differing by a unit): f58r 2 / 18, f66r 3 / 10. The candidate of the free null reads both words at 1 / 2 and 2 / 18 (f58r), 2 / 3 and 3 / 10 (f66r). The Latin of the best unreadable (f66r `ibiide umde uilie taliim ilon ilide taliide talon ilide`); on a plant with a valid draw and scribe errors even the truth is not readable (`ta ta co tq useca to ruei`, as I272), so the Latin rejects nothing here.

**Limits:** a sample of 96 of 4,962 grammars (2 %) and then the whole list, only 0–1 common step before the thread of the role, one thread per role (`thread1/3/4`), cuts only `item`, `sign`, `first1`, `first2`, `before`, `after`; only 4 null texts (the maximum of the family over them is rough); one page per run (a key per page); his reading with `sh` as a bench (reading by the code before T139); the full measure `score_program` has only the free null; the model of scribe errors is ours. The wave of the whole list cost ~28 core-hours.

**Files:** `word_grammar_control_clean_run.txt`, `word_grammar_control_slips_run.txt` (check), `word_grammar_family_{plant,f58r,f66r}_run.txt` (free null), `word_grammar_family_{plant,f58r,f66r}_positional_run.txt` (positional null), `word_grammar_wave_floor_run.txt` (the wave of 4,962 grammars, floor, the Latin of the best three).
