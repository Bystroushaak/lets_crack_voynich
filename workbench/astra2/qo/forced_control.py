"""Preserve qok opportunities in shuffles. Distinguish a local requirement from enrichment."""

import numpy as np
from common import write
from common import output
from forced_k import bare
from common import samples
from forced_k import network
from collections import defaultdict

RULES = ("all", "class", "degree", "equal", "blocks", "follow")


def key_sets(nodes, edges, rule):
    run = defaultdict(list)
    before = {j: i for i, j, t in edges}
    after = {i: j for i, j, t in edges}
    enabled = [bare(n.word[2:]) for n in nodes]
    for i, entry in enumerate(nodes):
        if not enabled[i] and rule != "all":
            continue
        if rule == "blocks":
            if i in before and enabled[before[i]]:
                continue
            group = [i]
            while group[-1] in after and enabled[after[group[-1]]]:
                group.append(after[group[-1]])
            run[entry.side, len(group)].append(group)
            continue
        extra = ()
        if rule == "degree":
            extra = (i in before, i in after)
        if rule == "equal" and any(
            n is not None and nodes[n].word == entry.word for n in (before.get(i), after.get(i))
        ):
            continue
        if rule == "follow":
            extra = (int(enabled[after[i]]) if i in after else -1,)
        run[entry.side, *extra].append([i])
    return [np.array(x) for x in run.values() if len(x) > 1]


def draw_sets(nodes, edges, rule, rng, times):
    words = {w: k for k, w in enumerate(sorted({x.word for x in nodes}))}
    ids = np.array([words[x.word] for x in nodes])
    basic = np.array([bare(w[2:]) for w in words])
    prev, nxt = (np.array(t) for t in list(zip(*edges))[:2])
    matrix = np.tile(ids, (times + 1, 1))
    records = key_sets(nodes, edges, rule)
    for group in records:
        # Draw one permutation per row, retaining any multiword block.
        count = len(group)
        order = rng.random((times, count)).argsort(axis=1)
        matrix[1:, group.flatten()] = ids[group[order].reshape(times, -1)]
    close = ids[prev] == ids[nxt]
    if rule == "equal":
        # Rejection sampling by side. The original copies at equal edges stay fixed.
        which = defaultdict(list)
        for j, i in enumerate(prev):
            which[nodes[i].side].append(j)
        for group in records:
            loc = which[nodes[group[0, 0]].side]
            if not loc:
                continue
            check = np.arange(1, times + 1)
            for _ in range(1000):
                p = matrix[check]
                different = ((p[:, prev[loc]] == p[:, nxt[loc]]) != close[loc]).any(axis=1)
                check = check[different]
                if not len(check):
                    break
                order = rng.random((len(check), len(group))).argsort(axis=1)
                matrix[np.ix_(check, group[:, 0])] = ids[group[:, 0]][order]
            assert not len(check)
        assert np.all((matrix[:, prev] == matrix[:, nxt]) == close)
    a = matrix[:, prev]
    b = matrix[:, nxt]
    valid = basic[a]
    neighbor = basic[b]
    if rule != "all":
        assert np.all(valid == valid[0]) and np.all(neighbor == neighbor[0])
    for j in range(times + 1):
        yes = valid[j] & neighbor[j]
        no = valid[j] & ~neighbor[j]
        labels = np.zeros(len(words), dtype=bool)
        labels[a[j, yes]] = True
        extra = no & labels[a[j]]
        yield {
            "rule": rule,
            "draw": j,
            "seed_seed": int(yes.sum()),
            "seed_other": int(no.sum()),
            "equals": int((a[j] == b[j]).sum()),
            "extra": int(extra.sum()),
            "kedy": int((extra & (b[j] == words["qokedy"])).sum()),
        }


def run(directory):
    book = next(b for n, b in samples() if n == "agreement")
    nodes, edges = network(book, True, True)
    assert all(not t for i, j, t in edges)
    for i, j, _ in edges:
        assert nodes[i].side == nodes[j].side and i + 1 == j
    rng = np.random.default_rng(81507)
    table = []
    results = []
    for rule in RULES:
        values = list(draw_sets(nodes, edges, rule, rng, 999))
        assert values[0]["extra"] == 12 and values[0]["kedy"] == 2
        table.extend(values)
        for metric in ("seed_seed", "seed_other", "equals", "extra", "kedy"):
            obs = values[0][metric]
            raw = [v[metric] for v in values[1:]]
            summary = {
                "rule": rule,
                "metric": metric,
                "observed": obs,
                "median": float(np.median(raw)),
                "mean": round(float(np.mean(raw)), 2),
                "low": min(raw),
                "high": max(raw),
                "le": sum(x <= obs for x in raw),
                "ge": sum(x >= obs for x in raw),
            }
            results.append(summary)
            if metric == "extra":
                print(summary, flush=True)
                if rule == "follow":
                    assert min(raw) == max(raw)
    write(directory / "forced_k_conditional.tsv", table)
    write(directory / "forced_k_comparison.tsv", results)


if __name__ == "__main__":
    run(output(__doc__))
