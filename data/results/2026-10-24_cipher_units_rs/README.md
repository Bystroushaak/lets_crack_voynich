# 2026-10-24 cipher_units_rs

```toml
name = "cipher_units_rs"
date = 2026-10-24
datum_zdroj = "git: commit 2d1fb28d, which added the oldest file"
family = ""
what = "Building blocks of the ciphertext (I182)"
question = "What the ciphertext is built of: the manuscript cut into its recurring pieces without the wheel, whether the pieces lie on the wheel of f57v, and which order of the row of seventeen the pieces themselves imply."
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/cipher_units.py"
scripts = ["scripts/cipher_units.py"]
commit = "2d1fb28d"
verdict = "no"
result = "no for three measures, the checks passed. The manuscript decomposes (MDL, by hands; hand 2 on top `y`, `ol`, `qok`, `dy`, `eedy`; `qoke|dy`, `qok|eedy`), but the pieces lie on f57v contiguously as often as on a wheel with shuffled items or items dealt into other rings (z −0.6 to +0.7), they are whole words of the wheel less often than random words of the text (z −4.1 to −6.4) and the order of the row does not return from the transitions (the best cycle = the order of the word `olkeedy`). Checks of the machines of the wheel (whole item, walk along the ring, walk along the row; foreign pieces F 0.3, 4 % of local errors) find both the cut and the position (z +7.8 to +11.8). · I182: Building blocks of the ciphertext (RemoteFox 24 Oct): the manuscript decomposes into pieces, but on f57v it does not fit better than on a shuffled wheel; the pieces are not words of the wheel, the row of seventeen does not return from the transitions (MDL cut (by types): saving 0.353 / 0.422 / 0.369 bit per unit, five pages 0.274; hand 2 word 1 / 2 / 3 pieces 39 / 54 / 6 %, on top `y`, `ol`, `qok`, `o`, `dy`, `l`, `eedy`; contiguous walk along the ring 0.850 / 0.794 / 0.805 (five pages 0.918) against the null of order z +0.7 / −0.1 / −0.5 / −0.6, against the null of rings the same; whole words of the wheel 0.103 / 0.060 / 0.066 against words of the text 0.32 / 0.34 / 0.22 (z −4.9 / −6.4 / −4.1); seriation of the row (9! cycles): the best shares 0 to 3 of 10 pairs, the cycle of the row in the top 16 to 70 %, the best cycle `o l k e d y t m r p` = the order of the word)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Building blocks of the ciphertext (I182); docs/fakta/fakta.toml I182"
facts = ["I182"]
files = ["cipher_units_rs_run.txt"]
data_in_git = true
filled = "auto"
```

Building blocks of the ciphertext (I182)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [cipher_units_rs_run.txt](cipher_units_rs_run.txt).
