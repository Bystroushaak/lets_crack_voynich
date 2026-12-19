"""
Prove local separation at the held e, test the physical outputs, and count written words with fixed markers.
"""

import random
from aqua import ink
from aqua import pen
from aqua import read
from aqua import NAMES
from aqua import TABLE
from aqua import heads
from aqua import HEADER
from aqua import convert
from common import folio
from common import write
from pathlib import Path
from common import output
from common import latin17
from common import capacity
from common import readings
from itertools import product
from look_check import sample
from collections import Counter
from bodies_next import read_tsv
from look_check import POSITIONS
from zero_words import consensus
from itertools import permutations
from collections import defaultdict

SEED = 390475
FORMS = ("qokedy", "qokeedy", "qotedy", "qoteedy", "chedy", "cheedy")
EXAMPLE = "qokeedy qokeedy qokedy qokedy qokeedy"
POLICIES = ("actual", "reverse", "always_qo", "always_y", "bare")


def verify(folder: Path) -> None:
    assert sorted(NAMES) == sorted(latin17.LETTERS17)
    assert "".join(NAMES[i - 1] for i in (16, 1, 1, 10, 16)) == "accua"
    physical = {
        (int(r["pointer"]), int(r["slot"])): tuple(r["options"].split()) for r in read_tsv(folder / "look_domains.tsv")
    }
    for p, row in enumerate(TABLE, 1):
        for x, t in enumerate(row, 1):
            assert t in physical[p, x]
        assert all(not a.startswith(b) for a, b in permutations(row, 2))
    assert physical[4, 1] == ("e", "ee", "eey")
    assert [i for i, t in enumerate(TABLE[2], 1) if t.startswith("e")] == [4]
    assert [t for t in TABLE[2] if t.startswith("y")] == ["yv", "yar", "yd"]
    assert [i for i, t in enumerate(TABLE[0], 1) if t[0] in "kt"] == list(HEADER)
    assert not any(t.startswith("q") or t[:2] in ("yk", "yt") or t == "y" for t in TABLE[0])
    assert TABLE[1][0] == "qo" and TABLE[1][15] == "y"
    trials = Counter()
    for after in ("", "l", "y"):
        for n in range(1, 4):
            for path in product(POSITIONS, repeat=n):
                strokes = pen(path, after)
                assert read(ink(strokes), after) == path
                trials["heads"] += 1
    # Slot 1 on P4. A single e can only be extended with another e in the escape case.
    for n in range(4):
        for tail in product(POSITIONS, repeat=n):
            path = (16, 1, *tail)
            strokes = pen(path, "l")
            held = strokes[2]
            assert held.arm == 4 and held.place == 1
            rest = ink(strokes[2:])
            want = "eey" if rest.startswith("eeye") else "ee" if rest.startswith("ee") else "e"
            assert held.ink == want
            if n == 3:
                assert not any(t.startswith(rest) and len(rest) < len(t) for t in ("ee", "eeye"))
            assert read(ink(strokes), "l") == path
            trials[held.ink] += 1
    rng = random.Random(SEED)
    for _ in range(120):
        names = "".join(rng.sample(NAMES, 17))
        msg = " ".join("".join(rng.choices(names, k=rng.randint(1, 32))) for _ in range(100))
        prev = rng.choice(("", "l", "y"))
        assert convert(convert(msg, False, prev, names), True, prev, names) == msg
    for path in ((16, 1, 1, 4, 16) * 55, (16, 1, 4, 16) * 55, (1, 1, 1) * 90):
        assert read(ink(pen(path))) == path
    assert convert("acua acua accua", after="l") == "ykedy qokedy qokeedy"
    assert convert(EXAMPLE, True) == "accua accua acua acua accua"
    for src in readings("f75r"):
        row = folio("f75r", src)["f75r.38"]
        assert " ".join(t.written for t in row[:5]) == EXAMPLE
    assert convert("ace", after="l") == "ykeeye" and convert("acc", after="l") == "ykee"
    assert read("ykedy", "y") is None and read("qokedy", "l") is None and read("kedy", "l") is None
    assert not read("chodal", "y")
    assert read("dal", "y") == (8,)
    print("Round trips, planted collisions and measured physical contacts", trials, flush=True)
    records = []
    for msg, prev in (
        ("acua", "l"),
        ("acua", "y"),
        ("accua", "y"),
        ("ace", "y"),
        ("acc", "y"),
        ("tcua", "y"),
        ("tccua", "y"),
        ("ocua", "y"),
        ("occua", "y"),
    ):
        path = tuple(NAMES.index(c) + 1 for c in msg)
        strokes = pen(path, prev)
        for j, s in enumerate(strokes, 1):
            assert s.ink in physical[s.arm, s.place]
            records.append(
                {
                    "input": msg,
                    "after": prev,
                    "no": j,
                    "pointer": s.arm,
                    "slot": s.place,
                    "taken": "".join(NAMES[i - 1] for i in s.used) or "-",
                    "mark": s.ink,
                    "word": ink(strokes),
                }
            )
    write(folder / "aqua_trace.tsv", records)


def headword(word: str) -> tuple[str, str] | None:
    for marker in ("qo", "y", ""):
        base = word[len(marker) :]
        if word.startswith(marker) and base.startswith(("k", "t")):
            return marker, base
    return None


def tags(previous: str) -> dict[str, str]:
    actual = heads(previous)
    return dict(zip(POLICIES, (actual, "qo" if actual == "y" else "y", "qo", "y", ""), strict=True))


def audit(group: str, rows: list[tuple[str, ...]], line_start: bool, sites: list[dict]) -> dict:
    scores = Counter()
    heads_by = defaultdict(Counter)
    ok_examples = []
    for words in rows:
        possible = True
        for i, w in enumerate(words):
            if not line_start and not i:
                continue
            last = words[i - 1][-1] if i else ""
            scores["total"] += 1
            path = read(w, last)
            if path:
                scores["read"] += 1
                if w not in FORMS:
                    scores["other_read"] += 1
            else:
                possible = False
            if w not in FORMS:
                scores["other"] += 1
            opening = headword(w)
            if not opening:
                continue
            used, body = opening
            acceptable = read("qo" + body, "y")
            assert bool(path) == bool(acceptable and used == heads(last))
            group_last = "start" if not last else last if last in ("y", "l", "n", "r") else "other"
            for which in ("visible", "parseable"):
                if which == "parseable" and not acceptable:
                    continue
                for bucket in ("all", group_last):
                    tally = heads_by[which, bucket]
                    tally["total"] += 1
                    tally["found_" + used] += 1
                    for name, tag in tags(last).items():
                        tally[name] += tag == used
        if line_start and possible and len(words) > 1:
            ok_examples.append(" ".join(words))
    for (which, last), t in sorted(heads_by.items()):
        sites.append(
            {
                "sample": group,
                "scope": which,
                "previous": last,
                **{v: t[v] for v in ("total", "found_qo", "found_y", "found_", *POLICIES)},
            }
        )
    return {
        "sample": group,
        **{k: scores[k] for k in ("total", "read", "other", "other_read")},
        "lines": len(rows) if line_start else "-",
        "complete_multi": len(ok_examples) if line_start else "-",
        "longest": max(ok_examples, key=lambda s: len(s.split()), default=""),
    }


def run(folder: Path) -> None:
    verify(folder)
    sites = []
    totals = []
    for src in ("zl", "it"):
        data = list(sample(src))
        for index, label in enumerate(("even", "odd")):
            totals.append(audit(src + "_" + label, [row for loc, n, row in data if n == index], True, sites))
    clean = [tuple(t["word"] for t in run) for run in capacity.runs(consensus())]
    totals.append(audit("agreement", [row for row in clean if len(row) > 1], False, sites))
    for r in totals:
        print(*r.values())
    for r in sites:
        if r["sample"] == "agreement":
            print(*r.values())
    write(folder / "aqua_counts.tsv", totals)
    write(folder / "aqua_heads.tsv", sites)


if __name__ == "__main__":
    run(output(__doc__))
