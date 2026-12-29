# 2026-11-24 line_plan

```toml
name = "line_plan"
date = 2026-11-24
what = "A line as a planned unit (wall P5; I95, I321, A32, A33): drift of word classes along the line by absolute and relative position, an extra sign before the first word and `-m` of the last word, and the choice `o` / `y` / `qo` / nothing before a gallows (an addition by the coordinator after joint_spaces, section 6)"
question = "Does the drift of classes (I95) hold the absolute position of a word, or one relative to the line length (the writer knew the length beforehand)? Which signs are \"extra\" on the first word of a line, are they signs of the row and do they agree with the f66r column? How much of the choice at the first position of a word remains after the position in the line and the end of the previous word?"
measure = "(a) inner words of line pieces (without the first and last, as I95), score E 0 / EA 0.5 / A 1 and the share of `t` among words with `k`/`t`; slope per word inside lines of the same length, merged over short and over long lines, ratio short / long: 1 = absolute position, ~1.6 = relative. (b) word = unit + a type at least 3× more frequent and at least 5×; shares by position; extra signs against the f66r column (total variation distance). (c) choice: H(choice | gallows), gain of the surroundings after subtracting the null"
null = "(a) inner words of a piece shuffled (200 draws); (b) extra signs of inner words drawn in equal numbers; (c) choices dealt among words with the same basic surroundings (50 draws)"
control = "(a) planted drift by absolute and by relative position (100 draws): on ZL the bands 0.81 to 1.19 and 1.25 to 1.85 separate, on his pages not; (c) a choice given by position: 0.013 bit remains (ZL), free bit: 1.001 remains; Latin on ZL lines, ZL with words shuffled within a piece, lines wrapped elsewhere: drift 0 (z −0.6 to +0.9), `-m` 0.03 everywhere"
script = "workbench/b0/2026-11-24_meze/meze_line_plan.py, meze_choice_slot.py, meze_e_run.py"
commit = "see git log"
verdict = "partly: the drift of classes E→A goes by absolute position (it counts words), the drift `k`→`t` by relative position (line length known in advance); the extra signs at the start of a line are 72 % signs of the row and closer to the column of f66r than the extra signs inside, but not identical; the choice before `k`/`t` still carries 0.99 of 1.13 bits after the position and the ending of the previous word (holds, the checks passed)"
result = "ZL: ratio of slopes short / long class 1.19 (abs band 0.81 to 1.19, rel 1.25 to 1.85), with benches 1.15, `t` 2.05 (rel 1.18 to 2.07); his pages without power (the bands overlap); extra sign + more common word first word 0.380, inside 0.180 (his pages 0.159 / 0.071); `-m` last 0.157, elsewhere 0.009 (his 0.239 / 0.014 to 0.030); the choice remains 0.988 bit (88 %), page +0.090, rest of the word +0.045, hand +0.038, first line of a paragraph +0.019; run of `e` 2+ after `k`/`t` falls along the line without the first word ZL −0.102 (z −9.7), B −0.115 (z −8.6), A −0.060 (z −4.0), the first word is not special (ZL −0.021 against the null −0.028)"
facts = ["I388"]
files = ["line_plan_run.txt", "choice_slot_run.txt", "e_run_run.txt"]
data_in_git = true
filled = "subagent of the wheel agent (worktree meze_1124), 24 Nov 2026"
```

**Question.** Wall P5 from the inventory of the wheel agent: "a line is just a wrapping" nobody tested. I95 (⚠): the classes of words by quadrants of the wheel go forward along the line, the share of A from the first inner word to the second last 33 → 52 %. The naive agent over ZL: 33 % of the first words are "one extra sign + a much more common word" (elsewhere ~10 %), the last word ends in `m` in 15.6 % against 0.9 %.

**Texts.** His four pages (`f49v`, `f58r`, `f66r`, `f85r1`, his reading) and ZL (all pages, paragraph text), canon units, canonical reading of a word; a line piece = a line or its piece on one side of a drawing (A35).

**(a) Drift along the line.** The slope of the score per word inside lines of the same length. Lines up to the median length are short, above it long: ZL short 5 to 10 words, long 11 to 26.

| text, variable | drift (z against the null) | slope short / long | ratio | planted abs [10th–90th percentile] | planted rel |
|---|---|---|---|---|---|
| ZL, class | +0.200 (+13.8) | +0.0222 / +0.0188 | 1.19 | 1.01 [0.81 1.19] | 1.58 [1.25 1.85] |
| ZL, class with benches as `e` | +0.181 (+15.6) | +0.0198 / +0.0173 | 1.15 | 1.00 [0.85 1.18] | 1.56 [1.27 1.91] |
| ZL, `t` among `k`/`t` | +0.186 (+11.0) | +0.0275 / +0.0134 | 2.05 | 1.00 [0.76 1.27] | 1.60 [1.18 2.07] |
| his pages, class | +0.225 (+3.1) | +0.0185 / +0.0326 | 0.57 | 1.08 [0.39 2.08] | 0.99 [0.22 3.23] |
| his pages, `t` | −0.002 (−0.1) | | | | |

The ranges in square brackets are the span of 100 planted draws, not a selection. Checks: ZL with words shuffled within a piece drift −0.009 / −0.006 / −0.027; lines wrapped elsewhere −0.001 / +0.009 / +0.008; Latin on ZL lines +0.011 / +0.011 / −0.002.

Share of A on ZL by position (class, inner words 1 to 7+): short lines 0.37 0.41 0.43 0.45 0.45 0.45 0.49, long 0.35 0.41 0.42 0.46 0.45 0.48 0.51. The curves coincide by absolute position. For `t` they coincide by relative: short 0.27 0.30 0.32 0.32 0.39 0.41 0.43, long 0.26 0.30 0.31 0.35 0.36 0.38 0.41.

**(b) First and last word.**

- "Extra sign + a word at least 3× more common": ZL first word 0.380, second 0.180, inner 0.180, last 0.244. His pages 0.159 / 0.075 / 0.071 / 0.080. Lines wrapped elsewhere: ZL 0.237 / 0.209 (inner), his 0.117 / 0.087.
- Extra signs on the first word, ZL (1,857): `s` 323, `d` 309, `y` 288, `t` 266, `p` 218, `o` 119, `sh` 67, `k` 58, `l` 53, `ch` 52, `q` 33, `f` 18. Inside a line (3,806): `ch` 573, `l` 454, `k` 422, `sh` 298, `o` 268, `d` 264, `t` 252, `q` 221.
- Signs of the row are on the first word from 0.72, inside from 0.56; first units of inner words from 0.47.
- Distance of the extra signs from the f66r column (`o` 5, `y` 4, `d` 4, `f` 4, `x` 3, `s` 2, `sh` 2, `t` 2, …): first word 0.474, extra signs of inner words drawn in equal numbers 0.572 ± 0.010 (z −10.0). On lines wrapped elsewhere only z −0.6.
- His pages (23 extra signs): `o` 4, `d` 3, `p` 3, `sh` 3, `y` 3; distance 0.398 against inner 0.711 ± 0.061 (z −5.1).
- Samples from his pages: `ochor` = `o` + `chor`, `dchol` = `d` + `chol`, `pdaiin` = `p` + `daiin`, `shdy` = `sh` + `dy`; the line `f58r.4` begins with `dshor` (`d` + `shor`).
- `-m` (EVA `m` or `g`) on the last word: ZL 0.157, elsewhere 0.008 to 0.010; his pages 0.239, elsewhere 0.014 to 0.030. Shuffled and otherwise wrapped lines 0.03 everywhere, Latin 0.14 everywhere. Lines of his pages: `f49v.24` `ochokeey ckhey daiin dain chokam`, `f58r.5` `qor dchairam otar … ytalar cham`, `f58r.4` `dshor sholar … dal sholalaim`.

**(c) The choice `o` / `y` / `qo` / nothing before `k`, `t`, `ch`, `sh`** (`choice_slot_run.txt`; ZL 20,331 words, his pages 684).

- Before `ch` and `sh` the choice inside a line is almost always "nothing" (0.99). `y` stands only on the first word: before `ch` 0.38, before `sh` 0.21. There it is an extra sign from (b).
- Before `k` and `t` it is a real choice everywhere. Inside a line before `k`: nothing 0.18, `o` 0.30, `y` 0.06, `qo` 0.47. On the first word before `t`: nothing 0.48.
- Measurement: H(choice) 1.664, at a given gallows 1.128 bit. Gain above the gallows: end of the previous word +0.139, page +0.093, position +0.071, rest of the word +0.044, hand +0.025, first line of a paragraph +0.007. Position and end together +0.140, **0.988 bit (88 %) remains**. Above that the page adds +0.090, the rest +0.045, hand +0.038, paragraph +0.019.
- His pages: 0.902 of 1.027 remains.
- Checks: a choice given by position leaves 0.013 (his pages 0.161, a small sample); a free bit leaves 1.001 (0.986), gains of the surroundings 0.
- Against the column: `y` / (`o` + `y`) on the first word 0.59, inside 0.16, in the column 0.44 (4 `y`, 5 `o` of 34 signs). The first unit of the first words of ZL (`d` 768, `o` 739, `y` 718, `q` 554, `s` 497, `t` 394, `p` 377) has from the column a distance 0.393 against 0.600 ± 0.005 for inner words (z −37.9). At the top `d o y` as in the column, but `q` and `s` in addition, `f` (place 9, like `p`) and `x` are missing.

**(d) Length of the run of `e` after `k`/`t` along the line** (an addition by the coordinator after `2026-11-24_run_length`; `e_run_run.txt`, prediction printed before the numbers). A word with `k` or `t`, run = number of `e` immediately after the first of them, y = run 2 and more.

- **The prediction did not come out.** I expected a special first word and a flat remainder. The opposite came out.
- **The first word is not special.** First minus inner: ZL −0.021 against shuffled −0.028 ± 0.008 (z +0.8); B +0.029 (z +2.5); A −0.029 (z −0.4); his pages −0.004.
- **The run falls smoothly along the line.** Slope without the first word on the relative position: ZL −0.102 (shuffled −0.001 ± 0.010, z −9.7), B −0.115 (z −8.6), A −0.060 (z −4.0), his pages −0.083 (z −1.8). Lines wrapped elsewhere: ZL −0.014 (z −1.5), B −0.006, A −0.009.
- **The second word is the highest.** Share of run 2+ by position 1 to 8+, ZL: 0.18 0.22 0.20 0.19 0.17 0.19 0.19 0.18. B: 0.26 0.27 0.25 0.23 0.20 0.23 0.22 0.18. His pages: 0.09 0.21 0.07 0.08 …
- **Clock:** B ratio of slopes 1.01, so absolute (planted abs 0.81 to 1.20, rel 1.14 to 1.78). ZL 1.25, on the edge (abs 0.82 to 1.16, rel 1.17 to 1.88). A 5.05, above the relative band (1.49 to 3.60), a small sample.
- **Column f66r: nothing.** Only 10 first words of lines have `k`/`t`. Run 2 is had only by `f66r.54` `qokeeody` (sign `y`) and `f66r.55` `ykeeody` (`d`), the other eight 0. Eta² 0.688 against signs dealt anew 0.663 ± 0.227 (equal or more in 0.45 of 2,000). The pairing is the geometric order (sign of line k ↔ `f66r.(49+k)`), pairing by `colops` not tried.
- **Disagreement with the supplementary probe** of the branch `znak_1124` (B +0.146 on the first word): here in canon units B is +0.029. I do not know what differs (word division, extra sign removed, different `e`); open.
- **The agent's interpretation:** the fall of the run of `e` along the line is probably the same drift as E→A in (a), because fewer `e` means more words of class A, and in B it goes the same by absolute position. Test: does the fall of the run vanish at a given class of the word?

**Limits.** The choice (c) does not handle benches `cth`/`ckh` or other prefixes (`d`, `s`, `l`); the gains of the surroundings are one at a time, not all at once (the gain of the rest of the word has little power, there are many types). His four pages have no power for (a). The rule "extra sign" (3×, at least 5) is the agent's.

**New hypothesis from the anomaly.** Two drifts go on different clocks. The class E→A is governed by the number of words from the start of the line, like a step of the wheel by a fixed piece for each word with a return at the start of the line. `k`→`t` is governed by the share of the written line, as if the line were laid out beforehand and the choice `k`/`t` switched according to how much of the line remains. The second thing: before `k`/`t` ~1 bit enters a word at a position that is explained neither by position nor by the end of the previous word. It is a candidate for the place where the first step of the reading carries information. Test: does the choice before `k`/`t` carry the same as the class E/A of the same word (mutual information at a given position)? And does `k`/`t` switch inside a line once (a step), or smoothly?

**Files.** `line_plan_run.txt`, `choice_slot_run.txt`, `e_run_run.txt`.
