# 2026-10-27 wheel_vm_power_try

```toml
name = "wheel_vm_power_try"
date = 2026-10-27
datum_zdroj = "git: commit d0b5c03d, which added the oldest file"
family = ""
what = "The power of wheel_vm's floor 1 over many draws: does the program first by excess (wheel_vm.ReadBack, the default order since 798f2346) find the settings and READ a planted text back well enough that…"
question = "The power of wheel_vm's floor 1 over many draws: does the program first by excess (wheel_vm.ReadBack, the default order since 798f2346) find the settings and READ a planted text back well enough that its \"nothing\" on the manuscript means something? Success is the winner reading the text (a twin of the true program counts), not the true program coming first. wheel_vm_known ran one draw a phase, which is noise; this runs many."
measure = "(in wheel_vm_power_merge.py, which redraws the draw from its seed and checks its fingerprint) (a) the true program's rank by excess (1 + programs strictly above), the raw rank beside, the programs tied with it; (b) letters back (geo_readback.letters_back) of the WINNER (first by excess; a tie goes to the lower index, the true program first) at the start and B per line its search found, and chance = the same reading against the plain text moved by MOVE words; (c) twin = the winner differs from the true program in one axis (winner = true program counted apart); (d) ceiling = letters back of the true program at the drawn settings (what any search can reach under this scribe), its chance beside…"
null = "chance (the reading against the wrong words) per draw; the excess itself is against random words."
control = "box.control, registered before the search in every job (rule, prediction, script and measure sha256 in its checkpoint) and again by the merge before it measures; a draw is a unit (holds: it reads)."
script = "scripts/wheel_vm_power.py"
scripts = ["scripts/wheel_vm_power.py"]
commit = "d0b5c03d"
verdict = ""
result = "not written"
zdroj_vysledku = ""
facts = []
files = ["wheel_vm_power_try_run.txt"]
data_in_git = true
filled = "auto, výsledek nezapsán"
```

The power of wheel_vm's floor 1 over many draws: does the program first by excess (wheel_vm.ReadBack, the default order since 798f2346) find the settings and READ a planted text back well enough that…

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git. There is no result in FAKTA or in an experiment record that would name the files.

Files: [wheel_vm_power_try_run.txt](wheel_vm_power_try_run.txt).
