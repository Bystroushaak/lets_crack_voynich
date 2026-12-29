# 2026-10-26 page_turn_jump

```toml
name = "page_turn_jump"
date = 2026-10-26
datum_zdroj = "git: commit 4e0d2a63, which added the oldest file"
family = ""
what = "Count of `e` at a gallows as a setting, experiment 28 (I202)"
question = "Cipher setting against the scribe's habit or sitting: does the number of e at the gallows jump at the turn of a page?"
measure = "D = the squared difference of two block means; (alpha) neighbouring blocks inside a page (first-second and penultimate-last, so that a top block and a bottom block take part as in beta), (beta) the last block of a recto against the first block of the verso of the same folio (fNr -> fNv, both pages of the hand; the folios of foldouts with numbered parts left out), (gamma) the last block of a page against the first block of another page of the hand (every ordered pair, not the verso of the same folio). Jump ratio J = (beta - alpha) / (gamma - alpha): 0 continuity, 1 a jump."
null = "not written"
control = "Latin from every latin_* text of data/period in the fixed substitution of word_order_operations (plant W: seam start by rule phi 0.5, local errors) on the lines and pages of hand 1 and of hand 2 (their recto -> verso pairs); in a share 0.5 of the words with a high sign the e of the core set (ii) per page (gallows_e_setting.set_core_e), drift: a level walking along the lines in writing order across the pages (step DRIFT_STEP a line, reflected in 0..4, the number the level plus a normal of sd DRIFT_NOISE, rounded, 0..6), (iii) per word; the base. The base's cores have almost no e, so the variation is planted."
script = "scripts/analysis/stranka/page_turn_jump.py"
scripts = ["scripts/analysis/stranka/page_turn_jump.py"]
commit = "4e0d2a63"
verdict = ""
result = "the count of `e` is a property of the page, not of the line; setting or vocabulary, not distinguished. It holds also for the same word without `e`, shifts different words of the page together and has memory only for the neighbouring page; the choice of `k`/`t` goes with it, so the page sets the core as a whole. The turn of a folio is neither a jump nor a continuity above the resolution."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Count of `e` at a gallows as a setting, experiment 28 (I202)"
facts = []
files = ["page_turn_jump_run.txt"]
data_in_git = true
filled = "auto"
```

Count of `e` at a gallows as a setting, experiment 28 (I202)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [page_turn_jump_run.txt](page_turn_jump_run.txt).
