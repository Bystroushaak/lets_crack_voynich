# One inner contact per letter and an outer override (I567)

```toml
date = "2026-12-17"
name = "inner_key"
family = "astra"
what = "Choose one permanent inner contact per letter. At outer 53 or its opposite write qo and finish at 53."
question = "Can the parity construction dispense with a different table at each state and read joined EVA?"
measure = "Exact surviving keys, adjacent qo sites, held folios and minimum source deficits under arbitrary input naming."
null = "999 common permutations of input residues with the same key and home selection."
control = "VM2, physical collision witnesses, raw round trips, agreement with IT, held folios, all odd homes and exhaustive shared-letter renaming on six intervals."
script = "data/results/2026-12-17_inner_key/inner_keys.py"
verdict = "open"
result = "Six simple keys and six extended keys read joined EVA. Home 19 cannot write qokeedy. At selected home 7 key 52 reads 256/448 held sites, matched by 90/999 controls. Even a free renaming misses 74/373 sites in the best complete book."
facts = ["I567"]
commit = "4186c7b8"
scripts = ["data/results/2026-12-17_inner_key/inner_check.py", "data/results/2026-12-17_inner_key/inner_input.py", "data/results/2026-12-17_inner_key/inner_keys.py", "data/results/2026-12-17_inner_key/inner_scores.py", "data/results/2026-12-17_inner_key/solis.py", "data/results/2026-12-17_inner_key/verify_solis.py"]
files = ["check.txt", "collision_plan.md", "collisions.tsv", "demo.txt", "draws.tsv", "home_scores.tsv", "homes_plan.md", "input.tsv", "input.txt", "input_plan.md", "keedy.tsv", "keys.tsv", "keys.txt", "panel.tsv", "plan.md", "prefix.tsv", "prefix_plan.md", "replay.tsv", "scores.tsv", "scores.txt", "verify.txt"]
data_in_git = true
filled = "17 Dec 2026"
```

[See the half turn](../../../remotefox/astra/working_machines.md).
The [standalone reader](solis.py) uses the Python standard library.
With no arguments it encodes `solis` and decodes `tfqoet`. Try
`--decode keedyqo` with the default home 7, then with `--home 19`.
The start defaults to 53, immediately after qo. The input labels
`abcdefghilmnorstu` are arbitrary. No word has been translated.

## How to use the key

The [parity test](../2026-12-17_short_returns/README.md) keeps the
outer on odd positions by choosing an inner spoke of the same parity
as home. Fix a primary spoke and ring 3 or 4 for each input letter.
Normally write the assigned unit after turning both discs to that
spoke. If the outer reaches 53, write qo instead. If it reaches 19,
turn both half a turn to put 53 under the pointer and write qo.
Return only the inner to home. For the inverse, the letter for qo
is the one that would bring the outer to 53 or 19. The two possible
spokes are copies of the same letter. A proposed ordinary reading is
invalid if this operation would replace it by qo.

| Home parity | Cuts allowed inside | Assignments | Physical choices | Joined keys |
|---|---|---:|---:|---:|
| Odd | Single units | 24 | 24 | 6 |
| Odd | Include ke and te | 310 | 334 | 12 |
| Even | Either | 0 | 0 | 0 |

An assignment fixes a different ordinary unit for each of the 17
letters. Physical choices also count different contacts for the same
unit. The second row includes the first. On even spokes the letters
labelled g and m both have only d. The twelve surviving codes include
qo and have unique concatenated decoding. For all 298 rejected
assignments at home 19, `collisions.tsv` exhibits two inputs starting
and ending at outer 53 with the same joined output. Additional text
cannot resolve those collisions. The rejection witnesses were built
at home 19. The home sweep below keeps just the twelve sufficient
codes. It does not search for additional rescued codes at other homes.

## Why the original home fails

After qo, a run of ordinary units must avoid returning to the starting
residue modulo 17. Such a return would force qo. In all six basic keys
at home 19 the path is fixed.

| Intended | Primary spoke | Outer after turn | Written |
|---|---:|---:|---|
| k | 33 | 67 | k |
| e | 9 | 57 | e |
| e | 9 | 47 | e |
| d | 37 | 65 | d |
| y | 7 | 53 | qo |

In the other six keys there is no e unit. No longer unit can change
this parse. The clean joined ZL runs contain 306 `qokeedy` on 264
lines across 54 pages. Agreement at corresponding IT word slots leaves
272 on 236 lines and 52 pages. This is a transcription check. It
does not certify every stroke on the scans.

## Does changing home rescue it?

There are 17 distinct odd homes modulo 34. For a prefix of n steps,
return occurs when the sum of the primary spokes equals n times
home modulo 17. Replay agrees for all 204 home and key combinations
on every segmentable interval. Use all 2,215 ZL intervals from just
after one qo through the next. Select the key on 1,767 sites and test
on the other 448, from folios numbered 0 modulo 5. Use the same
selection on every common permutation of the 17 input positions.
The shuffled positions are a control on the relation between the
steps and the symbols. They need not be physically printed there.

| Homes | Training choice | Held sites | Control median | Controls at least as good |
|---|---|---:|---:|---:|
| 19 | Key 55 | 209 | 219 | 621/999 |
| All odd | Key 52 at 7 | 256 | 245 | 90/999 |

The choices and scores are the same with the six extra keys.
Home 7 was considered after observing the failure at 19. The page
split does not undo prior inspection of the corpus. Key 52 reads
1,355 sites, 614 distinct spellings and 1,050 of 1,660 agreement
sites. Its vocabulary admits 1,598 ZL sites before the return test.
All six I564 design strings work, accounting for 373 sites. The
remaining score is 982 of 1,842. Selecting on all ZL instead gives
156 of 999 controls at least as good under the odd-home search.

## Does the selected key supply a possible input?

A free permutation of input names still has to preserve repetitions
and shared letters. The six paths at home 7 read as follows.

| After qo | Example input | ZL sites |
|---|---|---:|
| keedyqo | tiicgs | 126 |
| teedyqo | siicgt | 29 |
| kedyqo | ticgu | 81 |
| keeyqo | tiigm | 83 |
| keyqo | tigo | 27 |
| tedyqo | sicga | 27 |

The first two exchange the letters on the ends. For each of 742,560
distinct assignments of t, i, c, g and s, give the remaining four
letters separate names by maximum matching. Each path gets at most
its observed count or the number of occurrences of the assigned
string in a whole source, whichever is smaller. Bounds ignoring
conflicts between the last four names skip rows that cannot improve.
Replay the winning strings by direct search. All positions, including
word and line joins, are available.

Among 21 complete long books the best independent renamings supply
373 of 373. A common renaming misses at least 74, or 43 of 292 on
agreement alone. Both minima are on Boccaccio's commentary. Testing
only the exchanged pair still misses at least 24 of 155, or 13 of
126 on agreement. This limits the selected key on these particular
books. It does not exclude other messages, other alphabets, markers
that carry additional information or other ways to read the wheel.

## Reproduction

1. The demonstration needs only `solis.py`. For the research scripts
   use the repository environment and scripts directory on the Python
   path. Supply a common scratch directory via `--out` for tables.
2. Run `inner_keys.py`, `inner_check.py` and `inner_scores.py` in
   order. These give the contacts, collision and prefix witnesses,
   page panel, all 204 settings and the 999 draws.
3. Run `inner_input.py` with `--lang latin`, then `--lang italian`,
   then once without a language to combine the tables. `replay.tsv`
   gives the literal source counts and `input.tsv` the maxima.
4. Run `verify_solis.py` against the archived key. It checks all
   19,652 odd-home transitions and 68 complete round trips of 1,200
   folded Latin letters. The plans give the sequence of decisions.
