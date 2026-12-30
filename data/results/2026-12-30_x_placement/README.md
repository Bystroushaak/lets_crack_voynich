# Where `x` stands in the running text: late in the paragraph, in long paragraphs, late in the line?

```toml
date = "2026-12-30"
name = "x_placement"
family = ""
what = "Every word with x in the running text of paragraphs (f57v, labels and circular texts apart), with its place in the paragraph and the line, against words drawn from the same pages."
question = "The wheel has x seven times (four times in the row of ring 2, at place 6 between v and k; once on ring 3; twice on ring 4; I228), the book writes it rarely. If it is rare because the wheel reaches that place only when it has stepped far, x should stand late in a paragraph, in long paragraphs and late in a line. Does it?"
measure = "Over the words with x in the text of paragraphs (one count per word): mean relative line in the paragraph (i - 0.5) / L, mean paragraph length L in lines, mean relative word in the line (k - 0.5) / n, share on the first line of the paragraph."
null = "For every x word one word drawn uniformly from the paragraph text of the same page, 10,000 times; the same code computes the four measures. One-sided p in the predicted direction."
control = "Planted: as many marks as x words, on the same pages, on the last line of a paragraph at least as long as the median paragraph of that page (and at least 3 lines), random word; added after the first run, because that plant does not lengthen paragraphs under a word-weighted null: a random word of the longest paragraph of the page; and the last word of a random line; each at full and half strength; power = share of 1,000 plant sets beyond the 95th percentile of the null. Negative: every word type of 15 to 30 paragraph-text occurrences on 10 to 20 pages, measured the same way, and the words with g; is x outside what rare things do?"
script = "data/results/2026-12-30_x_placement/x_placement.py"
verdict = "no"
result = "No. The 22 words with x in the running text stand where any word of their pages stands: relative line in the paragraph 0.454 (same-page null 0.467, p 0.59), paragraph length 6.59 lines (null 6.65, p 0.55), relative word in the line 0.496 (null 0.501, p 0.53), first line of the paragraph 6 of 22 (null 0.252 of them, p 0.70). Planted marks are found (power 0.97 to 1.0 for line and word, 1.0 at full and 0.50 at half strength for paragraph length). x words share a line more often than words of their pages (2 pairs, null 0.36), as October already found (x_against_other_signs). Second wave (descriptive, 110 comparisons): all 22 in language B (chance 0.00016), hand 3 15 of 22 (P 0.04); after x o or a 13 of 22, before it l or r 6 of 22, the line above richer in ch (0.42 per word against 0.28); k / t around x unchanged."
facts = ["I694", "I695", "I696"]
scripts = ["data/results/2026-12-30_x_placement/x_placement.py", "data/results/2026-10-10_kolo_jako_navod/hlavni/x_in_the_book.py"]
files = ["README.md", "x_placement.py", "x_placement_run.txt"]
data_in_git = true
filled = "30 Dec 2026"
```

RemoteFox, chat 30 Dec 2026, translated: "x may be the same thing; since we know it is used very little in the manuscript, this may be the inverse, can we look at where x sits in the text? the idea is that maybe it is used little because the wheel normally doesn't step that far, only in longer paragraphs or something like that, can we study where specifically it is used and what the words / paragraphs / statistics around it look like?" Second wave, the same chat, translated: "simply more measurements would interest me, whether the counts of t/k/whatever change around it, whether it is at word starts, at the ends, what is next to it and so on".

## Prediction (registered before the positions were computed)

His hypothesis, as a prediction: words with `x` stand

1. **late in the paragraph**: mean relative line (i - 0.5) / L above the same-page null, and the share on the first line of a paragraph below it;
2. **in long paragraphs**: mean paragraph length in lines above the null;
3. **late in the line**: mean relative word (k - 0.5) / n above the null.

Each part is judged on its own at one-sided p <= 0.05 against the same-page null, and only if the plant control has power >= 0.8 for it. A part that passes the null but where `x` does not stand outside the 95th percentile of the rare word types (negative control) is "what rare things do", not a property of `x`. Verdict: holds (1 to 3 all), partly (some), no (none, with power), undecided (plant fails).

Not blind for part 3: the word place in the line of every `x` was already printed in [x_in_the_book_run.txt](../2026-10-10_kolo_jako_navod/hlavni/x_in_the_book_run.txt) (raw ZL, all loci). The paragraph positions (parts 1 and 2) had not been counted before.

Source of the text: `box.sources` default (RemoteFox's reading where he read the page, ZL elsewhere), kind P; paragraphs as `corpus.paragraph_tokens` cuts them by the ZL marks (`<%>`, `<$>`, `@P`, `+P`). 22 words with `x` on 15 pages before the measure.

## Result

**No** (registered parts 1 to 3). Text: `box.sources` default (his reading on f66r, ZL elsewhere), 22 words with `x` on 15 pages (herbal B f46r 3, f55r 2, f94r 1; f66r 2 in paragraphs; stars 14 on 11 pages); 10,000 draws.

| measure | x | same-page null | 5 to 95 % | p (predicted side) | plant power (full / half) |
|---|---|---|---|---|---|
| relative line in paragraph | 0.454 | 0.467 | 0.376 to 0.559 | 0.59 | 1.000 / 0.972 (last line) |
| paragraph length (lines) | 6.59 | 6.65 | 5.00 to 8.14 | 0.55 | 1.000 / 0.497 (longest paragraph) |
| relative word in line | 0.496 | 0.501 | 0.398 to 0.601 | 0.53 | 1.000 / 0.970 (line end) |
| share on first line | 0.273 | 0.252 | 0.091 to 0.409 | 0.70 | 1.000 / 0.518 (last line) |

`x` sits on the last line of its paragraph 3 of 22 times (pages: 0.168 of words), last word of the line 3 (0.101), first word 2 (0.101). The rare word types (127 types of 15 to 30 words on 10 to 20 pages) pass the word-in-line test in 28 of 127 cases and `g` is strongly line-final (0.836 against 0.500, z +12.7), so the measure does see placement where it exists; `x` lies in the middle of the rare types on every measure (59 to 69 % of them further in the predicted direction).

Context (description): the lines with `x` against other lines of the same pages differ in nothing measured (units per word 4.10 against 3.94, q 0.17 against 0.14, benches 0.05 against 0.04, e-runs 0.18 against 0.15; two-sided p 0.26 to 0.45). The `x` words themselves have no `q` (0 of 22; at the page rate about 3 expected, p about 0.04 to 0.07); a description, not a finding.

**`x` words come together (a repeat of October, not new):** two lines carry two each, f55r.8 `xar odas xaloeees` and f115v.19 `lxor xoiin` (side by side), against 0.36 pairs on one line in the same-page null (p 0.039; side by side p 0.063); the circle text fRos.94 has `xasashe` and `xar` in one locus, f46r has `x` on lines 1 and 2 of paragraph 1. October counted the same over all loci ([x_against_other_signs_run.txt](../2026-10-10_kolo_jako_navod/hlavni/x_against_other_signs_run.txt), tables 2 and 3: 3 pairs on a line against 0.1 expected, 53 on a page against 4.1; the clusters are a few pages, fRos, f46r, f55r, f66r). Reading: `x` goes with a state that holds for a word or a few, not with a depth of the walk into the paragraph. Not tested.

**Limits:** 22 words; at half strength the paragraph-length plant is found only half the time, so a weak lean towards long paragraphs is not excluded. Word place in the line was visible before the registration (above). The paragraph-length plant was added after the first run (the registered "last line" plant cannot lengthen paragraphs under a null that already weighs by words); the measures and the null did not change. Paragraphs as ZL marks them; lines broken by drawings count as one line.

**Files:** [x_placement.py](x_placement.py), [x_placement_run.txt](x_placement_run.txt).

## Second wave: the neighbourhood of `x` (descriptive)

Asked the same day (quote above). **Many comparisons (110 in N1 to N4), no correction: this is a description, not a finding.** At p < 0.01 four stand out, against about 1.1 expected by chance alone; only those and what is visible on the words are named here. Null as before: for every `x` a random glyph (N1, N2) or word (N3, N4) of the same page, with the same context; 10,000 draws. Glyphs here are EVA with `ch`, `sh` and the benches as one; `k` inside a bench counts as the bench.

**N0, between pages and hands.** All 22 `x` words are in language B, none in the 11,321 words of A (at the rate of B about 10.7 expected; chance that all 22 fall in B by the share of words 0.00016). Hand 3 writes 15 of 22 with 47 % of the words of B (P >= 15 0.040), hand 2 five, hand 5 two. Against random words of the whole of B, the paragraphs of `x` are shorter (6.59 lines against 8.11; 86 % of draws >= x) and `x` stands after 36.4 words of its paragraph against 39.5; inside hand 3, 7.20 lines against 6.78 and 44.2 words against 35.2 (38 % and 22 % of draws >= x). Between pages, too, `x` is not late and not in long paragraphs.

**N1, the place in the word.** First 6, inside 9, last 7, alone 0 of 22; a random glyph of the same pages 0.21 / 0.58 / 0.21 / 0.01 (p 0.31 to 0.60). Nothing beyond what any glyph does; by place `x` lies between `l` (last 0.49) and the gallows (last 0.01 to 0.02).

**N2, the glyph before and after.** After `x`: word end 7, `o` 7, `a` 6, `y` 2; `o` or `a` 13 of 22 (0.59) against 0.16 for a random glyph (p 0.0002) and 0.42 / 0.37 / 0.33 for `k` / `t` / `d` on the same pages. Before `x`: word start 6, `l` 3, `r` 3, `o` 3, `ch` 2, `sh` 2; `l` or `r` 6 of 22 (0.27) against 0.04 (p 0.0002), `k` 0.17, `f` 0.11. The surroundings look like those of a gallows (`olk-`, `-ko-`), more so. That `x` stands where a bare gallows stands is tested in N6 below and does not hold.

**N3, counts around `x`** (`k`, `t`, `p`, `f`, `q`, benches, e-runs, `ch`, `sh`, `aiin` family per word, units per word, share of `k` in `k` + `t`; in the `x` word, the word before and after, the rest of the line, the line above and below). **`k` / `t` do not change around `x`:** share of `k` in the rest of the line 0.667 against 0.670, line above 0.685 / 0.672, line below 0.675 / 0.687, words before and after 0.75 / 0.68 and 0.80 / 0.69 on 3 to 6 gallows (p 0.56 to 0.97). One count stands out: **the line above an `x` line carries more `ch`**, 0.448 per word against 0.289 (p 0.0002), 0.416 against 0.283 with one `x` per line (20 lines); spread over many pages (above f104r.34 7 `ch` in 10 words, above f111r.25 7 in 12, above f115v.19 8 in 8). The word after `x` is short (3.05 units against 3.87, p 0.03) and never starts with `qo` (0 against 2.9, p 0.08).

**N4, the words before and after.** All 22 triples are in the run. The word after starts with `a` 6 times against 1.6 (p 0.005): `aiin` (f46r.2, f111r.25), `ar` (f105r.31), `am` (f105v.19), `akar` (f66r.62), `arash` (f113v.28). With N2 and the short word after: around `x` the line goes on with `o` / `a`-words, inside the `x` word and right after it.

**N5, `x` together:** f46r.1 `chepchx` + f46r.2 `xor` (neighbouring lines), f55r.8 `xar` + `xaloeees`, f115v.19 `lxor` + `xoiin`; the lines whole are in the run.

**N6, `x` replaced by another sign** (by the wheel agent, added to the script after the review; outside the 110 comparisons). Of the 21 words with `x` made of plain letters, taking `x` out leaves a word of the book in 13 (`xar` → `ar`, `lxor` → `lor`, `salxar` → `salar`, `cholxy` → `choly`), `l` or `d` in its place in 10, `r` and `k` in 9, `sh` and `t` in 8. Control, 22 random words with exactly one such sign, 500 draws: a real `k` is best replaced by `t` (444 draws, 17.9 of 22 words on average), `t` by `k` (467, 18.4), `r` by `l` (489, 17.7); `d`, `l`, `p` and `f` are best taken out (16.9 to 18.3; `p` 15.4, `f` 14.4). So `x` has no twin among the signs and behaves like a sign added to an ordinary word, as `d` or `p` do, with a weaker fit than any of them (13 of 21 against 14 to 18 of 22). The October run found the same share for taking `x` out over all loci (62 %, x_against_other_signs). `x` in the place of a bare gallows is not proposed again.

**Limits:** 22 words, 110 comparisons; the four at p < 0.01 are what to look at, not results. N2 compares against a random glyph, which mixes vowels and consonants; the comparison with the signs of the row (`k`, `t`, `d`) is the fair one and is weaker (13 of 22 against 0.42 for `k`).
