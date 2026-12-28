# hold-tail-step-front: holding the ending across the space disappears after separating the cores

```toml
datum = "2026-12-28"
jmeno = "lab_hold_tail_step_front"
rodina = "astrolab_lab"
co = "A check of the cell hold-tail-step-front (the inner disc holds the ending across the space while the outer disc steps the front), with the two-disc card hold-tail-2disc in wheel_vm.py."
otazka = "Does the hand between words hold a common inner ending while the front is exchanged, or is it only a local agreement of words and a mixing of different cores?"
mira = "Share of pairs of neighbouring words with the same ending a[-3:] and a different bare core, per sub-operation (ALL_DIFF_BARE, KT_SWAP, CHSH_SWAP, BENCH_GALLOWS), against the null, p out of 100 (50 for the plant)."
nula = "N3_folio (folio, bare_core(a), a[-3:]) (mobility 73.6 % ZL / 73.4 % IT) and N3_para; the weaker N2 (folio, para, class(a), a[-3:]) (alternation bench / gallows I444)."
kontrola = "Round-trip read(write(x)) == x passes (139/200 unique), replays tchedy kchedy, kedy tedy, shedy qokedy; calibrated plant (20 % KT_SWAP + 15 % BENCH_GALLOWS with a held ending) passes at p = 0/50 even against the strictest folio null N3_folio (movable = 100 %): ALL_DIFF_BARE 42.15 % vs 35.65 % (+6.51 pb), KT_SWAP 38.68 % vs 33.11 %, BENCH_GALLOWS 57.29 % vs 47.02 % (and on the paragraph null N3_para 0/50)."
skript = "data/results/2026-12-28_lab_hold_tail_step_front/machine.py"
verdikt = "no"
vysledek = "In real Currier B (paragraph bodies, without AA and without the q-switch ok <-> qok) the excess disappears in all sub-operations at once in ZL and IT once N3_folio keeps every bare_core(a) separate: ALL_DIFF_BARE ZL 312/4330 (7.21 % vs 7.06 %, p=17/100), IT 310/4359 (7.11 % vs 6.97 %, p=18/100); KT_SWAP ZL 17.65 % vs 18.17 % (p=77/100), IT 17.12 % vs 17.18 % (p=67/100); N3_para ZL p=22/100, IT p=21/100; the cell is excluded."
fakta = []
skripty = ["data/results/2026-12-28_lab_hold_tail_step_front/machine.py"]
soubory = ["data/results/2026-12-28_lab_hold_tail_step_front/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-28_hold_tail_step_front), author neon_astrolab, 28 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `wheel_vm.py` of `data/results/2026-12-24_astrolab_lab/`. It loads code of `2026-12-28_lab_hold_tail_step_front`.

**Cell:** `hold-tail-step-front` - excluded (`f85r1.5`, `f66r.51`, `f85r1.3`)

**Place.** `f85r1.5` (`tchedy kchedy`, `kedy tedy`), `f85r1.18` (`otshey qokshey`), `f85r1.29` (`okar otar`) look like holding the inner disc (the same word ending) while the outer front steps. In contrast, the clean `f66r` has over the whole page a single such pair (`f66r.74` `shedy->otchedy`) and no exchange `k<->t`.

**Machine (`wheel_vm.py`).** A two-disc card `hold-tail-2disc`: the inner disc holds the ending (`12` endings), the outer switches the front (`12` fronts), or the other way round. The reversibility `read(write(x)) == x` passes (139/200 unique), it replays `tchedy kchedy`, `kedy tedy`, `shedy qokedy`.

**Calibrated plant** (`20 %` `KT_SWAP` + `15 %` `BENCH_GALLOWS` with a held ending) passes at **`p = 0/50`** even against the strictest folio null `N3_folio (folio, bare_core(a), a[-3:])` (`movable = 100 %`): `ALL_DIFF_BARE` `42.15 % vs 35.65 %` (`+6.51 pb`), `KT_SWAP` `38.68 % vs 33.11 %`, `BENCH_GALLOWS` `57.29 % vs 47.02 %` (and also on the paragraph `N3_para` `0/50`).

**Real Currier B (paragraph bodies, without `AA` and without the `q`-switch `ok<->qok`):**
- Against `N2 (folio, para, class(a), a[-3:])` (the alternation bench/gallows `I444`) an excess still remained (`ALL_DIFF_BARE` `p=0/100`, `KT_SWAP` `p=3/100` in ZL and IT), because `N2` merged different cores (`k, t, ok, ot, p, f`) into a single class `GALLOWS`.
- Once `N3_folio (folio, bare_core(a), a[-3:])` (mobility **`73.6 %` ZL / `73.4 %` IT**) keeps every `bare_core(a)` separate, **the excess disappears in all sub-operations at once in ZL and IT**:
  - `ALL_DIFF_BARE`: ZL `312/4330` (`7.21 % vs 7.06 %`, `p=17/100`), IT `310/4359` (`7.11 % vs 6.97 %`, `p=18/100`);
  - `KT_SWAP` (`k<->t`, `ok<->ot`, `kch<->tch`): ZL `78/442` (`17.65 % vs 18.17 %`, `p=77/100`), IT `76/444` (`17.12 % vs 17.18 %`, `p=67/100`) - below the null;
  - `CHSH_SWAP` (`ch<->sh`): ZL `5.26 % vs 5.48 %` (`p=75/100`), IT `6.02 % vs 5.65 %` (`p=34/100`);
  - `BENCH_GALLOWS`: ZL `5.52 % vs 5.30 %` (`p=9/100`), IT `5.44 % vs 5.26 %` (`p=18/100`).
- `N3_para` is equally null: ZL `p=22/100`, IT `p=21/100`.

**What follows.** The hand between words does not hold a common inner ending while the front is exchanged; `tchedy kchedy` and `kedy tedy` on `f85r1.5` are local agreements of words, not a general operation of holding the inner disc across the space. The apparent signal in `N1/N2` arose from mixing different cores (`ok`/`ot`/`k`/`t`/`p`/`f`) with different own vocabularies of endings.
