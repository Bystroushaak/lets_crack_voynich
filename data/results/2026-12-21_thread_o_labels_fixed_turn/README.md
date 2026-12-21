# Dominant `o-` Standalone Labels at One Fixed Turn on `box.wheel.thread` (`popisek_jako_radek`) (I638)

```toml
datum = "2026-12-21"
jmeno = "thread_o_labels_fixed_turn"
rodina = "thread_wheel"
co = "Direct fixed-turn test of the dominant o- standalone label case left undecided by I637 (popisek_jako_radek, Form (a), 621 ZL / 519 IT o-start labels across 5 scopes: strict same-hand+length-matched H1, H2, H12 with zero cross-hand fallback, plus length-matched H4 and ALL) directly on box.wheel.thread (12|34 at 1-deg resolution for both stripped rest and whole labels; 3-disc 1|2|34, 1|23|4, 12|3|4 at 5-deg 72x72 for rest on H12 and ALL; PROTOTYPE_CUTS = {whole, left, right}, CLEAN), using width-adjusted excess above the 360-deg / torus average: Part 1 tests the drawn null position delta=0 deg and canonical quadrants {0, 90, 180, 270 deg} (zero free d_0); Part 2 tests any single fixed turn delta* / (d1*, d2*) via peak excess and out-of-sample even->odd unique-type excess"
otazka = "Do stripped remainders rest (or whole words) of standalone o- labels concentrate at one fixed turn on box.wheel.thread — specifically at delta=0 deg / {0, 90, 180, 270 deg} (Part 1) or at any single fixed delta* / (d1*, d2*) (Part 2, width-adjusted) — more strongly than across the remaining turns, 200x ARC_SHIFT, and 200x length/hand-matched running-text interior o- words (PROSE_O_MATCHED)?"
mira = "Pre-registered H_o_label_fixed_turn: Part 1 passes iff an evaluable metric clears >= 196/200 against both PROSE_O_MATCHED and ARC_SHIFT (plus angle rank >= 352/359 for 0 deg) in both ZL and IT; Part 2 passes iff an evaluable metric (peak_excess_type or oos_type_excess) clears >= 196/200 against both nulls in both ZL and IT"
nula = "200x PROSE_O_MATCHED (running-text interior o- tokens matched without replacement to each label's exact (hand, len) with ZERO cross-hand fallback on H1, H2, H12, and corpus-wide length-matched for H4) and 200x ARC_SHIFT (independent circular/toroidal shift per unique rest/whole type)"
kontrola = "Pre-registered exact real-density controls (PLANT_0_100, PLANT_0_50, PLANT_FIX_100, PLANT_FIX_50) across all 10 12|34 cells and all 6 3-disc cells: 10/10 12|34 cells and 6/6 3-disc cells pass 200/200 on both PROSE_O_MATCHED and ARC_SHIFT (and 359/359 angle rank for 0 deg) at 100% signal; at 50% sparse signal, 9/10 12|34 cells pass PLANT_0_50 at 200/200 and rest H1, H4, ALL pass PLANT_FIX_50 at 199-200/200"
skript = "data/results/2026-12-21_thread_o_labels_fixed_turn/thread_o_labels_fixed_turn.py"
verdikt = "partly"
vysledek = "For Hands 1 and 2 (202 of 621 ZL / 199 of 519 IT o-labels) labels read like same-hand prose o-words under box.wheel.thread (12|34 & 3-disc): no label-specific setting; for Hand 4 (417 of 621 ZL / 319 of 519 IT) the question is not decidable against prose because Hand 4 has almost none (92/87 prose o-words; against corpus-wide prose, rest H4 sits at 187/200 ZL and 197/200 IT at 0 deg). Across all 10/10 12|34 cells and 6/6 3-disc cells, pre-registered exact real-density controls pass 200/200, while 0/10 12|34 cells and 0/6 3-disc cells pass Part 1 or Part 2 in both ZL and IT (H1/H2/H12 ex0_ty 98-164/200 ZL & 144-194/200 IT; pk_ty 33-166/200; oos_ty_ex 138-171/200; 0/20 12|34 rows clear 175/200 on peak_excess_type against prose). Separate side finding (untested against a reshuffled wheel): remainders of o-words (labels in all hands, prose in Hands 1 and 2) peak at the drawn relative disc position (delta = 0 deg), angle rank 353 to 359 of 359 (H1 357/354, H2 353/357, H4 358/359, ALL 357/359; H1/H2 prose peaks at 359 deg / 0 deg). Testing that side finding requires a reshuffled-wheel null and non-o- words (not ARC_SHIFT). Does not test Form (b) o+X outside the thread model, 4-disc 1|2|3|4, two-position thread words, or non-thread procedures."
fakta = ["I638"]
skripty = ["data/results/2026-12-21_thread_o_labels_fixed_turn/thread_o_labels_fixed_turn.py"]
soubory = [
  "data/results/2026-12-21_thread_o_labels_fixed_turn/plan.md",
  "data/results/2026-12-21_thread_o_labels_fixed_turn/o_label_profiles.tsv",
  "data/results/2026-12-21_thread_o_labels_fixed_turn/o_label_12_34.tsv",
  "data/results/2026-12-21_thread_o_labels_fixed_turn/o_label_3disc.tsv",
]
data_v_gitu = true
vyplneno = true
```

Directly calls `box.wheel.thread` (`12|34` and `TWO_TURN_GROUPINGS = ("1|2|34", "1|23|4", "12|3|4")`, `PROTOTYPE_CUTS = {whole, left, right}`, `CLEAN`, `ALL_RINGS`, `Composition.region`, `Region.holds`), `box.wheel.envelope`, `box.wheel.arcs`, and `box.sources.pages`. Pre-registration: [plan.md](plan.md) (committed before code at `32f054fd`, seed `20261221`, zero parameter deviations). `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication).

**Scope:** Directly tests the dominant `o-` standalone label case (`621` `ZL` / `519` `IT` tokens; `69.3%` / `67.3%` of canonical Ring-2 labels) left undecided by `I637` (where free `d_0` absorbed any single sign `o` by construction) under `box.wheel.thread` (`PROTOTYPE_CUTS`, `CLEAN`) — both at the drawn null position `delta = 0°` / quadrants `{0°, 90°, 180°, 270°}` (zero free `d_0`) and at any single fixed turn `delta*` / `(d1*, d2*)` using width-adjusted excess above the `360°` / torus average. Does **not** test Form (b) (`o + X` start-line copying artifact outside the thread model), 4-disc `1|2|3|4`, two-position thread words, or any non-thread procedure.

## 1. Pre-Registered Verdict — By the Letter First

1. **Exact real-density control gate (`PLANT_0_100` & `PLANT_FIX_100`):** **10/10 `12|34` CELLS AND 6/6 `3-DISC` CELLS PASS `200/200` ON BOTH `PROSE_O_MATCHED` AND `ARC_SHIFT` (AND `359/359` ANGLE RANK FOR `0°`).**
   - Even at `50%` sparse signal (`PLANT_0_50`), `9/10` `12|34` cells still pass `200/200` on both nulls (all `5/5` `rest` scopes `H1, H2, H12, H4, ALL`, plus `whole H1, H12, H4, ALL`), and under `PLANT_FIX_50`, `rest H1, H4, ALL` pass `199–200/200` on both `pk_ty` and `oos_ty_ex`. All `16/16` cells are **evaluable**.
2. **Pre-registered `H_o_label_fixed_turn` verdict (`verdikt = "partly"`, `stav = "⚠"`):** **0/10 `12|34` cells and 0/6 `3-disc` cells pass Part 1 or Part 2 in both `ZL` and `IT`.** For Hands 1 and 2 (`202` of `621` `ZL` / `199` of `519` `IT` `o-` labels, strict same-hand+length-matched prose with zero fallback), labels read like same-hand prose `o-` words: no label-specific setting. For Hand 4 (`417` of `621` `ZL` / `319` of `519` `IT` `o-` labels), the question is not decidable against same-hand prose because Hand 4 has almost no running text (`92`/`87` prose `o-` words, so `H4` compares against corpus-wide prose, where `rest H4` sits at `187/200` `ZL` and `197/200` `IT` at `0°`).
   - **Part 1 (`delta = 0°` & `{0°, 90°, 180°, 270°}`):**
     - Against strict same-hand+length-matched `PROSE_O_MATCHED` (zero fallback), stripped `rest` (`12|34`) sits inside prose on `H1` (`143/144`), `H2` (`98/194`), and `H12` (`99/164`); against corpus-wide prose, `H4` (`187` `ZL`, `197` `IT`) and `ALL` (`139` `ZL`, `194` `IT`) miss `196/200` in `ZL`.
     - **Separate side finding (drawn disc position `delta = 0°`):** Remainders of `o-` words (labels in all hands, prose in Hands 1 and 2) peak at the drawn relative disc position (`delta = 0°`), angle rank `353` to `359` of `359` (`H1` `357`/`354`, `H2` `353`/`357`, `H4` `358`/`359`, `ALL` `357`/`359`, `ARC_SHIFT 196–200/200`; same-hand running-text `o-` prose peaks at `359°` `H1`, `0°` `H2`, `359°` `H12`). Whether the drawn relative disc position is non-arbitrary is **not** decided by `ARC_SHIFT` (see Section 6).
     - On unstripped `whole` (`12|34`), `whole ALL` clears `PROSE` (`200/197`) and `ARC` (`198/196`) at `0°` (`+5.78/+5.70 pp`) yet **fails the pre-registered `angle_rank >= 352/359` gate** (`336/359` `ZL`, `329/359` `IT` — `23–30` other turns beat `0°`, led by `279°` at `+10.20/+13.07 pp`) and fails `quad_ty` (`193/191` `ZL`, `181/193` `IT`); likewise `whole H1` (`rk 345–346/359`, `IT ARC 195`) and `whole H12` (`rk 327–328/359`, `ARC 190–194`).
     - On `3-disc` `(0°, 0°)` (`rest`), `0/6` pass in both `ZL` and `IT` (`H12` `PROSE 117–194/200`; `ALL` `ZL 143–192/200`, `IT 196–200/200`).
   - **Part 2 (any fixed turn `delta*` / `(d1*, d2*)`, width-adjusted):**
     - On `12|34` `peak_excess_type`: **`0/20` real rows clear `175/200` against `PROSE_O_MATCHED`** (`rest` `33–174/200`, `whole` `47–167/200`; token-level `pk_tok` `0–168/200`, e.g. `rest H4` `0/200` `ZL` and `6/200` `IT`).
     - On `12|34` `oos_type_excess`: `0/10` pass in both `ZL` and `IT` (`rest H1 140/139`, `H2 152/138`, `H12 168/171`, `H4 185/40`, `ALL 173/200`; `whole` `8–179/200` except single-transcription `H1 IT 198/200` vs `ZL 171/200`).
     - On `3-disc`: `0/12` real rows clear `196/200` on `peak_excess_type` (`0–195/200`), and `0/6` pass `oos_type_excess` in both transcriptions (only `1|2|34 H12 ZL` `200/200` vs `IT 152/200`).

## 2. Startup Sanity Checks

1. **Counts & zero cross-hand fallback:** `o-` labels verified (`ZL = 621`: H1 `128`, H2 `74`, H4 `417`; `IT = 519`: H1 `124`, H2 `75`, H4 `319`) and `ZERO` cross-hand fallback confirmed on `H1`, `H2`, and `H12` (`H1` prose `1,388`/`1,397`; `H2` prose `2,162`/`2,176`).
2. **Exact rasterizer verification:** `8,000` checks matched `Region.holds` `100%` identically (`3` IEEE-754 `±1e-6°` boundary tolerance hits); `I290` `qokeeody`/`qokeody` verified on `12|34`, `1|2|34`, `12|3|4`.
3. **Zero-mean width adjustment:** `mean(excess over 360°) < 1e-12`.

## 3. Part A — `12|34` Profile Shares & Mean Arc Widths (`o_label_profiles.tsv`)

Notice why width adjustment matters: `IT` `o-` label `rest` has wider mean `12|34` arcs (`100.2°`) than `ZL` `o-` label `rest` (`93.8°`) and `IT` `o-` prose `rest` (`96.1°`) — a raw-hit-rate shift removed identically by subtracting `mean_360`:

| Corpus | Source | Target | `n_tot` | `n_zero` (`%`) | `n_info` (`%`) | `mean_w` | `n_joker` (`%`) |
|---|---|---|---:|---:|---:|---:|---:|
| `ZL` | `label` | `rest` | 621 | 151 (24.32%) | 325 (52.33%) | 93.8° | 145 (23.35%) |
| `ZL` | `prose_int` | `rest` | 6,363 | 788 (12.38%) | 2,784 (43.75%) | 94.6° | 2,791 (43.86%) |
| `IT` | `label` | `rest` | 519 | 112 (21.58%) | 279 (53.76%) | 100.2° | 128 (24.66%) |
| `IT` | `prose_int` | `rest` | 6,405 | 781 (12.19%) | 2,887 (45.07%) | 96.1° | 2,737 (42.73%) |
| `ZL` | `label` / `prose_int` | `whole` | 621 / 6,363 | 24.3 / 10.8% | 342 / 2,994 | 113.0° / 127.8° | 20.6 / 42.2% |
| `IT` | `label` / `prose_int` | `whole` | 519 / 6,405 | 22.5 / 10.9% | 284 / 3,065 | 114.5° / 127.3° | 22.7 / 41.3% |

## 4. `12|34` Results Summary (`o_label_12_34.tsv`)

| Target | Scope | Dataset | `n_tok` (`n_ty`) | `ex0_ty` (`rk0`, `PM`/`AS`) | `pk_ty` @ `arg` (`PM`/`AS`) | `oos_ty_ex` (`PM`/`AS`) | `prose_arg` |
|---|---|---|---:|---|---|---|---|
| `rest` | `H1` | `PLANT_0_100` / `FIX_100` | 68 (33/25) | +48.06 (`359`, `200`/`200`) | +58.03@103° (`200`/`200`) | +56.60 (`200`/`200`) | 359° |
| `rest` | `H1` | `ZL` / `IT` | 68/68 (61/59) | +13.98/+13.23 (`357`/`354`, `143`/`144` PM) | +18.89@358° / +14.92@246° (`160`/`43` PM) | +6.60/+5.57 (`140`/`139` PM) | 359° |
| `rest` | `H2` | `PLANT_0_100` / `FIX_100` | 43 (24/26) | +57.47 (`359`, `200`/`200`) | +51.59@144° (`200`/`200`) | +50.79 (`200`/`200`) | 0° |
| `rest` | `H2` | `ZL` / `IT` | 43/42 (37/35) | +14.83/+25.79 (`353`/`357`, `98`/`194` PM) | +20.23@358° / +28.65@359° (`33`/`161` PM) | +15.66/+13.04 (`152`/`138` PM) | 0° |
| `rest` | `H12` | `PLANT_0_100` / `FIX_100` | 111 (44/51) | +55.86 (`359`, `200`/`200`) | +53.49@221° (`200`/`200`) | +57.43 (`200`/`200`) | 359° |
| `rest` | `H12` | `ZL` / `IT` | 111/110 (92/88) | +12.54/+15.62 (`357`/`357`, `99`/`164` PM) | +17.97@358° / +17.90@359° (`166`/`158` PM) | +11.73/+11.21 (`168`/`171` PM) | 359° |
| `rest` | `H4` | `PLANT_0_100` / `FIX_100` | 214 (64/58) | +62.85 (`359`, `200`/`200`) | +58.08@305° (`200`/`200`) | +60.39 (`200`/`200`) | 278° |
| `rest` | `H4` | `ZL` / `IT` | 214/169 (164/143) | +13.08/+14.77 (`358`/`359`, `187`/`197` PM) | +13.08@0° / +14.77@0° (`145`/`149` PM) | +10.84/+1.21 (`185`/`40` PM) | 278° |
| `rest` | `ALL` | `PLANT_0_100` / `FIX_100` | 325 (72/56) | +57.61 (`359`, `200`/`200`) | +50.06@21° (`200`/`200`) | +52.17 (`200`/`200`) | 278° |
| `rest` | `ALL` | `ZL` / `IT` | 325/279 (229/210) | +10.29/+13.58 (`357`/`359`, `139`/`194` PM) | +12.03@359° / +13.58@0° (`135`/`174` PM) | +9.04/+15.58 (`173`/`200` PM) | 278° |
| `whole` | `H1` | `ZL` / `IT` | 75/72 (68/64) | +11.89/+11.88 (`345`/`346`, `199`/`200` PM) | +19.24@358° / +19.70@280° (`154`/`164` PM) | +9.49/+18.55 (`171`/`198` PM) | 103° |
| `whole` | `H2` | `ZL` / `IT` | 44/43 (39/37) | +3.23/+6.79 (`202`/`269`, `111`/`148` PM) | +18.62@296° / +20.31@278° (`47`/`77` PM) | -10.20/+0.62 (`8`/`63` PM) | 278° |
| `whole` | `H12` | `ZL` / `IT` | 119/115 (100/92) | +8.10/+8.32 (`328`/`327`, `199`/`199` PM) | +14.10@280° / +17.02@278° (`57`/`157` PM) | +6.90/+2.80 (`126`/`86` PM) | 103° |
| `whole` | `H4` | `ZL` / `IT` | 222/169 (177/145) | +5.08/+4.21 (`328`/`302`, `180`/`180` PM) | +11.30@356° / +13.18@279° (`103`/`145` PM) | +2.63/+9.12 (`98`/`179` PM) | 104° |
| `whole` | `ALL` | `ZL` / `IT` | 342/284 (249/217) | +5.78/+5.70 (`336`/`329`, `200`/`197` PM) | +10.20@279° / +13.07@279° (`75`/`167` PM) | +5.44/+9.10 (`126`/`174` PM) | 104° |

## 5. `3-disc` Results Summary (`o_label_3disc.tsv`, `rest`)

| Grouping | Scope | `PLANT_00_100` / `FIX_100` | `ZL` (`ex00` PM/AS, `pkTy` PM/AS, `oos` PM/AS) | `IT` (`ex00` PM/AS, `pkTy` PM/AS, `oos` PM/AS) |
|---|---|---|---|---|
| `1\|2\|34` | `H12` | `200/200` on all 3 | `ex00` 117/200, `pk` 195/200, `oos` 200/200 | `ex00` 178/200, `pk` 142/198, `oos` 152/174 |
| `1\|2\|34` | `ALL` | `200/200` on all 3 | `ex00` 143/200, `pk` 5/183, `oos` 62/140 | `ex00` 196/200, `pk` 129/200, `oos` 154/196 |
| `1\|23\|4` | `H12` | `200/200` on all 3 | `ex00` 172/200, `pk` 111/185, `oos` 129/165 | `ex00` 194/200, `pk` 68/182, `oos` 142/168 |
| `1\|23\|4` | `ALL` | `200/200` on all 3 | `ex00` 186/200, `pk` 20/194, `oos` 143/193 | `ex00` 200/200, `pk` 135/200, `oos` 195/200 |
| `12\|3\|4` | `H12` | `200/200` on all 3 | `ex00` 169/200, `pk` 0/102, `oos` 98/168 | `ex00` 194/200, `pk` 20/182, `oos` 41/81 |
| `12\|3\|4` | `ALL` | `200/200` on all 3 | `ex00` 192/200, `pk` 26/199, `oos` 165/197 | `ex00` 200/200, `pk` 44/200, `oos` 191/200 |

## 6. Honest Limits

- **Hand 4 (permanent limit — two-thirds of all `o-` labels):** Clean comparison of `o-` labels against same-hand prose exists only for Hands 1 and 2 (`202` of `621` `ZL` / `199` of `519` `IT` `o-` labels, zero cross-hand fallback). Hand 4 (Zodiac/cosmological pages) holds `417` of `621` `ZL` (`319` of `519` `IT`) `o-` labels and only `92`/`87` running-text interior `o-` words, so `H4` and the `H4` portion of `ALL` are compared against corpus-wide length-matched prose — where `rest H4` at `0°` is not a clean zero (`187/200` `ZL`, `197/200` `IT`, while `peak_excess_type` sits at `145/149`, `pk_tok` `0/6`, and `oos_ty_ex` `185/40`). The question "does a Hand 4 `o-` label differ from a same-hand prose `o-` word?" is not decidable by this design because Hand 4 has almost no prose.
- **Drawn-position (`0°`) side finding — missing null and control:** The observation that `o-` word remainders (labels in all hands, prose in Hands 1 and 2) peak at the drawn relative disc position (`delta = 0°`, angle rank `353` to `359` of `359`) is a statement about the wheel, not a tested claim here. The right null is **not** `ARC_SHIFT`, but a **reshuffled wheel** (does the drawn `0°` position achieve such a high angle rank on wheels whose items are shuffled?), together with a check of whether the same drawn-`0°` peak also holds for words that do **not** start with `o`.
- **Operationalization scope:** For Hands 1 and 2, together with `I637` (which refuted Ring-2 angle differences between distinct first signs), this rules out a label-specific fixed turn under **Form (a)** of `popisek_jako_radek` on `box.wheel.thread` (`12|34` & `3-disc`). Does **not** test **Form (b)** (`o + X` start-line copying artifact at `308°` outside the thread model), per-page/per-folio varying turns for `o-` labels alone, 4-disc `1|2|3|4`, two-position thread words, or any non-thread procedure.
