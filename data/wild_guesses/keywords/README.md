Tento adresář obsahuje soubory (jako `*.json`), které svými názvy korespondují se scany z `data/scans/` (např. souboru `f100r.jpg` by tady odpovídal `f100r.jpg.json`).

Struktura každého souboru je následující (bez komentářů):

```json
[
    {
        // Subject in plain, modern English.
        //
        // Looking at the scan, based on its visuals alone, try to come up with some
        // matching subjects.
        //
        // Think about it like this: A human was probably drawing things he never saw
        // based on some vague description. We are trying to guess what he was actually
        // trying to draw.
        //
        // The subject guesses should stay reasonably short and reasonably likely. We are
        // still trying to crack Voynich, so focus on Voynich and don't wander too far away.
        //
        // Examples:
        //   "how to collect sunflowers"
        //   "how to heal wounds using sunflowers in the spa"
        "subject": "...",

        // You will now look at the subject. What **key** words (hence, keywords) could
        // appear there? If the subject mentions sunflowers, would it be... sunflowers?
        // But you can go a little bit further ahead, trying to imagine what other words
        // could play some substantial role in that given subject. We are interested
        // in names of things, names of activities etc. We are not interested in words
        // such as "and" or articles here.
        //
        // You will be generating one word per language (Latin and Italian). If the
        // language changes how the word is spelled according to where it stands in a
        // sentence (e.g. a Czech word for house, "dům", could also be written "domy"),
        // feel free to include multiple variants if they are reasonably likely to appear
        // there.
        //
        // If the language has multiple dialects, include all that you think are relevant
        // to the time period (roughly 1400 - 1450, give or take a few decades) and place
        // (most likely Northern Italy, but feel free to expand it a bit).
        "keywords": {
            "latin": [
                // just a list of strings, one string per term
            ],
            "italian": [
                // include same terms as for Latin (in terms of meaning), but of course
                // only apply other spellings/gramatical cases/etc that's relevant to
                // Italian
            ]
        }
    }
]

```

Řádově očekávám maximálně tak pár desítek témat a ke každému pár stovek výrazů. To je
maximum. Prostě nechci, abys ustřelil a vygeneroval toho přehnaně moc a zahrnoval extrémně
nepravděpodobné věci.

Pozn.: Kolo f57v.jpg je na jednom listu pergamenu s f66r.jpg, proto byly pod f66r.jpg.json
uložena klíčová slova, které se reálně vztahují k obrázkům z f57v.jpg.

