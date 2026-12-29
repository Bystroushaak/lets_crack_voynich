# 2026-11-13 practical_today

```toml
name = "practical_today"
date = 2026-11-13
what = "The practical test of the short-programs cracker (practical.py, script unchanged) on four plants of 3 Nov, run over today's code: the reading after 7 and 9 Nov (`sh` and `ch` signs of the wheel, a bench gallows one sign) and the cut core of 10 Nov."
question = "Does the blind check of 3 Nov hold on today's code too? Does the cracker, without knowing the program, key and setting, find the planted text readably?"
measure = "The threshold of practical.py unchanged: readably = up to duplicates >= 0.85 and exactly >= 0.70 of the written letters; the place of the first readable program on the screen by V."
null = "None, it is a check of the tool."
control = "This is a check: plants `fixed fav:1`, `fixed fav+slips:41`, `cut thread fav:1`, `walk val:11`, the same draws and seeds as 3 Nov (data/results/2026-11-03_short_programs_walks), Latin left out of the models, the shape of f58r. The plants with errors also carry 10 % of foreign pieces (F 0.1), which is against the model without filler (RemoteFox 6 Nov); the second stage with tolerance (retolerant.py, I272) is not run here."
script = "scripts/bruteforcers/short_programs/practical.py"
commit = "589a0490"
verdict = "unchanged since 3 Nov"
result = "Fixed quadrant cleanly: readable, place 1. Path by quadrants, valid draw: readable, place 1. Cut through a thread: unreadable, the program given returns 0.224 of letters, the true key 0.791. Fixed with scribe errors by exact reading: unreadable, true key 0.753 / 0.701, read 0.76 of words. The numbers differ from 3 Nov by at most the third decimal place; the true program is now visible on the screen of the fixed space (place 1, for the cut 23, for errors 2), in the main run of 3 Nov it was not there."
facts = []
files = ["practical_run.txt", "practical_rows.jsonl"]
data_in_git = true
filled = "by hand (the wheel agent, 13 Nov 2026)"
```

**Why.** RemoteFox 13 Nov: the runs forward are to be repeated on the new VM through the pool, but first he wants "to have confirmed that we will be able to find it when we find it, i.e. that the tools really work and are good for something". This is the first step: where the blind check stands today.

**What it says.** The change of the reading and of the cut core neither broke nor improved the practical test. What held on 3 and 4 Nov holds still:

| kind of plant | state |
|---|---|
| a fixed piece per letter, favourable draw, cleanly | finds (3 Nov: 5 of 5) |
| a fixed piece, favourable draw, scribe errors | by exact reading no; with the second stage 5 of 5 (4 Nov, I272) |
| a fixed piece, valid draw | cleanly 2 of 5, with errors 0 of 5 even with the true key (the text loses letters into the spaces of the wheel) |
| a piece of variable length (cut through a thread) | no, 0 of 3; the false key has more bits than the true one |
| path by quadrants | 6 of 15 cleanly |

**Limits.** Four plants, one draw per kind. The space is the space of short programs of 3 Nov (`steps.py`); programs over the cut core of 10 Nov (three discs, a mark on a sign, the sign under the mark as a choice) are not in it and have no blind check at all.
