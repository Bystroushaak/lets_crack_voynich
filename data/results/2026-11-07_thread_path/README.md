# 2026-11-07 thread_path

```toml
name = "thread_path"
date = 2026-11-07
what = "The path of the thread: how many consecutive words of a line are composed by one position of the wheel (one angle of the thread, one turn of the inner disc) and from which pieces; the shape \"along the outer ring to the thread, a jump down, along the inner one from the thread\" against the mirror and the other two-piece shapes on all words of f66r and f58r"
question = "Does one position of the wheel (thread, cut 12|34) compose several neighbouring words of a line of f66r and f58r? Is the word at the top from the start of the item to the thread and at the bottom from the thread to the end of the item (one path, thread = the place where the ring is skipped)? Does that shape compose more words of the page than the mirror (at the top from the thread, at the bottom to the thread)?"
measure = "none: an observation. First printout: runs of consecutive words whose placements (up to 3 pieces, every reading of the canon) share one box thread angle × psi of the disc, and the chain with the fewest pieces. Second printout: the number of words of the page that a two-piece placement of the given shape composes (rule, mirror, before+before, after+after), the turn of the disc free per word and one turn per paragraph (the best for each shape separately)."
null = "none (an observation); the mirror shape by the same code on all words of the page stands in place of a null of the shape; the shuffled wheel is missing"
control = "none; the composition of pieces from the wheel is tested by the tests box.wheel; ch and sh signs of the wheel (WheelSigns), benches in the canon"
script = "scripts/analysis/kolo/thread_path.py"
verdict = "observation"
result = "f66r, paragraph 1, line 4: the first four words `qokeeody qokeody qokeody qokar` are composed by one position of the wheel, thread 224.6 to 231.4°, the inner disc turned by −32.7 to −24.6°; word = at the top `qok` (`qokar` to the thread) + at the bottom `eeody` (`oteeody` from the thread), `qokeody` the same with the glyph under the thread left at the top (common box 1.1°), `qokar` the whole item; the sixth word `qokeeody` the same position, `sheky` (the whole item of ring 4) interrupts it. The same shape at the two-piece placements `okedy`, `okeody`, `qokaldy`, `shedy`; `psheody` is not composed in up to three pieces. As a rule of the page no: with the turn free per word the rule f66r 126 of 287 (0.439), f58r 113 of 373 (0.303), the mirror 112 (0.390) and 130 (0.349), the other two-piece shapes 0.15 to 0.26; with one turn per paragraph the rule 57 (0.199) and 54 (0.145), the mirror 45 (0.157) and 58 (0.155), deep under 0.90; `ch` and `sh` as signs of the wheel"
facts = ["I290"]
files = ["thread_path_run.txt"]
data_in_git = true
filled = "by hand (Fable, wheel agent 2, 7 Nov 2026); recomputed 7 Nov with ch, sh as signs of the wheel"
```

**What is seen.** RemoteFox 7 Nov: "no second thread, that's shit to use and it gets tangled. they are steps"; "what makes you cut off the left part once and the right one the other time?". On f66r, paragraph 1, line 4 of his reading (`qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary`) the first four words are composed by one position of the wheel (cut 12|34, thread): thread 224.6 to 231.4° (the row sign `d` of the fourth quadrant, 225 to 228°), the inner disc (rings 3 + 4) turned by −32.7 to −24.6° against the drawing. Under the thread: ring 1 (fixed) `qokar`, the thread passes through its `a`; ring 4 `oteeody`, the thread passes through its first `e`; ring 3 the start of `aiin`. Word = at the top from the start of the item to the thread (`qok`) + at the bottom from the thread to the end of the item (`eeody`) = `qokeeody`. `qokeody` = the same, the glyph under the thread (`e`) left at the top; the common box of both placements is 1.1° (a fifth of a click). `qokar` = the whole item. One path: along the outer ring to the thread, a jump down, along the inner ring from the thread onward; the thread is the place where the ring is skipped. Babble (neighbouring words different by a glyph) in this position = the glyph that the thread passes through belongs to the top or to the bottom; no second thread, no change of a sign in the middle. The fifth word `sheky` is the whole item of ring 4 and wants another turn (psi 228.8 to 243.8), the sixth `qokeeody` is again in the same position as the first four.

The only `q` of the wheel (`qokar`, 222.3 to 231.5°) lies above the places `o l d r` of the fourth quadrant; the thread on them gives a word in `qo…`. A hypothesis to verify: `qot-` ↔ thread on `l` (through the `o` of `qokar`, at the bottom `ot…`), `qok-` ↔ `d` (through `a`), `qoka-` ↔ `r`.

**Runs of words from one position** (first printout; thread = the angle of the thread, disc = the turn of the inner disc against the drawing; r1 to r4 = rings, "before" / "after" = the piece of the item before the thread / after the thread, without a note the whole item):

| line | words | thread | disc | pieces |
|---|---|---|---|---|
| f58r 0/4 | `otar otar` | free | psi 270.2 to 292.4 | center `otardaly` before (`otar`), 2× |
| f58r 0/4 | `char ar` | 338.0 to 341.1° | +230.9 to +238.7° | `char` = r3 `chedaiin` before (`ch`) + r1 `ar` whole; `ar` = r1 `ar` whole |
| f58r 0/4 | `al` | 176.6 to 180.7° | free | r1 `dal` after (`al`) |
| f58r 0/4 | `char ar` | 338.0 to 341.1° | +230.9 to +238.7° | as words 3 and 4 |
| f58r 0/4 | `ary ytalar` | 338.0 to 341.1° | +69.0 to +73.4° | `ary` = r1 `ar` whole + r4 `oteeody` after (`y`); `ytalar` = r4 `oteeody` after (`y`) + r3 `otal` after (`tal`) + r1 `ar` whole |
| f66r 0/4 | `qokeeody qokeody qokeody qokar` | 224.6 to 231.4° | −32.7 to −24.6° | r1 `qokar` before (`qok`) + r4 `oteeody` after (`eeody` / `eody`); `qokar` whole |
| f66r 0/4 | `sheky` | free | psi 228.8 to 243.8 | r4 `sheky` whole |
| f66r 0/4 | `qokeeody` | 224.6 to 231.4° | −32.7 to −19.9° | r1 `qokar` before (`qok`) + r4 `oteeody` after (`eeody`) |
| f66r 0/4 | `okedy` | 346.4 to 348.2° | +79.6 to +88.4° | r1 `okees` before (`oke`) + r4 `oteeody` after (`dy`) |
| f66r 3/0 | `psheody` | – | – | no placement in up to three pieces (skipped) |
| f66r 3/0 | `cfhol` | 37.0 to 40.1° | −2.0 to +4.9° | r1 `f` + r3 `lkeeol` after (`eeol`) |
| f66r 3/0 | `shofol` | 61.8 to 67.2° | −141.6 to −131.7° | r3 `sh` whole + r1 `ofol` whole |
| f66r 3/0 | `okeody` | 234.8 to 239.1° | −25.1 to −17.0° | r1 `okal` before (`ok`) + r4 `oteeody` after (`eody`) |
| f66r 3/0 | `qokaldy` | 224.2 to 226.2° | −96.0 to −90.8° | r1 `qokar` before (`qo`) + center `arkaldy` after (`kaldy`) |
| f66r 3/0 | `ytarody` | 184.2 to 187.1° | +42.7 to +51.4° | r3 `chety` after (`y`) + r2 `t` + r1 `karody` after (`arody`) |
| f66r 3/0 | `shedy shedy dair` | 313.7 to 316.6° | −39.4 to −36.3° | `shedy` = r3 `shes` before (`she`) + r4 `d` + r1 `saly` after (`y`), 2×; `dair` = outside `dairal` before (`dair`) |

**The null of the shape** (second printout; all words of the page in his reading, two-piece placements from two different rings, thread, cut 12|34; "turn free" = the disc may be turned differently for every word, "one turn" = the best single turn per paragraph for each shape separately):

| page | shape | turn free per word | one turn per paragraph |
|---|---|---|---|
| f66r (287 words, 5 paragraphs) | rule (at the top to the thread + at the bottom from the thread) | 126 (0.439) | 57 (0.199) |
| f66r | mirror (at the top from the thread + at the bottom to the thread) | 112 (0.390) | 45 (0.157) |
| f66r | before + before | 75 (0.261) | 27 (0.094) |
| f66r | after + after | 53 (0.185) | 24 (0.084) |
| f58r (373 words, 3 paragraphs) | rule | 113 (0.303) | 54 (0.145) |
| f58r | mirror | 130 (0.349) | 58 (0.155) |
| f58r | before + before | 56 (0.150) | 19 (0.051) |
| f58r | after + after | 86 (0.231) | 38 (0.102) |

Only by the rule (the mirror does not compose) 47 words of f66r / 42 of f58r, only by the mirror 33 / 59 (by the same code, outside this printout). The words in `q` all go only by the rule (24 of 47 on f66r, 16 of 42 on f58r), but that is trivial: `q` stands only at the start of `qokar` on the outer ring.

**Conclusion.** On one line of f66r the path of the thread is seen, with `ch` and `sh` as signs of the wheel unchanged (the first four words and the sixth in the same position, by the same pieces); as a rule of the whole page no: the mirror still composes the same as the rule, on f66r slightly less (0.390 against 0.439 with the turn free per word, 0.157 against 0.199 with one turn per paragraph), on f58r slightly more (0.349 against 0.303, 0.155 against 0.145), and the coverage 0.145 to 0.199 with one turn per paragraph is deep below the limit 0.90. Against the reading `ch` = `ee` all coverages fell by 0.01 to 0.09 (most for after + after), the order of the rule and the mirror stayed on both pages.

**Limits.** Without a null by a shuffled wheel; the mirror by the same code stands in place of a null of the shape. `ch` and `sh` are signs of the wheel on both sides, in items and in words, never `ee` or a bench (the alphabet WheelSigns in the script, RemoteFox 1 Nov and 7 Nov), benches with a gallows stay in the canon (`tee` / `ete` / `eet`). The first printout shows only the chain with the fewest pieces in the common box, not all placements of a word; `ary` (f58r) stands there as a whole item + after, `ytarody` (f66r) as after + after, `shedy` (f66r 3/0) by three pieces because of the common position with `dair`, although it has a two-piece placement of the shape of the rule (`she` from `sher` + `dy` from `oteeody`). Three lines, words written in the script from his reading (f58r 0/4, f66r 0/4, f66r 3/0): f66r 3/0 whole, f66r 0/4 without the last word `kodary`, f58r 0/4 only the middle of the line (without `qor dchairam` at the start and `cham` at the end). The chain is trimmed after 400 candidates.

**Files.** `thread_path_run.txt` (both printouts). Script `scripts/analysis/kolo/thread_path.py`.
