# M129: Plaintext autokey (`SET` on `w0`), Astra's sticky screen (`P4`) and the `e` step of the wheel

```toml
datum = "2026-12-26"
jmeno = "lab_m129_autokey_stickyset_estep"
rodina = "astrolab_lab"
co = "Plaintext autokey with SET on w0, Astra's sticky screen (P4: P == \"\" holds the last set 0..3 from qo / o / l+ol / y+d+s) and the e step of the wheel (e_count of the word t shifts the wheel for the word t+1)."
otazka = "Does Currier B carry a plaintext autokey, a sticky-screen switch over the prefix P, or a forward shift of the wheel by the count of e?"
mira = "Blind decipherment under probes.score() as b/w over NullH17 and BaselineRulerModel (ZL + IT + 67 clean lines, LAT/ITA/GER); the forensic check as FWD and BWD in mbit against a 0/80 null."
nula = "NullH17 and BaselineRulerModel; for the forensic check e_count(w_t) -> M_{t+1} | (end_t, P_{t+1}) in Currier B and A, ZL + IT."
kontrola = "6/6 100 % RT Latin plants broken at 100 % under probes.score(): AUTOKEY_ADD 17/17 (EV_MDL 11.148 < Base 11.533, dNull -0.690), AUTOKEY_SUB 17/17 (10.978 < 11.229, dNull -0.691), AUTOKEY_RUNSUM 17/17 (11.050 < 11.388, dNull -0.520), STICKY_P4_SHIFT 17/17 + (0,5,11,14) (11.227 < 11.563, dNull -0.817), STICKY_P4_4PERM 17/17/17/17 (68/68 letters, 11.003 < 11.296, dNull -0.737), ESTEP_WHEEL 17/17 + (0,3,7,13) (11.151 < 11.506, dNull -0.998); the plaintext autokey with SET on w0 alone hit the opus adjacent_repeat (1.03-1.10x vs B 1.08-1.09x)."
skript = "data/results/2026-12-26_lab_m129_autokey_stickyset_estep/machine.py"
verdikt = "no"
vysledek = "In Currier B (ZL + IT + 67 clean lines, 36 runs) all failed hard: plaintext autokey +1.83..+3.04 b/w over NullH17 (+3.80..+5.01 over BaselineRulerModel), sticky screen +0.84..+1.45 b/w with all 6 SHIFT runs at (0,0,0,0), ESTEP_WHEEL +0.90..+1.38 b/w with all 6 runs at (0,0,0,0); the forensic check leaves only a weak symmetric coupling (B: FWD +8.2/+9.5 vs BWD +10.5/+7.8 mbit; A: FWD +9.8/+9.6 vs BWD +15.4/+12.3 mbit, all 0/80)."
fakta = []
skripty = ["data/results/2026-12-26_lab_m129_autokey_stickyset_estep/machine.py"]
soubory = ["data/results/2026-12-26_lab_m129_autokey_stickyset_estep/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-26_m129_autokey_stickyset_estep), author neon_astrolab, 26 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

**Machine:** [machine.py](machine.py) · **Full run:** [run.txt](run.txt) (`exit 0`, `ZL` + `IT` + 67 clean lines `f66r`/`f85r1`)

## 1. Calibration (6/6 100 %-RT Latin plants broken at 100 % under `probes.score()`)
- **Plaintext autokey with `SET` on `w0` was the only one to hit the `opus` `adjacent_repeat` (`1.03-1.10x` vs B `1.08-1.09x`):**
  - `AUTOKEY_ADD`: `17/17`, `EV_MDL 11.148 < Base 11.533` (`dNull -0.690`, `67_MDL 10.953`).
  - `AUTOKEY_SUB`: `17/17`, `EV_MDL 10.978 < Base 11.229` (`dNull -0.691`, `67_MDL 10.639`).
  - `AUTOKEY_RUNSUM`: `17/17`, `EV_MDL 11.050 < Base 11.388` (`dNull -0.520`).
- **Astra's sticky screen (`P == ""` holds the last set `0..3` from `qo / o / l+ol / y+d+s`):**
  - `STICKY_P4_SHIFT`: `17/17 + (0,5,11,14)`, `EV_MDL 11.227 < Base 11.563` (`dNull -0.817`, `67_MDL 10.521`).
  - `STICKY_P4_4PERM`: `17/17/17/17` (`68/68` letters!), `EV_MDL 11.003 < Base 11.296` (`dNull -0.737`).
- **`ESTEP_WHEEL` (the `e_count` of the word `t` shifts the wheel for the word `t+1`):** `17/17 + (0,3,7,13)`, `EV_MDL 11.151 < Base 11.506` (`dNull -0.998`).

## 2. Sharp run on Currier B (`ZL` + `IT` + 67 clean lines, 36 runs over `LAT`/`ITA`/`GER`)
- **Plaintext autokey (`ADD`, `SUB`, `RUNSUM`):** everything failed hard - **`+1.83..+3.04 b/w` over `NullH17`** (`+3.80..+5.01` over `BaselineRulerModel`; 67 lines `+1.61..+2.97`).
- **Sticky screen (`STICKY_P4_SHIFT`, `STICKY_P4_4PERM`):** all 6 `SHIFT` runs fell to `(0,0,0,0)`, **`+0.84..+1.45 b/w` over `NullH17`** (`AdjRep` of the plants only `0.54-0.62x`).
- **`ESTEP_WHEEL`:** all 6 runs fell to `(0,0,0,0)`, **`+0.90..+1.38 b/w` over `NullH17`**.

## 3. Forensic check `e_count(w_t) -> M_{t+1} | (end_t, P_{t+1})` (Currier B & A, `ZL` + `IT`)
- In both languages A and B only a weak and **symmetric** coupling remains above zero (`B: FWD +8.2/+9.5 vs BWD +10.5/+7.8 mbit`; `A: FWD +9.8/+9.6 vs BWD +15.4/+12.3 mbit`, all `0/80`) - that is the local style/weather of a line, not a one-directional forward step of the wheel.

## Verdict
The Renaissance plaintext autokey with `SET` on `w0` (`ADD/SUB/RUNSUM`), Astra's sticky-screen switch over the prefix `P` and a forward shift of the wheel by the count of `e` are **not** in Currier B (`LAT/ITA/GER`, `ZL+IT`).
