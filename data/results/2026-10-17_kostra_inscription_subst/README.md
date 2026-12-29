# 2026-10-17 kostra_inscription_subst

```toml
name = "kostra_inscription_subst"
date = 2026-10-17
datum_zdroj = "git: commit 12026f3a, which added the oldest file"
family = ""
what = "Floor 4 with RemoteFox's dictated readings (kostra_inscription_variants.py, set main: 1,920 readings in 41 patterns, words and merged) and a substitution table after the wheel (RemoteFox, 17 Oct 2026…"
question = "does a configuration of the skeleton (device x turn x step x start x seam variant x empty x pf x rs) write the inscription of f66r `otcheodaiin | chty | ykeeschem` (or `... ykeischem`) from one of the dictated Latin readings, with at most ERRORS slips of the scribe, more often with the manuscript's table than with relabelled tables?"
measure = "--every N --limit M: every N-th configuration of the device, at most M of them, no checkpoint (the tempo and the hit rate on a sample)."
null = "on every configuration, NULL_TABLES tables of random pairs: the graph of the true table with its units relabelled at random among the units the device's pieces and the targets use (same number of pairs, same degrees). A finding is a configuration the manuscript's table composes more often than every null table. With errors the null tables compose more often too: the power is read off the check (kostra_inscription_canon_check.py), never assumed."
control = "per turn x seam variant: a pattern enciphered by a random configuration with a random key, of the inscription's length in units (CONTROL_LENGTH), every unit with partners replaced by a random partner with probability 1/2, then the seam rule; once clean and once with one error of the scribe (when ERRORS >= 1); the search with the true table must find both."
script = "scripts/archive/kostra_inscription_subst.py"
scripts = ["scripts/archive/kostra_inscription_subst.py"]
commit = "12026f3a"
verdict = ""
result = "not written"
zdroj_vysledku = ""
facts = []
files = ["kostra_inscription_subst_run.txt"]
data_in_git = true
filled = "auto, výsledek nezapsán"
```

Floor 4 with RemoteFox's dictated readings (kostra_inscription_variants.py, set main: 1,920 readings in 41 patterns, words and merged) and a substitution table after the wheel (RemoteFox, 17 Oct 2026…

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git. There is no result in FAKTA or in an experiment record that would name the files.

Files: [kostra_inscription_subst_run.txt](kostra_inscription_subst_run.txt).
