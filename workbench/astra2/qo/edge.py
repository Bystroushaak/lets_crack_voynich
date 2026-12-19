"""Check a necessary k to q transition count on continuous input excerpts."""

import ctypes
import tempfile
import subprocess
import numpy as np
from kq import A
from kq import K
from kq import Q
from kq import keys
from kq import walk
from kq import NAMES
from kq import plain
from kq import alphabet
from common import steps
from common import write
from kq import positives
from pathlib import Path
from common import output
from common import sources
from kq import best_window
from audit_card import Card
from audit_card import HOME
from audit_card import repeated
from functools import lru_cache
from patterns import references
from anchor_spokes import PIECES

SIZES = (5308, 2654, 1327, 663)
LEVELS = ("side", "paragraph", "line", "picture")
SIGNS = ("k", "ke", "ked")


def spans(reading, level, pages):
    for page in pages:
        if page.name in ("f57v", "f66r"):
            continue
        chunk = []
        for i, par in enumerate(page.paragraphs):
            for j, line in enumerate(par):
                for m, w in enumerate(line):
                    split = (
                        level == "paragraph"
                        and not m
                        and not j
                        or level in ("line", "picture")
                        and not m
                        or level == "picture"
                        and w.before == "/"
                    )
                    if chunk and split:
                        yield chunk
                        chunk = []
                    chunk.append(w)
        if chunk:
            yield chunk


def upper(words, choices):
    history = ""
    for word in words:
        for i, c in enumerate(word.written):
            if c in ("q", "?"):
                seen = history.endswith(choices)
                possible = seen or any(v.endswith(history) for v in choices)
                if c == "?":
                    why = "unknown"
                elif seen:
                    why = "literal"
                elif possible:
                    why = "margin"
                elif "?" in history:
                    why = "wild"
                else:
                    why = "excluded"
                yield {
                    "locus": word.locus,
                    "word": word.index + 1,
                    "char": i + 1,
                    "visible": c,
                    "left": history,
                    "kind": why,
                }
            history = (history + c)[-5:]


def observed(directory):
    data = []
    sites = []
    for reading in ("zl", "it", "remotefox"):
        pages = sources.pages(reading=reading, kind="P")
        print(sources.banner(pages), flush=True)
        for level in LEVELS:
            parts = list(spans(reading, level, pages))
            ambiguous = sum(len(w.variants) > 1 for group in parts for w in group)
            for cuts in (SIGNS, K):
                base = {"reading": reading, "unit": level, "menu": "/".join(cuts)}
                items = [r for group in parts for r in upper(group, cuts)]
                if cuts == K:
                    sites.extend(dict(**base, **r) for r in items if r["kind"] != "excluded")
                count = {key: sum(r["kind"] == key for r in items) for key in ("literal", "margin", "wild", "unknown")}
                q = sum(r["visible"] == "q" for r in items)
                assert q >= SIZES[0] + 1
                data.append(
                    dict(**base, groups=len(parts), alternatives=ambiguous, q=q, **count, ceiling=sum(count.values()))
                )
        print(
            reading,
            [
                r
                for r in data
                if r["reading"] == reading and r["unit"] in ("side", "picture") and r["menu"] == "/".join(K)
            ],
            flush=True,
        )
    write(directory / "edge_upper.tsv", data)
    write(directory / "edge_allowances.tsv", sites)
    return data


@lru_cache(None)
def kernel():
    with tempfile.TemporaryDirectory(prefix="astra2-edge-") as scratch:
        src = Path(__file__).with_name("edge_window.cpp")
        so = Path(scratch) / "edge.so"
        subprocess.run(
            ["g++", "-O3", "-std=c++17", "-Wall", "-Wextra", "-fPIC", "-shared", str(src), "-o", str(so)], check=True
        )
        lib = ctypes.CDLL(str(so))
    integer = ctypes.c_int
    array = ctypes.c_void_p
    lib.windows.argtypes = [array, integer, array, integer, integer, integer, array]
    lib.windows.restype = integer
    return lib


def windows(data, orders, width):
    results = np.empty((len(orders), 4), dtype=np.int32)
    assert data.flags.c_contiguous and data.ndim == 1 and data.dtype == np.uint8
    assert data.min() >= 0 and data.max() < 17
    assert (
        orders.flags.c_contiguous
        and orders.shape == (len(results), 17)
        and orders.dtype == np.uint8
        and orders.max() < 17
    )
    if len(data) <= width:
        results[:, 0] = width + 1
        results[:, 1:] = -1
        return results
    ok = kernel().windows(
        data.ctypes.data, len(data), orders.ctypes.data, NAMES.index("e"), len(results), width, results.ctypes.data
    )
    assert ok == 0
    return results


def describe(data, name, keys, widths):
    orders = np.array([alphabet(key) % 17 for key in keys], dtype=np.uint8)
    for width in widths:
        out = windows(data, orders, width)
        ok = int((out[:, 0] <= width).sum())
        best = int(np.argmin(out[:, 0]))
        cost, winner, last, skipped = map(int, out[best])
        start = (2 - winner) % 17 or 17
        first = None
        if ok:
            phase = (walk(data, orders[best]) + start) % 17
            at = np.flatnonzero(phase[1:] == 2) + 1
            first = int(at[skipped])
            assert int(at[skipped + width - 1]) == last
            assert np.sum((phase[first - 1 : last] == 1) & (phase[first : last + 1] == 2)) == cost
        if width == SIZES[0]:
            for i, key in enumerate(keys if name == A else keys[:1]):
                value = best_window(data, alphabet(key), width)
                assert (value[0] if value else width + 1) == int(out[i, 0])
        entry = {
            "book": name,
            "width": width,
            "letters": len(data),
            "eligible": ok,
            "minimum": cost if ok else "",
            "id": best + 1 if ok else "",
            "phase": start if ok else "",
            "first": first if ok else "",
            "last": last if ok else "",
            "order": "".join(sorted(keys[best], key=keys[best].get)) if ok else "",
        }
        if name == A and ok:
            check_wheel(data, keys[best], entry)
        yield entry


def check_wheel(data, key, entry):
    """Apply a legal copy at every step. Only the two target residues matter."""
    s = entry["phase"]
    kq = q = 0
    transition = steps(HOME - 1, 0)[0]
    for j, d in enumerate(data[: entry["last"] + 1]):
        p = key[NAMES[d]]
        dest = transition[s - 1][p - 1] + 1
        if repeated(dest) in (1, 2):
            target = 18 if repeated(dest) == 1 else 53
            choice = (target + HOME - s - 1) % 68 + 1
            assert repeated(choice) == p
            dest = transition[s - 1][choice - 1] + 1
            assert dest == target
        if j >= entry["first"] and dest == 53:
            q += 1
            kq += s == 18
        s = dest
    assert q == entry["width"] and kq == entry["minimum"]


def checks():
    assert {v for v in PIECES if "q" in v} == set(Q)
    assert set(K) == {"k", "ke", "ked", "kedam"}
    rng = np.random.default_rng(625318)
    for _ in range(55):
        n = int(rng.integers(10, 1000))
        w = int(rng.integers(1, 70))
        data = rng.integers(17, size=n, dtype=np.uint8)
        sets = []
        for _ in range(6):
            order = list(rng.permutation(17))
            i, j = order.index(1), NAMES.index("e")
            order[i], order[j] = order[j], order[i]
            sets.append(order)
        orders = np.array(sets, dtype=np.uint8)
        out = windows(data, orders, w)
        for i, shifts in enumerate(orders):
            simple = best_window(data, shifts, w)
            assert int(out[i, 0]) == (simple[0] if simple else w + 1)
    print("330 independent counter checks passed", flush=True)


def run(directory):
    checks()
    observed(directory)
    table = list(keys(positives(directory)[1]))
    assert len(table) == 720 and table[0] == Card.load(directory).key
    result = []
    for name, b in references():
        data = plain(b)
        widths = SIZES if name == A else SIZES[:1]
        rows = list(describe(data, name, table, widths))
        result.extend(rows)
        print(name, rows[0]["eligible"], rows[0]["minimum"], flush=True)
    write(directory / "edge_windows.tsv", result)
    good = [r for r in result if r["eligible"] and r["width"] == SIZES[0]]
    print("eligible", len(good), "min", min(good, key=lambda r: r["minimum"]), flush=True)
    print([r for r in result if r["book"] == A], flush=True)


if __name__ == "__main__":
    run(output(__doc__))
