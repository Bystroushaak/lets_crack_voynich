"""
Check the cost of the local cth rule on agreed ordinary words.
Distinguish a changed spelling from a changed position on the one-home wheel.
"""

from common import folio
from common import write
from common import output
from one_bench import pen
from common import readings
from one_home import starts
from one_bench import ORDERS
from one_bench import expand
from zero_words import split
from gate_rows import collect
from one_home import COMMANDS
from typing import NamedTuple
from collections import Counter
from functools import lru_cache
from one_bench_check import ALL
from one_bench import transcribe
from one_bench_check import FIXED
from collections import defaultdict
from one_bench_check import run_words


class Cell(NamedTuple):
    page: str
    locus: str
    idx: int
    ink: str

    def addr(self):
        return self.locus + "." + str(self.idx)


def sample():
    z, _ = collect("zl")
    t, _ = collect("it")
    for line, first in z.items():
        second = t.get(line, ())
        if len(first) != len(second) or any(x.part != 1 for x in first + second):
            continue
        row = []
        for i, (l, r) in enumerate(zip(first, second, strict=True)):
            w = l.written
            ok = bool(w) and w == r.written and "?" not in w
            ok = ok and all(
                not x.uncertain and len(x.variants) == 1 and x.before == (" " if i else "|") for x in (l, r)
            )
            ok = ok and (i + 1 == len(first) or first[i + 1].before == second[i + 1].before == " ")
            if ok:
                row.append(Cell(l.page, line, i + 1, w))
            elif row:
                yield tuple(row)
                row = []
        if row:
            yield tuple(row)


@lru_cache(None)
def candidate(w, order, k):
    try:
        raw = expand(w, order, k) if order else w
    except ValueError:
        return None
    if split(raw.removeprefix("q")) is None:
        return None
    return raw


@lru_cache(None)
def valid(w, order, k):
    raw = candidate(w, order, k)
    return raw if raw and turns((raw,)) else None


def turns(sequence):
    return run_words(dict(zip(ALL, ALL, strict=True)), sequence, FIXED, COMMANDS)


def choices(words, folder):
    rows = []
    pairs = []
    on_page = defaultdict(list)
    for c in words:
        on_page[c.page, c.ink].append(c)
    for k in (False, True):
        for order in ORDERS:
            counts = Counter()
            for cell in words:
                raw = valid(cell.ink, order, k)
                old = valid(cell.ink, "", k)
                label = "kept" if raw and old else "gain" if raw else "loss" if old else "outside"
                counts[label] += 1
                if label in ("gain", "loss"):
                    if label == "loss":
                        raw = cell.ink
                    result = pen(raw, order, k)
                    assert result != raw and expand(result, order, k) == raw
                    other = raw if label == "gain" else result
                    linked = on_page[cell.page, other]
                    if linked:
                        counts[label + "_same_side"] += 1
                    pairs.append(
                        {
                            "k": int(k),
                            "order": order,
                            "status": label,
                            "where": cell.addr(),
                            "ink": cell.ink,
                            "other": other,
                            "same_side": " ".join(c.addr() for c in linked),
                        }
                    )
            rows.append(
                dict(
                    k=int(k),
                    order=order,
                    n=len(words),
                    **{s: counts[s] for s in ("kept", "gain", "loss", "outside", "gain_same_side", "loss_same_side")}
                )
            )
            print(rows[-1], flush=True)
    write(folder / "bench_spelling.tsv", rows)
    write(folder / "bench_cost.tsv", pairs)


@lru_cache(None)
def stable(w, k):
    return all(valid(w, order, k) == w for order in ORDERS)


def code(state):
    return " ".join(map(str, sorted(state)))


def links(groups, k, folder):
    shown = 0
    for g in groups:
        for i, cell in enumerate(g):
            if cell.ink.count("cth") + int(k) * cell.ink.count("ckh") != 1:
                continue
            candidates = [valid(cell.ink, order, k) for order in ORDERS]
            if not all(candidates):
                continue
            assert len(set(candidates)) == 3
            a = i
            while a and stable(g[a - 1].ink, k):
                a -= 1
            b = i + 1
            while b < len(g) and stable(g[b].ink, k):
                b += 1
            excerpt = tuple(r.ink for r in g[a:b])
            paths = [turns(excerpt[: i - a] + (x,) + excerpt[i - a + 1 :]) for x in candidates]
            assert paths[0] == paths[1]
            here = turns(excerpt[: i - a] + (candidates[0],))
            short = turns(excerpt[: i - a] + (candidates[2],))
            assert set(here) == set(short)
            assert all((here[s] - short[s]) % 68 == 34 for s in here)
            next_q = next((x for x in g[i + 1 : b] if x.ink.startswith("q")), None)
            if not next_q:
                assert set(paths[0]) == set(paths[2])
            diff = set(paths[0]) ^ set(paths[2])
            if diff or shown < 4:
                for r, mode in enumerate(ORDERS):
                    text = expand(" ".join(excerpt), mode, k)
                    assert paths[r] == {s: end for s, src, end in starts(text)}
                    for s in paths[r]:
                        letters, end = transcribe(" ".join(excerpt), s, True, mode, k)
                        assert end == paths[r][s] and transcribe(letters, s, False, mode, k) == (" ".join(excerpt), end)
                shown += 1
            yield {
                "k": int(k),
                "where": cell.addr(),
                "page": cell.page,
                "first": a + g[0].idx,
                "marked": cell.ink,
                "words": " ".join(excerpt),
                "prior": int(any(w.startswith("q") for w in excerpt[: i - a])),
                "later": next_q.ink if next_q else "",
                "two": len(paths[0]),
                "one": len(paths[2]),
                "changes": len(diff),
                "two_only": code(set(paths[0]) - set(paths[2])),
                "one_only": code(set(paths[2]) - set(paths[0])),
            }


def audit(c):
    for source in readings(c.page):
        w = folio(c.page, source)[c.locus][c.idx - 1]
        print(source, c.addr(), w.written, flush=True)
        if source in ("zl", "it"):
            assert w.written == c.ink


def run(folder):
    assert set(turns(("chctho".replace("cth", "tch"),))) == set(turns(("chchto",))) == set(turns(("chto",)))
    cases = list(sample())
    words = [c for g in cases for c in g]
    known = {c.addr(): c for c in words}
    choices(words, folder)
    pairs = []
    for k in (False, True):
        result = list(links(cases, k, folder))
        pairs += result
        print(
            "include k",
            k,
            len(result),
            "later q",
            sum(bool(t["later"]) for t in result),
            "distinguish",
            sum(bool(t["changes"]) for t in result),
            Counter((t["two"] > 0, t["one"] > 0) for t in result),
            flush=True,
        )
        for t in sorted((x for x in result if x["changes"]), key=lambda r: (min(r["two"], r["one"]), len(r["words"])))[
            :3
        ]:
            print(t, flush=True)
            audit(known[t["where"]])
    write(folder / "bench_joints.tsv", pairs)


if __name__ == "__main__":
    run(output(__doc__))
