# 2026-10-26 bench_three_forms

```toml
name = "bench_three_forms"
date = 2026-10-26
datum_zdroj = "git: commit e0186e29, which added the oldest file"
family = ""
what = "Three graphic forms: `ckhy`, `kchy`, `keey` (I221)"
question = "Three pen forms of one word, or different words? ckhy (a bench), kchy (the sign and a joined ch, in the canon kee) and keey (the sign and a written-out ee)."
measure = "not written"
null = "not written"
control = "box.control, free flow, on the hand's own words: the base text = the forms dealt among the tokens of every word (nothing of page or neighbours left); plants on it, s = 0.2 and 0.4: \"page s\" (every page draws a preferred form uniformly; a token takes it in share s where it is a form of its word and not the word's dominant form; the minority plant of bench_shape_page), \"cont s\" (in share s the bench before y, the first other form of the word elsewhere: the continuation is held in the word, so this is a negative), \"nbr s\" (different words in different company, in share s of the words with >= 2 forms: the word's distinct previous words dealt among its forms, the next words likewise, and every t…"
script = "scripts/analysis/lavice/bench_three_forms.py"
scripts = ["scripts/analysis/lavice/bench_three_forms.py"]
commit = "e0186e29"
verdict = "partly / with reservations"
result = "partly. By the registered rule \"they are not one word\", factually weaker. The distribution of forms across pages differs above the null (page correlation z 25.5 / 18.2 / 25.6, the check passed), but it is carried mainly by the joined `ch` against the written-out `ee` (z 24.5 / 17.8 / 25.3), bench against `ee` only 5.0 / 2.3 / 4.8. Truly different words by the canon go across pages equally strongly (count of `e`: 17.0 / 14.8 / 28.0), so the page cannot tell \"another word\" from \"the same word in another form of the pen or setting\". Neighbours do not differ in hands 2 and 3 (power 1.0), in hand 1 they do (z 3.4); but the neighbour gauge does not tell apart even known different words. `sh` undecided (checks failed, 36 / 22 / 14 words). · I221: The forms `ckhy` / `kchy` / `keey` of the same core are distributed differently across pages, but it is carried mainly by the joined `ch` against the written-out `ee`; the difference across pages (configuration of the wheel) does not tell another word from another form of the same word, and the neighbours do not tell apart even known different words. Formally RemoteFox's prediction (\"they are not one word\") fits, factually only in part. (page correlation z 25.5 / 18.2 / 25.6; `ch`|`ee` 24.5 / 17.8 / 25.3; bench|`ee` 5.0 / 2.3 / 4.8; reference count of `e` 17.0 / 14.8 / 28.0; neighbours (the same neighbour) z 3.4 / 0.85 / 0.55 (power 1.0))"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Three graphic forms: `ckhy`, `kchy`, `keey` (I221); docs/fakta/fakta.toml I221"
facts = ["I221"]
files = ["bench_three_forms_run.txt"]
data_in_git = true
filled = "auto"
```

Three graphic forms: `ckhy`, `kchy`, `keey` (I221)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [bench_three_forms_run.txt](bench_three_forms_run.txt).
