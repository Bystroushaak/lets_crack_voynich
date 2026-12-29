# 2026-12-02 bifolio_i_bench

```toml
name = "bifolio_i_bench"
date = 2026-12-02
what = "Mirror of the count of `i` and the share of `ch`/`sh` by double leaves in quires 13 and 20 (repetition of a claim of the second reading)"
question = "Do the opposite folios of the same double leaf within a quire have more similar `i_mean` and `ch_share` than other folios of the same quire?"
measure = "pooled intraclass correlation of the opposite folios standardized within the quire; folio = mean of its pages; main variant without the first line of a paragraph"
null = "folios dealt anew within the quire (recto and verso of a folio together), 10,000 draws, one-sided p"
control = "box.control; on the real pages of M and T, 20 draws each: words dealt in the quire, folios dealt, setting per page, folio and double leaf; the first registration failed on strength, the second (strength in sd of folios) passed"
script = "workbench/b0/2026-12-02_dvojlist/bifolio_mirror.py; bifolio_common.py; bifolio_leave_out.py (added afterwards); bifolio_page_link.py; bifolio_k_share.py; bifolio_position.py"
verdict = "ch_share: holds in M + T together by a rule written in advance, no other quire B with at least 3 double leaves does; i_mean narrowly no; it is carried by the outer and now neighbouring double leaves, from the position in the quire it cannot be told apart; only the ZL transcription"
facts = ["I408", "I409", "I410"]
files = ["bifolio_mirror_run.txt", "bifolio_mirror_control1_run.txt", "bifolio_leave_out_run.txt", "bifolio_page_link_run.txt", "bifolio_k_share_run.txt"]
data_in_git = true
```

Do the count of `i` in family `a` and the share of `ch` against `sh` mirror by double leaves within a quire in Currier B? The claim comes from the second reading (an independent pass); here it is repeated with our code (`box.sources`, `box.control`) and our rules.

Scripts: `workbench/b0/2026-12-02_dvojlist/bifolio_common.py` (quantities, statistic, null, planting), `bifolio_mirror.py` (run), `test_bifolio_common.py`. Output: [bifolio_mirror_run.txt](bifolio_mirror_run.txt).

## Registration (written 2 Dec 2026 01:46 CET, before the first number from the manuscript)

Before writing I had seen only the binding (which pages form which double leaves, hands, language, word counts of pages) and the frequencies of units in the whole of B. No quantity by page or by folio.

**What already showed from the binding.** The map of quires and double leaves is the same as for I209: the ZL page variables `$Q` (quire), `$B` (double leaf in the quire), `$F` (folio), via `analysis.stranka.bifolio_page_memory.bind()`. The quires that have at least 3 complete double leaves in language B are only two in it: M (13, f75 to f84, 5 double leaves, hand 2) and T (20, f103 to f116, 6 double leaves, hand 3). The other pages of B are single double leaves in mixed quires (D, E, F, G, H, Q). "All quires of B" of the main test are thus exactly the two from which the claim arose; the independent material is only five herbal double leaves of hand 2 (D, E, E, F, G) and quires with at least 2 double leaves of B (E, F). Both are registered as lines on the side, the verdict does not stand on them.

Missing folios: f109 and f110 (the inner double leaf of quire T) are lost and are not in ZL; f108 and f111 are the two folios of the double leaf that ZL numbers 6. f116v has no paragraph text, folio f116 is its recto. f115r has no hand in ZL: it is in the lines "B" and "quire T", not in the line "hand 3".

**1. Quantities of a page** (canonical reading `box.sources`: `ch` and `sh` are units of the wheel, a bench gallows is a unit of its own, family `a` is one unit; a word with `?` stays, the ZL alternative `[a:b]` enters in its first form). A ratio is computed only when the denominator is at least 5.

- `i_mean`: mean number of `i` over the units `ain`, `aiin`, `aiiin` (each such unit of each word);
- `i_any`: the same over every unit of family `a` with `i` (`air`, `aiir` …; the definition of the second reading), on the side;
- `ch_share`: words with the unit `ch` / (words with `ch` + words with `sh`); a word with both counts on both sides; a bench (`cth` …) is not counted;
- `k_share`: words with `k` / (words with `k` + words with `t`), `e_mean`: mean number of units `e` per word, `n_words`: number of words.
- Variants: without the first line of every paragraph (main, per I396) and with all lines. I do not do the cut of run-together words after `l` (I374): it changes neither `ch_share` nor `i_mean` (the word `lchedy` has `ch` either way), only `n_words` and `e_mean`.

**2. Statistic (one main, chosen in advance).** Folio = mean of its pages. Within a quire the folios of complete double leaves are standardized (mean 0, sd 1 over those folios) and r = mean of the products z(folio) · z(opposite folio) over all double leaves of all quires: the pooled intraclass correlation of opposite folios. Null: folios dealt anew within the quire (recto and verso of a folio stay together), 10,000 draws, one-sided p = (1 + number of draws with r ≥ observed) / 10,001. On the side by page: products only of the same side (recto with recto, verso with verso; that is the pairing of the second reading) and only of the same face of the unfolded sheet (recto with verso); the same null.

**3. Scope.** Main: all quires with at least 3 complete double leaves of B together (M and T), `i_mean` and `ch_share`, without first lines, by folio. On the side: hand 2 and hand 3 separately, quires M and T separately (repetition), quires with at least 2 double leaves, five herbal double leaves of hand 2 as one group (folios dealt among all five; the position in the book is thereby not held), language A of hand 1 by the same rule.

**4. Check** on the real pages of quires M and T, 20 draws each, for `ch_share` and `i_mean`; "reports" = p < 0.01:
- (i) words dealt between the pages of the quire; real pages with folios dealt in the quire: reports in at most 2 of 20;
- (ii) a setting per double leaf (+ or − 0.075, so a difference of 0.15 between a high and a low double leaf; `sh` ↔ `ch`, resp. `ain` ↔ `aiin` rewritten in the corresponding share of units) planted on dealt words: reports in at least 18 of 20; planted on real pages with dealt folios (the real variance of pages and folios stays): in at least 16 of 20. The strengths 0.04 and 0.15 are printed as a strength curve, the check does not stand on them;
- (iii) the same setting drawn independently by page and by folio, strength 0.15: reports in at most 2 of 20.

**5. Density.** The mirror after subtracting a line on `n_words` from the folios within a quire; correlation of `i_mean` and `ch_share` by page within a quire after subtracting `n_words`; quire T without f108v, f111r, f111v, f116r.

**6. Vocabulary or setting.** `ch_share` separately for the pairs `chedy`/`shedy`, `chey`/`shey`, `chol`/`shol`, `cheey`/`sheey`, `chdy`/`shdy` and for the rest; `i_mean` for `daiin`/`dain`, `qokaiin`/`qokain`, `okaiin`/`okain`, `aiin`/`ain`, `otaiin`/`otain` and the rest (counts summed over the folio, a folio needs 5 words of a pair). In addition a decomposition of the value of a page: skeleton = word with the units `ch`/`sh` (resp. `ain`/`aiin`/`aiiin`) replaced by a slot; part of the vocabulary = what the skeletons of the page give at the mean of the quire, own surplus = value of the page minus that.

**7. Link.** Correlation of `i_mean` and `ch_share` by page within a quire (quire mean subtracted), null: one of the quantities dealt among the pages of the quire, two-sided p. Separately M + T, M, T, pages of B of other quires, A.

**8. Distortion by the transcription** (supplement to the brief, registered before the run). (a) A second independent transcription of those pages is not in the repo: `data/` holds only ZL and files derived from it, `box.sources` reads ZL and his readings of f49v and f66r. Quires M and T are thus only ZL, not read from the scan. (b) From the raw ZL file, the share of words of the paragraphs of a page with the alternative `[a:b]` or with `?`: does it mirror by double leaves? does it go with `i_mean` or `ch_share` by page within a quire? (c) A lost thin stroke would give fewer `i` (r < 0 with `i_mean`) and `ch` instead of `sh` (r > 0 with `ch_share`); just the number.

**Prediction.** Main test: `ch_share` comes out (p < 0.01), `i_mean` more weakly (0.01 to 0.1), both mainly from quire T; `e_mean` and `k_share` not (I209); `n_words` mirrors in T. After subtracting `n_words` `ch_share` stays, `i_mean` in T weakens. A: nothing. Herbal double leaves of hand 2: little (5), does not decide. Vocabulary: the mirror of `ch_share` will be in the own surplus inside the skeletons, not in the part of the vocabulary. Uncertain readings: without a mirror.

**Verdict rule.** "Holds" when the main test gives p < 0.01 for `i_mean` or `ch_share`, check 4 passes and the effect survives the subtraction of `n_words` (p < 0.05 on the residuals). Otherwise "holds only in two quires" / "it is density" / "no". Because the main scope is exactly those two quires, "holds" here means "holds in M + T together"; the rest of B is decided only by the lines on the side. Two tests at the level 0.01 give about 0.02 together.

## Change of the check after the first run (2 Dec 2026 01:49 CET, manuscript still unmeasured)

The first registration (rule `8821877e…`, check only; output [bifolio_mirror_control1_run.txt](bifolio_mirror_control1_run.txt)) **failed the check**, and on strength, not on false reports: the nulls and the settings by page and by folio reported 0 of 20 everywhere, but the setting per double leaf ±0.075 was caught by the test on dealt words 18 of 20 (`ch`) and only 9 of 20 (`i`), and on real pages with dealt folios 2 and 0 of 20 (±0.15 there: 16 and 1 of 20). Reason: with 11 double leaves p < 0.01 needs r around 0.68, and ±0.075 is small against the real variance of folios (sd of folios of a quire: `ch_share` M 0.061, T 0.117; `i_mean` M 0.185, T 0.208; these are the only numbers from the manuscript that I saw, and the mirror cannot be told from them).

I fixed the tool, not the measure: the strength of the planting on real pages is now in multiples of the sd of folios of the quire. The check stands on ±2 sd (the double leaf then carries about 0.8 of the variance of folios; the claim to repeat has r 0.68 to 0.78) on real pages with dealt folios (at least 16 of 20) and on ±0.15 on dealt words (at least 18 of 20); the setting per page and per folio is planted on both bases (at most 2 of 20). The measure, null, scope and verdict rule did not change. The change is in the registration in the field `changes`.

Test of the second registration without the manuscript (rule `e7364ab8…`): all checks passed; strength curve on real pages: ±1 sd 8 (`ch`) and 10 (`i`) of 20, ±1.5 sd 15 and 19, ±2 sd 19 and 19. **Limit of the test, known in advance:** a mirror that carries less than about half of the variance of folios is mostly not seen by a test with 11 double leaves; "no" will therefore mean at most "weak".

## Výsledky (2 Dec 2026 01:53 CET; registration `dc0a8b51…`, 00:50:03 UTC)

All numbers from [bifolio_mirror_run.txt](bifolio_mirror_run.txt) unless said otherwise. Reading: `box.sources`, quires M and T are entirely from ZL.

**Verdict in words.** By the rule written in advance, "holds" comes out, but only for `ch_share` and only in the sense that the rule admitted in advance: in M + T together. No other quire of B with at least 3 double leaves exists, so "holds" and "holds only in two quires" are the same thing here. `i_mean` narrowly failed the main test (p 0.0103 against 0.01). A post hoc analysis (below) shows that the mirror is carried by the outer double leaf and by the double leaf whose folios are now adjacent; without them it is not visible in the remaining 7 double leaves (r +0.16), although on 7 double leaves the test has almost no strength. So it cannot be told apart from "the edge and the middle of the quire differ from the rest". Holds for the ZL transcription, not verified on the scan.

**Check (point 4): passed in the second registration, not in the first** (see "Change of the check" above). The second, after 20 draws, `ch` / `i`: words dealt 0 / 0, folios dealt 0 / 0, setting per page 0 / 0 (on dealt words) and 0 / 1 (on real pages), per folio 0 / 0 and 0 / 0; setting per double leaf ±0.15 on dealt words 20 / 19, ±2 sd on real pages 19 / 19. Strength curve: ±0.04 on dealt words 8 / 1, ±0.075 16 / 11; ±1 sd on real pages 8 / 10, ±1.5 sd 15 / 19.

**Main test (point 3), M + T, 11 double leaves, without first lines, by folio:**

| quantity | r | p | with all lines | by page, same side | same face of the sheet |
|---|---|---|---|---|---|
| `ch_share` | +0.764 | 0.0007 | +0.813, p 0.0009 | +0.508, p 0.0040 | +0.522, p 0.0007 |
| `i_mean` | +0.539 | 0.0103 | +0.446, p 0.0298 | +0.435, p 0.0083 | +0.426, p 0.0231 |
| `i_any` | +0.557 | 0.0134 | +0.421, p 0.0413 | +0.458, p 0.0030 | +0.420, p 0.0326 |
| `k_share` | +0.596 | 0.0051 | +0.506, p 0.0043 | +0.224, p 0.1165 | +0.400, p 0.0183 |
| `e_mean` | +0.121 | 0.2301 | +0.141, p 0.2150 | +0.085, p 0.1929 | +0.130, p 0.2488 |
| `n_words` | +0.232 | 0.1264 | +0.367, p 0.0555 | +0.244, p 0.0916 | +0.267, p 0.0460 |

By hands (hand 2 = quire M, hand 3 = quire T without f115r): `ch_share` +0.658 (p 0.0249) / +0.849 (p 0.0133); `i_mean` +0.416 (p 0.1463) / +0.584 (p 0.0434). Neither quire alone gives p < 0.01; only the sum gives it. On the side: quires with at least 2 double leaves (E and F are added, 15 double leaves) `ch_share` +0.600 (p 0.0010), `i_mean` +0.179 (p 0.0965); five herbal double leaves of hand 2 as a group `ch_share` +0.499 (p 0.0717; with all lines +0.157, p 0.3165), `i_mean` +0.305 (p 0.2005). A (hand 1, 17 double leaves in 5 quires): `ch_share` −0.146 (p 0.4472), `i_mean` +0.286 (p 0.0242; with all lines +0.349, p 0.0089), `k_share` +0.418 (p 0.0059; +0.515, p 0.0022), `n_words` +0.360 (p 0.0140).

Unexpected: `k_share` mirrors in B (p 0.0051, mainly T: +0.807, p 0.0111) and in A (p 0.0059 and 0.0022). The count of `e` does not, as I209 says.

**Quires 13 and 20 separately** (folio / same side; the last column is the Pearson of pages of the same side, the statistic of the second reading):

| quire | quantity | by folio | same side | Pearson (n) |
|---|---|---|---|---|
| M (13) | `ch_share` | +0.658, p 0.0260 | +0.471, p 0.0708 | +0.678 (10) |
| M (13) | `i_mean` | +0.416, p 0.1527 | +0.288, p 0.1403 | +0.379 (10) |
| M (13) | `e_mean` | +0.010, p 0.4005 | +0.160, p 0.1773 | +0.208 (10) |
| M (13) | `n_words` | −0.120, p 0.5028 | −0.001, p 0.4794 | +0.137 (10) |
| T (20) | `ch_share` | +0.853, p 0.0107 | +0.542, p 0.0176 | +0.681 (11) |
| T (20) | `i_mean` | +0.641, p 0.0247 | +0.567, p 0.0087 | +0.753 (11) |
| T (20) | `e_mean` | +0.213, p 0.2469 | +0.017, p 0.4020 | +0.029 (11) |
| T (20) | `n_words` | +0.526, p 0.1074 | +0.467, p 0.0621 | +0.564 (11) |

Folio by folio (without first lines; folio = mean of recto and verso; double leaves from the outermost inward):

| quire | double leaf | folios | `i_mean` | `ch_share` | `n_words` |
|---|---|---|---|---|---|
| M | 1 | f75 ~ f84 | 1.144 ~ 1.547 | 0.456 ~ 0.539 | 304 ~ 291 |
| M | 2 | f76 ~ f83 | 1.646 ~ 1.704 | 0.602 ~ 0.631 | 429 ~ 265 |
| M | 3 | f77 ~ f82 | 1.751 ~ 1.581 | 0.628 ~ 0.680 | 294 ~ 252 |
| M | 4 | f78 ~ f81 | 1.460 ~ 1.522 | 0.581 ~ 0.610 | 276 ~ 216 |
| M | 5 | f79 ~ f80 (adjacent today) | 1.281 ~ 1.322 | 0.519 ~ 0.558 | 307 ~ 350 |
| T | 1 | f103 ~ f116 (f116 only recto) | 1.463 ~ 1.222 | 0.490 ~ 0.566 | 327 ~ 463 |
| T | 2 | f104 ~ f115 | 1.763 ~ 1.596 | 0.845 ~ 0.856 | 310 ~ 301 |
| T | 3 | f105 ~ f114 | 2.027 ~ 1.787 | 0.815 ~ 0.893 | 279 ~ 290 |
| T | 4 | f106 ~ f113 | 1.757 ~ 1.832 | 0.744 ~ 0.815 | 282 ~ 340 |
| T | 5 | f107 ~ f112 | 1.725 ~ 1.673 | 0.816 ~ 0.835 | 322 ~ 296 |
| T | 6 | f108 ~ f111 (adjacent today, f109 and f110 missing) | 1.576 ~ 1.389 | 0.768 ~ 0.686 | 422 ~ 518 |

In both quires `ch_share` is low on the outer double leaf (M 0.46 and 0.54 against 0.58 to 0.68 for double leaves 2 to 4; T 0.49 and 0.57 against 0.74 to 0.89 for double leaves 2 to 5) and lower on the inner one (M 0.52 and 0.56; T 0.77 and 0.69); `i_mean` likewise. It reads also as an arc over each half of the quire (M by folio: 0.46 0.60 0.63 0.58 0.52 | 0.56 0.61 0.68 0.63 0.54).

**Which double leaves carry it** ([bifolio_leave_out_run.txt](bifolio_leave_out_run.txt), added afterwards after looking, no line is a verdict). `ch_share`, M + T: without any one double leaf r +0.544 to +0.781 (p 0.0007 to 0.0102; T1 = f103 ~ f116 takes away the most: p 0.0102, quire T alone then +0.430, p 0.1233). Without those adjacent today (M5, T6) +0.784 (p 0.0032, 9 double leaves); without the outer ones (M1, T1) +0.531 (p 0.0119); without both +0.160 (p 0.1655, 7 double leaves). `i_mean`: without the adjacent +0.449 (p 0.0188), without the outer +0.645 (p 0.0036), without both +0.267 (p 0.1128). Limit: with 7 double leaves the test has no strength (the strength curve is for 11), so "nothing without both" is weak, not "no".

**Density (point 5).** `n_words` mirrors by itself only in T (+0.526, p 0.1074; M −0.120). After subtracting `n_words`: M + T `ch_share` +0.621 (p 0.0031), `i_mean` +0.400 (p 0.0492); M `ch_share` +0.688 (p 0.0185), `i_mean` +0.421 (p 0.1394); T `ch_share` +0.565 (p 0.0577), `i_mean` +0.382 (p 0.1456). In quire T both quantities go against the word count of the page (`i_mean` r −0.630, p 0.0008; `ch_share` −0.452, p 0.0283; 23 pages), in quire M not (−0.232 and −0.118). **Quire T without f108v, f111r, f111v, f116r** (the four longest pages; 4 double leaves remain): `ch_share` +0.095 (p 0.3342), `i_mean` +0.163 (p 0.2656), `n_words` −0.402. The mirror of quire T thus stands on double leaves 1 and 6 with long pages; in M density plays no role.

**Vocabulary or setting (point 6).** It does not hold in every pair. Quire T: `chedy`/`shedy` +0.485 (p 0.0318), `chey`/`shey` +0.674 (p 0.0880, 4 double leaves), `cheey`/`sheey` +0.461 (p 0.0783), `chol`/`shol` +0.358 (3 double leaves), rest +0.844 (p 0.0149); own surplus inside the skeletons +0.784 (p 0.0187), part of the vocabulary +0.887 (p 0.0011). Quire M: `chedy`/`shedy` −0.611 (p 0.9470, 407 words, the most frequent pair goes against), `chey`/`shey` −0.264, the other pairs have few words; rest +0.418 (p 0.1134), own surplus +0.650 (p 0.0674), part of the vocabulary −0.332. `chdy`/`shdy` does not have enough words anywhere. `i_mean`: `daiin`/`dain` nothing (M + T −0.009; M +0.004; T −0.021), `qokaiin`/`qokain` +0.407 (p 0.0584; M +0.746 on 4 double leaves, T +0.136), `okaiin`/`okain` +0.452 (only T, p 0.1063), `aiin`/`ain` alone +0.824 (only T, p 0.0008), `otaiin`/`otain` −0.079, rest +0.647 (p 0.0046); own surplus +0.428 (p 0.0282), part of the vocabulary +0.464 (p 0.0251). In T it is thus vocabulary and setting at once, in M the mirror of `ch_share` is not pulled by the most frequent pair but by the other words; `i` is pulled by `aiin`/`ain` in T and by the rest, by `daiin`/`dain` not at all.

**Link `i_mean` ~ `ch_share` by page within a quire (point 7).** M + T +0.633 (p 0.0001, 43 pages; after subtracting `n_words` +0.555, p 0.0001); M +0.681 (p 0.0009; +0.676, p 0.0010); T +0.648 (p 0.0009; +0.524, p 0.0086); T without four pages +0.518 (p 0.0254; +0.500, p 0.0273). Pages of B of other quires +0.131 (p 0.5759, 29 pages), A −0.058 (p 0.5916, 94 pages). This is the firmest number of the whole experiment and a double leaf is not needed for it: in quires M and T pages with more `i` also have more `ch`, density does not explain it, elsewhere in B and in A it is not there.

**Transcription (point 8).** (a) A second independent transcription is not in the repo. (b) The share of words with `[a:b]` or `?` in raw ZL is small (M mean 0.0116, T 0.0163 of the words of a page) and does not mirror by double leaves (M + T −0.108, p 0.5051; M −0.242; T +0.004). (c) With pages within a quire: M `i_mean` +0.191 (p 0.4260), `ch_share` +0.281 (p 0.2385); T `i_mean` −0.399 (p 0.0560), `ch_share` −0.382 (p 0.0745). A lost thin stroke would give `i` down and `ch` up; in T both go down, in M both up, none of it under 0.05. There is no trace of distortion by the transcription here, but the uncertainty marks are a coarse gauge (1 to 2 % of words) and the quires are only in ZL.

**Prediction against the result.** Fits: `ch_share` came out, `i_mean` more weakly, `e_mean` not, A nothing for `ch_share`, uncertainty without a mirror, `ch_share` survives the subtraction of `n_words`. Does not fit: `k_share` mirrors (I expected not); `n_words` in T only +0.53 (p 0.11); "the mirror of `ch_share` only inside the skeletons" does not hold (in T it is also in the part of the vocabulary, in M the most frequent pair goes against); A has a weak mirror of `i_mean` and `k_share`.

**Against the numbers of the second reading.** Its correlations are repeated by our reading: quire 13 `ch` +0.678 (with all lines +0.762; reported +0.75), `i` +0.379 (`i_any` +0.462; reported +0.43); quire 20 `i` +0.753 (`i_any` +0.803; reported +0.78), `ch` +0.681 (reported +0.68); `e` +0.208 and +0.029; `n_words` in quire 20 +0.564 (reported +0.65), `i` against `n_words` by page −0.630 (reported −0.63). The p differ: the reported 0.0026 (quire 13, `ch`) and 0.0016 (quire 20, `i`) are not given by our null (0.0260 to 0.0708 and 0.0087 to 0.0247). The original scripts compute no p or permutation; they take pages of the same side as independent pairs, whereas our null keeps recto and verso of a folio together, so there are half as many independent units. Other differences of the original code: count of `i` over the whole family `a` (`air`, `ail`, `aim` too), words with `ch` and `sh` at once and words with a bench left out, cut `l` + gallows (I374), pages under 30 words out, double leaf as a sum of folio numbers (159, 219), not from the ZL binding.

**Limits.** Two quires, 11 double leaves; six quantities times variants without a correction for the number of tests (the verdict stands on only two lines); a mirror weaker than about half of the variance of folios is not seen by the test; a symmetric course over the quire (edge and middle different) gives the same statistic as a setting per sheet; the null does not hold the similarity of neighbouring pages (I202), hence the line "without the adjacent"; only ZL.

**What follows (hypothesis, not measured).** When `ch_share` and `i_mean` are low on the first and last page of a quire and in the middle, and both go together by page, the position in the quire (beginning and end of a section, a change of the wheel configuration during the writing of the quire) suggests itself rather than the sheet of parchment. The order of writing would tell them apart: on an unfolded sheet one writes face by face, and the face of the sheet comes out here the same as the side (`ch_share` +0.522 against +0.508), so neither order leads yet.

## Continuation A: link `i_mean` ~ `ch_share` after subtracting the position in the quire

### Registration (2 Dec 2026 02:01 CET, before the first number of these measures from the manuscript)

A reservation about point 7: both quantities go as an arc over the quire (low at the edge and in the middle), so the correlation by page (+0.633) may be the mirror a second time. Script `workbench/b0/2026-12-02_dvojlist/bifolio_page_link.py`, statistics in `bifolio_position.py`. From the manuscript I know only the numbers above (including the table of folio by folio, not by sides: I did not compute the recto − verso differences, but the values by sides are in the output of the first run and for f108 I saw them).

Quires M and T, without first lines of paragraphs (with all lines on the side), each p one-sided (positive link):
- **(1)** residuals after subtracting the mean of the double leaf (all its pages), correlation of the residuals; null: one quantity dealt among the pages of the same double leaf;
- **(2) main:** for each folio the difference recto − verso of both quantities, correlation of the differences through the origin (the sign of the difference is a convention) over 21 folios with both sides; null: the signs of the differences of one quantity swapped randomly. On the side the Pearson of the differences against folios dealt in the quire;
- **(3)** the original correlation by page, null by a shift of one quantity in a circle by the order of pages of the quire, all combinations of shifts (M 20 × T 23 = 460 with the zero one, smallest p 0.0022; M alone 0.05, T alone 0.0435);
- **(0)** the original correlation against pages dealt in the quire (the number of the first run).

**Verdict in advance:** "page setting" when (2) gives p < 0.01, or (2) p < 0.05 and at the same time (1) p < 0.01; "arc of the quire" when (1) and (2) both give p > 0.1; otherwise "undecided". When (2) does not see a planted setting: "undecided, the test has no strength".

**Check** on the words of M and T dealt among the pages of the quire, 20 draws: (i) an arc planted into both quantities by position (outer and inner double leaf down, others up; `ch` ±0.08, `i` ±0.20) with a setting of its own for each page for each quantity separately, without a common one: (0) must report (at least 18 of 20), the verdict must not say "setting" (at most 2 of 20); (ii) one hidden value of a page moves both quantities (a strength that gives a correlation by page around 0.6), alone and above the arc: the verdict must say "setting" (at least 16 of 20); words dealt without anything: at most 2 of 20.

Test of the check without the manuscript (strengths chosen once, not tuned): without a link "setting" 0 of 20; arc: (0) reports 20 of 20, "setting" 1 of 20 (says "arc" 14 of 20); common setting (median r by page +0.645): "setting" 19 of 20, of which (2) alone p < 0.01 only 15 of 20; above the arc 18 of 20 ((2) alone 13 of 20). Half strength (r around 0.3): 4 of 20. **Limit in advance:** (2) on 21 folios sees a common setting of strength r 0.6 in two thirds to three quarters of the draws, together with (1) in nine of ten; a link of strength r 0.3 the test does not see. Null (3) does not remove the arc (on a planted arc it reports 20 of 20 at p < 0.05), so alone it decides nothing.

**Prediction.** The link partly stays: (1) r +0.3 to +0.5 with p < 0.05, (2) r +0.3 to +0.4 with p between 0.01 and 0.1, (3) p under 0.05. By the rule most likely "undecided", "setting" if (1) comes out under 0.01. f108 (recto `ch` 0.882, verso 0.655; `i` 1.633 against 1.519) will be among the folios that carry (2).

### Result A (2 Dec 2026 02:04 CET; registration `212a2640…`, 01:01:22 UTC; [bifolio_page_link_run.txt](bifolio_page_link_run.txt))

**Verdict: undecided, and most of the +0.633 is the arc of the quire.** The check passed (without a link "setting" 0 of 20, arc 1 of 20 and (0) on it reports 20 of 20, common setting 19 of 20, above the arc 18 of 20). The test thus has the strength for a page setting of strength r 0.6 and would see such a setting; in the manuscript it does not see it. After subtracting the position about half of the link remains (r +0.25 to +0.33), and that the test sees only in 4 of 20 draws, so it can be neither confirmed nor excluded.

M + T, without first lines (p one-sided):

| measure | r | p |
|---|---|---|
| (0) pages in the quire, pages dealt | +0.633 | 0.0001 |
| (1) residuals after the mean of the double leaf | +0.247 | 0.0770 |
| (2) recto − verso, signs swapped (main, 21 folios) | +0.326 | 0.0121 |
| (2) Pearson of the differences, folios dealt in the quire | +0.374 | 0.0295 |
| (3) shift in a circle (460 combinations, smallest p 0.0022) | +0.633 | 0.0022 |

Rule: (2) is not under 0.01; (2) is under 0.05, but (1) is not under 0.01; (1) is not above 0.1. So "undecided". With all lines weaker: (1) +0.174 (p 0.1525), (2) +0.231 (p 0.0453). (3) comes out at the smallest attainable p, but the circular null does not remove the arc (on a planted arc it reports 20 of 20), so it decides nothing.

By quires (on the side, few folios): M (1) +0.394 (p 0.0525), (2) +0.276 (p 0.1316, 10 folios); T (1) +0.107 (p 0.3824), (2) +0.462 (p 0.0044, 11 folios; with all lines +0.203, p 0.1746). Quire T only from the four middle double leaves (16 pages, without f108v, f111r, f111v, f116r and their incomplete double leaves): (0) −0.019 (p 0.5371), (1) −0.067, (2) +0.487 (p 0.0175, 8 folios). The correlation by page of quire T thus stands entirely on double leaves 1 and 6; the number +0.518 from the first run counted also f103r, f103v and f108r (19 pages).

Folios of measure (2), recto − verso (without first lines; share = contribution of the folio to r, the sum is +0.326):

| folio | double leaf | difference `i_mean` | difference `ch_share` | difference `n_words` | share of r |
|---|---|---|---|---|---|
| f75 | M1 | −0.125 | +0.073 | +167 | −0.030 |
| f84 | M1 | −0.003 | +0.046 | −38 | −0.000 |
| f76 | M2 | −0.566 | −0.032 | +174 | +0.059 |
| f83 | M2 | +0.007 | +0.057 | +68 | +0.001 |
| f77 | M3 | −0.011 | +0.007 | +3 | −0.000 |
| f82 | M3 | +0.381 | +0.077 | +2 | +0.097 |
| f78 | M4 | −0.036 | +0.172 | −3 | −0.021 |
| f81 | M4 | −0.156 | −0.019 | −37 | +0.010 |
| f79 | M5 | +0.170 | +0.061 | +20 | +0.034 |
| f80 | M5 | −0.046 | −0.011 | +82 | +0.002 |
| f103 | T1 | +0.000 | −0.028 | +22 | −0.000 |
| f104 | T2 | +0.041 | −0.059 | −13 | −0.008 |
| f115 | T2 | +0.171 | +0.051 | +38 | +0.029 |
| f105 | T3 | +0.109 | +0.047 | −34 | +0.017 |
| f114 | T3 | +0.046 | +0.066 | +61 | +0.010 |
| f106 | T4 | +0.008 | +0.072 | −3 | +0.002 |
| f113 | T4 | −0.010 | −0.090 | +25 | +0.003 |
| f107 | T5 | +0.141 | +0.027 | +32 | +0.012 |
| f112 | T5 | −0.167 | −0.029 | +1 | +0.016 |
| f108 | T6 | +0.113 | +0.227 | −162 | +0.084 |
| f111 | T6 | +0.244 | +0.011 | +75 | +0.009 |

The same plus/minus sign of both differences is found in 15 of 21 folios. It is carried by f82 (+0.097), f108 (+0.084) and f76 (+0.059), together +0.240 of +0.326. **f108:** the verso has 162 words more than the recto and at the same time a lower `ch` (by 0.227, the largest difference of `ch` of all folios) and a lower `i` (by 0.113); it is the same long page f108v that carries the mirror and the density of quire T. Without f108 (afterwards): r +0.312, p 0.0276 (20 folios); so it does not make the result by itself. At f76 a lower `i` goes with the longer page (−0.566 at +174 words), at f75 and f78 the differences go against each other.

**Prediction against the result.** "The link partly stays" and "undecided" fit; (2) came out in the band (+0.326, p 0.012), (1) weaker than expected (+0.247, p 0.077 instead of p < 0.05).

**What this changes at point 7 above.** The sentence "the firmest number of the experiment and a double leaf is not needed for it" does not hold at that strength: the correlation +0.633 is for the most part the same arc of the quire as the mirror. The separate link of pages is at most half and undecided.

## Continuation B: `k_share` by double leaves, two nulls

### Registration (2 Dec 2026 02:03 CET, before the first number under the circular null)

The first run unexpectedly found a mirror of `k_share` in A (hand 1, 17 double leaves in 5 quires, p 0.0059) and in B (M + T, p 0.0051) against folios dealt in the quire. That null does not hold what is known: neighbouring pages are similar in `k`/`t` (I202) and the inner double leaf is two neighbouring folios. Script `workbench/b0/2026-12-02_dvojlist/bifolio_k_share.py`.

Statistic as in the main test (without first lines; with all on the side), two nulls side by side: folios dealt in the quire (10,000 draws) and a **circular shift** by the order of folios of the quire, all combinations of shifts of the quires, exactly. A quire with L folios gives only L / 2 different pairings (a shift by L / 2 returns the same pairs):
- **A:** quires A (8 folios, 4 pairings), B (6, 3), C (8, 4), D (6, 3; double leaf 2 is in language B, the circle goes over the remaining folios), G (6, 3): 432 different combinations, smallest attainable p 0.0023;
- **B:** M (10 folios, 5 pairings), T (12, 6): 30 combinations, **smallest attainable p 0.0333**. Under the circular null B therefore cannot give p < 0.01, whatever is in the data.

**Verdict in advance:** "double leaf" when p under the circular null < 0.01; "neighbourhood, not double leaf" when it is > 0.1 and at the same time the null with dealt folios gave < 0.01; otherwise "undecided". For B "double leaf" is unattainable.

**Check** on the words of the quires dealt among the pages of the quire, 20 draws, A and B separately: nothing planted; memory of neighbouring folios without a double leaf (a random walk over folios, step 1 sd of the real folios of the quire, `t` ↔ `k`); a setting per double leaf ±2 sd. Test without the manuscript: A nothing 0 of 20, walk 0 of 20, double leaf 16 of 20 under the circular null (under dealt folios 20 of 20); B nothing 0 and walk 0 of 20 (at p < 0.05: 1 and 0), double leaf under the circular null at p < 0.05 15 of 20, at p < 0.01 necessarily 0. The walk does not report even under the null with dealt folios (0 of 20 in A and B): a plain memory of neighbours does not make a false mirror even there.

**Prediction.** B will not reach p < 0.01 under the circular null. A: circular p between 0.01 and 0.1, so "undecided" with a lean to neighbourhood, because in M the mirror of `k_share` stood on the adjacent double leaf.

### Result B (2 Dec 2026 02:04 CET; registration `509ecf01…`, 01:03:21 UTC; [bifolio_k_share_run.txt](bifolio_k_share_run.txt))

**Verdict: undecided in A; in B undecidable by this null.** The check passed (the numbers in the registration above, the run repeated them).

| group | r | p, folios dealt | p, circular shift | smallest attainable |
|---|---|---|---|---|
| A, hand 1, `k_share` (17 double leaves, 5 quires) | +0.418 | 0.0061 | 0.0301 | 0.0023 |
| A, with all lines | +0.515 | 0.0021 | 0.0139 | 0.0023 |
| B, M + T, `k_share` (11 double leaves) | +0.596 | 0.0045 | 0.0333 | 0.0333 |
| B, with all lines | +0.506 | 0.0037 | 0.0333 | 0.0333 |
| quire M | +0.343 | 0.1256 | 0.2000 | 0.2000 |
| quire T | +0.807 | 0.0103 | 0.1667 | 0.1667 |

In A the circular null could give p < 0.01 and did not (0.0301; 13 of 432 combinations of shifts are at least as good), but it is not above 0.1 either: "undecided". In B the real pairing is the best of all 30 combinations (in M the best of 5, in T of 6), more that null cannot say. The same on the side for `ch_share` in B (r +0.764, circular p 0.0333 = the smallest) and `i_mean` (0.0667, second best of 30); in A `i_mean` 0.0301, `n_words` 0.0278, `ch_share` 0.5046, `e_mean` 0.1250.

"Neighbourhood, not double leaf" it is not: the similarity of neighbouring folios in `k_share` is small (within quires r +0.130, +0.128, +0.432, −0.686, −0.099 in A; +0.048 in M, +0.199 in T) and a planted memory of neighbours does not make a mirror under either null (0 of 20).

`k_share` by folio in the order of the book: quire A 0.731 0.550 0.652 0.360 | 0.314 0.581 0.554 0.592; quire C 0.698 0.788 0.426 0.283 | 0.409 0.650 0.706 0.642; quire T 0.633 0.660 0.554 0.684 0.735 0.792 | 0.723 0.689 0.699 0.514 0.670 0.692. In quires A and C `k` is low in the middle of the quire (0.28 to 0.43 against 0.55 to 0.79 at the edges), in T on the contrary high in the middle and a dip at f105 and f114 (0.554 and 0.514, double leaf 3). Again a course over the quire symmetric around the middle, this time in language A too.

**Prediction against the result.** Fits: B did not reach p < 0.01, A between 0.01 and 0.1. The lean to neighbourhood does not fit: neighbouring folios are not similar.

**Limit common to A and B.** A symmetric course of a quantity over the quire and a setting per sheet give the same statistic; with today's binding they are told apart only by a quire where the order of folios and the composition of the sheets do not go together (shuffled or badly bound), and I did not look for that.
