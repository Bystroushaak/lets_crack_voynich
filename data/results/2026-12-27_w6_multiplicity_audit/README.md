# How many contrasts do the astrolab lab runs test, and do facts I679-I686 survive Benjamini-Hochberg FDR?

```toml
datum = "2026-12-27"
jmeno = "w6_multiplicity_audit"
rodina = "w6_controls"
co = "Mechanical extraction of every permutation p-value and z-statistic printed in the 96 imported astrolab lab run outputs, with Benjamini-Hochberg FDR within each run and globally across all runs, scored for the promoted contrasts, planted controls and null controls of facts I679-I686."
otazka = "How many contrasts does each astrolab lab run test, and which promoted facts I679-I686 survive Benjamini-Hochberg FDR within their run and across all imported runs?"
mira = "Number of extracted test statistics per run (permutation k/N, n/N, p=..., and z-statistics), BH q-values within each run and globally (m = 3100 extracted tests), Bonferroni bounds, and survival of promoted, planted and null contrasts."
nula = "Uniform p-values under no effect; BH at q = 0.05 (also 0.10). Primary p for permutation counts is (k+1)/(N+1); raw k/N is reported as sensitivity; z gives a two-sided normal p."
kontrola = "The same BH table is applied to the lab's own planted positive contrasts (must survive) and to null/dealt/rewired contrasts (must not); the script is deterministic (two runs give the same sha256)."
skript = "data/results/2026-12-27_w6_multiplicity_audit/multiplicity_audit.py"
verdikt = "partly"
vysledek = "Of 96 runs only 35 print labelled p-values (p=, pG=, pDiff=, p_ge=) and 29 print none in the parsed formats; 3100 test statistics were extracted (1915 permutation, 1185 z). Under within-run BH (q<=0.05, primary p) the promoted manuscript contrasts survive as follows: I679 4/8 (the four inside-drawing seams; the four across-drawing nulls do not), I680 12/12, I681 1/6, I682 4/4, I683 2/2 excess but 0/2 globally (fact is refuted), I684 1/2 (A only; B p=27/300 does not), I685 8/8, I686 7/8. The same counts hold for global BH except I683 (0/2). Focused plants survive and focused nulls fail for I679, I680, I681, I682, I685, I686; I683's null seed 6604 survives BH (q=0.047), and I679's reset plant still shows a significant +11.0 pp residual seam (p=3/500, q=0.019)."
fakta = []
skripty = ["data/results/2026-12-27_w6_multiplicity_audit/multiplicity_audit.py"]
soubory = ["data/results/2026-12-27_w6_multiplicity_audit/run.txt", "data/results/2026-12-27_w6_multiplicity_audit/multiplicity.json"]
data_v_gitu = true
vyplneno = "27 Dec 2026"
```

## What was run

From the repository root (commit `a90339c6`):

```
python3 data/results/2026-12-27_w6_multiplicity_audit/multiplicity_audit.py > data/results/2026-12-27_w6_multiplicity_audit/run.txt
```

`run.txt` sha256 `123373309eaa813be96b7ba0821d25e3bdfaeb1fae8bf65596b8093c8486cfaf`;
`multiplicity.json` sha256 `c94e0a98dfa296ff73cc95d698acdd6b61cf4bd9b22e03356e7f69e825706a10`.
Two consecutive runs gave identical bytes. The script imports only the standard
library and reads the recorded outputs and READMEs of the 96 imported lab runs
(`data/results/2026-12-2[456]_lab_*`), plus the fact rows I679-I686 for the
linked-folder map. It changes no registry and no lab folder.

## Extraction: what counts as a test

The lab outputs have mixed formats. The script extracts, prints its method
counts, and reports every number as a test statistic of the printed family:

- permutation p-values (`p=k/N`, `pG=`, `pDiff=`, `p_ge=`, `p_ge/p_le` pairs
  counted once, denominator-less `p=k` with N inferred from the same line or the
  nearest earlier `/N` or `Nx`): 1915 tests;
- z-statistics (`z=...` or `z ...` tokens; the 381 parenthesised z-values of the
  m62 tables; the 720 z-column values of the `core_at_stop` tables): 1185 tests;
- 4 `reach` fractions in `mark_when_needed` plant rows are the number of planted
  texts that detected the plant (power), not p-values; they are reported
  separately and excluded from BH.

Total: **3100 extracted test statistics**. 61 runs have permutation tests, 11
have z-statistics, 5 have both, and **29 of 96 runs have no test statistic in the
parsed formats** (listed in `run.txt` section 1; some print descriptive counts or
ratios in other formats). Only 35 runs print labelled p-values (`p=`, `pG=`, `pDiff=`, `p_ge=`) at all. **0 of 96 lab READMEs mention FDR, Bonferroni, multiple testing,
multiplicity or a q-value** (`run.txt` section 2).

Family size per linked run of I679-I686:

| fact | linked run | extracted tests | perm | z |
|---|---|---|---|---|
| I679 | `2026-12-24_lab_m65_inline_drawing_breaks` | 66 | 66 | 0 |
| I680 | `2026-12-24_lab_m62_gallows_clock_mechanism` | 389 | 8 | 381 |
| I681 | `2026-12-24_lab_m54_codex_bifolio_drift` | 42 | 42 | 0 |
| I682 | `2026-12-24_lab_line_start_ring_from_text` | 64 | 64 | 0 |
| I683 | `2026-12-24_lab_company_dose` | 12 | 12 | 0 |
| I684 | `2026-12-25_lab_mark_when_needed` | 2 (+4 power) | 2 | 0 |
| I685 | `2026-12-26_lab_margin_ledger` | 16 | 0 | 16 |
| I686 | `2026-12-26_lab_core_at_stop` | 720 | 0 | 720 |

## Results for the promoted facts (within-run and global BH)

Primary p: permutation `(k+1)/(N+1)`, z two-sided normal. `BH05` = within-run
Benjamini-Hochberg q <= 0.05; `global` = BH over all 3100 extracted tests;
`raw` = sensitivity with raw `k/N` for permutations.

| fact (state) | promoted manuscript contrasts | survive within-run BH05 | survive global BH05 | survive raw-p | reading |
|---|---|---|---|---|---|
| I679 (holds) | 8: four inside, four across an inline drawing | **4/8** | **4/8** | 4/8 | all four inside-drawing `-y->q` tests survive (p=0/500, q_run=0.00527, global q=0.0131); all four across-drawing tests do not (p=130..399/500), which is what "seam vanishes" predicts. Bonferroni fails because 500 draws cannot resolve 0/500 below 0.05/66. |
| I680 (holds) | 12: Table 1 bG, Table 2 nG, Table 2B robust nG for t and ee | **12/12** | **12/12** | 12/12 | z-based; primary Table 1/2 contrasts pass Bonferroni too (|z| 5.5-8.0), Table 2B |z| 2.6-3.9 pass BH only. |
| I681 (weak) | 6: leaf/facing and same-bifolio/far knobs, ZL and IT | **1/6** | **1/6** | 1/6 | only ZL same-bifolio far `p=1/200` survives (q_run=0.0299). Leaf/facing `p=6/200` gives q_run=0.0813 (passes BH10, not BH05); IT same-bifolio `p=5/200` gives q_run=0.0813. This agrees with the ⚠ state. |
| I682 (holds) | 4: ZL and IT one-way table, inside and rank | **4/4** | **4/4** | 4/4 | all four selected permutation tests are 0/300 (p_cons 0.00332, q_run=0.00686, global q=0.0180). |
| I683 (refuted) | 2: text excess over rewired, ZL and IT | **2/2** | **0/2** | 2/2 | within-run BH05 the excess survives (2/120, q_run=0.0331), globally it does not (q_global=0.0693). The fact is refuted because the ratio 1.031/1.034 is far below the content controls 1.16-1.29, not because the excess is zero. |
| I684 (holds) | 2: A and B marked at clash | **1/2** | **1/2** | 1/2 | A 0/300 survives (q_run=0.00664, Bonferroni threshold 0.025); B 27/300 gives q_run=0.093 (BH10 only). This matches the sentence "in A ...; in B not". |
| I685 (holds) | 8: B/IT main, before drawing, last of line, last of paragraph | **8/8** | **8/8** | 8/8 | all z-based, q_run <= 0.00024, global q <= 0.0019. |
| I686 (holds) | 8: last/first/paragraph/before-drawing after-drawing contrasts | **7/8** | **7/8** | 7/8 | the six strong contrasts (z -6.7 to -19.4) have q_run <= 1.1e-10; before a drawing z=-2.7 has q_run=0.0178; B after a drawing z=-0.7 does not, as the fact says the loss stands only in A. |

## Control checks

Focused control contrasts (the same run family; printed in `run.txt` section 3):

- **I679**: `PLANT_CONTINUOUS` across-drawing `-y->q` p=0/500 survives (q=0.00527);
  `PLANT_RESET` across-drawing p=3/500 (q=0.0188) also survives, i.e. the reset
  plant still has a significant +11.0 pp residual seam while the manuscript is
  +2.9 pp n.s. The positive control is therefore weaker than the claim: record
  this as a challenger lead, not as a failed control.
- **I680**: `PLANT_CUMUL` nG z=+8.2 (t) and -9.4 (ee) survive; M59 null nG
  z=+0.9 (t) and +0.6 (ee) fail (q=0.52, 0.69). Other M59 coefficients do
  survive in the same table (M59 is a structured null text, not featureless),
  so the null check is valid only for the promoted predictors.
- **I681**: `PLANT_BIFOLIO` leaf and same-bifolio contrasts p=0/200 survive
  (q=0.0161); `PLANT_SECTION_ONLY` negative plant p=99/200 and 178/200 fail.
- **I682**: planted 0.5 and 0.1 one-way table p=0/300 survive (q=0.00686).
- **I683**: content controls (Latin/Italian code book) 7/7 survive within-run
  BH05 (q=0.0331), but the manuscript contrasts and the M66 seed 6604 null
  (1/50, q_run=0.0471) both survive: **the null control fails for seed 6604**,
  and the manuscript excess is only slightly above the M66 nulls (z +2.1/+2.3
  against +1.4..+1.9). This supports the "null not fully tight" warning in I683.
- **I684**: planted detection power is 20/20 (GlyphFirst, A and B), 16/20
  (WordChosen A), 12/20 (WordChosen B); these are power counts, not p-values.
- **I685**: plants (half the run-of-e words left out) 3/3 focused survive
  (z=-14.6, -13.4, -12.7; all 8 plant z-values in the run survive BH05).
- **I686**: plants for the last-of-line core contrast survive (z=-34.5,
  -34.2), while the run-only calibration plant z=-0.2 fails, as intended.

Aggregate role survival is **not** a valid control test and is reported only
for completeness: across all 3100 tests, planted rows 336/895 (37.5%), null rows
51/192 (26.6%), content controls 8/27 (29.6%), manuscript 625/1986 (31.5%)
survive global BH05 primary (raw-p sensitivity: 40.1%, 41.1%, 85.2%, 41.8%).
Plant rows include deliberate negative calibration rows, and null rows include
structured null texts; and with 50-500 permutations and tens of tests,
`(k+1)/(N+1)` cannot clear BH even for a 0/500 plant (the table is
underpowered, not negative).

## Limits and what would show this was done wrong

- Regex extraction was written against the printed formats; 29 runs have no
  parsed test statistic and formats such as m61/m87 tables are only partly
  parsed, so per-run counts are lower bounds in those cases. The 8 linked runs
  were spot-checked against their output lines; a missed or misclassified test
  in those runs would change the family size and q-values.
- The family is every extracted test printed in the run output (including
  calibration and plant rows), which is the honest scan size. A promoted-only
  family would be narrower: e.g. I681 leaf `p=6/200` with a family of 6 would
  give q=0.035 and pass BH05, which is exactly why scan-size reporting matters.
- The wheel-agent recount cited by fact rows I679-I686 is not in the
  repository, and several fact `cisla` differ from the linked lab outputs
  (e.g. I685 1976 vs 1966 words; I686 B last-in-line z -16.0 vs lab -16.4,
  A -17.2 vs lab -13.0). This audit scores the linked lab outputs only.
- A count of "tests" is not a count of independent contrasts: m45/m44/m36 print
  several statistics per hypothesis; `core_at_stop` has 5 z-columns per row;
  paired p_ge/p_le are counted once; `p=0/500` has resolution 1/501.
- Two things would show it was done wrong: (1) an extracted value that does
  not match the lab `run.txt` line; (2) different bytes on a second run. Both
  checks were done for the linked runs and the whole output.

## Files

- `multiplicity_audit.py`: the script.
- `run.txt`: full printout (extraction summary, per-fact tables, controls,
  per-run table, global BH, limits).
- `multiplicity.json`: machine-readable results.
## Provenance note (extracted 2026-12-27)

This folder is one of 17 produced by the completed Freebuff ultra run
"Endless Multi-Agent Voynich Assault" (`deepseek/deepseek-v4-flash`, effort `ultra`,
run `2818da00-c3a1-4517-b9de-fecfd019f50b`, 2026-12-27 05:48:55Z to 08:38:16Z).
The run's own commit was `2ed494ae` on base `a90339c6`; for this pull request the
result files were rebased unchanged onto `main` at `1c058c36`, and
`docs/ai/results.tsv` and `llms.txt` were regenerated to merge the three lab folders
added upstream in between. No measurement, script or output in this folder was changed.
