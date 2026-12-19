"""
Keep the printed key and ordinary movements. Try a visible rule for
leaving the next bench open. Read both spellings the same way.
"""

import random
from common import write
from common import output
from gate_copy import SEED
from one_choice import read
from one_spell import turns
from one_bench import ORDERS
from one_bench import SAMPLE
from one_spell import sample
from zero_words import split
from one_choice import render
from one_home import COMMANDS
from typing import NamedTuple
from collections import Counter
from functools import lru_cache
from one_bench import ALTERNATE
from one_bench_check import ALL
from one_choice import decisions
from one_bench_check import FIXED
from one_bench_check import offset
from collections import defaultdict
from one_bench_check import run_words

WORDS = frozenset(("chcthy", "chtchy", "chchty", "chty", "chckhy", "chkchy", "chchky", "chky"))


class Event(NamedTuple):
    loc: str
    word: str
    plain: str
    pos: int
    separate: bool
    prior: bool


class Trial(NamedTuple):
    text: str
    events: tuple
    paths: dict


def rules():
    yield "always", 0, frozenset()
    yield "never", 0, frozenset(ALL)
    for p in ALL:
        yield "one", p, frozenset((p,))
    for j in range(1, 18):
        yield "letter", j, frozenset(range(j, 69, 17))
    for j in range(4):
        for kind, n in (("quarter", 17), ("half", 34)):
            yield kind, j + 1, frozenset(i for i in ALL if (i - 1 - 17 * j) % 68 < n)
    for j in range(2):
        yield "alternate", j + 1, frozenset(i for i in ALL if (i - 1) // 17 % 2 == j)


@lru_cache(None)
def prepare(ink, order):
    try:
        raw, notes = decisions(ink, order)
    except ValueError:
        return None
    if split(raw.removeprefix("q")) is None or not turns((raw,)):
        return None
    return raw, notes


def runs(cases, order):
    for group in cases:
        row = []
        for c in group:
            data = prepare(c.ink, order)
            if data:
                row.append((c, *data))
            elif row:
                yield row
                row = []
        if row:
            yield row


def passage(row):
    states = {p: p for p in ALL}
    ask = []
    history = {p: [] for p in ALL}
    prior = False
    for c, raw, notes in row:
        states = run_words(states, (raw,), FIXED, COMMANDS)
        for pos, join in notes:
            ask.append(Event(c.addr(), c.ink, raw, pos, not join, prior))
            d = offset(raw[pos:], FIXED)
            for s, p in states.items():
                history[s].append(1 + (p - 1 - d) % 68)
        prior = prior or c.ink.startswith("q")
    return Trial(" ".join(c.ink for c, _, _ in row), tuple(ask), {s: tuple(history[s]) for s in states})


def compiled(paths, policies):
    """For each pattern of spelling choices, a bit per compatible writer."""
    result = defaultdict(int)
    for route in sorted(set(paths.values())):
        for i, (_, _, places) in enumerate(policies):
            result[tuple(v in places for v in route)] |= 1 << i
    return dict(result)


def sanity():
    policies = list(rules())
    assert len({m for a, b, m in policies}) == len(policies)
    for p in ALL:
        trial = compiled({1: (p, p)}, policies)
        assert not trial.get((False, True), 0)
        assert trial[(True, True)] & (1 << (p + 1))
        assert not trial[(False, False)] & (1 << (p + 1))
    for order in ORDERS:
        for ink in (SAMPLE, ALTERNATE):
            _raw, ((_j, joined),) = decisions(ink, order)
            assert joined
            src, end = read(ink, 1, order)
            assert render(src, 1, order) == (ink, end)
            start = 27 if ink == SAMPLE else 2
            top = 1 + (start - 1 - 34) % 68
            assert render(src, 1, order, (top,)) != (ink, end)
    print("Planted positive and negative marks verified.")


def outcomes(trials, policies, order):
    events = []
    for trial in trials:
        signature = tuple(e.separate for e in trial.events)
        hit = compiled(trial.paths, policies).get(signature, 0)
        if trial.paths:
            for start in (min(trial.paths), max(trial.paths)):
                src, end = read(trial.text, start, order)
                for i in (0, 1, trial.paths[start][0] + 1):
                    places = policies[i][-1]
                    works = render(src, start, order, places) == (trial.text, end)
                    assert works == all(
                        (p in places) == e.separate for e, p in zip(trial.events, trial.paths[start], strict=True)
                    )
                    assert not works or hit & (1 << i)
        for i, e in enumerate(trial.events):
            tops = sorted({way[i] for way in trial.paths.values()})
            events.append(
                {
                    "order": order,
                    "where": e.loc,
                    "ink": e.word,
                    "raw": e.plain,
                    "offset": e.pos,
                    "separate": int(e.separate),
                    "n": len(trial.events),
                    "prior": int(e.prior),
                    "possible": len(tops),
                    "tops": " ".join(map(str, tops)),
                    "starts": len(trial.paths),
                    "writers": hit.bit_count(),
                    "text": trial.text,
                }
            )
    return events


def screen(trials, policies, order, kind):
    signatures = [tuple(e.separate for e in c.events) for c in trials]
    tests = [compiled(t.paths, policies) for t in trials]
    exchange = defaultdict(list)
    for i, trial in enumerate(trials):
        if len(trial.events) == 1 and trial.paths:
            e = trial.events[0]
            exchange[e.plain, e.pos].append(i)
    bins = [g for g in exchange.values() if len({signatures[i] for i in g}) > 1]
    rng = random.Random(SEED + 316 + ORDERS.index(order))
    masks = defaultdict(int)
    for i, (tag, n, place) in enumerate(policies):
        masks[tag] |= 1 << i
    draws = []
    records = []
    for d in range(200):
        actual = signatures.copy()
        if d:
            for g in bins:
                for i, j in zip(g, rng.sample(g, len(g)), strict=True):
                    actual[i] = signatures[j]
        votes = [test.get(sig, 0) for test, sig in zip(tests, actual, strict=True)]
        score = [sum((v >> i) & 1 for v in votes) for i in range(len(policies))]
        fits = sum(1 << i for i, n in enumerate(score) if n == len(trials))
        draws.append(
            dict(
                order=order,
                panel=kind,
                draw=d,
                total=len(trials),
                movable=sum(map(len, bins)),
                changed=sum(a != b for a, b in zip(actual, signatures, strict=True)),
                best=max(score),
                perfect=fits.bit_count(),
                **{tag: (v & fits).bit_count() for tag, v in masks.items()}
            )
        )
        if not d:
            for i, (tag, item, places) in enumerate(policies):
                errors = [t.events[0].loc for t, w in zip(trials, votes, strict=True) if not w & (1 << i)]
                records.append(
                    {
                        "order": order,
                        "panel": kind,
                        "rule": tag,
                        "id": item,
                        "fit": score[i],
                        "total": len(trials),
                        "miss": " ".join(errors),
                        "positions": " ".join(map(str, sorted(places))),
                    }
                )
    print(
        draws[0],
        "tie or better",
        sum(t["best"] >= draws[0]["best"] for t in draws[1:]),
        "any",
        sum(t["perfect"] > 0 for t in draws[1:]),
        flush=True,
    )
    return records, draws


def run(folder):
    sanity()
    policies = list(rules())
    groups = list(sample())
    tests = []
    draws = []
    events = []
    for order in ORDERS:
        all_trials = [passage(row) for row in runs(groups, order) if any(notes for c, raw, notes in row)]
        print(order, "paths", Counter((bool(t.paths), len(t.events)) for t in all_trials), flush=True)
        events.extend(outcomes(all_trials, policies, order))
        for kind, subset in (
            ("quartet", [t for t in all_trials if any(e.word in WORDS for e in t.events)]),
            ("all", all_trials),
        ):
            table, perm = screen(subset, policies, order, kind)
            tests += table
            draws += perm
    write(folder / "bench_events.tsv", events)
    write(folder / "bench_writers.tsv", tests)
    write(folder / "bench_draws.tsv", draws)


if __name__ == "__main__":
    run(output(__doc__))
