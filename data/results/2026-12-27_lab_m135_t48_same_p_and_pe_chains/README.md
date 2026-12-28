# M135 (`task-48`): Autopsy of the live trace `same-P` (`99`) + a test of chains in `P`, `E` and `(P, E)`

```toml
datum = "2026-12-27"
jmeno = "lab_m135_t48_same_p_and_pe_chains"
rodina = "astrolab_lab"
co = "An autopsy of the live opus trace same-P (99/1000 off the diagonal) under the scalpel PE_FOL and a test of letter chains in P, E and (P, E) (opus/two_discs Next, with free homophones)."
otazka = "Is the trace same-P a key lock, or only the filter M <-> E -> P, and is there a 17-place chain of letters in P, E and (P, E)?"
mira = "Pair counts off the diagonal under PE_FOL (which keeps the exact pair (P, E) of every word and shuffles only the cores M inside the same (P, E) and folio) against INLINE; chain test Rep/Sh and Bey/1k per channel."
nula = "PE_FOL shuffle inside the same (P, E) and folio; plant controls PLANT_FIX and PLANT_MOV per channel."
kontrola = "100 % RT assert on all 10 plant controls (75 s run, ZL + IT); the positive controls PLANT_KEY_P and PLANT_SAMEP_LK pass PE_FOL in full (KEY_P PE_FOL 316.0 for P = qo, 402.6 for P = <empty>); chain plants: E 17p PLANT_FIX 0.47x (206.6), PLANT_MOV 0.28x (176.0); (P, E) 17p PLANT_FIX 0.40x (217.5), PLANT_MOV 0.93x (178.0)."
skript = "data/results/2026-12-27_lab_m135_t48_same_p_and_pe_chains/machine.py"
verdikt = "no"
vysledek = "The live trace same-P is closed: in qo and o the whole excess was only the filter M <-> E -> P (P = qo ZL INLINE 309.8 -> PE_FOL 10.4; P = o 91.6 -> 0.0), and the only remainder in P = <empty> is 3 pairs che->tee (z=+4.4), che->ta (+3.4), ch->ka (+3.0), the known forward seam bench -> gallows (M26/M40); together with free_homo a 17-place chain of letters, fixed or moving, is closed in M, E and (P, E) together."
fakta = []
skripty = ["data/results/2026-12-27_lab_m135_t48_same_p_and_pe_chains/machine.py"]
soubory = ["data/results/2026-12-27_lab_m135_t48_same_p_and_pe_chains/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-27_m135_t48_same_p_and_pe_chains), author neon_astrolab, 27 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`. It loads code of `2026-12-26_lab_prefix_key`.

**Machine:** [machine.py](machine.py) · **Full run:** [run.txt](run.txt) (`exit 0`, 75 s, 100 % RT `assert` on all 10 plant controls, `ZL` + `IT`)

## 1. Breakdown of the `opus` trace `same-P` (`99/1000` off the diagonal) under the scalpel `PE_FOL`
`PE_FOL` keeps the exact pair `(P, E)` of every word and shuffles only the cores `M` inside the same `(P, E)` and folio (the positive controls `PLANT_KEY_P` and `PLANT_SAMEP_LK` pass through it in full):

| Subset (`P_a == P_b == p`) | `ZL INLINE` (off) | `ZL PE_FOL` (off) | `IT PE_FOL` (off) | Positive control (`KEY_P` `PE_FOL`) |
|---|---:|---:|---:|---:|
| **`P = qo`** (`364 / 352` pairs) | `309.8` | **`10.4`** | **`15.3`** | `316.0` (`0` pairs `\|z\|>=3` in B) |
| **`P = o`** (`255 / 256` pairs) | `91.6` | **`0.0`** | `88.3` (`GLB 0.0`) | - (`0` pairs `\|z\|>=3` in B) |
| **`P = <empty>`** (`387 / 403` pairs) | `206.9` | **`287.8`** | **`183.1`** | `402.6` (B: only `che->tee/ta`, `ch->ka`!) |

- **Conclusion on `same-P`:** in `qo` and `o` the whole excess was only the filter `M <-> E -> P` (`qokain` ends `-in`, so it cannot stand before `qo`, whereas `qokeedy` ends `-dy`). The only remainder in `P = <empty>` is exactly 3 pairs `che->tee (z=+4.4)`, `che->ta (+3.4)`, `ch->ka (+3.0)` - that is, the known forward seam **bench -> gallows (`M26/M40`)**, because only `<empty>` mixes benches and gallows at the same `(P, E)`. There is no key lock behind `same-P`.

## 2. Test of a chain of letters in `P`, `E` and `(P, E)` (`opus/two_discs` Next, with free homophones)

| Channel (of all words) | `B ZL / IT` (`Rep/Sh`, `Bey/1k`) | `PLANT_FIX` (`Rep/Sh`, `Bey/1k`) | `PLANT_MOV` (`Rep/Sh`, `Bey/1k`) | Verdict |
|---|---|---|---|---|
| **`P`** (`7` types, `20.7k`) | `0.98x`, `10.3 / 9.4` (after the `E` seam `3.6/4.6`) | `6p`: `0.79x`, `25.5` (`Tot 1761` vs `377`) | `6-7p`: `1.01x`, `0.6-1.5` | `FIX` fails; `MOV(6-7)` below the power threshold |
| **`E`** (`17` places, `20.5k`) | `1.05x`, `20.7 / 19.4` | **`17p`: `0.47x`, `206.6`** (`10p`: `0.46x`, `80.8`) | **`17p`: `0.28x`, `176.0`** (`10p`: `0.89x`, `5.3`) | **17p fixed and moving fails hard (`9-10x`)** |
| **`(P, E)`** (`17` places, `13.9k`) | `1.01x`, `46.1 / 45.5` | **`17p`: `0.40x`, `217.5`** | **`17p`: `0.93x`, `178.0`** | **17p fixed and moving fails hard (`4-5x`)** |

## Verdict
The live trace `same-P` is fully closed (the `M<->E->P` filter + the seam bench->gallows). Together with `free_homo` a 17-place chain of letters (fixed and moving, even with free homophones) is closed in `M`, `E` and `(P, E)` together.
