# 2026-10-26 wheel_vm_check

```toml
name = "wheel_vm_check"
date = 2026-10-26
datum_zdroj = "git: commit 8b63433d, which added the oldest file"
family = ""
what = "Build the wheel machine's interpreter (wheel_vm.c) and write wheel_vm_lib.py, the module that carries the shared objects (base64, sha256) and the sha256 of the source (the scheme of build_inverse_nat…"
question = "Build the wheel machine's interpreter (wheel_vm.c) and write wheel_vm_lib.py, the module that carries the shared objects (base64, sha256) and the sha256 of the source (the scheme of build_inverse_native.py, so they deploy with the scripts); then check it against geo_readback (wave 1) bit for bit."
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/build_wheel_vm.py"
scripts = ["scripts/build_wheel_vm.py"]
commit = "8b63433d"
verdict = ""
result = "not written"
zdroj_vysledku = ""
facts = []
files = ["wheel_vm_check_run.txt"]
data_in_git = true
filled = "auto, výsledek nezapsán"
```

Build the wheel machine's interpreter (wheel_vm.c) and write wheel_vm_lib.py, the module that carries the shared objects (base64, sha256) and the sha256 of the source (the scheme of build_inverse_nat…

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git. There is no result in FAKTA or in an experiment record that would name the files.

Files: [wheel_vm_check_run.txt](wheel_vm_check_run.txt).
