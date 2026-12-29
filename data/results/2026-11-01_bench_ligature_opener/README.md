# 2026-11-01 bench_ligature_opener

```toml
name = "bench_ligature_opener"
date = 2026-11-01
family = ""
what = "Bench gallows (ckh, cth, cph, cfh): is it governed by a ligature (X next to ch / ee inside a wheel item), or by an opener (c of place 16 of the row + X)? Four pages of the envelope catalogue and the book, ring 2 as output and as input only."
question = "Does the bench continue into the letters that stand on the wheel around the ligature X ee / X ch (okees okeey okeeod lkeeol oteeody tchor pchchy soefchees ofchey) more than chance (ligature), or does X continue into the letter after the bench as a run of an item (opener)?"
measure = "J2 = share of benches where the ligature with the letter before or after the bench is one run of a wheel item; J1x = share of benches where X with the letter after the bench is a run of an item and the ligature does not explain it; E2, E1x = the same minus the exact expectation with gallows dealt among benches. Wheel alphabet (sh, ch signs of the wheel), runs of 2–4 letters with a gallows."
null = "X: gallows dealt among benches (context held), value J, 1,000 draws. Wheel: the units of every ring dealt over the places of its items, ligatures fixed (item lengths and stock held), value E, 1,000 draws. Seen = p ≤ 0.01 against both (p from the rank). The null of the assignment (order of items in a ring) does not move J: 50 draws, 0 changes."
control = "Planted scribes on the real wheel, one word per bench (length, place of the bench, gallows from the manuscript), ~4 % local errors: ligature, opener, canon (+ bare ligature, lone X); four pages 20 texts, book 6. Ligature: four pages passed (the planted ligature seen in 38 and 39 of 40 lines, opener and canon at most 1 of 40), book failed (planted ligature against the wheel p ≈ 0.03, 0 of 6). Opener: failed everywhere (planted opener against the wheel 0 of 20 / 0 of 6)."
script = "scripts/analysis/kolo/bench_ligature_opener.py"
scripts = ["scripts/analysis/kolo/bench_ligature_opener.py", "scripts/box/wheel/envelope.py"]
commit = "e8e4d196"
verdict = "no"
result = "Ligature on four pages no (53 benches; J2 0.377 against null 0.382, p 0.64 against gallows and 0.46 against the wheel; check passed, power 0.91 to 0.97, the test would see 0.38 to 0.47 of a planted effect). In the book (2,017 benches) a small excess against gallows (E2 +0.023, z 3.8, p 0.001, a tenth of the planted), against the wheel no (p 0.28), but the check against the wheel failed. The opener cannot be recognised against a dealt wheel even when planted (check failed): undecided; in the book X after the bench goes against it (E1x −0.022, p 0.999 against gallows)."
facts = ["I250"]
files = ["bench_ligature_opener_run.txt", "bench_ligature_opener_summary.json"]
data_in_git = true
filled = "by hand (agent bench, 1 Nov 2026)"
```

**Question.** RemoteFox 1 Nov: "we have to somehow explain why on the wheel there are no signs in a bench except sh and ch"; "on the wheel a weird c/e … it really looks like the beginning of a bench"; about the two explanations "they are good explanations and it would be good to test both"; about ring 2: "I think wheel 2 is the input, but of course I am not sure about it". (1) opener: the `c` of a bench = the sign of place 16 of the row (band q1 at 34°: an open `c` with a stroke; without ring 2 place 8 of ring 4 at 8°, the same shape), X from anywhere, the closing half of the bench is not a piece of the wheel. (2) ligature: X stands on the wheel right next to `ch` / `ee` in one item and the bench is that run written over itself. On the wheel the ligature is always X first (`kee`, `tee`, `tch`, `pch`, `fch`), no gallows stands after `ch` / `ee`.

**Text source.** Run 1: four pages of the envelope catalogue (f49v, f58r, f85r1 his reading, f66r text lines from paper), 1,135 words, 53 benches (`ckh` 15, `cth` 23, `cph` 12, `cfh` 3), no bare `c`. Too little for the opener, hence run 2: the book, paragraph text through `box.sources` (his reading where he read the page, elsewhere ZL), 35,048 words, 2,017 benches (864 / 889 / 198 / 66); bare `c` (147, of which 79 before a gallows) the test does not take.

**Measure and nulls.** See the header and the docstring of the script. Bench = a unit of a word with a gallows, context = the letter of the unit before and after the bench. Against the wheel the excess E is measured (what rests on which gallows the bench has), because the level of J moves with every dealt wheel. The dealt wheel holds the ligatures in place, so it measures only what stands around them.

**Prediction (written in the registration before measuring the manuscript).** Ligature: planted seen against both nulls, opener and canon not; on the manuscript the ligature holds when J2 passes against both. Opener: the probe showed that a planted opener cannot be recognised against a dealt wheel even at ten times the four pages, so its check is expected to fail and (1) is then undecided, not excluded. Ring 2: the values of the manuscript must not change between the settings (runs of 2–4 letters do not stand on the row). The agent's expectation: J2 against gallows in the book yes, against the wheel open.

**Result.**

| text | explanation | check | manuscript against gallows | manuscript against the wheel | verdict |
|---|---|---|---|---|---|
| four pages | ligature (J2) | passed | J2 0.377, null 0.382, p 0.64 | E2 −0.005, p 0.46 | no (power 0.91 / 0.97) |
| four pages | opener (J1x) | failed (planted 0 / 20 against the wheel, 5 / 20 against gallows) | J1x 0.434, null 0.432, p 0.57 | E1x +0.003, p 0.24 | undecided |
| book | ligature (J2) | failed (planted against the wheel p ≈ 0.03, 0 / 6) | J2 0.483, null 0.460, z 3.8, p 0.001 | E2 +0.023, p 0.28 | weak (a small excess, the wheel does not explain it) |
| book | opener (J1x) | failed (planted 0 / 6 against the wheel) | J1x 0.477, null 0.499, z −3.5, p 0.999 | E1x −0.022, p 0.71 | undecided, the manuscript goes against it |

Ring 2 as input only: the values of the manuscript and the gallows null unchanged (the numbers above hold for both settings), the verdicts the same. Only the checks differ: without the row `p` stands only in `pchchy` and `opaiin`, so the planted opener at `cph` writes `pch…` and in the book the ligature measure sees it in 3 of 6 texts.

**Limits.** Against a dealt wheel the test has a ceiling set by the wheel, not by the text: there are 9 ligatures and 18 places around them, so even a perfect planted scribe does not exceed p ≈ 0.03 in the book (more benches do not help, the mix of gallows of the book has few `p`). An opener with a continuation from X cannot be told from chance on the wheel at all (gallows on the wheel continue into the most frequent letters) and an opener without a continuation (lone X) or a bare ligature (just the cut `kee` / `tee` / `pch` / `fch`) can never be recognised by letters: "no" for the ligature says that the benches of four pages do not continue into the neighbours of the ligature, not that the scribe did not use the ligature as a bare cut. The plant writes only words with a bench (one per bench), lengths and places of the benches from the manuscript. The opener in the plant takes the rest of the item from X, that is an addition of the agent, RemoteFox said only "X from anywhere".

**Files.** `bench_ligature_opener_run.txt` (headers of the registrations, tables of the checks, benches of four pages with J, the cheapest decomposition of every word with a bench as an opener and as a ligature), `bench_ligature_opener_summary.json`.
