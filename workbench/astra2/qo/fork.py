"""On f107v the same qokchey leaves no room for an expanded k on one of two routes."""

from common import folio
from common import steps
from common import write
from common import output
from common import samples
from common import capacity
from itertools import chain
from itertools import product
from itertools import pairwise
from collections import Counter
from functools import lru_cache
from anchor_spokes import PIECES
from anchor_spokes import splits
from dataclasses import dataclass
from collections import defaultdict

PAIR = ("qokchey qekchdy", "qokchey qokaiin")
MORE = ("okchdy qekedy", "okchdy qokam")
DIRECT = "qkor"
EXAMPLES = (
    ("f107v", 18, 2, PAIR[0]),
    ("f107v", 38, 3, PAIR[1]),
    ("f76r", 51, 1, DIRECT),
    ("f85r1", 28, 3, MORE[0]),
    ("f115v", 2, 9, MORE[1]),
    ("f108v", 46, 3, "qkain"),
)
EXTRA = tuple(sorted(u for u in PIECES if u.startswith("k") and len(u) > 1))


def verify_examples():
    for reading in ("zl", "it", "remotefox"):
        for page, n, i, text in EXAMPLES:
            line = folio(page, reading)[f"{page}.{n}"]
            match = line[i - 1 : i - 1 + len(text.split())]
            assert " ".join(w.written for w in match) == text
            assert not any(w.uncertain for w in match)
            assert all(w.before == " " for w in match[1:])
    assert {u for u in PIECES if "q" in u} == {"q", "qo", "qok", "qokar"}
    assert all(PIECES[u] == {(1, 52)} for u in PIECES if "q" in u)
    assert not any(u.startswith(("ok", "ko", "kch", "kam", "kai")) for u in PIECES)
    assert len(EXTRA) == 12
    count = 0
    for home in range(68):
        for state, row in enumerate(steps(home, 0)[0]):
            only = [p for p, t in enumerate(row) if t == 52]
            assert only == [(52 + home - state) % 68]
            count += 1
    print("checked scans' transcriptions and", count, "VM2 turns to q", flush=True)


@lru_cache(None)
def cut(word, maximum):
    return tuple(v for v in splits(word) if not word.startswith("q") or len(v[0]) <= maximum)


@lru_cache(None)
def cut_pair(phrase, maximum):
    return tuple(tuple(chain.from_iterable(v)) for v in product(*(cut(w, maximum) for w in phrase.split())))


def conflict(paths, fixed, after):
    """Use a fresh state after every distinct ordinary path. Only forced coincidences count."""
    table = defaultdict(set)
    for n, labels in enumerate(paths):
        state = ("free", n)
        for i, word in enumerate(labels):
            outgoing = table[state]
            if any(w != word and (word.startswith(w) or w.startswith(word)) for w in outgoing):
                return True
            outgoing.add(word)
            if word.startswith("q"):
                state = ("q", word if after == "by_cut" else (n, i) if after == "unshared" else "Q")
            elif word.startswith("k") and fixed:
                state = ("k",)
            else:
                state += (word,)
    return False


def check(phrases, attempt, maximum=2, fixed=False, after="common"):
    choices = [cut_pair(text, maximum) for text in phrases]
    assert all(choices)
    kept = 0
    first = None

    def scan(parts):
        nonlocal kept, first
        if conflict(parts + (attempt,), fixed, after):
            return
        if len(parts) == len(choices):
            if first is None:
                first = parts
            kept += 1
            return
        for t in choices[len(parts)]:
            scan(parts + (t,))

    scan(())
    return kept, first


def logic():
    """Compare the two routes, the extra whole cut and inherited state."""
    tests = (
        ("same_side", PAIR, 2, False, "common", False, True),
        ("same_side_by_cut", PAIR, 2, False, "by_cut", False, True),
        ("same_side_whole", PAIR, 3, False, "common", True, True),
        ("same_side_history", PAIR, 2, False, "unshared", True, True),
        ("same_side_first_changed", ("qokchey qokchdy", PAIR[1]), 2, False, "common", True, True),
        ("same_side_second_changed", (PAIR[0], "qokchey qokedy"), 2, False, "common", True, True),
        ("direct_only", (DIRECT,), 2, False, "common", True, False),
        ("two_only", (PAIR[0], DIRECT), 2, False, "common", True, False),
        ("all_three", PAIR + (DIRECT,), 2, False, "common", False, False),
        ("all_three_by_cut", PAIR + (DIRECT,), 2, False, "by_cut", False, True),
        ("other_sides", MORE, 4, True, "common", False, True),
        ("other_sides_by_cut", MORE, 4, True, "by_cut", False, True),
        ("other_sides_free_k", MORE, 4, False, "common", True, True),
        ("both_pairs", PAIR + MORE + (DIRECT,), 4, True, "common", False, False),
    )
    for name, evidence, maximum, fixed, after, via_o, via_qo in tests:
        count, _base = check(evidence, (), maximum, fixed, after)
        assert count > 0, name
        for start, wanted in ((("q", "o"), via_o), (("qo",), via_qo)):
            extensions = EXTRA if name in ("same_side", "same_side_by_cut", "direct_only", "other_sides") else ("ke",)
            for ext in extensions:
                length, example = check(evidence, start + (ext,), maximum, fixed, after)
                if ext == "ke" or not wanted:
                    assert bool(length) == wanted, (name, start, ext, length)
                yield {
                    "test": name,
                    "maximum": maximum,
                    "k_reset": int(fixed),
                    "after_q": after,
                    "route": "/".join(start),
                    "extra": ext,
                    "control": count,
                    "passes": length,
                    "one_cutting": "  ".join("/".join(x) for x in example or ()),
                }


@dataclass(frozen=True)
class Site:
    side: str
    locus: str
    pos: int
    left: str
    right: str

    def place(self):
        return f"{self.locus}.{self.pos}"


def bare(body):
    return body.startswith("k") and len(body) > 1 and not body.startswith(EXTRA)


def site_pairs(book):
    for group in capacity.runs(book):
        for a, b in pairwise(group):
            if b["word"].startswith("q") and len(b["word"]) > 1:
                yield Site(a["page"], a["locus"], a["position"], a["word"], b["word"])


def qk(book):
    for group in capacity.runs(book):
        for token in group:
            w = token["word"]
            if w.startswith("qk"):
                yield {
                    "page": token["page"],
                    "locus": token["locus"],
                    "pos": token["position"],
                    "word": w,
                    "forced": int(bare(w[1:])),
                    "literal": int(bool(cut(w, 2))),
                }


def roles(first, second, tag, literal):
    start = {"Q": "qok", "K": "ok"}[tag]
    if not first.startswith(start) or not bare(first[len(start) - 1 :]) or "q" in first[1:]:
        return 0
    if literal and not (cut(first, 2) and cut(second, 2)):
        return 0
    if second[1] != "o":
        return -1
    if second.startswith("qok") and bare(second[2:]):
        return 1
    return 0


def pairs(entries, tag, literal):
    forced = defaultdict(list)
    follower = defaultdict(list)
    for site in entries:
        val = roles(site.left, site.right, tag, literal)
        if val:
            (forced if val < 0 else follower)[site.left].append(site)
    for word in sorted(forced.keys() & follower.keys()):
        for a, b in product(forced[word], follower[word]):
            yield {
                "prior": word,
                "short": a.place(),
                "begins": a.right,
                "other": b.place(),
                "follows": b.right,
                "side": int(a.side == b.side),
                "line": int(a.locus == b.locus),
            }


def minimum(records):
    # A complete bipartite graph per left word. Removing occurrences, not individual glyphs.
    a = defaultdict(set)
    b = defaultdict(set)
    for r in records:
        a[r["prior"]].add(r["short"])
        b[r["prior"]].add(r["other"])
    return sum(min(len(a[k]), len(b[k])) for k in a)


def shuffled(entries, n=999):
    """Descriptive availability of a selected witness. Keep the page and q starts."""
    import numpy as np

    sides = defaultdict(list)
    for site in entries:
        sides[site.side].append(site)
    rng = np.random.default_rng(1071838)
    buffers = []
    for group in sides.values():
        idx = np.array(
            [i for i, s in enumerate(group) if roles(s.left, "qkor", "Q", True) or roles(s.left, "qkor", "K", True)],
            dtype=int,
        )
        if not len(idx):
            continue
        kinds = np.array([roles("qokchey", s.right, "Q", True) for s in group])
        buffers.append(([group[i] for i in idx], idx, kinds))
    for j in range(n + 1):
        left = Counter()
        right = Counter()
        for sites, idx, kinds in buffers:
            values = kinds if not j else rng.permutation(kinds)
            for s, k in zip(sites, values[idx]):
                if k:
                    (left if k < 0 else right)[s.side, s.left] += 1
        counts = Counter()
        for (page, word), v in left.items():
            tag = "q" if word.startswith("q") else "k"
            for (p, w), t in right.items():
                if w == word:
                    counts[tag] += v * t
                    if p == page:
                        counts[tag + "same"] += v * t
        yield {"draw": j, "q": counts["q"], "qsame": counts["qsame"], "k": counts["k"], "ksame": counts["ksame"]}


def run(directory):
    verify_examples()
    rules = list(logic())
    write(directory / "fork_rules.tsv", rules)
    chosen = []
    direct = []
    totals = []
    for sample, book in samples():
        cells = list(site_pairs(book))
        events = list(qk(book))
        direct.extend(dict(sample=sample, **e) for e in events)
        for tag, literal in product(("Q", "K"), (True, False)):
            cases = list(pairs(cells, tag, literal))
            sides = [a for a in cases if a["side"]]
            sites = sum(e["forced"] and (e["literal"] or not literal) for e in events)
            core = {"sample": sample, "entry": tag, "full": int(literal)}
            chosen.extend(dict(**core, **v) for v in cases)
            totals.append(
                dict(
                    **core,
                    pairs=len(cases),
                    same=len(sides),
                    minimum_sites=minimum(cases),
                    qk=len(events),
                    direct=sites,
                )
            )
            print(totals[-1], flush=True)
        if sample == "agreement":
            draws = list(shuffled(cells))
            assert (draws[0]["q"], draws[0]["qsame"], draws[0]["k"]) == (3, 1, 1)
            write(directory / "fork_deals.tsv", draws)
            print(
                "one or more", {k: sum(r[k] > 0 for r in draws[1:]) for k in ("q", "qsame", "k", "ksame")}, flush=True
            )
    write(directory / "fork_pairs.tsv", chosen)
    write(directory / "fork_direct.tsv", direct)
    write(directory / "fork_counts.tsv", totals)


if __name__ == "__main__":
    run(output(__doc__))
