# Pairs of marks from the wheel and groups of signs from f66r in ordinary text

Working notes on hypothesis 9 of RemoteFox from the page `remotefox_analyza_kola.md` ("try to crush, for the same scribe, the statistics of those letter pairs from the potential rewrite rules, do we see over the text that something is going on with those pairs?"). Night branch of 8 Oct 2026, measured by an agent. It is not written into the file `remotefox_analyza_kola_pokusy.md` nor into `docs/FACTS.md`; the numbers are copied from `data/results/2026-10-08_mark_pairs_in_text/mark_pairs_in_text_run.txt`.

## Result

**Weak. The text with pairs from the wheel does nothing that it would not do with other pairs of similar signs, except for one thing, and that is not rewriting: the two signs of a pair stand in words next to each other, in the order in which they are written on the wheel (`ol`, `ok`, `od`, `ar`, `ly`, `sy`). All hands do this the same, hand 1 no more than hands 2 and 3. After multiplying by the number of cells tried nothing stands out. About substitution, dressing and the place in the line it says little: the check showed that a rule of the strength the wheel could have is not visible in those measures.**

The three strongest things:

1. **Pairs from the wheel are neighbours inside words.** The average rank of the wheel's pairs among the comparison pairs (0 lowest, 1 highest, 0.5 middle) in the measure "next to each other in a word, in written order" is 0.74 to 0.79 for hand 1 (p 0.004 to 0.036 in six forms of the text), 0.74 to 0.77 for hand 2 (0.011 to 0.031), 0.70 to 0.75 for hand 3 (0.018 to 0.068), 0.66 to 0.80 for hand 5 and 0.68 to 0.76 in the whole text. It is the only measure of 56 that holds in all six forms (for hand 1, hand 2 and the whole text). Median p 0.015 to 0.021; multiplied by 1,288 families it is 1. But it was the only measure that I named before the first run as the closest.
2. **Hand 1 does not differ from hands 2 and 3.** The difference of level hand 1 minus hand 2 is in the same measure −0.02 to +0.05 (p 0.598 to 0.814), hand 1 minus hand 3 +0.04 to +0.10 (p 0.279 to 0.786). Of 168 families "two hands × measure" none holds; under 0.05 are 2 cells (hand 1 minus hand 2), 7 (hand 1 minus hand 3) and 1 (hand 2 minus hand 3, where nobody wrote the wheel), each time of about 300.
3. **Groups from f66r, on the contrary, are signs that substitute for each other in words.** In the measure "substitution anywhere in the word" (how many frames, i.e. words with one sign taken out, carry both signs) the groups from f66r have a level of 0.64 to 0.69 for hand 1, 0.66 to 0.76 for hand 2, 0.68 to 0.74 for hand 3 and 0.68 to 0.77 in the whole text (p 0.009 to 0.205; for hand 3 median 0.025, multiplied by families 1). The wheel's pairs are in the same measure under the middle (0.39 to 0.45 for hand 1) and the groups from f66r are in adjacency in the middle (0.49 to 0.54). A trace, not a finding: I did not predict it and after multiplying it does not hold.

How much was tried: 56 measures per pair, two sets of pairs (wheel, f66r), five texts (hands 1, 2, 3, 5 and the whole text), six forms of the text, for each cell level and spread, plus three pairs of hands. There are 5,951 cells with a result, the smallest p among them 0.001, multiplied by 1. I adjusted the instrument twice after the check (below); the first version is in `data/results/2026-10-08_mark_pairs_in_text/mark_pairs_in_text_run_first.txt`.

## What is new compared with I37, I38 and I68

| write-up | what it measured | what is added here |
|---|---|---|
| I37 | substitution of one sign at the edge of a word, over the whole text, without a check, against all pairs of common signs | hands separately; substitution also anywhere in a word; comparison only with pairs of similarly frequent signs in similar places; a test of the group as a whole; a planted check that showed that this measure hardly sees substitution; twins by place (line, page) |
| I38 | the last mark of a group against the first sign of a word **on the wheel** | here both marks of a pair are against each other **in the text**: next to each other in a word, at the seam, at the edges of a word, in neighbouring words and lines |
| I68 | the frames `o…od` and `l…ol` (two examples) in the book | the dressing "first sign + core + both signs" for all pairs, against the edges and against words with the same core; for `o d` and `l o` the same comes out as in I68 (there are as many dressed words as chance gives, or fewer) |

Completely new are: groups from f66r, the difference hand against hand, measures along the line, paragraph and page, and a check with a planted rule for each measure.

## What I tried

**Text.** Paragraph text without f57v and f66r, six forms (`metrics.STACKS`), nothing is merged (`f` and `p`, `k` and `t`, `sh` and `ch` stay separate, because the marks distinguish them).

| text | words (fewest to most over six forms) | common signs | wheel pairs to measure | f66r pairs to measure |
|---|---|---|---|---|
| hand 1 | 10,246 to 12,153 | 22 to 25 | 10 to 11 of 12 | 8 of 8 |
| hand 2 | 10,633 to 13,126 | 22 to 23 | 10 of 12 | 8 of 8 |
| hand 3 | 11,591 to 14,774 | 22 to 23 | 10 of 12 | 8 of 8 |
| hand 5 | 569 to 723 | 12 | 7 of 12 | 5 of 8 |
| whole text | 34,100 to 42,031 | 24 to 27 | 10 to 11 of 12 | 8 of 8 |

**Pairs.** From the wheel `o d`, `l o`, `s y`, `l g`, `f o`, `a r`, `v r`, `o k`, `l y`, `y f` and from the triple `d o l` the neighbouring `d o` and `o l`. From f66r the neighbouring pairs of groups: `y o`, `s sh`, `y d`, `d o`, `sh y`, `d s`, `s f`, `r t`.

**What the test says nothing about.** `v r` and `v` with 169 (the text has no `v`), `l g` (only in the text as written, and only for hand 1 and the whole text; after cleaning `g` disappears), from f66r `f 169`, `c 172`, `x t`, `x air d`, `o 172 l`, `o x p` and `f f` (two equal signs are not a pair). For hand 5 in addition `s y`, `f o`, `y f`, `s sh`, `d s`, `s f` (few `s` and `f`). The wheel set has both orders for two pairs (`o d` and `d o`, `l o` and `o l`), because the triple `d o l` contains them backwards.

**Measures** (56 per pair, each over all six forms):

- two signs together, seen against the product of the edges, in both orders: next to each other in a word; the last two signs of a word; the first two signs of a word; the seam (end of a word, start of the next); the edges of a word (first and last sign); the starts of two words in a row; the ends of two words in a row; the starts of two lines under each other; the edges of a line;
- next to each other in a word, the seam and the edges of a word again as the difference between a place and the rest (first word of a line, last word of a line, first line of a paragraph) and as the fluctuation between pages;
- substitution: how many frames carry both signs, at the start of a word, at the end and anywhere;
- twins (two words that differ by one sign): on the same page, in the same line, in lines under each other; which form gives preference to the first word of a line, the last word, the first line of a paragraph; fluctuation of the share of forms between pages;
- dressing: words that begin with the first sign and end with both, against the edges and against words with the same core, in both orders.

**Comparison.** Each pair is ranked among pairs of similarly frequent signs (at most four times more or fewer) standing in similar places of a word (the shares start / inside / end / alone differ at most by 0.3). For hand 1 these are for example for `o` the signs `e`, `a`, `k`, for `y` the signs `l`, `r`, `n`, for `d` the signs `ch`, `sh`; `s` has no similar sign, so pairs with `s` are ranked among three to four. The group as a whole: the average rank (level) and the average distance of the rank from the middle (spread) against the same set of pairs remapped onto other signs of the text (every sign of the set replaced by another, in all pairs the same), 20,000 times, at a small p a million times. The remapping holds how the pairs of the set share signs (`o` is in six of ten).

**Hand against hand.** The level of the set in hand 1 minus the level in hand 2 (and 3; hand 2 minus hand 3 for comparison), against the same difference for the set remapped onto other signs. What the script does with a pair in all hands is subtracted.

## Prediction

Written in the docstring of the script before the first run: the group of the wheel does not stand out in anything after multiplying; closest will be adjacency in a word in written order, with p 0.05 to 0.2, and the same in all hands; substitution, twins and dressing do not stand out; f66r does not stand out in anything; the checks find a rule planted in a fifth of lines for adjacency, the seam, substitution and dressing, for the first line of a paragraph not.

**It came out in the main thing, in two things not.** Adjacency is really the only one and it is in all hands; it came out stronger than I expected (p 0.004 to 0.036 for hand 1 instead of 0.05 to 0.2). For f66r I expected nothing and there is a concordant tilt to interchangeability. And I estimated the checks wrongly: the test does not see substitution and dressing in a fifth of lines.

## Numbers

### Group of the wheel: level in six forms of the text (range) and p

| measure | hand 1 | hand 2 | hand 3 | whole text |
|---|---|---|---|---|
| next to each other in a word, written order | 0.74 to 0.79 (p 0.004 to 0.036) | 0.74 to 0.77 (0.011 to 0.031) | 0.70 to 0.75 (0.018 to 0.068) | 0.68 to 0.76 (0.017 to 0.091) |
| next to each other in a word, reversed order | 0.61 to 0.72 (0.051 to 0.379) | 0.60 to 0.68 (0.059 to 0.305) | 0.62 to 0.74 (0.028 to 0.272) | 0.65 to 0.71 (0.049 to 0.172) |
| last two signs of a word, written order | 0.63 to 0.79 (0.037 to 0.357) | 0.73 to 0.76 (0.050 to 0.098) | 0.72 to 0.77 (0.034 to 0.116) | 0.70 to 0.76 (0.043 to 0.133) |
| first two signs of a word, written order | 0.73 to 0.81 (0.007 to 0.074) | 0.61 to 0.74 (0.039 to 0.324) | 0.56 to 0.73 (0.047 to 0.541) | 0.67 to 0.71 (0.061 to 0.143) |
| seam: end of a word, start of the next | 0.66 to 0.73 (0.077 to 0.183) | 0.58 to 0.66 (0.213 to 0.581) | 0.58 to 0.65 (0.232 to 0.532) | 0.59 to 0.67 (0.160 to 0.527) |
| edges of a word: first and last sign | 0.47 to 0.65 (0.280 to 0.787) | 0.51 to 0.59 (0.492 to 0.848) | 0.48 to 0.61 (0.330 to 0.920) | 0.51 to 0.58 (0.569 to 0.954) |
| starts of two words in a row | 0.42 to 0.68 (0.155 to 0.527) | 0.33 to 0.47 (0.158 to 0.814) | 0.50 to 0.55 (0.705 to 0.963) | 0.45 to 0.58 (0.476 to 0.980) |
| substitution anywhere in a word | 0.39 to 0.45 (0.441 to 0.703) | 0.38 to 0.47 (0.362 to 0.876) | 0.42 to 0.50 (0.742 to 0.984) | 0.40 to 0.47 (0.402 to 0.942) |
| twins on the same page | 0.34 to 0.52 (0.225 to 0.841) | 0.35 to 0.64 (0.287 to 0.943) | 0.51 to 0.65 (0.258 to 0.913) | 0.38 to 0.56 (0.380 to 0.973) |
| twins in the same line (against the page) | 0.26 to 0.64 (0.115 to 0.689) | 0.29 to 0.55 (0.167 to 0.999) | 0.42 to 0.50 (0.560 to 0.938) | 0.27 to 0.46 (0.107 to 0.753) |
| dressing: first sign + core + both signs | 0.32 to 0.51 (0.269 to 0.826) | 0.42 to 0.55 (0.368 to 0.792) | 0.40 to 0.61 (0.312 to 0.805) | 0.46 to 0.66 (0.244 to 0.858) |

Summary of the wheel's group (cells "measure × form" with a result and how many of them have p under 0.05; at pure chance 5 %):

| hand | cells | level p < 0.05 | level p < 0.01 | spread p < 0.05 | spread p < 0.01 |
|---|---|---|---|---|---|
| hand 1 | 329 | 20 (6.1 %) | 3 (0.9 %) | 7 (2.1 %) | 2 (0.6 %) |
| hand 2 | 321 | 10 (3.1 %) | 0 | 2 (0.6 %) | 0 |
| hand 3 | 334 | 9 (2.7 %) | 0 | 3 (0.9 %) | 0 |
| hand 5 | 79 | 2 (2.5 %) | 1 (1.3 %) | 1 (1.3 %) | 0 |
| whole text | 336 | 9 (2.7 %) | 0 | 4 (1.2 %) | 0 |

Families where the level lies in at least five forms on the same side with p under 0.05: three of 560, all "next to each other in a word, written order" (hand 1 median p 0.017, hand 2 0.015, whole text 0.021).

### Single pairs of the wheel: adjacency in a word

Hand 1, text as written; seen / expected from the product of the edges, and the rank from the top among comparison pairs:

| pair | next to each other in written order | in reversed order |
|---|---|---|
| `o l` | 1,970 / 572.1, 1st of 16 | 97 / 122.4, 5th of 13 |
| `o k` | 1,169 / 384.5, 2nd of 20 | 400 / 413.7, 8th of 20 |
| `o d` | 886 / 300.8, 3rd of 12 | 243 / 538.5, 8th of 12 |
| `a r` | 504 / 177.4, 3rd of 24 | 87 / 27.9, 3rd of 19 |
| `l y` | 89 / 67.6, 2nd of 9 | 7 / 57.8, 4th of 9 |
| `s y` | 54 / 45.0, 1st of 4 | 10 / 10.2, 2nd of 3 |
| `f o` | 26 / 16.6, 3rd of 16 | 34 / 12.2, 1st of 16 |
| `y f` | 5 / 1.2, 2nd of 5 | 8 / 9.2, 3rd of 16 |
| `l o` | 97 / 122.4, 5th of 13 | 1,970 / 572.1, 1st of 16 |
| `d o` | 243 / 538.5, 8th of 12 | 886 / 300.8, 3rd of 12 |

A direct count by another route (without the script, just a sum of pairs of signs in the words of hand 1) gives the same numbers: `ol` 1,970 against 572.1, `ok` 1,169 against 384.5, `od` 886 against 300.8, `ar` 504 against 177.4.

The rank of a pair among the comparison ones in percent (0 lowest, 100 highest), median over forms:

| measure, hand | `o d` | `l o` | `s y` | `f o` | `a r` | `o k` | `l y` | `y f` | `d o` | `o l` |
|---|---|---|---|---|---|---|---|---|---|---|
| next to each other, written order, hand 1 | 76 | 63 | 88 | 91 | 85 | 88 | 83 | 70 | 42 | 96 |
| next to each other, written order, hand 2 | 69 | 52 | 85 | 71 | 95 | 89 | 79 | 81 | 45 | 84 |
| next to each other, written order, hand 3 | 71 | 47 | 83 | 62 | 91 | 88 | 77 | – | 53 | 72 |
| next to each other, written order, whole text | 74 | 39 | 85 | 72 | 91 | 90 | 75 | 81 | 50 | 85 |
| next to each other, reversed order, hand 1 | 42 | 96 | 31 | 95 | 86 | 63 | 22 | 79 | 76 | 63 |
| last two signs of a word, hand 1 | 91 | 50 | 88 | – | 85 | 90 | 84 | – | 29 | 82 |
| first two signs of a word, hand 1 | 72 | 62 | 83 | 91 | 96 | 85 | 73 | 50 | 48 | 84 |
| substitution anywhere in a word, hand 1 | 34 | 49 | 38 | 38 | 21 | 66 | 42 | 46 | 34 | 49 |

Single pairs are not at the edge of the ranking more often than an arbitrary pair of common signs: in the lowest or highest tenth of the ranking in all forms are 38 of 744 judged cells "pair × measure × hand" (5.1 %), for an arbitrary pair 1,493 of 20,466 (7.3 %). For f66r 28 of 672 (4.2 %).

### Dressing for two pairs from the examples on the wheel

Words of four glyphs and more that begin with the first sign and end with both in either order; seen / expected from the product of the edges:

| pair | hand 1, as written | whole text, as written |
|---|---|---|
| `o d` (`o…od`, `o…do`) | 14 / 14.0 | 22 / 33.0 |
| `l o` (`l…ol`, `l…lo`) | 5 / 4.9 | 36 / 65.3 |
| `o l` (`o…ol`, `o…lo`) | 228 / 162.7 | 397 / 371.3 |

Both frames from the wheel are in the text as frequent as chance gives, or rarer (the same as I68).

### Groups from f66r

Level of the group in six forms (range) and p:

| measure | hand 1 | hand 2 | hand 3 | hand 5 | whole text |
|---|---|---|---|---|---|
| substitution anywhere in a word | 0.64 to 0.69 (0.088 to 0.205) | 0.66 to 0.76 (0.024 to 0.111) | 0.68 to 0.74 (0.014 to 0.072) | 0.57 to 0.72 (0.074 to 0.438) | 0.68 to 0.77 (0.009 to 0.088) |
| next to each other in a word, written order | 0.49 to 0.54 (0.792 to 0.938) | 0.43 to 0.49 (0.509 to 0.912) | 0.43 to 0.54 (0.494 to 0.936) | 0.39 to 0.46 (0.452 to 0.798) | 0.46 to 0.56 (0.632 to 0.984) |
| seam: end of a word, start of the next | 0.45 to 0.53 (0.694 to 0.983) | 0.49 to 0.61 (0.447 to 0.980) | 0.50 to 0.57 (0.579 to 0.996) | one form, 0.46 | 0.44 to 0.51 (0.607 to 0.978) |

The only f66r family that holds in at least five forms: substitution anywhere for hand 3 (levels 0.68 / 0.71 / 0.71 / 0.71 / 0.74 / 0.74, median p 0.025, multiplied by families 1).

Substitution anywhere by pairs: rank in percent (median over forms) and the number of common frames in the whole text as written (seen / expected, rank from the top):

| pair | hand 1 | hand 2 | hand 3 | whole text | common frames, whole text |
|---|---|---|---|---|---|
| `y o` | 84 | 88 | 85 | 83 | 512 / 710.8, 3rd of 15 |
| `s sh` | 50 | 67 | 83 | 67 | 92 / 36.1, 2nd of 3 |
| `y d` | 54 | 75 | 81 | 74 | 240 / 352.9, 5th of 18 |
| `d o` | 34 | 33 | 60 | 46 | 261 / 573.6, 15th of 25 |
| `sh y` | 68 | 72 | 78 | 85 | 92 / 144.6, 3rd of 9 |
| `d s` | 83 | 92 | 90 | 90 | 279 / 88.0, 1st of 6 |
| `s f` | 50 | 46 | 21 | 44 | 40 / 8.0, 3rd of 5 |
| `r t` | 94 | 94 | 88 | 90 | 124 / 86.4, 4th of 32 |

What it may be: `y`, `o`, `d`, `s`, `sh` are signs with which words and lines begin and which alternate before the same remainder of a word; a column of signs on f66r would then be an enumeration of such signs, not pairs of neighbours. It is a reading after looking at the numbers.

### Hand against hand (wheel)

Difference of levels in six forms, p in parentheses:

| measure | hand 1 minus hand 2 | hand 1 minus hand 3 | hand 2 minus hand 3 |
|---|---|---|---|
| next to each other in a word, written order | −0.02 to +0.05 (0.598 to 0.814) | +0.04 to +0.10 (0.279 to 0.786) | −0.02 to +0.05 (0.419 to 0.800) |
| substitution anywhere in a word | −0.07 to +0.06 (0.377 to 0.899) | −0.09 to −0.02 (0.269 to 0.632) | −0.09 to +0.00 (0.175 to 0.806) |
| cells with p < 0.05 | 2 | 7 | 1 |
| measures that hold in at least five forms | 0 of 56 | 0 of 56 | 0 of 56 |

## Check

**The test itself.** The wheel's set remapped onto other signs (a false wheel) on the unchanged text of hand 1, ten remappings of each kind, all 56 measures and six forms:

| remapping | what | cells | p < 0.05 | p < 0.01 |
|---|---|---|---|---|
| onto arbitrary signs | level | 1,286 | 4.7 % | 0.8 % |
| onto arbitrary signs | spread | 1,286 | 5.5 % | 1.3 % |
| onto similar signs | level | 2,019 | 6.4 % | 1.2 % |
| onto similar signs | spread | 2,019 | 5.9 % | 1.3 % |

So the test does not find more than it has; the set on similar signs (as the wheel is) is slightly above 5 %.

**Planted rule.** Into the text of hand 1 (forms as written, separate words, bucket) I planted the rules of the set: in a share of lines (pages, first lines of paragraphs) the rule is kept in 80 % of opportunities. Two sets: the wheel's pairs themselves ("if the wheel's pairs were rules of that strength, would we see it?") and a false wheel `a sh`, `n a`, `s l`, `ckh a`, `ii r`, `a k`, `n l`, `l ckh`, `sh a`, `a n`. First a fifth; when the measure saw it (median p of the level or spread under 0.025), a twentieth was tried, otherwise everything (for pages half). The table says the weakest share at which the test saw the rule; "no" = at neither of the two shares tried; "already without intervention" = the set stands out in the measure even in the unchanged text.

| planted rule | measure | group test: wheel | group test: false wheel | difference against hand 2: wheel | difference against hand 2: false wheel |
|---|---|---|---|---|---|
| after a write b inside a word; in a share of lines | next to each other in a word | already without intervention | 0.20 | no | 0.20 |
| end a word with a penultimate a with -b; in a share of lines | last two signs of a word | 0.05 | 1.00 | no | 1.00 |
| continue a word beginning a- with the sign b; in a share of lines | first two signs of a word | 0.05 | 1.00 | no | 0.20 |
| after a word ending -a begin the next word b-; in a share of lines | seam | 0.20 | 0.05 | no | 0.05 |
| end a word beginning a- with -b; in a share of lines | edges of a word | 1.00 | 0.05 | no | no |
| after a word beginning a- begin the next b-; in a share of lines | starts of two words in a row | 0.20 | 0.05 | 0.05 | 0.05 |
| after a word ending -a end the next -b; in a share of lines | ends of two words in a row | 0.20 | already without intervention | no | no |
| under a line beginning a- begin a line b-; in a share of lines | starts of two lines under each other | 1.00 | 1.00 | 1.00 | no |
| end a line beginning a- with -b; in a share of lines | edges of a line | 1.00 | no | no | no |
| after a write b inside a word; only at the first word | next to each other in a word; first word of a line | no | 0.20 | no | 0.05 |
| after a write b inside a word; only at the last word | next to each other in a word; last word of a line | no | 0.20 | no | 0.20 |
| after a write b inside a word; in first lines of paragraphs | next to each other in a word; first line of a paragraph | no | 0.20 | no | 0.20 |
| after a write b inside a word; in a share of pages | next to each other in a word; fluctuation between pages | no | no | no | no |
| seam; only at the first word | seam; first word of a line | 1.00 | 0.20 | no | no |
| seam; only at the last word | seam; last word of a line | no | 0.05 | no | no |
| seam; in first lines of paragraphs | seam; first line of a paragraph | no | 0.20 | no | no |
| seam; in a share of pages | seam; fluctuation between pages | no | 0.20 | no | no |
| edges of a word; only at the first word | edges of a word; first word of a line | 1.00 | no | no | no |
| edges of a word; only at the last word | edges of a word; last word of a line | 0.20 | no | no | no |
| edges of a word; in first lines of paragraphs | edges of a word; first line of a paragraph | 1.00 | no | no | no |
| edges of a word; in a share of pages | edges of a word; fluctuation between pages | no | no | no | no |
| write a as b anywhere in a word; in a share of lines | substitution anywhere in a word | 1.00 | 0.20 | 1.00 | 0.05 |
| write a as b anywhere in a word; in a share of lines | twins on the same page | no | no | no | no |
| write a as b anywhere in a word; in a share of lines | twins in the same line | no | no | no | 0.05 |
| write a as b anywhere in a word; in a share of lines | twins in lines under each other | no | no | no | no |
| final a write as b; in a share of lines | substitution at the end of a word | no | no | no | no |
| final a write as b; in a share of lines | substitution anywhere in a word | no | no | no | no |
| final a write as b; in a share of lines | twins on the same page | no | no | no | no |
| final a write as b; in a share of lines | twins in the same line | no | 0.20 | no | no |
| final a write as b; in a share of lines | twins in lines under each other | no | no | no | no |
| initial a write as b; in a share of lines | substitution at the start of a word | no | no | no | 0.20 |
| initial a write as b; in a share of lines | substitution anywhere in a word | no | no | no | 1.00 |
| initial a write as b; in a share of lines | twins on the same page | no | no | no | no |
| initial a write as b; in a share of lines | twins in the same line | no | no | no | 0.20 |
| initial a write as b; in a share of lines | twins in lines under each other | no | no | no | no |
| initial a write as b; only the first word | twins: the form with b instead of a; first word of a line | no | no | no | no |
| final a write as b; only the last word | twins: the form with b instead of a; last word of a line | no | 0.20 | no | no |
| a write as b anywhere; in first lines of paragraphs | twins: the form with b instead of a; first line of a paragraph | no | no | no | no |
| final a write as b; in a share of pages | twins: the share of forms; fluctuation between pages | no | 0.20 | no | no |
| after a word with a write its twin with b; in a share of lines | twins in the same line | 0.20 | 0.05 | 0.20 | no |
| after a word with a write its twin with b; in a share of lines | twins on the same page | 0.20 | 0.20 | no | no |
| under a word with a write its twin with b; in a share of lines | twins in lines under each other | 0.20 | 0.05 | no | 0.05 |
| under a word with a write its twin with b; in a share of lines | twins on the same page | 0.20 | 0.20 | no | no |
| dress a word: a + core + a and b; one in a share of lines | dressing | no | 1.00 | no | no |
| dress a word: a + core + a and b; one in a share of lines | dressing at the same core | no | 1.00 | no | no |

A few rows with numbers (level, in parentheses p of the level; median over three forms):

| planted rule and measure | set | without intervention | a fifth of lines | second share | shuffled |
|---|---|---|---|---|---|
| after a write b inside a word; next to each other in a word | false wheel | 0.44 (0.516) | 0.85 (0.001) | a twentieth: 0.74 (0.026) | does not depend on word order |
| after a write b inside a word; next to each other in a word | wheel | 0.79 (0.012) | 0.85 (0.002) | a twentieth: 0.82 (0.003) | does not depend on word order |
| after a word ending -a begin the next b-; seam | wheel | 0.71 (0.081) | 0.83 (0.014) | a twentieth: 0.73 (0.058) | 0.50 (0.749) |
| after a word ending -a begin the next b-; seam | false wheel | 0.29 (0.075) | 0.94 (3.4e-05) | a twentieth: 0.83 (0.005) | 0.67 (0.174) |
| after a word write its twin; twins in the same line | wheel | 0.36 (0.314) | 0.86 (0.005) | a twentieth: 0.78 (0.053) | 0.58 (0.598) |
| a write as b anywhere; substitution anywhere | wheel | 0.41 (0.590) | 0.55 (0.601) | everywhere: 0.78 (0.005) | does not depend on word order |
| final a write as b; substitution at the end of a word | wheel | 0.36 (0.413) | 0.55 (0.896) | everywhere: 0.42 (0.715) | does not depend on word order |
| dress a word; dressing | wheel | 0.42 (0.436) | 0.65 (0.212) | everywhere: 0.73 (0.042) | does not depend on word order |
| dress a word; dressing | false wheel | without a number | 0.78 (0.033) | everywhere: 0.85 (0.012) | does not depend on word order |

What the check says:

- **Adjacency, the seam, starts and ends of neighbouring words and twins written next to each other or under each other the test sees,** for the wheel at a fifth of lines, for the false wheel mostly already at a twentieth. A negative result in these measures therefore weighs something: the rule "after a word ending in `-o` begin the next word with `d-`" kept in a fifth of lines would be visible, and is not (the seam for the wheel 0.66 to 0.73 for hand 1, p 0.077 to 0.183; for hands 2 and 3 and the whole text 0.58 to 0.67).
- **Substitution the test does not see for the wheel.** The rule "final a write as b" in a fifth of lines moves the level of the wheel from 0.36 to 0.55, i.e. to the middle, and with the rule valid everywhere it is 0.42. Substitution anywhere it sees only with the rule valid everywhere (0.78). Reasons: pairs of signs differ in interchangeability by nature more than such a rule adds; the wheel has both orders (`o d` and `d o`, `l o` and `o l`), so the rules cancel each other; and a rule that puts a sign where it does not otherwise stand (final `y` → `f`) has nothing to be compared with among similar signs. A negative result for substitution is therefore weak, as it was in I37.
- **Dressing the test does not see for the wheel** even with one dressed word in every line (0.73, p 0.042 against the threshold 0.025); the number has for dressing at most 6 pairs of 10 and in two forms of the text of hand 1 fewer than four. Weak.
- **Measures by place** (first and last word of a line, first line of a paragraph) for the wheel do not see an intervention mostly even at full strength; for the false wheel at a fifth. Fluctuation between pages is seen by almost nothing. Weak.
- **The form of twins by place** is a measure that changes sign with the order of the pair, and in a set with both orders it cancels in the level; it is read only from the spread and even that did not see an intervention for the wheel. Weak.
- **The difference against hand 2 is not more sensitive than the test of one hand,** as I expected; it sees better only substitution for the false wheel (a twentieth instead of a fifth). That hand 1 does not differ from hand 2 in adjacency (+0.04) has weight only to the extent that an intervention in a fifth of lines would raise the difference for the false wheel to +0.31 (p 0.002), for the wheel itself only to +0.10 (p 0.231).
- **Shuffling** (planted text with words redealt) returns the measures that stand on word order to the middle: seam 0.50, twins in a line 0.58.

## What came out and what not

Came out:

- The wheel's pairs in written order are signs that stand next to each other in words: above the middle of their comparison pairs lie for hand 1 nine pairs of ten and in the whole text eight; `o l`, `o k`, `o d`, `a r` are for hand 1 among the first three. Lowest are `d o` (42 for hand 1) and `l o` (39 in the whole text), i.e. the reversed reading of the same signs, which the triple `d o l` adds to the set.
- It holds equally strongly for the last two signs of a word (0.63 to 0.79) and for the first two (0.73 to 0.81): it is not just about endings. I added those two measures only after the first run, when adjacency came out.
- It holds the same in all hands.

Did not come out:

- The seam between words (the first mark as the end of a word, the second as the start of the next): 0.66 to 0.73 for hand 1, nowhere p under 0.05. This is hypothesis 5 in the form "pairs as a seam" and the check would have seen the rule in a fifth of lines.
- Edges of the same word, starts and ends of neighbouring words, starts of lines under each other, edges of a line: around the middle.
- Substitution and twins: for the wheel under the middle, without standing out. Dressing: around the middle; `o…od` and `l…ol` are in the text as frequent as chance gives, or rarer.
- Nothing changes along a line, paragraph or between pages so that it would hold. Closest: adjacency is for the wheel weaker in the first word of a line and in the first line of a paragraph than elsewhere (0.27 to 0.33, p 0.051 to 0.178, and 0.24 to 0.30, p 0.039 to 0.109, hand 1), but in five forms it is not under 0.05 and the check says that this measure does not see it for the wheel.
- For single pairs one thing repeats across hands: the number of `od` inside words fluctuates between pages more than for the comparison pairs (rank 93 to 98 % for hands 2, 3, 5 and the whole text). One cell of many and probably a favourite of the sheet (H17).

How I read it. Groups of marks on the wheel look in the text like pieces of ordinary words written with spaces (`ar` and `ol` are themselves common words, I37; `d o l` is `dol`), not like a record "write one in place of the other". It fits I38 (a mark and the first sign of the word after it belong together as neighbours inside a word). As a rewriting rule it could be read only so that the rule says "after the first sign write the second", and that is the same as ordinary word construction. The reading "the first sign is replaced by the second" this measurement does not support, but also does not refute, because it sees substitution badly.

## Limits

- Negative results for substitution, dressing, measures by place and fluctuation between pages are weak: the check did not see them for the wheel at realistic strength.
- There are few comparison pairs (3 to 36), for pairs with `s` three to four; the rank of a single pair is coarse and the test says almost nothing about a single pair. Only the group has weight.
- The wheel's set has ten measurable pairs and `o` is in six of them; the remapping onto other signs holds that, but ten pairs are ten pairs.
- What a "similar sign" is (four times, 0.3) I set by the table of signs before the first run and did not change. Other limits give other comparison sets; I did not try them.
- I adjusted the instrument twice after the check: a pair gets a number even when the expected is under 2 but the seen at least 5 (otherwise dressing and the edge of a line were without a number); the check reads also the spread and runs also on the wheel itself; two measures were added (the last and first two signs of a word) and the test hand against hand. The main result is the same in the first and in the last version (first run: 0.77 to 0.80 for hand 1).
- Hand 5 has without f66r 569 to 723 words and 12 common signs; about the scribe of folio f66r the test says almost nothing.
- The text is taken by glyphs of the transcription; `sh` and `ch`, `k` and `t`, `f` and `p` are separate. Whether the mark `s` on the wheel is the same sign as `s` in the text (on the wheel `r` and `s` are two hooks), I do not address here.
- A rule that holds only in some state, where the state is not a line, a page or the first line of a paragraph, these measures do not see. A rule that changes a piece of a word (not one sign) neither.
- No independent review. The main numbers (counts of pairs of signs in words) I verified by a direct count by another route.

## What I would try next

1. **Substitution differently.** Instead of "how many frames carry both signs", to look at whether the form with the second sign is tied to a state: lines under the same sign at the start, pages, sheets. That is, a test that sees meaning (like `scripts/archive/analysis/state_from_seam.py`), not frequency; and to plant the rule into a text that a wheel with a state really generates.
2. **The f66r column as an enumeration of interchangeable signs.** The trace says that groups from f66r are signs that alternate before the same remainder of a word. It can be predicted and measured separately: whether a word of the column (`rary`, `fary`, `dary`) with its signs (`y o`, `y o`, `f 169`) gives existing words after substitution at the start; a quick count in I71 says no, but it was without a script.
3. **Groups of marks as words with spaces.** If `a r`, `o l`, `d o l` are pieces of common words, they should be findable in the text as words written across an uncertain space (`o,l`, `a,r`) more often than other pairs; and on the scans to measure whether the gaps between marks on the wheel are the same as between words, or smaller.
4. **A broader comparison.** The same with other limits of similarity (twice, 0.2; without the condition of place) and with merged free forms, to see whether adjacency holds then too.
5. **Independent review** of the script and these notes.

## Files

`scripts/archive/analysis/mark_pairs_in_text.py`, `data/results/2026-10-08_mark_pairs_in_text/mark_pairs_in_text_run.txt` (final run, 299 s on a Raspberry Pi 5, without `Pool`), `data/results/2026-10-08_mark_pairs_in_text/mark_pairs_in_text_run_first.txt` (first version: 52 measures, threshold only by expected count, check only on false wheels).
