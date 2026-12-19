"""
Restore complete words on the assumption that marks never cross supplied spaces.
"""

import tempfile
import numpy as np
from common import folio
from common import write
from pathlib import Path
from common import output
from read_gate import Gate
from word_gate import Site
from word_gate import card
from word_gate import load
from zero_words import ABC
from common import capacity
from common import readings
from zero_words import CORE
from word_gate import counts
from word_gate import encode
from word_gate import kernel
from word_gate import shifts
from zero_words import split
from read_gate import SPECIAL
from typing import NamedTuple
from word_gate import blocked
from word_gate import changes
from word_gate import shuffle
from zero_test import mappings
from bodies_next import read_tsv
from word_gate import show_table
from zero_words import consensus
from collections.abc import Iterator


class Setting(NamedTuple):
    row: int
    home: int
    after: int
    gap: int


FIRST = Setting(200, 11, 11, 0)
EXAMPLE = ("qokshy", "dchdy", "shedy", "dkshey", "chefar", "otchdy", "ol", "shedar", "chdam")


def expand_sites(book: dict, marks: tuple[str, ...]) -> list[Site]:
    allowed = set(marks)
    rows = []
    for group in capacity.runs(book):
        for i, s in enumerate(group):
            if not s["word"].startswith("q"):
                continue
            words = []
            for j, t in enumerate(group[i:]):
                seq = split(t["word"][int(j == 0) :])
                if seq is None or not set(seq) <= allowed:
                    break
                words.append(t["word"])
            if words:
                rows.append(Site(s["page"], s["locus"], s["position"], tuple(words)))
    return rows


def earlier(folder: Path) -> list[Site]:
    all_rows = [r for r in read_tsv(folder / "zero_extended.tsv") if r["sample"] == "agreement"]
    data = [Site(r["page"], r["line"], int(r["start"]), tuple(r["words"].split())) for r in all_rows]
    assert [s for s in data if len(s.words) > 1] == load(folder)
    return data


def keys(base: np.ndarray, masks: np.ndarray) -> Iterator[Setting]:
    assert len(base) * 17 == len(masks)
    for k, g in zip(*np.nonzero(masks), strict=True):
        h = int(k) % 17 + 1
        for b in range(17):
            if (int(masks[k, g]) >> b) & 1:
                yield Setting(int(k) // 17, h, 1 + (h + b - 1) % 17, int(g))


def paper(base: np.ndarray, entry: Setting, command: str) -> Gate:
    return card(base[entry.row], entry.home, entry.after, entry.gap, command)


def verify_example(base: np.ndarray, item: Site, folder: Path) -> None:
    assert item.words == EXAMPLE and item.locus == "f95v1.6" and item.offset == 2
    for name in readings(item.page):
        row = folio(item.page, name)[item.locus][1:]
        assert tuple(t.written for t in row) == item.words and all(
            not t.uncertain and len(t.variants) == 1 for t in row
        )

    rows = []
    for cut in SPECIAL[:3]:
        disc = paper(base, FIRST, cut)
        top = disc.after_q
        for i, word in enumerate(item.words):
            failed = False
            ink = word if i else word[len(cut) :]
            for j, u in enumerate(split(ink)):
                p = disc.rim.index(u) + 1
                action = disc.turn(top, p, bool(i and not j))
                failed = u != action.written
                rows.append(
                    {
                        "cut": cut,
                        "word": i + 1,
                        "text": word,
                        "stroke": j + 1,
                        "top": top,
                        "mark": u,
                        "slot": p,
                        "nail": action.finger,
                        "would_write": action.written,
                        "forced": int(failed),
                        "next": action.after,
                    }
                )
                if failed:
                    break
                top = action.after
            if failed:
                break
        assert blocked(disc, item) == (i + 1, u)
    assert [(r["cut"], r["word"], r["slot"], r["mark"]) for r in rows if r["forced"]] == [
        ("q", 9, 11, "ch"),
        ("qo", 7, 12, "o"),
        ("qok", 2, 17, "d"),
    ]
    write(folder / "gate_f95.tsv", rows)


def run(folder: Path) -> None:
    base = mappings(ABC)
    ds = shifts(base)
    book = consensus()
    before = earlier(folder)
    panels = {"earlier": before, "closed": expand_sites(book, CORE), "full": expand_sites(book, ABC)}
    tests = []
    roster = []
    summary = []
    previous = set()
    with tempfile.TemporaryDirectory() as root:
        lib = kernel(root)
        for label, items in panels.items():
            longer = {(r.locus, r.offset): r.words for r in items}
            assert all(longer[r.locus, r.offset][: len(r.words)] == r.words for r in before)
            for s in items:
                tests.append(
                    {"panel": label, "page": s.page, "line": s.locus, "start": s.offset, "words": " ".join(s.words)}
                )
            cases = sorted((r for r in items if len(r.words) > 1), key=lambda s: -len(s.words))
            data = encode(cases)
            score = counts(lib, ds, data, len(cases), shuffle(cases, 0))[:, 0, 0]
            masks = changes(lib, ds, data)
            assert np.array_equal(score == 0, (masks[:, 0] & 1) != 0)
            winners = set(keys(base, masks[:, :, 2]))
            if previous:
                assert winners <= previous
            kept = {s for s in winners if s.home == s.after and s.gap == 0}
            assert kept == ({FIRST} if label != "full" else set())
            for key in sorted(winners):
                roster.append({"panel": label, **key._asdict(), "table": show_table(base[key.row])})
            count = int(score[FIRST.row * 17 + FIRST.home - 1, 2])
            print(label, len(items), len(cases), len(winners), count, flush=True)
            summary.append(
                {
                    "panel": label,
                    "sites": len(items),
                    "long": len(cases),
                    "starts_qo": sum(s.words[0].startswith("qo") for s in cases),
                    "kept": len(kept),
                    "fixed_errors": count,
                    "best": int(score[:, 2].min()),
                    "with_motion": len(winners),
                    "q": int(score[:, 0].min()),
                    "qo": int(score[:, 1].min()),
                }
            )
            previous = winners
            before = items
    assert [r["with_motion"] for r in summary] == [85, 43, 27]
    write(folder / "gate_panels.tsv", summary)
    write(folder / "gate_roster.tsv", roster)
    write(folder / "gate_sites.tsv", tests)
    witness = next(r for r in panels["full"] if r.locus == "f95v1.6" and r.offset == 2)
    verify_example(base, witness, folder)


if __name__ == "__main__":
    run(output(__doc__))
