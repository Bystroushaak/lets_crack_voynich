# 2026-10-26 rosette_path_reverse_free

```toml
name = "rosette_path_reverse_free"
date = 2026-10-26
datum_zdroj = "git: commit 8fdb71ef, which added the oldest file"
family = ""
what = "Known-text attack on the rosette map (I229)"
question = "Reverse search for three labels on one path of the rosettes (RemoteFox 26 Oct 2026: \"ytedar above, ddss{sh}x under it and daldas under that, on the same path; the strangest thing, something must be reversible from it\"; \"where did the x come out of the wheel and why, and why the doubled letters\"): which Latin plain text would the wheel f57v give them under one setting and a human step?"
measure = "not written"
null = "(a) NULL_LABELS random labels of the rosettes with the same unit lengths (random triples for the path), (b) NULL_SHUFFLES deals of the words' units; the same search. A word or the path counts only above the largest null score (printed), the box's z beside."
control = "not written"
script = "scripts/analysis/popisky/rosette_path_reverse.py"
scripts = ["scripts/analysis/popisky/rosette_path_reverse.py"]
commit = "8fdb71ef"
verdict = "within the nulls; does not test the theory"
result = "within the nulls; does not test the theory. Map of 61 labels against the nulls' maximum of 62 / 68 (excess −7), with the first sign as the key 48 against 56 / 59 (−11); tolerance 0 −5 / −1, strict machine −3 / 0. `ddss{sh}x` can be written at 340 of 340 (σ, step) like every six-unit label; the dial pointers lift nothing (best 56 against nulls 63). Reversed search excess −7.4 / −12.2 / −7.4, the whole path −12.6 (from 0.77 / −0.44 / 0.86 / 0.56). Roman numeral at 2 of 340 settings (`ccsssu`, `ccccsu`), for six-unit labels of other pages 0 to 330; the map under them is mush. All three machines are a substitution of one sign by an applied wheel (find the sign, assign the letter, copy out) without a step through another ring: the condition `program_jiny_prstenec` (RemoteFox 26 Oct evening) strikes them out, so \"nothing\" does not test the procedure."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Known-text attack on the rosette map (I229)"
facts = []
files = ["rosette_path_reverse_free_run.txt"]
data_in_git = true
filled = "auto"
```

Known-text attack on the rosette map (I229)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [rosette_path_reverse_free_run.txt](rosette_path_reverse_free_run.txt).
