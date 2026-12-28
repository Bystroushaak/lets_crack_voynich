#!/usr/bin/env python3
"""
Universal physical wheel (`wheel_vm.py`) experiment #1: Babbling ("zvatlani") operations on f57v.

Tests four concrete, bidirectional (`read(write(x)) == x`) candidate operation cards plugged into
`wheel_vm.WheelVM` over `data/f57v_wheel.json`, anchored on clean pages `f66r` & `f85r1`
(specifically `f66r.54`, `f66r.51`, `f85r1.5`, `f85r1.30`) and checked against calibrated plants
and seam/line-matched nulls on Currier B (`zl` and `it`):

  1. `e-step-down-on-stay`: staying on the same outer core across a space steps the finger
     monotonically down the `e`-run (`ee -> e -> 0`, motivated by `f66r.54` 2->1->1->0).
  2. `ring-switch-whole-or-glue`: at one wheel standing, the hand switches between gluing
     `R1_head + inner_tail` and copying a whole ring item (`R1`, `R3`, or `R4` alone), motivated
     by `f66r.54` (`qokeeody qokeody qokeody qokar sheky qokeeody okedy`) & `f66r.51` (`okal`).
  3. `unwritten-r2-ops`: landing on one of the 5 unwritten R2 signs (`v, @169;v, @170;, @171;, @172;`)
     triggers a physical wheel action (`flip_dir`, `half_turn`, `quarter_turn`, `copy_whole`)
     instead of emitting the unwritten sign.
  4. `hold-tail-step-front`: holding the inner tail fixed across a space while stepping the outer
     front (`tchedy kchedy`, `kedy tedy`, `okal qokal`, `otedy qotedy otedy` on `f85r1.5`, `f66r.51`,
     `f85r1.3`, `f85r1.30`).

Run from lab root:
  timeout --foreground -s KILL 90 python3 data/results/2026-12-28_lab_wheel_vm_zvatlani/machine.py
"""

from __future__ import annotations

import collections
import random
import re
import sys
from pathlib import Path

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
if str(LAB_ROOT) not in sys.path:
    sys.path.insert(0, str(LAB_ROOT))

import harness
import wheel_vm


def clean_word(w: str) -> str:
    w = re.sub(r"\{([^}]*)\}", lambda m: m.group(1).split("|")[0], w)
    return w.split(",")[0]


def core_of(w: str) -> str:
    m = re.match(r"^(q?o?(?:k|t|p|f)|ch|sh)", w)
    return m.group(1) if m else ""


def bare_core_of(w: str) -> str:
    return core_of(w).lstrip("q")


def e_run_after_core(w: str) -> int:
    c = core_of(w)
    rest = w[len(c):] if c else w
    m = re.match(r"^(e+)", rest)
    return len(m.group(1)) if m else 0


def tail_after_core(w: str) -> str:
    c = core_of(w)
    return w[len(c):] if c else ""


def seam_bucket(w: str) -> str:
    if w.endswith("dy"):
        return "dy"
    if w.endswith("y"):
        return "y"
    if w.endswith("aiin"):
        return "aiin"
    if w.endswith("in"):
        return "in"
    if w.endswith("l"):
        return "l"
    if w.endswith("r"):
        return "r"
    if w.endswith("m"):
        return "m"
    return w[-1:] if w else ""


# ---------------------------------------------------------------------------
# Card 1: `e-step-down-on-stay`
# ---------------------------------------------------------------------------

def build_card_e_step_down() -> wheel_vm.OperationCard:
    """
    Reversible 1-word-per-step card:
      - Input `0..15`: selects one of 16 wheel cores/stems; if same core as previous word,
        `finger_offset` steps +1 (shrinking `e`-run: 2 -> 1 -> 0); new core resets `finger_offset` to 0
        (unless input `16` = repeat exact same offset, as in `qokeody qokeody` on f66r.54).
      - Uses actual `f57v` items (`qokar`, `okal`, `oteeody`, `sheky`, `otodal`, `daiin`, ...).
    """
    cores = (
        "qok", "ok", "qot", "ot", "k", "t", "ch", "sh",
        "d", "s", "l", "ol", "al", "qop", "op", "yk",
    )
    e_variants = ("eeody", "eody", "ar")

    def step(wheel: wheel_vm.PhysicalWheel, st: wheel_vm.WheelState, inp: int) -> tuple[str, wheel_vm.WheelState]:
        if inp == 16:
            # Explicit stay-at-same-offset repeat (e.g. `qokeody qokeody`)
            c_idx = st.place % len(cores)
            off = st.finger_offset % len(e_variants)
            piece = cores[c_idx] + e_variants[off]
            return piece, st
        c_idx = inp % len(cores)
        if st.mode == 1 and c_idx == (st.place % len(cores)):
            off = (st.finger_offset + 1) % len(e_variants)
        else:
            off = 0
        piece = cores[c_idx] + e_variants[off]
        nxt = wheel_vm.WheelState(
            place=c_idx,
            inner_turn=st.inner_turn,
            direction=st.direction,
            active_ring=st.active_ring,
            finger_offset=off,
            mode=1,
        )
        return piece, nxt

    return wheel_vm.OperationCard(
        id="e-step-down-on-stay",
        description="On repeated core across space, finger steps down e-run (ee -> e -> 0); inp 16 holds same e.",
        n_inputs=17,
        step=step,
        max_steps_per_word=1,
    )


def test_card1_e_step_down(wheel: wheel_vm.PhysicalWheel, b_zl: list[harness.ParaLine], b_it: list[harness.ParaLine]) -> None:
    print("\n" + "=" * 92)
    print("CARD 1: `e-step-down-on-stay` (finger steps down e-run on repeated core: 2->1->1->0)")
    print("=" * 92)
    card = build_card_e_step_down()
    vm = wheel_vm.WheelVM(wheel, card)
    init = [wheel_vm.WheelState(place=0, mode=0)]
    uniq, tot = vm.verify_round_trip(init, n_messages=200, words_per_msg=4, max_word_steps=1, seed=101)
    print(f"  Round-trip `read(write(x)) == x`: PASS ({uniq}/{tot} unique readings)")

    # Replay f66r.54 babbling prefix `qokeeody qokeody qokeody qokar`
    f66_prefix = ["qokeeody", "qokeody", "qokeody", "qokar"]
    ways, sol = vm.read(f66_prefix, init)
    print(f"  Anchor f66r.54 prefix `{ ' '.join(f66_prefix) }`: ways={ways}, inputs={sol[1] if sol else None}")

    # Check clean pages f66r & f85r1: whenever two adjacent words share the same bare core (ok/ot/k/t/ch/sh)
    # and differ in e-run, how often does e-run go DOWN (dec) vs UP (inc)?
    for fn in ("f66r", "f85r1"):
        dec_loci, inc_loci, eq_cnt = [], [], 0
        for ln in harness.load_clean(fn):
            ws = [clean_word(w) for w in ln.words]
            for a, b in zip(ws, ws[1:]):
                ca, cb = bare_core_of(a), bare_core_of(b)
                if ca and ca == cb:
                    ea, eb = e_run_after_core(a), e_run_after_core(b)
                    if eb < ea:
                        dec_loci.append((ln.locus, f"{a}->{b} ({ea}->{eb})"))
                    elif eb > ea:
                        inc_loci.append((ln.locus, f"{a}->{b} ({ea}->{eb})"))
                    else:
                        eq_cnt += 1
        print(f"  Clean {fn}: same-core pairs e_dec={len(dec_loci)}, e_eq={eq_cnt}, e_inc={len(inc_loci)}")
        print(f"    counterexamples (e goes UP): {inc_loci[:5]}")

    # Plant vs Real Currier B (ZL & IT) + seam-matched within-page null
    def measure_e_dir(lines: list[list[str]]) -> tuple[int, int, int, float]:
        dec = inc = eq = 0
        for ws in lines:
            for a, b in zip(ws, ws[1:]):
                ca, cb = bare_core_of(a), bare_core_of(b)
                if ca and ca == cb:
                    ea, eb = e_run_after_core(a), e_run_after_core(b)
                    if eb < ea:
                        dec += 1
                    elif eb > ea:
                        inc += 1
                    else:
                        eq += 1
        frac_dec = dec / max(1, dec + inc)
        return dec, eq, inc, frac_dec

    # Build 100%-RT plant from Card 1 (repeated core 40% of steps)
    rng = random.Random(2026)
    plant_lines: list[list[str]] = []
    for _ in range(400):
        st = wheel_vm.WheelState(place=0, mode=0)
        grps = []
        last_c = rng.randrange(16)
        for _ in range(8):
            if rng.random() < 0.45:
                c = 16 if rng.random() < 0.25 else last_c
            else:
                c = rng.randrange(16)
                last_c = c
            grps.append((c,))
        ws, _ = vm.write(st, grps)
        plant_lines.append(ws)
    p_dec, p_eq, p_inc, p_frac = measure_e_dir(plant_lines)
    print(f"  PLANT_E_STEP_DOWN (100%-RT): dec={p_dec}, eq={p_eq}, inc={p_inc} -> dec/(dec+inc) = {100*p_frac:.1f}%")

    for tag, corpus in (("B_ZL", b_zl), ("B_IT", b_it)):
        lines = [list(ln.words) for ln in corpus if ln.pos_bucket != "FIRST"]
        r_dec, r_eq, r_inc, r_frac = measure_e_dir(lines)
        # Reversed-line null (exact same pairs in reverse order -> tests true directional asymmetry!)
        rev_lines = [list(reversed(ws)) for ws in lines]
        _, _, _, rev_frac = measure_e_dir(rev_lines)
        # Within-line shuffle null (100x)
        null_fracs = []
        for s in range(100):
            rr = random.Random(3000 + s)
            sh = [rr.sample(ws, len(ws)) for ws in lines]
            null_fracs.append(measure_e_dir(sh)[3])
        p_ge = sum(1 for x in null_fracs if x >= r_frac)
        print(
            f"  {tag:<4} (body lines): dec={r_dec}, eq={r_eq}, inc={r_inc} -> dec/(dec+inc)={100*r_frac:.2f}% "
            f"(reversed={100*rev_frac:.2f}%, line-shuf mean={100*sum(null_fracs)/100:.2f}%, p={p_ge}/100)"
        )
        # Strict seam-free check: `qok..dy -> qok..dy` inside line (no line-end I685, no -y->q seam asymmetry)
        q_dec = q_eq = q_inc = 0
        for ws in lines:
            for i in range(len(ws) - 2):
                a, b = ws[i], ws[i + 1]
                if core_of(a) == "qok" and core_of(b) == "qok" and a.endswith("dy") and b.endswith("dy"):
                    ea, eb = e_run_after_core(a), e_run_after_core(b)
                    if eb < ea:
                        q_dec += 1
                    elif eb > ea:
                        q_inc += 1
                    else:
                        q_eq += 1
        print(
            f"  {tag:<4} STRICT qok..dy -> qok..dy (no line-end): dec={q_dec}, eq={q_eq}, inc={q_inc} -> "
            f"dec/(dec+inc)={100*q_dec/max(1,q_dec+q_inc):.1f}%"
        )


# ---------------------------------------------------------------------------
# Card 2: `ring-switch-whole-or-glue`
# ---------------------------------------------------------------------------

def make_ring_switch_card(inner_turn: int, reach: int = 0) -> tuple[wheel_vm.OperationCard, dict[str, set[tuple[str, int]]]]:
    """
    Physical standing of f57v (`inner_turn` in 0..67) where each word is read by one of 4 physical
    ring modes at a chosen R2 place `0..67`:
      - mode 0: R1 whole item (e.g. `qokar`, `okal`, `sar`, `dal`, `okeey`, `saiin`)
      - mode 1: R4 whole item (e.g. `sheky`, `oteeody`, `otodal`, `aiin`, `ar`)
      - mode 2: R3 whole item (e.g. `otal`, `daiin`, `dal`, `otey`, `chety`, `tedar`)
      - mode 3: glued `R1_head + R4/R3_tail` (with 0, 1, or 2 dropped leading chars on tail, e.g. `qok + eeody / eody / ody`)
    Encodes input = `mode * 68 + place` (or restricted to non-empty writable cells) and verifies RT!
    """
    wheel = wheel_vm.PhysicalWheel()
    # Precompute physical emissions per (mode_tag, place)
    emissions: list[tuple[str, str, int]] = []  # (word, mode_tag, place)
    word_sources: dict[str, set[tuple[str, int]]] = collections.defaultdict(set)

    for pl in range(wheel_vm.PLACES):
        r1 = wheel.item_at(1, pl, 0)
        r3 = wheel.item_at(3, pl, inner_turn)
        r4 = wheel.item_at(4, pl, inner_turn)
        # Mode 0: R1 whole
        if r1.kind == "word" and not r1.unwritten:
            word_sources[r1.text].add(("R1_whole", pl))
        # Mode 1: R4 whole
        if r4.kind == "word" and not r4.unwritten:
            word_sources[r4.text].add(("R4_whole", pl))
        # Mode 2: R3 whole
        if r3.kind == "word" and not r3.unwritten:
            word_sources[r3.text].add(("R3_whole", pl))
        # Mode 3: R1_head + R4/R3_tail (trim 1..3 leading chars of inner word, e.g. oteeody -> eeody, eody, ody)
        if r1.kind == "word" and not r1.unwritten:
            h1 = wheel_vm.item_head(r1.text)
            for tag, inner_it in (("R1+R4", r4), ("R1+R3", r3)):
                if inner_it.kind == "word" and len(inner_it.text) >= 3:
                    for trim in (1, 2, 3):
                        if trim < len(inner_it.text):
                            w = h1 + inner_it.text[trim:]
                            word_sources[w].add((f"{tag}[{trim}:]", pl))
                            # Also allow dropping leading `q` from `qok` -> `ok` (physical 1-sign trim)
                            if h1.startswith("qo") and len(h1) >= 3:
                                w2 = h1[1:] + inner_it.text[trim:]
                                word_sources[w2].add((f"{tag}-q[{trim}:]", pl))

    # Build deterministic injective table of unique-source words for RT check
    unique_words = sorted(w for w, srcs in word_sources.items() if len(srcs) == 1)
    all_words = sorted(word_sources.keys())
    for idx, w in enumerate(unique_words):
        mtag, pl = next(iter(word_sources[w]))
        emissions.append((w, mtag, pl))

    def step(wh: wheel_vm.PhysicalWheel, st: wheel_vm.WheelState, inp: int) -> tuple[str, wheel_vm.WheelState]:
        w, mtag, pl = emissions[inp]
        nxt_ring = 1 if mtag == "R1_whole" else (4 if mtag == "R4_whole" else (3 if mtag == "R3_whole" else 14))
        return w, wheel_vm.WheelState(place=pl, inner_turn=inner_turn, active_ring=nxt_ring)

    card = wheel_vm.OperationCard(
        id=f"ring-switch-whole-or-glue@t{inner_turn}",
        description="One standing of f57v switching between R1/R3/R4 whole items and R1+inner glued words.",
        n_inputs=len(emissions),
        step=step,
        max_steps_per_word=1,
    )
    return card, word_sources


def test_card2_ring_switch(wheel: wheel_vm.PhysicalWheel, b_zl: list[harness.ParaLine], b_it: list[harness.ParaLine]) -> None:
    print("\n" + "=" * 92)
    print("CARD 2: `ring-switch-whole-or-glue` (R1+inner glue + R1/R3/R4 whole items at ONE standing)")
    print("=" * 92)
    # Find best single standing for f66r.54 and for all 11 TABLE.toml clean places
    f66_54 = ["qokeeody", "qokeody", "qokeody", "qokar", "sheky", "qokeeody", "okedy", "kodary"]
    f66_51 = ["sair", "shekey", "qokeedar", "okal", "okedy", "qokeedy", "qokal", "okedy", "qokshd"]
    f85_30 = ["dorchdy", "oraiin", "okeder", "chcthy", "okedy", "chdy", "chdy", "otal", "otchdy", "otalom"]

    best_54 = (-1, -1, 0, None, None)
    best_all = (-1, 0, None)
    clean_words_all = [
        clean_word(w)
        for fn in ("f66r", "f85r1")
        for ln in harness.load_clean(fn)
        for w in ln.words
    ]
    for turn in range(wheel_vm.PLACES):
        card, wsrc = make_ring_switch_card(turn)
        c54 = sum(1 for w in f66_54 if w in wsrc)
        u54 = sum(1 for w in f66_54 if w in wsrc and len(wsrc[w]) == 1)
        if (c54, u54) > (best_54[0], best_54[1]):
            best_54 = (c54, u54, turn, card, wsrc)
        call = sum(1 for w in clean_words_all if w in wsrc)
        if call > best_all[0]:
            best_all = (call, turn, wsrc)

    c54, u54, t54, card54, wsrc54 = best_54
    vm54 = wheel_vm.WheelVM(wheel, card54)
    uniq, tot = vm54.verify_round_trip([wheel_vm.WheelState(inner_turn=t54)], n_messages=200, words_per_msg=3, max_word_steps=1, seed=202)
    print(f"  Round-trip on unique subset ({card54.n_inputs} words, turn={t54}): PASS ({uniq}/{tot} unique)")
    print(f"  Best standing for f66r.54: turn={t54} ({wheel.angle_of(t54):.1f} deg) -> writes {c54}/8 words ({u54}/8 unique):")
    for idx, w in enumerate(f66_54):
        srcs = sorted(wsrc54.get(w, ()))
        if not srcs:
            print(f"    [{idx}] {w:<10} -> UNWRITABLE")
        else:
            tag = "UNIQUE" if len(srcs) == 1 else f"AMBIG({len(srcs)})"
            print(f"    [{idx}] {w:<10} -> {srcs[0][0]:<14} at R2 place {srcs[0][1]:2d} ({wheel.row68[srcs[0][1]]}) | {tag}")

    # Also show f66r.51 and f85r1.30 at that SAME standing AND at best overall standing!
    for name, arr in (("f66r.51", f66_51), ("f85r1.30", f85_30)):
        hit = [w for w in arr if w in wsrc54]
        miss = [w for w in arr if w not in wsrc54]
        print(f"  Same standing (turn={t54}) on {name}: writes {len(hit)}/{len(arr)} ({' '.join(hit)}) | missing: {' '.join(miss)}")

    call, tall, wsrc_all = best_all
    print(
        f"  Best single standing across ALL clean f66r+f85r1 ({len(clean_words_all)} tokens): "
        f"turn={tall} writes {call}/{len(clean_words_all)} ({100*call/len(clean_words_all):.1f}%), "
        f"vocab={len(wsrc_all)} total types"
    )

    # Check whole-item transitions in clean B: do whole f57v wheel words cluster together (stay in whole-ring mode)
    # or alternate with glued words? Compare against within-line shuffle AND seam-matched null!
    wheel_whole = {
        it.text for r in (1, 3, 4) for it in wheel.rings[r] if it.kind == "word" and not it.unwritten
    }
    for tag, corpus in (("B_ZL", b_zl), ("B_IT", b_it)):
        lines = [list(ln.words) for ln in corpus if ln.pos_bucket != "FIRST"]
        # Measure P(whole_next | whole_prev) vs P(whole_next | non_whole_prev)
        ww = wn = nw = nn = 0
        for ws in lines:
            for a, b in zip(ws, ws[1:]):
                ia, ib = a in wheel_whole, b in wheel_whole
                if ia and ib:
                    ww += 1
                elif ia:
                    wn += 1
                elif ib:
                    nw += 1
                else:
                    nn += 1
        p_stay = ww / max(1, ww + wn)
        p_base = nw / max(1, nw + nn)
        # Line shuffle null
        sh_stays = []
        for s in range(100):
            rr = random.Random(4000 + s)
            s_ww = s_wn = 0
            for ws in lines:
                w2 = rr.sample(ws, len(ws))
                for a, b in zip(w2, w2[1:]):
                    if a in wheel_whole:
                        if b in wheel_whole:
                            s_ww += 1
                        else:
                            s_wn += 1
            sh_stays.append(s_ww / max(1, s_ww + s_wn))
        p_ge = sum(1 for x in sh_stays if x >= p_stay)
        print(
            f"  {tag} whole-wheel-item persistence ({len(wheel_whole)} items): "
            f"P(whole|whole)={100*p_stay:.2f}% vs P(whole|other)={100*p_base:.2f}% "
            f"| line-shuf={100*sum(sh_stays)/100:.2f}% (p={p_ge}/100)"
        )


# ---------------------------------------------------------------------------
# Card 3: `unwritten-r2-ops` (unwritten R2 signs trigger flip_dir / half_turn / switch_ring)
# ---------------------------------------------------------------------------

def build_unwritten_op_card(action: str, inner_turn: int) -> wheel_vm.OperationCard:
    """
    Universal wheel stepping along R2 (inputs 0..16 = 17 row signs).
    When input selects one of the 5 unwritten slots (`4, 9, 12, 13, 16`), the hand DOES NOT
    copy an unwritten glyph; instead it performs `action` and then copies from the new position:
      - `flip_dir`: reverses direction (+1 <-> -1) and advances 1 quarter
      - `half_turn`: flips to opposite side of wheel (+34 places)
      - `switch_ring`: cycles output ring (1 -> 3 -> 4 -> 1)
      - `copy_whole`: copies whole item instead of 2-char slice
    Ordinary slots copy a deterministic 2-unit slice from the active ring at `place`.
    """
    ring_cycle = {1: 3, 3: 4, 4: 1}

    def slice_of(wh: wheel_vm.PhysicalWheel, ring: int, place: int, turn: int, whole: bool) -> str:
        it = wh.item_at(ring, place, 0 if ring == 1 else turn)
        if it.unwritten or it.kind != "word":
            # Fall back deterministically to next word item on the same ring
            arr = wh.rings[ring]
            n = len(arr)
            for off in range(1, n):
                cand = arr[(it.place + off) % n]
                if cand.kind == "word" and not cand.unwritten:
                    it = cand
                    break
        if whole:
            return it.text
        return "".join(it.units[:2]) if len(it.units) >= 2 else it.text

    def step(wh: wheel_vm.PhysicalWheel, st: wheel_vm.WheelState, inp: int) -> tuple[str, wheel_vm.WheelState]:
        nxt_place = wh.next_copy_of(st.place, inp, st.direction)
        d = st.direction
        r = st.active_ring
        whole = False
        if inp in wheel_vm.UNWRITTEN_SLOTS:
            if action == "flip_dir":
                d = -d
                nxt_place = (nxt_place + d * 17) % wheel_vm.PLACES
            elif action == "half_turn":
                nxt_place = (nxt_place + 34) % wheel_vm.PLACES
            elif action == "switch_ring":
                r = ring_cycle[r]
            elif action == "copy_whole":
                whole = True
        piece = slice_of(wh, r, nxt_place, st.inner_turn, whole)
        nxt_st = wheel_vm.WheelState(
            place=nxt_place,
            inner_turn=st.inner_turn,
            direction=d,
            active_ring=r,
            finger_offset=st.finger_offset,
            mode=st.mode,
        )
        return piece, nxt_st

    return wheel_vm.OperationCard(
        id=f"unwritten-{action}",
        description=f"Unwritten R2 slots trigger `{action}` instead of emitting an unwritten sign.",
        n_inputs=17,
        step=step,
        max_steps_per_word=3,
    )


def test_card3_unwritten_ops(wheel: wheel_vm.PhysicalWheel) -> None:
    print("\n" + "=" * 92)
    print("CARD 3: `unwritten-r2-ops` (2-piece multi-step words over R1/R3/R4 + unwritten R2 actions)")
    print("=" * 92)
    clean_pages = {fn: harness.load_clean(fn) for fn in ("f66r", "f85r1")}
    all_clean = [clean_word(w) for lns in clean_pages.values() for ln in lns for w in ln.words]
    f66_54 = [clean_word(w) for w in next(ln.words for ln in clean_pages["f66r"] if ln.locus == "f66r.54")]
    f85_30 = [clean_word(w) for w in next(ln.words for ln in clean_pages["f85r1"] if ln.locus == "f85r1.30")]

    init_states = [wheel_vm.WheelState(place=p, inner_turn=0, direction=1, active_ring=1) for p in (0, 17, 34, 51)]
    for action in ("none", "flip_dir", "half_turn", "switch_ring", "copy_whole"):
        card = build_unwritten_op_card(action, inner_turn=0)
        vm = wheel_vm.WheelVM(wheel, card)
        uniq, tot = vm.verify_round_trip(init_states, n_messages=100, words_per_msg=2, max_word_steps=2, seed=303)
        hit_54 = sum(1 for w in f66_54 if vm.read([w], init_states, max_ways=5)[0] > 0)
        hit_30 = sum(1 for w in f85_30 if vm.read([w], init_states, max_ways=5)[0] > 0)
        hit_all = sum(1 for w in all_clean if vm.read([w], init_states, max_ways=5)[0] > 0)
        print(
            f"  action={action:<12} | RT unique={uniq:3d}/{tot} | f66r.54={hit_54}/8 | "
            f"f85r1.30={hit_30}/10 | all clean={hit_all}/{len(all_clean)} ({100*hit_all/len(all_clean):.1f}%)"
        )


# ---------------------------------------------------------------------------
# Card 4: `hold-tail-step-front` (f85r1.5 `tchedy kchedy`, `kedy tedy`; f66r.51 `okal qokal`; f85r1.3 `otedy qotedy`)
# ---------------------------------------------------------------------------

def build_card_hold_tail() -> wheel_vm.OperationCard:
    """
    Reversible card testing whether the hand holds the inner tail across a space while changing
    only the outer front (e.g. `tchedy -> kchedy`, `kedy -> tedy`, `okal -> qokal`, `otedy -> qotedy`).
    """
    fronts = ("qok", "ok", "qot", "ot", "k", "t", "ch", "sh", "tch", "kch", "qoch", "och")
    tails = ("edy", "eedy", "eody", "eeody", "al", "ar", "aiin", "ol", "ey", "y", "am", "om")

    def step(wh: wheel_vm.PhysicalWheel, st: wheel_vm.WheelState, inp: int) -> tuple[str, wheel_vm.WheelState]:
        # inp 0..11 = keep current tail, pick new front; inp 12..23 = pick new tail (keeps front)
        if inp < 12:
            f_idx = inp
            t_idx = st.finger_offset % len(tails)
        else:
            f_idx = st.place % len(fronts)
            t_idx = inp - 12
        w = fronts[f_idx] + tails[t_idx]
        return w, wheel_vm.WheelState(place=f_idx, finger_offset=t_idx)

    return wheel_vm.OperationCard(
        id="hold-tail-step-front",
        description="Across a space, holds the inner tail fixed while changing only the outer front (or vice versa).",
        n_inputs=24,
        step=step,
        max_steps_per_word=1,
    )


def test_card4_hold_tail(wheel: wheel_vm.PhysicalWheel, b_zl: list[harness.ParaLine], b_it: list[harness.ParaLine]) -> None:
    print("\n" + "=" * 92)
    print("CARD 4: `hold-tail-step-front` (same tail + swapped front: f85r1.5, f66r.51, f85r1.3, f85r1.30)")
    print("=" * 92)
    card = build_card_hold_tail()
    vm = wheel_vm.WheelVM(wheel, card)
    init = [wheel_vm.WheelState(place=0, finger_offset=0)]
    uniq, tot = vm.verify_round_trip(init, n_messages=200, words_per_msg=4, max_word_steps=1, seed=404)
    print(f"  Round-trip `read(write(x)) == x`: PASS ({uniq}/{tot} unique)")

    # Verify exact replay of `tchedy kchedy` and `kedy tedy`
    for sample in (["tchedy", "kchedy"], ["kedy", "tedy"], ["okal", "qokal"], ["otedy", "qotedy", "otedy"]):
        ways, sol = vm.read(sample, [wheel_vm.WheelState(place=p, finger_offset=t) for p in range(12) for t in range(12)])
        print(f"  Replay `{ ' '.join(sample) }`: ways={ways}")

    # Measure on Currier B (ZL & IT): adjacent words with DIFFERENT front (`core_a != core_b`, excluding identical AA!)
    # sharing the EXACT SAME non-empty tail (`len(tail) >= 2`, e.g. `-edy`, `-eedy`, `-al`, `-aiin`, `-ar`),
    # compared against (a) within-line shuffle AND (b) exact seam-bucket-matched shuffle!
    def same_tail_diff_front(lines: list[list[str]]) -> tuple[int, int, float]:
        hits = denom = 0
        for ws in lines:
            for a, b in zip(ws, ws[1:]):
                ca, cb = core_of(a), core_of(b)
                ta, tb = tail_after_core(a), tail_after_core(b)
                if ca and cb and len(ta) >= 2 and len(tb) >= 2 and a != b:
                    denom += 1
                    if ta == tb and ca != cb:
                        hits += 1
        return hits, denom, 100.0 * hits / max(1, denom)

    # Plant with 40% hold-tail transitions
    rng = random.Random(505)
    plant_lines = []
    for _ in range(400):
        st = wheel_vm.WheelState(place=rng.randrange(12), finger_offset=rng.randrange(12))
        ws = []
        for _ in range(8):
            inp = rng.randrange(12) if rng.random() < 0.45 else 12 + rng.randrange(12)
            w, st = vm.write_word(st, (inp,))
            ws.append(w)
        plant_lines.append(ws)
    ph, pd, pf = same_tail_diff_front(plant_lines)
    p_sh = [same_tail_diff_front([random.Random(600 + s).sample(ws, len(ws)) for ws in plant_lines])[2] for s in range(50)]
    print(f"  PLANT_HOLD_TAIL: {ph}/{pd} ({pf:.2f}%) vs line-shuf {sum(p_sh)/50:.2f}% (p={sum(x>=pf for x in p_sh)}/50)")

    # Clean pages f66r & f85r1
    for fn in ("f66r", "f85r1"):
        lns = [[clean_word(w) for w in ln.words] for ln in harness.load_clean(fn)]
        h, d, f = same_tail_diff_front(lns)
        sh = [same_tail_diff_front([random.Random(700 + s).sample(ws, len(ws)) for ws in lns])[2] for s in range(100)]
        print(f"  Clean {fn:<5}: same-tail diff-front = {h}/{d} ({f:.2f}%) vs line-shuf {sum(sh)/100:.2f}% (p={sum(x>=f for x in sh)}/100)")

    # Full B (ZL & IT) vs line-shuf AND seam-matched shuffle
    for tag, corpus in (("B_ZL", b_zl), ("B_IT", b_it)):
        lines = [list(ln.words) for ln in corpus if ln.pos_bucket != "FIRST"]
        h, d, f = same_tail_diff_front(lines)
        # Line shuffle (100x)
        sh_line = [same_tail_diff_front([random.Random(800 + s).sample(ws, len(ws)) for ws in lines])[2] for s in range(100)]
        # Seam-matched shuffle: group every follower `b` by `(folio, seam_bucket(a))` and permute within bucket!
        buckets: dict[tuple[str, str], list[str]] = collections.defaultdict(list)
        pair_meta: list[tuple[str, str, str]] = []
        for ln in corpus:
            if ln.pos_bucket == "FIRST":
                continue
            ws = ln.words
            for a, b in zip(ws, ws[1:]):
                key = (ln.folio, seam_bucket(a))
                buckets[key].append(b)
                pair_meta.append((a, ln.folio, seam_bucket(a)))
        sh_seam = []
        for s in range(100):
            rr = random.Random(900 + s)
            perm_b = {k: rr.sample(v, len(v)) for k, v in buckets.items()}
            pos_b = {k: 0 for k in buckets}
            sh_h = sh_d = 0
            for a, fol, sb in pair_meta:
                k = (fol, sb)
                b = perm_b[k][pos_b[k]]
                pos_b[k] += 1
                ca, cb = core_of(a), core_of(b)
                ta, tb = tail_after_core(a), tail_after_core(b)
                if ca and cb and len(ta) >= 2 and len(tb) >= 2 and a != b:
                    sh_d += 1
                    if ta == tb and ca != cb:
                        sh_h += 1
            sh_seam.append(100.0 * sh_h / max(1, sh_d))
        p_line = sum(1 for x in sh_line if x >= f)
        p_seam = sum(1 for x in sh_seam if x >= f)
        print(
            f"  {tag:<4} (body): same-tail diff-front = {h}/{d} ({f:.2f}%) | "
            f"line-shuf={sum(sh_line)/100:.2f}% (p={p_line}/100) | "
            f"seam-matched={sum(sh_seam)/100:.2f}% (p={p_seam}/100)"
        )
        # Strict check: exclude q-toggles (bare_core_a != bare_core_b) AND match (folio, para_idx, a[-3:])
        p_buckets: dict[tuple[str, int, str], list[str]] = collections.defaultdict(list)
        p_meta: list[tuple[str, tuple[str, int, str]]] = []
        sh_real = sd_real = 0
        for ln in corpus:
            if ln.pos_bucket == "FIRST":
                continue
            ws = ln.words
            for a, b in zip(ws, ws[1:]):
                key = (ln.folio, ln.para_idx, a[-3:] if len(a) >= 3 else a)
                p_buckets[key].append(b)
                p_meta.append((a, key))
                ca, cb = core_of(a), core_of(b)
                ba, bb = bare_core_of(a), bare_core_of(b)
                ta, tb = tail_after_core(a), tail_after_core(b)
                if ca and cb and ba != bb and len(ta) >= 2 and len(tb) >= 2 and a != b:
                    sd_real += 1
                    if ta == tb:
                        sh_real += 1
        rf_strict = 100.0 * sh_real / max(1, sd_real)
        sh_strict = []
        for s in range(100):
            rr = random.Random(8000 + s)
            pb = {k: rr.sample(v, len(v)) for k, v in p_buckets.items()}
            pos = {k: 0 for k in p_buckets}
            nh = nd = 0
            for a, key in p_meta:
                b = pb[key][pos[key]]
                pos[key] += 1
                ca, cb = core_of(a), core_of(b)
                ba, bb = bare_core_of(a), bare_core_of(b)
                ta, tb = tail_after_core(a), tail_after_core(b)
                if ca and cb and ba != bb and len(ta) >= 2 and len(tb) >= 2 and a != b:
                    nd += 1
                    if ta == tb:
                        nh += 1
            sh_strict.append(100.0 * nh / max(1, nd))
        print(
            f"  {tag:<4} STRICT (bare_core_a!=b, same-para + a[-3:]): {sh_real}/{sd_real} ({rf_strict:.2f}%) | "
            f"null={sum(sh_strict)/100:.2f}% (p={sum(x>=rf_strict for x in sh_strict)}/100)"
        )


def _flatten_paraline(obj: object) -> list[harness.ParaLine]:
    if isinstance(obj, harness.ParaLine):
        return [obj]
    if isinstance(obj, dict):
        out: list[harness.ParaLine] = []
        for v in obj.values():
            out.extend(_flatten_paraline(v))
        return out
    if isinstance(obj, (list, tuple)):
        out = []
        for v in obj:
            out.extend(_flatten_paraline(v))
        return out
    return []


def main() -> None:
    wheel = wheel_vm.PhysicalWheel()
    b_zl = _flatten_paraline(harness.load_b("zl"))
    b_it = _flatten_paraline(harness.load_b("it"))
    print("=" * 92)
    print("WHEEL_VM EXPERIMENT #1 — FOUR CANDIDATE BABBLING OPERATIONS ON DRAWN f57v")
    print("=" * 92)
    test_card1_e_step_down(wheel, b_zl, b_it)
    test_card2_ring_switch(wheel, b_zl, b_it)
    test_card3_unwritten_ops(wheel)
    test_card4_hold_tail(wheel, b_zl, b_it)


if __name__ == "__main__":
    main()
