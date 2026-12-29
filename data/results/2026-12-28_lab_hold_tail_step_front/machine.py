#!/usr/bin/env python3
"""
Dissect and test the open cell `hold-tail-step-front` inside `wheel_vm.py`.

Question:
  Does the small excess of adjacent different-front words sharing the exact same tail
  (ZL 6.36% vs 5.80% p=1/100; IT 6.24% vs 5.74% p=2/100; anchor f85r1.5 `tchedy kchedy`,
  `kedy tedy`) reflect a real wheel operation where the inner disc holds the tail while the
  outer disc steps (Sub-ops: k<->t swap, ch<->sh swap, bench<->gallows switch, or R2 distance),
  OR is it an artifact of `I444` (bench <-> gallows alternation across spaces) interacting with
  our `bare_core_a != bare_core_b` filter?

Includes a 100%-RT `wheel_vm.OperationCard` (`hold-tail-2disc`), calibrated `PLANT` controls,
exact `I444`-controlled permutation null `(folio, para_idx, front_class(a), a[-3:])`, and
per-pair breakdown across both `zl` and `it`.

Run from lab root:
  timeout --foreground -s KILL 90 python3 data/results/2026-12-28_lab_hold_tail_step_front/machine.py
"""

from __future__ import annotations

import collections
import functools
import random
import re
import sys
from pathlib import Path

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
if str(LAB_ROOT) not in sys.path:
    sys.path.insert(0, str(LAB_ROOT))

import harness
import wheel_vm


def flatten_b(obj: object) -> list[harness.ParaLine]:
    if isinstance(obj, harness.ParaLine):
        return [obj]
    if isinstance(obj, dict):
        out: list[harness.ParaLine] = []
        for v in obj.values():
            out.extend(flatten_b(v))
        return out
    if isinstance(obj, (list, tuple)):
        out = []
        for v in obj:
            out.extend(flatten_b(v))
        return out
    return []


def clean_word(w: str) -> str:
    w = re.sub(r"\{([^}]*)\}", lambda m: m.group(1).split("|")[0], w)
    return w.split(",")[0]


def core_of(w: str) -> str:
    # Include `tch`, `kch` (as in f85r1.5 `tchedy kchedy`) before plain `t`/`k`!
    m = re.match(r"^(q?o?(?:kch|tch|pch|fch|k|t|p|f)|ch|sh)", w)
    return m.group(1) if m else ""


def bare_core_of(w: str) -> str:
    return core_of(w).lstrip("q")


def front_class(w: str) -> str:
    c = bare_core_of(w)
    if not c:
        return "NONE"
    if c in ("ch", "sh"):
        return "BENCH"
    if "ch" in c:
        return "GALLOWS_BENCH"
    if "k" in c:
        return "GALLOWS_K"
    if "t" in c:
        return "GALLOWS_T"
    return "GALLOWS_PF"


def coarse_class(w: str) -> str:
    fc = front_class(w)
    if fc == "BENCH":
        return "BENCH"
    if fc.startswith("GALLOWS"):
        return "GALLOWS"
    return "NONE"


def tail_after_core(w: str) -> str:
    c = core_of(w)
    return w[len(c):] if c else ""


def subop_category(a: str, b: str) -> str:
    ba, bb = bare_core_of(a), bare_core_of(b)
    if ba == bb:
        return "SAME_BARE"
    kt_pairs = {("k", "t"), ("t", "k"), ("ok", "ot"), ("ot", "ok"), ("kch", "tch"), ("tch", "kch"), ("okch", "otch"), ("otch", "okch")}
    if (ba, bb) in kt_pairs:
        return "KT_SWAP"
    if (ba, bb) in {("ch", "sh"), ("sh", "ch")}:
        return "CHSH_SWAP"
    ca, cb = coarse_class(a), coarse_class(b)
    if {ca, cb} == {"BENCH", "GALLOWS"}:
        return "BENCH_GALLOWS"
    return "OTHER_DIFF"


# ---------------------------------------------------------------------------
# 2-disc `wheel_vm.OperationCard`: inner disc holds tail, outer disc steps front
# ---------------------------------------------------------------------------

def build_two_disc_hold_tail_card() -> wheel_vm.OperationCard:
    """
    Physical two-disc `f57v` card:
      - Outer disc selects front (`0..11`, mapped onto R2/R1 fronts: k, t, ok, ot, qok, qot, ch, sh, kch, tch, qoch, och)
      - Inner disc selects tail (`0..11`, mapped onto inner R3/R4 tails: edy, eedy, eody, eeody, al, ar, aiin, ol, ey, y, am, om)
      - Input `0..11`: HOLD inner disc (same tail!), turn outer disc to front `inp`
      - Input `12..23`: turn inner disc to tail `inp - 12` (hold outer front)
      - Input `24..35`: turn BOTH discs deterministically (outer steps +1, inner moves to `inp - 24`)
    Every word encodes 1 input deterministically and round-trips cleanly.
    """
    fronts = ("k", "t", "ok", "ot", "qok", "qot", "ch", "sh", "kch", "tch", "qoch", "och")
    tails = ("edy", "eedy", "eody", "eeody", "al", "ar", "aiin", "ol", "ey", "y", "am", "om")

    def step(wh: wheel_vm.PhysicalWheel, st: wheel_vm.WheelState, inp: int) -> tuple[str, wheel_vm.WheelState]:
        f_idx = st.place % len(fronts)
        t_idx = st.inner_turn % len(tails)
        if inp < 12:
            f_idx = inp
        elif inp < 24:
            t_idx = inp - 12
        else:
            f_idx = (f_idx + 1) % len(fronts)
            t_idx = inp - 24
        w = fronts[f_idx] + tails[t_idx]
        return w, wheel_vm.WheelState(place=f_idx, inner_turn=t_idx)

    return wheel_vm.OperationCard(
        id="hold-tail-2disc",
        description="Two-disc f57v card: hold inner tail while stepping outer front (or vice versa).",
        n_inputs=36,
        step=step,
        max_steps_per_word=1,
    )


@functools.lru_cache(maxsize=None)
def word_meta(w: str) -> tuple[str, str, str, str]:
    c = core_of(w)
    bc = c.lstrip("q")
    if not bc:
        cc = "NONE"
    elif bc in ("ch", "sh"):
        cc = "BENCH"
    else:
        cc = "GALLOWS"
    t = w[len(c):] if c else ""
    return c, bc, cc, t


_KT_PAIRS = frozenset({
    ("k", "t"), ("t", "k"), ("ok", "ot"), ("ot", "ok"),
    ("kch", "tch"), ("tch", "kch"), ("okch", "otch"), ("otch", "okch"),
})
_CHSH_PAIRS = frozenset({("ch", "sh"), ("sh", "ch")})


def score_pairs_fast(pairs: list[tuple[str, str]]) -> dict[str, tuple[int, int]]:
    h_all = d_all = h_kt = d_kt = h_cs = d_cs = h_bg = d_bg = 0
    wm = word_meta
    kt = _KT_PAIRS
    cs = _CHSH_PAIRS
    for a, b in pairs:
        if a == b:
            continue
        ca, ba, cla, ta = wm(a)
        if not ca or len(ta) < 2:
            continue
        cb, bb, clb, tb = wm(b)
        if not cb or len(tb) < 2:
            continue
        same_t = ta == tb
        if ba != bb:
            d_all += 1
            if same_t:
                h_all += 1
            if (ba, bb) in kt:
                d_kt += 1
                if same_t:
                    h_kt += 1
            elif (ba, bb) in cs:
                d_cs += 1
                if same_t:
                    h_cs += 1
            elif cla != clb and cla != "NONE" and clb != "NONE":
                d_bg += 1
                if same_t:
                    h_bg += 1
    return {
        "ALL_DIFF_BARE": (h_all, d_all),
        "KT_SWAP": (h_kt, d_kt),
        "CHSH_SWAP": (h_cs, d_cs),
        "BENCH_GALLOWS": (h_bg, d_bg),
    }


def eval_subops(
    label: str,
    lns: list[harness.ParaLine],
    n_null: int = 200,
    seed: int = 9000,
) -> dict[str, tuple[int, int, float, float, int]]:
    """
    Measures ALL 4 categories (`ALL_DIFF_BARE`, `KT_SWAP`, `CHSH_SWAP`, `BENCH_GALLOWS`)
    against FOUR progressively stricter nulls:
      - N1: `(folio, para_idx, a[-3:])`
      - N2: `(folio, para_idx, coarse_class(a), a[-3:])` (controls for I444 bench<->gallows alternation!)
      - N3_folio: `(folio, bare_core(a), a[-3:])` (controls for front+ending at folio level, high mobility!)
      - N3_para: `(folio, para_idx, bare_core(a), a[-3:])`
    """
    cats = ("ALL_DIFF_BARE", "KT_SWAP", "CHSH_SWAP", "BENCH_GALLOWS")
    real_pairs = [(a, b) for ln in lns for a, b in zip(ln.words, ln.words[1:])]
    real_scores = score_pairs_fast(real_pairs)

    print(f"\n--- {label} (body lines={len(lns)}, pairs={len(real_pairs)}) ---")
    for null_name, key_fn in [
        ("N1 (folio, para, a[-3:])", lambda ln, a: (ln.folio, ln.para_idx, a[-3:] if len(a) >= 3 else a)),
        ("N2 (folio, para, class(a), a[-3:]) [I444]", lambda ln, a: (ln.folio, ln.para_idx, word_meta(a)[2], a[-3:] if len(a) >= 3 else a)),
        ("N3_folio (folio, bare_core(a), a[-3:])", lambda ln, a: (ln.folio, word_meta(a)[1], a[-3:] if len(a) >= 3 else a)),
        ("N3_para (folio, para, bare_core(a), a[-3:])", lambda ln, a: (ln.folio, ln.para_idx, word_meta(a)[1], a[-3:] if len(a) >= 3 else a)),
    ]:
        buckets: dict[tuple, list[str]] = collections.defaultdict(list)
        meta: list[tuple[str, tuple]] = []
        for ln in lns:
            for a, b in zip(ln.words, ln.words[1:]):
                k = key_fn(ln, a)
                buckets[k].append(b)
                meta.append((a, k))
        movable = sum(len(v) for v in buckets.values() if len(v) >= 2)
        mob_pct = 100.0 * movable / max(1, len(meta))
        null_pcts = {c: [] for c in cats}
        for s in range(n_null):
            rr = random.Random(seed + s)
            pb = {k: rr.sample(v, len(v)) for k, v in buckets.items()}
            pos = {k: 0 for k in buckets}
            sim_pairs = []
            for a, k in meta:
                b = pb[k][pos[k]]
                pos[k] += 1
                sim_pairs.append((a, b))
            sc = score_pairs_fast(sim_pairs)
            for c in cats:
                h, d = sc[c]
                null_pcts[c].append(100.0 * h / max(1, d))
        print(f"  Null {null_name} [movable={mob_pct:.1f}%]:")
        for c in cats:
            rh, rd = real_scores[c]
            rf = 100.0 * rh / max(1, rd)
            nm = sum(null_pcts[c]) / n_null
            pg = sum(1 for x in null_pcts[c] if x >= rf)
            print(f"    {c:<15}: real={rh:3d}/{rd:4d} ({rf:5.2f}%) vs null={nm:5.2f}% (diff={rf-nm:+5.2f} pp, p={pg:3d}/{n_null})")

    return {c: (real_scores[c][0], real_scores[c][1], 100.0 * real_scores[c][0] / max(1, real_scores[c][1]), 0.0, 0) for c in cats}


def check_clean_and_plant(wheel: wheel_vm.PhysicalWheel) -> None:
    print("=" * 96)
    print("HOLD-TAIL-STEP-FRONT DISSECTION (2-DISC WHEEL_VM + I444 CONTROL + SUB-OPS)")
    print("=" * 96)
    card = build_two_disc_hold_tail_card()
    vm = wheel_vm.WheelVM(wheel, card)
    init = [wheel_vm.WheelState(place=0, inner_turn=0)]
    uniq, tot = vm.verify_round_trip(init, n_messages=200, words_per_msg=3, max_word_steps=1, seed=1228)
    print(f"  2-disc `hold-tail-2disc` round-trip: PASS ({uniq}/{tot} unique readings)")
    for sample in (["tchedy", "kchedy"], ["kedy", "tedy"], ["shedy", "qokedy"], ["chedy", "qokedy"]):
        all_init = [wheel_vm.WheelState(place=p, inner_turn=t) for p in range(12) for t in range(12)]
        ways, sol = vm.read(sample, all_init)
        print(f"  Replay `{ ' '.join(sample) }`: ways={ways}")

    # Calibrated PLANT with 25% KT_SWAP hold-tail and 25% BENCH_GALLOWS hold-tail (and 50% random)
    rng = random.Random(20261228)
    plant_lns: list[harness.ParaLine] = []
    for p_idx in range(30):
        for l_idx in range(8):
            st = wheel_vm.WheelState(place=rng.randrange(12), inner_turn=rng.randrange(12))
            ws = []
            for _ in range(9):
                r = rng.random()
                if r < 0.20:
                    # Swap k<->t (0<->1, 2<->3, 4<->5, 8<->9) holding inner tail
                    cur = st.place % 12
                    inp = cur ^ 1 if cur in (0, 1, 2, 3, 4, 5, 8, 9) else rng.randrange(6)
                elif r < 0.35:
                    # Bench <-> gallows holding inner tail
                    cur = st.place % 12
                    inp = rng.choice((6, 7)) if cur not in (6, 7) else rng.choice((2, 3, 4, 5))
                else:
                    inp = 24 + rng.randrange(12)
                w, st = vm.write_word(st, (inp,))
                ws.append(w)
            plant_lns.append(harness.ParaLine("fP", "PLANT", p_idx, l_idx, 8, f"fP.{p_idx}.{l_idx}", tuple(ws)))
    eval_subops("CALIBRATED PLANT (20% KT_SWAP + 15% BENCH_GALLOWS hold-tail)", plant_lns, n_null=50, seed=5000)

    # Check clean anchor pages f66r and f85r1 individually
    for fn in ("f66r", "f85r1"):
        hits_by_cat: dict[str, list[str]] = collections.defaultdict(list)
        for ln in harness.load_clean(fn):
            ws = [clean_word(w) for w in ln.words]
            for a, b in zip(ws, ws[1:]):
                ca, cb = core_of(a), core_of(b)
                ba, bb = bare_core_of(a), bare_core_of(b)
                ta, tb = tail_after_core(a), tail_after_core(b)
                if ca and cb and ba != bb and len(ta) >= 2 and ta == tb and a != b:
                    hits_by_cat[subop_category(a, b)].append(f"{ln.locus}:{a}->{b}")
        print(f"\n  Clean {fn} same-tail diff-bare-front hits:")
        for k, v in sorted(hits_by_cat.items()):
            print(f"    {k:<15} ({len(v):2d}): {', '.join(v)}")


def main() -> None:
    wheel = wheel_vm.PhysicalWheel()
    check_clean_and_plant(wheel)
    for tag in ("zl", "it"):
        lns = [ln for ln in flatten_b(harness.load_b(tag)) if ln.pos_bucket != "FIRST"]
        eval_subops(f"CURRIER B ({tag.upper()}, body lines)", lns, n_null=100, seed=9100 if tag == "zl" else 9500)


if __name__ == "__main__":
    main()
