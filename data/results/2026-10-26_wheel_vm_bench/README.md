# 2026-10-26 wheel_vm_bench

```toml
name = "wheel_vm_bench"
date = 2026-10-26
datum_zdroj = "git: commit 8b63433d, which added the oldest file"
family = ""
what = "How fast the wheel machine's interpreter (wheel_vm) runs RemoteFox's bounded space, and what the sieve and floor 1 cost in core-hours."
question = "how many programs a second one x86 core writes (step a: Latin -> cipher, 10,000 letters, for the sieve) and reads back (step b: cipher -> classes, the line's setting B searched over the 68 beak positions, the alphabet's start given), on f66r and on the longest page of hand 2; how many programs the bounded space has per phase (A: one setting a line, no step; B: + turning along the ring by one place or a quarter, per letter or per word; C: + aligning the beak with the last letter); what the sieve and floor 1 cost."
measure = "the wall time of the vm_forward / vm_score call alone (Machine.last_native), median over a random sample of the live programs of every phase (two pieces x shapes: after / thread and whole / ruler), per program and per word x setting."
null = "not written"
control = "not written"
script = "scripts/wheel_vm_bench.py"
scripts = ["scripts/wheel_vm_bench.py"]
commit = "8b63433d"
verdict = ""
result = "not written"
zdroj_vysledku = ""
facts = []
files = ["wheel_vm_bench_run.txt"]
data_in_git = true
filled = "auto, výsledek nezapsán"
```

How fast the wheel machine's interpreter (wheel_vm) runs RemoteFox's bounded space, and what the sieve and floor 1 cost in core-hours.

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git. There is no result in FAKTA or in an experiment record that would name the files.

Files: [wheel_vm_bench_run.txt](wheel_vm_bench_run.txt).
