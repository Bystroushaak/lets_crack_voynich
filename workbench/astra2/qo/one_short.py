"""
Add a constant displacement after final ain. Give every q a free choice.
Only a later word opening can observe the extra motion in this screen.
"""

import random
import tempfile
import numpy as np
from common import write
from common import output
from gate_copy import SEED
from one_dain import slots
from one_spell import Cell
from word_gate import Site
from zero_words import ABC
from one_spell import sample
from word_gate import encode
from word_gate import kernel
from word_gate import shifts
from zero_words import split
from gate_rows import collect
from read_gate import SPECIAL
from typing import NamedTuple
from word_gate import changes
from zero_test import mappings
from gate_extend import Setting
from bodies_next import read_tsv
from collections import defaultdict
from gate_extend import keys as settings

EVERY = (1 << 17) - 1
INVERSE = np.array([0] + [pow(i, -1, 17) for i in range(1, 17)], dtype=np.int32)


class Passage(NamedTuple):
    where: str
    words: tuple
    raw: tuple


def clear(row, i):
    a = row[i]
    return (
        a.written
        and "?" not in a.written
        and not a.uncertain
        and len(a.variants) == 1
        and a.before == (" " if i else "|")
        and (i + 1 == len(row) or row[i + 1].before == " ")
    )


def aligned(allow=None):
    """Additional agreed edges with a word-count difference elsewhere."""
    z, t = collect("zl")[0], collect("it")[0]
    for locus, a in z.items():
        b = t.get(locus, ())
        if not b or len(a) == len(b) or any(x.part != 1 for x in a + b):
            continue
        for sign in (1, -1):
            good = []
            for j in range(min(len(a), len(b))):
                x = j if sign == 1 else len(a) - 1 - j
                y = j if sign == 1 else len(b) - 1 - j
                if not clear(a, x) or not clear(b, y) or a[x].written != b[y].written:
                    break
                if allow is not None and not allow(a[x].written):
                    break
                good.append(Cell(a[x].page, locus, x + 1, a[x].written))
            if good:
                yield tuple(good[::sign])


def replace(w):
    return w[:-3] + "aiin" if w.endswith("ain") else w


def extract(groups, standalone, original=False):
    found = {}
    for g in groups:
        for i, c in enumerate(g):
            if not c.ink.startswith("q"):
                continue
            words = []
            raw = []
            for j, a in enumerate(g[i:]):
                if j and a.ink.startswith("q"):
                    break
                s = a.ink if original else replace(a.ink)
                if (not standalone and a.ink == "ain") or split(s.removeprefix("q")) is None:
                    break
                words.append(a.ink)
                raw.append(s)
            if not words:
                continue
            old = found.get(c.addr())
            if old:
                n = min(len(old.words), len(words))
                assert old.words[:n] == tuple(words[:n])
                if len(old.words) >= len(words):
                    continue
            found[c.addr()] = Passage(c.addr(), tuple(words), tuple(raw))
    return list(found.values())


def hand(c, key, base, d):
    for cut in SPECIAL:
        if not c.words[0].startswith(cut):
            continue
        p = key.after
        valid = True
        for i, (w, raw) in enumerate(zip(c.words, c.raw, strict=True)):
            v = raw if i else raw[len(cut) :]
            for j, t in enumerate(split(v)):
                x = int(base[key.row, ABC.index(t)])
                if i and not j and p == x:
                    valid = False
                    break
                ring = list(range(p, 18)) + list(range(1, p))
                p = ring[(ring.index(key.home) - ring.index(x)) % 17]
            if not valid:
                break
            p = 1 + (p - 1 - key.gap + (d if w != raw else 0)) % 17
        if valid:
            return True
    return False


def matrix(examples, keys, base):
    """For each following word and each cut, compute its forbidden accumulated motion."""
    rows = np.array([base[t.row] for t in keys], dtype=np.int32)
    home, after, gap = [np.array([getattr(t, v) for t in keys], dtype=np.int32) for v in ("home", "after", "gap")]
    slots_by_name = defaultdict(list)
    totals = []
    numbering = []
    branches = []
    openings = []
    target = []
    for s in examples:
        sequence = []
        for i, w in enumerate(s.raw[:-1]):
            sequence.append(len(totals))
            if w.endswith("aiin"):
                slots_by_name[w].append(len(totals))
            totals.append(int(w != s.words[i]))
        numbering.append(len(branches))
        for cut in SPECIAL:
            if not s.raw[0].startswith(cut):
                continue
            p = after.copy()
            branches.append(len(target))
            for j, w in enumerate(s.raw[:-1]):
                for k in slots(w if j else w[len(cut) :]):
                    p += home - rows[:, k]
                p -= gap
                target.append((rows[:, slots(s.raw[j + 1])[0]] - p) % 17)
                openings.append(sequence[j])
    return np.array(totals, dtype=np.int32), slots_by_name, numbering, branches, np.array(openings), np.stack(target)


def evaluate(counts, branches, numbering, openings, target, lengths):
    prefix = np.cumsum(counts)
    n = (prefix - np.repeat(prefix[np.cumsum(lengths) - lengths] - counts[np.cumsum(lengths) - lengths], lengths))[
        openings, None
    ] % 17
    forbidden = np.where(n, 1 << ((target * INVERSE[n]) % 17), np.where(target == 0, EVERY, 0))
    broken = np.bitwise_or.reduceat(forbidden, branches, axis=0)
    return np.bitwise_and.reduceat(broken, numbering, axis=0)


def deals(rows, counts, index, standalone, draws):
    pages = [c.where.split(".")[0] for c in rows for w in c.raw[:-1]]
    assert len(pages) == len(counts)
    yield "actual", 0, counts.copy()
    for side in (False, True):
        group = defaultdict(list)
        for w, positions in index.items():
            if not standalone and w == "aiin":
                continue
            for i in positions:
                group[w, pages[i] if side else ""].append(i)
        bins = [g for g in group.values() if len(set(counts[g])) > 1]
        rng = random.Random(SEED + 873 + int(side))
        for d in range(1, draws + 1):
            values = counts.copy()
            for g in bins:
                values[g] = counts[rng.sample(g, len(g))]
            yield "side" if side else "word", d, values


def fold(perms, branches, ids, openings, target, lengths):
    """Reuse a passage table whenever another draw gives that same sequence of endings."""
    miss = np.zeros((len(perms), target.shape[1]), np.int32)
    branches = branches + [len(openings)]
    ids = ids + [len(branches) - 1]
    pos = 0
    for j, length in enumerate(lengths):
        b = ids[j]
        lower, upper = branches[b], branches[ids[j + 1]]
        options = np.array(branches[b : ids[j + 1]]) - lower
        before = openings[lower:upper] - pos
        dest = target[lower:upper]
        piece = perms[:, pos : pos + length]
        patterns, where = np.unique(piece, axis=0, return_inverse=True)
        tables = []
        for values in patterns:
            n = np.cumsum(values, dtype=np.int32)[before, None] % 17
            gap = np.where(n, 1 << ((dest * INVERSE[n]) % 17), np.where(dest == 0, EVERY, 0))
            tables.append(np.bitwise_and.reduce(np.bitwise_or.reduceat(gap, options, axis=0), axis=0))
        if len(tables) == 1:
            miss |= tables[0]
        else:
            miss |= np.stack(tables)[where.ravel()]
        pos += length
    assert pos == len(perms[0])
    return miss


def solve(samples, keys, base, panel, standalone, draws):
    rows = [s for s in samples if len(s.raw) > 1 and any(w.endswith("aiin") for w in s.raw[:-1])]
    counts, index, ids, branches, openings, target = matrix(rows, keys, base)
    lengths = np.array([len(t.raw) - 1 for t in rows])
    assert len(lengths) == len(ids)
    choices = list(deals(rows, counts, index, standalone, draws))
    folded = fold(np.stack([v for _, _, v in choices]), branches, ids, openings, target, lengths)
    for i in (0, 1, len(choices) - 1):
        m = evaluate(choices[i][-1], branches, ids, openings, target, lengths)
        assert np.array_equal(folded[i], np.bitwise_or.reduce(m, axis=0))
    rng = random.Random(SEED + 873)
    report = []
    fits = []
    bad = []
    masks = evaluate(counts, branches, ids, openings, target, lengths)
    score = np.stack([((masks >> j) & 1).sum(axis=0) for j in range(17)], axis=1)
    for j in range(500):
        t = rng.randrange(len(rows))
        k = rng.randrange(len(keys))
        d = rng.randrange(17)
        assert hand(rows[t], keys[k], base, d) == (not ((masks[t, k] >> d) & 1))
    for k, entry in enumerate(keys):
        for d in range(17):
            problem = np.flatnonzero(masks[:, k] & (1 << d))
            assert len(problem) == score[k, d]
            fits.append(
                dict(
                    panel=panel,
                    isolated=int(standalone),
                    **entry._asdict(),
                    extra=d,
                    miss=len(problem),
                    first=rows[problem[0]].where if len(problem) else ""
                )
            )
            if entry == Setting(66, 11, 11, 0) or score[k, d] == score.min():
                for j in problem:
                    bad.append(
                        dict(
                            panel=panel,
                            isolated=int(standalone),
                            **entry._asdict(),
                            extra=d,
                            where=rows[j].where,
                            words=" ".join(rows[j].words)
                        )
                    )
    multi = sum(len(s.raw) > 1 for s in samples)
    for (mode, i, a), v in zip(choices, folded, strict=True):
        ok = v ^ EVERY
        p = [int(np.count_nonzero(ok & (1 << j))) for j in range(17)]
        assert p[0] == int((score[:, 0] == 0).sum())
        if not i:
            assert sum(p) == int((score == 0).sum())
        report.append(
            {
                "panel": panel,
                "isolated": int(standalone),
                "mode": mode,
                "draw": i,
                "sites": len(samples),
                "multi": multi,
                "tested": len(rows),
                "short": int(a.sum()),
                "moved": int(np.count_nonzero(a != counts)),
                "base": p[0],
                "perfect": sum(p),
                "bases": int(np.count_nonzero(ok)),
                "by_step": " ".join(map(str, p)),
            }
        )
    print(
        report[0],
        [
            (mode, sum(t["perfect"] >= report[0]["perfect"] for t in report if t["mode"] == mode))
            for mode in ("word", "side")
        ],
        flush=True,
    )
    return report, fits, bad


def initial(samples, base, lib):
    prefixes = []
    for s in samples:
        length = next((i + 1 for i, w in enumerate(s.raw) if w.endswith("aiin")), len(s.raw))
        if length > 1:
            prefixes.append(Site("", s.where, 0, s.raw[:length]))
    prefixes.sort(key=lambda t: -len(t.words))
    ready = changes(lib, shifts(base), encode(prefixes))
    return sorted(settings(base, ready[:, :, 2]))


def eligible(w, original, standalone):
    if not standalone and w == "ain":
        return False
    return split((w if original else replace(w)).removeprefix("q")) is not None


def run(folder):
    base = mappings(ABC)
    original = list(sample())
    extra = list(aligned(lambda w: eligible(w, True, True)))
    registry = list(read_tsv(folder / "gate_clean_keys.tsv"))
    combined = []
    fits = []
    bad = []
    with tempfile.TemporaryDirectory() as tmp:
        lib = kernel(tmp)
    for n, groups in enumerate((original, original + extra)):
        keys = [Setting(*(int(r[x]) for x in Setting._fields)) for r in registry if int(r["n"]) == n]
        old = extract(groups, True, True)
        assert len(old) == (2598, 3069)[n] and sum(len(s.raw) > 1 for s in old) == (1393, 1628)[n]
        for standalone in (False, True):
            seen = original if not n else original + list(aligned(lambda w, keep=standalone: eligible(w, False, keep)))
            rows = extract(seen, standalone)
            fresh = initial(rows, base, lib)
            print("masked", n, standalone, len(fresh), len(keys), len(set(keys).intersection(fresh)), flush=True)
            results, settings, issues = solve(rows, fresh, base, n, standalone, 199)
            assert all(Setting(*(r[x] for x in Setting._fields)) in keys for r in settings if not r["miss"])
            combined.extend(results)
            fits.extend(settings)
            bad.extend(issues)
    write(folder / "dain_shift.tsv", combined)
    write(folder / "dain_keys.tsv", fits)
    write(folder / "dain_missed.tsv", bad)


if __name__ == "__main__":
    run(output(__doc__))
