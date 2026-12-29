# 2026-10-26 beak_window_items

```toml
name = "beak_window_items"
date = 2026-10-26
datum_zdroj = "git: commit b8fbd7b4, which added the oldest file"
family = "beak_window_words"
what = "Beaks of ring 1 as the output sections of the book (I231)"
question = "Ring 1 carries three `v`: at 308.2 degrees (the start, `v saly soeos`), at 332.4 (`vs ar okees ... karody`) and at 195.5 (`v r okeey daram qokar okal okal d o l shkeal dydas o k sher saiin`); `qokar` after the third is the only `q` on the whole wheel and stands at the start of the row's fourth quarter. RemoteFox (26 Oct 2026): \"maybe the beaks separate output sections ... that is why so unusually much qo comes out there\". Does every section of the book (herbal A, herbal B, astro, baths, pharma, recipes) read as pieces of one stretch of the wheel between two beaks more than of the others?"
measure = "for a section and a stretch: the share of word tokens (canon readings with every alternative; a leading q dropped, q taken as a sign, not a piece; words under MIN_UNITS units out) that read as 1 or 2 pieces of the stretch. A piece is a run of MIN_RUN or more units of an item of rings 1, 3, 4 (the whole item or a part of it) lying inside the stretch's arc, in every reading of its units; one-unit items (`o`, `l`, `r`, `d` ...) are not pieces. With --pieces whole a piece is a whole item (every reading of its units; one-unit items in), so a word is one item or two items one after the other: rarer and more specific (U3 holds `okeey`, `okal`, `qokar`: the baths' qokeey x78, qokal x102, qokar x45)…"
null = "(a) the same arc width at every shift of STEP degrees round the wheel: the value at each, z and rank of the real stretch among them; (b) the words dealt between the sections at the real stretch (DEALS deals, the sizes held): z deal of the share."
control = "plant: herbal B with PLANT_SHARE of its tokens replaced by random words of 1 or 2 pieces of U3, against the other sections; at U3 it must be first among the shifts with z >= 3, at U1 and U2 inside them (z < 2)."
script = "scripts/analysis/kolo/beak_window_words.py"
scripts = ["scripts/analysis/kolo/beak_window_words.py"]
commit = "b8fbd7b4"
verdict = "undecided / with reservations"
result = "undecided, check failed (in any form). Pieces: plant z 1.95 (rank 2), baths U3 z 1.41, recipes U3 z 1.51. Whole items: plant z 2.63, first of 73 shifts (threshold z 3); recipes U3 z 2.24 (rank 1), baths U3 z 0.94. Beside: words `qo-` of the baths (without `q`) from whole items U3 0.21 against 0.12 ± 0.04 of shifts, first of 73 (z +2.06); other words of the baths z +0.85. It fits RemoteFox's \"`qo` from U3\", but under a failed check that weighs nothing. · I231: Beaks of ring 1 as the boundaries of the output sections of the book: undecided. Three `v` (308.25°, 332.35°, 195.5°) divide the wheel into sections U1 to U3; whether a section of the book takes pieces mainly from one section of the wheel, the test does not distinguish. Words `qo-` of the baths from whole items of section U3 (`qokar`, `okeey`, `okal`) are first of 73 shifts, under a failed check. (pieces: plant z 1.95 (rank 2), baths U3 z 1.41; whole items: plant z 2.63 (rank 1, threshold 3), recipes U3 z 2.24 (rank 1), baths U3 z 0.94; `qo-` words of the baths 0.21 against 0.12 ± 0.04 of shifts (z +2.06), other words z +0.85)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Beaks of ring 1 as the output sections of the book (I231); docs/fakta/fakta.toml I231"
facts = ["I231"]
files = ["beak_window_items_run.txt"]
data_in_git = true
filled = "auto"
```

Beaks of ring 1 as the output sections of the book (I231)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [beak_window_items_run.txt](beak_window_items_run.txt).
