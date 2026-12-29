# 2026-10-13 frame_core_counts

```toml
name = "frame_core_counts"
date = 2026-10-13
datum_zdroj = "git: commit d0b9e6fd, which added the oldest file"
family = ""
what = "Frame and core of the word: is the frame an independent setting mark that is walked word by word?"
question = "Three cheap counts that RemoteFox's theory of 13 Oct 2026 implies (\"the edges of the word carry the position, the core the message\"; the quarters are walked inside a line; the wheel turns one place per line or once per page), on the paragraph lines of hands 2 and 3 (words as written, word_parts split):"
measure = "not written"
null = "= 20 shuffles each; \"z\" is (value - null mean) / null std."
control = "not written"
script = "scripts/archive/analysis/frame_core_counts.py"
scripts = ["scripts/archive/analysis/frame_core_counts.py"]
commit = "d0b9e6fd"
verdict = "no / holds"
result = "no for both. I(frame; core) = 2.29 bits against 0.97 with shuffled cores (`k` takes `qo·`, `t` takes `o·`, `ch`/`sh` a bare frame). The same frame at a distance of 4 words as by chance (z +0.7), at a distance of 2 more often (z +5), at 7 and 8 more rarely (a drift along the line). Frame × order of the line on the page z +3, mainly the first line of a paragraph. · I118: Frame of the word (start × ending) and core: the frame is not an independent setting mark and walking the quarters word by word is not in it (hands 2 and 3, 2,277 lines, 22,064 words: 123 frames (5.85 bits), 1,904 cores (6.2 bits); I(frame; core) 2.29 bits against 0.97 ± 0.005 with shuffled cores; the same frame at a distance of 4 words 3.83 % against 3.72 % ± 0.14 (z +0.7), at a distance of 2 4.26 % against 3.76 % (z +5), 7 and 8 below chance; I(frame; order of the line on the page) 0.207 against 0.196 ± 0.003)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Frame and core of the word: is the frame an independent setting mark and is it walked word by word?; docs/fakta/fakta.toml I118"
facts = ["I118"]
files = ["frame_core_counts_run.txt"]
data_in_git = true
filled = "auto"
```

Frame and core of the word: is the frame an independent setting mark and is it walked word by word?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [frame_core_counts_run.txt](frame_core_counts_run.txt).
