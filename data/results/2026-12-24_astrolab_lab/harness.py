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
    Add `~/public/tmp/voynich/scripts` to `sys.path` so lab scripts can reuse the standard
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


# The main repo is renaming the keys of fakta.toml from Czech to English; both spellings are read.
FACT_TABLES = ("fact", "fakt")
FACT_KEY_ALIASES = {
    "kod": "code",
    "stav": "state",
    "sekce": "section",
    "fakt": "fact",
    "veta": "sentence",
    "cisla": "numbers",
    "kontrola": "check",
    "poznamka": "note",
    "pozn": "note",
}


def _iter_fakta_blocks() -> Iterable[dict[str, str]]:
    """
    Lightweight block scanner over `~/public/tmp/voynich/docs/fakta/fakta.toml`
    so agents can pull exact numbers (`numbers`, `check`) for specific fact codes
    without loading the 1.6 MB file into context.

    Every entry is yielded with the English key names, whichever spelling the file uses.
    """
    import tomllib

    data = tomllib.loads(FAKTA_TOML.read_text(encoding="utf-8"))
    for table in FACT_TABLES:
        for entry in data.get(table, []):
            yield {FACT_KEY_ALIASES.get(k, k): str(v) for k, v in entry.items()}


def lookup_facts(codes: Sequence[str]) -> list[dict[str, str]]:
    wanted = {c.strip().upper() for c in codes}
    return [e for e in _iter_fakta_blocks() if e.get("code", "").upper() in wanted]


def search_facts(query: str, limit: int = 12) -> list[dict[str, str]]:
    q = query.lower()
    hits = []
    for e in _iter_fakta_blocks():
        blob = " ".join(e.get(k, "") for k in ("code", "fact", "sentence", "numbers", "check", "note")).lower()
        if q in blob:
            hits.append(e)
            if len(hits) >= limit:
                break
    return hits


def _print_fact(e: dict[str, str]) -> None:
    print(f"[{e.get('code', '?')}] ({e.get('state', '-')}) {e.get('fact') or e.get('sentence', '')}")
    if e.get("numbers"):
        print(f"  numbers: {e['numbers']}")
    if e.get("check"):
        print(f"  check:   {e['check']}")
    if e.get("note"):
        print(f"  note:    {e['note']}")


PRIOR_SYNONYMS: tuple[tuple[str, ...], ...] = (
    ("ring", "rings", "disc", "discs", "disk", "kruh", "prstenec", "prstenc", "kotouc"),
    ("bench", "benches", "benched", "lavic", "cxh", "ckh", "cth", "cph", "cfh"),
    ("gallows", "sibenic", "vysoky"),
    ("seam", "sev", "svu", "svem", "mezera", "space"),
    ("margin", "okraj", "left", "right", "end"),
    ("leaf", "folio", "list", "strank", "page", "bifolium"),
    ("pointer", "beak", "beaks", "zobacek", "zoback", "sipk"),
    ("slice", "slicing", "cut", "cuts", "rez", "kraj", "krájen"),
    ("unwritten", "nepsan", "169", "170", "171", "172"),
    ("line", "lines", "radek", "radk"),
    ("para", "paragraph", "odstav"),
    ("turn", "turns", "rotat", "otoc", "otac", "rotor"),
    ("step", "steps", "krok"),
    ("autokey", "autoklic"),
    ("table", "tabulk", "row", "rows", "rad"),
    ("ending", "endings", "suffix", "koncov"),
    ("prefix", "front", "predek", "predpon"),
    ("core", "stem", "jadr", "kmen"),
    ("toggle", "switch", "prepin", "flag", "priznak", "state", "stav"),
    ("repeat", "repeats", "double", "zdvoj", "opak", "echo", "ozven"),
)

PRIOR_STOPWORDS: frozenset[str] = frozenset(
    {
        "the", "and", "for", "with", "from", "that", "this", "into", "over", "under", "test", "check",
        "build", "run", "cell", "open", "fable", "neon", "opus", "clean", "word", "words", "text",
        "pro", "nad", "pod", "jak", "kde", "kdy", "jen", "bez", "ale", "jako", "nebo", "jsou", "bylo",
        "task", "claim", "vs", "by", "on", "in", "of", "to", "is", "as", "at", "or", "an", "be", "not",
    }
)


def _prior_concept_groups(query: str) -> list[tuple[str, ...]]:
    """
    Tokenize a query, strip stopwords, and expand each token with its CZ/EN Voynich synonym group.
    """
    import re
    import unicodedata

    norm = unicodedata.normalize("NFKD", query).encode("ascii", "ignore").decode("ascii").lower()
    raw_tokens = [t for t in re.findall(r"[a-z0-9_]{2,}", norm) if t not in PRIOR_STOPWORDS]
    groups: list[tuple[str, ...]] = []
    seen_groups: set[tuple[str, ...]] = set()
    for tok in raw_tokens:
        matched_grp = None
        for grp in PRIOR_SYNONYMS:
            if any(tok == g or (len(g) >= 4 and tok.startswith(g)) or (len(tok) >= 4 and g.startswith(tok)) for g in grp):
                matched_grp = grp
                break
        g = matched_grp if matched_grp is not None else (tok,)
        if g not in seen_groups:
            seen_groups.add(g)
            groups.append(g)
    return groups


def _score_prior_text(text: str, groups: list[tuple[str, ...]]) -> int:
    import unicodedata

    low = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii").lower()
    return sum(1 for grp in groups if any(term in low for term in grp))


def search_prior(
    query: str,
    limit_each: int = 8,
    include_runs: bool = True,
    compact: bool = False,
) -> int:
    """
    Concept-scored prior-art search across TABLE.toml, runs/*/*/RESULT.md, and main fakta.toml
    with CZ/EN Voynich synonym expansion.
    """
    import tomllib

    groups = _prior_concept_groups(query)
    if not groups:
        return 1
    min_score = 1 if len(groups) == 1 else max(2, min(len(groups), 2))

    hits_total = 0

    table_path = LAB_ROOT / "TABLE.toml"
    table_hits: list[tuple[int, dict]] = []
    if table_path.exists():
        data = tomllib.loads(table_path.read_text(encoding="utf-8"))
        for op in data.get("operation", []):
            blob = " ".join(str(op.get(k, "")) for k in ("id", "status", "kind", "when", "do", "places", "run"))
            sc = _score_prior_text(blob, groups)
            if sc >= min_score:
                table_hits.append((sc, op))
    table_hits.sort(key=lambda x: (-x[0], x[1].get("status", "") == "excluded", x[1].get("id", "")))
    if not compact or table_hits:
        print(f"=== TABLE.toml ({len(table_hits)} hits, min {min_score}/{len(groups)} concepts) ===")
        for sc, op in table_hits[:limit_each]:
            print(f"  [{sc}/{len(groups)} {op.get('status')}] {op.get('id')} ({op.get('places', [])}) — {op.get('do', '')[:110]}")
    hits_total += len(table_hits)

    if include_runs:
        runs_dir = LAB_ROOT / "runs"
        run_hits: list[tuple[int, str, str]] = []
        if runs_dir.exists():
            for res in sorted(runs_dir.glob("*/*/RESULT.md"), reverse=True):
                txt = res.read_text(encoding="utf-8", errors="ignore")
                rel = str(res.relative_to(LAB_ROOT))
                sc = _score_prior_text(f"{rel} {txt}", groups)
                if sc >= min_score:
                    first_lines = [ln.strip() for ln in txt.splitlines() if ln.strip()][:2]
                    run_hits.append((sc, rel, " | ".join(first_lines)[:130]))
        run_hits.sort(key=lambda x: (-x[0], x[1]))
        print(f"\n=== runs/*/RESULT.md ({len(run_hits)} hits) ===")
        for sc, rel, snippet in run_hits[:limit_each]:
            print(f"  [{sc}/{len(groups)}] {rel}: {snippet}")
        hits_total += len(run_hits)

    fakta_hits: list[tuple[int, dict[str, str]]] = []
    if FAKTA_TOML.exists():
        for e in _iter_fakta_blocks():
            blob = " ".join(e.get(k, "") for k in ("code", "fact", "sentence", "numbers", "check", "note"))
            sc = _score_prior_text(blob, groups)
            if sc >= min_score:
                fakta_hits.append((sc, e))
    fakta_hits.sort(key=lambda x: (-x[0], x[1].get("code", "")))
    if not compact or fakta_hits:
        print(f"\n=== main fakta.toml ({len(fakta_hits)} hits, top {limit_each}) ===")
        for sc, e in fakta_hits[:limit_each]:
            if compact:
                title = e.get("fact") or e.get("sentence", "")
                print(f"  [{sc}/{len(groups)} {e.get('code', '?')}] ({e.get('state', '-')}) {title[:120]}")
            else:
                print(f"  ({sc}/{len(groups)} concepts)")
                _print_fact(e)
    hits_total += len(fakta_hits)

    return 0 if hits_total else 1


def _cli() -> int:
    if len(sys.argv) < 3 or sys.argv[1] not in ("fact", "search", "prior"):
        print(
            "Usage: python3 harness.py fact <CODE...> | search <query> | prior <query>"
        )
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
    if sys.argv[1] == "prior":
        return search_prior(query)
    found = search_facts(query)
    if not found:
        print(f"No facts matching {query!r}.")
        return 1
    for e in found:
        _print_fact(e)
    return 0


if __name__ == "__main__":
    raise SystemExit(_cli())
