"""Recover the I590 paths with word contacts and turn a second dial."""
import argparse
import csv
import sys
from pathlib import Path
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / '2026-12-18_pointer_spaces'
sys.path.insert(0, str(OLD))
from space import demo, graph, prepare, save, split, paths


def rows(filename):
    with (OLD / filename).open() as f:
        yield from csv.DictReader(f, delimiter='\t')


def coordinate(p, x):
    return 17 * ((p + 1) % 4) + x - 1


@dataclass(frozen=True)
class PathInfo:
    start: int
    slots: tuple
    gaps: tuple
    ends: tuple
    first: tuple
    last: tuple
    trace: tuple
    phase68: int
    across: int
    continuous: int

    @property
    def bit(self):
        return sum(self.ends) % 2

    @property
    def phase(self):
        return self.phase68 % 17

    def features(self):
        return dict(none=0, bit=self.bit, within=self.phase, across=self.across,
                    continuous=self.continuous, both=(self.phase, self.bit),
                    within68=self.phase68, ends=self.ends, trace=self.trace,
                    trace_ends=(self.trace, self.ends))


def info(words, start, groups):
    written = demo.write(start, groups)
    assert demo.text(written) == ' '.join(words)
    _, gaps = prepare(words)
    ends, first, last, trace = [], [], [], []
    position = 0
    for blocks in written:
        first.append(blocks[0][1])
        last.append(blocks[-1][1])
        ends.append(blocks[-1][0])
        coords = [coordinate(p, x) for p, x, _ in blocks]
        for a, b in zip(coords, coords[1:]):
            position = (position + b - a) % 68
        trace.append(position % 17)
    assert position % 17 == (sum(last) - sum(first)) % 17
    across = sum(y-x for x, y in zip(last, first[1:])) % 17
    continuous = (last[-1] - first[0]) % 17
    assert (position + across) % 17 == continuous
    return PathInfo(start, sum(groups, ()), gaps, tuple(ends), tuple(first), tuple(last),
                    tuple(trace), position, across, continuous)


def read(words):
    n, path = demo.read(words)
    assert n == 1
    groups = tuple(tuple(x for j, p, x in path if i == j) for i in range(len(words)))
    return info(words, path[0][1], groups)


def alternatives(words):
    text, gaps = prepare(words)
    arcs = graph(text)

    @lru_cache(None)
    def possible(i, p, remaining):
        if i == len(text):
            return remaining == 0
        return any(g <= remaining and possible(j, q, remaining-g) for j, q, _, g in arcs[i, p])

    def visit(i, p, r, start, groups, cuts):
        if i == len(text):
            yield info(split(text, cuts), start, groups)
        else:
            for j, q, x, g in arcs[i, p]:
                if g <= r and possible(j, q, r-g):
                    new = groups + ((x,),) if g else groups[:-1] + (groups[-1] + (x,),)
                    yield from visit(j, q, r-g, start or q, new, cuts + (i,) if g else cuts)
    result = list(visit(0, 0, len(gaps), 0, ((),), ()))
    assert Counter((p.start, p.slots, p.gaps) for p in result) == Counter(
        (p, xs, b) for p, xs, b in paths(text, len(gaps)) if len(b) == len(gaps))
    return result


def samples():
    yield 'line', 'f40r.5', '1', demo.SAMPLE
    for r in rows('triples.tsv'):
        if r['given'] == 'words':
            yield r['src'], r['loc'], r['pos'], r['text']


def options():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out', type=Path, default=HERE)
    return p.parse_args().out
