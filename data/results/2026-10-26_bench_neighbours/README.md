# 2026-10-26 bench_neighbours

```toml
name = "bench_neighbours"
date = 2026-10-26
datum_zdroj = "git: commit 7b99b823, which added the oldest file"
family = ""
what = "Bench and its neighbours (I215)"
question = "For every high sign (k t p f) of the paragraph text: benched (ckh cth cph cfh in EVA) or plain, and what follows it in the word, read as the canon reads (ch = ee, sh and a benched sign = e + sign + e): only signs of the row (o l d r v x k m f p t s y e) or a piece (the a-family, q, n, i); and which row place the first sign after it has. The same for the plume: sh against plain s r d. The written EVA form is needed (the canon reads the bench as e + sign + e), so the data are the written words of box.sources, hand by hand, the first 10 000 tokens."
measure = "value = share of benched high signs followed only by row signs minus the same share of plain ones first = share with the first following sign at the row's ends (y e o, places 15 16 1), benched minus plain step4 = share of place differences equal to +4 (mod 17) in the run of row signs after it, benched minus plain plume = share of sh followed only by row signs minus the same for plain s r d Every value against its own null: the bench flags dealt anew among the occurrences of the same sign within the hand (20 draws), so what is tested is whether the bench depends on what follows at all. A null that deals words among the pages leaves all four values exactly as they are (they live inside the wo…"
null = "not written"
control = "not written"
script = "scripts/analysis/lavice/bench_neighbours.py"
scripts = ["scripts/analysis/lavice/bench_neighbours.py"]
commit = "7b99b823"
verdict = "holds"
result = "holds in all three hands, the check passed (reading by the canon, `ch` = `ee`). Behind a bench the family `a`, `q`, `n`, `i` is missing by 0.099 / 0.345 / 0.375 more often than behind a bare gallows (z 5.8 / 15.1 / 10.8; descriptively 87 % against 63 %); the first sign behind a bench from the edges of the row by 0.38 / 0.37 / 0.43 more often (z 20.7 / 16.0 / 15.7). `sh` against bare `s r d` 0.59 / 0.38 / 0.38. Step +4 only weakly (0.057 / 0.016 / 0.039). The first run in the EVA reading (`ch` as a piece) gave 0.41 / 0.48 / 0.53; it is in the `changes` of the registration, hand 1 is much weaker by the canon. · I215: A gallows in a bench behaves like a gallows with `e` behind it (reading by the canon, `ch` = `ee`): behind a bench the family `a`, `q`, `n`, `i` is missing in 87 % against 63 % behind a bare gallows; `ckh` 91 % ≈ `k` + `e`/`ee` 92 %, bare `k` without `e` 32 % (`cth` 86 / 89 / 40 %); the first sign behind a bench from the edges of the row (`y e o`). A bench is the shape of a run of `e` at a gallows, not a mark of a transition. `sh` has the same behind it more often than bare `s r d`. Step +4 places only weakly. (bench minus bare (without the family `a`, `q`, `n`, `i` behind the sign): 0.099 / 0.345 / 0.375 (z 5.8 / 15.1 / 10.8); first sign from the edges of the row 0.38 / 0.37 / 0.43 (z 20.7 / 16.0 / 15.7); `sh` against bare `s r d` 0.59 / 0.38 / 0.38 (z 27.4 / 32.5 / 17.9); step +4 0.057 / 0.016 / 0.039 (z 4.0 / 0.7 / 3.7))"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Bench and its neighbours (I215); docs/fakta/fakta.toml I215"
facts = ["I215"]
files = ["bench_neighbours_run.txt"]
data_in_git = true
filled = "auto"
```

Bench and its neighbours (I215)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [bench_neighbours_run.txt](bench_neighbours_run.txt).
