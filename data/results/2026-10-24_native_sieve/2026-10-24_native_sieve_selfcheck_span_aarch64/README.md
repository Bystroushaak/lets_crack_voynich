# 2026-10-24 native_sieve_selfcheck_span_aarch64

```toml
name = "native_sieve_selfcheck_span_aarch64"
date = 2026-10-24
datum_zdroj = "git: commit 08a571b1, which added the oldest file"
family = "native_sieve"
what = "The sieve's hot loops in native code (native_sieve.c through ctypes), optional and bit for bit the Python ones: sieve_axes.generate (the walk of a text with the scribe), sieve_axes.readback without a…"
question = "The sieve's hot loops in native code (native_sieve.c through ctypes), optional and bit for bit the Python ones: sieve_axes.generate (the walk of a text with the scribe), sieve_axes.readback without a twin (the reader's walk and Reader.ambiguous; measure 3 also the reader with the language, sieve_lmreader.lmcer_errors, sn_lmcer: the trigram's logp table comes from Python, the C side only adds in Python's order), sieve_targets.burn, the steps M1, M2, M3a, M3y, M9e, M9a, M14 of sieve_targets.Lazy, and M11, M27 on word ids. The random generator is CPython's own MT19937: the Python random.Random's state goes in (getstate), the C side draws exactly what random.py would draw (getrandbits, _randbel…"
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/archive/native_sieve.py"
scripts = ["scripts/archive/native_sieve.py"]
commit = "08a571b1"
verdict = ""
result = "not written"
zdroj_vysledku = ""
facts = []
files = ["native_sieve_selfcheck_span_aarch64_run.txt"]
data_in_git = true
filled = "auto, výsledek nezapsán"
```

The sieve's hot loops in native code (native_sieve.c through ctypes), optional and bit for bit the Python ones: sieve_axes.generate (the walk of a text with the scribe), sieve_axes.readback without a…

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git. There is no result in FAKTA or in an experiment record that would name the files.

Files: [native_sieve_selfcheck_span_aarch64_run.txt](native_sieve_selfcheck_span_aarch64_run.txt).
