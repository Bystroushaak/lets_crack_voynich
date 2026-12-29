# Which wheel tests can G9 pass without plaintext? (T167 / I529)

```toml
date = 2026-12-15
name = "g9control"
family = "astra"
what = "Compare six wheel statistics on Currier B and sixteen G9 streams."
question = "Does a grammar with no plaintext reproduce the effects attributed to f57v?"
measure = "High-side ranks for coverage, oee, row step, boundary information, ring marks and quadrant order."
null = "39 within-word or within-segment permutations of each stream."
control = "Frozen settings, layout masking, held-out words, a second CPU fit and forward path verification."
script = "data/results/2026-12-15_g9control/report529.py"
verdict = "partly"
result = "Both G9 arms pass the boundary information test in 8/8 draws each. The 1234 cycle barely passes on held-out B and passes in 1/8 base and 0/8 extra-seam draws."
facts = ["I529"]
scripts = ["data/results/2026-12-15_g9control/archive529.py", "data/results/2026-12-15_g9control/generate.py", "data/results/2026-12-15_g9control/order.py", "data/results/2026-12-15_g9control/prepare.py", "data/results/2026-12-15_g9control/qwindow.cpp", "data/results/2026-12-15_g9control/report529.py", "data/results/2026-12-15_g9control/verify529.py", "data/results/2026-12-15_g9control/words.py"]
commit = "e2cdbea2"
files = ["eva.tsv", "generate_run.txt", "marks.tsv", "nulls.tsv", "observed.tsv", "prepare_run.txt", "report_run.txt", "summary.tsv", "verify_run.txt"]
data_in_git = true
filled = "15 Dec 2026"
```

**G9 passes the word-boundary test in all 16 draws.** Adding its optional neighbour step also recovers much of the agreement with the marks on f57v. These two observations alone cannot identify the wheel as the source of the text. The fixed 1234 cycle is the one remaining lead on the held-out pages. Its advantage over shuffled words is small and a generated draw can exceed that advantage.

[Criteria fixed before training](criteria.md) in `e9dd0719`. This is a comparison with one fitted model. The six tests are exploratory, the two panels overlap, and there is no correction for multiple testing. The held-out words were excluded from this G9 fit. Earlier work on the wheel already used the manuscript.

## Reading the tables

Each entry compares a text with **its own 39 shuffles**. A pass means at most one shuffle equalled or beat the original, using the unrounded values. Each G9 cell shows the median [minimum, maximum] and number passing out of eight. Six or more passes count as a pass for that arm, three to five as mixed. The last column gives the manuscript shuffle median and range. [All 204 comparisons](summary.tsv) include the corresponding G9 shuffles and gaps from their medians.

## All B pages

| Test | Manuscript | G9 base (β 0) | G9 extra seam (β 0.5) | Manuscript shuffle |
|---|---:|---:|---:|---:|
| Envelope coverage (%) | 95.76 fail | 95.49 [95.23, 95.76] 0/8 | 95.66 [95.27, 95.77] 0/8 | 95.82 [95.80, 95.84] |
| oee per 1,000 characters | 1.022 fail | 0.882 [0.765, 0.985] 0/8 | 0.792 [0.664, 0.885] 0/8 | 1.558 [1.303, 1.796] |
| Step +1 (%) | 6.35 fail | 7.27 [6.28, 7.58] 0/8 | 7.28 [6.43, 7.76] 0/8 | 6.05 [5.60, 6.84] |
| Seam MI (bits) | 0.2697 pass | 0.1351 [0.1299, 0.1379] 8/8 | 0.2992 [0.2951, 0.3079] 8/8 | 0.0337 [0.0300, 0.0386] |
| Matching mark groups | 10.0 pass | 6.0 [6.0, 9.0] 1/8 | 9.0 [8.0, 10.0] 7/8 | 5.0 [3.0, 8.0] |
| 1234 coverage (%) | 84.44 pass | 80.78 [79.99, 81.10] 0/8 | 81.42 [80.61, 82.48] 3/8 | 83.58 [83.01, 84.06] |

## Held-out layout pages

| Test | Manuscript | G9 base (β 0) | G9 extra seam (β 0.5) | Manuscript shuffle |
|---|---:|---:|---:|---:|
| Envelope coverage (%) | 95.58 fail | 95.46 [95.23, 95.68] 0/8 | 95.57 [95.06, 95.79] 0/8 | 95.64 [95.60, 95.65] |
| oee per 1,000 characters | 1.173 fail | 0.806 [0.711, 1.003] 0/8 | 0.725 [0.605, 0.887] 0/8 | 1.541 [1.257, 1.843] |
| Step +1 (%) | 6.07 fail | 7.56 [6.52, 7.92] 0/8 | 7.68 [6.29, 8.41] 0/8 | 6.10 [5.36, 7.17] |
| Seam MI (bits) | 0.2844 pass | 0.1516 [0.1369, 0.1584] 8/8 | 0.3172 [0.3088, 0.3288] 8/8 | 0.0520 [0.0467, 0.0564] |
| Matching mark groups | 8.0 pass | 6.0 [5.0, 7.0] 0/8 | 7.5 [7.0, 10.0] 5/8 | 3.0 [3.0, 6.0] |
| 1234 coverage (%) | 83.87 pass | 80.83 [80.26, 81.36] 1/8 | 81.44 [80.08, 82.80] 0/8 | 83.25 [82.40, 83.97] |

## What survives

* **Last to first unit.** The amount of information the end of one word carries about the next beginning is roughly half the manuscript value in base G9 and above it with the extra step. All beat their own shuffles. The individual transitions still differ. For example, on held-out pages `s → aiin` occurs 10.22 times as often as expected from the two margins, against G9 medians 4.44 and 6.02. For `e → k` the factors are 6.91, 1.35 and 2.65. These are descriptive cells, with no separate pass criterion.
* **Marks on rings 1 and 3.** Of 21 candidate groups, 10 of 11 judged groups match on all B and 8 of 10 on the held-out pages. The number judged varies with the available contexts. G9 judges 12–13 and 11–13 on all B, 9–12 and 10–12 on the held-out pages, respectively. The extra step moves the all-B score from 1/8 passes to 7/8. It stays mixed on held-out pages. [The per-group record](marks.tsv) includes skipped cases and the reader's raw labels (`nic` denotes an empty prefix).
* **Quadrants 1234.** A seven-character stretch starting at `q` can follow the cycle in 3,331/3,945 cases overall and 1,685/2,009 on held-out pages. With the quadrant restriction lifted the counts are 3,432 and 1,737 (87.00% and 86.46%). The earlier [I525 comparison](../2026-12-15_quadrants/README.md) counted 4,088 unrestricted matches in 4,667 windows on the project reading. Here the ZL3b Currier B paragraph sample supplies 3,945 windows, all of which stay in the denominator for the cycle test. Corresponding unrestricted G9 medians are 85.79% and 86.16% overall, 85.59% and 86.38% held out. The manuscript's cycle advantage over its own shuffle median is **0.857 percentage points overall and 0.624 held out**. The second just passes at p = 0.050. One of the 39 shuffles does better. G9 with the extra step is mixed overall and fails as an arm held out. Base G9 fails as an arm in both panels.
* **Why the cycle result is weak.** Even on held-out pages a single base draw passes. Extra-step seed 52905 gains 0.893 points overall and 0.767 held out, exceeding the corresponding manuscript gains. Its held-out p is 0.075. Raw coverage depends on vocabulary, and a shuffle leaves many stretches inside a word unchanged. Passing a shuffle test more often does not establish a difference between the two mechanisms. The same paths may admit other quadrant orders. This experiment cannot identify a unique order or recover a plaintext.
* **No high-side excess** in envelope coverage, `oee` frequency or row step +1 in either panel for any text. The envelope allows even short individual pieces. A 95.76% fit by itself carries little weight. `oee` is actually rarer in the manuscript than in every glyph shuffle here. Its frequency and the I486 conditional rule for reading it answer different questions.

## Source and controls

We called [JF10R/voynich at 695b2a4](https://github.com/JF10R/voynich/tree/695b2a4eb6bd04c2026e54ae8028bcd301228eb8) directly, CPU only, with the [MIT notice](LICENSE-JF10R.txt). G9 is the slot model from experiments 16, 17 and 23. Even at β = 0 it uses the previous ending and word class (`w0_seam_logp`). At β = 0.5 it also accepts or redraws neighbours using the last and first EVA characters, with the upstream default of 12 tries. Both arms reset at each line. There is no input message or f57v reader in the simulation. The model learns from the manuscript, so reproduction shows a statistic can arise from learned structure alone.

The exp04 layout filter keeps clean EVA tokens of Currier B paragraph lines from ZL3b-n. Page indices start at zero in extraction order. Fit once with seed 2026 on 42 even-indexed pages (11,346 layout words, 12,648 training tokens in the separate `standing_stem` layer restricted to those pages). The other 41 pages supply 11,730 layout words. The full sample has 2,478 lines and 23,076 words. Layout, paragraph flags and drawing breaks are supplied. Word slots are blank. At seed 52901 both arms reproduced the unblanked-layout calls exactly. Each arm uses seeds 52901–52908, for 369,216 generated words in total. A second CPU fit reproduced every stream digest. [Versions, input and output hashes](generate_run.txt).

* Read each word as one supplied spelling under `box.sources.CANON`. Keep the supplied spaces and uncertain readings as transcribed. Count a word if any default wheel decomposition has positive count. Count literal `oee` within words per 1,000 raw EVA characters. The first two tests shuffle project glyphs inside each word, including intact bench signs and runs of i. On all B, 958 manuscript words contain a bench sign (320 cth, 530 ckh, 82 cph, 27 cfh occurrences). G9 medians are 1,008 and 972 words. Held-out counts are 510, 519.5 and 508. See [observed counts and five lifts](observed.tsv).
* For the other four tests, shuffle whole words within each uninterrupted line segment. At a drawing or line break stop pairing and restart. The first three order tests use `box.language.seam_table` and exclude pairs containing a single-glyph word. I146 reads the difference of the first unit positions modulo 17 when both are on the row. I145 uses mutual information in bits for all last/first unit cells. The single-spelling feature weights here reduce to single choices. Counts agree with the project's weighted table. I90 uses `groups` and `fit` on joined ring items with at least five contexts, counting fits ≥ 0.5. Earlier results with other alphabets and page sets have different denominators.
* I525 uses the joined segment including short words. Start at every `q` with seven raw characters available, allow a clipped last emission and a free initial state and first landing. Later destinations must advance one quadrant cyclically. All eligible windows count in the denominator. The 16,258 edges come from [shifted(15,52)](../2026-12-14_outgoing/join.py). [Forward and backward traversals](verify_run.txt) agreed on all 10,425 distinct observed windows, including unrestricted paths.
* Stream index j is 0 for the manuscript, 1–8 for base and 9–16 for extra seam in seed order. The glyph null uses Python Random(529000 + j) on even then odd pages, pooling the corresponding replicates for all B. The order null uses NumPy default_rng(952900 + 2j + h), h = 1 for held-out only and 0 otherwise. [Raw shuffle counts](nulls.tsv) combine the two nulls by replicate number for storage. Each test uses only its own null.

[Archived EVA and layouts](eva.tsv) suffice for scoring with the project environment and a C++17 compiler supporting unsigned 128-bit integers. For a fresh fit, set `G9_SOURCE` to a clean local checkout at the pinned revision in the recorded environment before running the block. The default path needs no JF10R checkout or Torch.

## Reproduction

From the repository root in the project Python environment.

```bash
set -e
cd data
D="$PWD/results/2026-12-15_g9control"
W=$(mktemp -d)
export PYTHONPATH="$PWD/../scripts" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONHASHSEED=0 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES="" PYTHONDONTWRITEBYTECODE=1
if [ -n "${G9_SOURCE:-}" ]; then
    python3 "$D/generate.py" "$G9_SOURCE" "$W" > "$W/generate_run.txt"
    python3 "$D/archive529.py" "$W"
    cmp "$W/generate_run.txt" "$D/generate_run.txt"
    cmp "$W/eva.tsv" "$D/eva.tsv"
else
    python3 "$D/archive529.py" "$W" "$D"
fi
(
    Z="$PWD/results/2026-12-13_astra"
    export PYTHONPATH="$PWD/results/2026-12-14_outgoing:$PWD/results/2026-12-14_length:$PWD/results/2026-12-14_cutstep:$PWD/results/2026-12-14_estep:$PWD/results/2026-12-14_clear:$PWD/results/2026-12-14_classes:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
    python3 "$D/prepare.py" "$W" > "$W/prepare_run.txt"
)
g++ -std=c++17 -O3 -fPIC -shared "$D/qwindow.cpp" -o "$W/qwindow.so"
for first in 0 3 6 9 12 15; do last=$((first+2)); python3 "$D/words.py" "$W" "$first" "$((last<17?last:16))"; done
for first in 0 4 8 12 16; do last=$((first+3)); python3 "$D/order.py" "$W" "$first" "$((last<17?last:16))"; done
python3 "$D/report529.py" "$W" > "$W/report_run.txt"
python3 "$D/verify529.py" "$W" > "$W/verify_run.txt"
for f in prepare_run.txt report_run.txt verify_run.txt observed.tsv nulls.tsv marks.tsv summary.tsv; do cmp "$W/$f" "$D/$f"; done
```
