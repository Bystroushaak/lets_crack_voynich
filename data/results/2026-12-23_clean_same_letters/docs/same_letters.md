# Are the cores after `-y` and after `-n` the same letters counted from two places?

23 December 2026. Undecided. Most endings behave as the model allows, three do not.

## Question

A thought of RemoteFox, paraphrased by the agent: the cleartext of the scribe has to enter somewhere. In the fifteenth model ([core_as_move.md](core_as_move.md)) it enters in the core of a word, and the ending of the word before shows the place it is counted from. The language of the cleartext is the same wherever the wheel stands. So after every ending the letters are equally common and only fall on other cores. This gives numbers without knowing the order of the places:

- **a ceiling:** no core stands after an ending more often than the commonest letter asks, 17 times its share, 2.03 times the usual for Latin;
- **an unevenness** of the next core for every ending, about as large as in planted Latin.

## Result

`counts_same_letters.py`, language B, neighbours in a line. "Usual" is what the same lines give with their words dealt again. Planted: Latin with the cores of the manuscript, 24 texts, the places of one ending side by side on the circle.

| ending | commonest next cores, times the usual | unevenness | planted, mean and most |
|---|---|---|---|
| `-y` | `key` 1.6, `kal` 1.5, `lchedy` 1.5 | **0.14** | 0.08, 0.11 |
| `-aiin` | `chey` 2.3, `shey` 2.0, `y` 2.0 | 0.21 | 0.23, 0.31 |
| `-ain` | `chckhy` 2.6, `chey` 2.2, `shey` 2.0 | 0.30 | 0.25, 0.56 |
| `-l` | `chedy` 2.1, `shedy` 2.1, `cheey` 1.7 | 0.18 | 0.24, 0.35 |
| `-al` | `shedy` 2.3, `chedy` 2.0 | 0.23 | 0.26, 0.41 |
| `-ar` | `al` 2.6, `ar` 2.5, `aiin` 2.4 | 0.44 | 0.25, 0.36 |
| `-r` | **`aiin` 4.7**, `ar` 2.0 | **1.42** | 0.28, 0.42 |
| `-s` | **`aiin` 4.8** | **14.5** | 0.27, 0.85 |

- Only two pairs are surely above the ceiling (three standard deviations taken off): `aiin` after `-r` and after `-s`. The others above 2.03 are within their error.
- An uncertain space may cut `raiin` and `saiin` in two. With lines cut at uncertain spaces the two pairs fall to 3.6 and 4.1 and stay above. `-ar` falls to 0.31, inside the planted range. So the spaces explain only a part.
- `-y` stays above the planted texts (0.13 against at most 0.10). Almost half of the words that count here end in `-y`; in the model they fill about seven of the seventeen places, and over so many the letters nearly even out. In the manuscript they do not, mainly because `al`, `aiin` and `y` hardly follow `-y`.

IT gives the same picture (`-y` 0.15, `aiin` after `-r` 4.0, after `-s` 4.8); it marks no uncertain spaces.

**Condition:** in a model of this kind `-r` and `-s` before `aiin` and the lack of `al`, `aiin` and `y` after `-y` need a cause of their own. Five of the eight endings, `-ar` among them only with certain spaces, ask for nothing more than letters counted from another place.

This is no evidence for the model: a seam with no message could have the same values. It was not foretold how likely that is.

Limits: Latin, seventeen letters, one letter a word; the ending taken as the last sign only; the 40 commonest cores.

## Seen on the way, not tested

Endings go together in what follows them: `-aiin` and `-ain` (`chey`, `shey`, `chckhy`), `-l` and `-al` (`chedy`, `shedy`), `-ar` and `-r` (`aiin`, `ar`). The place left behind may then be told by the last stroke alone, `y`, `n`, `l` or `r`, and be one of about four and not of seventeen. The wheel has four quarters. If the ending tells the quarter and the core the sign of the row in it, the cleartext would enter by the row and the quarter would be the state.
