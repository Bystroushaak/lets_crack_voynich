# Pre-registration Plan: `I642` — Paragraph Openers (`lines 2..N`) and Mid-Text Benched Gallows (`cXh`) as State Settings (`odstavec_nastaveni`)

**Status:** Pre-registered before any test code is written or run on even folios or `IT`.
**Theory target:** `odstavec_nastaveni` (RemoteFox, 1 Nov 2026: *"i have a suspicion that the first sign of a paragraph is actually a setting of the wheel"*; supplement: *"the bench tells you where to move the beak. and it is not 'i copy t', but 'i moved the beak to t'"*).
**Nearest prior facts (non-overlapping):**
- `E5` / `I255` (`✔`): `p`/`f` marks paragraph openings and carries across the entire **first line** of a paragraph (`13×` excess), but does not test lines `2..N` of a paragraph.
- `I252` (`✔`): benched gallows weaken the **within-word** linkage between the unit before and after the gallows (`z = 25.7`), without testing downstream cross-word/next-line state switching.
- `I241`, `I251` (`✔`/`✖`): a bench does not mark a static ring or quadrant jump on `f57v`.
- `I540`–`I546` (`⚠`/`✖`, exploratory): `I542` showed that raw `qo` excess after a bench is largely accounted for by word endings; `I540`–`I541` examined sign mix and sign repetition, not paragraph-body (`lines 2..N`) settings, causal `AFTER − BEFORE` state switching around `cXh` vs matched bare `X`, or paragraph–bench alignment.

**Disclosure of prior odd-folio exploration (strictly `ZL` odd folios only; `EVEN` folios and all `IT` pages are 100% untouched):**
- Before writing this plan, a quick exploratory read on odd folios of `ZL` Currier B (`41` pages) and odd `ZL` Currier A was inspected to choose between `odstavec_nastaveni` and `inverze_substituci`.
- On odd `ZL` Currier B, `BENCH t` (`cth`) showed an asymmetric drop in `k/(k+t)` (`BEF 0.647 -> AFT 0.525`, `-12.2 pp` on line-interior `±3w`, persisting on `-y`-matched words `-2: 0.760, -1: 0.559 -> +1: 0.520, +2: 0.519` and next-minus-previous line `-4.7 pp` vs bare `t` `+3.3 pp`) and a drop in `sh-` (`9.5% -> 1.8%` at `+1`, `4.7%` at `+2`), whereas odd Currier A was flat (`0.482/0.440/0.488 -> 0.507/0.534/0.508`). On paragraph bodies (`lines 2..N`), within-page opener contrasts showed only a small descriptive hint (`op=p` `k/kt +0.033` in `19/28` pages, `op=t` `-0.045` in `8/23` pages).
- Therefore, **all confirmatory verdicts on `Currier B` bench switching and `cth` rely primarily on the untouched `EVEN` folios holdout (`even_B` in both `ZL` and `IT`)**, with `ODD` and `FULL` reported transparently alongside for full sample power and completeness.

---

## 1. Research Questions (One Coherent Theory, Three Linked Tests)

Does the manuscript show measurable **downstream state setting** matching RemoteFox's `odstavec_nastaveni` hypothesis across six primary surface channels (`k/(k+t)`, `qo-`, `sh-`, `ch-`, `-dy`, `-aiin`) and vocabulary similarity?

1. **Part 1 — Paragraph Opener → Body (`lines 2..N`, `PARAGRAPH_SETTING`):**
   - Strictly excluding the first line (`line 0`, already covered by `E5`/`I255`), do paragraphs on the **same page** (`>= 2` lines, `>= 5` body words) starting with different first gallows (`GALLOWS4 = {p, f, t, k}`) or general first units (`OPENER6 = {p, f, t, k, o, OTHER}`) differ systematically on **lines `2..N`**?
   - Evaluated on **Currier B** (`FULL`, plus `ODD`/`EVEN` split) and **Currier A** (`FULL`) in both `ZL` and `IT`.
   - Note: `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication).

2. **Part 2 — Mid-Text Benched Gallows (`cph, cfh, cth, ckh`) → Causal Downstream Switch (`BENCH_SWITCH`):**
   - On interior lines (`li >= 1`, excluding line 0 to avoid paragraph-initial `p/f` confounding), does a word containing a benched gallows `cXh` (`X in {k, t, p, f}`) induce a **time-asymmetric downstream shift** (`AFTER − BEFORE`) that exceeds both:
     - **within-page label shuffling** across benched gallows (`LABEL_SHUF`),
     - **exact page + ending (`-y`/`-dy`/`-n`/`-l`/`-r`/`other`) + line-position-quartile matched bare gallows `BARE X`** (`BARE_MATCHED`), and
     - **paragraph time reversal** (`TIME_REV`, random per-paragraph forward/backward orientation flip)?
   - Three pre-registered windows (avoiding single-lag cherry-picking):
     - **`W_3W`:** words `+1, +2, +3` minus words `-3, -2, -1` within the same paragraph (word stream), restricted to occurrences on `li >= 1` and line-interior `1 <= wi <= len(line) - 2`.
     - **`W_LAG2`:** strictly `lag +2` minus `lag -2` within the same paragraph (skips immediate `±1` word seam completely).
     - **`W_LINE`:** entire next line (`li + 1`) minus entire previous line (`li - 1`) within the same paragraph (eliminates within-line position drift `I96` and word-to-word seam).
   - **Pre-registered specific confirmatory test (`CTH_CONFIRMATORY` on untouched `EVEN` folios of Currier B in both `ZL` and `IT`):**
     - `delta_kt_cth = k/(k+t)[AFTER] - k/(k+t)[BEFORE]` (more negative than nulls) and `delta_sh_cth = sh[AFTER] - sh[BEFORE]` (more negative than nulls), plus `delta_kt_diff = delta_kt(ckh) - delta_kt(cth)` (more positive than nulls), tested across `W_3W`, `W_LAG2`, and `W_LINE`.
   - **Pre-registered general 4-gallows switch test (`BENCH_4G_SWITCH` on `EVEN`, `ODD`, `FULL` Currier B and `FULL` Currier A in `ZL` and `IT`):**
     - `S_4G`: sum across `X in {k, t, p, f}` (weighted by occurrence count) of the L2 norm of the 6-channel `AFTER − BEFORE` shift vector `v_X - v_mean` (measures whether *which* gallows sits in the bench steers the downstream 6-channel profile differently, beyond a shared bench effect).

3. **Part 3 — Unified Operation Check (`PARA_BENCH_ALIGN`):**
   - RemoteFox's supplement states that a paragraph opener and a mid-text bench perform the **same** setting operation (`move the beak to X`).
   - Across `X in {p, f, t, k}` (or `{p, t, k}` where `cfh` count `< 10`) and the 6 channels, compute the cosine similarity `cos_align` between:
     - the within-page paragraph-body (`lines 2..N`) centered shift matrix `P[X, c]` (opener `X` minus page mean), and
     - the bench `AFTER − BEFORE` centered shift matrix `B[X, c]` (`W_3W` and `W_LINE`).
   - Tested against `200×` permutation of the 4 gallows labels (`{p, f, t, k}` — `24` exact permutations! Wait: `4! = 24` is too small for `196/200`, so we test `cos_align` against `200×` `WITHIN_PAGE_PARA_SHUF` holding `B` fixed AND `200×` `LABEL_SHUF` holding `P` fixed!).

---

## 2. Exact Definitions, Features, and Data Loading

- **Data source:** Directly calls `box.sources.pages(reading="zl", language="B")` and `"A"`, plus `reading="it"` for both languages (`kind="P"` paragraph text). Zero manual file parsing.
- **Odd / Even folio split:** Folio number parsed from `page.name` (`re.search(r"(\d+)", page.name)`): `odd` if `num % 2 == 1`, `even` if `num % 2 == 0`.
- **Paragraph opener class:** First canonical unit (`first_units(pa[0][0])[0]`) of the first word of line 0 of paragraph `pa`:
  - `GALLOWS4`: `p`, `f`, `t`, `k` (paragraphs starting with other units excluded from `GALLOWS4`, included in `OPENER6` as `o` or `OTHER`).
- **Bench vs. bare gallows classification on word `w = wd.written`:**
  - `BENCH X` (`X in {k, t, p, f}`): contains substring `f"c{X}h"` (canonical EVA benched gallows). If a rare word contains two distinct benched gallows, excluded from single-`X` assignment.
  - `BARE X` (`X in {k, t, p, f}`): contains `X`, contains NO `c{g}h` for any `g in {k, t, p, f}`, and contains NO other gallows `g != X` (strictly single-gallows word so bare `k` is never contaminated by `t`).
- **Ending stratum for exact matching:** 6 canonical ending classes of `wd.written`: `-dy`, `-y` (not `-dy`), `-aiin`/`-ain`/`-iin`/`-in`, `-ol`/`-al`/`-l`, `-or`/`-ar`/`-r`, `OTHER`.
- **Line-position quartile:** `q = min(3, int(4 * wi / max(1, len(line))))`.
- **6 Surface Word Channels (binary per word `w`, computed identically on all parts):**
  1. `kt_k`: indicator `('k' in w)` vs `kt_t`: `('t' in w)` → ratio `k / (k + t)` on words containing `k` or `t`.
  2. `qo`: `w.startswith("qo")`.
  3. `sh`: `w.startswith("sh")`.
  4. `ch`: `w.startswith("ch")`.
  5. `dy`: `w.endswith("dy")`.
  6. `aiin`: `w.endswith("aiin") or w.endswith("ain")`.
- **Additional Part 1 vocabulary metric (`SAME_VS_DIFF_COS`):**
  - On each page with `>= 2` eligible paragraphs (`>= 2` lines, `>= 5` body words) having at least one same-opener pair and one different-opener pair, compute the mean within-page cosine similarity of body (`lines 2..N`) word-type frequency vectors (TF vectors over words appearing `>= 2` times in the corpus) for same-opener pairs minus different-opener pairs (`Δ_cos_vocab`).
- **Additional Part 1 6-channel separation metric (`S_PARA_6CH`):**
  - On each page with `>= 2` distinct opener classes among eligible paragraphs, compute the within-page centered 6-channel residual of each paragraph (`r_pa = feat(pa) - feat(page_mean)`), aggregate weighted mean residual `mu_g` per opener class `g`, and compute `S_PARA_6CH = sum_g (n_g / N) * ||mu_g||_2^2` (exact weighted between-class within-page variance across the 6 standardized channels).
  - Also report `delta_pf_body` (within-page excess of `p`/`f` in `lines 2..N` for `p/f`-opened paragraphs minus `t/k`-opened paragraphs) to test whether `I255` leaks past line 0.

---

## 3. Null Models (`200` Draws Each, Seed `20261221`)

1. **Part 1 — `WITHIN_PAGE_PARA_SHUF` (`200×`):**
   - On every page independently, randomly permute the opener labels among the eligible paragraphs of that page (keeping all paragraph bodies `lines 2..N` completely intact). Preserves page, hand, section, folio register (`I112`), paragraph lengths, and exact opener counts per page.
2. **Part 2 — Three complementary nulls (`200×` each):**
   - **`LABEL_SHUF`:** Within each `(page, ending_class, pos_quartile)` stratum (falling back to `(page, ending_y_binary)` only if a stratum has `< 2` bench occurrences, recording fallback fraction), permute the bench gallows labels `{k, t, p, f}` among bench occurrences. Tests whether *which* gallows sits in the bench matters.
   - **`BARE_MATCHED`:** For each `BENCH X` occurrence, draw 1 matching `BARE X` occurrence from the same `(page, ending_class, pos_quartile)` stratum (with exact fallback hierarchy recorded: `(page, ending_y_binary, pos_quartile)` → `(page, ending_y_binary)` → `(page)` → same-language corpus same `(ending_class, pos_quartile)`), repeated `200×`. Tests whether `BENCH X` produces a stronger `AFTER − BEFORE` shift than ordinary `BARE X` at the exact same position and ending.
   - **`TIME_REV`:** For each paragraph independently, flip the word/line order backwards with probability `0.5` (`200×`), recomputing `AFTER − BEFORE` on the exact same bench positions (so symmetric clusters have mean `0`, while directional causal state switches stand out). Note: on `W_3W` and `W_LAG2`, line-position drift (`I96`) is also time-asymmetric, which is why **`BARE_MATCHED` and `W_LINE` (next vs prev line) are co-required**!
3. **Part 3 — `ALIGN_NULL` (`200×` each):**
   - Compare real `cos_align(P, B)` against `200×` `WITHIN_PAGE_PARA_SHUF` (shuffling `P` while holding `B` fixed) AND `200×` `LABEL_SHUF` (shuffling `B` while holding `P` fixed).

---

## 4. Calibrated Exact Real-Density Planted Controls (Pre-registered Power Gate)

Every test cell is paired with two exact real-skeleton planted controls on `ZL_B` (`FULL` & `EVEN`) and `ZL_A` (`FULL`):
- **Part 1 (`PLANT_PARA_100` & `PLANT_PARA_50`):**
  - Keeps every real page, paragraph, line, and opener label intact; regenerates body (`lines 2..N`) words by resampling real same-page words with a gentle per-opener state tilt:
    - `p`: raises `dy` words by `+10 pp` (`+5 pp` in `PLANT_50`);
    - `f`: raises `aiin` words by `+10 pp` (`+5 pp`);
    - `t`: lowers `k/(k+t)` by `-10 pp` (`-5 pp`);
    - `k`: raises `k/(k+t)` by `+10 pp` (`+5 pp`).
- **Part 2 (`PLANT_BENCH_100` & `PLANT_BENCH_50`):**
  - Keeps every real page, paragraph, line, and exact `BENCH cXh` position intact; starting immediately AFTER each `BENCH X` occurrence, tilts the downstream `k/(k+t)` and `sh` word choices for the next `6` words (crossing into the next line when near line end, stopping at paragraph end or the next bench):
    - after `cth`: `k/(k+t)` shifted `-15 pp` and `sh` shifted `-5 pp` (`-7.5 pp` / `-2.5 pp` in `PLANT_50`);
    - after `ckh`: `k/(k+t)` shifted `+15 pp` (`+7.5 pp`);
    - after `cph`: `dy` shifted `+15 pp` (`+7.5 pp`);
    - after `cfh`: `aiin` shifted `+15 pp` (`+7.5 pp`).
- **Part 3 (`PLANT_ALIGN_100` & `PLANT_ALIGN_50`):**
  - Applies the **same** `{p -> +dy, f -> +aiin, t -> -k/kt, k -> +k/kt}` tilt to BOTH paragraph bodies (`lines 2..N`) and post-bench downstream windows (`6` words).

**Evaluability gate:** A cell/metric is **evaluable** only if `PLANT_100` beats `>= 196/200` (`p <= 0.025`) on every primary null for that cell. Non-passing control cells are explicitly marked `not evaluable`. `PLANT_50` is reported transparently to quantify sparse-signal power.

---

## 5. Pre-registered Pass Criteria & Verdict Map

- **Part 1 (`H_para_body`):** Passes on a corpus (`Currier B` or `Currier A`) if an evaluable primary metric (`S_PARA_6CH` on `GALLOWS4` or `OPENER6`, or `SAME_VS_DIFF_COS`) clears `>= 196/200` against `WITHIN_PAGE_PARA_SHUF` in **both `ZL` and `IT`**.
- **Part 2 (`H_bench_switch`):**
  - **Confirmatory `CTH_CONFIRMATORY` on untouched `EVEN` Currier B:** Passes if `delta_kt_cth` (or `delta_kt_diff = delta_kt(ckh) - delta_kt(cth)`, or `delta_sh_cth`) on an evaluable window (`W_3W`, `W_LAG2`, or `W_LINE`) clears `>= 196/200` against **ALL evaluable nulls (`LABEL_SHUF`, `BARE_MATCHED`, `TIME_REV`)** in **both `ZL` and `IT`** on `EVEN` folios.
  - **General `BENCH_4G_SWITCH`:** Passes on `EVEN_B`, `FULL_B`, or `FULL_A` if an evaluable `S_4G` window clears `>= 196/200` against `LABEL_SHUF`, `BARE_MATCHED`, and `TIME_REV` in **both `ZL` and `IT`**.
- **Part 3 (`H_para_bench_align`):** Passes if evaluable `cos_align` clears `>= 196/200` against BOTH `WITHIN_PAGE_PARA_SHUF` and `LABEL_SHUF` in **both `ZL` and `IT`**.
- **Overall Verdict Mapping:**
  - `holds` (`✔`): Part 1 AND Part 2 (confirmatory `EVEN` + `FULL`) AND Part 3 pass.
  - `partly` (`⚠`): Any one of Part 1, Part 2 (confirmatory `EVEN` or `FULL_A`), or Part 3 passes cleanly across both `ZL` and `IT` (or a clear genuine subset passes while the rest fails), OR key primary cells are `not evaluable`.
  - `no` (`✖`): Primary controls pass (`evaluable`), and `0` primary hypotheses pass in both `ZL` and `IT` (specifically: `0` Part 1 body metrics pass, `0` confirmatory `EVEN` Part 2 switch metrics pass all nulls, and `0` Part 3 alignment metrics pass).

---

## 6. Startup Sanity Checks & Deliverables

Before running nulls, the script must assert 100% pass on:
1. **Paragraph-line separation check:** Zero `line 0` words enter Part 1 (`lines 2..N`) or Part 2 (`li >= 1`) targets; verify `I255` anchor on `line 0` vs `lines 2..N` (`p/f` rate ratio `> 5×`).
2. **Stratum & null invariance check:** `WITHIN_PAGE_PARA_SHUF` preserves exact page opener counts; `LABEL_SHUF` preserves exact per-page bench counts; `BARE_MATCHED` logs exact stratum match vs fallback rates; `TIME_REV` flips paragraph order cleanly without changing word multiset.
3. **Metric exactness check:** Vectorized/batch metric calculators match independent naive scalar reference loops on `200` random draws with `max_diff < 1e-12`.

**Deliverables:**
- `paragraph_bench_settings.py` (standalone, deterministic seed `20261221`, using `box.sources.pages` and `box.sources.wheel.glyphs`).
- `para_body_results.tsv` (Part 1 results + controls).
- `bench_switch_results.tsv` (Part 2 results + controls across `EVEN`, `ODD`, `FULL` Currier B & `FULL` Currier A).
- `para_bench_align_results.tsv` (Part 3 alignment + controls).
- `bench_lag_profiles.tsv` (detailed `lag -4..+4` and `prev/next line` profiles for `ckh, cth, cph, cfh` vs `BARE` on `ODD` & `EVEN` Currier B and `FULL` Currier A, in `ZL` & `IT`).
- `paragraph_bench_profiles.svg` (static human-readable diagram showing the `ODD` vs `EVEN` `cXh` profiles, paragraph body profiles, and physical `{p, f, t, k}` placement on `f57v` Ring 2).
- `README.md` (with canonical 16-key TOML header), `docs/fakta/fakta.toml` (`I642`), `CHANGELOG.md`, and `remotefox/astra/machines.toml`.

---

## 7. Scope & Honest Limits (Pre-registered)

- Tests measurable shifts in 6 surface word-feature channels (`k/(k+t)`, `qo-`, `sh-`, `ch-`, `-dy`, `-aiin`) and word-type cosine similarity on paragraph bodies (`lines 2..N`) and around mid-text benched gallows (`±3` words, `±2` lag, `±1` line).
- Does **not** re-test the established `line 0` `p/f` phenomenon (`E5`/`I255`), within-word bench interruption (`I252`), or static quadrant jumping (`I241`/`I251`).
- Cannot rule out a cipher setting that produces an exact frequency-preserving permutation of words with zero signature in the 6 surface axes or within-page vocabulary overlap.
