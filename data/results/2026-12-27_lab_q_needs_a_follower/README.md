# Does a word with `q` need a follower? Not so simply: `q` thins out three words before the end of a paragraph, and `o` and `ol` / `al` stand in its place

```toml
datum = "2026-12-27"
jmeno = "lab_q_needs_a_follower"
rodina = "astrolab_lab"
co = "q in front of words towards the end of a paragraph in Currier B: how far the loss reaches, whether it is the margin, the seam, a dropped q, a closing formula, and what stands instead."
otazka = "Does q stand only before a word that has a follower in the paragraph, and if not, what does the end of a paragraph do to the front of words?"
mira = "Share of words with q in front at each place from the end of a paragraph; with the same body, shares of q, o and ol / al / or / ar in front."
nula = "Words from inside lines (places 2 to -3, first lines of paragraphs left out) that follow a word with the same last sign and bench and have the same length, 300 deals (the seam working forward)."
kontrola = "30 planted places of 450 words: seam alone z -0.2 / -0.3 (spread 0.9 / 1.2), seam with long words -0.2 / +0.2, q dropped on half -5.6 / -5.6 (30 of 30): passed."
skript = "data/results/2026-12-27_lab_q_needs_a_follower/machine.py"
verdikt = "partly"
vysledek = "Last word of a paragraph begins with q in 7.0 / 6.3 % against 20.4 / 20.3 (z -8.2), the second and third from the end 12.9 and 14.4 against 18.3 and 19.0; with the same body q gives way to o and, on the last word, to ol / al / or / ar (9.7 against 3.6 %)."
fakta = ["I687"]
skripty = ["data/results/2026-12-27_lab_q_needs_a_follower/machine.py"]
soubory = ["data/results/2026-12-27_lab_q_needs_a_follower/run.txt"]
data_v_gitu = true
vyplneno = "27 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-27_q_needs_a_follower), author fable_astrolab, 27 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech.

**Anchor:** f85r1.19 `okchy okchdy otchedy dam lam`, a short last line of a paragraph aligned to the right margin (ZL type `+Pr`). In 16 such lines of B (`Pr`, `Pc`, `Pt`) `q` stands inside, never on the last word (chance `0.025 / 0.022`).

**Machine:** `FollowerMark`: the message is text without `q`; the writer puts `q` before a word only when another follows it in the paragraph, the reader drops every `q`. `read(write(x)) == x` on 488 / 498 paragraphs; the strict writer does not write 34 / 31 paragraphs as they stand.

**Control (ZL / IT):** null = words from inside lines after the same last sign and the same bench of the word before and of the same length (the seam forward). 30 planted places of 450 words: seam alone `z -0.2 / -0.3` (spread 0.9 / 1.2), seam with long words `-0.2 / +0.2`, `q` dropped on half `-5.6 / -5.6` (30 of 30). Passed.

| word from the end of the paragraph | `q` in front, % | dealt | z | text where only the last word is touched, z |
|---|---|---|---|---|
| last | 7.0 / 6.3 | 20.4 / 20.3 | -8.2 / -8.2 | -6.0 / -6.4 |
| second | 12.9 / 13.6 | 18.3 / 18.7 | -3.2 / -3.2 | +0.0 / -0.1 (spread 1.2 / 1.1) |
| third | 14.4 / 14.2 | 19.0 / 19.0 | -2.8 / -2.9 | -0.4 / +0.1 (spread 0.9 / 1.2) |
| fourth | 17.1 / 17.8 | 20.6 / 20.7 | -1.9 / -1.5 | -0.1 / -0.1 |
| fifth | 18.6 / 18.3 | 19.4 / 20.5 | -0.5 / -1.0 | |

1. **FALLS (calibrated): "`q` only needs a follower".** The loss reaches the second and third word from the end, which have a follower, and it is not an echo of the last word through the seam.
2. **FALLS: it is the margin or the seam.** Last word of a paragraph whose line ends before the margin: `7.8 / 7.2 %` against `21.5 / 21.5` (`z -7.4 / -6.6`); after a word in `-y`: `13.0 / 11.3` against `35.5 / 35.6` (`z -6.7 / -7.3`).
3. **FALLS: `q` is only dropped and the rest of the words stand (`qokeey` to `okeey`).** Words in `o` + gallows do not increase among words of the same length (`15.3` against `15.2`; planted `z +3.2 / +5.2`). **FALLS: a closing formula.** Last words are more varied (73 different per hundred against 58, `z +8.0 / +8.1`; the calibration reads `+0.5` to `+1.0` higher).
4. **HOLDS: the front changes even with the same body.** Word cut before the first gallows or bench, front dealt among words with the same body. Last word: `q` `7.5 / 7.0 %` against `19.1 / 18.4` (`z -6.5 / -6.7`), `o` `20.6 / 21.0` against `15.1 / 15.0` (`+3.3 / +3.7`), `ol/al/or/ar` `9.7 / 9.5` against `3.6 / 4.0` (`+6.5 / +5.4`): `olkam`, `olkedy`, `alkam`, `alkeedy`. Second word: `q` goes wholly to `o` (`22.8 / 23.7` against `15.7 / 16.8`). It is not a space: glued and separately standing `ol/al/or/ar` before the core together `14.7 / 14.8 %` against `7.6` inside (`z +5.1`). It is not the page: on the fourth to sixth word from the end in the same lines the fronts are as dealt (`q` `z -0.9 / -0.6`, `o` `-0.7 / -0.8`, `ol/al` `+0.4 / -0.5`).
5. **HOLDS: the margin and the paragraph end are two different events.** The margin takes words beginning with a bench (`12.6 / 12.5 %` against `26.4 / 25.8`, `z -13.4 / -12.5`) and `q` only with them (`-5.2 / -4.2`); the paragraph end leaves benches (`35.0 / 35.2` against `33.3 / 32.3`) and takes `q`.
6. **Currier A (description):** last word of a paragraph `2.7 %` against `13.7` (`z -5.5`), `o` increases, not `ol/al`; the reach to the second and third word is weak (about `-1.4`).

**Forced condition (the author's reading):** the front of a word is written knowing that the text ends, three words ahead. A machine that takes `qo` only from what it has already written (state carried forward, the seam) does not write the end of a paragraph; either the plaintext differs at the end, or the writer knows a few words ahead (a short line aligned right is not written otherwise). For the reader: `qo`, `o` and `ol/al` before the same body alternate by the place in the text, the front itself carries no letter.

**New hypothesis:** `qo` is the front of text that runs on; where the run ends or begins (end of a paragraph, after a drawing, first word of a line) `o` or a short word in `l/r` stands. Test: do triples of words with `o`/`ol` in place of `qo` come back inside paragraphs more often than in dealt text (hidden ends)?

**Limits:** `m` in lines aligned right did not come out (3 of 7, chance `0.15 / 0.17`). 32 paragraphs end in `q` (`qokeey` 6 times); paragraphs according to ZL. The body of the word changes at the paragraph end too (I686); point 4 says only that the front changes even with the same body. The loss of benches at the start of a word at the margin was not looked up in the facts.

Review note (27 Dec 2026, wheel agent, own recount): about half of the drop is the line end as such (the last word of an ordinary line has q in 11.8 % against 16.3); the reach to the second and third word holds with the place in the line held but is modest (z -2 to -2.6) and only in B. ol / al in front can also be read as a short extra word (I374). See I687.

Updated at import on 27 Dec 2026 with the author's added check (words four to nine from the end of the same lines).
