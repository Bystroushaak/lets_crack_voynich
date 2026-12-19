"""
Find permitted passages with partial first/last strokes, including a free restart if a stroke ends at a space.
"""

import csv
import sys
import argparse
from common import folio
from common import write
from pathlib import Path
from common import PROJECT
from common import readings
from look_angles import scan
from look_angles import ANGLES
from look_angles import choices
from look_angles import anywhere

LINE = ("fochor", "oporody", "opy", "shor", "daiin", "qopchypcho", "qofol", "shol", "cfhol", "daiin")
PAIR = tuple(LINE[5:7])
TESTS = {
    "prev": tuple(LINE[4:6]),
    "next": tuple(LINE[6:8]),
    "left": tuple(LINE[4:7]),
    "right": tuple(LINE[5:8]),
    "both": tuple(LINE[4:8]),
    "shor": tuple(LINE[3:8]),
    "begin": tuple(LINE[:8]),
}


def folded(t, merge):
    return t.replace("f", "p") if merge else t


def join(table, d, words, merge=False, loose=True, reset=True):
    """Allow a clipped result at either edge. Count one point for ch and sh (neither splits)."""
    text = folded("".join(words), merge)
    n = len(text)
    spaces = {len("".join(words[:j])) for j in range(1, len(words))} if reset else set()
    live = [{} for _ in range(n)]
    live[0] = {p: () for p in range(4)}
    for j in range(n):
        if not live[j]:
            continue
        for p, path in live[j].items():
            for mark, x in table[p].items():
                q = folded(mark, merge)
                starts = range(len(mark)) if loose and not j else (0,)
                for k in starts:
                    if k and mark[k] == "h" and mark[k - 1] in "cs":
                        continue
                    finish = j + len(mark) - k
                    if finish > n:
                        if not loose or not q[k:].startswith(text[j:]):
                            continue
                        if mark[n - j + k] == "h" and mark[n - j + k - 1] in "cs":
                            continue
                    elif not text.startswith(q[k:], j):
                        continue
                    addition = (p, x, mark, k, max(0, finish - n))
                    if finish >= n:
                        return (*path, addition)
                    for other in (range(4) if finish in spaces else ((p + d) % 4,)):
                        if other not in live[finish]:
                            live[finish][other] = (*path, addition)
    return ()


def verify(track, t, d, words, merge, loose=True, reset=True):
    if not track:
        return
    visible = ""
    old = None
    for j, (p, x, mark, a, b) in enumerate(track):
        assert t[p][mark] == x
        if a:
            assert loose and j == 0
        if b:
            assert loose and j + 1 == len(track)
        if old is not None and (old + d) % 4 != p:
            assert reset and len(visible) in {len("".join(words[:k])) for k in range(1, len(words))}
        visible += mark[a : len(mark) - b]
        old = p
    assert folded(visible, merge) == folded("".join(words), merge)


def show(track):
    return " ".join(f"{p+1}.{x+1}={m}" for p, x, m, a, b in track)


def checks():
    rows = ({"rq": 0}, {"of": 0}, {"aa": 1}, {"or": 0})
    assert join(rows, 1, ("qof", "a")) and not join(rows, 1, ("qof", "a"), loose=False)
    assert join(rows, 1, ("q", "or")) and not join(rows, 1, ("q", "or"), reset=False)
    assert join(rows, 1, ("qop",), True) and not join(rows, 1, ("qop",))
    assert not join(rows, 1, ("qofe",))
    word = ("q", "of")
    assert join(rows, 1, word, reset=False) and join(rows, -1, word)
    assert not join(rows, -1, word, reset=False)
    assert not join(({"ch": 0},) * 4, 1, ("h",))
    for src in readings("f9v"):
        assert tuple(x.written for x in folio("f9v", src)["f9v.1"]) == LINE


def run(folder, root):
    checks()
    directory = root / "data" / "results" / ANGLES
    sys.path.insert(0, str(directory))
    import cost

    assert cost.HERE == directory
    with (folder / "reach_settings.tsv").open() as f:
        summary = list(csv.DictReader(f, delimiter="\t"))
    rows = []
    examples = []
    for (k, g, o, d, h), old in zip(cost.geometries(), summary, strict=True):
        assert [k, g, str(o), str(d), str(h)] == [old[j] for j in ("rule", "kind", "offset", "d", "tenths")]
        r = {s: old[s] for s in ("rule", "kind", "offset", "d", "tenths")}
        t = choices(cost.domain(k, g, o, h))
        ways = scan(t, d)
        for word in PAIR:
            assert bool(join(t, d, (word,))) == anywhere(t, d, word)
            assert bool(join(t, d, (word,), False, False)) == bool(ways(word))
        for merge in (False, True):
            name = "merged" if merge else "literal"
            for test, words, loose, reset in (
                ("pair", PAIR, True, True),
                ("carry", PAIR, True, False),
                ("exact", PAIR, False, True),
                *((key, words, True, True) for key, words in TESTS.items()),
            ):
                if test not in ("pair", "prev", "next") and not r[name + "_pair"]:
                    track = ()
                else:
                    track = join(t, d, words, merge, loose, reset)
                if track:
                    verify(track, t, d, words, merge, loose, reset)
                    examples.append(
                        {
                            **{f: r[f] for f in ("rule", "kind", "offset", "d", "tenths")},
                            "mode": name,
                            "test": test,
                            "words": " ".join(words),
                            "trace": show(track),
                            "omit_start": track[0][3],
                            "omit_end": track[-1][4],
                        }
                    )
                r[name + "_" + test] = int(bool(track))
            if not merge:
                assert r["literal_carry"] == int(old["qopchypchoqofol_part"])
                assert r["literal_exact"] == int(old["f9v_fixed"])
            else:
                assert r["merged_carry"] >= int(old["qopchypchoqopol_part"])
                assert r["merged_exact"] >= int(old["f9v_spelling"])
        rows.append(r)
    write(folder / "reach_pair.tsv", rows)
    if examples:
        write(folder / "reach_pair_examples.tsv", examples)
    for g in ("follow", "fixed"):
        print(g, [(name, sum(r[name] for r in rows if r["kind"] == g)) for name in tuple(rows[0])[5:]], flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--source", type=Path, default=PROJECT)
    a = parser.parse_args()
    run(a.out, a.source.resolve())
