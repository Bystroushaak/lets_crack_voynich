# Endings that swap preference sides after the cut: key, preference, or line end?

*Observation, 5 Oct 2026. When the four exclusions of ciphers were re-measured on text with the fused words split ([write-up](vylouceni_po_rezu.md)), one new thing appeared: several similar endings (`al`, `am`, `ar`, `ol`, `or`, `aiin`) "swap places" between two halves of the pages. Here it is decided what this is. Script `scripts/archive/analysis/ending_swap.py`, output `data/results/2026-10-05_ending_swap/ending_swap_run.txt`.*

> !! **Corrected after an independent review ([review](recenze_2026-10-06_b.md), finding 4).** The conclusion "preference, not key" stands for a key over a whole preference side or a whole sheet. The sentence "a key on one page of twelve would be visible" and the whole column "key visible from" are wrong. The power was measured by planting a key into dealt text and comparing with deals without a key. The manuscript, however, is measured against a null made from itself, and that would deal the swapped words onto both sides as well. When the planted text is measured the same way as the manuscript, the key `al` ↔ `am` on one page of twelve gives for hand 3 +0.3 deviations instead of +8.6, on four +6.2 instead of +27.0 and on a whole side +31.8 instead of +69.0. So it is visible only from a third of the pages of one side for hand 3 and from half for hand 2 (11 pages of 22: +8.4, at least +2.0). The column "as if swapped" has the same flaw. What does not depend on the null and still holds: the bound from the place in the line (for pairs with `am` at most 6.2% swapped text of hand 3) and the per-sheet test. New to the bounds: a key after which the seam is only then written is not seen by the test.

## In brief

**It is a preference of words, not a key over a whole preference side or a whole sheet, and the line end is not behind it. A key on a small part of the pages the test does not see.**

| question | answer | the number and its check |
|---|---|---|
| is it a small key (on part of the sheets two endings are renamed)? | **no** for all pairs with `am` and for `al`/`ar`, `ol`/`or` | hand 3, pages without drawings, `al`/`am`: the ending keeps its company at −1.99 bits per word; text with a planted preference and without renaming gives −2.00 ± 0.06; text where `al` ↔ `am` is swapped on a whole side would lie 72 deviations higher (against a null from the same text, as the manuscript is measured, 32) |
| is it a preference (only how often what is written changes)? | **yes** for hand 3; for hand 2 it is the difference between the baths and the herbal | text where nothing is renamed and the pages merely keep their counts of bare pieces and longer words gives in the old test the "swap" `al` ↔ `am` in 34 trials of 40 and a gain of 0.055 ± 0.018; the manuscript has 0.062 |
| is it a side effect of the line end (words in `-am` stand mainly there)? | **no** as line length; for hand 2, however, the swap on the last words of a line stands | for hand 3 both sides have equally long lines (12.54 and 12.44 words after the free cut) and equal `am` at the end of a line (15.7 and 15.6 per thousand words); without the last words the swap of hand 3 stays |
| from where is a planted key visible? | hand 3: from **a third of the pages of one side**; hand 2: from half; for hand 1 the power after the correction has not been recomputed (the old way for `al`/`am` "from a third to a half"). Earlier it said "hand 3 from one page of twelve, hand 2 from a tenth to a fifth"; that was wrong | power measured the same way as the manuscript: planted text against a null from the same text, 60 deals and 8 plants for each strength (review recomputation, careful cut) |
| where the test does not decide | `ain`/`aiin` (both endings have nearly the same company), hand 1 (few words), sheet H2 of hand 3 (34 words) | see the section "What the data do not say" |

## What a sheet's preference is and what "swapping sides" means

**A sheet's preference.** A sheet is a large piece of parchment folded in half. The pages of one sheet resemble each other in how often which ending is written on them: on one sheet many words in `-al`, on another many in `-aiin`. So far the reading holds that it is a preference (frequency), not a key (a different meaning of the shape): line H17 in `docs/FACTS.md`.

**How it was tested.** The pages of one hand are ordered by how much the shares of endings differ and split in half. That I call two **preference sides**. Then on each side separately it is computed with which cores each ending stands (`al` stands after `k` in `okal`, after `ch` in `chal`, or alone). If it is a key and on one side `am` is written where the other writes `al`, then `am` of one side will stand with the cores with which `al` stands on the other side. The test thus pairs the endings of one side with the endings of the other by cores. "Swapping sides" means that the `al` of one side fits the `am` of the other side better than it fits `al`.

On the text as it is written, no ending swapped like this. After the split of the fused words some did, most strongly for hand 3 on pages without drawings: `al` ↔ `am`.

**An example on two sheets of hand 3** (careful cut; lines of at least three words):

| | sheet T6 (f108, f111), 2,713 words | sheet T3 (f105, f114), 1,891 words |
|---|---|---|
| `al` in total | 222 | 106 |
| of which bare `al` (the whole word) | 89 (40%) | 59 (56%) |
| of which in a longer word (`okal`, `qokal`, `chal`) | 133 | 47 |
| `am` in total | 65 | 30 |
| of which bare `am` | 29 (45%) | 9 (30%) |
| `al` as the last word of a line | 19 (9%) | 10 (9%) |
| `am` as the last word of a line | 47 (72%) | 25 (83%) |

On T6 bare `am` is more frequent than `al` (45% against 40%), on T3 the opposite (30% against 56%). The old test makes from each ending one profile "with what it stands", and after the cut a single item prevails in that profile: "stands alone". That is why the `am` of T6 looks to it like the `al` of T3. The last two rows of the table, however, say that nothing was swapped: `am` ends a line on both sheets, `al` on neither.

In the written text this does not happen, because bare pieces are few: on T6 bare `al` is 19% and `am` 15%, on T3 26% and 13%; the order is the same on both sheets.

## Three readings and what each predicts

- **A small key.** On part of the sheets two similar endings are renamed. The renamed ending then takes over everything that belonged to the other: the place in the line, the word before and after, the stems. If `al` were written on T3 instead of `am`, `al` would end the line there in seven cases of ten.
- **Preference.** The sheets differ only in how often which word is written. Each ending keeps its company.
- **Line end** (a hypothesis entered to be refuted). Words in `-am` stand mainly at the end of a line, words in `-ol` and `-or` avoid it ([line end](konec_radku_m.md)). A sheet with shorter lines has more line ends per word, so more `am` and fewer `ol` and `or`; the swap would then be only a shadow of line length. The hypothesis originally also counted on `am` at the end of a line being a rewritten `al` or `ar`. That has meanwhile not been confirmed (ibid.), so nothing here rests on it: a loss of `al` where `am` grows would need proof of its own, and for hand 3 it is not there (see below).

## Why the swap appears only after the cut

The cut separates short pieces that the manuscript writes together with the neighbouring word. The endings in question thereby largely become whole words:

| hand 3 | `al` | `am` | `ar` | `aiin` |
|---|---|---|---|---|
| as written: bare piece | 17% | 12% | 16% | 16% |
| careful cut: bare piece | 39% | 41% | 37% | 34% |
| free cut: bare piece | 34% | 37% | 31% | 28% |

For hand 2 it is 23 to 33% after the careful cut (written text 7 to 17%), for hand 1 17 to 20% (written 6 to 8%). The endings `ol` and `or` are a different case: bare `ol` and `or` are read by the word division as the beginning `o` with the ending `l` or `r`, so "the endings `ol` and `or`" are in the test only the ends of longer words (`chol`, `cheor`) and there are no bare pieces among them.

This merges the profiles of the endings. Measured by the similarity of profiles (1 = identical) on two random halves of the lines of hand 3:

| | `al` with itself and `am` with itself | `al` with `am` |
|---|---|---|
| as written | 0.972 | 0.962 |
| careful cut | 0.994 | 0.993 |
| free cut | 0.994 | 0.993 |

After the cut `al` resembles `am` as much as itself. The pairing is then decided by the third decimal place and a small shift is enough for the endings to "swap".

**What follows for the old test.** On the split text of hand 3 it does not see the renaming `al` ↔ `am` at all: when I swapped both endings on a whole side (in text without preference), it gave a gain of 0.005 ± 0.008, that is, as much as text without a key (0.005 ± 0.005). The manuscript has 0.062. A small key cannot produce such a gain; a preference can (next section).

## The old test on texts with a known answer

Planted preference: the lines of a hand are dealt anew among pages so that each page has the same number of lines with bare `al`, with `al` in a longer word, with bare `am` and with `am` in a longer word as in reality. Nothing is renamed; each word carries its line, so its neighbours and its place. With one deal 84 to 85% of those words end up on another page.

Hand 3, pages without drawings:

| | pairing gain | what "swaps" |
|---|---|---|
| manuscript, careful cut | 0.062 | `al` ↔ `am` |
| planted preference, 40 deals | 0.055 ± 0.018, at most 0.104 | `al` ↔ `am` in 34 of 40 |
| planted key `al` ↔ `am` on one side, without preference | 0.005 ± 0.008 | |
| lines dealt among sides (the old null) | 0.005 ± 0.005 | |
| whole pages dealt among sides | 0.016 ± 0.022 | |
| manuscript, free cut | 0.065 | `al` ↔ `am` |
| planted preference, free cut | 0.043 ± 0.019, at most 0.085 | `al` ↔ `am` in 29 of 40 |

The manuscript lies +0.4 deviations (careful) and +1.2 (free) from the planted preference. The old figure "+10.7 above chance" was against a null that deals individual lines and does not hold the preference of pages; against whole pages it is +2.1 and +3.1.

**Hand 3, all sections:** manuscript 0.028 (careful) and 0.046 (free), planted preference 0.030 ± 0.013 and 0.035 ± 0.017; difference −0.1 and +0.6 deviations.

**Hand 2.** The preference sides are here almost exactly two sections: the baths (sheets M1 to M5) against the herbal and the fold-out folios (D2, E1, E2, F3, G2, N1). Within the baths and within the herbal separately there is no swap: moved 0, only for the baths after the careful cut `ol` ↔ `or` within chance (+0.4 deviations). Between sections: careful cut 0.053 against planted preference 0.068 ± 0.025 (−0.6), free cut 0.105 against 0.045 ± 0.019 (+3.2). With the free cut the preference of pieces thus explains less than half, and this check is moreover weaker than for hand 3: it guards six endings at once, so it moves only 52% of the words to another page. The rest I ascribe to the baths and the herbal writing the endings on different words (in the baths `qokain` is 181 of 456 `ain`, on the other side 10 of 83); that is an estimate, not measured.

**Hand 1.** Nothing above chance: after the careful cut moved 0, after the free cut `al` ↔ `am` with a gain of 0.008 against 0.009 ± 0.009.

## The new test: whose company an ending keeps

**The measure.** For a pair of endings X, Y and two sets of lines I ask of each word in X or Y: does its company fit better with how its own ending behaves in the other set, or the other one? The company is three things outside the word itself: the place in the line (first, inside, before a drawing, last), the last sign of the word before it and the first sign of the word after it. A fourth, the stem of the word, is listed separately. The result is in bits per word: **below zero each ending keeps its company, above zero it has taken over a foreign one.** When the endings in one set are swapped, the number exactly flips its sign.

**Checks.** Planted preference as above (200 deals). Planted key: on top of the planted preference X and Y are swapped on part of the pages of one side (5 to 100%, at least one page; 40 trials for each strength). "Visible" means at least three deviations above the planted preferences in nine trials of ten.

**Hand 3, pages without drawings** (where the swap was strongest):

| pair | manuscript, careful | planted preference | difference | as if swapped | key on a whole side | key visible from |
|---|---|---|---|---|---|---|
| `al` / `am` | −1.99 | −2.00 ± 0.06 | +0.2 | 0.3% ± 1.4% of pages | +72 deviations | one page of twelve |
| `ar` / `am` | −2.68 | −2.70 ± 0.06 | +0.4 | 0.4% ± 1.1% | +94 | one page |
| `al` / `ar` | −0.52 | −0.53 ± 0.02 | +0.7 | 1.0% ± 1.5% | +67 | one page |
| `ol` / `or` | −0.63 | −0.69 ± 0.04 | +1.3 | 3.9% ± 3.0% | +33 | a fifth of the pages |
| `aiin` / `al` | −0.46 | −0.49 ± 0.01 | +2.9 | 3.8% ± 1.3% | +77 | one page |
| `aiin` / `ain` | −0.09 | −0.10 ± 0.01 | +0.5 | 3.3% ± 6.1% | +16 | a third of the pages |

> !! The last three columns of the table do not hold as headed. "Key on a whole side" and "key visible from" are measured against deals without a key; the manuscript is measured against a null from itself. Measured the same way as the manuscript (review recomputation, hand 3, pages without drawings, `al` / `am`): a key on 1 page of 12 gives +0.3 deviations (−0.4 to +1.2), on 2 pages +0.9 (−1.3 to +2.7), on 4 pages +6.2 (+3.5 to +8.7), on 6 pages +9.9, on all 12 +31.8. For `al` / `ar` one page +1.3 and four +5.4; for `ol` / `or` one page −0.8 and six +3.1 (at least +0.1). The reason: a key on one page moves the value from −2.00 to −1.50, but a null made from such text lies at −1.51. The column "as if swapped" measures the distance from a null that contains the swap, and has the same flaw. The first three columns (the value of the manuscript, planted preference, difference) were recomputed by the review and stand.

The free cut gives the same (`al` / `am`: −2.02 against −2.04 ± 0.06, +0.4 deviations; key +73). On written text too (−1.83 against −1.85 ± 0.03): the endings kept their company before the cut and after it, the cut changed nothing in that.

**What the certainty is made of.** For pairs with `am` almost wholly the place in the line (−1.71 of −1.99 bits): `am` is the last word of a line in 71% on one side and in 83% on the other, `al` in 8% and in 10%. For `al` / `ar` and `ol` / `or` the first sign of the next word (−0.44 and −0.63 bits): after `-l` and after `-r` the next word begins differently, and this holds on both sides.

**By sheets.** Each sheet against the other sheets of the hand. For hand 3 no sheet has a number above zero for any pair. If one sheet were swapped whole, for `al` / `am` it would lie at least +15 deviations above its planted preference (the middle sheet +34).

**A bound regardless of the unit of the key.** `am` is for hand 3 the last word of a line in 77%, `al` in 9%. Even if the true `am` always stood at the end of a line and the true `al` never, at most 6.2% of the text of hand 3 could be swapped (hand 2: 5.9%, hand 1: 16.6%; careful cut). This holds for a key by sheets, pages, lines and words.

**Hand 2** (careful cut, all sections): `al` / `am` −1.76 against −1.88 ± 0.05 (+2.5; as 3.1% ± 1.3%; key on a whole side +80, visible from a tenth of the pages; measured the same way as the manuscript a key on 2 pages of 22 gives +0.7, on 7 pages +2.4 and on 11 pages +8.4, at least +2.0, so visible only from half); `ar` / `am` −2.55 against −2.47 ± 0.17 (−0.5); `al` / `ar` −0.34 against −0.41 ± 0.02 (+3.9; as 9.1% ± 2.4%; key +43); `ol` / `or` −0.56 against −0.62 ± 0.06 (+1.0). All deep below zero, but not always exactly at the planted preference; see the next section.

**Hand 1** (careful cut): `al` / `am` −0.87 against −0.72 ± 0.10 (−1.4), `ol` / `or` −0.30 against −0.27 ± 0.02 (−1.1). The test has little power here: a key on a whole side gives only +13 to +25 deviations and is visible, depending on the pair, from a tenth to a half of the pages (for `al` / `am` from a third; power measured the old way, see the warning above; measured the same way as the manuscript nobody has re-measured it for hand 1); one swapped sheet would come out at least +3.1 for `al` / `am`, the middle one +4.9.

## What deviates from the planted preference

Of 219 measured combinations (corpus × hand or section × pair) 22 lie at least three deviations above the planted preference and one below it. Twenty of those 22 are for hand 2. Nowhere is it a takeover of a foreign company; the ending keeps its company, only 4 to 24% less sharply than the preference of counts alone gives (for `aiin` / `ain`, where the test has almost no power, up to 44% comes out).

- **`ain` / `am` for hand 2: +6 deviations, as if 10 to 13% of the pages were swapped.** It is the same on written text (+6.9), so it is not from the cut. The cause is in `am`: in the baths `am` stands only at the end of a line (48 of 50), in the herbal and on the fold-out folios also inside a line (39 of 125). Those `am` outside the line end are `dam` 9 times, `okam` 9 times, `chdam` 4 times and bare `am` 4 times, that is, ordinary words in `am`. If it were a renamed `ain`, `qokam` would have to prevail among them, because in the baths `qokain` is 181 of 456 `ain`; `qokam` is there 2 times. It is thus a looser tie of `am` to the line end in one section, not a renaming.
- **`aiin` / `ain` for hand 2: +2.3 to +3.5, on sheets M3 and M4 a number just above zero (+0.07 to +0.19).** This pair has nearly the same company (−0.04 to −0.10 bits), so the test has no power here: a key on a whole side gives only +8 to +11 deviations, in the baths alone nothing. That `ain` and `aiin` are interchanged between hands and sheets is known (H17, "the number of strokes"); this test adds nothing to it.
- **Sheet H2 of hand 3 (f58r, f58v): +4.5 to +5.5 for `al` / `am`.** The number is still deep below zero (−1.47 against −2.06 elsewhere). `am` stands at the line end there in only 17 cases of 34 (elsewhere 77%), and inside a line they are `ykam`, `okam`, `kam`, `cham`, that is, the stems on which `al` stands there. Page f58 is moreover full of `al` (193 of 969 words after the cut). On 34 words this cannot be decided.

## The line-end hypothesis

**What speaks for it.**

- The assumption holds: `am` is a word of the line end. Among words in `al`, `ar`, `am`, `am` is at the line end 39% / 53% / 62% (hands 1 / 2 / 3), inside a line 10% / 2.7% / 3.5%. Before a drawing that interrupts a line it is for hand 2 5 of 21 (24%) and for hand 1 8 of 54 (15%), that is, in between.
- For hand 3 it is not much, by which the sheets differ in the share of `am`, really behind the place in the line: the agreement of the share of `am` with what the place alone gives is +0.82 (eight sheets), and the variance between sheets falls from 1.20 to 0.37 (1 = draw).
- **For hand 2 the swap on the last words stands.** Without the last word of each line only `ol` ↔ `or` within chance remains after both the careful and the free cut (−0.1 deviations); the loop `aiin` → `al` → `am` vanishes.

**What speaks against.**

- **Line length it is not, for any hand.** Hand 3: the preference sides have 12.54 and 12.44 words per line (free cut; without drawings careful 12.13 and 12.01) and `am` at the end of a line 15.7 and 15.6 per thousand words. What differs between the sides is `al` inside a line: 82.3 against 45.7 per thousand. Hand 2: the side with more `am` has longer lines, not shorter (11.12 against 10.70). Hand 1: the side with longer lines (9.08 against 7.56) has more `am`, the opposite of what the hypothesis expects.
- **The share of `am` by sheets does not follow the share of line ends.** Agreement of the share of `am` with the share of last words: hand 1 +0.39, hand 2 −0.31, hand 3 −0.53 (free cut; it should be positive and strong for all). For hands 1 and 2 the place in the line does not explain the variance between sheets at all: 3.14 → 3.53 and 6.27 → 6.62.
- **For hand 3 the share of `am` hardly moves between sheets** (10 to 17%, variance 1.20), so there is nothing to explain there. The swap for hand 3 is a matter of `al`, not `am`.
- **Without the last words the swap of hand 3 stays**, only `am` (which is almost absent inside a line) is replaced by `ar`: `al` ↔ `ar`, gain 0.019 and 0.022, +5.3 and +7.1 deviations against dealt lines (pages without drawings, careful and free). On the last words alone nothing is swapped (moved 0).
- **For hand 2 what the line ends with differs, not how many ends there are.** `am` ends 6.0% of the lines in the baths (48 of 796) and 21.7% of the lines on the other side (86 of 396). That is the section's preference at the line end.
- **`ol` ↔ `or` and `aiin` the hypothesis does not have to explain and does not explain**: `ol` ↔ `or` stays even without the last words, and for hand 1 after the free cut without the last words `aiin` ↔ `al` is swapped (+9.8 deviations).

**What would have to hold for the hypothesis to be right, and how it turned out.** (1) Without the last words the swap vanishes: for hand 2 yes, for hands 1 and 3 no. (2) The share of `am` by sheets follows the share of line ends: no for any hand. (3) The preference sides differ in line length: for hands 2 and 3 no, for hand 1 yes, but in the opposite direction. As a "shadow of line length" the hypothesis thus holds nowhere; a weaker form ("the swap for hand 2 is a matter of `am` at the line end, of which there is more in the herbal") holds.

**The same for `ol` and `or` against `al`, `ar`, `am`.** Words in `-ol` and `-or` avoid the line end and words in `-al`, `-ar`, `-am` converge there, so line length could move one group against the other between sheets too. It does not: the share of `al` + `ar` + `am` among those five endings differs a lot between sheets (variance 5.6 to 9.9 on written text, 5.8 to 9.7 after the free cut; 1 = draw), but it does not go with the share of line ends (agreement +0.04 / −0.30 / −0.35 for hands 1 / 2 / 3 on written text) and the place in the line takes nothing from the variance for hands 2 and 3 (9.88 → 10.19 and 5.61 → 5.88). For hand 1 it takes a tenth (8.79 → 7.78).

**On line A30.** I split the families of shapes in `-r`, `-l`, `-m` by the last vowel of the stem before the re-measurement came in the [document on the line end](konec_radku_m.md), and the same came out as there: the same weight of the family at the line end and inside (270 and 275 per thousand words) is the sum of two opposite movements.

| families (all hands), per thousand words: last word / inside | shape in `-m` | shapes in `-r`, `-l` | family |
|---|---|---|---|
| all stems (88 families) | 114 / 6 | 156 / 269 | 270 / 275 |
| stem in `a` (`da-`, `oka-`; 34 families) | 91 / 4 | 89 / 104 | **179 / 108** |
| stem in `o` (`cho-`, `o-`; 42 families) | 19 / 2 | 59 / 151 | **78 / 152** |

At the line end words in `-am` grow and words in `-ol` and `-or` decrease; words in `-al` and `-ar` decrease by only 15. That `am` is a rewritten `al` or `ar` does not follow from this, and no conclusion here rests on it. The numbers differ a little from the other document, because here only families with an ordinary stem are included (as in A30), there all words.

## What the data do not say

- **Pairs with the same company.** Where two endings behave nearly the same (`aiin` / `ain`: −0.04 to −0.10 bits), renaming cannot be told from preference by anything measured here. For `aiin` / `ain` a key is visible only from a third of the pages, for hand 2 not at all (power measured the old way; see the warning above).
- **A key on a small part of the text.** For hand 3 below a third of the pages of one side, for hand 2 below a half; a key on one or two pages of hand 3 the test by sides does not see at all. For hand 1 the power after the correction has not been recomputed. The bound from the place in the line (at most 6% of the text for `al` / `am`) holds only for pairs with `am`. Missing is a per-page test (each page against the others), which would have power for a small key.
- **A key after which the seam is only then written.** A planted key swaps the name of the ending and leaves the word where it stood, with the same neighbours. For pairs without `am` (`al` / `ar`, `ol` / `or`) the whole power of the test is made by the first sign of the next word. But we read the seam as a habit of writing: the next word follows what is written. If the scribe wrote `ar` instead of `al` on some pages, the next word would follow the written `r` and the test would see nothing. What is excluded is thus a key that renames finished text, not a key after which the seam is only then written.
- **A key that also changes the place in the line.** The test rests on the renamed ending staying where it was in the line. Whether `am` at the line end is a different word or a differently written `al` or `ar`, this test does not settle and does not need to know: it takes the tie of `am` to the line end only as the company of the ending, by which it is recognised that nothing was swapped between sheets.
- **The planted preference holds only the counts of four kinds of words on a page** (bare and longer X and Y). A difference between sides in how firmly one ending holds its place (hand 2, `am` inside a line) shifts it in the same direction as a weak key. Telling them apart was possible only by looking at stems, not by a measure.
- **For hand 2 after the free cut** the planted preference of pieces does not produce the old gain whole (0.045 ± 0.019 against 0.105). That the rest is the difference between the baths and the herbal is an estimate.
- **Hand 1** has few words in `am` for everything (158) and many small sheets; a negative result is there "weak", not "excluded".
- The null of the old test (lines dealt among sides) overstates: +11.2 against it is +2.1 against whole pages and +0.4 against the planted preference.

## Where this differs from earlier write-ups

- `docs/pozorovani/vylouceni_po_rezu.md`, section 4: "Probably what differs between pages is how often which piece stands alone." The direction is right (preference), the detail not: bare `al` is equally frequent on both sides (30.7 and 29.1 per thousand words), what differs is `al` in longer words (64.6 and 25.5).
- Ibid. and in `SIFRA.md`, `TODO.md`, `EXPERIMENTY.md`: "with the free cut above chance for hands 2 and 3 (+4.7 and +7.9), on pages without drawings +10.7". That is against dealt lines. Against the planted preference hand 3 is at +0.4 to +1.2, hand 2 after the free cut at +3.2.
- The numbers here are from the corpora of `scripts/corpus.py` (cleaned text and then the cut), the re-measurement read only the cut. Hence they differ slightly: pages without drawings +11.2 and +11.7 instead of +10.7 and +8.5; hand 3 free +4.9 instead of +7.9; hand 2 free +3.6 instead of +4.7 and moved 6 instead of 5 (`ain` was added).
- `docs/FACTS.md` A30 and the write-up "Is a sign added at the line end, or do other words stand there?": the reading "`m` stands in place of `r` or `l`" does not hold as written; in detail in the [document on the line end](konec_radku_m.md), here only the agreeing table above.
- `HYPOTHESES.md`, "A key that switches": the sentence "The pairing of endings and cores between pages and sheets (H17) was not re-measured after the cut" no longer holds; and "a weak key on a small part of words the tests do not see" now has a number (see "What the data do not say").

## How to run it

```
cd data && PYTHONPATH=../scripts uv run --project .. python ../scripts/archive/analysis/ending_swap.py > ending_swap_run.txt
```

Four parts, each can be run separately (`pieces`, `old`, `company`, `lineend`); the whole run takes about four minutes on one core. Text: lines of paragraphs of at least three words, hands 1 to 3, four corpora (as written, cleaned, carefully and freely split). `t`→`k`, `f`→`p`, `sh`→`ch`, `cth`→`ckh`, `cfh`→`cph` are merged as in `scripts/archive/analysis/group_keys.py`; `ii` with `i` is **not** merged, so that `ain` and `aiin` stay separate.
