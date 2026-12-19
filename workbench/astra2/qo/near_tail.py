"""Check the starts immediately after the four f108v departures with free intervening inputs."""

import csv
import numpy as np
from near import bind
from near import Local
from cycle import paths
from near import LIMITS
from near import depths
from near import finish
from common import folio
from common import write
from near import planned
from common import output
from near import witnesses
from near import structures
from near import make_blocks
from collections import Counter
from functools import lru_cache
from patterns import references

FLAGS = ("each38", "each40", "each45", "each52", "first38", "first40", "both", "all")
FOLLOW = ("chey qokeedy qokedy", "qotey qokeey qokeey", "qokey sheey qokeal", "chedy qokeey")


@lru_cache(None)
def details(length, values):
    arcs = dict(zip(range(length, length - 3, -1), values))
    short = 4 if length == 7 else 3
    long = short + 1
    gaps = (4, 3, 6 + int(length == 6), 5)
    after = (length + short, long, short, long, length)
    extensions = tuple(tuple(make_blocks(length, arcs, w, m) for w in arcs) for m in after)
    return arcs, structures(length, arcs), gaps, extensions


def anchor_info(length, hit):
    starts = tuple(map(int, hit["starts"].split()))
    heads = tuple(map(int, hit["heads"]))
    values = tuple(map(int, hit["arcs"]))
    _arcs, tests, gaps, ext = details(length, values)
    parts = [t[w] for t, w in zip(tests, heads)]
    ends = tuple(p + k[1] for p, k in zip(starts, parts))
    return starts, parts, ends, gaps, ext


def anchors(text, starts, parts):
    state = ({}, ())
    for i, pattern in zip(starts, parts):
        state = bind(text, i, pattern, *state)
        assert state
    return state


def tighter(length, starts, parts):
    raw = (14, 23, 18 if length == 7 else 17)
    lost = [n - 1 - p[1] for n, p in zip(raw, parts)]
    assert min(lost) >= 0
    return max((b - a + s) / cap for a, b, s, cap in zip(starts, starts[1:], lost, LIMITS))


def bridge(text, state, ends, gaps, ext, i):
    group = i if i < 4 else 0
    for start in range(ends[group] + 2, ends[group] + gaps[group] + 2):
        for pat in ext[i]:
            piece = bind(text, start, pat, *state)
            if piece:
                yield start + pat[1], piece


def test_extensions(text, ends, gaps, ext, state):
    def states(state, i):
        for after, partial in bridge(text, state, ends, gaps, ext, i):
            if i == 1:
                for p in ext[1]:
                    rest = bind(text, after + 2, p, *partial)
                    if rest:
                        yield rest
            else:
                yield partial

    left = list(states(state, 0))
    right = list(states(state, 1))
    e45 = next(states(state, 2), None)
    e52 = next(states(state, 3), None)
    first38 = bool(left) or next(states(state, 4), None) is not None
    first40 = bool(right) or next(bridge(text, state, ends, gaps, ext, 1), None) is not None
    both = all_four = False
    if left and right:
        for a in left:
            for b in states(a, 1):
                both = True
                if e45 and e52 and any(next(states(c, 3), None) for c in states(b, 2)):
                    all_four = True
                    break
            if all_four or (both and not (e45 and e52)):
                break
    return dict(zip(FLAGS, map(int, (left != [], right != [], bool(e45), bool(e52), first38, first40, both, all_four))))


def replay(text, length, hit):
    starts, parts, ends, gaps, ext = anchor_info(length, hit)
    actual = anchors(text, starts, parts)
    factor = tighter(length, starts, parts)
    return factor, test_extensions(text, ends, gaps, ext, actual)


def trial(name, local, length, n):
    table = {k: Counter() for k in ("raw", "tight", "four")}
    examples = {}
    for left in witnesses(local, length, LIMITS[0] * 4, n):
        for record in finish(local, length, left, 4):
            factor, flags = replay(local.text, length, record)
            for tag, ok in (("raw", record["factor"] <= 1), ("tight", factor <= 1), ("four", True)):
                if not ok:
                    continue
                table[tag].update(flags)
                table[tag]["n"] += 1
                if tag not in examples or sum(flags.values()) > examples[tag]["grade"]:
                    examples[tag] = dict(
                        **record,
                        adjusted=factor,
                        grade=sum(flags.values()),
                        passed=" ".join(k for k in flags if flags[k]),
                    )
    for tag, score in table.items():
        yield dict(
            book=name, length=length, distinct=n, spacing=tag, count=score["n"], **{k: score[k] for k in FLAGS}
        ), examples.get(tag)


def plant(length):
    path, arcs = next((x, a) for x, a in paths(length, (1, 2, 3), (1, 2)) if len(set(x)) == 3)
    letters = {k: bytes((np.arange(k, dtype=np.uint8) + k) % 17) for k in arcs}
    head = path[0]
    starts = []
    text = b""
    for j, m in enumerate(depths(length)):
        starts.append(len(text))
        text = planned(text, letters, arcs, head, length, m) + b"\x00"
        short = 4 if length == 7 else 3
        end = (length + short, short + 1, short, short + 1)[j]
        text = planned(text, letters, arcs, head, length, end) + b"\x00"
        if j == 1:
            text = planned(text, letters, arcs, head, length, end) + b"\x00"
    msg = {"starts": " ".join(map(str, starts)), "arcs": "".join(map(str, arcs.values())), "heads": str(head) * 4}
    factor, flags = replay(text, length, msg)
    assert factor < 1 and all(flags.values())
    return text


def checks():
    for reading in ("zl", "it", "remotefox"):
        rows = folio("f108v", reading)
        for n, ending in zip((38, 40, 45, 52), FOLLOW):
            line = rows[f"f108v.{n}"]
            phrase = ["qokeedy"] * (3 if n == 40 else 2) + ending.split()
            idx = next(i for i in range(len(line)) if [w.written for w in line[i : i + len(phrase)]] == phrase)
            assert all(w.before == " " and not w.uncertain for w in line[idx : idx + len(phrase)])
    rng = np.random.default_rng(10838)
    for length in (7, 6):
        for text in (plant(length), rng.integers(0, 2, size=45, dtype=np.uint8).tobytes()):
            site = Local(text)
            for distinct in (1, 2, 3):
                actual = {
                    (i, t, w, seq, tuple(arcs.values())) for i, t, w, seq, arcs in witnesses(site, length, 90, distinct)
                }
                target = set()
                for path, arcs in paths(length, (1, 2, 3), (1, 2)):
                    if len(set(path)) != distinct:
                        continue
                    tests = structures(length, arcs)
                    for t in range(len(text)):
                        hit = bind(text, t, tests[1][path[0]], {}, ())
                        if not hit:
                            continue
                        for first, p in tests[0].items():
                            for i in range(max(t - 90, 0), t - p[1]):
                                if bind(text, i, p, *hit):
                                    target.add((i, t, first, path, tuple(arcs.values())))
                assert actual == target, (len(actual), len(target))
    print("planted continuations and exhaustive four small texts checked", flush=True)


def run(directory):
    checks()
    with (directory / "near_books.tsv").open() as handle:
        earlier = list(csv.DictReader(handle, delimiter="\t"))
    assert not any(int(r["four"]) for r in earlier if r["mode"] == "shuffled")
    results, examples = [], []
    for i, (name, seq) in enumerate(references(), 1):
        site = Local(seq)
        for row in earlier:
            if row["book"] != name or row["mode"] != "source" or row["four"] != "1":
                continue
            for record, ex in trial(name, site, int(row["length"]), int(row["distinct"])):
                key = record["spacing"]
                results.append(record)
                if key == "raw":
                    assert bool(record["count"]) == bool(int(row["once"]))
                if ex:
                    examples.append(dict(book=name, length=row["length"], distinct=row["distinct"], spacing=key, **ex))
        if i % 5 == 0:
            print("books", i, flush=True)
    write(directory / "near_tail.tsv", results)
    write(directory / "near_tail_examples.tsv", examples)


if __name__ == "__main__":
    run(output(__doc__))
