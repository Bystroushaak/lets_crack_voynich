"""
Refit every ordinary placement with explicit spaces on both sides of each tested word.
"""

import tempfile
from common import write
from common import output
from word_gate import Site
from zero_words import ABC
from gate_break import Test
from gate_break import data
from gate_break import part
from gate_break import stops
from gate_break import valid
from gate_extend import keys
from word_gate import encode
from word_gate import kernel
from word_gate import shifts
from gate_extend import FIRST
from word_gate import changes
from gate_break import collect
from zero_test import mappings
from collections import Counter
from gate_break import extended
from bodies_next import read_tsv


def sections():
    z, _ = collect("zl")
    t, _ = collect("it")
    for name, l in z.items():
        if name not in t:
            continue
        r = t[name]
        gap = any(w.part != 1 for w in l + r)
        if len(l) == len(r):
            start = 0
            for i, (a, b) in enumerate(zip(l, r, strict=True)):
                if valid(l, i) and valid(r, i) and a.written == b.written:
                    continue
                if start < i:
                    yield int(gap) * 2, Site(l[0].page, name, start + 1, tuple(w.written for w in l[start:i]))
                start = i + 1
            if start < len(l):
                yield int(gap) * 2, Site(l[0].page, name, start + 1, tuple(w.written for w in l[start:]))
        else:
            for tail in (False, True):
                s = part(l, r, tail)
                if s:
                    yield 2 if gap else 1, Site(l[0].page, name, 1 + (len(l) - len(s) if tail else 0), s)


def extract(frags):
    out = {}
    for s in frags:
        for i, w in enumerate(s.words):
            if not w.startswith("q"):
                continue
            j = i + 1
            while j < len(s.words) and not s.words[j].startswith("q"):
                j += 1
            t = Site(s.page, s.locus, s.offset + i, s.words[i:j])
            k = (s.locus, t.offset)
            if k in out:
                a = out[k].words
                n = min(len(a), len(t.words))
                assert a[:n] == t.words[:n]
                if len(a) > len(t.words):
                    continue
            out[k] = t
    return list(out.values())


def screen(folder):
    base = mappings(ABC)
    assert len(base) == 751
    delta = shifts(base)
    groups = list(sections())
    write(
        folder / "gate_clean_runs.tsv",
        [{"add": j, "page": s.page, "line": s.locus, "first": s.offset, "words": " ".join(s.words)} for j, s in groups],
    )
    report = []
    fits = {}
    with tempfile.TemporaryDirectory() as root:
        f = kernel(root)
        for n in range(3):
            sites = extract(s for j, s in groups if j <= n)
            cases = sorted((s for s in sites if len(s.words) > 1), key=lambda s: -len(s.words))
            masks = changes(f, delta, encode(cases))
            good = set(keys(base, masks[:, :, 2]))
            if n:
                assert good <= fits[n - 1]
            fits[n] = good
            print(
                "groups",
                n,
                len(sites),
                len(cases),
                "keys",
                len(good),
                "normal",
                sum(k.home == k.after and not k.gap for k in good),
                "first",
                FIRST in good,
                flush=True,
            )
            for k in sorted(good):
                report.append({"n": n, "sites": len(sites), "multi": len(cases), **k._asdict()})
            if n == 2:
                write(
                    folder / "gate_clean_sites.tsv",
                    [{"page": s.page, "line": s.locus, "first": s.offset, "words": " ".join(s.words)} for s in sites],
                )
        before = {
            r["line"] + "." + r["start"]: tuple(r["words"].split())
            for r in read_tsv(folder / "gate_sites.tsv")
            if r["panel"] == "full"
        }
        current = {s.locus + "." + str(s.offset): s.words for s in sites}
        print(
            "old",
            len(before),
            "current",
            len(current),
            "new",
            len(set(current) - set(before)),
            "removed",
            len(set(before) - set(current)),
            flush=True,
        )
    write(folder / "gate_clean_keys.tsv", report)
    return base, fits


def masks(test, group):
    score = [0] * 17
    unworkable = 0
    for p in group:
        left, right, s = test.bound(p)
        if not (left and right):
            unworkable += 1
        for n in s:
            score[n] += 1
    return score, unworkable


def run(folder):
    base, fits = screen(folder)
    strict, aligned, full = data()
    records = []
    for tag, n, group in (("equal", 0, strict), ("aligned", 1, aligned), ("sections", 2, aligned)):
        seq = list(extended(group, full))
        hist = Counter()
        for k in sorted(fits[n]):
            test = Test(k, tuple(map(int, base[k.row])))
            counts, unworkable = masks(test, group)
            hist[len(group) - max(counts)] += 1
            best = [i for i in range(17) if counts[i] == max(counts)]
            works = [n for n in best if max(counts) == len(group) and not any(stops(test, c, n) for c in seq)]
            records.append(
                dict(
                    panel=tag,
                    **k._asdict(),
                    n=len(group),
                    side_error=unworkable,
                    miss=len(group) - max(counts),
                    zero=len(group) - counts[0],
                    best=" ".join(map(str, best)),
                    works=" ".join(map(str, works))
                )
            )
        print(
            tag,
            sorted(hist.items())[:5],
            "perfect",
            [(r["row"], r["works"]) for r in records if r["panel"] == tag and r["works"]][:9],
            "no turn",
            min(r["zero"] for r in records if r["panel"] == tag),
            flush=True,
        )
    write(folder / "gate_clean_turns.tsv", records)


if __name__ == "__main__":
    run(output(__doc__))
