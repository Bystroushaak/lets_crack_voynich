"""Can a single reset at q give two starts after visible qo by sometimes writing o separately?"""

import warnings
import numpy as np
from menus import Event
from common import write
from common import output
from common import samples
from itertools import product
from menus import observations
from scipy.optimize import milp
from scipy.optimize import Bounds
from scipy.sparse import coo_array
from collections import defaultdict
from scipy.optimize import LinearConstraint

WHOLE = -1


class Linear:
    def __init__(self, events):
        self.upper = [int(e.allowed) for e in events]
        self.objective = [-int(e.visible) for e in events]
        self.entries = []
        self.maxima = []

    def extra(self):
        self.upper.append(1)
        self.objective.append(0)
        return len(self.upper) - 1

    def add(self, coeffs, rhs):
        self.entries.extend((len(self.maxima), k, v) for k, v in coeffs)
        self.maxima.append(rhs)

    def equivalent(self, left, right, condition=None):
        for m in (-1, 1):
            terms = [(left, m), (right, -m)]
            bound = 0
            if condition:
                i, value = condition
                terms.append((i, 1 if value else -1))
                bound = value
            self.add(terms, bound)

    def optimize(self):
        if not self.entries:
            return self.upper
        i, j, value = zip(*self.entries)
        a = coo_array((value, (i, j)), shape=(len(self.maxima), len(self.upper))).tocsc()
        with warnings.catch_warnings():
            warnings.filterwarnings("ignore", message="Unrecognized options detected.*threads")
            fit = milp(
                self.objective,
                bounds=Bounds(0, self.upper),
                integrality=1,
                constraints=LinearConstraint(a, -np.inf, self.maxima),
                options={"threads": 1, "time_limit": 45, "mip_rel_gap": 0},
            )
        if fit.status == 2:
            return None
        if not fit.success:
            raise RuntimeError(fit.message)
        vector = np.rint(fit.x).astype(int)
        assert np.all(a @ vector <= self.maxima)
        assert abs(fit.fun - fit.mip_dual_bound) < 1e-5
        return vector.tolist()


def governing(body, memory):
    return body if memory == WHOLE else body[-memory:]


def demands(events, reserved):
    choices = defaultdict(lambda: defaultdict(list))
    for i, event in enumerate(events):
        for cut in event.options():
            b = event.body(cut)
            chain = b + (("q",) if event.follows and not reserved else ())
            for j, unit in enumerate(chain):
                choices[chain[:j]][unit].append((i, cut))
    return choices


def solve(events, groups, reserved, memory, capacity=17):
    model = Linear(events)
    slots = capacity - int(reserved)
    for children in groups.values():
        if len(children) <= slots:
            continue
        variables = []
        for uses in children.values():
            y = model.extra()
            variables.append((y, 1))
            for i, cut in uses:
                model.add([(i, 1 if cut else -1), (y, -1)], 0 if cut else -1)
        model.add(variables, slots)

    if memory:
        by_key = defaultdict(list)
        for i, event in enumerate(events):
            if not event.follows:
                continue
            keys = [governing(event.body(cut), memory) for cut in event.options()]
            if len(set(keys)) == 1:
                by_key[keys[0]].append((i + 1, None))
                continue

            for value, key in enumerate(keys):
                by_key[key].append((i + 1, (i, value)))

        for sites in by_key.values():
            if len(sites) < 2:
                continue
            y = model.extra()
            for j, cond in sites:
                model.equivalent(j, y, cond)

    result = model.optimize()
    if result is None:
        return None
    return result[: len(events)]


def replay(events, cuts, reserved, memory, capacity=17):
    branches = defaultdict(set)
    turns = {}
    for i, (ev, x) in enumerate(zip(events, cuts)):
        if x not in ev.options():
            return None
        b = ev.body(x)
        for j, c in enumerate(b):
            branches[b[:j]].add(c)
        if not ev.follows:
            continue
        if not reserved:
            branches[b].add("q")
        if memory:
            key = governing(b, memory)
            if turns.setdefault(key, cuts[i + 1]) != cuts[i + 1]:
                return None

    if any(len(v) + int(reserved) > capacity for v in branches.values()):
        return None
    return branches, turns


def cost(events, cuts):
    return sum(int(ev.visible and not cut) for ev, cut in zip(events, cuts))


def checks():
    rng = np.random.default_rng(5353)
    for case in range(52):
        n = 5 + case % 4
        events = []
        for i in range(n):
            word = (("o",) if rng.random() < 0.8 else ()) + tuple(rng.choice(list("abcd"), rng.integers(1, 4)))
            present = word[0] == "o"
            events.append(Event(str(i), word, present, present, i != n - 1))
        cap = 2 + case % 3
        reserved = case % 2 == 0
        memory = [0, 1, 2, WHOLE][case // 2 % 4]
        assigned = solve(events, demands(events, reserved), reserved, memory, cap)
        best = min(
            (
                cost(events, x)
                for x in product(*(ev.options() for ev in events))
                if replay(events, x, reserved, memory, cap) is not None
            ),
            default=None,
        )
        assert (cost(events, assigned) if assigned is not None else None) == best

    # The plant forces two short cuts when R has only two ordinary slots.
    events = [
        Event(str(i), tuple(w), w.startswith("o"), w.startswith("o"), i < 2) for i, w in enumerate(("a", "ob", "oc"))
    ]
    test = solve(events, demands(events, True), True, WHOLE, 3)
    assert test == [0, 0, 0]
    print("52 exhaustive schedules checked", flush=True)


def run(directory):
    checks()
    scores, examples = [], []
    for sample, book in samples():
        events = list(observations(book))
        for reserved in (False, True):
            groups = demands(events, reserved)
            print(
                sample,
                "reserved",
                reserved,
                "active prefixes",
                [(k, len(v)) for k, v in groups.items() if len(v) > 17 - int(reserved)],
                flush=True,
            )
            for memory in (0, 1, 2, 3, 4, 5, WHOLE):
                cuts = solve(events, groups, reserved, memory)
                row = {
                    "sample": sample,
                    "always_q": int(reserved),
                    "memory": memory,
                    "total": len(events),
                    "visible": sum(e.visible for e in events),
                    "forced": sum(not e.allowed for e in events),
                    "feasible": int(cuts is not None),
                    "min_short": "-",
                    "root": "-",
                    "after_o": "-",
                    "both": "-",
                    "decisions": "-",
                }
                if cuts is not None:
                    proof = replay(events, cuts, reserved, memory)
                    assert proof is not None
                    branches, turns = proof
                    a, b = branches[()], branches["o",]
                    row.update(
                        min_short=cost(events, cuts), root=len(a), after_o=len(b), both=len(a & b), decisions=len(turns)
                    )
                    if memory == WHOLE:
                        for i, (ev, x) in enumerate(zip(events, cuts)):
                            examples.append(
                                {
                                    "sample": sample,
                                    "always_q": int(reserved),
                                    "reference": ev.reference,
                                    "cut": "qo" if x else "q",
                                    "visible": int(ev.visible),
                                    "body": " ".join(ev.body(x)),
                                    "next_cut": ("-" if not ev.follows else ("qo" if cuts[i + 1] else "q")),
                                }
                            )
                scores.append(row)
                print(sample, reserved, memory, row["min_short"], flush=True)
    write(directory / "schedule.tsv", scores)
    write(directory / "schedules.tsv", examples)


if __name__ == "__main__":
    run(output(__doc__))
