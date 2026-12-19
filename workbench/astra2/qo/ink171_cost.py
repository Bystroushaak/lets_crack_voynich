"""How many ordinary exceptions move the short q away from the second 171?"""

import io
from ink171 import CUTS
from ink171 import FIVE
from ink171 import cuts
from ink171 import keep
from common import write
from ink171 import TESTS
from common import output
from ink171 import accept
from audit78 import replay
from audit_card import row
from ink171 import address
from audit_card import Card
from audit_card import HOME
from audit_card import head
from third_cut import trace
from audit_card import fixed
from third_cut import verify
from audit78 import positives
from audit_card import circle
from audit_card import optimum
from audit_card import options
from audit_card import priority
from audit_card import validate
from third_cut import Extension
from contextlib import redirect_stdout


def choices(start, mark, pinned):
    s = row(start)
    for i in range(1, 18):
        if priority(start, i):
            continue
        for v in options(s, i):
            if v[2] != mark or v != pinned.get((s, i), v):
                continue
            if any(k == s and j != i and head(u[2]) == mark for (k, j), u in pinned.items()):
                continue
            t = v[1] if v[0] == 1 else circle(start + v[1] - HOME)
            yield (s, i), v, t


def best(main, pinned):
    with redirect_stdout(io.StringIO()):
        default, correction = optimum(pinned)
    return Extension(Card(main.key, default, correction), CUTS)


def examine(main, ref):
    # qok as a whole ends at 53. ch there is used in the five-word witness.
    # q o k ch cannot work as that k necessarily includes e in the f78r trace.
    # If qo k ch e y can lead to qek, then okchey qokchey is impossible.
    assert main.decode(53, "ch") == ("s", 24)
    assert main.decode(53, "o") == ("i", 64)
    assert main.inverse[64, "k"] == ("s", "ke", 18)
    locked = fixed([m for m in ref if m["after"] != 53], main.key)
    assert locked[2, 11] == (3, 45, "ch") and locked[2, 17] == (3, 17, "o")
    assert locked[10, 7] == (3, 7, "y")
    for cell, v, s in choices(24, "e", locked):
        e = {**locked, cell: v}
        for use_end, target in (("any", None), ("old", {46, 63})):
            if target:
                paths = [(k, w, j) for k, w, j in choices(s, "y", e) if j in target]
            else:
                paths = [(None, None, None)]
            for k, w, j in paths:
                pins = {**e, k: w} if k else e
                reg = best(main, pins)
                verify(reg, ref)
                assert keep(reg, ref)
                hit = reg.decode(53, "chey")
                if j is not None:
                    assert hit and hit[1] == j and cuts(main)[address(j)] == 1
                addr = address(hit[1]) if hit else 0
                offset = {addr: 1} if addr and cuts(main)[addr] != 1 else {}
                trial = Extension(reg, CUTS, offset)
                assert keep(trial, ref)
                verify(trial, ref)
                res = {name: len(accept(trial, text)) for name, _, _, text in TESTS}
                yield dict(
                    e_cell=cell,
                    e_contact=v,
                    outer=s,
                    y_end=use_end,
                    y_cell=k or "",
                    y_contact=w or "",
                    edits=len(reg.edits),
                    after=hit[1] if hit else "",
                    q_address=addr or "",
                    added_q=len(offset),
                    **res,
                ), trial


def run(directory):
    main = Extension(Card.load(directory), CUTS)
    record = positives(directory)[1]
    moves = list(replay(record))
    ref = moves + list(trace(main, 14, FIVE))
    found = list(examine(main, ref))
    data = [r for r, _ in found]
    write(directory / "ink171_cost.tsv", data)
    for r in data:
        print(r, flush=True)
    shortest = min(r["edits"] for r in data)
    assert shortest == len(main.edits) == 30
    assert {r["q_address"] for r in data if r["edits"] == shortest} == {31}
    for mode in ("any", "old"):
        n, reg = min(
            (
                (r["edits"], card)
                for r, card in found
                if r["y_end"] == mode and r["q_address"] != 31 and r["short"] and r["prev"]
            ),
            key=lambda x: x[0],
        )
        print("extra", mode, n - shortest, flush=True)
        validate(reg, record, moves)
        write(directory / f"ink171_{mode}_card.tsv", reg.entries())
        write(directory / f"ink171_{mode}_path.tsv", trace(reg, 12, TESTS[0][-1]))
        assert len(list(reg.expand())) == 1156


if __name__ == "__main__":
    run(output(__doc__))
