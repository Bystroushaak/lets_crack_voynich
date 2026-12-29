# 2026-10-26 hruba_replace_strength

```toml
name = "hruba_replace_strength"
date = 2026-10-26
datum_zdroj = "git: commit eac0e747, which added the oldest file"
family = "hruba_old"
what = "The power of the brute force on a partial cipher (I199)"
question = "Can the brute force over the wheel's programs (lamac_hruba, the s3c family shbench_open_s3c_cap1_ind_k2_rev_s18) find a planted key when most of the text is foreign, as the manuscript is (I140: the best programs write 11 to 18 % of its pieces)? The audit of 25 Oct 2026 (point 3): the controls so far put the foreign chunks in as nulls (insert) drawn again until the program does not write them at the true turn, so they pass by construction."
measure = "one shard (1 of 75) of the pool's family with the plant joined, s3c gain per written piece (mean over 5 exact regroupings, gain_sd), its rank among the annealed programs by the gain alone (the pool ranks by it), its z against the shard (median / MAD), the planted key's letters given back."
null = "the same run's --null-text shuffled: every program also on the plant text with its words shuffled across the lines (gain_shuffled); the plant's gain there and the best of the shard there."
control = "not written"
script = "scripts/archive/analysis/hruba_replace_strength.py"
scripts = ["scripts/archive/analysis/hruba_replace_strength.py"]
commit = "eac0e747"
verdict = "no"
result = "no, the brute force by programs is not enough for a partial cipher. The family filters do not anneal the planted program from F 0.4 (coverage 44% → 37% between F 0.3 and 0.4; at F 0.5 / 0.7 / 0.85 31 / 24 / 20%). Pushed through the filters: Latin F 0.5 gain +0.094, rank 1 of 40, key 5 of 19 letters; F 0.7 and 0.85 unmeasurable (the exact null does not come off the grouping of the program); Old Czech F 0.85 rank 8 of 33, 0 of 19 letters. The manuscript under this program has a coverage of 14%. The \"no\" of I143, I148 and I184 are therefore no information about the wheel. · I199: The brute force by programs is not enough for a partial cipher: a planted program in the manuscript regime (foreign pieces as they fall, local errors) is not annealed by the family filters from F 0.4 and, pushed through the filters, the family recognises it only at F 0.5 (section 1/75 of the family `shbench_open_s3c_cap1_ind_k2_rev_s18`, plant `replace` without drawing outside the table, 4% local errors: coverage 44% → 37% between F 0.3 and 0.4, F 0.5 / 0.7 / 0.85 31 / 24 / 20%; pushed through: Latin F 0.5 gain +0.094 (sd 0.009), rank 1 of 40, key 5 of 19 letters; Old Czech F 0.5 +0.042, rank 2 of 39, 3 of 19; F 0.7 and 0.85 Latin unmeasurable (overlap of the exact null 0.26 to 0.37 > 0.25); Old Czech F 0.85 +0.015, rank 8 of 33, 0 of 19; the best program of the section on a shuffled text +0.023 to +0.066; the manuscript under this program coverage 14%)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: The power of the brute force on a partial cipher (I199); docs/fakta/fakta.toml I199"
facts = ["I199"]
files = ["hruba_replace_strength_run.txt"]
data_in_git = true
filled = "auto"
```

The power of the brute force on a partial cipher (I199)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [hruba_replace_strength_run.txt](hruba_replace_strength_run.txt).
