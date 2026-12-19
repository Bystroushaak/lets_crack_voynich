"""
Keep every q passage intact and disturb only its links.
Fresh lower bound on the number of distinguishable slot types in each draw.
"""

import random
import argparse
from common import write
from pathlib import Path
from gate_172 import load
from gate_four import RIM
from gate_four import TOP
from gate_four import use
from gate_copy import Lift
from gate_copy import SEED
from gate_copy import arms
from gate_copy import lift
from gate_cuts import cuts
from gate_cuts import trim
from zero_words import ABC
from gate_copy import model
from gate_copy import paper
from gate_copy import plans
from gate_four import NAMES
from gate_four import SIGNS
from itertools import chain
from gate_cuts import firsts
from read_gate import SPECIAL
from gate_leave import allowed
from zero_words import options
from collections import Counter
from functools import lru_cache
from bodies_next import read_tsv
from gate_four_check import kept
from gate_min import reduce_paths
from collections import defaultdict

FIXED = Lift(tuple(RIM[SIGNS.index(t)] for t in ABC), 45, 11, 34)
CALLS = tuple(SPECIAL.index(w) for w in TOP)


def pool(chains, side):
    grouped = defaultdict(list)
    for i, group in enumerate(chains):
        if len(group) == 1:
            continue
        for j, site in enumerate(group):
            menu = tuple(x for x, _ in options(site.words[0]))
            assert menu == SPECIAL[: len(menu)]
            stratum = (site.page if side else "*", j == 0, j == len(group) - 1, len(site.words), menu)
            grouped[stratum].append((i, j))
    return [t for t in grouped.values() if len(t) > 1]


def deal(chains, bins, rng):
    rev = [[(i, j) for j in range(len(g))] for i, g in enumerate(chains)]
    if rng is not None:
        for indices in bins:
            for src, (i, j) in zip(rng.sample(indices, len(indices)), indices, strict=True):
                rev[i][j] = src
    return rev


def permute(rows, rev):
    return [tuple(rows[i][j] for i, j in order) for order in rev]


def counts(rows, rev):
    moved = changed = link = 0
    for i, col in enumerate(rev):
        for j, (s, t) in enumerate(col):
            moved += (i, j) != (s, t)
            changed += rows[i][j].words != rows[s][t].words
            link += int(j and col[j - 1] != (s, t - 1))
    return moved, changed, link


@lru_cache(12000)
def rest(route, required):
    return cuts(route, 17, required)


def bound(rows):
    demanded = {firsts(t) for t in rows if firsts(t).bit_count() == 1}
    full = sum(1 << (4 * p) for p in range(17))
    must = sum(demanded)
    stuff = {full * val for val in demanded}
    for path in reduce_paths(rows):
        if len(path) == 1 and firsts(path) & must:
            continue
        stuff.update(rest(path, must))
    return trim(stuff)


def success(routes, card):
    accepted = count = 0
    final = Counter(card)
    for menus in routes:
        viable = 0
        for a, w in final.items():
            pos = menus[0][a]
            if pos < 0:
                continue
            for menu in menus[1:]:
                pos = menu[card[pos]]
                if pos < 0:
                    break
            else:
                viable += w
        count += viable
        accepted += int(viable > 0)
    return accepted, count


def controls(chains, rows, physical, cards):
    assert TOP == cards[0] and len(physical) == len(rows) == len(chains) == 2439
    assert all(v == paper(FIXED, t) for t, v in zip(chains, physical, strict=True))
    assert success(physical, CALLS) == (2439, 141972)
    rng = random.Random(SEED + 211)
    for _ in range(120):
        source = " ".join("".join(rng.choices(NAMES, k=rng.randint(1, 7))) for _ in range(9))
        top = rng.randint(1, 68)
        text, end = use(source, top)
        assert (top, end) in kept(text.split(), TOP)
    for b in (False, True):
        bins = pool(chains, b)
        perm = deal(chains, bins, rng)
        altered = permute(chains, perm)
        transformed = permute(physical, perm)
        assert Counter(chain.from_iterable(chains)) == Counter(chain.from_iterable(altered))
        assert list(map(len, chains)) == list(map(len, altered))
        for g, h in zip(chains, altered, strict=True):
            for s, t in zip(g, h, strict=True):
                assert (not b or s.page == t.page) and len(s.words) == len(t.words)
                assert [z for z, _ in options(s.words[0])] == [z for z, _ in options(t.words[0])]
        cases = [i for i, g in enumerate(altered) if len(g) > 1]
        for j in rng.sample(cases, 100):
            assert paper(FIXED, altered[j]) == transformed[j]
            tests = kept(tuple(w for t in altered[j] for w in t.words), TOP)
            assert success([transformed[j]], CALLS) == (int(bool(tests)), len(tests))
            assert bool(tests) == bool(arms(transformed[j], CALLS))
    print("Fixed physical card, planted sources and reassembled passages verified.", flush=True)


def analyze(folder, draws, name):
    places, chains, rows = load(folder)
    assert tuple((p - 1) % 17 + 1 for p in FIXED.row) == places
    physical = lift(FIXED, plans(FIXED.row, chains, rows))
    cards = [tuple(r["actions"].split()) for r in read_tsv(folder / "gate_cards.tsv")]
    controls(chains, rows, physical, cards)
    summary = []
    choices = []
    for b in (False, True):
        bins = pool(chains, b)
        tag = "same_side" if b else "across"
        rng = random.Random(SEED + 213 + int(b))
        movable = sum(map(len, bins))
        for draw in range(draws + 1):
            order = deal(chains, bins, rng if draw else None)
            moved, changed, link = counts(chains, order)
            fit = [success(permute(physical, order), tuple(SPECIAL.index(t) for t in card)) for card in cards]
            new = permute(rows, order)
            cnf = bound(new)
            allowed_sets = [int(bool(model(cnf, 17)))]
            for n in range(1, 5):
                sets = list(allowed(cnf, n))
                allowed_sets.append(len(sets))
                if n == 4:
                    choices.extend({"type": tag, "draw": draw, "slots": " ".join(str(x + 1) for x in q)} for q in sets)
            assert draw or allowed_sets == [0, 0, 0, 13, 179]
            entry = {
                "type": tag,
                "draw": draw,
                "movable": movable,
                "moved": moved,
                "changed": changed,
                "links": link,
                "chains": len(chains),
                "fail": len(chains) - fit[0][0],
                "starts": fit[0][1],
                "best8": len(chains) - max(a for a, n in fit),
                "worst8": len(chains) - min(a for a, n in fit),
                "clauses": len(cnf),
                **{f"relaxed{i}": s for i, s in enumerate(allowed_sets)},
            }
            summary.append(entry)
            if draw <= 3 or draw % 50 == 0:
                print(*entry.values(), flush=True)
        chosen = [r for r in summary if r["type"] == tag and r["draw"]]
        for field in ("fail", "starts", "relaxed0", "relaxed1", "relaxed2", "relaxed3", "relaxed4"):
            values = sorted(r[field] for r in chosen)
            print(tag, field, values[0], values[draws // 2], values[-1], sum(x > 0 for x in values), flush=True)
    write(folder / (name + ".tsv"), summary)
    write(folder / (name + "_sets.tsv"), choices)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--draws", type=int, default=199)
    parser.add_argument("--name", default="gate_links")
    args = parser.parse_args()
    analyze(args.out, args.draws, args.name)
