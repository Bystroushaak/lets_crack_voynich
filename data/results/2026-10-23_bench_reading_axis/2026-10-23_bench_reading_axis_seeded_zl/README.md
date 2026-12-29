# 2026-10-23 bench_reading_axis_seeded_zl

```toml
name = "bench_reading_axis_seeded_zl"
date = 2026-10-23
datum_zdroj = "git: commit 1cf09888, which added the oldest file"
family = "bench_reading_axis"
what = "Bare bench (ZL `ch`) as `ee`, or `e` (I173)"
question = "The reading of the bench (EVA ch) as an axis, not a fixed choice (RemoteFox 23 Oct 2026: \"the main problem is that ch is almost absent from the rings\"; whatever ch is, the wheel must be able to write the text from what it has)."
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/analysis/lavice/bench_reading_axis.py"
scripts = ["scripts/analysis/lavice/bench_reading_axis.py"]
commit = "1cf09888"
verdict = ""
result = "the wheel does not tell `ee` from `e`; the sieve takes both and the check passed with that. Five pages (RemoteFox's readings f49v and f66r, elsewhere ZL; 418 benches): gain of units per piece of wheel above the null A (`ee`) +0.343, B (`e`) +0.287, C (own unit) +0.296 (z 5.2 / 5.5 / 5.8), but the check of the wheel measure failed: the true reading comes out on top in 9 of 18 planted texts (in ZL 11 of 18, under fixed chance per page 11 and 10). The bench stands at the start of a run of `e`: in the book (ZL, 34,863 words of paragraphs) 9,981 at the start against 158 further in the run (63 : 1), on five pages 412 : 5 (82 : 1). The choice of a bench against `e e` is predicted by the sign before the run: after the start of a word by a bench 99 %, after `p`/`f` 96 to 100 %, after `k` 21 to 60 % and after `t` 39 to 86 % by hand. Whether the choice carries state does not come out on five pages (no factor above z 3); in the book it carries mainly the page (z 26.2), the sign after the run and the previous choice on the line (z 12.8). Sieve (bench read by word as `ee` or `e`, band = envelope of both, 29 plants): the check passed, 16 conditions hold (M2 M3a M3y M4 M6 M7 M8 M9e M9a M11 M13 M14b M15 M27h M27x M28), new turn drivers added; a plant read with the bench `e` passes only through the envelope (smallest common pass rate envelope 95 %, `ee` alone 55 %, `e` alone 15 %)."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Bare bench (ZL `ch`) as `ee`, or `e` (I173)"
facts = []
files = ["bench_reading_axis_seeded_zl_run.txt"]
data_in_git = true
filled = "auto"
```

Bare bench (ZL `ch`) as `ee`, or `e` (I173)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [bench_reading_axis_seeded_zl_run.txt](bench_reading_axis_seeded_zl_run.txt).
