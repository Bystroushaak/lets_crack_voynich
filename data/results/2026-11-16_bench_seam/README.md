# 2026-11-16 bench seam

```toml
name = "bench_seam"
date = 2026-11-16
what = "Words that in the bare reading begin with a gallows (`k`, `t`, `p`, `f`) are written either bare (`ty`, `tol`) or with the gallows in a bench (`cthy`, `cthol`). It is measured whether the choice is determined by the seam: the last sign of the previous word in the line."
question = "Does a bench at the start of a word depend on how the previous word ended?"
measure = "The share of words with a bench at the start by the last sign of the previous word (`^` = the first word of a line). Within layers (the same bare word, the same page, both): the number of words with a bench after the given sign against what the layer gives when a bench ignores the seam (Mantel-Haenszel, z)."
null = "The share of the layer itself. Negative checks: the same by the first sign of the FOLLOWING word; the same after shuffling the words inside each page (200 times; the seam disappears, the page stays)."
control = "The negative checks above are silent. Repetition: language A, language B and four pages in RemoteFox's reading separately. Tests `tests/analysis/test_bench_seam.py`. There is no planted text: what is measured is not a procedure but a property of the ciphertext."
script = "scripts/analysis/kolo/bench_seam.py shares | within | sieve"
commit = "see git log"
verdict = "holds: the bench at the start of a word is governed by the ending of the previous word. After `-n`, `-r`, `-s` it is almost always there, after `-y` and `-o` rarely, the first word of a line does not have it. It holds inside the same word and inside the same page, in language A and B."
result = "Language A (1,623 words beginning with a gallows, 655 with a bench): after `-n` 0.85, after `-s` 0.87, after `-r` 0.80, after `-l` 0.56, after `-y` 0.32, after `-o` 0.22, first in a line 0.02 (5 of 294). Within the same bare word: first in a line 3 against 33.8 (z −9.5), after `-n` 132 against 97.5 (z 7.9), after `-r` z 5.9, after `-y` z −6.0. Language B (1,914, 130 with a bench): after `-n` 0.45, after `-y` 0.08, first in a line 0.01; within a page after `-n` z 10.8, first in a line z −6.3."
facts = ["I330"]
files = ["shares_run.txt", "within_run.txt", "sieve_run.txt"]
data_in_git = true
filled = "by hand (the wheel agent, 16 Nov 2026)"
```

## Why

RemoteFox 14 Nov: "you keep ignoring cth and other benches; they tell you something. setting, a different disc than normal, another quadrant, something like that. it needs to be evaluated and taken into account". The text writes the same words in both ways (`cthy` 94 times and `ty` 12 times, `cthol` 52 and `tol` 18, `ckhy` 27 and `ky` 19 in language A). If a bench carried a state, it should be visible what its choice depends on.

## What came out

Language A, words that in the bare reading begin with a gallows (`shares_run.txt`):

| the previous word ends in | with a bench | bare | share with a bench |
|---|---|---|---|
| `-s` | 27 | 4 | 0.87 |
| `-n` | 165 | 29 | 0.85 |
| `-r` | 117 | 29 | 0.80 |
| `-l` | 97 | 76 | 0.56 |
| `-y` | 193 | 404 | 0.32 |
| `-o` | 34 | 119 | 0.22 |
| nothing (first word of a line) | 5 | 289 | 0.02 |

Language B has few benches at the start of a word (130 of 1,914), but the same direction: after `-n` 0.45 (30 of 67), after `-o` 0.17, after `-r` 0.15, after `-y` 0.08, after `-l` 0.03, first in a line 0.01 (7 of 596). Four pages in RemoteFox's reading: 97 words, 13 with a bench; first in a line 0 of 32, after `-y` 6 of 37, after `-l` 4 of 16, after `-r` 2 of 6.

Within layers (`within_run.txt`; z, in brackets the number of words with a bench against the expectation of the layer):

| | language A, the same bare word | language A, the same page | language B, the same bare word | language B, the same page |
|---|---|---|---|---|
| first in a line | −9.5 (3 against 33.8) | −15.1 (5 against 110.1) | −2.5 | −6.3 (7 against 36.8) |
| after `-n` | 7.9 (132 against 97.5) | 11.8 (165 against 93.3) | 6.0 | 10.8 (30 against 6.2) |
| after `-r` | 5.9 | 8.7 | 3.2 | 3.3 |
| after `-s` | 3.8 | 4.1 | 2.2 | 1.5 |
| after `-y` | −6.0 | −3.5 | −1.9 | 1.1 |
| after `-o` | −2.4 | −3.7 | 3.5 | 2.9 |

Within the same word and the same page at once there is little data, the direction holds (language A: first in a line −2.5, after `-n` 3.7, after `-y` −3.0).

Negative checks: by the first sign of the following word z is mostly within 2 (the most 3.8 for the last word of a line within a page); after shuffling the words on a page the mean z is around zero for all signs.

## What it says

A bench at the start of a word is not a property of the word or of the page: the same word on the same page is with a bench after `-n` and bare after `-y`. The scribe (the procedure) writes it by what it ended with before, and the first word of a line, which has nothing before it, does not get it. It is a rule with a state across the seam, and a strong one: 85 % against 2 %.

> ?? A hypothesis of the wheel agent, RemoteFox did not approve it: this is a hard condition for every procedure with a state. After a word in `n`, `r`, `s` the procedure must emit a gallows in a bench, after `y`, `o` and at the start of a line a bare one; it can be set as a sieve before the language battery.

## What else it depends on

A probe outside the repo (the wheel agent, 16 Nov), language A, with a bench / all:

| | `t` | `k` | `p` |
|---|---|---|---|
| after `-n` | 111 / 120 | 33 / 48 | 19 / 22 |
| after `-r` | 72 / 80 | 28 / 43 | |
| after `-l` | 59 / 82 | 16 / 63 | 14 / 18 |
| after `-y` | 121 / 252 | 40 / 281 | 26 / 49 |
| after `-o` | 20 / 54 | 10 / 86 | |

- **The kind of gallows:** `t` goes into a bench at the same end of the previous word much more often than `k`.
- **The length of the previous word:** after a word of one sign there is almost no bench (5 of 76; after the word `y` 0 of 37, after `o` 1 of 30), as at the start of a line. After two signs 29 of 71, after three 69 of 203, after four 159 of 323, after five 194 of 314, after six and more 194 of 342.
- **The previous word:** after `daiin` 68 of 73, after `chor` 20 of 25, after `chol` 24 of 39, after `chy` 7 of 40, after `chey` 8 of 37, after `sho` 8 of 33.
- **The last two signs:** `-in` 163 of 191, `-or` 79 of 102, `-ar` 30 of 36, `-os` 14 of 16, `-ol` 82 of 152, `-dy` 31 of 64, `-ey` 71 of 230, `-hy` 42 of 155.

> ?? A hypothesis of the wheel agent, RemoteFox did not approve it: in the row of ring 2 (`o l d r v x k m f/p 169v t s 170 171 y e 172`) after `r` stands right away the beak `v` and after `s` right away the sign 170, i.e. signs that the text does not write; after `y` stands `e` and after `o` stands `l`. Against: `n` is not in the row and a bench after it is the most frequent; after `-e` (followed by 172) only 3 of 9. In the family `bench_sieve` it is one named member (aiming at the last written sign and one place further); in the local sample it did not pass.

## Sieve

The rule is like the sieve in `box.language.bench_seam` (`profile_of`, `passes`): the text passes when it has enough starts of both kinds (at least 20 with a bench, 20 bare and 20 in each of three groups), a bench after `n`, `r`, `s` is at least twice as frequent as after `y`, `o`, and at the start of a line it is under 0.4 of its share after `y`, `o`.

A check of the sieve (`sieve_run.txt`, 200 times):

| text | after `n`, `r`, `s` | after `y`, `o` | first in a line | passes |
|---|---|---|---|---|
| language A | 0.83 (309 of 371) | 0.30 (227 of 750) | 0.02 (5 of 294) | yes |
| language B | 0.29 (44 of 154) | 0.09 (66 of 724) | 0.01 (7 of 596) | yes |
| A and B with benches drawn by the rule | 0.84 | 0.30 | 0.02 | 200 of 200 |
| A, the words of a page shuffled | 0.42 | 0.38 | 0.41 | 0 of 200 |
| B, the words of a page shuffled | 0.07 | 0.07 | 0.07 | 0 of 200 |
| drawn by the rule, then shuffled | 0.31 to 0.41 | 0.30 to 0.39 | 0.30 to 0.40 | 0 of 200 |

Four pages are small for the sieve (after `n`, `r`, `s` only 9 starts) and do not pass even with benches by the rule; the sieve needs a text at least the size of a section of the book.

**Limits:**

- Only a bench at the start of a word. A bench in the middle of a word (`chckhy`, `shckhy`, mainly language B) does not depend on the surroundings of the word within pairs (a probe outside the repo, the wheel agent 16 Nov) and this does not explain them.
- Language A is the ZL transcription; RemoteFox's reading has only 13 benches at the start of a word, it fits in direction, for strength it is not enough.
- After `-l` it is half and half (0.56) and in language B `-l` and `-o` behave differently than in A; the rule "class of the word ending" is therefore not complete.
- It does not say what on the wheel separates `n`, `r`, `s` from `y`, `o`.

**Files:** `shares_run.txt` (shares by texts), `within_run.txt` (within layers, negative checks).
