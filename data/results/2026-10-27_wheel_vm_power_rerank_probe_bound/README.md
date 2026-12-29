# 2026-10-27 wheel_vm_power_rerank_probe_bound

```toml
name = "wheel_vm_power_rerank_probe_bound"
date = 2026-10-27
datum_zdroj = "git: commit c9329830, which added the oldest file"
family = ""
what = "Power probe for wheel_vm_power_rerank, before any rerank of the 160 jobs: which score of the decoded text tells a reading from mush when the decoder itself carries a language?"
question = "Does a score the bigram decoder cannot manufacture see the ceiling, put the true program above its twin and stay quiet on a page of random words that the search itself set up?"
measure = "four scores of the decoded stream (rerank.segments: the decoded letters, a slipped word breaks a run), each per letter under geo_readback.LatinModel (the search's language, the held-out text as the search): tri bigram decode (the search's Machine), mean log2 P of the trigram (the first look, as reference); gain bigram decode, mean over the trigram positions of log2 P3(c | a b) - log2 P2(c | b): what the trigram knows beyond the bigram the decoder used; on a stream drawn from the bigram its expectation is <= 0 (Gibbs), on Latin it is the letters' conditional information; flat tri the same program decoded with a flat language (unigram and bigram uniform: only the program's structural score ch…"
null = "the same program at the same settings, same decoder, on NULL_PAGES pages of random words of the same lengths (wheel_vm.random_words_page, seeds NULL_SEED + k); z per row."
control = "per score, registered before the run: (1) the ceiling rows of draws whose ceiling reads (letters back >= 0.3 and >= 2x chance) z >= 3; (2) the true program above its twin (z true - z twin > 0) in A and B of seed 0, both at the settings their search found (the twin = the best program by excess one axis away); (3) a page of random words (seed RANDOM_SEED) taken as the cipher, its settings searched by floor 1 for the true program and the twin, then decoded and scored against the nulls at those settings: z < 3 (the search's freedom does not make a reading). A score that passes all three goes to the rerank."
script = "scripts/wheel_vm_power_rerank_probe.py"
scripts = ["scripts/wheel_vm_power_rerank_probe.py"]
commit = "c9329830"
verdict = ""
result = "not written"
zdroj_vysledku = ""
facts = []
files = ["wheel_vm_power_rerank_probe_bound_run.txt"]
data_in_git = true
filled = "auto, výsledek nezapsán"
```

Power probe for wheel_vm_power_rerank, before any rerank of the 160 jobs: which score of the decoded text tells a reading from mush when the decoder itself carries a language?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git. There is no result in FAKTA or in an experiment record that would name the files.

Files: [wheel_vm_power_rerank_probe_bound_run.txt](wheel_vm_power_rerank_probe_bound_run.txt).
