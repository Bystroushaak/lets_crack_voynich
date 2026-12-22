# Five measurements from the clean extract: three models of the hand, `l` before `k`, and item order on ring 3 (I647 to I651)

```toml
datum = "2026-12-22"
jmeno = "clean_extract"
rodina = "clean_extract"
co = "Three models of the scribe's procedure on f57v, each a writer and a reader with a control (half_on_repeat and next_place for f85r1.5, read_on for f66r.70), a count of what follows `l` in Currier B, and a test of ring-3 item order as word order (anchor f66r.50)."
otazka = "Do these procedures write and read their anchor line and hold elsewhere better than dealt wheels; does `k` after `l` depend on the kind of space; do lines follow the order of the items of ring 3?"
mira = "Lines and signs written by the model, and the agreement of the predicted neighbour or order with the text; shares of `k` and `t` after `l` by kind of space."
nula = "Dealt k/t, dealt wheels (200 to 2,000), shuffled words within a line (200)."
kontrola = "Each model reads its anchor back (round trip); the controls use the same freedom as the model; tests 23 of 23. Result 4 recounted independently on box.sources by the wheel agent; models 1 to 3 and the item-order count not rerun there."
skript = "data/results/2026-12-22_clean_extract/models/f85r1_5_half_on_repeat.py"
verdikt = "no for 1, 2, 3 and 5; 4 is a description"
vysledek = "half_on_repeat and read_on write and read their anchors and break elsewhere; next_place does not write its anchor; item order on ring 3 is at chance on 2,347 unseen B lines; `k` after `l` across an uncertain space behaves as inside a word."
fakta = ["I647", "I648", "I649", "I650", "I651"]
skripty = ["data/results/2026-12-22_clean_extract/models/f85r1_5_half_on_repeat.py", "data/results/2026-12-22_clean_extract/models/f85r1_5_next_place.py", "data/results/2026-12-22_clean_extract/models/f66r_70_read_on.py", "data/results/2026-12-22_clean_extract/counts_after_l.py", "data/results/2026-12-22_clean_extract/counts_item_order.py"]
soubory = ["docs/f85r1_5.md", "docs/f85r1_5_models.md", "docs/f66r_70_model.md", "docs/f66r_50_item_order.md", "wheel.py", "writing.py", "data/wheel_items.tsv", "data/wheel_signs.tsv", "data/f85r1.tsv", "data/f66r.tsv"]
data_v_gitu = true
vyplneno = "22 Dec 2026"
```

A copy of the measurements made in a small, clean extract of this project. The extract carries its own copy of the wheel (`wheel.py`, `data/`); the models run from this folder with `python3 models/<name>.py`. `counts_after_l.py` and `counts_item_order.py` read the manuscript through `box.sources` and need `PYTHONPATH=../../../scripts`.

| | what | write-ups | fact |
|---|---|---|---|
| 1 | half_on_repeat, f85r1.5 | [docs/f85r1_5_models.md](docs/f85r1_5_models.md) | I647 ✖ |
| 2 | next_place, f85r1.5 | [docs/f85r1_5_models.md](docs/f85r1_5_models.md) | I648 ✖ |
| 3 | read_on, f66r.70 | [docs/f66r_70_model.md](docs/f66r_70_model.md) | I649 ✖ |
| 4 | `l` before `k` in B | [docs/f66r_70_model.md](docs/f66r_70_model.md) | I650 ⚠ |
| 5 | ring-3 item order as word order, f66r.50 | [docs/f66r_50_item_order.md](docs/f66r_50_item_order.md) | I651 ✖ |

The line f85r1.5 itself is described in [docs/f85r1_5.md](docs/f85r1_5.md).
