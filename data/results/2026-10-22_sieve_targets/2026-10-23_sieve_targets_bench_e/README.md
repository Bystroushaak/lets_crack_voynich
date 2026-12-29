# 2026-10-23 sieve_targets_bench_e

```toml
name = "sieve_targets_bench_e"
date = 2026-10-23
datum_zdroj = "git: commit 83e4100b, which added the oldest file"
family = "sieve_targets"
what = "Bare bench (ZL `ch`) as `ee`, or `e` (I173)"
question = "what value does the manuscript give for each condition in the wheel's alphabet (the canon), and how far does it move between hands, stacks and halves, so that a sieve can cut machines whose text lies outside?"
measure = "measures() on pages of lines of coarse words, the same code for the manuscript and for a machine's text; every value with a null computed by the same code on the same text (deals inside a line, lines dealt inside a page or across pages). One row per condition in CONDITIONS (what it measures, its floor in the sieve, its direction). Not measured here, and why: M5 (the extra glyph of a line is a mark of the corpus's letters layer, which a generated text does not have; its share is printed as a target only), M10 (renaming per quire needs profiles of endings and cores per sheet, no cheap form), M12, M18, M25 (expensive, catalog), M17 (the grammar of the wheel has no transposition, catalog: drop)…"
null = "not written"
control = "none here: these are descriptions of the manuscript; the check of each condition is the planted machines of sieve_grammar.py."
script = "scripts/archive/analysis/sieve_targets.py"
scripts = ["scripts/archive/analysis/sieve_targets.py"]
commit = "83e4100b"
verdict = "decision of RemoteFox 23 Oct / with reservations / holds"
result = "the wheel does not tell `ee` from `e`; the sieve takes both and the check passed with that. Five pages (RemoteFox's readings f49v and f66r, elsewhere ZL; 418 benches): gain of units per piece of wheel above the null A (`ee`) +0.343, B (`e`) +0.287, C (own unit) +0.296 (z 5.2 / 5.5 / 5.8), but the check of the wheel measure failed: the true reading comes out on top in 9 of 18 planted texts (in ZL 11 of 18, under fixed chance per page 11 and 10). The bench stands at the start of a run of `e`: in the book (ZL, 34,863 words of paragraphs) 9,981 at the start against 158 further in the run (63 : 1), on five pages 412 : 5 (82 : 1). The choice of a bench against `e e` is predicted by the sign before the run: after the start of a word by a bench 99 %, after `p`/`f` 96 to 100 %, after `k` 21 to 60 % and after `t` 39 to 86 % by hand. Whether the choice carries state does not come out on five pages (no factor above z 3); in the book it carries mainly the page (z 26.2), the sign after the run and the previous choice on the line (z 12.8). Sieve (bench read by word as `ee` or `e`, band = envelope of both, 29 plants): the check passed, 16 conditions hold (M2 M3a M3y M4 M6 M7 M8 M9e M9a M11 M13 M14b M15 M27h M27x M28), new turn drivers added; a plant read with the bench `e` passes only through the envelope (smallest common pass rate envelope 95 %, `ee` alone 55 %, `e` alone 15 %). · decision of RemoteFox 23 Oct: M11 (clustering of the 20 commonest words in blocks of 200) has hand 2 high (2.36; hand 1 1.77, hand 3 2.02; across all forms 1.66 to 2.51), and as a cut it removed almost all cores of hand 2 in the first parts of `l2x`. For hand 2 M11 therefore only marks: the verdict goes through the other conditions,…"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Bare bench (ZL `ch`) as `ee`, or `e` (I173); docs/archiv/EXPERIMENTY_do_2026-10-29.md: Sieve: M11 at hand 2 only a mark (I175); docs/fakta/fakta.toml I173; docs/fakta/fakta.toml I175"
facts = ["I173", "I175"]
files = ["sieve_targets_bench_e_run.txt"]
data_in_git = true
filled = "auto"
```

Bare bench (ZL `ch`) as `ee`, or `e` (I173)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [sieve_targets_bench_e_run.txt](sieve_targets_bench_e_run.txt).
