# wheel_vm_zvatlani: four babbling operations over the universal wheel `wheel_vm.py`

```toml
datum = "2026-12-28"
jmeno = "lab_wheel_vm_zvatlani"
rodina = "astrolab_lab"
co = "Four babbling operations over the new universal wheel wheel_vm.py (a bidirectional simulator of the real f57v with pluggable OperationCards and a mandatory check read(write(x)) == x): e-step-down-on-stay, ring-switch-whole-or-glue, unwritten-r2-fixed-slice and hold-tail-step-front."
otazka = "Does any of the four babbling operations (an e step down while staying, a switch between a glued R1+R4 and a whole ring, the unwritten slots of R2 over a fixed slice, a held ending across the space) write the clean pages and hold in Currier B?"
mira = "Words of the clean lines written by each card (f66r.54, f66r.51, f85r1.30 and others) and in Currier B the share and p out of 100 against the line null / the strictest null (folio, para_idx, a[-3:])."
nula = "Line null and paragraph null; for hold-tail-step-front the strictest null (folio, para_idx, a[-3:])."
kontrola = "Card 1: RT 187/200 unique, the prefix is read in 1 path, PLANT gives 90.0 % falls; card 4: RT 145/200, PLANT 28.1 % vs 15.1 %, p=0/50; wheel_vm.py checks read(write(x)) == x on every card."
skript = "data/results/2026-12-28_lab_wheel_vm_zvatlani/machine.py"
verdikt = "partly"
vysledek = "Three of the four cards are excluded (e-step-down-on-stay: the apparent fall in B 61.2 %, p=0/100, is purely the seam -y -> q- and drops to 46.7 % ZL / 50.0 % IT inside a line; ring-switch-whole-or-glue writes f66r.54 6/8 at turn=59 (254.9°) but only 2/9 words of f66r.51 and 1/10 of f85r1.30, P(whole|whole) = 8.91 % vs 8.76 %, p=84/100 ZL, 71/100 IT; unwritten-r2-fixed-slice writes 0/8 on f66r.54 and 0/10 on f85r1.30), and hold-tail-step-front stays an open trace (f85r1 7/107, 6.54 % vs 3.88 %, p=3/100; in B ZL 274/4306, 6.36 % vs 5.80 %, p=1/100, IT 270/4326, 6.24 % vs 5.74 %, p=2/100)."
fakta = []
skripty = ["data/results/2026-12-28_lab_wheel_vm_zvatlani/machine.py"]
soubory = ["data/results/2026-12-28_lab_wheel_vm_zvatlani/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-28_wheel_vm_zvatlani), author neon_astrolab, 28 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `wheel_vm.py` of `data/results/2026-12-24_astrolab_lab/`. It loads code of `2026-12-28_lab_wheel_vm_zvatlani`.

**Cell:** `e-step-down-on-stay` - excluded (`f66r.54`, `f66r.51`); `ring-switch-whole-or-glue` - excluded (`f66r.54`, `f66r.51`, `f85r1.30`); `unwritten-r2-fixed-slice` - excluded (`f66r.54`, `f85r1.30`); `hold-tail-step-front` - added as open (`f85r1.5`, `f85r1.3`, `f66r.51`)

**Tool.** `wheel_vm.py` was added - a universal bidirectional simulator of the real `f57v` (`data/f57v_wheel.json`, 4 rings, 68 places of the row `R2`, unwritable slots) with pluggable `OperationCard`s and a mandatory check `read(write(x)) == x`.

**Card 1 (`e-step-down-on-stay`, excluded).** Motivation `f66r.54` (`qokeeody qokeody qokeody qokar`, `2->1->1->0`; RT 187/200 unique, the prefix is read in 1 path; `PLANT` gives `90.0 %` falls). On the clean `f66r.51` the `e` goes up (`okal->okedy->qokeedy`, `0->1->2`), the same on `f85r1.1/10/18/21` (3 falls vs 4 rises). The apparent fall in B (`61.2 %`, `p=0/100`; `qok->qok` `72.2 %`) is purely the seam `-y -> q-` (`qokeedy` on `-y` pulls `qokar` with `0 e`, conversely `-r` blocks `q-`): on `qok..dy -> qok..dy` inside a line without the line end it drops to **`46.7 %` ZL (`14 vs 16`) and `50.0 %` IT (`16 vs 16`)**, on `ch/sh` it is `50.6 %`.

**Card 2 (`ring-switch-whole-or-glue`, excluded).** Switching between the glued `R1+R4` and the whole `R1`/`R4`/`R3` at the single position `turn=59` (`254.9°`) raises `f66r.54` from 2/8 (`I688`) to **6/8 words** (`qokeeody qokeody qokeody qokar sheky qokeeody`; RT 200/200 on the unique subset). The same position, however, writes only 2/9 words of `f66r.51` (`okal`, `qokal`) and 1/10 of `f85r1.30` (`otal`), the best position over the whole clean `f66r+f85r1` only `66/647 = 10.2 %`, and whole words of the wheel (34 items) do not hold the mode in B: `P(whole|whole) = 8.91 %` vs `8.76 %`, line-shuf `9.59 %` (`p=84/100` ZL, `71/100` IT).

**Card 3 (`unwritten-r2-fixed-slice`, excluded).** The unwritable slots of `R2` (`4, 9, 12, 13, 16`) as `flip_dir` / `half_turn` / `switch_ring` / `copy_whole` over a fixed 2-unit slice of the nearest item `R1/R3/R4` write `0/8` on `f66r.54`, `0/10` on `f85r1.30`, `3.2-7.9 %` of clean pages and collapse in unambiguity (`0-1/100` RT), because the 68 places of `R2` merge into 31-51 items of the rings. Condition: the copied slice must depend on the place/quarter of `R2`, not only on the nearest item.

**Card 4 (`hold-tail-step-front`, open trace).** Holding the same inner ending across the space while the front changes (`f85r1.5` `tchedy kchedy`, `kedy tedy`; `f66r.51` `okal qokal`; `f85r1.3` `otedy qotedy`; RT 145/200; `PLANT` `28.1 %` vs `15.1 %`, `p=0/50`). On `f85r1` `7/107` (`6.54 %` vs `3.88 %`, `p=3/100`; `f66r` `0/107`). In B without `AA` and without the `q`-switch (`bare_core_a != bare_core_b`) a small but stable excess holds even over the strictest null `(folio, para_idx, a[-3:])`: **ZL `274/4306` (`6.36 %` vs `5.80 %`, `p=1/100`), IT `270/4326` (`6.24 %` vs `5.74 %`, `p=2/100`)**. It stays `open` for checking concrete pairs of fronts (`ch/sh/qok/ot/ok`) on the physical wheel.
