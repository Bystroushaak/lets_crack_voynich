"""
Restore the prefixes of the two literal open forms. Check the printed
red digit both before and after the aiin stroke, including controls.
"""

import random
from common import folio
from common import write
from one_home import use
from common import output
from one_spot import runs
from gate_copy import SEED
from one_choice import read
from one_home import LABELS
from one_ticks import FORMS
from one_ticks import PAGES
from one_ticks import SPOTS
from one_ticks import paths
from one_ticks import plain
from one_bench import SAMPLE
from one_spell import sample
from one_spot import passage
from zero_words import split
from itertools import product
from one_choice import render
from one_home import COMMANDS
from one_short import aligned
from one_spot import compiled
from one_ticks import PATTERN
from one_ticks import decipher
from collections import Counter
from one_bench import ALTERNATE
from one_bench_check import ALL
from one_choice import decisions
from one_ticks import write_line
from one_bench_check import FIXED
from itertools import permutations
from one_bench_check import offset
from one_bench_check import run_words

PERMS = tuple(permutations(FORMS))


def controls():
    rng = random.Random(SEED + 219)
    for n in range(1, 5):
        for shape in product(("a", "o", "e", "aiin"), repeat=n):
            for parts in product(FORMS, repeat=shape.count("aiin")):
                missing = iter(parts)
                s = "".join(next(missing) if t == "aiin" else t for t in shape)
                assert plain(s) == "".join(shape)
    for top in ALL:
        for forms in PERMS:
            for after in (False, True):
                for _ in range(3):
                    src = " / ".join(
                        " ".join("".join(rng.choices(LABELS + "ooooommmmeggrr", k=10)) for j in range(3))
                        for i in range(2)
                    )
                    ink, end = write_line(src, top, after, forms)
                    assert decipher(ink, top, after, forms) == (src, end)
    print("Round trips with all digits, openers and conventions verified.", flush=True)


def anchor(folder):
    for line, expected in zip(("f76v.37", "f78r.30"), PAGES, strict=True):
        for ref in ("zl", "it"):
            words = folio(line.split(".")[0], ref)[line]
            assert " ".join(w.written for w in words) == expected
            assert all(not w.uncertain and len(w.variants) == 1 and w.part == 1 for w in words)
            marks = [(j, w.before) for j, w in enumerate(words, 1) if w.before != (" " if j > 1 else "|")]
            assert marks == ([(5, ","), (11, ",")] if ref == "zl" and line == "f76v.37" else [])
    edges = []
    for left, right in product((False, True), repeat=2):
        ink = PAGES[0]
        if left:
            ink = ink.replace("ol oiiin", "oloiiin")
        if right:
            ink = ink.replace("saiin sy", "saiinsy")
        for after in (False, True):
            goods = list(paths(ink, after))
            assert goods == [(s, read(plain(ink), s)[0], p) for s, src, p in paths(PAGES[0], after)]
            edges.append(
                {
                    "left": int(left),
                    "right": int(right),
                    "after": int(after),
                    "starts": len(goods),
                    "end": goods[0][2],
                    "ink": ink,
                    "source": goods[0][1],
                }
            )
    write(folder / "bench_spaces.tsv", edges)
    prefixes = ("qoeedy lchedy chees ol o", "qokey daiin olk")
    land = []
    for s, wanted in zip(prefixes, ({29}, {42, 60}), strict=True):
        got = set()
        for cut in ("q", "qo", "qok", "qokar"):
            top = run_words({1: 1}, s.split(), FIXED, (cut,) * 68)
            got.update(top.values())
        assert got == wanted
        land.append(got)
    middle = sum(offset(w, FIXED) for w in ("dal", "chedy", "ololdal"))
    assert middle == -328

    def final(tops, d):
        return {1 + (t - 1 + d - 34) % 68 for t in tops}

    for d in range(68):
        a, b = final(land[0], d), final(land[1], d + middle)
        assert not {p % 17 for p in a}.intersection(p % 17 for p in b)
        u = 10 - 2 * d
        assert -30 + 2 * d + u == -20
        c, e = final(land[0], 3 * d + u), final(land[1], -30 + d + u + middle)
        assert not {p % 2 for p in c}.intersection(p % 2 for p in e)
    report = []
    for ink, want in zip(PAGES, ({43: 37}, {18: 37, 68: 5}), strict=True):
        tops = Counter()
        for p in ALL:
            try:
                src, end = read(plain(ink), p)
            except ValueError:
                continue
            j = next(i for i, s in enumerate(ink.split()) if s in ("chchky", "chchty"))
            prefix = " ".join(src.split()[:j])
            initial = use(prefix, p, False, LABELS)[1]
            check = 1 + (initial - 1 - 34) % 68
            tops[check] += 1
            assert render(src, p, "cht", (check,)) == (plain(ink), end)
            report.append(
                {
                    "side": "f76v" if j == 5 else "f78r",
                    "start": p,
                    "check": check,
                    "source": src,
                    "end": end,
                    "before": int(write_line(src, p) == (ink, end)),
                    "after": int(write_line(src, p, True) == (ink, end)),
                }
            )
        assert tops == want
    write(folder / "bench_anchors.tsv", report)


def hand(folder):
    summary = []
    for after in (False, True):
        for i, s in enumerate((*PAGES, SAMPLE, ALTERNATE, "qokain", "qokaiin")):
            good = list(paths(s, after))
            assert len(good) == ((37, 37, 0, 0, 37, 31) if after else (37, 5, 0, 0, 68, 0))[i]
            p = good[0][0] if good else 1
            src, end = read(plain(s), p)
            actual, stop = write_line(src, p, after)
            assert stop == end and decipher(actual, p, after) == (src, end)
            summary.append(
                {
                    "after": int(after),
                    "n": len(good),
                    "start": p,
                    "ink": s,
                    "source": src,
                    "written": actual,
                    "end": end,
                }
            )
    write(folder / "bench_ticks.tsv", summary)


def test_spots(groups, extra):
    options = [("one", 43, (43,)), ("r", 15, (15, 32, 49, 66)), ("before", 0, SPOTS[0]), ("after", 0, SPOTS[1])]
    for normalized in (False, True):
        cases = groups if not normalized else [tuple(c._replace(ink=plain(c.ink)) for c in g) for g in groups]
        trials = [passage(row) for row in runs(cases, "cht") if any(notes for c, raw, notes in row)]
        result = Counter()
        for trial in trials:
            sig = tuple(e.separate for e in trial.events)
            mask = compiled(trial.paths, options).get(sig, 0)
            for i, (tag, j, places) in enumerate(options):
                if mask & (1 << i):
                    result[tag] += 1
                    start = next(s for s, route in trial.paths.items() if tuple(v in places for v in route) == sig)
                    src, end = read(trial.text, start)
                    assert render(src, start, "cht", places) == (trial.text, end)
        yield dict(
            extra=int(extra),
            normalized=int(normalized),
            n=len(trials),
            reachable=sum(bool(t.paths) for t in trials),
            **{tag: result[tag] for tag, _, _ in options}
        )


def plain_cases(groups):
    for g in groups:
        seq = []
        for c in g:
            raw = plain(c.ink)
            if split(raw.removeprefix("q")) is None or decisions(raw, "cht")[1]:
                if seq:
                    yield tuple(seq)
                    seq = []
                continue
            seq.append(c.ink)
        if seq:
            yield tuple(seq)


def digit_trace(words):
    states = {p: p for p in ALL}
    observations = {p: [] for p in ALL}
    for ink in words:
        w = plain(ink)
        states = run_words(states, (w,), FIXED, COMMANDS)
        for match in PATTERN.finditer(ink):
            last = plain(ink[match.end() :])
            delta = offset(last, FIXED)
            for s, p in states.items():
                after = 1 + (p - 1 - delta) % 68
                before = 1 + (after - 1 + 20) % 68
                observations[s].append((match.group(), len(COMMANDS[before - 1]) - 1, len(COMMANDS[after - 1]) - 1))
    seen = set()
    for s in states:
        for i in (1, 2):
            for labels in PERMS:
                if all(labels[v[i]] == v[0] for v in observations[s]):
                    seen.add((i, labels))
    return bool(states), seen


def count(groups, extra):
    scores = Counter()
    n = 0
    eligible = 0
    for words in plain_cases(groups):
        if not any(PATTERN.search(t) for t in words):
            continue
        reachable, hits = digit_trace(words)
        if n < 12 or words in (("qokaiin",), ("qokain",)):
            for i, labels in product((1, 2), PERMS):
                assert bool(next(paths(" ".join(words), i == 2, labels), None)) == ((i, labels) in hits)
        n += 1
        eligible += int(reachable)
        scores.update(hits)
    for i, labels in product((1, 2), PERMS):
        yield {
            "extra": int(extra),
            "after": i - 1,
            "order": " ".join(labels),
            "total": n,
            "free": eligible,
            "fit": scores[i, labels],
        }


def run(folder):
    controls()
    anchor(folder)
    hand(folder)
    spots = []
    report = []
    for extra, cases in enumerate((list(sample()), list(aligned()))):
        spots.extend(test_spots(cases, extra))
        report.extend(count(cases, extra))
    write(folder / "bench_marks.tsv", spots)
    write(folder / "bench_orders.tsv", report)
    for r in spots:
        print(r, flush=True)
    for r in report:
        if r["order"] == " ".join(FORMS):
            print(r, flush=True)


if __name__ == "__main__":
    run(output(__doc__))
