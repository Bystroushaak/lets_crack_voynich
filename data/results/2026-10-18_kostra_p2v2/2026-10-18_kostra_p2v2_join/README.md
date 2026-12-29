# 2026-10-18 kostra_p2v2_join

```toml
name = "kostra_p2v2_join"
date = 2026-10-18
datum_zdroj = "git: commit b58a00b9, which added the oldest file"
family = "kostra_p2v2"
what = "Floor 2 of the skeleton, a device joined from pieces (I133)"
question = "Floor 2, measure v2, of one shard that ran in parts (--part i/n of kostra_unwind, jobs <prefix>_<shard>_<i>of<n>): are the parts complete, and does the manuscript, over every configuration of the shard joined, unwind into fewer bits per letter on the real wheel than on the null wheels?"
measure = "bits per letter of kostra_unwind.measure_v2 as stored in the parts (nothing is recomputed)."
null = "the NULL_WHEELS_V2 = 19 shuffled wheels of the parts (smallest p 0.05)."
control = "the per-seam controls of kostra_unwind.control_v2 stored in the parts (plant at a random k0 on 20 pages, coverage 1.0): passed (plant below every null), margin = lowest null - plant, power = share of 4 wrong steps the true step beats."
script = "scripts/archive/kostra_p2v2_join.py"
scripts = ["scripts/archive/kostra_p2v2_join.py"]
commit = "b58a00b9"
verdict = "not measurable"
result = "not measurable. Measure v2 gives an uncut word a fixed penalty and a device cuts at most 0.173 of the manuscript's words (median of configurations 0.061), so the bits are for the most part a constant the same on the true and the shuffled wheel and p and the margin measure noise; the checks have coverage 1.000 only because the planted text is enciphered by the device itself (`data/kostra_p2v2_coverage_run.txt`). Numbers: 336 pieces, 6,032 configurations, 58 steps, none missing nor twice. Without step 0: the best configuration of the manuscript 4.985 bits per letter, the best nulls 4.904 to 5.021, 11 of 19 nulls ≤ manuscript, p 0.60, margin −0.081; with step 0 p 0.55, margin −0.269. Individually under all their nulls 30 of 6,032 configurations, by chance about 302 are expected. Checks 13 of 13, smallest margin 1.537 bits, power 1.00."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Floor 2 of the skeleton, a device joined from pieces (I133)"
facts = []
files = ["kostra_p2v2_join_run.txt"]
data_in_git = true
filled = "auto"
```

Floor 2 of the skeleton, a device joined from pieces (I133)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [kostra_p2v2_join_run.txt](kostra_p2v2_join_run.txt).
