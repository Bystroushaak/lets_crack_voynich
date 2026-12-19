"""How the 17-choice constraint changes if the first input writes a longer prefix."""

from common import UNIT
from common import write
from common import output
from common import samples
from common import capacity
from collections import Counter
from selectors_test import sites
from dataclasses import dataclass
from collections import defaultdict

PIECES = {
    "qo": (),
    "qo_k": (("k",),),
    "qo_k_t": (("k",), ("t",)),
    "qo_k_ar": (("k", "ar"), ("k",)),
}


def finer(text, variant):
    for c in text:
        if c.startswith("a") and len(c) > 1 and variant != "unit":
            yield "a"
            if variant == "split_a":
                yield c[1:]
                continue
            yield from c[1:]
            continue

        if variant in ("strokes", "split_ai") and set(c) == {"i"}:
            yield from c
            continue

        if variant == "strokes" and c in ("ckh", "cth", "cph", "cfh"):
            yield from c
            continue
        yield c


def categorize(rows, policy, variant):
    groups = defaultdict(list)
    for row in rows:
        take = next((p for p in PIECES[policy] if row[: len(p)] == p), ())
        rest = tuple(finer(row[len(take) :], variant))
        assert "".join(take + rest) == "".join(row)
        groups["qo" + "".join(take)].append(rest)
    return groups


def capacity_record(rows):
    initial = Counter(r[0] for r in rows if r)
    labeled = [tuple((c, c) for c in r) for r in rows]
    exact, counts = capacity.fit(labeled, cap=17, n=1)
    return {
        "sites": len(rows),
        "nonempty": initial.total(),
        "first": len(initial),
        "starts": exact,
        "missed": len(rows) - counts[1],
    }


@dataclass(frozen=True)
class Event:
    reference: str
    tail: tuple
    allowed: bool
    visible: bool
    follows: bool

    def body(self, take_o):
        assert not take_o or self.allowed
        return self.tail[int(take_o) :]

    def options(self):
        return (0, 1) if self.allowed else (0,)


def observations(book):
    for group in capacity.runs(book):
        text = [(c, t["position"], j + 1) for t in group for j, c in enumerate(UNIT.findall(t["word"]))]
        starts = [i for i, (c, _, _) in enumerate(text) if c == "q"]
        for i, j in zip(starts, starts[1:] + [len(text)]):
            _, slot, unit = text[i]
            reference = f"{group[0]['locus']}.{slot}/{unit}"
            tail = tuple(t[0] for t in text[i + 1 : j])
            visible = tail[:1] == ("o",)
            follows = j < len(text)
            allowed = visible or (not tail and not follows)
            if not follows:
                while tail and tail[-1] == "e":
                    tail = tail[:-1]

            yield Event(reference, tail, allowed, visible, follows)


def check_overlap(book, labels):
    by_loc = {r[1]: r[3] for r in labels}
    for event in observations(book):
        if not event.visible or (len(event.tail) == 1 and not event.follows):
            continue
        row = by_loc.pop(event.reference)
        wanted = event.body(True)
        if event.follows:
            assert row[len(wanted)] in ("q", "qo")
            row = row[: len(wanted)]
        assert row == wanted
    assert not by_loc


def run(directory):
    data = []
    raw = []
    for sample, book in samples():
        labels = list(sites(book))
        check_overlap(book, labels)
        words = [r[3] for r in labels]
        if sample == "agreement":
            assert len(words) == 4220 and capacity_record(words)["missed"] == 32

        for variant in ("unit", "split_a", "split_ai", "strokes"):
            for policy in PIECES:
                groups = categorize(words, policy, variant)
                all_rows = [r for suffixes in groups.values() for r in suffixes]
                assert len(all_rows) == len(words)
                base = {"sample": sample, "unit": variant, "policy": policy}
                for mark, suffixes in groups.items():
                    data.append(dict(**base, mark=mark, **capacity_record(suffixes)))
                    if sample == "agreement" and variant == "unit" and policy == "qo_k_t":
                        counts = Counter(r[0] for r in suffixes if r)
                        raw.extend({"mark": mark, "first": c, "count": n} for c, n in counts.most_common())

                data.append(dict(**base, mark="shared", **capacity_record(all_rows)))

    write(directory / "menus.tsv", data)
    write(directory / "first.tsv", raw)


if __name__ == "__main__":
    run(output(__doc__))
