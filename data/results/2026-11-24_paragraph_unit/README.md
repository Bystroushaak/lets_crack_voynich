# 2026-11-24 paragraph_unit

```toml
name = "paragraph_unit"
date = 2026-11-24
what = "A paragraph as a unit of setting: is the break at the paragraph boundary a setting of the whole paragraph, or only its header (first words, first line); does the start of a paragraph predict its remainder; is the paragraph boundary a boundary of the setting, or of the text"
question = "Does the gallows (run of `e`, choice, `ch`/`sh`) hold the whole paragraph, given at the start, or is the break made only by the start of the paragraph? Does the first sign, first word or first line of a paragraph predict the distribution of the gallows and the run in the rest of the paragraph more than the page gives? Does the content (first unit, ending, whole word) change at the boundary too?"
measure = "two words d words apart (d 1 to 30): agreement above the agreement of the pair's own page in one paragraph minus across a paragraph boundary at the same d (measure line_unit), with the first 1, 2, 3, 5 words of the paragraph left out and with the whole first line left out; agreement with the words of the first line by distance from the start of the paragraph; mutual information of a feature of the start (first unit, first word, mode of the first line) and the mode of the rest of the paragraph"
null = "agreement of the pair's own page; starts of paragraphs dealt among paragraphs of the same page and the same hand (200 draws)"
control = "on ZL words dealt in the page, 5 plantings each: a paragraph setting given by the sign of the start and held (strength 0.3 / 0.5: boundary 5 of 5 and 5 of 5, start 5 of 5 and 5 of 5), the same with drift inside (boundary 5 / 5, start 1 and 3 of 5), drift by words regardless of the paragraph (boundary 0 and 1 of 5, start 0 and 0 of 5); a header (only the first word of a paragraph `p`/`f`) vanishes after leaving out the first word (+0.020 → −0.001), a held setting stays even without the first line (+0.085, z +22)"
script = "workbench/b0/2026-11-24_meze/meze_paragraph_unit.py; meze_first_line_map.py (first line remapped)"
commit = "see git log"
verdict = "(0)/(1) no: the paragraph is not a unit of setting, the break of the gallows at the paragraph boundary is entirely in the first line of the paragraph (the header), without it it disappears; (2) no for the first sign and the first word, weakly yes only for the mode of the run of `e` of the first line → the rest (a drift of the section, not a setting); (5) after the header only a weak boundary of content remains (choice, `ch`/`sh`, first unit, whole word), not a setting"
result = "ZL within a paragraph minus across the boundary, gallows: all words +0.0385 (z +15.1), without the first 1 / 2 / 3 / 5 words +0.029 / +0.031 / +0.032 / +0.032, without the first line +0.0004 (z +0.1; without the edge words of a line +0.003, z +0.6); A +0.015 (z +1.8), B −0.005; start → rest: first unit z −0.4, first word +0.4, mode of the gallows of the first line +1.2 above the page, mode of the run of the first line → run of the rest +5.5 (B +4.1, hand 3 +5.4, others ≤ 1.4); without the first line the boundary: gallows +0.000, run −0.005, choice +0.016 (z +4.5), `ch`/`sh` +0.011 (z +5.6), first unit +0.004 (z +3.0), whole word +0.0009 (z +2.7)"
facts = ["I395", "I396"]
files = ["paragraph_unit_run.txt", "border_without_first_line_run.txt", "first_line_map_run.txt"]
data_in_git = true
filled = "subagent of the wheel agent (worktree meze_1124), 24 Nov 2026"
```

**Question.** From `line_centre` (I394): the gallows is held by a stretch of text, not a line, and breaks at a paragraph boundary (+0.056 without the edge words of a line). His sentence of 10 Nov: "the letter is really some kind of setting that tells you to turn the wheels to this … it is often at the start of a paragraph and if I were doing it, I would make the setting exactly there". The subagent's hypothesis (from the anomaly in `line_centre`): the paragraph is a unit of setting.

**Registration.** The rule, the checks and the prediction were registered by `box.control` before the measurement (header of the listing, sha256 `6324ccc6…`, 06:08:09 UTC). Section (0), added at the instruction of the wheel agent, is not in the prediction: I added it when the first run without it was already running; I did not read the output of that run, the second one overwrote it.

**(0) Header, or setting?** (the cheap killer first; gallows, within a paragraph minus across a paragraph boundary):

| text | all words | without the 1st word | without 2 | without 3 | without 5 | without the first line |
|---|---|---|---|---|---|---|
| ZL | +0.0385 (z +15.1) | +0.0289 | +0.0309 | +0.0321 | +0.0318 (z +9.7) | +0.0004 (z +0.1) |
| ZL without the edge words of a line | +0.0347 | +0.0347 | +0.0371 | +0.0381 | +0.0389 | +0.0031 (z +0.6) |
| ZL A | +0.0261 (z +4.6) | +0.0216 | +0.0248 | +0.0246 | +0.0250 | +0.0145 (z +1.8) |
| ZL B | +0.0432 (z +15.0) | +0.0319 | +0.0333 | +0.0346 | +0.0341 | −0.0049 (z −1.0) |
| his four pages | +0.0642 (z +4.5) | +0.0565 | +0.0555 | +0.0519 | +0.0244 | −0.0130 (z −0.6) |
| check: header (first word `p`/`f`) | +0.0195 (z +7.9) | −0.0008 | −0.0011 | −0.0010 | −0.0037 | −0.0098 |
| check: paragraph setting held | +0.0992 (z +40.6) | +0.0882 | +0.0881 | +0.0866 | +0.0840 | +0.0853 (z +22.0) |

- The check tells a header from a setting: a planted header vanishes after the first word, a planted setting stays even without the first line.
- The manuscript is neither of the two: the first five words are not enough, but without the whole first line the break vanishes.
- **Verdict (0): the hypothesis "a paragraph is a unit of setting" falls on the cheap killer.** Ne with a check. The break at the paragraph boundary is the header of the paragraph and the header is its whole first line (I321: the first line of a paragraph is a different regime). Limits: in A +0.015 (z +1.8) remains, at the edge of a decision; his four pages are a small sample.

**(1) Inside a paragraph.** Agreement of the gallows of a word with the words of the first line of the paragraph, above the page, by distance from the start of the paragraph in words:

| text | 0 to 10 | 10 to 20 | 20 to 40 | 40 to 80 | 80 and beyond |
|---|---|---|---|---|---|
| ZL | −0.154 | −0.146 | −0.166 | −0.194 | −0.205 |
| A | −0.218 | −0.175 | −0.195 | −0.199 | −0.244 |
| B | −0.086 | −0.132 | −0.151 | −0.193 | −0.198 |

Planted check (strength 0.5): held −0.089 / −0.016 / −0.028 / −0.049 / −0.065; with drift −0.080 / −0.050 / −0.073 / −0.089 / −0.095.

- The first line does not resemble the rest of the paragraph at any distance (everywhere below the page, −0.15 to −0.21). With distance they diverge a little more, like a drift.
- A setting given at the start and held would give a flat curve near zero, like the check from 10 words on.
- **Verdict (1): ne.** Inside a paragraph nothing holds the setting from the first line; there is only the slow drift of a stretch from `line_centre`.

**(2) Does the start predict the rest?** Mutual information of a feature of the start and the mode of the rest of the paragraph, above starts dealt in the page (z) and in the hand (z):

| start → rest | ZL | A | B | hands 1 / 2 / 3 |
|---|---|---|---|---|
| first unit → gallows | −0.0027 (z −0.4; hand 0.0) | z −1.1 | z −1.0 | z −1.0 / −0.1 / +0.1 |
| first word → gallows | +0.0051 (z +0.4) | −0.3 | +0.5 | −0.1 / +0.2 / −0.8 |
| mode of the gallows of line 1 → gallows | +0.0082 (z +1.2; hand +6.3) | 0.0 (hand +5.0) | +0.5 (+2.3) | 0.0 / −0.4 / +1.7 |
| mode of the run of line 1 → run | +0.0284 (z +5.5; hand +10.1) | +1.4 | +4.1 | +1.4 / +0.5 / +5.4 |

- Power of the check (first unit → gallows of the rest, z ≥ 3): a held setting 5 of 5 at strength 0.3 and 0.5; with drift inside 1 and 3 of 5; drift by words 0 of 5.
- **Verdict (2): no for the first sign, first word and gallows of the first line** (with a check that finds a held setting 5 of 5).
- A weak yes only for the length of the run of `e`: the mode of the run of the first line predicts the mode of the run of the rest above the page (ZL z +5.5, carried by B and hand 3). That is a drift of a stretch (the first line neighbours the rest), not a sign of a setting; the hand does not change the condition (against the null of the hand z +10.1, so mainly the page).
- The boundaries of hand and language (I392) are carried as a condition: A, B and hands separately and a null in the same hand. Nothing changes by that.

**(4) f66r** (his reading, paragraphs from the source: `.50`–`.56`, `.57`–`.62`, `.63`–`.66`, `.67`–`.69`, `.70`–`.81`; the column at the first line geometrically). Five paragraphs are too few for a test; it is a picture, not a test.

| paragraph | start | gallows | run 0 / 1 / 2 | column at the 1st line |
|---|---|---|---|---|
| `.50`–`.56` (7 lines) | `pdaiin` | `k` 30, `t` 7, `p` 5, `f` 1 | 21 / 13 / 9 | word `rary`, sign `y` |
| `.57`–`.62` (6) | `tocpheey` | `k` 22, `t` 5, `p` 2 | 25 / 3 / 1 | word `dary`, sign `f` |
| `.63`–`.66` (4) | `pchof` | `k` 6, `f` 3, `t` 2, `p` 1 | 10 / 2 / 0 | word `salf`, sign `y` |
| `.67`–`.69` (3) | `psheody` | `k` 7, `f` 2, `t` 2, `p` 1 | 10 / 1 / 1 | signs `o`, `d` |
| `.70`–`.81` (12) | `todeeey` | `k` 31, `t` 23, `p` 3 | 31 / 19 / 7 | word `ykaly`, sign `c` |

Paragraphs beginning with `t` (`tocpheey`, `todeeey`) have more `t` in the rest only in the last (23 of 57); `tocpheey` has `t` 5 of 29. No regularity that could be asserted without a test.

**(5) Boundary of the setting, or of the text?**
- How they would differ: a boundary of the setting shifts only the positions that the stretch holds (gallows, run), the vocabulary of the content (first unit, ending, whole word) stays; a boundary of the text (another topic, another vocabulary) shifts the content and the identity of whole words.
- Measured (`border_without_first_line_run.txt`, ZL, without the first line of a paragraph): gallows +0.000 (z +0.1), run −0.005 (z −1.1), choice before a gallows +0.016 (z +4.5), `ch`/`sh` +0.011 (z +5.6), first unit +0.004 (z +3.0), ending +0.001 (z +0.8), whole word +0.0009 (z +2.7).
- **Verdict (5): beyond the header the paragraph boundary is a weak boundary of content and vocabulary, not of setting.** The gallows and the run do not change across it; the choice, `ch`/`sh`, first unit and whole words by a little. Limit: the effects are hundredths and a boundary of the text "another topic" would expect more; it is rather "a slightly different vocabulary".

**Axes decided by me:**
- distance 1 to 30 words, agreement above the own page of the pair;
- header as 1, 2, 3, 5 words or the whole first line;
- distance bands 0 to 10 / 10 to 20 / 20 to 40 / 40 to 80 / 80+;
- features of the start (first unit, first word, modes of the first line), target = modes of the rest;
- planting: the sign of the start `p` for the setting `k` and `f` for `t`, drift inside 0.05 per word, drift by words 0.035 per word.

**New hypothesis from the anomaly.** The break is made neither by the first word nor by the whole paragraph, but precisely by the first line. It differs from the rest in the gallows (`p`/`f`, I255), the choice and `ch`/`sh`. Hypothesis: the first line of a paragraph is the same kind of text, written with a different set of gallows (`p` for `k`, `f` for `t`), not a different content. Test: in the first lines remap `p`→`k` and `f`→`t` (benches by their own) and measure whether the boundary of the gallows vanishes and whether the word types of the first line start to stand in the rest of the paragraph more often than without the remapping; a check by the same remapping on lines in the middle of a paragraph.

## The first line of a paragraph = the same text written with `p` for `k` and `f` for `t`? (the last step)

The subagent's hypothesis from the section above. Registered by `box.control` before the measurement (`first_line_map_run.txt`, header). The listing is the second run: in the first the check in the middle of a paragraph had an error (the vocabulary contained the word's own line, "before" came out 1.000); after the fix I ran it again with the rule and the prediction unchanged, so the registration is from the second run (06:15:59 UTC), the numbers of the first lines and of the planted checks did not change.

**What already exists on it:**
- I255 (`p`/`f` carries the whole first line of a paragraph: 39.5 per thousand units against 3.0 elsewhere);
- I392 (the choice `f`/`p` goes with the hand and language);
- `remotefox/remotefox_abeceda.md` line 139 ("in the first line of a paragraph the book writes `p`/`f` where elsewhere `k`/`t`").

The remapping and what remains after it nobody measured. Here `p`→`k`, `f`→`t` (benches `cph`→`ckh`, `cfh`→`cth`) is performed in the first lines and the break, the vocabulary and the distribution of the gallows are measured. Axes: `p`→`t`, `f`→`k`; benches left.

**Checks first.** Every first line of a paragraph replaced by an ordinary line and in it `k`→`p`, `t`→`f` (strength 0.8):
- (ii) by a line of the same page (the same text with `p`/`f`);
- (iii) by a line of a page of another hand (another content with `p`/`f`).

After the reverse `p`→`k`, `f`→`t`:

| | break | words of the book | words of the rest of the page | words of the rest of the paragraph |
|---|---|---|---|---|
| (ii) ordinary line of the same page | +0.073 → −0.002 (z −0.8) | 0.230 → 0.986 | 0.039 → **0.967** | 0.011 → 0.316 |
| (iii) line of a foreign hand | +0.065 → +0.013 (z +4.6) | 0.252 → 0.987 | 0.004 → **0.125** | 0.000 → 0.029 |
| **manuscript ZL** | +0.0385 → +0.0002 (z +0.1) | 0.302 → 0.552 | 0.015 → **0.099** | 0.002 → 0.037 |

- The check separates "the same text" from "another content" by the share of words of the own page: 0.97 against 0.13.
- The second registered check failed: the same remapping on words with `p`/`f` in the middle of a paragraph raises the share of words of the book too (0.451 → 0.674, +0.223, almost as in the first lines +0.250). The gain in words of the book is therefore non-diagnostic (words with `k` are simply frequent) and I do not read it.

**(1) Manuscript** (ZL; axes alongside):
- (a) The break vanishes with `p`→`k`, `f`→`t` (+0.0385 → +0.0002, z +0.1). With `p`→`t`, `f`→`k` only in part (+0.013, z +5.1); with benches left +0.004 (z +1.5).
- (c) Distribution of the gallows of the first lines against the rest: total variation distance 0.318 → 0.027 (`p`→`k`, `f`→`t`), 0.230 (`p`→`t`, `f`→`k`).
- (b) Words of the own page, however, hardly increase by the remapping: 0.015 → 0.099 (`p`→`t`, `f`→`k` 0.103). That is the level of a line of a foreign hand (0.125), not of a remapped line of the same page (0.967).
- A and B: in B the break vanishes (−0.003, z −1.2), in A +0.016 (z +2.8) remains with either axis; hand 1 +0.015, hands 2 and 3 ≈ 0.

**Verdict: no for "the same text", holds for "`p`/`f` instead of `k`/`t` in frequencies".** Ne with a check. The first line of a paragraph writes `p` and `f` exactly in the proportion in which the rest writes `k` and `t` (after the remapping both the break and the difference of the distribution vanish). Its words, however, become after the remapping words of the own page only in 10 % (a remapped ordinary line of the same page 97 %), like a line from another page. So the first line is not the same text of the page with letters exchanged, it is another content written with `p`/`f`. Limits: the share of words of the page depends on the size of the vocabulary of the page; check (iii) takes a foreign hand, not "another kind of text" in general.

**(3) What remains after the remapping** (first line against the second line of a paragraph, ZL):
- length of a word 4.21 against 3.78 units (A 3.93 / 3.57, B 4.36 / 3.90);
- words with `ch`/`sh` 0.466 against 0.389;
- the first word begins after the remapping with `k` (0.55) or `t` (0.27) against `d o y s` of the second line: in the place of the extra sign stands the gallows itself;
- `-m` at the end 0.183 against 0.195 (no difference);
- the choice before a gallows at the second word similar.

The "different regime" of the first line is thus above `p`/`f`: longer words, more `ch`/`sh` and the first word beginning with a gallows instead of `d`/`o`/`y`/`s`.

**(4) A against B and by hands** (share of words with `p` / `f` in the first lines that are words of the book): with `p` as it stands 0.339, `p`→`k` 0.543, `p`→`t` 0.561; with `f` as it stands 0.152, `f`→`t` 0.562, `f`→`k` 0.590. A: `f`→`t` 0.529, `f`→`k` 0.588; B: 0.572 / 0.591. Hands the same. The vocabulary does not tell `k` from `t` (with both the words become words of the book equally often), so "in A `f`→`t`, in B not" cannot be decided by it. The break distinguishes: in B `p`→`k`, `f`→`t` (−0.003) clearly better than `p`→`t`, `f`→`k` (+0.013); in A both the same (+0.016).

**(5) f66r** (his reading, before → after; words that become words of the page or of the book):

| paragraph | before | after | new words of the page / book |
|---|---|---|---|
| `f66r.50` | `pdaiin oteedy opchedy chap chefchy shddy ypches cholpchd okedals` | `kdaiin oteedy okchedy chak chetchy shddy ykches cholkchd okedals` | `okchedy`, `chetchy` (book) |
| `f66r.57` | `tocpheey dol kaody qokeody qokshy qopaiin dair yko das okyd` | `tockheey … qokaiin …` | `qokaiin` (book) |
| `f66r.63` | `pchof sholfosdaiin qotar otalor fchedys chedy dar odair ofaram` | `kchot sholtosdaiin … tchedys … otaram` | `otaram` (book) |
| `f66r.67` | `psheody cfhol shofol okeody qokaldy ytarody shedy shedy dair` | `ksheody cthol shotol …` | `ksheody`, `cthol`, `shotol` (book) |
| `f66r.70` | `todeeey keody chdy keody shedy shekeefy chdy sheol shol kedy daly` | `… shekeety …` | none |

No remapped word becomes a word of the rest of f66r; seven become words of the book.

**Axes decided by me:**
- a double map (`p`→`k`, `f`→`t` / `p`→`t`, `f`→`k`) and benches with it and without it;
- vocabulary of the book = words outside the first lines of paragraphs;
- planting strength 0.8;
- foreign content = a line of a page of another hand;
- "what remains" measured against the second line of a paragraph.

**New hypothesis from the anomaly.** The remapped first line has the own page as a vocabulary as little as a line from a foreign hand, it has longer words, more `ch`/`sh` and begins with a gallows. It looks like a heading: the name or label of a thing, not a continuation of the text of the page. Test: are the remapped words of the first lines more often words of labels (loci `L`, labels of plants and figures) than the words of ordinary lines, against lines of a foreign hand as a null?

**Files.** `paragraph_unit_run.txt` (registration, points 0 to 4, checks), `border_without_first_line_run.txt` (point 5 without the first line), `first_line_map_run.txt` (registration, first line remapped). Run from data/: `PYTHONPATH=../scripts python3 ../workbench/b0/2026-11-24_meze/meze_paragraph_unit.py`, one thread, ~6 min.
