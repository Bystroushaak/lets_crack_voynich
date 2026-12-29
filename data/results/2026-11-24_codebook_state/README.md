# 2026-11-24 codebook_state

```toml
name = "codebook_state"
date = 2026-11-24
what = "Word codebook with the state of one unit across the space (hypothesis b from I387): word = head + body, the body is a codeword of the plaintext (core × ending from his four pages), the head of the next word is written by a state from the end of the previous word according to a table learned from hands 1 to 3; a generator, not a reader"
question = "Is there a member that gives all the features of the book at once (seam, linkage of whole words, bits per word, length, recovery of spaces by the pair rule, the bench rule I330 / I384), which the codebook without a state did not give? If so, which, and how many bits per word does it leave for the content?"
measure = "the same code as I387 (meze_codebook_unit.py, repeated in the script): seam word_order.seam_bits (I145), margin link_bound (I208), linkage of whole words on lines without the edge words, H of type stream_bits (I119), length, types, spaces by the pair rule (I372, F1 and whole words); in addition the share of benches among `k`/`t` after the end `n r s`, after `y o` and in the first word of a line, and H(first unit | last unit of the word before). A member fits when every measure is within the range of the hands widened by 5 % of its centre and benches after `n r s` > after `y o` > in the first word"
null = "words of a line shuffled within the line (20 draws), the same code"
control = "hand 2 with words shuffled within the line: seam −0.003 (vanishes); generator without linkage with the head fixed per type: seam 0.016, linkage 0.140, 9.979 bits, 3,211 types = the numbers of I387 (0.015, 0.139, 9.98, 3,211); without linkage with the head drawn per occurrence: seam −0.001"
script = "workbench/b0/2026-11-24_meze/meze_codebook_state.py (run, content, show), meze_neighbour_edit.py (word as an edit of the previous one)"
commit = "see git log"
verdict = "no in this family: none of the 54 members of the grid or of the 18 members of the content axis gives all features at once; nearest is the state from the last unit, head = first unit + bench by state, tie learned from the manuscript, reset on the line and content = Latin syllable (5 of 7: seam, linkage, length, spaces F1, bench), outside are bits per word and words found from spaces; with content = Latin word neither bits nor linkage ever fit"
result = "hands seam 0.144 / 0.261 / 0.253, linkage 0.056 / 0.127 / 0.077, H of type 9.81 / 9.22 / 10.14, length 3.53 / 3.88 / 3.94, H(head | state) 3.25 / 2.99 / 3.08; learned linkage: seam 0.15 to 0.22, with word content 12.1 bits and linkage ~0.00, with syllable content 10.7 to 10.9 bits and linkage 0.05 to 0.07; deterministic linkage seam 0.64 to 1.59 (6× the book); nearest member seam 0.181, linkage 0.060, 10.91 bits, length 3.71, words from spaces 0.769, benches 0.243 / 0.105 / 0.040; content per word estimated H of type − H(head | state) = 6.6 / 6.2 / 7.1 bits"
facts = ["I389", "I390"]
files = ["members_run.txt", "content_run.txt", "show_run.txt", "neighbour_edit_run.txt"]
data_in_git = true
filled = "subagent of the wheel agent (worktree meze_1124), 24 Nov 2026"
```

**Question.** I387: the codebook without a state gives the bits per word, the length and the spaces of the book, but only a tenth to a fifth of its seam. The hypothesis of the subagent from I387 (not his words), which the original wheel agent also sees from I388 ("a state is fine by me"): the end of a word sets a state from which the beginning of the next one is written, and the content of the word is independent of it.

**Generator.** The plaintext is the held-out Latin of the battery (`latin_bacon_secretum_secretorum`), 10,000 units on the lines of hand 2.

- The body is a codeword of a type: core and ending from the distribution of words of his four pages (independent parts), the most frequent types the most probable body.
- The head of the next word is written from the state according to P(head | state) learned on hands 1 to 3 (30,000 words). A state that occurs in the manuscript less than 5× backs off to the class of the ending.

**Axes** (all traversed, 3 × 3 × 3 × 2 = 54 members, `members_run.txt`):

- **state:** last unit / last two / class of the ending (`y n r l s m o`, other);
- **what the state determines:** the first unit / the first unit and the bench of every `k`/`t` of the body (`ckh`/`cth` with P(bench | state), I330 / I384) / the whole prefix before the gallows in the first three units (choice `o`/`y`/`qo`/nothing, otherwise the first unit);
- **linkage:** deterministic (the most frequent head of the state) / learned (head drawn from P(head | state) of the manuscript, so a table with its noise) / half (half of the heads from P(head) regardless of the state);
- **reset:** the first word of a line from the state "start of line" / from the word at the end of the previous line.
- **The content axis** is mine, outside the assignment (`content_run.txt`): Latin word / its stem without the ending / Latin syllable. It was run only with learned linkage and reset (2 × 9 = 18 members), because only there does the seam fit.

**Result** (selected rows; all in the listings):

| text | seam | linkage | H of type | length | words from spaces | benches `nrs` / `yo` / first | fits |
|---|---|---|---|---|---|---|---|
| hand 1 | 0.144 | 0.056 | 9.81 | 3.53 | 0.655 | 0.298 / 0.168 / 0.059 | |
| hand 2 | 0.261 | 0.127 | 9.22 | 3.88 | 0.678 | 0.193 / 0.064 / 0.035 | |
| hand 3 | 0.253 | 0.077 | 10.14 | 3.94 | 0.690 | 0.099 / 0.037 / 0.032 | |
| hand 2 shuffled within the line | −0.003 | −0.005 | 9.19 | 3.88 | 0.751 | 0.108 / 0.089 / 0.113 | |
| without linkage, head fixed per type (= I387) | 0.016 | 0.140 | 9.98 | 4.17 | 0.628 | 0.091 / 0.094 / 0.093 | |
| `last,first,det,reset` | 1.586 | 0.158 | 11.26 | 4.18 | 0.889 | | 0/7 |
| `last,first,learnt,reset` | 0.219 | 0.013 | 12.13 | 4.17 | 0.626 | 0.145 / 0.094 / 0.068 | 4/7 |
| `last,bench,learnt,reset` | 0.219 | 0.004 | 12.19 | 4.20 | 0.612 | 0.243 / 0.104 / 0.037 | 3/7 |
| `last,bench,learnt,reset,stem` | 0.206 | 0.006 | 11.76 | 3.98 | 0.683 | 0.244 / 0.112 / 0.026 | 5/7 |
| **`last,bench,learnt,reset,syllable`** | 0.181 | 0.060 | 10.91 | 3.71 | 0.769 | 0.243 / 0.105 / 0.040 | 5/7 |
| `class,first,learnt,reset,syllable` | 0.185 | 0.064 | 10.80 | 3.72 | 0.747 | 0.136 / 0.091 / 0.053 | 5/7 |

- **Deterministic linkage gives a seam 6× stronger than the book** (0.64 to 1.59) and the head then carries no bit (H(head | state) 0 to 1.8). **Half linkage loses the seam** (0.04 to 0.06). **The seam of the book is given only by linkage learned from the manuscript** (0.13 to 0.23 in all axes). So the book writes the head from the state only by half: the state explains about 0.25 of the ~3.3 bits of the first unit (H(head | state) on the hands 2.99 to 3.25).
- **With content = Latin word, neither the bits nor the linkage ever fit.** 12.1 bits = 10 bits of the word + ~3.2 bits of the head, hands 9.2 to 10.1. Linkage ~0.00 against 0.06 to 0.13: the drawn heads crumble the words into 6,000 types.
- **With content = syllable** the linkage returns to the range of the book (0.05 to 0.07; without a state the syllable codebook had 0.96) and the length fits (3.67 to 3.75). The bits stay 0.6 to 0.8 above the highest hand and the words are recovered from the spaces better than in the book (0.72 to 0.78 against 0.66 to 0.69).
- **Estimate of content.** If the head is only state and noise, a word of the manuscript carries for content H of type − H(head | state) = 6.6 / 6.2 / 7.1 bits (hands 1 / 2 / 3). That is less than a Latin word (10.0) and somewhat less than a Latin syllable (7.5 in I387). If the content carries the head, it is as much as 9.2 to 10.1 bits, but then the head is not written by a state; the state explains only ~0.25 bit of it.

**Sample** (`show_run.txt`, nearest member, first 20 lines; line 7 of the generator next to `f66r.54` of his reading):

```
generátor 7   chokeey doeeedy ktar yypchey qtary ol leedy py oetshdy chokl ookeeody qar
generátor 15  qokey qair qal chty choar shary sheey lam chl ykal
f66r.54       qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary
f66r.55       ykeeody choekeey okeody chekeody qokeey dyky chctho rotaiin
f66r.56       dsheol okaiin sheodaiin
```

**Where the generator visibly differs** (what the manuscript writes and the generator does not):

- **Babble.** `f66r.54` writes `qokeeody qokeody qokeody … qokeeody`, neighbours almost the same. The generator does not link neighbours: the content is a Latin syllable and the state one unit.
- **`q` outside `qo`.** The generator writes `qd`, `qtary`, `qkald`, `qal`, `qy`, `ql`. In the manuscript `q` stands almost only before `o`: head and body are composed without linkage inside the word.
- **`aiin` in the middle of a word.** The generator writes `aiinoky`, `aiinoldy`, `aiinotedy`, which the manuscript does not have.
- **One-unit words.** The generator never writes `y`, `s`, `r`, `o`, `l` or the bare `aiin`, `ar`, `al`, which hand 2 writes often: the head always sticks to the body. Among the frequent words of hand 2 the generator lacks `qokain qokeedy aiin qokaiin ar y s okaiin okeedy`.
- **The generator additionally writes** `ooy oar oal oy oey qky doy`.
- **Shares of first units** fit: `o` 0.223 / 0.200, `q` 0.202 / 0.176, `ch` 0.130 / 0.149.

**Limits.**

- One Latin text and one grammar of bodies (from his four pages).
- The head tables are learned on the same hands with which it is compared (so the "learned" linkage gets the seam of the manuscript almost for free; what is tried is what the other features do with it).
- The range "fits" is widened by 5 % of the centre.
- The content axis only with learned linkage and reset.
- Breakup of words with `l` (I374) not measured.

**New hypothesis from the anomaly.** The book has the seam only half from the state, the babble of neighbouring words and words whose first unit carries ~3 bits that the end of the previous word does not explain. The generator has no babble and composes head and body without linkage inside the word (`qd`, `aiinoky`).

Hypothesis: the state across the space is not just the end of the previous word, but the whole previous word as a starting point. The next word is written as a small change of the previous one (babble, I290 `qokeeody` → `qokeody`), by the change it carries content of ~6 bits and its first unit follows from that change. Test: a generator "word = previous word + an edit coded by the content" against the same seven features and the share of close neighbouring pairs (17 to 21 %, `neighbour_wheel_steps`).

**Word as an edit of the previous one** (hypothesis from the break above, cheap killer first; `neighbour_edit_run.txt`). Distance = edit on canon units (insert, delete, substitute one); "close" = distance ≤ 1. Nulls: words shuffled within the line, words dealt within the page, lines of a page in a different order (20 draws).

| text | neighbours | same line, non-neighbours | next line | 5 lines away | random pair | neighbours: shuffled within the line (z) | dealt within the page | bits above line / above page |
|---|---|---|---|---|---|---|---|---|
| his 4 pages | 5.65 % | 4.30 % | 2.78 % | 3.44 % | 2.61 % | 4.39 % (+2.9) | 3.04 % | 0.030 / 0.007 |
| ZL hand 1 | 7.86 % | 6.28 % | 6.09 % | 5.72 % | 4.35 % | 6.57 % (+6.6) | 5.58 % | 0.083 / 0.080 |
| ZL hand 2 | 6.79 % | 6.51 % | 7.04 % | 5.70 % | 4.31 % | 6.36 % (+1.8) | 5.43 % | 0.140 / 0.157 |
| ZL hand 3 | 6.21 % | 4.91 % | 5.20 % | 4.49 % | 3.29 % | 5.13 % (+5.5) | 3.97 % | 0.084 / 0.088 |
| ZL whole | 6.87 % | 5.70 % | 6.02 % | 5.21 % | 3.30 % | 5.95 % (+10.6) | 4.80 % | 0.135 / 0.150 |

- **The closeness of the neighbour is almost entirely the vocabulary of the line and the page.** ZL: random pair 3.30 % → page 4.80 % → line 5.95 % → neighbour 6.87 %. The neighbour adds above the line +0.9 point (hand 2 +0.4, z +1.8). The bits that the previous word gives about the word above what the line gives: 0.03 to 0.14 bit (linkage of whole types without the edge words), that is at most 1.5 % of the 9 to 10 bits of the word.
- **The next line is closer than other lines of the same page.** ZL 6.02 % against lines in a different order 5.18 % (z +6.9; hand 2 +6.5, hand 3 +7.6; his pages −0.4) and almost as close as the words of the same line (5.70 %).
- **The set of edits is large and the same as between random words of a line.** The 1,793 close neighbouring pairs of ZL have 303 kinds of edit, the twelve most frequent cover 0.28. The shares are almost the same as in shuffled lines (`-d` 0.031 / 0.035, `-e` 0.030 / 0.030, `+e` 0.029 / 0.031, `k>t` 0.020 / 0.016). Only `s>aiin` stands out (0.031 against 0.005).
- **`f66r.54` to `.56`:**
  - Only `qokeeody` → `qokeody` (the `e` at the 4th place omitted) and `qokeody` → `qokeody` (the same) are joined by a single edit.
  - `okeody` → `chekeody` are two edits (`+ch`, `o>e`).
  - `qokeody` → `qokar` are 4 edits, the other neighbours 3 to 6.
  - The babble `qokeeody qokeody qokeody … qokeeody` is a repetition within the line, not a chain of small edits (`qokeeody` returns after three other words).

**Cut after `l`** (I374: a word with `l` inside is two words without a space; every word cut after the inner `l` or `al`, ZL +4,073 words). The excess of the neighbour over the line vanishes: ZL 8.39 % against 8.44 % shuffled within the line (z −0.5), hand 1 +0.8 point (z +4.9), hand 2 −1.0 point (z −5.4), hand 3 +0.1 (z +0.5), his pages +0.05 (z +0.1). The next line stays closer than the other lines of the page (ZL z +7.0, hand 2 +6.0, hand 3 +4.0). The bits above the line grow to 0.10 to 0.26, because the halves of a cut word stand side by side in stable pairs (`l chedy`, I374). That is the linkage of a pair, not an edit of the neighbour.

**How this differs from I213** (`scripts/analysis/lavice/neighbour_wheel_steps.py`, `2026-10-26_neighbour_wheel_steps`). I213 measured close neighbours (distance 1 to 2) against words shuffled within a page (hands 0.207 / 0.193 / 0.184 against 0.174 / 0.173 / 0.145) and their changes against the geometry of the wheel. Here new are the null of the line vocabulary (words shuffled within the line), the bits above the line, the next line against the other lines of the page, the distribution of edits against shuffled lines and the text cut after `l`. I did not build the generator (step 2), so the checks (a) to (c) of the new generator (`q` only before `o`, one-unit words, breakup after `l`) have nothing to stand on yet.

**Verdict on the edit.** Ne, as the main mechanism. A description with nulls, without a planted generator: I did not build step 2 (the generator), because step 1 left no room. The neighbour carries above the line only ~0.9 point of closeness (after cutting after `l` nothing) and ≤ 0.14 bit, there are many kinds of edits and they are distributed as between random words of a line. What remains is **an edit relative to something that the line holds** (a setting of the line): the words of a line are close to each other because they stand in the same line. That the next line is closer than the other lines of the page says that this "something" changes slowly by lines (a drift of the setting from line to line, not a jump). Test: find for each line the word or skeleton to which the words of the line are closest (the centre of the line), and measure how that centre changes from line to line and whether it is related to the sign of the f66r column where the line has one.

**Files.** `members_run.txt` (54 members, checks), `content_run.txt` (content axis), `show_run.txt` (sample and differences), `neighbour_edit_run.txt` (word as an edit of the previous one).
