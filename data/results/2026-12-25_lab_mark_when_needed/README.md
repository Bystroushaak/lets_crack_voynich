# Is a mark put before the first word of a line when it is needed? In Currier A yes, in B the avoiding is done rather by the word (task 18)

```toml
datum = "2026-12-25"
jmeno = "lab_mark_when_needed"
rodina = "astrolab_lab"
co = "Two machines, GlyphFirst (the hand wants another sign than the one above and sticks a mark before the next word if it starts like the line above) and WordChosen (marks are given only by the word, by the rule E14 blind to the line above), writing a line start as mark + base and reading it by the cut of E14 (mark + base == word on 2248/2248)."
otazka = "Is the mark before the first word of a line given when it is needed, that is when the word would start like the line above?"
mira = "The lines whose base starts with the sign visible on the line above and how many of them have a mark, as z against the dealt marks; the pairs under each other with the same visible sign in the text, after dealing whole starts, marks only inside the base, bases only inside the mark."
nula = "Marks dealt among lines with the same base and the same place in the paragraph (from the top and from the bottom), the line above stays (300 deals)."
kontrola = "Plants of strength 0.5 in 20 texts: GlyphFirst is seen in 20/20 in A and B (z +6.0, +9.2), WordChosen in 16/20 (A) and 12/20 (B) at z +2.7 and +2.5, so the count 'mark at a collision' alone does not separate the machines and the decomposition of matches decides."
skript = "data/results/2026-12-25_lab_mark_when_needed/machine.py"
verdikt = "partly"
vysledek = "In Currier A GlyphFirst fits (of 80 lines whose word would start like the line above, 61 have a mark, 41.5 expected, z +5.5, 0/300), in B not alone (38 of 88 against 32.8, z +1.6, 27/300; the avoiding, 152 matches instead of 201, is carried also by which word comes first)."
fakta = ["I684"]
skripty = ["data/results/2026-12-25_lab_mark_when_needed/machine.py"]
soubory = ["data/results/2026-12-25_lab_mark_when_needed/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-25_mark_when_needed), author fable_astrolab, 25 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchor:** `mark_or_word`: the direction of line starts lives in the visible sign and disappears when the marks (extra signs from `E14`) are dealt among lines with the same base. The mark therefore stands where it stands because of the line above.
- **Forced question, two machines:** `GlyphFirst`: the text flows, at the start of a line the hand wants a sign different from the one above; if the next word starts like the line above it, it sticks a mark before it. `WordChosen`: marks are given only by the word (the rule `E14`, blind to the line above) and the avoiding is done by which word comes first.
- **Both ways:** a line start = mark + base, read by the cut of `E14` (`starts.tsv`, ZL only); `mark + base == word` on `2248/2248`.
- **Counts (bodies of paragraphs):** `mark at a collision` = the lines whose base starts with a sign visible on the line above them, and how many of them have a mark; null: marks dealt among lines with the same base and the same place in the paragraph (from the top and from the bottom), the line above stays. `same start` = pairs under each other with the same visible sign: in the text, after dealing whole starts, only marks inside the base, only bases inside the mark.
- **Plants** (20 texts, strength 0.5): each machine planted in a text without order.

## Result (ZL)
| text | collisions | with a mark | dealt | z | reach | same start: text | whole starts | marks | bases |
|---|---|---|---|---|---|---|---|---|---|
| **A, manuscript** | 80 | **61** | `41.5 ± 3.5` | **`+5.5`** | 0/300 | **52** | 121.2 | 115.4 | 102.8 |
| A, `GlyphFirst` | 116 | 86.0 | `62.0 ± 4.1` | `+6.0` | 20/20 | 62.8 | 119.0 | 116.9 | 98.5 |
| A, `WordChosen` | 86 | 55.6 | `45.6 ± 3.7` | `+2.7` | 16/20 | 94.5 | 119.3 | 111.1 | 120.9 |
| **B, manuscript** | 88 | 38 | `32.8 ± 3.3` | `+1.6` | 27/300 | **152** | 200.7 | 188.0 | 208.2 |
| B, `GlyphFirst` | 140 | 93.2 | `55.1 ± 4.2` | `+9.2` | 20/20 | 98.3 | 191.7 | 189.4 | 156.6 |
| B, `WordChosen` | 94 | 44.7 | `36.9 ± 3.1` | `+2.5` | 12/20 | 153.2 | 192.5 | 172.9 | 194.0 |

How much of the missing matches returns after dealing marks / bases: A manuscript `92 % / 73 %` (`GlyphFirst` `96 % / 64 %`, `WordChosen` `67 % / 100 %`); B manuscript `74 % / 100 %` (`GlyphFirst` `97 % / 63 %`, `WordChosen` `51 % / 100 %`).

## Verdict
1. **Currier A: `GlyphFirst` fits.** Of 80 lines whose word would start like the line above, 61 have a mark (41.5 would be expected; `z +5.5`), and the avoiding is carried mainly by marks. The avoiding is strong in A: 52 matches under each other instead of 121.
2. **Currier B: `GlyphFirst` alone does not.** A mark at a collision only `z +1.6`; the avoiding (152 instead of 201) is carried also by which word comes first. B lies between the two machines, closer to `WordChosen`.
3. **Trap:** the count "mark at a collision" alone does not separate the machines (`WordChosen` raises it to `+2.5` to `+2.7`, because it removes collisions without a mark); only the decomposition of matches decides.

## Forced condition onward
In A the mark before the first word of a line is **a filler for the eye**: it carries nothing of the word or of the line, it only prevents two lines under each other from starting the same, and the reader puts it aside (`E14`: the base is a known word). This is a concrete place where the scribe adds a sign outside the content to the text. For "SET at the start of some lines" (direction 7): in A the mark sets nothing about the line, it is chosen by the line above. In B this does not hold in the same way, and what the avoiding is done by there remains to be explained.

## Limits
Only ZL (the decisions of `E14` have no other reading). I take the decisions of `E14` as they are. Strength of plants 0.5. Two machines are not the only possible ones; I did not plant a mixture of both.

Note at import (25 Dec 2026): the reading 'a place where the scribe adds a sign outside the content' runs against the project's axiom that the scribe adds nothing to the ciphertext (every sign is output of the procedure with the wheel); it stands here as the author's reading, not as a finding.
