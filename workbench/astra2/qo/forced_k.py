"""What the repeated qokchdy on f80v forces at the next k of f78r.15."""

import numpy as np
from fork import cut
from fork import bare
from common import folio
from common import write
from common import output
from fork import conflict
from fork import cut_pair
from common import samples
from audit_card import Card
from common import capacity
from itertools import product
from collections import Counter
from dataclasses import dataclass
from collections import defaultdict

W = "qokchdy"
ANCHOR = "qokedy"
FIRST = W + " " + W
SECOND = W + " " + ANCHOR
LOCATIONS = (("f78r", 15, 2, SECOND), ("f80v", 8, 6, FIRST), ("f50r", 5, 3, FIRST))
FOCUS = "f78r.15.3"


def direct(directory):
    for reading in ("zl", "it", "remotefox"):
        for page, n, i, text in LOCATIONS:
            w = folio(page, reading)[f"{page}.{n}"][i - 1 : i + 1]
            assert " ".join(x.written for x in w) == text
            assert not any(x.uncertain for x in w) and w[1].before == " "
    card = Card.load(directory)
    table = []
    for text in (W, FIRST, SECOND):
        for s in range(1, 69):
            result = card.decode(s, text.replace(" ", ""))
            if result:
                assert card.encode(s, result[0]) == (text.replace(" ", ""), result[1])
            table.append(
                {"words": text, "start": s, "read": result[0] if result else "", "end": result[1] if result else 0}
            )
    assert {v["end"] for v in table if v["words"] == W and v["end"]} == {63}
    assert [sum(bool(v["end"]) for v in table if v["words"] == t) for t in (W, FIRST, SECOND)] == [64, 0, 64]
    write(directory / "forced_k_card.tsv", table)


def enumeration():
    for maximum, after in product((2, 3), ("common", "by_cut", "unshared")):
        n = survived = 0
        passage = ""
        for first, second in product(cut_pair(FIRST, maximum), cut_pair(SECOND, maximum)):
            if conflict((first, second), False, after):
                continue
            n += 1
            if "ke" in second or "ked" in second:
                survived += 1
                if not passage:
                    passage = " ".join(("/".join(first), "/".join(second)))
        assert n and (survived > 0) == (maximum == 3 or after == "unshared")
        yield {"maximum": maximum, "after_q": after, "total": n, "expanded": survived, "example": passage}


@dataclass(frozen=True)
class Node:
    id: str
    side: str
    word: str


def network(book, literal, adjacent):
    nodes = []
    edges = []
    for group in capacity.runs(book):
        last = None
        through = []
        for t in group:
            w = t["word"]
            if "q" not in w:
                through.append(w)
                continue
            legal = w.startswith("qok") and w.count("q") == 1 and len(w) > 3
            if legal and (not literal or cut(w, 2)):
                pos = len(nodes)
                uid = t["locus"] + "." + str(t["position"])
                nodes.append(Node(uid, t["page"], w))
                if last is not None and (not adjacent or not through):
                    edges.append((last, pos, tuple(through)))
                last = pos
            else:
                last = None
            through = []
    return nodes, edges


def propagate(seeds, edges):
    """If there is any expansion, every bare k inside qok uses the identical route."""
    forced = {i: (0, -1, -1, -1) for i in seeds}
    step = 0
    while True:
        example = {}
        for i, j, cue in edges:
            if i in forced and j in forced:
                example.setdefault(cue, (i, j))
        added = {
            j: (step + 1, i, *example[cue]) for i, j, cue in edges if cue in example and i in forced and j not in forced
        }
        if not added:
            return forced
        forced.update(added)
        step += 1


def planted():
    rng = np.random.default_rng(81507)
    runs = 0
    for _ in range(185):
        n = int(rng.integers(3, 9))
        seeds = {i for i in range(n) if rng.random() < 0.45}
        edges = [(i, i + 1, int(rng.integers(3))) for i in range(n - 1) if rng.random() < 0.9]
        forced = set(propagate(seeds, edges))
        keep = set(range(n))
        for mode in product(range(2), repeat=n):
            if any(mode[i] for i in seeds):
                continue
            table = {}
            if all(table.setdefault((key, mode[i]), mode[j]) == mode[j] for i, j, key in edges):
                keep -= {i for i, m in enumerate(mode) if m}
        assert forced <= keep
        runs += 1
    edges = [(0, 1, "u"), (1, 2, "w"), (3, 4, "u"), (4, 5, "w")]
    assert propagate({0, 1, 2, 3}, edges)[5][0] == 2
    assert 5 not in propagate({0, 1, 3}, edges)
    print("checked", runs, "small automata by enumeration, plus a two-link plant and ablation", flush=True)


def evaluate(nodes, edges, isolate):
    seeds = [i for i, x in enumerate(nodes) if bare(x.word[2:])]
    labelled = [(i, j, (nodes[i].side if isolate else "", nodes[i].word, body)) for i, j, body in edges]
    forced = propagate(seeds, labelled)
    words = Counter(v.word for v in nodes)
    gained = Counter(nodes[i].word for i, r in forced.items() if r[0])
    info = {
        "sites": len(nodes),
        "seeds": len(seeds),
        "links": len(edges),
        "extra": gained.total(),
        "total": len(forced),
        "depth": max(v[0] for v in forced.values()),
        "qokedy": words["qokedy"],
        "bare_qokedy": gained["qokedy"],
        "qokeedy": words["qokeedy"],
        "bare_qokeedy": gained["qokeedy"],
        "at_f78": int(any(nodes[i].id == FOCUS for i in forced)),
    }
    return info, forced


def deals(nodes, edges, n=199):
    rng = np.random.default_rng(780807)
    groups = defaultdict(list)
    for i, x in enumerate(nodes):
        groups[x.side].append(i)
    for attempt in range(n + 1):
        fresh = list(nodes)
        if attempt:
            for ids in groups.values():
                for j, k in zip(ids, rng.permutation(ids)):
                    fresh[j] = Node(nodes[j].id, nodes[j].side, nodes[k].word)
        for isolate in (False, True):
            info, _ = evaluate(fresh, edges, isolate)
            del info["at_f78"]
            yield dict(draw=attempt, by_side=int(isolate), **info)


def run(directory):
    planted()
    direct(directory)
    write(directory / "forced_k_fork.tsv", enumeration())
    all_rows = []
    cases = []
    for name, book in samples():
        for literal, adjacent in ((True, True), (False, True), (False, False)):
            nodes, edges = network(book, literal, adjacent)
            if literal and name == "agreement":
                write(directory / "forced_k_deals.tsv", deals(nodes, edges))
            for isolate in (False, True):
                core = {"sample": name, "literal": int(literal), "adjacent": int(adjacent), "by_side": int(isolate)}
                info, forced = evaluate(nodes, edges, isolate)
                all_rows.append(dict(**core, **info))
                if name != "agreement":
                    continue
                print(core, info, flush=True)
                for j, (d, i, a, b) in forced.items():
                    if not d:
                        continue
                    assert nodes[i].word == nodes[a].word
                    assert all(forced[k][0] < d for k in (i, a, b))
                    cases.append(
                        dict(
                            **core,
                            id=nodes[j].id,
                            word=nodes[j].word,
                            depth=d,
                            after=nodes[i].id,
                            prior=nodes[i].word,
                            repeat=nodes[a].id,
                            forces=nodes[b].id,
                            next_word=nodes[b].word,
                        )
                    )
    write(directory / "forced_k_counts.tsv", all_rows)
    write(directory / "forced_k_evidence.tsv", cases)


if __name__ == "__main__":
    run(output(__doc__))
