# 2026-10-24 sieve_profile_python

```toml
name = "sieve_profile_python"
date = 2026-10-24
datum_zdroj = "git: commit 5a2c1635, which added the oldest file"
family = "sieve_profile"
what = "Where the time of the sieve (sieve_pool.py, l2x / l2xd) goes, on real cores."
question = "which parts of a core's run cost what: floor 1, the readback, and in floors 2+3 the walk (the text of the machine with the scribe, sieve_axes.generate), every measure step of sieve_targets.Lazy (its own time without the burns), the burns (draws of steps not measured, sieve_targets.burn), the free groups."
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/archive/sieve_profile.py"
scripts = ["scripts/archive/sieve_profile.py"]
commit = "5a2c1635"
verdict = ""
result = "not written"
zdroj_vysledku = ""
facts = []
files = ["sieve_profile_python.json"]
data_in_git = true
filled = "auto, výsledek nezapsán"
```

Where the time of the sieve (sieve_pool.py, l2x / l2xd) goes, on real cores.

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git. There is no result in FAKTA or in an experiment record that would name the files.

Files: [sieve_profile_python.json](sieve_profile_python.json).
