# 2026-10-29 geo_readback3d

```toml
name = "geo_readback3d"
date = 2026-10-29
family = ""
what = "Geometric search with read-back, wave 3 on f66r with the input on ring 4 (I247)"
question = "Wave 3 (the wheel turns after the word by the count of i or e) with the letter entered on ring 4 (space 3aq4): does any machine read f66r better than the dealt wheels, above its own Timm floor + 50 bits? RemoteFox (TODO T120): 26 Oct the row of ring 2 \"it repeats 4× and maybe, as you transcribe the word, you go into further quadrants\", ring 4 \"it also has an alphabet\"; 28 Oct \"it does not have to be the Latin alphabet on 2, maybe it is on 4, but rather on 2\"."
measure = "geo_readback3's measure (geo_readback3.measure): per null family (signs, wheel, lines) the excess of every machine over its draws' mean, G; in the wheel family the excess less the machine's own Timm floor; above floor = excess - 50 bits; (a) also needs read >= 0.15."
null = "the dealt wheels, the shuffled signs of the column and the shuffled lines, each 20 draws, same code"
control = "box.control geo_readback3_floor 3aq4 (rule bd3ea022): plantC1-C4 above their dealt wheels, best machine their batch but for the unit, read back >= 0.15, above their floor + 50; every Timm seed held out below the other four's floor + 50. Beside: each full plant against its twin with the letter on the row (input 2), per power class the share told apart from input 2 and from no count step."
script = "scripts/bruteforcers/geo_readback/geo_readback3_floor.py"
scripts = ["scripts/bruteforcers/geo_readback/geo_readback3.py", "scripts/bruteforcers/geo_readback/geo_readback3_floor.py"]
commit = "4b0d4f5d"
verdict = "weak"
result = "weak, page not read; \"no\" for a nearly complete cipher in 67 of 224 classes (qonly `q` and `piece`), 157 below resolution. Check 5 of 5: plants C1–C4 above the floor + 50 +1,444.6 / +1,413.7 / +1,628.6 / +1,645.5, read back at worst 0.729, Timm left out at most −408.9. f66r 3aq4: G wheel 307.3 against max of nulls 805.9, signs 200.8 / 288.2, lines 214.5 / 336.5; excess −498.6, above the floor −548.6, last of 21, candidate 0; the prediction \"f66r inside the nulls in most classes\" holds. Power 2,240 plants, T + 50 = 1,280.1; distinguished from input 2 224 of 224; ruler weak power (x1 after / before / whole 0.12 / 0.07 / 0.69); read back median 0.74; verdict of the box weak."
facts = ["I247"]
files = ["geo_readback3d_run.txt"]
data_in_git = true
filled = "by hand"
```

Geometric search with read-back, wave 3 on f66r with the input on ring 4 (I247). Experiment write-up: [docs/EXPERIMENTS.md](../../../docs/archiv/EXPERIMENTY_do_2026-10-29.md#geometricke-hledani-se-ctenim-zpet-vlna-3-na-f66r-se-vstupem-na-prstenci-4-i247).

Files: [geo_readback3d_run.txt](geo_readback3d_run.txt) (final floor with power and f66r). Control run before f66r (local pass, only plants and Timm): [data/geo_readback3d_controls_run.txt](../../geo_readback3d_controls_run.txt).
