# 2026-10-02 setting_marks

```toml
name = "setting_marks"
date = 2026-10-02
datum_zdroj = "mtime of the oldest file (in git only since the initial import 3c3488a4)"
family = ""
what = "Are there other written marks in the transcription or in the margins of the scans?"
question = "Hunt for places where the scribe may have written down the setting of a device: a series of marks in a fixed order, a key, a counter, a mark next to a line. (RemoteFox, 2 Oct 2026)"
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/archive/analysis/setting_marks.py"
scripts = ["scripts/archive/analysis/setting_marks.py"]
commit = "3c3488a4"
verdict = "holds"
result = "there is no other row of marks. The search finds only f49v and f57v (0 of 1000 shuffles); `o r y e` does not recur vertically. New: the first sign of a line alternates one below another along with the direction (the same sign one below another 267 times against an expected 492; `q` above `ch` 37 times, the other way round 12 times), it is not a fixed cycle. · E19: There is no other place with a row of marks in a fixed order, neither in the transcription nor in the margins of the scans (transcription: `o r y e` vertically 0× (first, second or last sign of a line, first sign of labels and paragraphs), a piece of the row from f57v of four or more signs 0×; neither a page header nor a sheet header exists (272, 571 and 347 of 1000 shuffles). Scans: 207 inspected, about 135 without a finding; things of the nature of a scale are only inside drawings (f67r2, f67v, rosettes, f70r1, f69r; counts in I26))"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Jsou v přepisu nebo na okrajích skenů další zapsané značky?; docs/fakta/fakta.toml E19"
facts = ["E19"]
files = ["setting_marks_run.txt"]
data_in_git = true
filled = "auto"
```

Are there other written marks in the transcription or in the margins of the scans?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [setting_marks_run.txt](setting_marks_run.txt).
