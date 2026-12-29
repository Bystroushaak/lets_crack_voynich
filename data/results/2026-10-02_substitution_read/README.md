# 2026-10-02 substitution_read

```toml
name = "substitution_read"
date = 2026-10-02
datum_zdroj = "mtime of the oldest file (in git only since the initial import 3c3488a4)"
family = ""
what = "Blind reading of the outputs of the strict cracker"
question = "Samples for blind reading after the strict solver (substitution_solver.py): for six languages three files of about 400 words each: Voynich B solved under the language's model, a foreign text enciphered and solved under the same model, and the real text with 8 % of its letters wrong. Order shuffled; the key goes to substitution_read_key.txt. Needs the solved Voynich samples in substitution/ (written by substitution_solver.py)."
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/archive/read_samples_strict.py"
scripts = ["scripts/archive/read_samples_strict.py"]
commit = "3c3488a4"
verdict = "holds"
result = "holds with a restriction. A real text with 8 % typos was read by 6 of 6 readers, the cracked Voynich was rejected by 6 of 6 (certainty 97–99 %). It holds only for strict substitution."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Slepé čtení výstupů přísného lamače"
facts = []
files = ["arabic_damiri_hayat_hayawan_a.txt", "arabic_damiri_hayat_hayawan_b.txt", "arabic_damiri_hayat_hayawan_c.txt", "hebrew_rashi_torah_a.txt", "hebrew_rashi_torah_b.txt", "hebrew_rashi_torah_c.txt", "italian_anonimo_romano_cronica_a.txt", "italian_anonimo_romano_cronica_b.txt", "italian_anonimo_romano_cronica_c.txt", "latin_platearius_practica_a.txt", "latin_platearius_practica_b.txt", "latin_platearius_practica_c.txt", "mhg_admonter_benediktinerregel_a.txt", "mhg_admonter_benediktinerregel_b.txt", "mhg_admonter_benediktinerregel_c.txt", "persian_nizami_arudi_chahar_maqala_a.txt", "persian_nizami_arudi_chahar_maqala_b.txt", "persian_nizami_arudi_chahar_maqala_c.txt", "substitution_read_key.txt"]
data_in_git = true
filled = "auto"
```

Blind reading of the outputs of the strict cracker

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [arabic_damiri_hayat_hayawan_a.txt](arabic_damiri_hayat_hayawan_a.txt), [arabic_damiri_hayat_hayawan_b.txt](arabic_damiri_hayat_hayawan_b.txt), [arabic_damiri_hayat_hayawan_c.txt](arabic_damiri_hayat_hayawan_c.txt), [hebrew_rashi_torah_a.txt](hebrew_rashi_torah_a.txt), [hebrew_rashi_torah_b.txt](hebrew_rashi_torah_b.txt), [hebrew_rashi_torah_c.txt](hebrew_rashi_torah_c.txt), [italian_anonimo_romano_cronica_a.txt](italian_anonimo_romano_cronica_a.txt), [italian_anonimo_romano_cronica_b.txt](italian_anonimo_romano_cronica_b.txt), [italian_anonimo_romano_cronica_c.txt](italian_anonimo_romano_cronica_c.txt), [latin_platearius_practica_a.txt](latin_platearius_practica_a.txt), [latin_platearius_practica_b.txt](latin_platearius_practica_b.txt), [latin_platearius_practica_c.txt](latin_platearius_practica_c.txt), [mhg_admonter_benediktinerregel_a.txt](mhg_admonter_benediktinerregel_a.txt), [mhg_admonter_benediktinerregel_b.txt](mhg_admonter_benediktinerregel_b.txt), [mhg_admonter_benediktinerregel_c.txt](mhg_admonter_benediktinerregel_c.txt), [persian_nizami_arudi_chahar_maqala_a.txt](persian_nizami_arudi_chahar_maqala_a.txt), [persian_nizami_arudi_chahar_maqala_b.txt](persian_nizami_arudi_chahar_maqala_b.txt), [persian_nizami_arudi_chahar_maqala_c.txt](persian_nizami_arudi_chahar_maqala_c.txt), [substitution_read_key.txt](substitution_read_key.txt).
