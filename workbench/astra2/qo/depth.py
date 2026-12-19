"""Check the shortest usable suffixes and the finer segmentation outside qo."""

from menus import UNIT
from menus import finer
from common import write
from common import output
from common import samples
from common import capacity
from cut_schedule import cost
from cut_schedule import solve
from menus import observations
from collections import Counter
from cut_schedule import replay
from cut_schedule import demands
from collections import defaultdict


def controls(book, name):
    runs = capacity.runs(book)
    choices = defaultdict(Counter)
    for group in runs:
        letters = (c for t in group for c in UNIT.findall(t["word"]))
        s = tuple(finer(letters, "strokes"))
        for i in range(2, len(s)):
            choices[s[i - 2 : i]][s[i]] += 1

    for key, counts in sorted(choices.items()):
        if counts.total() >= 2000:
            yield {
                "sample": name,
                "pair": " ".join(key),
                "n": counts.total(),
                "width": len(counts),
                "alphabet": " ".join(sorted(counts)),
            }


def lookback(events, reserve):
    groups = demands(events, reserve)
    free = solve(events, groups, reserve, -1)
    if free is None:
        return
    goal = cost(events, free)
    upper = max(len(ev.tail) for ev in events if ev.follows)

    for k in range(6, upper + 1):
        chosen = solve(events, groups, reserve, k)
        if chosen is None:
            yield {"depth": k, "min_short": "-", "unrestricted": goal}
            continue
        assert replay(events, chosen, reserve, k) is not None
        value = cost(events, chosen)
        yield {"depth": k, "min_short": value, "unrestricted": goal}
        assert value >= goal
        if value == goal:
            break


def run(directory):
    widths, details = [], []
    for name, book in samples():
        widths.extend(controls(book, name))
        events = list(observations(book))
        for reserve in (False, True):
            for row in lookback(events, reserve):
                details.append(dict(sample=name, always_q=int(reserve), **row))
    write(directory / "context.tsv", widths)
    write(directory / "depth.tsv", details)


if __name__ == "__main__":
    run(output(__doc__))
