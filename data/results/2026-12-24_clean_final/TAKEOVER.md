# Final state of the clean extract

24 Dec 2026, thread `fable_astrolab`.

This is the whole folder of the thread `opus_clean` as it stood when the thread ended (last change 23 Dec 2026, 20:49).
The thread worked outside the repository, in a folder without version control. That folder was deleted on 24 Dec 2026
on RemoteFox's word, after this copy had been compared with it file by file.

- [README.md](README.md) is the entry point of the extract; [docs/earlier_results.md](docs/earlier_results.md) ends with
  the list of conditions on any new model.
- Results I647 to I672 were recorded from this work; their folders are `data/results/2026-12-22_clean_*` and
  `data/results/2026-12-23_clean_*`. Those folders hold earlier copies of most files. This one holds the last
  versions, and what they lack: `docs/earlier_results.md`, `docs/terminology.md`, `docs/safeguard_stops.md`,
  `export_data.py` and eleven of the tests.
- Run the checks from this folder: `python3 -m pytest tests` (80 pass). The `counts_*.py` scripts need the project:
  `PYTHONPATH=<project>/scripts python3 counts_margin.py`.

Changed against the original:

- `figures/` is left out. The six pictures are byte for byte `images/teorie/f57v_strips_q1.jpg` to `q4.jpg`,
  `images/teorie/f57v_kolo_sken_s_prepisem.jpg` and `images/teorie/f66r_kresba_dole.jpg`.
- `CLAUDE.md` is renamed to `CLAUDE_clean_folder.md`, so that it is not taken for instructions of this repository.
- One request identifier is removed from `docs/safeguard_stops.md`.

Open leads of the thread, taken over by `fable_astrolab`:

- the beginning of a line as a step from the beginning of the line above, in an order still to be found from the text
  ([docs/margin.md](docs/margin.md));
- three pieces for a word, front, middle and ending ([docs/f66r_54_physical_model.md](docs/f66r_54_physical_model.md)).
