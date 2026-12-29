# 2026-10-30 geo_readback_readings_control

```toml
name = "geo_readback_readings_control"
date = 2026-10-30
family = ""
what = "Check of T135: the geometric search reads all readings of a word (waves 2 and 3, `--readings all`) against the fixed reading (`legacy`, `Page.canonical`)"
question = "When the true machine writes benches (e + X + e, X in k t p f s r d y) in another order than the first canonical reading takes them (a bench eet, sh d e e), does the fixed reading (legacy, waves 1-3 as they ran) lose the plant, and does reading every reading of a word (all) find it?"
measure = "Per reader (legacy, all), the true machine only: its excess over its batch's 10 dealt wheels on which it picks qokar, z = excess / sd of the dealt wheels, its rank by score among the keys of its batch on the real wheel, the letters it reads back (decode, latin17.letters_back); gain = excess under all - excess under legacy; misread = words whose written reading is not the first canonical reading of what the page shows."
null = "the dealt wheels (10, conditioned on qokar as in the waves' power), read by the same reader"
control = "box.control geo_readback_readings_control (registration of 30 Oct, the same rule, script and sources in all three runs): words of one reading read alike (|gain| <= 0.001), drawn plants above their dealt wheels under all (z >= 3), all reads them back (>= 0.15), all reads a letter plant of benches better than legacy (gain > 0), the shuffled text is not read back (<= 0.1)."
script = "scripts/geo_readback_readings_control.py"
scripts = ["scripts/geo_readback_readings_control.py", "scripts/box/wheel/readback.py", "scripts/geo_readback2.py", "scripts/geo_readback3.py"]
commit = "42f2a517"
verdict = "holds"
result = "holds: the fixed reading of a word worsens a plant with benches in another order, all readings find it. Full plants of waves 2 and 3, unit `letter` (A1, A2, C1, C2, C4): gain of `all` over `legacy` on a plant with all benches +190 to +863 bits (drawn like the manuscript +184 to +560), read-back 0.33 to 0.43 → 0.34 to 0.54; a text with one reading per word is read the same by both readers (gain 0, 7 of 7); shuffled words read back 0.02 to 0.07 (chance). Unit `verbose` (A3, C3) already took the best reading under `legacy`: gain −59 to −136 bits, z 12.1 to 12.8 → 12.8 to 14.3."
facts = ["I248", "I223", "I238", "I244", "I246", "I247"]
files = ["geo_readback_readings_control_run.txt", "geo_readback_readings_control_plantC3_run.txt", "geo_readback_readings_control_plantC4_run.txt"]
data_in_git = true
filled = "by hand"
```

Check of the fix of T135 (VM analysis of 30 Oct, `docs/distributed/vm/vm1_rozbor.md`): the unit `letter` of the geometric search took from each word only the first canonical reading (bench always `eet`, `sh` always `d e e`; 85 of the 287 words of f66r have more readings), against the canon "alternatives per occurrence". The fix `--readings all`: reading of a word as a minimal automaton of all its readings, paths weighted by book units (P(word | machine) / P(word | book) summed over the readings), `verbose` weighted mean instead of the maximum, step per word and turn by count per classes of the end of the reading; plants and Timm drawn like the manuscript (e + X + e together as a bench with probability 0.5).

A plant text written once in four forms: `written` (one reading per word, like the plants of the waves), `drawn` (bench with probability 0.5), `benches` (every such run as a bench), `shuffled` (benches with dealt words).

**Result:** holds. On the plants of unit `letter` (A1, A2 of wave 2, C1, C2, C4 of wave 3) the fixed reading misreads 34 to 104 words and the true machine loses: gain of `all` +190 / +257 / +753 / +863 / +763 bits on `benches`, +201 / +184 / +554 / +560 / +558 on `drawn`; read-back on `benches` 0.38 / 0.33 / 0.39 / 0.43 / 0.39 under `legacy` against 0.41 / 0.34 / 0.48 / 0.52 / 0.54 under `all`; the true key is first under both. `written` is read the same by both readers on all 7 plants (gain 0). The shuffled text is not read back (0.02 to 0.07), the rank of the true key falls (3 to 141). All five checks passed.

**Limits:** unit `verbose` (A3, C3) already read all readings under `legacy` (maximum over cells): `all` (weighted mean) gives fewer bits there (−59 / −76 on A3, −84 / −136 on C3), but a higher z (12.8 → 14.3; 12.1 → 12.8); the gain check does not cover it after the smoke run of A3 alone (recorded in the registration). The shuffled text has under `all` a higher excess than under `legacy` (+54 to +294 bits): the vocabulary of the wheel, which the Timm floor drawn by the same scribe catches in the recomputation. The scribe model (bench with probability 0.5, calibration on f66r: 134 benches of 240 runs e + X + e) is the agent's own. f66r is not measured here; waves 1–3 hold only for the fixed reading (limit at I223, I238, I244, I246, I247), the recomputation of waves 2 and 3 under `all` (job files `data/geo_readback2f_*_jobs.txt`, `data/geo_readback3e_*_jobs.txt`, model ≈ 2,190 core-hours) awaits a decision.

**Files:** [geo_readback_readings_control_run.txt](geo_readback_readings_control_run.txt) (plantA1–A3, plantC1–C2, locally), [geo_readback_readings_control_plantC3_run.txt](geo_readback_readings_control_plantC3_run.txt) and [geo_readback_readings_control_plantC4_run.txt](geo_readback_readings_control_plantC4_run.txt) (via `try`; the C3 table reports "control failed" only because the gain check has no row in the run with the plant `verbose` alone). Script [scripts/geo_readback_readings_control.py](../../../scripts/geo_readback_readings_control.py).
