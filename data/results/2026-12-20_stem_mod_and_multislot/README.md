# Adjacent Word Modifications, Below-Null `f57v` Carrier-Stem Anomaly (`f66r.5`), Lossless 17-Unit Ring-2 Autokey, and Blind 3-Slot Decryption (I610 / WM16)

```toml
datum = "2026-12-20"
jmeno = "stem_mod_and_multislot"
rodina = "neon"
co = "Measure four positive-control-verified benchmarks: (A1) adjacent within-page coupling of a 5-axis word-modification vector (pref, bench, e_cls, i_cls, oa) at lag+1..3 against a static modification-to-letter Latin plant (testing only static mapping, not a message carried in modifications under a changing wheel state); (A2) physical f57v R1 + R3/R4 carrier-stem composition (len>=2 cuts, traced on the I290 acceptance line f66r.5) against 100x length-matched box.wheel.dealt_items.dealt_rings(..., matched=True) and a same-size top-N carrier-stem null on f66r, ZL_B, and IT_B; (B) lossless 99.87-99.98% 17-unit Ring-2 CT-autokey, PT-autokey, and Alberti progressive shifts across all 5! = 120 assignments of the five unwritten Ring-2 slots (closing I609 Test 2A's 35-39% dropped-char gap); and (C) a hand-built variable-length 2/3-slot word-expansion prototype (slot_expansion_wm16, WM16; Ring 2 used only for alphabet size 17) benchmarked on book-likeness plus a blind 3-slot SA bigram decoder verified on full and 30%-OOV planted WM16 Latin before running on ZL_B and IT_B across five natural languages."
otazka = "Do adjacent 5-axis word modifications carry a static-mapping sequential signal within a page, how does physical f57v R1+R3/R4 carrier-stem composition behave against matched dealt rings on f66r.5, f66r, and Currier B, do lossless 17-unit Ring-2 autokey or Alberti shifts survive at 99.9% char coverage, and does a static 3-slot (Naibbe-with-Seam) expansion cipher decrypt Currier B across five languages?"
mira = "Part A1: 100x within-page and within-(stem_i, stem_{i+k}) permutation-corrected CMI at lag+1..3 for full_mod and each axis (pref, bench, e_cls, i_cls, oa). Part A2: global and per-line coarse (+-15 deg) 2-piece carrier-stem coverage against 100x box.wheel.dealt_items.dealt_rings(..., matched=True) and a same-size top-N carrier-stem null, plus explicit piece/bin trace on f66r.5. Part B: best-of-120 (5! special-slot assignments) Ring-2 mod-17 delta/sum H1, PT-autokey H1, and Alberti word-step/char-step H1 & IC against 100x shuffled-12 best-of-120. Part C: exact 44,998-letter Caesar round-trip, book-likeness (types, top50%, hapax%, H1, charH2, cross-seam MI), 3-slot coverage on ZL_B and f66r, and odd->even held-out 3-slot SA within_lift and cross_lift across five natural languages."
nula = "100x within-page and within-(stem_i, stem_{i+k}) shuffles plus planted 17-letter Caesar Latin with a static mod->letter codebook (A1); 100x length-matched dealt_rings(matched=True), same-size top-N ZL_B carrier-stem null, and planted 12|34 carrier-stem text (A2); 100x shuffled-12 best-of-120 Ring-2 permutations plus 30,000-letter planted CT-diff, PT-autokey, and Alberti k=3 Caesar Latin (B); matched-N ZL_B book statistics, within-page shuffled held-out Voynich, and both full and 30%-OOV planted WM16 Caesar Latin (C)."
kontrola = "Pre-registered plan.md committed before code; A1/A2 interpretation and f66r.5 acceptance trace refined after review. Tested on both ZL and IT (Currier B in A1/A2/C, plus f66r in A2 and Currier A in B), excluding adjacent exact repeats in A1. Every part passes its own positive planted Latin control at 100%: A1 planted full_mod +0.3453/+0.1158/+0.0593 b (100/100 at lag+1..3); A2 planted 12|34 stems 100/100 global (68.43% vs 35.06%) and 100/100 per-line (100.0% vs 56.11%); B planted ct_diff 100/100, pt_autokey 100/100, alberti exact k=3 (IC 0.0588->0.0773); C planted WM16 17/17+8/8+17/17 = 100% exact slot recovery on BOTH full (+0.4188 within / +0.5159 cross) and 30%-OOV masked (+0.4221 / +0.5014) runs. Limits: (1) Part A1 compares adjacent modification coupling against a static mod->letter plant; under a changing-state cipher, adjacent MI is flattened even if modifications carry the message, so A1 rules out only a static mod->letter mapping, not RemoteFox's 4 Dec hypothesis (which requires measuring modification capacity H(mod_i | stem_i, page), left open alongside I609's 1.27 b unexplained prefix entropy). (2) Part A2's 0/100 (Currier B) and 2-3/100 (f66r) score is a significant below-null anomaly rather than mere absence of signal; it remains open whether physical clustering of similar items on f57v reduces distinct stems per +-15 deg window compared to dealt_rings(matched=True). On f66r.5, the strict 2-piece R1+R3/4 pipeline covers 6/8 words in bin 50 deg or 230 deg (missing whole-R4 sheky at that bin and kodary). (3) Part B closes I609 2A's 35-39% gap under a 17-unit lossless tokenization (0.02-0.13% dropped), assuming the 12 ordinary Ring-2 glyphs keep physical order and 5 missing units occupy the 5 unwritten slots. (4) WM16 is a hand-built word-slot table using Ring 2 only for size 17 (independent of Ring-2 glyph order), and Part C's refutation holds for static monoalphabetic 3-slot expansion under this (S1, S2, S3) parser (70% coverage)."
skript = "data/results/2026-12-20_stem_mod_and_multislot/stem_mod_and_multislot.py"
verdikt = "partial"
vysledek = "(A1) Within a page, adjacent 5-axis word modifications are nearly independent (+0.0735 b ZL_B / +0.0675 b IT_B at lag+1, dropping to +0.012 b at lag+2 and +0.005 b at lag+3), ~5x below a static modification-to-letter Latin plant (+0.3453/+0.1158/+0.0593 b). This rules out a static mod->letter mapping, not a message carried in modifications under a changing wheel state (modification capacity H(mod_i | stem_i, page) remains open); o/a varies by folio configuration (cf. I219/I220) with no within-page adjacency (-0.0010 to +0.0007 b). (A2) Physical f57v R1+R3/R4 carrier-stem composition (len>=2; covering 6/8 words of f66r.5 at bin 50 deg or 230 deg) scores significantly BELOW 100x dealt_rings(matched=True) on Currier B (0/100 global & line: 24.59% vs 29.75% ZL_B, 25.11% vs 30.34% IT_B; top-N stem null 81.4-81.8%) and f66r (2/100 global, 3/100 line; 42.86% vs top-N 45.58%), while planted 12|34 stems pass 100/100 — an open below-null anomaly (candidate cause: physical clustering of similar items on f57v reducing distinct stems per +-15 deg window). (B) Lossless 99.87-99.98% 17-unit Ring-2 autokey/Alberti across all 5!=120 unwritten-slot assignments is refuted across all 20/20 ZL/IT B&A rows (3/3 planted controls pass). (C) Hand-built 2/3-slot prototype slot_expansion_wm16 (44,998/44,998 round-trip, 70.0% ZL_B / 62.2% f66r 3-slot cov) fails book-likeness (24.3% vs 68.4% hapax, cross_seam_MI 0.842 b) and blind 3-slot SA decryption fails all 10/10 real ZL_B and IT_B x 5-language rows (negative cross_lift -0.122 to -0.423 b vs 100% exact slot recovery on both full and 30%-OOV planted WM16 Latin)."
fakta = ["I610"]
skripty = ["data/results/2026-12-20_stem_mod_and_multislot/stem_mod_and_multislot.py"]
soubory = ["plan.md", "mod_channel.tsv", "i290_stem_matched.tsv", "ring2_full17_autokey.tsv", "wm16_summary.tsv", "blind_3slot_decrypt.tsv"]
data_v_gitu = true
vyplneno = "20 Dec 2026"
```

Pre-registered in [plan.md](plan.md) before placing [stem_mod_and_multislot.py](stem_mod_and_multislot.py) in this directory; A1/A2 scope, below-null anomaly framing, and the `f66r.5` acceptance trace refined after review. Builds on [I219/I220](../../../docs/FAKTA.md), [I290](../../../docs/FAKTA.md), [I608](../2026-12-20_shift_and_wheel_1234/README.md), and [I609](../2026-12-20_state_layer_and_decryption/README.md).

## 1. Part A1 — Adjacent Coupling of 5-Axis Word Modifications (`mod_channel.tsv`)

Each word is decomposed into a normalized carrier stem (`qo-/o-` stripped before gallows, `sh->ch`, `e+->e`, `i+->i`, `a->o`) and a 5-axis modification vector `mod_i = (pref, bench, e_cls, i_cls, oa)`. Excluding adjacent identical words (`w_i == w_{i+k}`), `100×` permutation-corrected CMI is measured within page (`cond(page)`) and at fixed stem pairs (`cond(stem_i, stem_{i+k})`) at `lag+1..3`, compared against a planted 17-letter Caesar Latin stream encoded via a **static** `modification -> letter` codebook atop real `ZL_B` stems:

| Dataset | Axis | `lag+1` `page_ex` (`beat`) | `lag+2` `page_ex` (`beat`) | `lag+3` `page_ex` (`beat`) | `lag+1` `stems_ex` (`beat`) |
| --- | --- | ---: | ---: | ---: | ---: |
| `planted_latin_in_mod` (static map) | `full_mod` | **`+0.3453 b` (`100/100`)** | **`+0.1158 b` (`100/100`)** | **`+0.0593 b` (`100/100`)** | `+0.0494 b` (`100/100`) |
| `ZL_B` | `full_mod` | `+0.0735 b` (`100/100`) | `+0.0119 b` (`100/100`) | `+0.0056 b` (`88/100`) | `+0.0294 b` (`100/100`) |
| `IT_B` | `full_mod` | `+0.0675 b` (`100/100`) | `+0.0117 b` (`100/100`) | `+0.0054 b` (`93/100`) | `+0.0237 b` (`100/100`) |
| `ZL_B` / `IT_B` | `pref` (`qo-/o-/BARE`) | `+0.0148` / `+0.0160 b` | `+0.0080` / `+0.0109 b` | `+0.0088` / `+0.0028 b` | `+0.0399` / `+0.0391 b` |
| `ZL_B` / `IT_B` | `bench` (`sh`/`ch`) | `+0.0124` / `+0.0114 b` | `+0.0047` / `+0.0031 b` | `+0.0137` / `+0.0143 b` | `-0.0019` / `+0.0203 b` |
| `ZL_B` / `IT_B` | `e_cls` (`0/1/>=2`) | `+0.0071` / `+0.0071 b` | `+0.0030` / `+0.0033 b` | `+0.0006` / `+0.0022 b` | `+0.0057` / `+0.0031 b` |
| `ZL_B` / `IT_B` | `i_cls` (`0/1/>=2`) | `+0.0035` / `+0.0034 b` | `+0.0010` / `+0.0007 b` | `+0.0005` / `-0.0000 b` | `+0.0013` / `+0.0015 b` |
| `ZL_B` / `IT_B` | `oa` (`o` vs `a`) | **`-0.0007` / `-0.0010 b`** (`34/25`) | **`-0.0002` / `-0.0009 b`** (`50/25`) | **`+0.0007` / `-0.0014 b`** (`67/30`) | `+0.0223` / `+0.0215 b` (`100/100`) |

- **Scope of refutation:** Adjacent 5-axis modifications are nearly independent within a page (`+0.068–0.074 b` at `lag+1`, ~5× smaller than the static `mod->letter` Latin plant `+0.345 b`, and ~10× smaller at `lag+2..3`), reflecting mainly the known 1-step cross-space seam (`pref`, `e_cls`, cf. `I605`/`I607`/`I609`) and flat local clustering (`bench`). Because a cipher with a changing wheel state flattens adjacent word-to-word continuity even when modifications carry plaintext, **Part A1 rules out only a static modification-to-letter mapping — not a message carried in modifications under a changing state** (testing that directly requires measuring modification capacity `H(mod_i | stem_i, page)`, which remains open; cf. `I609`'s `1.27 b` unexplained prefix entropy).
- **`o/a` axis:** Conditioning only on `(stem_i, stem_{i+1})` yields `+0.022 b` (`100/100`), whereas within a page `o/a` has no adjacent coupling (`-0.0010` to `+0.0007 b`). Consistent with `I219`/`I220`, `o/a` varies by folio / wheel configuration rather than carrying a static adjacent signal within a page.

## 2. Part A2 — Physical `f57v` `R1 + R3/R4` Carrier-Stem Composition vs. `dealt_rings(matched=True)` (`i290_stem_matched.tsv`)

Normalizing `f57v` Ring 1 and Ring 3/4 pieces (whole items plus prefix/suffix cuts of length `>= 2`, no unconstrained single-letter Ring-4 tiling) to the carrier-stem alphabet (`a->o`, `e+->e`, `i+->i`, `sh->ch`, stripping `qo-/o-` on R1 before gallows), we test coarse (`±15°`) single-position `12|34` 2-piece composition on `f66r`, `ZL_B`, and `IT_B` against `100×` length-matched `box.wheel.dealt_items.dealt_rings(..., matched=True)` and a same-size top-N `ZL_B` carrier-stem null:

### 2.1 Acceptance trace on `f66r.5` (`I290`)
`ZL f66r.5` reads: `qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary` → normalized stems `keody, keody, keody, kor, cheky, keody, kedy, kodory`. Under this exact A2 pipeline (`len>=2` cuts, `±15°` bins of `Δ = R3/4 - R1`):
- **Single bin `50°` (`bin 5`, `Δ ∈ [35°, 65°]`) covers `6/8` words** (all four motivating words of `I290` plus words 6–7):
  - `qokeeody / qokeody` (`keody`, pos `0, 1, 2, 5`): `R1:okeey` (`ok -> k`) + `R4:oteeody` (`eeody/eody -> eody`), `Δ = 53.1°`
  - `qokar` (`kor`, pos `3`): `R1:okey` (`ok -> k`) + `R3:aros` (`ar -> or`), `Δ = 58.4°`
  - `okedy` (`kedy`, pos `6`): `R1:okeey` (`oke -> ke`) + `R4:oteeody` (`dy`), `Δ = 53.1°`
- **Single bin `230°` (`bin 23`, `Δ ∈ [215°, 245°]`) likewise covers `6/8` words** (`R1:okey` + `R4:oteeody` at `234.6°`, and `R1:okees` + `R3:kedar` at `226.9°`).
- **Two words not covered in that bin:** `sheky` (`cheky`, pos `4`) appears whole on `R4:sheky` and as 2-piece `R1:sh/shkeal/sher` + `R4:sheky(eky)` in bins `17–19` (`179.4°`) and `29–34` (`303.9°/333.0°`) under the strict 2-piece `R1+R3/4` rule; `kodary` (`kodory`, pos `7`) has `0/36` pairs.

### 2.2 Corpus & `f66r` results — significant below-null anomaly

| Target | `n_tokens` | `distinct_stems` | `cov2p%` | `topN_stem_null%` | `best_global%` vs `matched` (`beat`) | `best_line%` vs `matched` (`beat`) |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `planted_i290_stems` | `3,652` | `1,762` | `100.00%` | `NA` | **`68.43%` vs `35.06%` (`100/100`)** | **`100.00%` vs `56.11%` (`100/100`)** |
| `f66r_stems` | `294` | `49` | `42.86%` | `45.58%` | `21.09%` vs `25.91%` (**`2/100`**) | `33.67%` vs `35.99%` (**`3/100`**) |
| `ZL_B_stems` | `23,188` | `375` | `46.46%` | `81.81%` | `24.59%` vs `29.75%` (**`0/100`**) | `36.90%` vs `39.29%` (**`0/100`**) |
| `IT_B_stems` | `22,823` | `385` | `47.39%` | `81.38%` | `25.11%` vs `30.34%` (**`0/100`**) | `37.72%` vs `40.11%` (**`0/100`**) |

- **Finding (below-null anomaly):** While planted `12|34` carrier stems pass **`100/100`**, physical `f57v` scores **significantly *below* length-matched `dealt_rings(matched=True)`** (`0/100` on `ZL_B` and `IT_B`: `24.59%` vs `29.75%` and `25.11%` vs `30.34%`; `2/100` global and `3/100` per-line on `f66r`), and also below the same-size top-N carrier-stem null.
- **Open explanation to test next:** Unlike a random null match (`~50/100`), a systematic `0/100` deficit indicates structural non-randomness in how items sit on `f57v`. Candidate hypothesis: similar items cluster physically together on `f57v` (e.g., `dal/daiin/aiin/otal/otey` on R3, cf. `I608`), so each `±15°` window on real `f57v` yields fewer distinct stems than `dealt_rings(matched=True)`, which scatter those items uniformly around the ring. Measuring distinct stems per `±15°` window (real vs. `matched`) directly tests this.

## 3. Part B — Lossless (`99.9%`) 17-Unit Ring-2 Autokey & Alberti Progressive Shifts (`ring2_full17_autokey.tsv`)

To close the `35.3–39.0%` dropped-character gap of `I609` Test 2A, we tokenize `99.87–99.98%` of `ZL/IT` Currier B and A into 17 units (`12` fixed physical Ring-2 signs `o, l, d, r, x, k, m, f, t, s, y, e` with `p->f`, `q->x`, plus the `5` missing units `ch, sh, a, i, n` searched exhaustively over **all `5! = 120` assignments** to the five unwritten Ring-2 slots `v, @169;v, @170;, @171;, @172;`; gallows-bench ligatures split as `ckh->ch+k`, `cth->ch+t`, `cph/cfh->ch+f`). Real fixed-12 best-of-120 is compared against `100×` shuffled-12 best-of-120:

| Dataset | Coverage | `ct_diff` (`beat`) | `ct_sum` (`beat`) | `pt_autokey` (`beat`) | `alberti_word` (`IC`) | `alberti_char` (`IC`) |
| --- | ---: | --- | --- | --- | --- | --- |
| `planted_latin` (30k) | `100.00%` | **`3.8434 vs 4.0171` (`100/100`)** | — | **`3.8446 vs 4.0868` (`100/100`)** | — | **`recovered k=3` (`0.0588 -> 0.0773`)** |
| `ZL_B` | `99.98%` | `3.7466 vs 3.7666` (`68/100`) | `3.8874 vs 3.7775` (`0/100`) | `4.0868 vs 4.0865` (`22/100`) | `4.0565` (`0.0827 -> 0.0614`) | `4.0873` (`0.0827 -> 0.0588`) |
| `IT_B` | `99.98%` | `3.7513 vs 3.7604` (`66/100`) | `3.8906 vs 3.7874` (`0/100`) | `4.0869 vs 4.0865` (`12/100`) | `4.0549` (`0.0827 -> 0.0615`) | `4.0872` (`0.0827 -> 0.0588`) |
| `ZL_A` | `99.87%` | `3.8613 vs 3.8477` (`39/100`) | `3.8665 vs 3.8428` (`17/100`) | `4.0860 vs 4.0860` (`50/100`) | `4.0457` (`0.0861 -> 0.0623`) | `4.0870` (`0.0861 -> 0.0588`) |
| `IT_A` | `99.89%` | `3.8624 vs 3.8507` (`39/100`) | `3.8660 vs 3.8420` (`21/100`) | `4.0864 vs 4.0859` (`16/100`) | `4.0444` (`0.0863 -> 0.0624`) | `4.0871` (`0.0863 -> 0.0588`) |

- All three 30,000-letter planted Latin controls pass cleanly (`100/100` on `ct_diff` and `pt_autokey`; exact `k = 3` recovery on Alberti with IC rising `0.0588 -> 0.0773`).
- All 20 real Voynich rows fail with `0.02–0.13%` dropped characters: `ct_diff` and `ct_sum` do not beat shuffled Ring-2 order (`0–68/100`), `pt_autokey` stays at uniform maximum entropy (`~4.086 b` vs `log2(17) = 4.0875 b`), and Alberti progressive shifts destroy IC (`0.083–0.086 -> 0.059–0.062`) and inflate `H1` to `4.04–4.09 b`.

## 4. Part C — Multi-Slot Prototype `slot_expansion_wm16` (`WM16`) & Blind 3-Slot SA Decryption (`wm16_summary.tsv`, `blind_3slot_decrypt.tsv`)

### 4.1 `slot_expansion_wm16` (`WM16`) benchmark
**Explicit classification:** `slot_expansion_wm16` is a hand-built variable-length 2- or 3-slot word-slot table (using Ring 2 **only** via the alphabet size 17, independent of physical Ring-2 glyph order), with deterministic spaces after every `S3` closing slot and a 1-step gallows-prefix seam.
- **Round-trip:** `44,998/44,998` exact Caesar Latin round-trip (`16,622` cipher words, `2.707` plaintext letters/word, `70.7%` 3-slot words, `7,395` unique `(state, word)` pairs).
- **3-slot coverage:** `70.0%` of `ZL_B` tokens and `62.2%` of `f66r` tokens fit the `(S1, optional S2, S3)` slot grammar (up from `WM15B`'s `39.7%` / `31.3%`).
- **Book-likeness vs. matched-N `ZL_B` (`N = 16,622`):** `WM16` produces `1,645` types vs `3,720` in `ZL_B`, `top50 = 155` vs `99`, **`hapax = 24.3%` vs `68.4%`**, `H1 = 9.477` vs `9.603`, `charH2 = 2.288` vs `1.998`, and `cross_seam_MI = 0.8422 b` (`within_MI = 0.3085 b`). Even with 3-slot expansion, a static single-table cipher still severely under-produces hapax legomena and over-produces cross-space MI compared to Currier B.

### 4.2 Blind 3-slot (Naibbe-with-Seam) SA bigram decryption (`odd → even` held-out)

| Source | Target language | Recovered / Mode | Held-out `within_lift` | Held-out `cross_lift` | Shuffled `cross_lift` | Sample decoded |
| --- | --- | --- | ---: | ---: | ---: | --- |
| `planted_wm16_latin` | `latin_caesar` | **`17/17+8/8+17/17`** | **`+0.4188 b`** | **`+0.5159 b`** | `NA` | `caesarbellumgallicumiciu` (exact) |
| `planted_wm16_30pct_oov` | `latin_caesar` | **`17/17+8/8+17/17`** | **`+0.4221 b`** | **`+0.5014 b`** | `NA` | `30%` words masked to `UNK` |
| `ZL_B` (5 languages) | `la / it / de / cs / es` | `blind_14+12+16` | `+0.1189` to `+0.3234 b` | **`-0.1217` to `-0.2501 b`** | `-0.3821` to `-0.5897 b` | `r?p e?l ne l?o i?e c?i en...` |
| `IT_B` (5 languages) | `la / it / de / cs / es` | `blind_14+12+16` | `+0.1537` to `+0.2751 b` | **`-0.1621` to `-0.4230 b`** | `-0.4938` to `-0.7963 b` | `c?l e?p ne d?o i?e r?i ec...` |

- The blind 3-slot SA solver recovers **`100.0%`** (`17/17 + 8/8 + 17/17`) of all three slot tables on planted `WM16` Latin **even when `30%` of ciphertext words are masked to `UNK`** (matching `ZL_B`'s `70.0%` 3-slot coverage), producing strong positive lift both within words (`+0.42 b`) and across word boundaries (`+0.50–0.52 b`).
- On real `ZL_B` and `IT_B` across all five natural languages (`10/10` rows), SA finds positive `within_lift` (`+0.12` to `+0.32 b`) by aligning Voynich internal slot phonotactics to language bigrams, **yet `heldout_cross_lift` is strictly negative across all 10/10 rows (`-0.122` to `-0.423 b`)** and produces unreadable output. (Real `heldout_cross_lift` remains above within-page shuffled `shuf_cross_lift`, `-0.382` to `-0.796 b`, because real word order retains the `S3[i] -> S1[i+1]` cross-space seam, without matching natural-language cross-word bigrams.)
- Together with `I609` Test 2D (`20/20` negative `within_lift` on 2-slot `VC`/`CV` decryption), this refutes static 2-slot and 3-slot monoalphabetic expansion ciphers under this word-slot segmentation across five European languages.
