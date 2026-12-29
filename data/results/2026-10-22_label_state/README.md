# 2026-10-22 label_state

```toml
name = "label_state"
date = 2026-10-22
datum_zdroj = "git: commit 516f411d, which added the oldest file"
family = ""
what = "Labels and a cipher with state (I161)"
question = "Do the labels need a cipher with state? (RemoteFox, 22 Oct 2026: in the labels the same word stands at different things and different words at the same thing, so the same cipher word must mean different things on different pages, and then equality of words, even of a wheel word against the text, means nothing.)"
measure = "on a set of labels (the same code on the manuscript and on every simulated set): types distinct label words within_share share of pairs of equal words that stand on one page (W / (W + X)) cross_section share of cross-page pairs of equal words whose pages are of different sections kind_same share of cross-page pairs of equal words (both at a concrete kind) at the same kind multi_kind words that stand at two concrete kinds or more sign_excess words shared by the two pages of one sign minus the mean shared by two pages of different signs (zodiac only)"
null = "for the manuscript alone: the words shuffled among all label places, SHUFFLES times (keeps the words and the places, breaks page and kind; its spread is the scale of the fit). Control: for every text, one planted set from every machine at its fitted setting is classified against the sets of all other texts (sum of squared z over the measures); the planted machine must come out first. Nothing is merged but what the canon reads as one."
control = "not written"
script = "scripts/analysis/popisky/label_state.py"
scripts = ["scripts/analysis/popisky/label_state.py"]
commit = "516f411d"
verdict = "the labels do not need a state / holds"
result = "labels do not need state. The manuscript is nearest to the machine without state (distance 6.1 against 12.3 state per section, 19.8 per page, 34.5 choice per occurrence; 433 period texts, check 72 to 95 % correct). The same word at different kinds of things does not prove state: the machine without state gives more of it (72.8 ± 12.9 words against 53). State per page and choice per occurrence are refuted (the same words on different pages at the same kind 0.441 against 0.336 and 0.335). State zeroed at the start of a line cannot be refuted by labels: a label stands alone on a line, so such a machine is for labels the same as one without state. · I161: Labels do not need a cipher with state: the same word at different things does not prove state, state per page and choice per occurrence are refuted; state zeroed at the start of a line cannot be refuted by labels (distance of the manuscript: without state 6.1, section 12.3, page 19.8, occurrence 34.5; words at more kinds 53 against 72.8 ± 12.9 without state; the same kind 0.441 against 0.336 (page) and 0.335 (occurrence))"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Labels and a cipher with state (I161); docs/fakta/fakta.toml I161"
facts = ["I161"]
files = ["label_state_run.txt"]
data_in_git = true
filled = "auto"
```

Labels and a cipher with state (I161)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [label_state_run.txt](label_state_run.txt).
