# Path A — Local Control Audit, Parsing Sensitivity & 20-Folio Yale IIIF Check Sheet (`2026-12-21`)

> **Status:** **`22 / 22` COMPLETE (`2026-12-21`).** All 20 original target folios + 2 unbiased median Hand 1 controls verified on real parchment scans via **https://collections.library.yale.edu** (Mirador viewer). 100% local, zero Colab CCUs spent. Backing JSONs: `path_a_local_audit_out.json` (`106.24s`), `path_a_normalized_controls_out.json` (`164.93s`).
> **Summary across 22 scans:** (1) `I534` headroom flourishes are physically real on Hand 3 (`f113r, f105v, f114r, f113v, f111r, f58r`) and quantitative vs. Hand 1 (`f49r, f88r` median + `f22r, f9v` top-biased); (2) `I576` bench-gallows (`cXh`) are distinct bridged arch structures (`f80r, f108v, f111r, f76v`), stroke order `UNCLEAR` at web zoom; (3) `<->` drawing breaks **must** be hard breaks (`f75r, f9v, f33v, f76v, f34r, f26r, f93r` — 7/7 split across real illustrations); (4) `,` gaps are consistently tighter than `.` spaces (`f84r, f33v, f58r, f113v, f34r, f26r, f111v, f76r, f1r`), confirming both split- and merge-comma runs are mandatory; (5) `d-/s-/y-` line openers (`f58r, f1r, f93r`) are plain body-height script, NOT decorated drop-caps.

---

## 1. Control-Edition Preprocessing, Lineation & Source Audit (`16` local texts)

| Edition (`data/period/`) | `med` w/ln | `3–18` w/ln% | `comb/1k` | `heb_gm` | `split%` | Audit Note |
|---|---:|---:|---:|---:|---:|---|
| `hebrew_maimonides_mishneh_torah_madda_astronomy.txt` | **61.0** | **1.4%** | 0.00 | 0 | 1.3% | Long-paragraph prose (Sefaria Torat Emet 363) — NOT lineated! |
| `hebrew_maimonides_guide_ibn_tibbon.txt` | **75.0** | **10.0%** | 0.00 | **11,971** | 1.3% | Heavy geresh/gershayim/maqaf (`11,971` hits!) |
| `hebrew_ibn_ezra_torah.txt` | 13.0 | 62.4% | 0.00 | 792 | 1.2% | Lineated commentary (`1,929` real lines `3–20` w) |
| `turkish_dede_korkut_dresden.txt` | **5.0** | **79.1%** | 0.00 | 0 | 0.7% | **Real manuscript line breaks kept** (`MANIFEST_mediterranean.md`) |
| `turkish_yunus_emre_ilahiler.txt` | 6.0 | **96.9%** | 0.00 | 0 | 2.1% | Verse lines |
| `arabic_ibn_baytar_jami.txt` | 4.0 (`p90=357`) | **12.0%** | 0.00 | 0 | 0.0% | OpenITI human-corrected prose (`JK009278`) — mixed headings + long blocks |
| `persian_ibn_ilyas_kifaya_mansuri.txt` | **51.0** | **8.7%** | 0.00 | 0 | 0.0% | OpenITI OCR (`AOCP20251117026`); unstripped catalog header lines |
| `occitan_vertutz_de_las_herbas_chantilly_verse.txt` | 6.0 | **96.8%** | 0.00 | 0 | **4.7%** | 15th-c. octosyllabic **verse herbal** (elision apostrophes split `4.7%`) |
| `castilian_verse_cirugia_rimada_cobos.txt` | 7.0 | **99.8%** | 0.00 | 0 | 0.1% | Rhymed medieval surgery manual |
| `castilian_verse_cantar_mio_cid.txt` | 8.0 | **99.9%** | 0.00 | 0 | 0.1% | Verse epic |
| `latin_macer_floridus.txt` | 6.0 | **96.8%** | 0.00 | 0 | 0.1% | Hexameter herbal (19th-c. classicized spelling) |
| `latin_alphita.txt` | 1.5 (`p90=808`) | **2.1%** | 0.00 | 0 | 0.2% | Dictionary entries (SISMEL TEI) — NOT lineated |
| `enhg_25_farbrezepte_fur_garne.txt` | 5.0 | **93.0%** | **39.18** | 0 | 1.2% | Heavy combining diacritics (superscript umlauts/vowels) |
| `enhg_krauterbuch_rezeptsammlung.txt` | 8.0 | **96.4%** | **32.60** | 0 | 1.9% | Heavy combining diacritics; recipe lines |
| `venetian_quartine_sec_xv.txt` | 6.0 | **99.6%** | 0.00 | 0 | 0.0% | 15th-c. quatrains |
| `tamil_tirukkural.txt` | 3.0 | **94.2%** | 0.00 | 0 | 0.0% | Short verse couplets |

*(All `bidi_cf_controls = 0`, `html_tag_hits = 0`, `arabic_tatweel = 0`, `replacement_chars = 0`.)*

---

## 2. Voynich `,` (Uncertain Space) & `<->` (Drawing Break) Sensitivity Test

| Variant (`n_perms=400`) | `tok` | `cM` | `dS` | `wrap_w0` | `stripped` | `skip_pos0` | `len L1` (z) | `L1 Δe1` | `Pref%` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `ZL_B` baseline (split `,`, join `<->`) | 23,076 | 0 | 214 | +0.61 | -0.39 | **-0.04** | **+15.94** | +0.74 | 45.6% |
| `ZL_B` merge `,`, join `<->` | 21,443 | 1,634 | 214 | -1.17 | -0.65 | **-0.61** | **+12.31** | +0.84 | 42.6% |
| `ZL_B` split `,`, split `<->` | 23,076 | 0 | 214 | +0.06 | -0.62 | **-0.35** | **+15.75** | +0.75 | 45.7% |
| `ZL_B` **both strict** (merge `,`, split `<->`) | 21,443 | 1,634 | 214 | -1.64 | -1.00 | **-0.89** | **+12.12** | +0.86 | 42.7% |
| `IT_B` baseline (split `<->` off) | 22,795 | 0 | 213 | +1.15 | +0.59 | **-0.86** | **+16.05** | +0.72 | 44.0% |
| `IT_B` split `<->` (`IT` has `0` commas) | 22,795 | 0 | 213 | +0.81 | +0.43 | **-1.17** | **+16.05** | +0.75 | 44.1% |
| `ZL_A` baseline | 11,231 | 0 | 522 | +1.55 | **+2.69** | -0.46 | +6.92 | +1.45 | 40.5% |
| `ZL_A` merge `,`, join `<->` | 10,424 | 809 | 522 | +0.06 | +1.59 | +0.04 | +5.30 | +1.16 | 31.2% |
| `ZL_A` split `,`, split `<->` | 11,231 | 0 | 522 | -0.22 | +1.96 | -1.17 | +6.79 | +1.50 | 40.4% |
| `ZL_A` **both strict** | 10,424 | 809 | 522 | -1.38 | **+0.97** | -0.76 | +5.14 | +1.20 | 30.5% |
| `IT_A` baseline | 11,081 | 0 | 556 | +1.22 | **+2.36** | -0.42 | +6.26 | +1.48 | 34.2% |
| `IT_A` split `<->` | 11,081 | 0 | 556 | -1.02 | **+1.07** | -1.38 | +5.92 | +1.63 | 33.8% |

- **What survived:** Currier B's self-contained lines (`skip_pos0 = -0.04` to `-1.17`) and strong word-length clustering (`+12.12σ` to `+16.05σ` under this `≤ median` split, slightly smaller than `semitic_agglut`'s extreme-tail `≤3 vs ≥6` split `+22.05/+20.48`, still massive across every variant!).
- **Major self-correction on Currier A:** Simply treating `<->` drawing breaks as real line breaks drops Currier A's unmasked cross-line MI from `+2.69 / +2.36` down to **`+1.96 / +1.07`** — and merging uncertain commas on `ZL_A` collapses it to **`+0.97`** (`Pref%` also drops `40.5% → 30.5%`)! **Do NOT claim Currier A cross-line unmasking as established until the IIIF check below settles `<->` and `,` spacing.**

---

## 3. Genuine-Newline Lineated Genres (No Fake `line_len=9` Chunking!)

| Corpus (real newlines, `3–20` w/line) | Lines (`med`) | `wrap_w0` | `stripped` | `skip_pos0` | `len L1` (z) | `len L2` (z) | `L1 Δe1` | `Pref%` | `End%` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `Hebrew_Guide_IbnTibbon_real` (no marks) | 162 (13.0) | -0.81 | -0.30 | -0.10 | +2.10 | -1.07 | +0.04 | 37.4% | 62.4% |
| `Hebrew_IbnEzra_Torah_real` (no marks) | 1,929 (10.0) | -0.09 | -0.59 | +1.00 | **+7.27** | +4.17 | +1.09 | **69.0%** | 29.9% |
| `Turkish_DedeKorkut_REAL_MS_LINES` | 2,572 (5.0) | **+11.34** | +10.93 | **+2.90** | -2.22 | -3.94 | +0.05 | 13.7% | 44.8% |
| `Turkish_YunusEmre_Verse_real` | 892 (6.0) | +3.20 | +2.71 | +1.78 | +0.57 | -0.80 | +0.06 | 13.4% | 80.0% |
| `Occitan_VertutzHerbas_Verse_real` | 1,172 (6.0) | **-0.40** | -0.40 | **-0.48** | -4.83 | -2.10 | -0.98 | 74.1% | 25.9% |
| `Castilian_CirugiaRimada_Verse_real` | 2,778 (7.0) | **+0.15** | +0.15 | **+0.30** | -11.31 | -5.33 | -0.69 | 33.7% | 65.4% |
| `Castilian_CantarCid_Verse_real` | 2,575 (8.0) | **-0.42** | -0.42 | **+0.32** | -12.22 | +4.48 | -0.45 | 74.1% | 25.9% |
| `Latin_MacerFloridus_Hexameter_real` | 2,271 (6.0) | +1.69 | +1.48 | **-0.74** | -3.76 | +1.34 | +0.03 | 10.0% | 90.0% |
| `ENHG_Krauterbuch_Recipes_real` | 2,448 (7.0) | **+13.66** | +13.66 | **+5.82** | **-15.25** | -1.46 | -0.70 | 34.1% | 64.9% |
| `Venetian_Quartine_Verse_real` | 669 (6.0) | **+0.00** | +0.00 | **+0.00** | -7.09 | +1.58 | -1.62 | 86.4% | 13.6% |
| `Tamil_Tirukkural_Verse_real` | 2,655 (4.0) | **-0.02** | -0.02 | **-0.91** | -4.29 | -7.56 | +0.09 | 8.3% | 58.3% |

*(Skipped `<40` lines in `3–20` w band: `Hebrew_Maimonides_Astro` [`17` lines], `Latin_Alphita` [`1` line].)*

- **Major second self-correction:** Near-zero cross-line wrap MI (`skip_pos0 ≈ 0`) is **NOT** unique to Voynich B — **medieval verse herbals, rhymed surgery, hexameters, quatrains, couplets, and Hebrew commentary lines ALL hit `skip_pos0 ≈ -0.9` to `+1.0`!**
- **What STILL separates Voynich B from every real-line text tested:** `len L1` clustering (**`+12.12` to `+16.05σ`** even strictly merging `,` and splitting `<->`, vs. **`-15.25` to `+0.57`** for all verse/recipe genres and **`+7.27`** for `Hebrew_IbnEzra`, which puts **`69.0%`** of `edit=1` at prefixes vs. Voynich B's **`42.6–45.7%`**).

---

## 4. 20-Folio Yale Beinecke MS 408 IIIF Check Sheet

Open https://collections.library.yale.edu/catalog/2002046 and record `[ ] PASS` / `[ ] FAIL` / `[ ] UNCLEAR` per row.

| # | Folio | Target Check | `H`/`L`/`I` | Sample Line | `ZL3b-n` Excerpt | What to Verify in Ink | Result |
|---:|---|---|---:|---|---|---|---|
| 1 | `f113r` | `I534_H3_headroom` | 3/B/S | `f113r.1` | `<%>pches@186;chy.ypcheedy.fchdy.chetar...` | `p/f` vs `k/t` ascender height above top line vs body | `[x] PASS` *(physical headroom real: words 1–3 & 5 show tall ornate/looped `p`/`f`-type gallows rising into open margin; body lines `f113r.2–3` tighter & plain; note `f113r.4` P2 top also rises into paragraph gap)* |
| 2 | `f105v` | `I534_H3_headroom` | 3/B/S | `f105v.1` | `<%>polairy.oair.olpcheey.ykaiin.olpchedy...` | Same — check free margin directly above `p/f` | `[x] PASS` *(`f105v.1` puts 3 sweeping looped `p` gallows in top margin; `f105v.5` P2 opener puts 3+ looped `p` into open gap; body `f105v.2–4` compact plain `k/t`)* |
| 3 | `f114r` | `I534_H3_headroom` | 3/B/S | `f114r.1` | `<%>tchedol.dairor.pcheos.ytaiin.otody...` | Top line starts `t`, body compares `p` vs `t` height | `[x] PASS` *(`f114r.1` opens plain `t` + ornate mid-line `p`; `f114r.4` P2 opener + P3 top both sprout ornate `f`/`p` into paragraph gaps; body lines compact plain `k/t`)* |
| 4 | `f113v` | `I534_H3_headroom` | 3/B/S | `f113v.1` | `<%>folorarom.otchey.qotar.air.otair...` | Top `f` flourish + `chey,k` comma spacing | `[x] PASS (headroom) + , tight` *(`f113v.1` & `f113v.4` P2 top show ornate `f`/`p` rising into open space; `chey,keeoy` gap is nearly touching vs wide `.` spaces)* |
| 5 | `f22r` | `I534_H1_control` | 1/A/H | `f22r.1` | `<%>pol.olshy.fcholy.shol.dpchy.oty...` | Negative control: Hand 1 margin vs `p/f` and `k/t` | `[x] CAVEAT (selection bias)` *(top-sorted by `p_f_top`, NOT random H1: visually shows huge `p/f` flourishes on `f22r.1` & `f22r.4` P2 top vs compact body lines — proving H1 CAN draw them; add 2 random H1 pages before claiming H1 is visually flat!)* |
| 6 | `f9v` | `I534_H1_control` | 1/A/H | `f9v.1` | `<%>fochor.oporody.opy.shor.daiin...` | Negative control: Hand 1 top-line `f`/`p` | `[x] CAVEAT (selection bias) + <-> split` *(same `p_f_top` bias: `f9v.1` & `f9v.5` show dramatic tall `f/p` sweeps into open headroom vs compact body lines; flower cleanly fractures lines 5–9 into isolated pockets)* |
| 7 | `f80r` | `I576_e_cXh_vs_Xch` | 2/B/B | `f80r.15` | `qokedy.qokeedy.checkhy.olchedy.qokain...` | `20:2` `ecXh:eXch` — ink bridge / pen lift in `ckh` | `[x] PASS (layout) / UNCLEAR (stroke order)` *(note `f80r.1–3` are nymph labels; `ckh`/bench-gallows clusters appear as tight, bridged arched structures distinct from separate `X+ch`, though microscopic pen-lift order is unresolved at web zoom)* |
| 8 | `f76v` | `I576_e_cXh_vs_Xch` | 2/B/B | `f76v.4` | `salkeey.sor.shecthy.daiin.okor.chpchedy...` | `11:1` — compare `ecth` ink join vs `<->` break | `[x] PASS (bridged shape) / FAIL (do NOT join <->)` *(tub figure literally cuts lines 1–5 into left block + narrow right strip; `shecthy`/`chpchedy`/`{cp}chy` show bridged arch+gallows units)* |
| 9 | `f108v` | `I576_e_cXh_vs_Xch` | 3/B/S | `f108v.2` | `daiin.shal.qokedy.qoee[ch:?]y.okain...` | `12:0` — inspect `checkhy` crossbar continuity | `[x] PASS (layout) / UNCLEAR (stroke order)` *(top right: `checkhy` shows smooth arched `ch` plume sweeping across two-legged `k` into `y` as one bridged structure; pen-lift order unresolved at web zoom)* |
| 10 | `f111r` | `I576_e_cXh_vs_Xch` | 3/B/S | `f111r.1` | `<%>kcholchdar.shar.aiip.chepchedy...` | `10:2` — inspect `ecph` vs `epch` glyph joins | `[x] PASS (layout) / UNCLEAR (stroke order)` *(`chepchedy`/`chcthy`/`chckhy` show continuous bridged `ch` arch over gallows stems; pen-lift order unresolved at web zoom; bonus: P2 top under short P1 tail rises with 3 ornate tall gallows — Hand 3 `I534` in real ink!)* |
| 11 | `f75r` | `B_draw_break` | 2/B/B | `f75r.1` | `<%>kchedykary<->okeey.qokar.shyk,chedy...` | `33` `<->` breaks — do words restart or continue across nymph? | `[x] FAIL (do NOT join)` *(`f75r.1` splits 1 tall word left of canopy from `okeey.qokar...` far right; central green stream creates 3 distinct zones incl. enclosed blue-rimmed bubble — confirms `<->` MUST be a hard break!)* |
| 12 | `f33v` | `B_draw_break` | 2/B/H | `f33v.1` | `<%>tar,ar.daiin<->ydain.cthey.dols<->sheky...` | `21` `<->` breaks across plant stem; inspect `tar,ar` | `[x] FAIL (do NOT join <->) + , too tight` *(2 giant flowers + twin stems cut lines 1–6 into 3 pockets + tiny sub-pocket; `tar,ar` on line 1 has virtually NO visible break vs wide `.` space before `daiin`!)* |
| 13 | `f34r` | `B_draw_break` | 2/B/H | `f34r.1` | `<%>pcheoepchy.olar.yl<->yfody.okedody...` | `20` `<->` breaks — gap width & line continuation | `[x] FAIL (do NOT join <->) + , tight` *(two spiky flowers + stems split lines 1–9 into 2→3→4 distinct pockets; narrow `,` gaps sit 1–2 pen widths apart vs wide `.` spaces)* |
| 14 | `f26r` | `B_draw_break` | 2/B/H | `f26r.1` | `<%>psheoky.odaiir.qoy<->ofshod.chypchey...` | `19` `<->` breaks — stem-wrap vs fresh phrase | `[x] FAIL (do NOT join <->) + , tight` *(twin blue-budded stems split lines 1–5 into 3 separate pockets incl. tapering V-pocket; `chofo,che{ph}dy` gap minimal vs wide `.` spaces)* |
| 15 | `f111v` | `B_comma_spacing` | 3/B/S | `f111v.1` | `<%>koshey.qokal.chckheal.opcheodair...` | `46` `,` gaps — true spaces vs intraword pen lifts? | `[x] UNCLEAR (, tighter than .)` *(`okeal,shedy`, `qokedam,chy`, `alo,lshedy` sit noticeably tighter / nearly touching compared to generous `.` word gaps)* |
| 16 | `f76r` | `B_comma_spacing` | 2/B/T | `f76r.1` | `<%>potchokor.chcfhdy.opshdy.qolp...` | `45` `,` gaps — compare pixel widths vs `.` spaces | `[x] UNCLEAR (, tighter) + top-line p flourish` *(huge double-looped `potchokor` `p` rises into top margin; `as,y`, `ol,chedy`, `or,or` sit closer than flanking `.` spaces)* |
| 17 | `f84r` | `B_comma_spacing` | 2/B/B | `f84r.14` | `tol.or,sheey.chckhdy.schckhy.dal.y,shedy...` | `42` `,` gaps — `or,sheey` & `y,shedy` (`len_short_vs_long`!) | `[x] UNCLEAR (genuinely ambiguous)` *(`f84r.1–12` are top-pool nymph labels, so `f84r.14` is line 2 below the top green pool; `or,sheey`, `y,shedy`, and `or,oly` show visibly tighter gaps than wide `.` spaces, esp. `y,shedy` — keep BOTH split-comma & merge-comma variants!)* |
| 18 | `f58r` | `A_pos0_dsy_openers` | 3/A/S | `f58r.1` | `<%>kor,cholfy.shofchy...` *(check body line-starts)* | Margin alignment/sizing of `d-/s-/y-` line openers | `[x] PASS (plain script) + ragged left` *(`dshodal`, `ykechod`, `dshor` on lines 2–4 are ordinary-height glyphs, NOT decorated drop-caps; line 4 `dshor` juts ~2 chars left into margin; `kor,cholfy` gap on line 1 is tighter than `.` spaces; P2 top under second star also shows tall gallows!)* |
| 19 | `f1r` | `A_pos0_dsy_openers` | 1/A/T | `f1r.1` | `<%>fachys.ykal...` *(check body line-starts)* | Same — check Hand 1 `d-/s-/y-` opener strokes | `[x] PASS (plain s- openers) + , tight` *(`f1r.2–5` open with plain body-height `s-` aligned on left margin, vs red initials below; `or,y`, `sair,y`, `cthar,dan` sit tighter than `.` spaces)* |
| 20 | `f93r` | `A_pos0_dsy_openers` | 1/A/H | `f93r.1` | `<%>kodshol.otolsheeos...` *(check body line-starts)* | Same — check `d-/s-/y-` openers & plant intrusions | `[x] PASS (plain y/d/s openers) + FAIL (do NOT join <->)` *(tan dotted umbel splits `f93r.2–5` cleanly into wide left + narrow right pockets; `y-/d-/s-` openers are plain body-height flush left)* |

### Unbiased Median Hand 1 Controls Added (`pf_ratio = 0.400`, exact middle of `88` eligible H1 folios)

| + | Folio | Target Check | `H`/`L`/`I` | Sample Line | `ZL3b-n` Excerpt | What to Verify in Ink | Result |
|---:|---|---|---:|---|---|---|---|
| +1 | `f49r` | `I534_H1_median` | 1/A/H | `f49r.1` / `f49r.4` | `<%>pychol...shorpchor.opchor` / `<%>ksh[o:a]...` | Compare top lines vs body (`f49r.2–3`, `f49r.5–11`) | `[x] MIXED (quantitative, not binary!)` *(P1 `f49r.1` + P3 top put ornate `p` in open headroom; P2 `f49r.4` uses tall plain `k`; body compact — matches `I534` quantitative gap `H1 +5.6 pp` vs `H3 +25.4 pp`, NOT "H1 never draws `p/f` on top lines")* |
| +2 | `f88r` | `I534_H1_median` | 1/A/P | `f88r.7` | `<%>dorsheoy.ctheol.qockhey...sholfchor` | Compare P1 top below roots vs body (`f88r.8–11`) | `[x] MIXED (mostly k/t, 1 ornate f)` *(`f88r.7` opens plain `d` + tall `cth`/`ckh` + 1 ornate `f` right; body lines compact plain `k/t` — same quantitative takeaway as `f49r`)* |
