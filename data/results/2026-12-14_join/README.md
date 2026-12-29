# Joining q intervals and testing a second unvoiced move

```toml
name = "join"
date = 2026-12-14
family = "astra"
what = "Fixed input strings on continuous spans and extensions of a partial Latin key"
question = "Can the same input assignments carry through overlapping pairs, and does leaving one movement unvoiced predict new spellings?"
measure = "Full input tables, dictionary fits, shared key positions and conflicting sets of possible inputs."
null = "Free inputs, alternate omitted positions and shuffled assignments to the same fourteen slots."
control = "Direct counting, replay using absolute spokes and independent enumeration of both sides of the qoty conflict."
script = "data/results/2026-12-14_join/joined.py"
scripts = ["data/results/2026-12-14_join/join_abs.cpp", "data/results/2026-12-14_join/join_check.py", "data/results/2026-12-14_join/join_conflict.py", "data/results/2026-12-14_join/join_extra.py", "data/results/2026-12-14_join/join_follow.py", "data/results/2026-12-14_join/join_hold.py", "data/results/2026-12-14_join/join_lex.py", "data/results/2026-12-14_join/join_score.py", "data/results/2026-12-14_join/join_test.py", "data/results/2026-12-14_join/joined.py"]
commit = "cbff7308"
verdict = "partly"
result = "At a five-token vocabulary threshold only omission of the second input leaves a base after sixteen spellings and the additional pairs. Another bridge and incompatible readings of qoty restrict this fitted table."
facts = ["I472", "I473", "I474"]
files = ["join_check_run.txt", "join_conflict_run.txt", "join_extra_run.txt", "join_follow_run.txt", "join_hold_run.txt", "join_lex_run.txt", "join_score_run.txt", "join_test_run.txt", "joined_run.txt"]
data_in_git = true
filled = "14 Dec 2026"
```

**Result** In the [repeated interval study](../2026-12-14_echo/README.md), 38 choices of three inputs allowed some fixed assignment across ten spellings. All 38 can also keep their settings through the readable longer spans. Leaving the second move of each spelling out of the Latin word yields a family of sixteen-spelling fits sharing 14 of 17 letters. The fits disagree with another short piece of text. Given the fitted anchors, the sets of possible inputs for `qoty` on f58v.32 and f79r.9 are disjoint without applying a dictionary to `qoty`.

**Limits** This is an exploratory search after inspection, with many choices of samples, cuts, thresholds and scoring rules. A new combination can reuse a previously inspected line. Overlapping sites and related assignments are dependent. The dictionary contains noise and folded forms. The recorded keys illustrate a failed extension. They do not establish a decipherment. There is no planted control for the entire search.

## I472 · Keep the state through intervening text

Take the 38 surviving base assignments in [the previous run](../2026-12-14_echo/latin_free_run.txt), at offsets (13,32) and (19,32). Each assigns inputs to `qokeedy`, `qokedy` and `qokeey`. Rebuild possible inputs for seven other spellings from the same fitting excerpts. Include all 22 earlier closed pair types. For a second pass concatenate written groups in each reliable fragment, retaining the previous replacement of `ain`, `aiin` and `aiiin` by `N`. A closed interval begins at q and ends just before the next q. Keep the span from the first to the last closed interval in the set of ten, including all intervening intervals. Require at least two known intervals. Check the closing q as the start of the next move.

The two project readings agree on all 67 spans, which range from two to six intervals. Give each span an arbitrary start. All known intervals inside it require their prescribed inputs. Other intervals need only a continuous path. At either offset pair two spans fail even with every input free.

| Locus | Fragment containing the obstacle |
|---|---|
| f103r.37 | qokeodair |
| f108r.31 | qoiedyotedy |

Both contain a residual `i`. The only literal i in the compact UNIT table occurs in the tail of outer entry 30, `d aiir`. The reader uses only the head on that ring. No choice of offsets in this reader can emit that i. Set those two spans aside explicitly. A reading of all 67 would have no solutions.

The [enumeration](joined_run.txt) counts 42,337,339 full assignments for the previous pair tests and 33,945,054 after the 65 readable spans. All 38 bases still have solutions. Each assignment fixes one input sequence per spelling. Individual physical paths do not multiply this count. Once the three anchor inputs are fixed, each span constrains at most two other distinct spellings. Compute their allowed pairs, intersect repeated constraints and sum the products of possible extensions along each component of the resulting forest.

[Direct counting](join_check_run.txt) on the remaining constrained variables confirms the final total. For one witness per base, an independent reader using absolute spokes passes 342 fitting checks, 836 earlier pairs and 2,470 readable spans. The two impossible spans fail on all 38 bases, giving 76 failures as expected.

## I473 · Leave one move out of the proposed Latin word

The physical path stays intact. Only the mapping to a folded Latin word changes. The unvoiced input still has to be identical every time the spelling occurs. Use one injective partial key, the previous Latin vocabulary and a minimum number of reference tokens for each folded word. Different spellings may represent the same word. Each cell below counts bases out of 38 with at least one ten-spelling fit. The columns count tokens per word.

| Move left unvoiced | 1 | 5 | 20 | 100 |
|---|---:|---:|---:|---:|
| None | 0 | 0 | 0 | 0 |
| Repetitions within each run of equal inputs | 9 | 0 | 0 | 0 |
| One of two equal initial inputs | 9 | 0 | 0 | 0 |
| First | 38 | 20 | 3 | 0 |
| Second | 36 | 16 | 1 | 0 |
| Penultimate | 2 | 0 | 0 | 0 |
| Last | 7 | 0 | 0 | 0 |

[The search log](join_lex_run.txt) gives examples of individual fits. Continue with the first and second positions at minimum five. As before, look for a q-initial written group between two known written groups. Seven further excerpts introduce six spellings. The last known group can end inside the final emission.

| Locus | Left | New | Right |
|---|---|---|---|
| f26v.5 | qoteedy | qokody | qotedy |
| f75r.42 | qokeedy | qoteey | qoteedy |
| f77r.20 | qokeedy | qoteey | qokN |
| f79v.12 | qokedy | qoltedy | qotedy |
| f105r.28 | qoteedy | qoeey | qokeedy |
| f108r.24 | qotedy | qoked | qotedy |
| f111v.9 | qokeey | qokey | qokN |

Outside these seven loci find every adjacent pair of the sixteen spellings containing at least one of the new six and followed by a closing q. Erase spaces for this pair test. There are eight ordered pairs at ten sites. [Search jointly](join_extra_run.txt) over all extensions of each original base, including a new choice of the earlier seven inputs within their permitted sets. The lower threshold in two rows applies only to the six new spellings.

| Omitted | New minimum | Bases entering | Add qoteey | Also qoked and qoeey | All six | Also ten sites |
|---|---:|---:|---:|---:|---:|---:|
| First | 5 | 20 | 3 | 0 | 0 | 0 |
| First | 1 | 20 | 4 | 2 | 1 | 0 |
| Second | 5 | 16 | 3 | 1 | 1 | 1 |
| Second | 1 | 16 | 4 | 1 | 1 | 1 |

At minimum five, the sole base is number 13 in zero-based log order, at offsets (13,32). [Enumerating its extensions](join_follow_run.txt) gives 280 input tables and 108 distinct folded word tables. They induce three partial keys, two of size 15 and one of size 14. They agree on the following fourteen letters. A dot denotes an unassigned position.

```text
index   00 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16
letter   f  s  a  o  e  c  .  d  l  .  m  i  .  t  g  n  u
```

Repeating the same extraction with sixteen known spellings gives just `qoteey qeol qokeey` on f112r.11. All 280 tables force one possible input for the middle group, spelling `ans` after the second move is silenced. It occurs once in the reference vocabulary. None passes the same five-token threshold here.

[Repeating the span test](join_test_run.txt) gives 84 spans, 82 readable, and 240 of 280 tables passing every readable span. The other 40 fail only on f3r.13. Requiring all adjacent written pairs instead yields 80 ordered pairs at 254 sites. Every table fails between nine and twelve sites. This stronger requirement depends on written boundaries.

## I474 · A conflict that survives removal of the dictionary

Take three successive written groups starting with q. Require the first two to contain no further q. Exactly one of these two must be a known spelling. Call it the anchor. Limit the new group to eight compact signs. Take the third q as a closing marker. Require the full input of the anchor to be one of its recorded inputs across the 280 tables. Allow an independent choice of table per pair, even within repeated tests of the same spelling.

[The resulting 59 ordered pairs](join_hold_run.txt) at 60 sites contain 44 new spellings. Read the other block either forwards from the anchor or backwards into it. Only 42 new spellings admit a fixed input of at least two moves across their occurrences under this relaxation. The pair beginning with `qockhy` at f107r.45 is mechanically impossible even if the anchor is released. The other failure is more informative.

| Locus | Required sequence | Inputs for qoty, including any one-move readings |
|---|---|---:|
| f58v.32 | qoty qokar q | 18 |
| f79r.9 | qolchey qoty q | 27 |
| f80r.35 | qoty qokN q | 236 |
| f80v.24 | qokey qoty q | 210 |
| f82r.29 | qotedy qoty q | 29 |

All five excerpts are writable with free inputs. The first row pools five allowed inputs for `qokar`. Its 18 candidates have empty intersection with the second row, with the fourth and with the fifth. Even a single such pair excludes all 280 extensions if `qoty` has the same input everywhere. These closed fragments can be checked directly without depending on the spaces. Both transcriptions contain the patterns. [Independent absolute-coordinate enumeration](join_conflict_run.txt) includes single moves and checks every longer sequence against the forward and backward calculation. The table counts physical input strings before omitting the second index. The earlier pair log counts distinct strings after omission.

### Does the partial key nevertheless help locally?

For each of the 59 pairs separately, including the impossible pair on f107r.45, omit the second input of the new spelling and count a success if any remaining string spells a reference word. Use only its fourteen shared letter assignments and test all six completions on the three other slots. Ignore demands that the same new spelling receive a common reading across pairs. This is a deliberately generous score. Randomly permute the fourteen assigned letters over the same slots 99 times. Keep all allowed input strings and try the same six completions per shuffle. Select the best completion for the whole sample in each trial.

| Minimum tokens | Best of six, out of 59 | Shuffled minimum / median / maximum | Shuffles at least as high out of 99 |
|---:|---:|---|---:|
| 5 | 54 | 40 / 50 / 56 | 8 |
| 20 | 50 | 35 / 45 / 53 | 11 |
| 100 | 42 | 31 / 39 / 49 | 24 |

[The shuffle log](join_score_run.txt) includes every completion of the partial key. The permutations condition on the chosen geometry and the anchor inputs. They do not repeat the search that selected them. Some loci were involved in fitting the anchor inputs. These are descriptive comparisons.

## Reproduction

**Files** The Python drivers and the independent C++ reader are beside their logs. The earlier list of 38 bases in `latin_free_run.txt` is read directly from the [previous study](../2026-12-14_echo/README.md). From `data/` in the project environment, use the commands below. Each driver writes its report to standard output. The scratch directory also holds the intermediate input tables, keys and input alternatives.

```bash
E="$PWD/results/2026-12-14_epicycle"
Z="$PWD/results/2026-12-13_astra"
V="$PWD/results/2026-12-14_echo"
L="$PWD/results/2026-12-14_join"
Q=$(mktemp -d)
export PYTHONPATH="$L:$V:$E:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1
python3 "$V/echo_data.py" "$Q"
for i in "$V/verify_echo.cpp" "$L/join_abs.cpp"; do
    g++ -std=c++17 -Wall -Wextra -O3 -march=native -I "$V" -I "$Z/2026-12-13_phase" "$i" -o "$Q/$(basename "$i" .cpp)"
done
for i in joined join_check join_lex join_extra join_follow join_test join_conflict join_hold join_score; do
    python3 "$L/$i.py" "$Q"
done
```
