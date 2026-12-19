"""
Test whether the q exception can be restricted to the first letter of an input word.
"""

import ctypes
import random
import tempfile
import subprocess
import numpy as np
from common import steps
from common import write
from pathlib import Path
from common import output
from inner54 import inner
from read_gate import RIM
from read_gate import Gate
from zero_words import ABC
from zero_words import CORE
from read_gate import LABELS
from zero_words import split
from read_gate import SPECIAL
from typing import NamedTuple
from zero_test import mappings
from zero_words import options
from bodies_next import read_tsv
from collections import defaultdict
from collections.abc import Iterator

SEED = 5317001
MODES = ("q", "qo", "free")
EXCLUDE = {"f57v", "f66r", "f108v"}


class Site(NamedTuple):
    page: str
    locus: str
    offset: int
    words: tuple[str, ...]

    @property
    def held(self) -> bool:
        return int(self.page[1:].split("r")[0].split("v")[0]) % 2 == 0


def load(folder: Path) -> list[Site]:
    all_rows = [r for r in read_tsv(folder / "zero_extended.tsv") if r["sample"] == "agreement"]
    assert len(all_rows) == 3494
    rows = [Site(r["page"], r["line"], int(r["start"]), tuple(r["words"].split())) for r in all_rows if int(r["n"]) > 1]
    assert len(rows) == 1829
    return rows


def kernel(root: str) -> ctypes.CDLL:
    binary = Path(root) / "word_gate.so"
    src = Path(__file__).with_suffix(".cpp")
    subprocess.run(
        ["g++", "-std=c++17", "-O3", "-shared", "-fPIC", "-Wall", "-Wextra", "-Werror", str(src), "-o", str(binary)],
        check=True,
    )
    lib = ctypes.CDLL(str(binary))
    size = ctypes.c_int
    ptr = ctypes.c_void_p
    lib.gate_counts.argtypes = [size] * 5 + [ptr] * 4
    lib.gate_counts.restype = size
    lib.gate_changes.argtypes = [size] * 4 + [ptr] * 3
    lib.gate_changes.restype = size
    return lib


def shifts(table: np.ndarray) -> np.ndarray:
    delta = np.zeros((len(table), 17, 17), dtype=np.uint8)
    delta[:, :, : table.shape[1]] = (table.astype(np.int16)[:, None, :] - np.arange(1, 18)[None, :, None]) % 17
    return delta.reshape(-1, 17)


def encode(items: list[Site]) -> np.ndarray:
    data = []
    for site in items:
        head, *tail = site.words
        pairs = list(options(head))
        assert tuple(q for q, _ in pairs) == SPECIAL[: len(pairs)]
        assert pairs[0][0] == "q"
        seq = [len(pairs)] + [ABC.index(w) for w in pairs[0][1]]
        for w in tail:
            units = split(w)
            assert units
            seq.extend(ABC.index(c) + 17 * (i == 0) for i, c in enumerate(units))
        assert 1 <= len(tail) <= 12
        data.append(seq)
    width = max(map(len, data))
    return np.array([s + [255] * (width - len(s)) for s in data], dtype=np.uint8, order="C")


def shuffle(sites: list[Site], draws: int) -> np.ndarray:
    rng = random.Random(SEED)
    groups = defaultdict(list)
    for i, site in enumerate(sites):
        groups[site.held, len(site.words), len(list(options(site.words[0])))].append(i)
    order = np.tile(np.arange(len(sites), dtype=np.uint16), (draws + 1, 1))
    for sample in order[1:]:
        for group in groups.values():
            sample[group] = rng.sample(group, len(group))
    assert np.all(np.sort(order, axis=1) == order[0])
    return order


def counts(lib: ctypes.CDLL, delta: np.ndarray, data: np.ndarray, split_at: int, perms: np.ndarray) -> np.ndarray:
    assert all(x.flags.c_contiguous for x in (delta, data, perms))
    assert delta.dtype == data.dtype == np.uint8 and perms.dtype == np.uint16
    assert 0 < split_at <= len(data) < 65535 and perms.shape[1] == len(data)
    assert delta.shape[1] == 17 and delta.max() <= 16 and perms.max() < len(data)
    result = np.zeros((len(delta), len(perms), 2, 3), dtype=np.uint16)
    rc = lib.gate_counts(
        len(delta),
        len(data),
        data.shape[1],
        split_at,
        len(perms),
        delta.ctypes.data,
        data.ctypes.data,
        perms.ctypes.data,
        result.ctypes.data,
    )
    assert rc == 0
    return result


def changes(lib: ctypes.CDLL, delta: np.ndarray, data: np.ndarray, gaps: int = 17) -> np.ndarray:
    assert all(x.flags.c_contiguous and x.dtype == np.uint8 for x in (delta, data))
    assert delta.shape[1] == 17 and delta.max() <= 16 and 1 <= gaps <= 17
    result = np.empty((len(delta), gaps, 3), dtype=np.uint32)
    rc = lib.gate_changes(
        len(delta), len(data), data.shape[1], gaps, delta.ctypes.data, data.ctypes.data, result.ctypes.data
    )
    assert rc == 0 and result.max() < 2**17
    return result


def card(row: np.ndarray, home: int, after: int, space: int, cut: str) -> Gate:
    digits = [""] * 17
    for place, unit in zip(row, ABC, strict=False):
        digits[int(place) - 1] = unit
    missing = iter(w for w in ABC if w not in digits)
    return Gate(tuple(w or next(missing) for w in digits), home, after, space, (cut,) * 17)


def blocked(disc: Gate, site: Site) -> tuple[int, str]:
    """Turn the paper disc without computing a single cumulative sum."""
    top = disc.after_q
    command = disc.commands[0]
    assert site.words[0].startswith(command)
    for j, w in enumerate(site.words):
        if j == 0:
            w = w[len(command) :]
        if j:
            top = 1 + (top - 1 - disc.space) % 17
        for i, u in enumerate(split(w)):
            event = disc.turn(top, disc.rim.index(u) + 1, bool(j and i == 0))
            if event.written != u:
                assert event.written == command and top == event.place and i == 0 and j > 0
                return j + 1, u
            top = event.after
    return 0, ""


def direct(row: np.ndarray, h: int, after: int, gap: int, sites: list[Site]) -> np.ndarray:
    cards = [card(row, h, after, gap, cut) for cut in SPECIAL]
    scores = np.zeros(3, dtype=int)
    for site in sites:
        bad = [bool(blocked(d, site)[0]) for d in cards if site.words[0].startswith(d.commands[0])]
        scores += [bad[0], len(bad) > 1 and bad[1], all(bad)]
    return scores


def controls(lib: ctypes.CDLL, base: np.ndarray, sites: list[Site]) -> None:
    assert len(base) == 751 and tuple(ABC[i] for i in base[0].argsort()) == RIM
    assert ABC[: len(CORE)] == CORE and tuple(ABC[i] for i in (8, 5, 0, 9)) == ("o", "k", "a", "r")
    rng = random.Random(SEED + 1)
    assert Gate().use("aa", 1) == ("qok", 1) and Gate().use("a a", 1) == ("qo qo", 1)
    assert Gate().use("qokaiin", 1, True) == ("aar", 5)
    for bad in ("k", "qo k", "qoqo"):
        try:
            Gate().use(bad, 1, True)
        except ValueError:
            continue
        raise AssertionError(bad)
    for h in range(1, 18):
        settings = steps(h - 1, 0)[0]
        for j in range(1, 18):
            for p in range(1, 18):
                disc = Gate(home=h, after_q=h)
                act = disc.turn(j, p, False)
                physical = int(settings[(52 + h - j) % 68][p - 1])
                assert (52 + h - physical - act.after) % 17 == 0
                assert (act.after - j + p - h) % 17 == 0
        row = rng.choice(base)
        chosen = card(row, h, rng.randint(1, 17), rng.randrange(17), "qo")
        varying = Gate(chosen.rim, h, chosen.after_q, chosen.space, tuple(rng.choices(SPECIAL, k=17)))
        sample = " ".join("".join(rng.choices(LABELS, k=rng.randint(1, 11))) for _ in range(60))
        for d in (chosen, varying):
            ink, end = d.use(sample, h)
            assert d.use(ink, h, True) == (sample, end)
            assert not any("q" in w[1:] for w in ink.split())
    subset = sorted(rng.sample(sites, 75), key=lambda r: r.held)
    split_at = sum(not r.held for r in subset)
    v = base[[0, 38, -1]]
    data = encode(subset)
    ds = shifts(v)
    order = shuffle(subset, 3)
    values = counts(lib, ds, data, split_at, order)
    masks = changes(lib, ds, data)
    assert np.array_equal(values[:, 0].sum(axis=1) == 0, (masks[:, 0] & 1) != 0)
    for _ in range(72):
        k = rng.randrange(len(ds))
        row, h = v[k // 17], k % 17 + 1
        trial = rng.randrange(len(order))
        deal = [
            Site(r.page, r.locus, r.offset, (r.words[0], *subset[z].words[1:]))
            for r, z in zip(subset, order[trial], strict=True)
        ]
        for idx, ss in enumerate((deal[:split_at], deal[split_at:])):
            assert np.array_equal(direct(row, h, h, 0, ss), values[k, trial, idx])
        after, gap = rng.randint(1, 17), rng.randrange(17)
        assert np.array_equal(direct(row, h, after, gap, subset) == 0, ((masks[k, gap] >> ((after - h) % 17)) & 1) > 0)
    print("Round trips, word-boundary changes, 4913 VM2 positions, 72 direct and shuffled replays agree.", flush=True)


def plant(lib: ctypes.CDLL, base: np.ndarray) -> None:
    rng = random.Random(SEED + 2)
    j, h = 50, 9
    d = card(base[j], h, h, 0, "q")
    data = []
    while len(data) < 240:
        n = len(data)
        left = rng.randint(1, 17)
        words = [LABELS[left - 1] + "".join(rng.choices(LABELS, k=4))]
        words.extend("".join(rng.choices(LABELS, k=5)) for _ in range(3))
        message = " ".join(words)
        ink, stop = d.use(message, left)
        if ink.count("q") != 1:
            continue
        assert d.use(ink, left, True) == (message, stop)
        data.append(Site("f1r", f"f1r.{n+1}", 1, tuple(ink.split())))
    val = counts(lib, shifts(base), encode(data), len(data), shuffle(data, 1))
    found = list(np.flatnonzero(val[:, 0, 0, 0] == 0))
    assert j * 17 + h - 1 in found and val[j * 17 + h - 1, 1, 0, 0] > 0
    print("Planted full table recovered, ties", len(found), "broken sites", val[j * 17 + h - 1, 1, 0, 0], flush=True)


def show_table(positions: np.ndarray) -> str:
    return " ".join(f"{w}{p}" for w, p in zip(ABC, positions, strict=False))


def example(row: np.ndarray, h: int, sites: list[Site], mode: str) -> Iterator[dict]:
    cases = [card(row, h, h, 0, c) for c in SPECIAL if mode == "free" or c == mode]
    for s in sites:
        bad = {d.commands[0]: blocked(d, s) for d in cases if s.words[0].startswith(d.commands[0])}
        if not bad or not all(i for i, u in bad.values()):
            continue
        yield {
            "inventory": len(row),
            "mode": mode,
            "line": s.locus,
            "start": s.offset,
            "words": " ".join(s.words),
            "forced": " ".join(f"{q}-{i}-{u}" for q, (i, u) in bad.items()),
        }


def search(lib: ctypes.CDLL, table: np.ndarray, sites: list[Site], folder: Path) -> None:
    n = table.shape[1]
    ds = shifts(table)
    packed = encode(sites)
    actual = counts(lib, ds, packed, len(sites), shuffle(sites, 0))[:, 0, 0]
    totals = []
    fails = []
    for i, mode in enumerate(MODES):
        score = actual[:, i]
        j = int(np.argmin(score))
        h = j % 17 + 1
        row = table[j // 17]
        use = list(example(row, h, sites, mode))
        assert len(use) == score[j] and all(int(p) in inner(c) for c, p in zip(ABC, row, strict=False))
        fails.extend(use)
        cases = sum(mode != "qo" or s.words[0].startswith("qo") for s in sites)
        result = {
            "inventory": n,
            "mode": mode,
            "sites": cases,
            "tables": len(table),
            "keys": len(ds),
            "best": int(score[j]),
            "passed": int((score == 0).sum()),
            "ties": int((score == score[j]).sum()),
            "row": j // 17,
            "home": h,
            "table": show_table(row),
        }
        totals.append(result)
        print(result, flush=True)
    write(folder / f"gate_{n}.tsv", totals)
    write(folder / f"gate_{n}_forced.tsv", fails)
    # Longest first gives earlier refutations. Sites remain independent at this stage.
    raw = encode(sorted(sites, key=lambda s: (len(s.words), -len(list(options(s.words[0])))), reverse=True))
    limits = 17 if n == 17 else 1
    allowed = changes(lib, ds, raw, limits)
    assert np.array_equal((allowed[:, 0] & 1) != 0, actual == 0)
    results = []
    for i, mode in enumerate(MODES):
        for version in (("normal", "return", "gap", "both") if limits == 17 else ("normal", "return")):
            masks = allowed[:, :1, i] if version in ("normal", "return") else allowed[:, :, i]
            if version in ("normal", "gap"):
                masks = masks & 1
            keep = np.flatnonzero(masks)
            count = int(np.bitwise_count(masks).sum())
            total = masks.size * (1 if version in ("normal", "gap") else 17)
            match = {
                "inventory": n,
                "mode": mode,
                "movement": version,
                "tried": total,
                "passed": count,
                "keys": int(masks.any(axis=1).sum()),
                "row": "",
                "home": "",
                "after": "",
                "gap": "",
                "table": "",
            }
            if len(keep):
                j, gap = divmod(int(keep[0]), masks.shape[1])
                h = j % 17 + 1
                value = int(masks[j, gap])
                after = 1 + (h - 1 + (value & -value).bit_length() - 1) % 17
                row = table[j // 17]
                assert direct(row, h, after, gap, sites)[i] == 0
                match.update(row=j // 17, home=h, after=after, gap=gap, table=show_table(row))
            results.append(match)
            print(n, mode, version, count, total, flush=True)
    write(folder / f"gate_{n}_motion.tsv", results)


def compare(lib: ctypes.CDLL, base: np.ndarray, sites: list[Site], folder: Path) -> None:
    sample = sorted([s for s in sites if s.page not in EXCLUDE], key=lambda s: s.held)
    train = sum(not s.held for s in sample)
    deals = shuffle(sample, 199)
    scores = counts(lib, shifts(base), encode(sample), train, deals)
    rows = []
    for i, mode in enumerate(MODES):
        for d, order in enumerate(deals):
            a = scores[:, d, 0, i]
            b = scores[:, d, 1, i]
            key = int(a.argmin())
            ties = a == a[key]
            record = {
                "mode": mode,
                "draw": d,
                "sites": sum(mode != "qo" or s.words[0].startswith("qo") for s in sample[:train]),
                "later": sum(mode != "qo" or s.words[0].startswith("qo") for s in sample[train:]),
                "different": sum(s.words[1:] != sample[z].words[1:] for s, z in zip(sample, order, strict=True)),
                "train_fail": int(a[key]),
                "test_fail": int(b[key]),
                "ties": int(ties.sum()),
                "test_low": int(b[ties].min()),
                "test_high": int(b[ties].max()),
                "best_joint": int((a + b).min()),
                "perfect": int(((a + b) == 0).sum()),
                "row": key // 17,
                "home": key % 17 + 1,
            }
            rows.append(record)
            if d == 0:
                print(record, flush=True)
        trials = [r for r in rows if r["mode"] == mode]
        print(
            mode,
            "held ties or beats",
            sum(r["test_fail"] <= trials[0]["test_fail"] for r in trials[1:]),
            "matched jointly",
            sum(r["best_joint"] <= trials[0]["best_joint"] for r in trials[1:]),
            "of 199",
            flush=True,
        )
    write(folder / "gate_deals.tsv", rows)


def run(folder: Path) -> None:
    base = mappings(ABC)
    partial = mappings(CORE)
    assert len(partial) == 35717
    sites = load(folder)
    with tempfile.TemporaryDirectory() as root:
        lib = kernel(root)
        controls(lib, base, sites)
        plant(lib, base)
        search(lib, base, sites, folder)
        compare(lib, base, sites, folder)
        search(lib, partial, sites, folder)


if __name__ == "__main__":
    run(output(__doc__))
