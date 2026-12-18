"""
The one place where the paths of the raw sources stand. Every path is found from this file, never from the
working directory, so box.sources reads the same files from the root of the repo, from data/, from a folder in
/tmp (a try) and on a machine of the pool (/root/voynich/{scripts,data}).

The modules box.sources wraps (corpus, page_readings, f57v_reading ...) open their files relative to data/,
because the scripts are run from there; in_data() runs them there whatever the caller's directory.

Small data the pool's data bundle does not carry travel in the code bundle, in data/ beside this file (BUNDLED;
the runner unpacks .py, .json, .md and .tsv files under scripts/box/): the glyph angles of f57v live only there,
and papir_prepis.json is an exact copy of papir_prepis.txt (his file in the root of the repo stays where it is
and is the truth; tests/box/test_sources_bundled_data.py fails when the two part, f66r.write_paper_copy() renews
the copy).
"""

from __future__ import annotations

import os
import contextlib
from pathlib import Path
from collections.abc import Iterator

ROOT = Path(__file__).resolve().parents[3]
SCRIPTS = ROOT / "scripts"
DATA = ROOT / "data"
BUNDLED = Path(__file__).resolve().parent / "data"

ZL = DATA / "ZL3b-n.txt"
TOKENS = DATA / "corpus" / "tokens.tsv"
IT = DATA / "IT2a-n.txt"
TOKENS_IT = DATA / "corpus" / "tokens_it.tsv"
READINGS = ROOT / "remotefox" / "cteni"
WORD_READINGS = DATA / "remotefox_word_readings.tsv"
READINGS_BUNDLE = SCRIPTS / "page_readings.json"
PAPER = ROOT / "papir_prepis.txt"
PAPER_COPY = BUNDLED / "papir_prepis.json"
PAPER_PAGE = ROOT / "remotefox" / "remotefox_f66r_alt_prepis.md"
RINGS = DATA / "f57v_prstence.tsv"
GLYPH_ANGLES = BUNDLED / "f57v_glyph_angles.tsv"
F57V_SCAN = DATA / "scans" / "f57v.jpg"
F66R_COLUMNS = DATA / "f66r_sloupce.tsv"
PERIOD = DATA / "period"


def relative(path: Path) -> str:
    """The path as the repo names it (remotefox/cteni/f66r.txt), the name a Source carries."""
    return path.relative_to(ROOT).as_posix()


@contextlib.contextmanager
def in_data() -> Iterator[None]:
    before = Path.cwd()
    os.chdir(DATA)
    try:
        yield
    finally:
        os.chdir(before)
