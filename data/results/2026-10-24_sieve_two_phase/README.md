# 2026-10-24 sieve_two_phase

```toml
name = "sieve_two_phase"
date = 2026-10-24
datum_zdroj = "git: commit 3f42348c, which added the oldest file"
family = ""
what = "Two-phase sieve (I176)"
question = "Can a small sample of texts cut a core before the full scan of floors 2+3 (sieve_pool.floors23_m1: 4 scribes x 9 languages x 5 F = 180 texts a hand), without cutting a core the full scan passes?"
measure = "for a core and hand, every kept condition (but the hand's MARK_ONLY) on the texts of a sample: its distance outside the hand's band (sieve_axes.bands) in units of the condition's spread (interquartile range over every sample text of the hand); a cut when some condition is beyond a margin in EVERY sample text (and, as a second rule, when the sum of distances is beyond a margin in every text)."
null = "none needed: the question is the safety and the yield of the cut on known verdicts."
control = "not written"
script = "scripts/archive/sieve_two_phase.py"
scripts = ["scripts/archive/sieve_two_phase.py"]
commit = "3f42348c"
verdict = "no"
result = "no. A small sample of texts (1 to 24 of 180 per hand) could cut a core out only with a margin above the worst passing hand; on 94 cores (280 pairs core × hand, 105 pass the full tier 2+3) it thus cuts out at most 15 of 175 failing (~2 % of texts saved, without reserve). One scribe × 3 languages × 1 F with margin 1 cuts out 37 of 105 passing. Failing hands fail together: only 22 / 43 / 317 of ~2,100 to 2,300 (hands 1 / 2 / 3) have the condition out of bounds in all 180 texts. · I176: Two-phase sieve (a sample of texts cuts a core out before the full measurement): dangerous (94 cores (280 core × hand, 105 pass): a sample of 12 texts with the margin of the worst passing hand cuts out at most 15 of 175 failing (~2 % of texts); 1 scribe × 3 languages × 1 F with margin 1 cuts out 37 of 105 passing; the condition out of bounds in all 180 texts have only 22 / 43 / 317 of ~2,100–2,300 failing)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Two-phase sieve (I176); docs/fakta/fakta.toml I176"
facts = ["I176"]
files = ["sieve_two_phase_run.txt"]
data_in_git = true
filled = "auto"
```

Two-phase sieve (I176)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [sieve_two_phase_run.txt](sieve_two_phase_run.txt).
