# Contributed nonsense texts

Texts invented to look like writing but meant to have no meaning,
given to this project by their writers. They complement the 38 study texts in
[`../gibberish/`](../gibberish/README.md) and are kept apart from them, so that
folder stays identical to the published dataset.

## File format

Each file is UTF-8 plain text. It starts with header lines that begin with `#`
and give the source, so the credit travels with the file:

```
# author: <name the writer wants to be credited under>
# link: <optional, a page of the writer's choice>
# date: <YYYY-MM-DD when it was written>
# source: <how it was written and transcribed>
# script: <Latin letters / invented symbols / ...>
# knows the Voynich manuscript: <yes / no / in the writer's words>
# note: <optional, anything else the writer said about it>
```

One empty line follows the header, then the text with its original line
breaks. Capital letters are kept as written; crossed-out letters are left out.
Tools must skip the leading `#` lines before counting words.

Texts of real words written in a random order are kept apart in [`../random_words_contributed/`](../random_words_contributed/README.md).

## How to contribute

Write about a page or more, preferably by hand, inventing text that looks like writing but
means nothing; any script is fine. Do not look at other texts while writing.
Typed text is welcome too if it is labelled as typed. Send a photo of each
hand-written page, or the typed text, together with:

- the name you want to be credited under (or "anonymous");
- whether you know the Voynich manuscript;
- your consent to publish the text in this public repository.

The transcription keeps your line breaks and is sent back to you to check.

## Files

| File | Writer | Script | Words |
| --- | --- | --- | ---: |
| `remotefox_01_latin.txt` | RemoteFox | Latin letters | 208 |
| `remotefox_02_symbols.txt` | RemoteFox | invented symbols | 24 |
| `pasky_01_keyboard.txt` | [pasky](https://x.com/xpasky) | Latin letters, typed from what he heard in his head | 151 |
| `anonymous_01_keyboard.txt` | anonymous | Latin letters with Czech diacritics, typed | 307 |
| `anonymous_02_handwritten.txt` | anonymous | Latin letters with Czech diacritics, hand-written | 157 |
| `anonymous_03_handwritten.txt` | anonymous | Latin letters and invented signs, hand-written; approximate transcription | 161 |
| `tzima_01_keyboard.txt` | [Tomáš Zíma](https://tzima.cz) | Latin letters with Czech diacritics and a few foreign signs, typed | 136 |
| `anonymous_04_handwritten.txt` | anonymous | Latin letters, hand-written | 119 |
| `mimrix_01_handwritten.txt` | [Mimrix (Michal M.)](https://www.reddit.com/user/Mimrix/) | Latin letters with Czech diacritics, hand-written | 56 |
| `darklordbaudish_01_handwritten.txt` | [DarkLordBaudish](https://www.reddit.com/user/DarkLordBaudish/) | Latin letters and invented signs, hand-written in a spiral; approximate transcription | 94 |
| `allol0109_01_handwritten.txt` | allol0109 | Latin capitals, hand-written | 130 |
| `remotefox_03_symbols17.txt` | RemoteFox | invented alphabet of 17 signs, written from memory | 101 |
| `anonymous_06_latin.txt` | anonymous | Latin letters, hand-written | 104 |
| `anonymous_06_symbols.txt` | anonymous (same writer) | eight invented signs, hand-written | 115 |
| `zucchini_sauce_01_keyboard.txt` | [Zucchini_Sauce](https://www.reddit.com/user/Zucchini_Sauce/) | Latin letters, typed on a phone; Italian native speaker | 133 |

A writer who knows the manuscript belongs with the study's `Experimenter`
group, not with its naive volunteers.

## Key for `remotefox_02_symbols.txt`

The writer gave no key. Each invented shape was given one Latin letter for
counting: triangle `D`, upturned T `T`, ampersand-like loop `G`, circle `O`,
plain stroke `I`, dotted stroke `J`, question-mark hook `Q`, `Z`-shaped hook
`Z`, exclamation mark `X`, `E` `E`, `7` `S`, bow-tie box `B`, right-pointing
triangle `P`, right angle `L`. The letters carry no sound value. Telling `Q`
from `Z` and `I` from `J` in the photograph is uncertain.
