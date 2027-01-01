# wheel_residue: where a machine with found inscriptions fails and what the gallows in a bench does on a wheel that never saw one

```toml
date = "2026-12-30"
name = "lab_wheel_residue"
family = "astrolab_lab"
what = "Where the readable wheel of three free rings (run single_reading) breaks, and which operation of the hand makes the words with a gallows beside a bench (cXh) writable: an operation says how the sign cXh is taken (X ch, ch X, only X, only ch, nothing, e X e) and what the hand does there (other order of rings, a cut and on inwards, the same ring again, restart from the outer ring). Cells gallows-in-bench-flags-another-ring-order (proposed to be excluded) and gallows-by-bench-is-a-plain-word-with-one-sign-more (added, open)."
question = "Do the words the wheel does not write pile up on what it does not carry (gallows in the bench, the single stroke, the edges of the line, twins in the line) or are they spread as length and rarity predict? And if the bench with a gallows is a flag, which operation of the hand makes those words writable?"
measure = "residue: unwritten words in a group against the share expected from words of the same length and rarity (hypergeometric z); bench: the share of word types with the sign that an operation writes."
null = "The same operation on words that spell the gallows beside the bench (X ch), cut at the same place, and on ordinary words of the same length cut at the same place. Decided before the run: an operation is a candidate when it writes the signed types at least 10 points above the spelled ones in ZL and in IT, and above the reading through."
control = "Three planted texts, wheel fitted blind: the planted operation comes first with 100 % (pulling together X ch; only the gallows and rings from the inside out, the second 35.5 %; reset, the second 33.4 %). Reversibility: what the reader finds the writer writes again (assert over all 69 operations and all words with the sign)."
script = "data/results/2026-12-30_lab_wheel_residue/machine.py"
verdict = "no"
result = "The unwritten rest of the wheel piles up on the gallows in a bench (372 of 924 against 262.9 expected, z +11.3 in ZL and IT) and on the last word of a line (828 of 2,382 against 734.9, z +6.3 / +6.5); no other order of rings writes the words with a bench better than reading them whole, so the other order is proposed to be excluded; a word with a gallows by a bench is an ordinary word with one sign more, and it does not matter which."
facts = []
scripts = ["data/results/2026-12-30_lab_wheel_residue/machine.py"]
files = ["data/results/2026-12-30_lab_wheel_residue/run.txt", "data/results/2026-12-30_lab_wheel_residue/wheel_blind.json", "data/results/2026-12-30_lab_wheel_residue/wheel_full.json", "data/results/2026-12-30_lab_wheel_residue/wheel_spelled.json"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-30_wheel_residue), author fable_astrolab, 30 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It loads code of `2026-12-30_lab_single_reading` (which reaches `harness.py` and `table.py` of `data/results/2026-12-24_astrolab_lab/` through the loaded runs). Running it needs CP-SAT (`ortools`, not in the project venv) and `PYTHONPATH=scripts` for `box`.

**Cells:** `gallows-in-bench-flags-another-ring-order` - proposed to be excluded (`f66r.73`, `f85r1.2`); `gallows-by-bench-is-a-plain-word-with-one-sign-more` - added, open (`f66r.73`, `f85r1.2`)

**Question.** The wheel of three free rings with a single reading (`single_reading`) does not write an eighth of the clean prose and a fifth of the rest of B. Does the rest pile up on what the wheel does not carry, or is it spread by length and rarity of the word? And if the bench with a gallows is a flag: which operation of the hand makes those words writable? The writer composes a word from places under the thread, the reader finds them again. An operation says how the sign `cXh` is taken (`X ch`, `ch X`, only `X`, only `ch`, nothing, `e X e`) and what the hand does at it (another order of rings; a cut and on inwards, the same ring again, again from the outer ring).

**Detail.** `f66r.73` `chckhedy`: the wheel fitted without all words with a gallows by a bench does not write it with both signs, without the gallows it does (`ch | che+dy`) and without the bench too (`ch | ke+dy`). Likewise `f85r1.2` `qocthdy` (`qo | ch+dy`, `qo | t+dy`). On the clean pages it reads without the gallows all 32 words, without the bench 27, with both 7.

**Where the full fit fails** (rest of B, 22,504 words ZL, unwritten 21.0 %; expected = share for words of the same length and frequency; z in ZL / IT): gallows in a bench 372 of 924 against 262.9 (+11.3 / +11.3); last word of a line 828 of 2,382 against 734.9 (+6.3 / +6.5); single stroke 308 of 1,736 against 304.5 (+0.3 / +1.1); first line of a paragraph 1,380 of 4,727 against 1,471.4 (-4.8 / -4.3); a word one sign from another word of the line 481 of 7,156 against 573.3 (-5.8 / -6.4).

**Operations on the blind wheel** (rest of B, only `k` and `t`, share of word types, ZL / IT):

| the sign is taken as, the hand does | `cXh` | spelled `X ch` | ordinary words of the same length and cut | occurrences of `cXh` |
|---|---|---|---|---|
| only `ch`, again from the outer ring | 74.6 / 74.4 % | 73.1 / 75.1 % | 42.3 % | 91.5 % |
| only the gallows, again from the outer | 74.1 / 74.4 % | 70.8 / 72.1 % | 42.3 % | 91.3 % |
| `X ch`, word whole | 13.4 / 13.2 % | 11.3 / 11.1 % | 28.7 % | 48.0 % |
| nothing, word whole | 54.5 / 53.7 % | 44.5 / 46.1 % | 41.6 % | 79.4 % |
| nothing, best other order of rings (2-1-3) | 50.9 / 50.7 % | 41.9 / 43.1 % | 31.0 % | 78.4 % |
| nothing, rings from the inside out (3-2-1) | 24.6 / 23.3 % | 21.6 / 21.2 % | 14.1 % | 64.3 % |

**Control.** Three planted texts, wheel fitted blind: the planted operation comes first with 100 % (pulling together `X ch`; only the gallows and rings from the inside out, the second 35.5 %; reset, the second 33.4 %). Reversibility: what the reader finds the writer writes again (assert over all 69 operations and all words with the sign).

**Reading.**
- The rest piles up on the gallows in a bench and on the last word of a line. The single stroke does not pile up; twins in a line and the first lines of paragraphs are more writable than their length and frequency predict.
- Another order of rings does not write the words with a bench: none beats reading them whole, whereas a planted order the machine finds (proposed exclusion).
- `cXh` and the spelled `X ch` build the same: no operation separates them by ten points in ZL and IT (rule written before the run). The difference for "only the gallows" over all four gallows (+15.7) is made by the share of `p`/`f` in the spelled form. On a wheel that saw the spelled form, `cXh` decomposed as `X ch` is written like ordinary words of the same length (27.3 against 29.2 %).
- A word with a gallows by a bench is an ordinary word with one sign more, and it does not matter which: `ockhey` is `okey` with a bench and `ochey` with a gallows. Three rings have one place for the middle, this word wants two.

**Limits.** The word "wheel" here means a machine with inscriptions chosen by the solver, not the drawn f57v wheel; the run says nothing about f57v. "From the outside inwards" for free rings is only the order of compartments in a word, not a direction of the hand on the wheel. The reading "again from the outer ring" is lax: even on a planted text with an ordinary pulling together it writes 87.9 % of the words, so a reset is not shown by it. A wheel from two pages writes only a third of the unseen ordinary types. The z values are by occurrences, the types repeat. **Next.** Where the extra sign comes from: on f57v single signs stand including `k`, `t`, `p`/`f` on ring 2, second from the outside, and there is no bench there. A machine with the row as the fourth ring at the drawn place against the row at the other three places.
