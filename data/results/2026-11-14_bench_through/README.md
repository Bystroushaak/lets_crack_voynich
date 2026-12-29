# 2026-11-14 bench_through

```toml
name = "bench_through"
date = 2026-11-14
what = "A bench gallows read through: a word with a bench is one member of the row of ways, written entirely from the wheel (the bench as a bare gallows, as `e` + sign, as `e` + sign + `e`), the wheel is not set anew at it. The solver without a program of 10 Nov (`box.wheel.ways`, wheel `12|3|4`, wiring 1,2,2,0, up to three pieces at one position, at most one disc turns between neighbouring words)."
question = "Does the row of ways break more on words with a bench than elsewhere (a bench as a place where the setting changes)? And does the wheel take the gallows from a bench from elsewhere than a bare gallows (a bench as a switch of source)?"
measure = "Neighbouring pairs of words that can both be written, by kind (one has a bench; otherwise one has a bare gallows; otherwise the others): the share of pairs between which the row breaks. For words with a way that remained: the ring that gives the piece with the gallows (a word weighs one, divided among the ways), and the share where that piece is a single sign of the row."
null = "The words of each page dealt anew along its places (20 dealings), the same code; for the origin of the gallows the measure is words with a bare gallows."
control = "none; planted text no"
script = "scripts/analysis/kolo/line_ways.py through"
commit = "see git log"
verdict = "weak no for both queries in this form of the solver; without planted text, 53 benches"
result = "A bench as a bare sign: 32 words with a bench of 53 can be written; the row breaks for 9 of 46 pairs with a bench (0.196), dealt pages 0.233 (0.132 to 0.342); pairs with a bare gallows 70 of 332 (0.211), dealt 0.219; others 10 of 220 (0.045), dealt 0.094 (0.052 to 0.129). The piece with the gallows as a single sign of the row: bench 0.241 (32 words), bare sign 0.148 (333 words)."
facts = ["I333"]
files = ["through_four_pages_run.txt", "steps_four_pages_run.txt"]
data_in_git = true
filled = "by hand (the wheel agent, 14 Nov 2026)"
```

## Why

RemoteFox 14 Nov 2026 (the wheel agent's chat), on the fact that `okal` is an item of ring 1 and `otal` an item of ring 3: "i meant this, whether the benches dont do that, that you suddenly take okal". And on line 5 of f66r: "i meant that it makes sense only with the turning of the rings, literally you can read the turning of the rings back from it".

Reading the turn back is done by the solver of 10 Nov ([ways and striking](../2026-11-10_line_ways/README.md)). But that took a bench as an instruction: it split the word at it, did not write the gallows from the wheel and set the wheel there freely anew, so it cannot tell whether anything moved at a bench. Here the bench is read through and the row says itself what happened there.

## What came out

Four pages in his reading (f66r, f58r, f49v, f85r1), 53 words with a bench, 526 with a bare gallows, 556 others.

| bench read as | words with a bench that can be written | the row breaks, pairs with a bench | dealt pages | pairs with a bare gallows | dealt |
|---|---|---|---|---|---|
| a bare sign (`ckh` = `k`) | 32 of 53 | 9 of 46 (0.196) | 0.233 (0.132 to 0.342) | 70 of 332 (0.211) | 0.219 |
| `e` + sign | 27 of 53 | 12 of 40 (0.300) | 0.244 (0.069 to 0.395) | 68 of 332 (0.205) | 0.220 |
| `e` + sign + `e` | 19 of 53 | 8 of 26 (0.308) | 0.312 (0.050 to 0.440) | 68 of 332 (0.205) | 0.226 |

- **The row does not break on benches more than elsewhere.** Pairs with a word with a bench break as often as pairs with a word with a bare gallows and as often as after dealing the words.
- **Words with a gallows break at all**, with a bench and without: 0.21 against 0.045 for words without a gallows. After dealing the words it is the same, so it is a property of those words, not of the place in the text.
- **Words without a gallows hold in the text better than after dealing:** 10 of 220 (0.045) against 0.094 (0.052 to 0.129), below all twenty dealings. It corresponds to what is known: neighbours are similar more often than a random pair.
- **The gallows from a bench does not come from the row more than a bare one.** As a single sign of the row it comes out in 0.241 of the ways of words with a bench (32 words) against 0.148 for a bare sign (333 words); the difference is about three words.
- Reading the bench as a bare sign writes the most words with a bench (32 of 53); `e` + sign 27, `e` + sign + `e` 19. Words with a bare gallows can be written in 333 of 526 (0.63), i.e. as many as words with a bench read as a bare sign (0.60).

What is visible on words (the printout in `through_four_pages_run.txt`, `==` the row holds, `//` it breaks, `~word` no way): where a word with a bench is pinned to one way, it mostly begins with `ch` or `sh` as a piece before the mark on `e` (`chety`, `chedaiin`, `shes`, `sher`), and the gallows after it always goes from elsewhere (a sign of the row, `teodar`, `kedar`, `okey`, `oty`). The printout of 10 Nov already said this.

## How far the wheel turns between neighbours (`steps`, added the same evening)

RemoteFox 10 Nov 2026: "the wheel or something moved in the meantime, but only a little"; 14 Nov 2026: "in the text there should be visible babble after other words, which a person doesnt recognise as babble … but it should be the same mechanism".

For every neighbouring pair of words that can both be written, the smallest turn of one disc (the others stand) by which the wheel passes from the position that writes the first word to the position that writes the second. The bench as a bare sign. The unit is a sign of the row (360 / 68 degrees). The printout `steps_four_pages_run.txt`.

**Over all pairs the measure distinguishes nothing.** A word with many ways can be written at almost every position, so a small turn is always found:

| pairs | count | without a turn | within 1 sign | within 4 signs | one disc is not enough |
|---|---|---|---|---|---|
| with a bench, text | 46 | 0.348 | 0.391 | 0.609 | 0.130 |
| with a bench, dealt | 41 | 0.344 | 0.446 | 0.588 | 0.178 |
| with a bare gallows, text | 332 | 0.358 | 0.452 | 0.569 | 0.154 |
| with a bare gallows, dealt | 349 | 0.339 | 0.448 | 0.601 | 0.162 |
| others, text | 220 | 0.655 | 0.755 | 0.859 | 0.041 |
| others, dealt | 190 | 0.596 | 0.695 | 0.806 | 0.058 |

A bench does not differ from a bare gallows here either.

**For words with few ways one disc mostly is not enough** (few ways is however not a known position, see the [printout of 15 Nov](../2026-11-15_settings/README.md): 94 of 126 such words hold a free piece of one sign). There are 31 pairs in the text where both words have at most three ways. For 23 of them one cannot get from one position to the other by turning one disc (0.74; dealt pages 0.89, 15 pairs per dealing). Almost without a turn are three: `qokeeody qokeody` and `qokeody qokeody` on f66r.54 (line 5) and `chokeey chekey` on f66r.72. The remaining five want 2.6 to 22 signs of the row. The pair `tchedy kchedy` (f85r1.5), i.e. a swap `k`↔`t` from the [neighbour printout](../2026-11-14_neighbour_look/README.md), does not work with one disc.

What it says: the idea "between neighbouring words one disc moves a little" holds on line 5 and one more pair, elsewhere not. Two readings between which this does not decide: (a) every word sets several discs anew (fits with his "a word carries 2–4 letters" and with the jumps of the setting being plaintext; line 5 would then be a repeated letter), or (b) the solver has it wrong how a word is taken from the wheel. It is 31 pairs and words with few ways are selected (long, with `q`, `ch`), so it is not a count to lean on but a listing of places. The printout of 15 Nov shows that (b) holds at least for the ends of words: `tchedy` and `kchedy` are assembled by the solver from other items, because the wheel does not have the end `-edy`.

## Limits

- The solver is free: between two words one disc may turn by anything, so the row holds easily. "It does not break" says only that a bench does not stand out in this shape, not that nothing changes at it.
- 53 benches, 46 pairs; without planted text. A weak ne, not an exclusion.
- The layout `12|3|4` and the wiring 1,2,2,0 are assumptions of the solver, not RemoteFox's word.
- 21 words with a bench cannot be written even as a bare sign, among them `qocthedy`, `chckhedy`, `chcthedy`, `cphedy`, `qocphody`, `chcpheor`. Why is not computed here (the wheel does not have the end `-edy`).

Run (from `data/`): `PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/line_ways.py through --pages f66r,f58r,f49v,f85r1 --wiring 1,2,2,0 --bench-as bare,e+sign,e+sign+e --draws 20 > results/2026-11-14_bench_through/through_four_pages_run.txt`
