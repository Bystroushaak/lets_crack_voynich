# 2026-10-26 wheel_atlas_page_turn

```toml
name = "wheel_atlas_page_turn"
date = 2026-10-26
datum_zdroj = "git: commit 8f3a8622, which added the oldest file"
family = ""
what = "One row shift per page over the atlas (I198)"
question = "The atlas (wheel_atlas.py) and the shared rules over it (wheel_atlas_rules.py) found no relation between the pieces of a word that holds across the words of f66r or of the book more than on a shuffled wheel. A turn set per page is weaker: every page may have its own offset k between the disks. For every word the row deltas k (places of the row of seventeen between the places of consecutive pieces, k in -8..8 but 0) some decomposition can satisfy for all its pairs; for every page the share of its tokens whose word admits one common k, the best k of the page."
measure = "Per page: best share = max over k of (tokens whose word admits k) / (tokens whose word admits any k). Token-weighted mean over the pages of a hand and of the book, the distribution of the pages' best k, the mean number of deltas a word admits (the permissiveness of the test). Words: the 200 commonest written words of the book (wheel_atlas.top_words, RemoteFox's reading where he has read the page), their tokens in the paragraph text (corpus.tokens, kind P, not unreadable); pages with MIN_TOKENS such tokens or more. Two passes: single letters allowed (every sign stands on the wheel 5 times and more, so a word admits most deltas and a common k is cheap) and pieces of two units and more only (t…"
null = "Two. A: the tokens dealt to the pages anew within each hand (page sizes and the hand's word counts kept, the wheel untouched): breaks which words a page has. B: the words' sets of deltas permuted among the words (every page keeps its own words and their counts, the wheel's geometry is cut loose from the word): breaks only the tie between a word and its deltas, and so keeps what a page's own vocabulary alone gives to a common k (a page that repeats a few words has a high best share under any assignment of deltas). The verdict needs the real pages above both, DRAWS draws each; z against each."
control = "A plant: for a share PLANT_SHARE of every page's tokens the word is redrawn among the words that admit a k drawn for that page (one k per page), the rest kept; its mean best share must lie above the null by z >= 3 in both passes. A plant with the share 0: equal to the real text. Prediction (written before the run) nothing above the null in either pass: the atlas's relations carry nothing across words (wheel_atlas_rules), and a common k per page adds a constraint, so the real pages share one k as often as pages of words dealt at random. With letters the best share is near 1 for real and null alike."
script = "scripts/analysis/kolo/wheel_atlas_page_turn.py"
scripts = ["scripts/analysis/kolo/wheel_atlas_page_turn.py"]
commit = "8f3a8622"
verdict = "no"
result = "no. The share of a page's tokens that share one shift is 0.81 with letters / 0.63 without, against 0.80 ± 0.03 / 0.58 ± 0.02 when the shifts are permuted among the words and the page's vocabulary stays (z 0.6 / 2.3). A null that deals the tokens out among pages gives z 9.6 / 8.7, but it measures the page's vocabulary, not the wheel; a planted shift at half of the words passes both nulls (z 3.8 / 12.7). · I198: One row shift per page over the wheel atlas (outer wheel set per page as a row shift): no (share of a page's tokens sharing one shift 0.81 with letters / 0.63 without against 0.80 ± 0.03 / 0.58 ± 0.02 with shifts permuted among words (z 0.6 / 2.3); the null dealing tokens out among pages, z 9.6 / 8.7, measures the page's vocabulary, not the wheel; plant 0.5 passes both nulls (z 3.8 / 12.7))"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: One row shift per page over the atlas (I198); docs/fakta/fakta.toml I198"
facts = ["I198"]
files = ["wheel_atlas_page_turn_run.txt"]
data_in_git = true
filled = "auto"
```

One row shift per page over the atlas (I198)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [wheel_atlas_page_turn_run.txt](wheel_atlas_page_turn_run.txt).
