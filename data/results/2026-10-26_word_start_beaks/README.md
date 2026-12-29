# 2026-10-26 word_start_beaks

```toml
name = "word_start_beaks"
date = 2026-10-26
datum_zdroj = "git: commit fcaf80f7, which added the oldest file"
family = ""
what = "Word starts from ring 1 and beaks as teleports (I233)"
question = "RemoteFox (26 Oct 2026): \"the beaks may be teleports: you enter a beak and come out at the beak by qo, or take ok from okeey, or da from daram\". The items after the three beaks of ring 1 (308.2: `saly soeos`; 332.4 `vs`: `ar okees o d`; 195.5: `r okeey daram qokar`) begin with sa so ar ok da qo, the book's common starts (not ot, 9 %; but `ot` lies on the rays after the beaks on other rings: ring 3 `otey` at 316.6, ring 4 `otodal` at 202.7 right under `okeey`)."
measure = "as word_start_likelihood: a pointer landing uniformly on an item of the source, P(start | source) with smoothing ALPHA per start type of the hand, bits = mean log2 P per word. Sources: (i) ring 1 whole; (ii) the stretch U3 of ring 1; (iii-a) the first K items of 2 or more units after each beak on ring 1; (iii-b) the items of rings 1, 3, 4 of 2 or more units lying inside the arc of WIDTH degrees after each beak. q as a sign (dropped) and as a piece (kept). value = bits(source) - bits(ring 1)."
null = "(iii-a) three windows of K consecutive items at random places of ring 1; (iii-b) three arcs of WIDTH at random starts over rings 1, 3, 4 (DRAWS draws each): z of the source's bits against them."
control = "none of its own (the plant of word_start_likelihood stands for the measure); the rows can give \"holds\" or \"weak\", never \"no\". Prediction (written before the run) (iii-a) above ring 1 by 0.2 to 0.5 bits per word (the windows hold ok, da, qo, sa, so and drop ring 1's rare starts), but inside the random windows of ring 1 that hold `ok` (|z| < 2); (iii-b) near (iii-a), `ot` added; U3 under ring 1."
script = "scripts/analysis/kolo/word_start_beaks.py"
scripts = ["scripts/analysis/kolo/word_start_beaks.py"]
commit = "fcaf80f7"
verdict = "weak"
result = "weak, rather against. (1) ring 1 against 3+4 −0.06 / −0.05 / −0.10 (z −1.8 / −1.3 / −2.0, `q` as a mark). (2) ring 3 is as good as 1: hand 1 −7.67 against −7.74 bits per word, hand 2 −7.41 / −7.28, hand 3 −7.46 / −7.43. (3) windows after the beaks z −0.24 to +1.51 against random windows. The check failed: plant (30 % of words with the start of an item of ring 1) z 1.21 and 1.37, threshold 3."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Word starts from ring 1 and beaks as teleports (I233)"
facts = []
files = ["word_start_beaks_run.txt"]
data_in_git = true
filled = "auto"
```

Word starts from ring 1 and beaks as teleports (I233)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [word_start_beaks_run.txt](word_start_beaks_run.txt).
