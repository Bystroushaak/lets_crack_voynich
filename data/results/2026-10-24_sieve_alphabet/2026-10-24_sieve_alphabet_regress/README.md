# 2026-10-24 sieve_alphabet_regress

```toml
name = "sieve_alphabet_regress"
date = 2026-10-24
datum_zdroj = "git: commit bd12a5a3, which added the oldest file"
family = "sieve_alphabet"
what = "Axis of the sieve alphabet (I185)"
question = "(check) do the plants that are lossy under fold (sieve_pool.LOSSY_PLANTS: ring 2 and sign inputs) read back under merge / drop, and do they still pass floors 2+3 against their own text; does every plant read exactly as in the check of measure 2 under fold (regress)."
measure = "readback: share of SEEDS seeds where sieve_axes.judge_readback passes (amb2 <= TAU); floors 2+3: the joint P(pass) of the kept conditions over draws as sieve_pool.check_summary (a draw passes when one of its 9 languages x 5 F texts has every kept condition inside the plant's band), DRAWS_HERE draws."
null = "the plant's own fold readback (the same core and seeds): what the sieve does today."
control = "regress: every plant of sieve_pool.plants() under fold, the 20 readback seeds and the masks of draw 1 x 9 languages x 5 F against the RESULT lines of the check parts (bit for bit)."
script = "scripts/archive/analysis/sieve_alphabet.py"
scripts = ["scripts/archive/analysis/sieve_alphabet.py"]
commit = "bd12a5a3"
verdict = "holds"
result = "holds. The open alphabet shrinks exactly to the number of cells of the input: merge (fixed order of merging following Alberti) or drop (leave out the rarest letters). 8 of 12 inputs of the grammar have fewer cells than 19 (row of seventeen 15 to 16, signs 10 to 17). Lossy plants under fold read back in 0 to 45 % of draws, under merge and drop in 100 %, floors 2+3 100 % everywhere; plant 22 (17 cells) reads back in all three. Fold against measure 2 bit by bit. · I185: Axis of the alphabet of the sieve (open alphabet shrunk to the number of cells of the input, fold / merge / drop): lossy plants under merge and drop read back, fold unchanged (the sieve took 19 letters; 8 of 12 inputs of the grammar have fewer cells (`in1sign` 12, `in2item` 16, `in2sign` 15, `in2unit` 16, `in3sign` 10, `in3unit` 16, `in4sign` 17, `in4unit` 18); 9 lossy plants readback (without language) under fold 0 to 45 % of draws, under merge and drop 100 %, floors 2+3 100 % everywhere; fold against measure 2 bit by bit (0 of 29 plants differ))"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Axis of the sieve alphabet (I185); docs/fakta/fakta.toml I185"
facts = ["I185"]
files = ["sieve_alphabet_regress_run.txt"]
data_in_git = true
filled = "auto"
```

Axis of the sieve alphabet (I185)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [sieve_alphabet_regress_run.txt](sieve_alphabet_regress_run.txt).
