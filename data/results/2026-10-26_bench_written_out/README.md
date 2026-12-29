# 2026-10-26 bench_written_out

```toml
name = "bench_written_out"
date = 2026-10-26
datum_zdroj = "git: commit 4bda916b, which added the oldest file"
family = ""
what = "Bench or written-out `e` in the same word (I218)"
question = "Bench or written-out e: why are the same e drawn once as a bench (ckhy) and elsewhere written out (keey, kedy)?"
measure = "the machine of T1(b) (bench_shape_page.measure, I202's plug-in conditional MI and page null): (a) I(bench; page | word) over the words with both forms on >= 2 pages; null: the pages permuted among the tokens of every word (in the hand). Registered beside it on the same rows: (a') the cross-word correlation of the page (I202: two tokens of one page and different words lean the same way), its z against the same null; the MI of T1b' had no power at these token counts. (b) I(bench; continuation class | prefix, sign, number of e, page); null: the continuation classes permuted among the tokens of every (word without its continuation, page). The page sits in the key because a page binding leaks in…"
null = "not written"
control = "box.control, free flow. The base text: in each hand the bench flags dealt among the forms of every (prefix, sign, number of e), so nothing is left of page or continuation. Plants on it: \"page s\" (every page draws a preferred form uniformly; a token in share s takes it where it is not the dominant form of its (prefix, sign, number of e): the minority plant of bench_shape_page), \"cont s\" (in share s a token takes the bench before y and the written-out form before dy or anything else, where its (prefix, sign, number of e) has both), s = 0.2 and 0.4; then 4 % scribal slips (a token takes a form of its (prefix, sign, number of e) at random). \"0 dealt\" = the base with slips. The measure must tell…"
script = "scripts/analysis/lavice/bench_written_out.py"
scripts = ["scripts/analysis/lavice/bench_written_out.py"]
commit = "4bda916b"
verdict = "with reservations"
result = "across pages it holds weakly, the continuation does not choose the form. Interword page correlation (the form of the same word shifts on a page together with other words): z +4.86 / +2.46 / +3.86, the check passed (plant 0.2 z 4.2; 0.4 z 15.2), power at half of plant 0.2 only 0.19. Mutual information of the form with the page given the word z +2.5 / +2.3 / +2.7, the check failed. Continuation (no page in the key): z −0.01 / +2.37 / +1.61, the check passed, no / weak / no. · I218: The choice of bench against written-out `e` in the same word goes weakly across pages, the continuation (`y` / `dy`) does not choose it. The form is chosen most strongly by the prefix: it is carried by the place of the bench stroke (`ee`/`sh`) in the prefix, graded (stroke at the end of the prefix > stroke earlier > none); the reading \"prefix = state of the cipher\" was not confirmed (in the group without a stroke `qo`/`o`/`y`/`l` the prefix in hands 1, 2 chooses nothing). A bench at the beginning of the word is not explained by the joining of the stroke. (page correlation z +4.86 / +2.46 / +3.86 (the check passed, power 0.19 at half of plant 0.2); MI given the word z +2.5 / +2.3 / +2.7 (the check failed); continuation z −0.01 / +2.37 / +1.61; prefix z +3.5 / +20.4 / +24.5 (K1 0.6 and 0.8 passed, K2 clean); bench stroke anywhere in the prefix z +3.7 / +32.9 / +35.3; share of benches: stroke at the end 0.88 / 0.96 / 0.95, stroke earlier (`cho`, `sho`) 0.81 / 0.50 / 0.49, no stroke 0.32 / 0.08 / 0.05, word beginning 0.91 / 0.50 / 0.28)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Bench or written-out `e` in the same word (I218); docs/fakta/fakta.toml I218"
facts = ["I218"]
files = ["bench_written_out_run.txt"]
data_in_git = true
filled = "auto"
```

Bench or written-out `e` in the same word (I218)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [bench_written_out_run.txt](bench_written_out_run.txt).
