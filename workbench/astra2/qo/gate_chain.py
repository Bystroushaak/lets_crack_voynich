"""
Check whether the visible slot can prescribe one q length across consecutive passages.
"""

import random
import itertools
from common import write
from pathlib import Path
from common import output
from read_gate import Gate
from word_gate import Site
from word_gate import card
from zero_words import ABC
from common import capacity
from read_gate import LABELS
from zero_words import split
from gate_extend import FIRST
from read_gate import SPECIAL
from zero_test import mappings
from zero_words import options
from collections import Counter
from functools import lru_cache
from gate_extend import Setting
from bodies_next import read_tsv
from zero_words import consensus
from collections.abc import Iterator

ALL = (1 << 68) - 1
DOMAINS = tuple(15 << (4 * k) for k in range(17))
SEED = 175309
Chain = tuple[Site, ...]
Menu = tuple[int, ...]
Route = tuple[Menu, ...]


def combine(clauses: list[int]) -> int:
    value = 0
    for c in clauses:
        value |= c
    return value


def bit(p: int, q: int) -> int:
    return 1 << (4 * p + q)


def encode(cmd: tuple[int, ...]) -> int:
    return sum(bit(p, q) for p, q in enumerate(cmd))


def labels(code: int) -> tuple[int, ...]:
    row = tuple(((code >> i) & 15).bit_length() - 1 for i in range(0, 68, 4))
    assert all(0 <= x < 4 for x in row) and encode(row) == code
    return row


def compact(clauses: list[int]) -> tuple[int, ...]:
    # If two conditions are nested, meeting the stronger one suffices.
    result = []
    for c in sorted(set(clauses), key=lambda v: (v.bit_count(), v)):
        if not any((old & c) == old for old in result):
            result.append(c)
    return tuple(result)


def solve(clauses: tuple[int, ...], domain: int = ALL) -> int:
    """One of four actions per slot. Each condition allows a union of slot/action pairs."""
    while True:
        pres = domain
        best = ALL
        size = 69
        for c in clauses:
            v = c & domain
            if not v:
                return 0
            active = v
            while active:
                place = ((active & -active).bit_length() - 1) // 4
                block = DOMAINS[place]
                if not (domain & block & ~v):
                    break
                active &= ~block
            else:
                if not v & ~block:
                    domain = (domain & ~block) | v
                    continue
                if v.bit_count() < size:
                    best, size = v, v.bit_count()
        if pres == domain:
            break

    if size == 69:
        result = sum((block & domain) & -(block & domain) for block in DOMAINS)
        assert all(result & c for c in clauses)
        return result

    while best:
        x = best & -best
        block = DOMAINS[(x.bit_length() - 1) // 4]
        new = solve(clauses, (domain & ~block) | x)
        if new:
            return new
        best -= x
    return 0


def groups(folder: Path, panel: str, connected: set[tuple[str, int]]) -> list[Chain]:
    items = [
        Site(r["page"], r["line"], int(r["start"]), tuple(r["words"].split()))
        for r in read_tsv(folder / "gate_sites.tsv")
        if r["panel"] == panel
    ]
    found = []
    chain = []
    for s in items:
        if chain:
            prev = chain[-1]
            if (
                prev.locus != s.locus
                or prev.offset + len(prev.words) != s.offset
                or (s.locus, s.offset) not in connected
            ):
                found.append(tuple(chain))
                chain = []
        chain.append(s)
    if chain:
        found.append(tuple(chain))
    assert sum(map(len, found)) == len(items)
    return found


def roster(folder: Path, panel: str) -> list[Setting]:
    return [
        Setting(*(int(r[x]) for x in Setting._fields))
        for r in read_tsv(folder / "gate_roster.tsv")
        if r["panel"] == panel
    ]


@lru_cache(None)
def prepare(words: tuple[str, ...]) -> tuple[tuple[int, ...], ...]:
    first = tuple(tuple(ABC.index(c) for c in body) for _, body in options(words[0]))
    more = tuple(tuple(ABC.index(c) for c in split(w)) for w in words[1:])
    return first + more


def transitions(key: Setting, places: tuple[int, ...], s: Site) -> Menu:
    row = prepare(s.words)
    n = len(row) - len(s.words) + 1
    delta = tuple(p - key.home for p in places)
    ends = []
    for head in row[:n]:
        top = (key.after - 1 - sum(delta[i] for i in head) - key.gap) % 17
        for word in row[n:]:
            if top == places[word[0]] - 1:
                ends.append(-1)
                break
            top = (top - sum(delta[i] for i in word) - key.gap) % 17
        else:
            ends.append(top)
    return tuple(ends + [-1] * (4 - len(ends)))


def need(menu: Menu) -> int:
    return sum(1 << j for j, x in enumerate(menu) if x >= 0)


def pair_rules(routes: list[Route]) -> dict[int, tuple[int, int]]:
    necessary = {}
    for i, series in enumerate(routes):
        for j, (a, b) in enumerate(itertools.pairwise(series)):
            required = need(b)
            c = combine([required << (4 * p) for p in a if p >= 0])
            necessary.setdefault(c, (i, j))
    return necessary


def minimal(items: tuple[int, ...]) -> tuple[int, ...]:
    assert not solve(items)
    result = list(items)
    for c in reversed(items):
        check = tuple(v for v in result if v != c)
        if not solve(check):
            result.remove(c)
    assert not solve(tuple(result)) and all(solve(tuple(v for v in result if v != c)) for c in result)
    return tuple(result)


def brute(clauses: tuple[int, ...]) -> bool:
    """Assign one literal in the smallest condition. Exhaust all choices directly."""
    if not clauses:
        return True
    seed = min(clauses, key=int.bit_count)
    for j in range(68):
        if not (seed >> j) & 1:
            continue
        smaller = tuple(c & ~DOMAINS[j // 4] for c in clauses if not (c >> j) & 1)
        if brute(smaller):
            return True
    return False


def direct(disc: Gate, s: Site) -> Menu:
    ends = []
    for q in SPECIAL:
        ink = " ".join(s.words)
        trial = Gate(disc.rim, disc.home, disc.after_q, disc.space, (q,) * 17)
        if not s.words[0].startswith(q):
            ends.append(-1)
            continue
        try:
            letters, end = trial.use(ink, disc.home, True)
        except ValueError:
            ends.append(-1)
            continue
        assert trial.use(letters, disc.home) == (ink, end)
        ends.append((end - 1 - disc.space) % 17)
    return tuple(ends)


def check(full: list) -> None:
    rng = random.Random(SEED)
    for _ in range(150):
        sample = tuple(rng.randint(0, 255) for _ in range(8))
        truth = any(all(c & (1 << a | 1 << b) for c in sample) for a in range(4) for b in range(4, 8))
        assert truth == bool(solve(sample)) == brute(sample)
    for _ in range(10):
        row = rng.choice(full)
        places = tuple(map(int, row))
        key = Setting(0, rng.randint(1, 17), rng.randint(1, 17), rng.randrange(17))
        d = card(row, key.home, key.after, key.gap, "q")
        actions = tuple(rng.randrange(4) for _ in range(17))
        disc = Gate(d.rim, key.home, key.after, key.gap, tuple(SPECIAL[i] for i in actions))
        proof = encode(actions)
        routes = []
        for _ in range(30):
            position = rng.randrange(1, 18)
            series = []
            for _ in range(4):
                first = LABELS[position - 1] + "".join(rng.choices(LABELS, k=3))
                msg = first
                ink, end = disc.use(msg, position)
                for _ in range(2):
                    text = msg + " " + "".join(rng.choices(LABELS, k=4))
                    more, nxt = disc.use(text, position)
                    if more.count("q") == 1:
                        msg, ink, end = text, more, nxt
                assert disc.use(ink, position, True) == (msg, end)
                s = Site("f1r", "f1r.1", 1, tuple(ink.split()))
                route = transitions(key, places, s)
                assert route == direct(disc, s)
                assert route[actions[position - 1]] == (end - 1 - key.gap) % 17
                series.append(route)
                position = (end - 1 - key.gap) % 17 + 1
            routes.append(tuple(series))
        conditions = tuple(pair_rules(routes))
        assert all(proof & c for c in conditions)
        assert solve(conditions)
        pinned = tuple(bit(i, q) for i, q in enumerate(actions))
        assert solve(pinned + conditions) == proof
        assert not solve(pinned + conditions + (bit(9, (actions[9] + 1) % 4),))
    print("Truth tables, ten planted commands, 1200 physical q passages and broken constraints verified.", flush=True)


def clauses_for(chains: list[Chain], paths: list[Route], only_qo: bool) -> tuple[int, dict[int, tuple[int, int]]]:
    constraints = {}
    pairs = 0
    shortest = {}
    for i, series in enumerate(paths):
        for j, (a, b) in enumerate(itertools.pairwise(series)):
            left, right = chains[i][j : j + 2]
            if only_qo and any(not part.words[0].startswith("qo") for part in (left, right)):
                continue
            pairs += 1
            c = combine([need(b) << (4 * p) for p in a if p >= 0])
            cost = len(left.words) + len(right.words), len("".join(left.words + right.words))
            if c not in shortest or cost < shortest[c]:
                constraints[c] = (i, j)
                shortest[c] = cost
    return pairs, constraints


def show_menu(menu: Menu) -> str:
    return " ".join(f"{q}={p+1}" for q, p in zip(SPECIAL, menu, strict=True) if p >= 0)


def explain(
    tag: dict, proof: tuple[int, ...], rules: dict, chains: list[Chain], paths: list[Route], disc: Gate
) -> Iterator[dict]:
    assert not brute(proof)
    for n, c in enumerate(proof, 1):
        i, j = rules[c]
        left, right = chains[i][j : j + 2]
        before, after = paths[i][j : j + 2]
        assert direct(disc, left) == before and direct(disc, right) == after
        assert c == combine([need(after) << (4 * p) for p in before if p >= 0])
        assert brute(tuple(z for z in proof if z != c))
        allowed = " ".join(v for v, p in zip(SPECIAL, after, strict=True) if p >= 0)
        yield dict(
            **tag,
            condition=n,
            line=left.locus,
            start=left.offset,
            first=" ".join(left.words),
            second=" ".join(right.words),
            at_next=show_menu(before),
            requires=allowed,
            clause=c,
        )


def run(folder: Path) -> None:
    base = mappings(ABC)
    check(base)
    book = consensus()
    connected = {(s["locus"], s["position"]) for g in capacity.runs(book) for s in g[1:]}
    all_keys = []
    proofs = []
    for panel in ("earlier", "full"):
        chains = groups(folder, panel, connected)
        print(panel, len(chains), Counter(map(len, chains)), flush=True)
        for key in roster(folder, panel):
            pos = tuple(map(int, base[key.row]))
            paths = [tuple(transitions(key, pos, r) for r in chain) for chain in chains]
            assert all(need(x) for path in paths for x in path)
            disc = card(base[key.row], key.home, key.after, key.gap, "q")
            for only_qo in (False, True):
                pairs, conditions = clauses_for(chains, paths, only_qo)
                core = compact(list(conditions))
                selected = solve(core)
                tag = {"panel": panel, "sample": "qo" if only_qo else "all", **key._asdict()}
                proof = () if selected else minimal(core)
                if selected:
                    assert all(v & selected for v in conditions)
                else:
                    proofs.extend(explain(tag, proof, conditions, chains, paths, disc))
                record = dict(
                    **tag,
                    pairs=pairs,
                    conditions=len(conditions),
                    kept=len(core),
                    conflict=len(proof),
                    possible=int(bool(selected)),
                    example=" ".join(SPECIAL[q] for q in labels(selected)) if selected else "",
                )
                all_keys.append(record)
                if key == FIRST:
                    print(record, flush=True)
        for test in ("all", "qo"):
            use = [r for r in all_keys if r["panel"] == panel and r["sample"] == test]
            print(panel, test, len(use), Counter(r["conflict"] for r in use), flush=True)
    write(folder / "gate_chain.tsv", all_keys)
    write(folder / "gate_proofs.tsv", proofs)


if __name__ == "__main__":
    run(output(__doc__))
