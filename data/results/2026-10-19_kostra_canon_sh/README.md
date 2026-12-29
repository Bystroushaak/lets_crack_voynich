# 2026-10-19 kostra_canon_sh

```toml
name = "kostra_canon_sh"
date = 2026-10-19
datum_zdroj = "git: commit e3111cad, which added the oldest file"
family = ""
what = "Floor 2 of the skeleton, a device joined from pieces (I133)"
question = "1. How much of the manuscript do the best devices of floor 2 (the first TOP rows of data/kostra_p2v2_coverage_run.txt, forms A and B) parse under each reading, and is it still the same as on a shuffled wheel? 2. Where by word length does it change? 3. How many words with sh parse now? 4. Does the forward gate (kostra_gate.judge) change its verdict on a sample of SAMPLE device runs?"
measure = "coverage = share of the manuscript's words that the unwinder parses (kostra.Unwinder.unwind: every page at its best setting), turn vword, step 1, seam none, empty no, q strip, no folds (the setting of the 0.468 of k2c34copy4wholernearest g2-4 A); per word length (the length in the old reading, so the bins are the same words under both readings)."
null = "the same device on a shuffled wheel (kostra.shuffled_device: the texts of every ring shuffled among its arcs), NULLS seeds, the same reading; the mean and the range of the seeds."
control = "tests/test_bench_reading.py: a plant whose items write e s e, written in the book as sh, parses wholly under the new reading."
script = "scripts/archive/kostra_canon_sh.py"
scripts = ["scripts/archive/kostra_canon_sh.py"]
commit = "e3111cad"
verdict = "not measurable / no"
result = "not measurable. Measure v2 gives an uncut word a fixed penalty and a device cuts at most 0.173 of the manuscript's words (median of configurations 0.061), so the bits are for the most part a constant the same on the true and the shuffled wheel and p and the margin measure noise; the checks have coverage 1.000 only because the planted text is enciphered by the device itself (`data/kostra_p2v2_coverage_run.txt`). Numbers: 336 pieces, 6,032 configurations, 58 steps, none missing nor twice. Without step 0: the best configuration of the manuscript 4.985 bits per letter, the best nulls 4.904 to 5.021, 11 of 19 nulls ≤ manuscript, p 0.60, margin −0.081; with step 0 p 0.55, margin −0.269. Individually under all their nulls 30 of 6,032 configurations, by chance about 302 are expected. Checks 13 of 13, smallest margin 1.537 bits, power 1.00. · no. IN 0 of 1,536 runs, 0 of 384 devices. 280 runs do not have enough writing items for 20 letters; 1,202 do not write 16.2 to 100.0% of the manuscript's words (coverage under the threshold); 54 pass the coverage (0.760 to 0.969), but have a shape of 4 to 9 of 36 at nulls 2 to 10 and a manuscript ceiling of 36/36. All 54 are a projection of the neighbouring ring (`proj_above`/`proj_below`, cut 3/4): a short arbitrary piece that writes anything; of them 26 with coverage 0.902 to 0.969 (shape 4 to 8). The best shape at all 20/36 (`k4c34copy3last2`, form B, merged, nulls 11 and 12) at coverage 0.135; a shape ≥ 18 has 8 runs, all with coverage at most 0.174. Above both nulls by shape are 478 of 1,256 runs with planting. Floors 1 to 3 over these devices have nothing to measure; I133 and I134 remain unmeasurable (coverage of floor 2 at most…"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Floor 2 of the skeleton, a device joined from pieces (I133); docs/archiv/EXPERIMENTY_do_2026-10-29.md: The forward gate of the skeleton lets no device through (I135)"
facts = []
files = ["kostra_canon_sh_run.txt"]
data_in_git = true
filled = "auto"
```

Floor 2 of the skeleton, a device joined from pieces (I133)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [kostra_canon_sh_run.txt](kostra_canon_sh_run.txt).
