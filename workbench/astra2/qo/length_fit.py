"""Choose the copy length at a physical q contact and score complete pairs of intervals."""

import itertools
import numpy as np
from common import write
from common import output
from return_reader import FULL
from collections import Counter
from return_reader import HOMES
from return_reader import decks
from return_reader import series
from dataclasses import dataclass
from return_reader import ordinary

DRAWS = 999
COST = 1 << 22
BIT = 1 << 17
POLICIES = ("short", "direct", "half", "if_k", "mask", "free_first", "free_all")


@dataclass(frozen=True)
class Pair:
    source: str
    left: str
    right: str
    held: bool
    where: str


def pairs(chains):
    for chain in chains:
        for i, (a, b) in enumerate(zip(chain.bodies, chain.bodies[1:])):
            yield Pair(chain.reading, a, b, chain.held, f"{chain.line}.{chain.slot}/{i + 1}")


class Paths:
    """Precompute both possible ordinary spellings for each distinct interval."""

    def __init__(self, deck, rows, extra="k"):
        self.deck = deck
        self.bodies = sorted({w for row in rows for w in (row.left, row.right)})
        index = {w: i for i, w in enumerate(self.bodies)}
        self.left = np.array([index[row.left] for row in rows])
        self.right = np.array([index[row.right] for row in rows])
        self.train = np.array([not row.held for row in rows])
        self.size = 2 * len(self.bodies)
        words, ids = [], []
        for i, b in enumerate(self.bodies):
            for cut in (0, 1):
                if cut and not b.startswith(extra):
                    continue
                path = ordinary(deck.symbols, b[cut:])
                if path is not None:
                    words.append(path)
                    ids.append(2 * i + cut)

        self.ids = ids
        self.cells = [letter for path in words for letter in (path or (0,))]
        self.lengths = np.array(list(map(len, words)), dtype=np.int32)
        widths = np.maximum(1, self.lengths)
        self.starts = np.cumsum(widths) - widths
        self.owner = np.repeat(np.arange(len(words)), widths)
        self.ranks = np.arange(1, len(self.owner) + 1) - self.starts[self.owner]
        self.last = self.starts + widths - 1
        self.empty = self.lengths == 0

    def accumulate(self, permutations):
        chosen = np.asarray(self.deck.spokes, dtype=np.int32)[permutations]
        sums = np.cumsum(chosen[:, self.cells], axis=1, dtype=np.int32)
        offsets = sums[:, self.starts] - chosen[:, np.asarray(self.cells)[self.starts]]
        sums -= offsets[:, self.owner]
        sums[:, self.last[self.empty]] = 0
        return sums

    def arrivals(self, sums, home):
        """Return the forced residue plus 17 on half turns, or minus one if blocked."""
        ok = ~np.logical_or.reduceat((sums - self.ranks * home) % 17 == 0, self.starts, axis=1)
        ok[:, self.empty] = True
        shift = sums[:, self.last] - self.lengths * home
        mark = (home - shift) % 17
        correction = np.asarray(self.deck.spokes)[mark] - home
        advance = (shift + correction) % 68
        assert np.all((advance == 0) | (advance == 34))
        point = np.full((len(sums), self.size), -1, dtype=np.int16)
        point[:, self.ids] = np.where(ok, mark + advance // 2, -1)
        return point.reshape(len(sums), -1, 2)

    def inputs(self, point):
        a, b = point[:, self.left, 0], point[:, self.left, 1]
        short = point[:, self.right, 0] >= 0
        long = point[:, self.right, 1] >= 0
        return a, b, short, long


def score(a, b, short, long, rule, kval):
    valid, other = a >= 0, b >= 0
    if isinstance(rule, str):
        if rule == "free_first":
            return (valid | other) & short
        if rule == "free_first_long":
            return (valid | other) & long
        if rule == "long":
            return other & long
        if rule == "free_all":
            return (valid | other) & (short | long)
        if rule == "short":
            return valid & short
        if rule == "direct":
            u, v = a < 17, b < 17
        if rule == "half":
            u, v = a >= 17, b >= 17
        if rule == "if_k":
            u, v = a % 17 == kval[:, None], b % 17 == kval[:, None]
    else:
        valid &= rule[:, None] != FULL
        other &= rule[:, None] != 0
        u = (rule[:, None] >> (a % 17)) & 1
        v = (rule[:, None] >> (b % 17)) & 1
    return (valid & np.where(u, long, short)) | (other & np.where(v, long, short))


def penalties(a, b, short, long, delta):
    """Count violations for one residue or the two ends of an oriented cycle edge."""
    valid, other = a >= 0, b >= 0
    i, j = np.nonzero((short ^ long) & (valid | other))
    both = valid[i, j] & other[i, j]
    assert np.all((b[i, j] - a[i, j])[both] % 17 == delta[i[both]])
    key = np.where(valid[i, j], a[i, j], b[i, j]) % 17
    forbidden = 2 * both.astype(int) + short[i, j].astype(int)
    cell = (i * 17 + key) * 4 + forbidden
    return np.bincount(cell, minlength=len(a) * 17 * 4).reshape(-1, 17, 4)


def nonconstant(costs, delta):
    """Minimize misses, then number of long letters and numeric mask, on a 17-cycle."""
    step = np.where(delta, delta, 1)
    order = np.arange(17)[:, None] * step[None, :] % 17
    terms = costs[np.arange(len(costs)), order] * COST
    charge = BIT + (1 << order.astype(np.int64))
    terms[:, :, 1] += charge

    def fixed(start):
        flat = terms[0, :, start]
        low = high = np.full(len(costs), 1 << 60, dtype=np.int64)
        for previous, node in itertools.pairwise(terms):
            leave = np.minimum(low, flat) if start == 0 else low
            enter = np.minimum(high, flat) if start == 1 else high
            low, high = (
                node[:, 0] + np.minimum(low + previous[:, 2], enter),
                node[:, 1] + np.minimum(high + previous[:, 3], leave),
            )
            flat = flat + node[:, start] + previous[:, 2 + start]
        if start == 0:
            return np.minimum(low + terms[-1, :, 2], high)
        return np.minimum(low, high + terms[-1, :, 3])

    return np.minimum(fixed(0), fixed(1))


def choose_mask(a, b, short, long, delta):
    costs = penalties(a, b, short, long, delta)
    best = nonconstant(costs, delta)
    attainable = ((short | long) & ((a >= 0) | (b >= 0))).sum(axis=1)
    best = np.minimum(best, (attainable - ((a >= 0) & short).sum(axis=1)) * COST)
    best = np.minimum(best, (attainable - ((b >= 0) & long).sum(axis=1)) * COST + 17 * BIT + FULL)
    return best & FULL, attainable - best // COST


def evaluate(paths, sums, kval, home, policies=POLICIES):
    start = paths.arrivals(sums, home)
    vals = paths.inputs(start)
    a, b, short, long = (v[:, paths.train] for v in vals)
    mask, goal = choose_mask(a, b, short, long, (kval - home) % 17)
    for policy in policies:
        rule = mask if policy == "mask" else policy
        accepted = score(*vals, rule, kval)
        train = accepted[:, paths.train].sum(axis=1)
        held = accepted[:, ~paths.train].sum(axis=1)
        if policy == "mask":
            assert np.array_equal(train, goal)

        yield policy, train, held, mask if policy == "mask" else np.zeros(len(mask), dtype=int)


def shuffled():
    rng = np.random.default_rng(567)
    return np.stack([np.arange(17)] + [rng.permutation(17) for _ in range(DRAWS)])


def fit(rows, permutations, extra="k", policies=POLICIES):
    n = len(permutations)
    winners = {policy: np.full((5, n), -1, dtype=int) for policy in policies}
    records = []
    for deck in decks().values():
        paths = Paths(deck, rows, extra)
        for start in range(0, n, 100):
            block = permutations[start : start + 100]
            sums = paths.accumulate(block)
            for home in HOMES:
                position = deck.symbols.index(extra)
                for policy, train, held, mask in evaluate(paths, sums, block[:, position], home, policies):
                    part = winners[policy][:, start : start + len(block)]
                    take = train > part[0]
                    part[0, take], part[1, take] = train[take], held[take]
                    part[2, take], part[3, take], part[4, take] = deck.number, home + 1, mask[take]
                    if start == 0:
                        records.append(
                            {
                                "key": deck.number,
                                "home": home + 1,
                                "rule": policy,
                                "mask": mask[0],
                                "train": train[0],
                                "held": held[0],
                            }
                        )
        print("checked deck", deck.number, "on", n, "deals", flush=True)
    return winners, records


def run(directory):
    items = [row for row in pairs(series()) if row.source == "zl"]
    assert Counter(row.held for row in items) == {False: 713, True: 187}
    winners, records = fit(items, shuffled())
    write(directory / "length_keys.tsv", records)
    draws, summary = [], []
    for policy, values in winners.items():
        for i, (train, test, key, home, mask) in enumerate(values.T):
            draws.append(
                {"rule": policy, "draw": i, "key": key, "home": home, "mask": mask, "train": train, "held": test}
            )
        for control in ("absolute", "short", "free_first"):
            v = values[1] if control == "absolute" else values[1] - winners[control][1]
            summary.append(
                {
                    "rule": policy,
                    "key": values[2, 0],
                    "home": values[3, 0],
                    "mask": values[4, 0],
                    "train": values[0, 0],
                    "held": values[1, 0],
                    "control": control,
                    "change": v[0],
                    "null_median": np.median(v[1:]),
                    "ge": (v[1:] >= v[0]).sum(),
                    "deals": len(v) - 1,
                }
            )
    write(directory / "length_draws.tsv", draws)
    write(directory / "length_summary.tsv", summary)


if __name__ == "__main__":
    run(output(__doc__))
