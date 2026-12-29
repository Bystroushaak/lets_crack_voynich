# 2026-10-24 sieve_two_phase_sample

```toml
name = "sieve_two_phase_sample"
date = 2026-10-24
datum_zdroj = "git: commit 3f42348c, which added the oldest file"
family = ""
what = "Can a small sample of texts cut a core before the full scan of floors 2+3 (sieve_pool.floors23_m1: 4 scribes x 9 languages x 5 F = 180 texts a hand), without cutting a core the full scan passes?"
question = "Can a small sample of texts cut a core before the full scan of floors 2+3 (sieve_pool.floors23_m1: 4 scribes x 9 languages x 5 F = 180 texts a hand), without cutting a core the full scan passes?"
measure = "for a core and hand, every kept condition (but the hand's MARK_ONLY) on the texts of a sample: its distance outside the hand's band (sieve_axes.bands) in units of the condition's spread (interquartile range over every sample text of the hand); a cut when some condition is beyond a margin in EVERY sample text (and, as a second rule, when the sum of distances is beyond a margin in every text)."
null = "none needed: the question is the safety and the yield of the cut on known verdicts."
control = "not written"
script = "scripts/archive/sieve_two_phase.py"
scripts = ["scripts/archive/sieve_two_phase.py"]
commit = "3f42348c"
verdict = ""
result = "not written"
zdroj_vysledku = ""
facts = []
files = ["sieve_two_phase_sample.jsonl"]
data_in_git = false
filled = "auto, výsledek nezapsán"
```

Can a small sample of texts cut a core before the full scan of floors 2+3 (sieve_pool.floors23_m1: 4 scribes x 9 languages x 5 F = 180 texts a hand), without cutting a core the full scan passes?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git. There is no result in FAKTA or in an experiment record that would name the files.

Files: `sieve_two_phase_sample.jsonl`.
