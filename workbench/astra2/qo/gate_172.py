"""
Find the shortest conflicting pairs on the common-return card and try one free slot in every position.
"""

from common import folio
from common import write
from pathlib import Path
from common import output
from word_gate import card
from zero_words import ABC
from common import capacity
from common import readings
from gate_chain import Chain
from gate_chain import Route
from gate_chain import brute
from gate_chain import solve
from gate_chain import direct
from gate_chain import groups
from gate_chain import labels
from gate_extend import FIRST
from read_gate import SPECIAL
from gate_chain import DOMAINS
from gate_chain import compact
from zero_test import mappings
from gate_chain import show_menu
from zero_words import consensus
from gate_chain import clauses_for
from gate_chain import transitions
from itertools import combinations

CENTRE = ("f114v.3", "f77v.14", "f79r.14")
OTHER = "f88r.27"


def load(folder: Path) -> tuple[tuple[int, ...], list[Chain], list[Route]]:
    book = consensus()
    connected = {(s["locus"], s["position"]) for run in capacity.runs(book) for s in run[1:]}
    places = tuple(map(int, mappings(ABC)[FIRST.row]))
    chains = groups(folder, "earlier", connected)
    paths = [tuple(transitions(FIRST, places, r) for r in chain) for chain in chains]
    assert len(chains) == 2439 and sum(map(len, chains)) == 3494
    return places, chains, paths


def trace_rows(chain: Chain, series: Route, places: tuple[int, ...]):
    disc = card(places, FIRST.home, FIRST.after, FIRST.gap, "q")
    for item, menu in zip(chain, series, strict=True):
        assert direct(disc, item) == menu
        for src in readings(item.page):
            tokens = folio(item.page, src)[item.locus][item.offset - 1 : item.offset - 1 + len(item.words)]
            assert item.words == tuple(w.written for w in tokens)
            assert all(not w.uncertain and len(w.variants) == 1 for w in tokens)
        yield {"line": item.locus, "offset": item.offset, "words": " ".join(item.words), "allowed": show_menu(menu)}


def minimal_three(constraints: tuple[int, ...]) -> set[tuple[int, ...]]:
    """With a union of three or more slots choose three distinct slots, or satisfy two singleton clauses together."""
    both = set()
    three = set()
    for a, b in combinations(DOMAINS, 2):
        local = [c for c in constraints if not c & ~(a | b)]
        both.update(ab for ab in combinations(local, 2) if not brute(ab))
        three.update(abc for abc in combinations(local, 3) if not brute(abc))
    assert not both
    return three


def can(series: Route, cuts: tuple[int, ...], wild: int = 16, flags: int = 15) -> bool:
    """At the opening of a chain choose the initial position freely."""
    free = {q for q in range(4) if flags & (1 << q)}
    options = {x for i, x in enumerate(cuts) if i != wild} | free
    for menu in series:
        ends = {menu[x] for x in options if menu[x] >= 0}
        if not ends:
            return False
        options = {cuts[v] for v in ends if v != wild}
        if wild in ends:
            options |= free
    return True


def run(folder: Path) -> None:
    places, chains, paths = load(folder)
    pairs, req = clauses_for(chains, paths, False)
    assert (pairs, len(req)) == (1055, 234)
    clashes = minimal_three(tuple(req))
    assert len(clashes) == 1
    (proof,) = clashes
    assert {chains[req[c][0]][req[c][1]].locus for c in proof} == set(CENTRE)
    assert not solve(proof) and all(solve(ab) for ab in combinations(proof, 2))
    steps = []
    for c in sorted(proof):
        i, j = req[c]
        steps.extend(trace_rows(chains[i][j : j + 2], paths[i][j : j + 2], places))
    print("Sole contradictory triple", steps, flush=True)
    relaxed = []
    for index, block in enumerate(DOMAINS):
        for flags in range(1, 16):
            core = compact([c & ~block for c in req if not c & (flags << (4 * index))])
            code = solve(core)
            relaxed.append(
                {
                    "free_slot": index + 1,
                    "flags": flags,
                    "commands": " ".join(t for j, t in enumerate(SPECIAL) if flags >> j & 1),
                    "success": int(bool(code)),
                }
            )
    assert [(r["free_slot"], r["flags"]) for r in relaxed if r["success"]] == [(17, 7), (17, 15)]
    write(folder / "gate_freedom.tsv", relaxed)
    choices = []
    core = list(compact([c for c in req if not c & DOMAINS[16]]))
    while code := solve(tuple(core)):
        assert all((code | DOMAINS[16]) & c for c in req)
        core.append(((1 << 64) - 1) & ~code)
        choices.append(labels(code))
    assert len(choices) == 5
    info = []
    for number, cuts in enumerate(choices):
        assert all(can(p[j : j + 2], cuts) for p in paths for j in range(len(p) - 1))
        bad = [i for i, p in enumerate(paths) if not can(p, cuts)]
        assert OTHER in {chains[i][0].locus for i in bad}
        for i in bad:
            info.append(
                {
                    "case": number + 1,
                    "commands": " ".join(SPECIAL[x] for x in cuts[:-1]) + " *",
                    "line": chains[i][0].locus,
                    "words": " | ".join(" ".join(s.words) for s in chains[i]),
                    "paths": " | ".join(show_menu(m) for m in paths[i]),
                }
            )
    (chain,) = [i for i, c in enumerate(chains) if c[0].locus == OTHER and len(c) == 3]
    assert paths[chain] == ((-1, 0, 5, -1), (10, 11, 16, -1), (-1, -1, 0, -1))
    assert all(c[0] == 0 and c[5] == 1 and c[10] != 2 and c[11] != 2 for c in choices)
    steps.extend(trace_rows(chains[chain], paths[chain], places))
    write(folder / "gate_172.tsv", steps)
    write(folder / "gate_free_chains.tsv", info)
    print("Only slot 17. All five assignments fail", OTHER, flush=True)


if __name__ == "__main__":
    run(output(__doc__))
