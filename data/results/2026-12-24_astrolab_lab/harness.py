"""
Zero-dependency stdlib harness for astrolab-lab.

Provides fast, uniform loading of clean owner-read anchor pages (`f66r`, `f85r1`), full Currier B
corpora (`zl`, `it`), the corrected `f57v` wheel (`R3:23 tedar`) with unwritten signs flagged,
plus standard verification utilities (round-trip assert, ODD/EVEN folio split, position-matched shuffle).
"""

from __future__ import annotations

import json
import random
import re
import sys
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Iterable, Sequence


LAB_ROOT = Path(__file__).resolve().parent
DATA_DIR = LAB_ROOT / "data"
VOYNICH_ROOT = Path(__file__).resolve().parents[3]
VOYNICH_SCRIPTS = VOYNICH_ROOT / "scripts"
VOYNICH_PYTHON = VOYNICH_ROOT / ".venv/bin/python3"


def attach_voynich_box() -> Path:
    """
    Add the repository's `scripts/` to `sys.path` so lab scripts can reuse the standard
    `box` toolkit (`box.sources`, `box.control`, `box.wheel.dealt_items`, `box.plaintext.latin17`,
    `box.language`, `box.score`) without reinventing readers, dealt-ring nulls, or 17-letter Latin.
    Note: for numpy-dependent `box` helpers, run scripts with `VOYNICH_PYTHON`.
    """
    s = str(VOYNICH_SCRIPTS)
    if s not in sys.path:
        sys.path.insert(0, s)
    return VOYNICH_SCRIPTS


@dataclass(frozen=True)
class ParaLine:
    folio: str
    section: str
    para_idx: int
    line_in_para: int
    para_len: int
    locus: str
    words: tuple[str, ...]

    @property
    def pos_bucket(self) -> str:
        if self.para_len == 1:
            return "SINGLE"
        if self.line_in_para == 0:
            return "FIRST"
        if self.line_in_para == self.para_len - 1:
            return "LAST"
        if self.line_in_para == 1:
            return "SECOND"
        return "MIDDLE"

    @property
    def first_word(self) -> str:
        return self.words[0]

    @property
    def last_word(self) -> str:
        return self.words[-1]


@dataclass(frozen=True)
class CleanLine:
    locus: str
    words: tuple[str, ...]
    raw_text: str
    note: str
    para_idx: int


def folio_section(fname: str) -> str:
    m = re.match(r"f(\d+)", fname)
    if not m:
        return "OTHER"
    num = int(m.group(1))
    if 103 <= num <= 116:
        return "STARS"
    if 75 <= num <= 84:
        return "BALNEO"
    return "HERBAL_OTHER"


def load_clean(page: str = "f66r", min_words: int = 1) -> list[CleanLine]:
    """
    Load RemoteFox's verified scan reading (`f66r` or `f85r1`) from `data/<page>_clean.txt`.
    Strips inline `#` comments into `.note`, splits words on whitespace, ignores `/` drawing breaks.
    """
    path = DATA_DIR / f"{page}_clean.txt"
    lines: list[CleanLine] = []
    para_idx = 0
    in_para = False
    for raw in path.read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s:
            if in_para:
                para_idx += 1
                in_para = False
            continue
        if s.startswith("#"):
            continue
        parts = s.split("\t")
        locus = parts[0].strip()
        text = parts[1].strip() if len(parts) > 1 else ""
        note = ""
        if len(parts) > 2:
            note = " ".join(p.strip() for p in parts[2:]).lstrip("# ").strip()
        elif "#" in text:
            text, note = text.split("#", 1)
            text = text.strip()
            note = note.strip()
        toks = tuple(
            tok.strip(",")
            for tok in re.split(r"[\s/]+", text)
            if tok.strip(",") and not tok.startswith("#")
        )
        if len(toks) >= min_words:
            in_para = True
            lines.append(CleanLine(locus=locus, words=toks, raw_text=text, note=note, para_idx=para_idx))
    return lines


def load_b(reading: str = "zl", min_words: int = 3) -> dict[str, list[list[ParaLine]]]:
    """
    Load full Currier B (excluding `f57v`) grouped by folio -> paragraphs -> ParaLine.
    `reading` is `'zl'` or `'it'`.
    """
    if reading not in ("zl", "it"):
        raise ValueError(f"reading must be 'zl' or 'it', got {reading!r}")
    payload = json.loads((DATA_DIR / f"currier_b_{reading}.json").read_text(encoding="utf-8"))
    by_folio: dict[str, list[list[ParaLine]]] = {}
    for fname, paras in payload["folios"].items():
        sec = folio_section(fname)
        folio_paras: list[list[ParaLine]] = []
        for pi, raw_para in enumerate(paras):
            kept = [ln for ln in raw_para if len(ln["words"]) >= min_words]
            if not kept:
                continue
            plen = len(kept)
            plines = [
                ParaLine(
                    folio=fname,
                    section=sec,
                    para_idx=pi,
                    line_in_para=li,
                    para_len=plen,
                    locus=ln["locus"],
                    words=tuple(ln["words"]),
                )
                for li, ln in enumerate(kept)
            ]
            folio_paras.append(plines)
        if folio_paras:
            by_folio[fname] = folio_paras
    return by_folio


def load_wheel() -> dict[str, Any]:
    """
    Load the corrected `f57v` wheel (`R3:23 tedar`) including rings 1..4, centre inscriptions,
    pink/red pointers, and lists of signs/items unwritten in Currier B.
    """
    return json.loads((DATA_DIR / "f57v_wheel.json").read_text(encoding="utf-8"))


def odd_even_split(by_folio: dict[str, list[list[ParaLine]]]) -> tuple[set[str], set[str]]:
    """
    Deterministic alternating ODD (train) / EVEN (blind holdout) split over sorted folio names.
    """
    folios = sorted(by_folio.keys())
    odd = {f for i, f in enumerate(folios) if i % 2 == 0}
    even = set(folios) - odd
    return odd, even


def verify_round_trip(
    write_fn: Callable[[Any], Any],
    read_fn: Callable[[Any], Any],
    samples: Iterable[Any],
    direction: str = "write_then_read",
) -> tuple[int, int]:
    """
    Verify strict reversibility across all samples; raises AssertionError on first failure.
    - `direction='write_then_read'`: asserts `read_fn(write_fn(x)) == x`
    - `direction='read_then_write'`: asserts `write_fn(read_fn(x)) == x`
    """
    ok = 0
    tot = 0
    for x in samples:
        tot += 1
        rec = read_fn(write_fn(x)) if direction == "write_then_read" else write_fn(read_fn(x))
        assert rec == x, f"Round-trip failed at sample #{tot}: expected {x!r}, got {rec!r}"
        ok += 1
    return ok, tot


def pos_matched_shuffle(
    items: Sequence[tuple[tuple[Any, ...], Any, Any]],
    rng: random.Random,
) -> list[tuple[Any, Any]]:
    """
    Given `(group_key, src, tgt)` tuples, shuffle `tgt` strictly within each `group_key`
    (e.g. `(folio, prev_pos, next_pos)`) and return paired `(src, shuffled_tgt)` list.
    """
    groups: dict[tuple[Any, ...], list[tuple[Any, Any]]] = defaultdict(list)
    for key, src, tgt in items:
        groups[key].append((src, tgt))
    out: list[tuple[Any, Any]] = []
    for grp in groups.values():
        srcs = [s for s, _ in grp]
        tgts = [t for _, t in grp]
        rng.shuffle(tgts)
        out.extend(zip(srcs, tgts))
    return out


FAKTA_TOML = VOYNICH_ROOT / "docs" / "fakta" / "fakta.toml"


def _iter_fakta_blocks() -> Iterable[dict[str, str]]:
    """
    Lightweight block scanner over the repository's `docs/fakta/fakta.toml`
    so agents can pull exact numbers (`cisla`, `kontrola`) for specific fact codes
    without loading the 1.6 MB file into context.
    """
    import tomllib

    data = tomllib.loads(FAKTA_TOML.read_text(encoding="utf-8"))
    for entry in data.get("fakt", []):
        yield {k: str(v) for k, v in entry.items()}


def lookup_facts(codes: Sequence[str]) -> list[dict[str, str]]:
    wanted = {c.strip().upper() for c in codes}
    return [e for e in _iter_fakta_blocks() if e.get("kod", "").upper() in wanted]


def search_facts(query: str, limit: int = 12) -> list[dict[str, str]]:
    q = query.lower()
    hits = []
    for e in _iter_fakta_blocks():
        blob = " ".join(e.get(k, "") for k in ("kod", "fakt", "veta", "cisla", "kontrola")).lower()
        if q in blob:
            hits.append(e)
            if len(hits) >= limit:
                break
    return hits


def _print_fact(e: dict[str, str]) -> None:
    print(f"[{e.get('kod', '?')}] ({e.get('stav', '-')}) {e.get('fakt', '')}")
    if e.get("cisla"):
        print(f"  cisla:    {e['cisla']}")
    if e.get("kontrola"):
        print(f"  kontrola: {e['kontrola']}")
    if e.get("pozn"):
        print(f"  pozn:     {e['pozn']}")


def _cli() -> int:
    if len(sys.argv) < 3 or sys.argv[1] not in ("fact", "search"):
        print("Usage: python3 harness.py fact <CODE> [CODE...] | python3 harness.py search <query>")
        return 2
    if sys.argv[1] == "fact":
        found = lookup_facts(sys.argv[2:])
        if not found:
            print("No matching fact codes.")
            return 1
        for e in found:
            _print_fact(e)
        return 0
    query = " ".join(sys.argv[2:])
    found = search_facts(query)
    if not found:
        print(f"No facts matching {query!r}.")
        return 1
    for e in found:
        _print_fact(e)
    return 0


if __name__ == "__main__":
    raise SystemExit(_cli())
