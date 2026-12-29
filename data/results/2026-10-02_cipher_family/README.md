# 2026-10-02 cipher_family

```toml
name = "cipher_family"
date = 2026-10-02
datum_zdroj = "mtime of the oldest file (in git only since the initial import 3c3488a4)"
family = ""
what = "Can the manuscript be made by a compact cipher on three parts of the word?"
question = "Could a compact cipher built on the three parts of the word make the manuscript? (RemoteFox, 2 Oct 2026)"
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/archive/cipher_family.py"
scripts = ["scripts/archive/cipher_family.py"]
commit = "3c3488a4"
verdict = "fails / fits in four measures, fails on the dictionary"
result = "fails, within the range of the nine ciphers tried. Ciphers in speech order leave word continuity of 0.07 to 0.64 bits (manuscript 0.005). Ciphers with an order state hide it in three cases of five, but the state is visible (0.2 bits against 0.03 to 0.08), or the cores flatten out (the four most frequent 9–34 % against 45–53 %). The check with shuffled letters fulfils 14 of 21 facts, the ciphers 7 to 13. · fails. The more words the key covers, the flatter the cores: a quarter 0.198 bits and 21 %, a half 0.032 and 17 %, three quarters 0.000 and 9 % (manuscript 0.005 and 45–53 %). Closest is the indicator (14 of 21 facts, continuity 0.042), but the notation is 3.3 times longer than the input. · fits in four measures, fails on the vocabulary. Form B: word continuity 0.003 (manuscript 0.005), four cores 51 % (45–53 %). It can produce at most 867 words, writes 855, only 2 % once; manuscript B 3,290 and 65 %. Form A writes in speech order (0.277). It fulfils 10 and 9 of 21 facts (once per sheet)."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Může rukopis vyrobit úsporná šifra na třech částech slova?; docs/archiv/EXPERIMENTY_do_2026-10-29.md: Jde zachovat nerovné četnosti jader a přitom schovat pořadí řeči? (druhá dávka úsporných šifer); docs/archiv/EXPERIMENTY_do_2026-10-29.md: Vyrobí rukopis dva kotouče po sedmnácti a počítadlo e? (M7, třetí dávka)"
facts = []
files = ["cipher_family_run1.txt", "cipher_family_run2.txt", "cipher_family_run3.txt"]
data_in_git = true
filled = "auto"
```

Can the manuscript be made by a compact cipher on three parts of the word?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [cipher_family_run1.txt](cipher_family_run1.txt), [cipher_family_run2.txt](cipher_family_run2.txt), [cipher_family_run3.txt](cipher_family_run3.txt).
