# 2026-10-01 order_asymmetry

```toml
name = "order_asymmetry"
date = 2026-10-01
datum_zdroj = "mtime of the oldest file (in git only since the initial import 3c3488a4)"
family = ""
what = "Does word order have a direction?"
question = "Does the order of neighbouring words have a direction?"
measure = "inside lines, on words without their prefix (the prefix follows the previous word's end, which would fake a direction): - order asymmetry: over all unordered pairs {u, v} of different words seen together at least MINIMUM times, sum |n(u,v) - n(v,u)| / sum (n(u,v) + n(v,u)), minus the value expected when every pair is a fair coin, - the same for pairs within one edit of each other, - direction of single-glyph changes: for neighbours that differ by one inserted, deleted or replaced glyph, the same asymmetry over the kind of change (e.g. \"e inserted\" against \"e deleted\")."
null = "not written"
control = "not written"
script = "scripts/archive/analysis/order_asymmetry.py"
scripts = ["scripts/archive/analysis/order_asymmetry.py"]
commit = "3c3488a4"
verdict = "holds"
result = "holds. Asymmetry B 0.176, A 0.138; 503 texts at least 0.37, median 0.59. · F14: Word order has a weak direction, half of it given by the seam (asymmetry of the order of pairs (without prefixes): B 0.176, A 0.138; shuffled within the line −0.01 to −0.02; `gen_a` 0.095; 503 texts at least 0.37, median 0.59. The most one-directional pairs are split pieces (`or ain` 64/3, `s ain` 41/3), pairs by the seam (`ol chedy` 46/11) and in A `X dain` (`chol dain` 49/13). Changes by one sign between neighbours hardly have a direction (0.06–0.09; +`e` 112 / −`e` 91))"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Má pořadí slov směr?; docs/fakta/fakta.toml F14"
facts = ["F14"]
files = ["order_asymmetry.tsv"]
data_in_git = true
filled = "auto"
```

Does word order have a direction?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [order_asymmetry.tsv](order_asymmetry.tsv).
