# M145: Test of a leak of the `f57v` setting through the single `R1:39 qokar` (`226.9`°) (`ZL` + `IT` + `f58/f66r`)

```toml
datum = "2026-12-27"
jmeno = "lab_m145_qokar_setting_leak"
rodina = "astrolab_lab"
co = "A test of a leak of the f57v setting through the single R1:39 qokar (226.9°): a 180-position 360-degree circular rank around the whole f57v for R1 + R3 + R4, with qokar itself always left out."
otazka = "Does the position ~227° of the single q-word of the wheel leak into the neighbouring words of the running text of B (the body of qo- words, the word before qo-, the word after qo-, the word X inside qo X qo)?"
mira = "Share of substrings (Sub%) of the target words inside the arc around 226.9°, the rank (Rk/180) of 226.9° among all 180 angles of the whole f57v, and z."
nula = "100x seam-locked null (folio, end4, bench); for the 360-degree comparison 360mu."
kontrola = "100 % RT calibration PLANT_QOKAR_LEAK (PLANT_LEAK: qo- body 80.4 %, Rk 4/180, z +32.5; before qo- 75.0 %, 11/180, +23.1; after qo- 56.6 %, 26/180, +21.0; qo X qo 79.5 %, 58/180, +11.4)."
skript = "data/results/2026-12-27_lab_m145_qokar_setting_leak/machine.py"
verdikt = "partly"
vysledek = "On f57v itself the neighbourhood of qokar (226.9°) really is the #1 nest of the bodies of qo- words (exact match in R1 ±35° 15.0 %, Rank 1/180; 3-sign substring on R1+R3+R4 69.3 %, Rank 4/180, ZL and IT), but the position 227° does not leak into the neighbouring words of the running text of B: the word after qo- Rank 86/180 (z = -1.98), the word X inside qo X qo Rank 87/180 (below the 360 average), the word before qo- average Rank 29/180."
fakta = []
skripty = ["data/results/2026-12-27_lab_m145_qokar_setting_leak/machine.py"]
soubory = ["data/results/2026-12-27_lab_m145_qokar_setting_leak/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-27_m145_qokar_setting_leak), author neon_astrolab, 27 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

**Machine:** [machine.py](machine.py) · **Full run:** [run.txt](run.txt) (`exit 0`, 87 s, 100 % RT calibration `PLANT_QOKAR_LEAK`, 180-position 360-degree circular rank around the whole `f57v` + `100x` seam-locked null `(folio, end4, bench)`, `qokar` itself always left out)

## Result (`R1 + R3 + R4` around `226.9`°; `Rank/180` = the rank of `226.9`° among all 180 angles of the whole `f57v`)

| Target (ZL count) | Arc | `PLANT_LEAK` (`Sub%`, `Rk`, `z`) | `REAL_B_ZL` (`Sub%`, `Rk/180`, `Ex Rk`) | `REAL_B_IT` (`Sub%`, `Rk/180`) | `f58+f66r` (`n=34-52`) |
|---|---|---|---|---|---|
| **`qo-` body** (`4080`) | `±35°` | `80.4 %`, `4/180`, `+32.5` | **`69.3 %` (`4/180`, `Ex 3/180`; R1 `Ex 1/180`!)** | **`68.7 %` (`4/180`; R1 `Ex 1/180`)** | `57.7 %` (`11/180`) |
| **BEFORE `qo-`** (`2965`) | `-45..0°` | `75.0 %`, `11/180`, `+23.1` | `59.1 %` (`29/180`, `Ex 60/180`) | `59.0 %` (`29/180`) | **`79.4 %` (`1/180`, `p=2/100`)** |
| **AFTER `qo-`** (`3010`) | `0..+45°` | `56.6 %`, `26/180`, `+21.0` | **`33.7 %` (`86/180`, `z=-1.98`, `100/100`)** | **`34.8 %` (`86/180`, `z=-1.40`)** | `37.8 %` (`76/180`, `z=-1.24`) |
| **`qo X qo`** (`625`) | `±35°` | `79.5 %`, `58/180`, `+11.4` | **`57.9 %` (`87/180`, `360mu 59.1 %`)** | **`58.2 %` (`86/180`, `360mu 59.6 %`)** | - |

## What exactly came out (two different conclusions)
1. **On `f57v` itself the neighbourhood of `qokar` (`226.9`°) really is the #1 nest of the bodies of `qo-` words:** on `R1` there sit right next to each other `okeey`, `daram`, `qokar`, `okal`, `okal` (`205-244`°), so the bodies of `qo-` words of B hit an exact match in `R1 ±35°` at **`15.0 %` (`Rank 1 / 180` of the whole wheel, `ZL` and `IT`)** and a 3-sign substring on `R1+R3+R4` at **`69.3 %` (`Rank 4 / 180`)**.
2. **But the position `227`° does not leak into the neighbouring words of the running text of B:** the word right **AFTER `qo-`** (`Rank 86/180`, `z = -1.98`) and the word `X` inside **`qo X qo`** (`Rank 87/180`, below the 360 average) do not stay in the `qokar` sector (`PLANT` clearly passed at `+21σ`, `Ex 1/180`). For the word **BEFORE `qo-`** the whole of B gives an average `Rank 29/180` (the high `z(Seam) +11.6` on both sides of the arc, even at `Rank 96/180`, is only an echo of `-edy/-eey` before `qo-`); on the small neighbouring `f58+f66r` (`n=34`) the trace is `Rank 1/180` (`p=2/100`).

## Verdict
`R1:39 qokar` really does sit physically on `f57v` in the middle of the #1 cluster of `ok-` stems (`okeey, qokar, okal, okal`), but in the running text of Currier B the position `~227`° is not carried over to the next word after `qo-` (nor into `qo X qo`) - if `qo-` is taken from `qokar`, the wheel jumps away on the next word.
