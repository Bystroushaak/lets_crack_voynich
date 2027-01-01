#!/usr/bin/env python3
"""
Two concentric rings of `P = 36` places with unknown inscriptions, one thread,
AND WITHIN-ITEM SLICING AT THE SEAM UNDER THE THREAD (`0` or `1` unit trimmed):
  - Solo word: WHOLE outer item `O[p]` or WHOLE inner item `I[q]` (same 283 floor as `two_rings`).
  - Paired word under one thread at relative turn `t`:
      `prefix_01(O[p]) + suffix_01(I[(p + t) % P])`,
    where `prefix_01` keeps the full item or trims 1 trailing unit (if len >= 2), and
    `suffix_01` keeps the full item or trims 1 leading unit (if len >= 2).
    Example on `f66r.54`: `O = qok` + `I = eeody` under ONE thread writes both
    `qokeeody` (`qok + eeody`) and `qokeody` (`qok + eody`) without turning the disc!

Programs:
  - `held`:      one fixed turn per line
  - `step1`:     fixed step `+1` after every word
  - `seam_turn`: turn advances by `SEAM_DELTAS[class(prev_word[-1])]` (4 seam classes Y/E/V/G)
  - `free`:      any turn per word (ceiling)

CLI (so every CP-SAT call gets full search time under the 90s shell timeout):
  python3 -u data/results/2026-12-30_lab_two_rings_slice_and_step/machine.py floor
  python3 -u data/results/2026-12-30_lab_two_rings_slice_and_step/machine.py plant --program held --seconds 36
  python3 -u data/results/2026-12-30_lab_two_rings_slice_and_step/machine.py fit --program held --seconds 45
  python3 -u data/results/2026-12-30_lab_two_rings_slice_and_step/machine.py holdout --program held --seconds 36
"""

from __future__ import annotations

import argparse
import collections
import importlib.util
import random
import sys
import time
from pathlib import Path

from ortools.sat.python import cp_model

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
if str(LAB) not in sys.path:
    sys.path.insert(0, str(LAB))

TABLE_SIZE_PATH = LAB / "runs/fable_astrolab/2026-12-30_table_size/machine.py"

PLACES = 36
SEED = 20261230
SEAM_ENDS = frozenset({"aiin", "aiir", "al", "ar", "am", "l", "r", "s", "m", "n"})
VOWEL_BENCH = frozenset({"o", "e", "a", "i", "ch", "sh"})
SEAM_DELTAS = (0, 1, 7, 13)
SHOWN = ("f66r.54", "f85r1.3", "f85r1.5")

Word = tuple[str, ...]
Line = tuple[str, list[Word]]


def load_mod(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def sign_class(s: str) -> int:
    if s == "y":
        return 0
    if s in SEAM_ENDS:
        return 1
    if s in VOWEL_BENCH:
        return 2
    return 3


def prefixes_01(item: Word) -> tuple[Word, ...]:
    """Full outer item or trimming 1 trailing unit at the seam (if len >= 2)."""
    if len(item) >= 2:
        return (item, item[:-1])
    return (item,)


def suffixes_01(item: Word) -> tuple[Word, ...]:
    """Full inner item or trimming 1 leading unit at the seam (if len >= 2)."""
    if len(item) >= 2:
        return (item, item[1:])
    return (item,)


def line_offsets(ws: list[Word], program: str) -> list[int]:
    offs = [0]
    cur = 0
    for idx in range(1, len(ws)):
        if program == "step1":
            cur = (cur + 1) % PLACES
        elif program == "seam_turn":
            cur = (cur + SEAM_DELTAS[sign_class(ws[idx - 1][-1])]) % PLACES
        offs.append(cur)
    return offs


def candidate_items(lines: list[Line], support: int = 2, max_pool: int = 260) -> tuple[list[Word], list[Word]]:
    whole_c = collections.Counter()
    head_c = collections.Counter()
    tail_c = collections.Counter()
    for _, ws in lines:
        for w in ws:
            whole_c[w] += 1
            for k in range(1, len(w)):
                head_c[w[:k]] += 1
                tail_c[w[k:]] += 1

    o_sc = collections.Counter()
    for it in set(whole_c) | set(head_c):
        sc = whole_c[it] + head_c[it]
        if sc >= support and len(it) <= 6:
            o_sc[it] = sc
    i_sc = collections.Counter()
    for it in set(whole_c) | set(tail_c):
        sc = whole_c[it] + tail_c[it]
        if sc >= support and len(it) <= 6:
            i_sc[it] = sc

    return [it for it, _ in o_sc.most_common(max_pool)], [it for it, _ in i_sc.most_common(max_pool)]


def build_pair_table(
    words_uniq: list[Word],
    outer_pool: list[Word],
    inner_pool: list[Word],
) -> tuple[dict[Word, int | None], dict[Word, int | None], dict[Word, list[tuple[int, int]]]]:
    o_exact = {it: oi for oi, it in enumerate(outer_pool)}
    i_exact = {it: ii for ii, it in enumerate(inner_pool)}

    pref_to_o: dict[Word, list[int]] = collections.defaultdict(list)
    for oi, it in enumerate(outer_pool):
        for pr in prefixes_01(it):
            pref_to_o[pr].append(oi)

    suf_to_i: dict[Word, list[int]] = collections.defaultdict(list)
    for ii, it in enumerate(inner_pool):
        for sf in suffixes_01(it):
            suf_to_i[sf].append(ii)

    o_solo = {w: o_exact.get(w) for w in words_uniq}
    i_solo = {w: i_exact.get(w) for w in words_uniq}
    pairs: dict[Word, list[tuple[int, int]]] = {}
    for w in words_uniq:
        seen = set()
        ps = []
        for k in range(1, len(w)):
            os_ = pref_to_o.get(w[:k])
            if not os_:
                continue
            is_ = suf_to_i.get(w[k:])
            if not is_:
                continue
            for oi in os_:
                for ii in is_:
                    if (oi, ii) not in seen:
                        seen.add((oi, ii))
                        ps.append((oi, ii))
        pairs[w] = ps
    return o_solo, i_solo, pairs


def read_line_with_wheel(
    outer_ring: list[Word],
    inner_ring: list[Word],
    ws: list[Word],
    program: str,
) -> tuple[int, int, int, int, list[str]]:
    P = len(outer_ring)
    o_exact = {it: p for p, it in enumerate(outer_ring)}
    i_exact = {it: q for q, it in enumerate(inner_ring)}

    if program == "free":
        all_pairs: dict[Word, tuple[int, int, Word, Word]] = {}
        for p, oit in enumerate(outer_ring):
            for q, iit in enumerate(inner_ring):
                for pr in prefixes_01(oit):
                    for sf in suffixes_01(iit):
                        w = pr + sf
                        if w not in all_pairs:
                            all_pairs[w] = (p, q, oit, iit)
        hits = ph = sh = 0
        tr = []
        for w in ws:
            if w in all_pairs:
                p, q, oit, iit = all_pairs[w]
                hits += 1
                ph += 1
                tr.append(f"{''.join(w)}={''.join(oit)}|{''.join(iit)}@{p}/{q}")
            elif w in o_exact:
                hits += 1
                sh += 1
                tr.append(f"{''.join(w)}=O@{o_exact[w]}")
            elif w in i_exact:
                hits += 1
                sh += 1
                tr.append(f"{''.join(w)}=I@{i_exact[w]}")
            else:
                tr.append(f"{''.join(w)}=MISS")
        return hits, ph, sh, 0, tr

    pair_by_t: list[dict[Word, tuple[int, Word, Word]]] = [{} for _ in range(P)]
    for t in range(P):
        d = pair_by_t[t]
        for p in range(P):
            oit = outer_ring[p]
            iit = inner_ring[(p + t) % P]
            for pr in prefixes_01(oit):
                for sf in suffixes_01(iit):
                    w = pr + sf
                    if w not in d:
                        d[w] = (p, oit, iit)

    offs = line_offsets(ws, program)
    best = (-1, 0, 0, 0, [])
    for t0 in range(P):
        hits = ph = sh = 0
        tr = []
        for w, off in zip(ws, offs):
            t = (t0 + off) % P
            if w in pair_by_t[t]:
                p, oit, iit = pair_by_t[t][w]
                hits += 1
                ph += 1
                tr.append(f"{''.join(w)}={''.join(oit)}|{''.join(iit)}@{p}")
            elif w in o_exact:
                hits += 1
                sh += 1
                tr.append(f"{''.join(w)}=O@{o_exact[w]}")
            elif w in i_exact:
                hits += 1
                sh += 1
                tr.append(f"{''.join(w)}=I@{i_exact[w]}")
            else:
                tr.append(f"{''.join(w)}=MISS")
        if hits > best[0]:
            best = (hits, ph, sh, t0, tr)
    return best


def count_corpus(outer_ring: list[Word], inner_ring: list[Word], lines: list[Line], program: str) -> tuple[int, int, int]:
    tot = ph = sh = 0
    for _, ws in lines:
        h, p, s, _, _ = read_line_with_wheel(outer_ring, inner_ring, ws, program)
        tot += h
        ph += p
        sh += s
    return tot, ph, sh


def check_reversible(outer_ring: list[Word], inner_ring: list[Word], program: str, n_msg: int = 200) -> tuple[int, int]:
    P = len(outer_ring)
    rng = random.Random(SEED + 31)
    ways_by_t: list[collections.Counter] = [collections.Counter() for _ in range(P)]
    for t in range(P):
        c = ways_by_t[t]
        for p in range(P):
            oit = outer_ring[p]
            iit = inner_ring[(p + t) % P]
            for pr in prefixes_01(oit):
                for sf in suffixes_01(iit):
                    c[pr + sf] += 1

    ok = uniq = 0
    for _ in range(n_msg):
        t = rng.randint(0, P - 1)
        all_u = True
        for _ in range(3):
            p = rng.randint(0, P - 1)
            pr = rng.choice(prefixes_01(outer_ring[p]))
            sf = rng.choice(suffixes_01(inner_ring[(p + t) % P]))
            w = pr + sf
            nw = ways_by_t[t][w]
            assert nw >= 1, "Round-trip failed!"
            if nw != 1:
                all_u = False
            if program == "step1":
                t = (t + 1) % P
            elif program == "seam_turn":
                t = (t + SEAM_DELTAS[sign_class(w[-1])]) % P
        ok += 1
        if all_u:
            uniq += 1
    return ok, uniq


def switches(model: cp_model.CpModel, var: cp_model.IntVar, places: int, cache: dict[int, list]) -> list:
    key = var.index
    if key not in cache:
        bits = [model.new_bool_var("") for _ in range(places)]
        model.add_exactly_one(bits)
        for v, b in enumerate(bits):
            model.add(var == v).only_enforce_if(b)
            model.add(var != v).only_enforce_if(~b)
        cache[key] = bits
    return cache[key]


def solve_once(
    lines: list[Line],
    program: str,
    outer_pool: list[Word],
    inner_pool: list[Word],
    seconds: float,
    every: bool = False,
    hint: tuple[list[Word], list[Word]] | None = None,
) -> tuple[list[Word], list[Word], int, str]:
    P = PLACES
    m = cp_model.CpModel()
    no = len(outer_pool)
    ni = len(inner_pool)

    if program == "free":
        o_used = [m.new_bool_var("") for _ in range(no)]
        i_used = [m.new_bool_var("") for _ in range(ni)]
        m.add(sum(o_used) == P)
        m.add(sum(i_used) == P)

        o_exact = {it: oi for oi, it in enumerate(outer_pool)}
        i_exact = {it: ii for ii, it in enumerate(inner_pool)}
        pref_to_o: dict[Word, list[int]] = collections.defaultdict(list)
        for oi, it in enumerate(outer_pool):
            for pr in prefixes_01(it):
                pref_to_o[pr].append(oi)
        suf_to_i: dict[Word, list[int]] = collections.defaultdict(list)
        for ii, it in enumerate(inner_pool):
            for sf in suffixes_01(it):
                suf_to_i[sf].append(ii)

        words_uniq = sorted({w for _, ws in lines for w in ws})
        wc = collections.Counter(w for _, ws in lines for w in ws)
        have_p: dict[Word, cp_model.IntVar] = {}
        have_s: dict[Word, cp_model.IntVar] = {}

        def get_hp(pr: Word) -> cp_model.IntVar:
            if pr not in have_p:
                v = m.new_bool_var("")
                m.add_bool_or([o_used[oi] for oi in pref_to_o[pr]]).only_enforce_if(v)
                have_p[pr] = v
            return have_p[pr]

        def get_hs(sf: Word) -> cp_model.IntVar:
            if sf not in have_s:
                v = m.new_bool_var("")
                m.add_bool_or([i_used[ii] for ii in suf_to_i[sf]]).only_enforce_if(v)
                have_s[sf] = v
            return have_s[sf]

        obj = []
        obj_done = []
        for w in words_uniq:
            ways = []
            if w in o_exact:
                ways.append(o_used[o_exact[w]])
            if w in i_exact:
                ways.append(i_used[i_exact[w]])
            for k in range(1, len(w)):
                pr, sf = w[:k], w[k:]
                if pr in pref_to_o and sf in suf_to_i:
                    b = m.new_bool_var("")
                    m.add_implication(b, get_hp(pr))
                    m.add_implication(b, get_hs(sf))
                    ways.append(b)
            if ways:
                done = m.new_bool_var("")
                m.add_bool_or(ways).only_enforce_if(done)
                obj.append(wc[w] * done)
                obj_done.append((w, done))
        # Small tie-breaker preferring items with real direct support (whole/head/tail) over rare supersets
        o_sup = collections.Counter()
        i_sup = collections.Counter()
        for _, ws in lines:
            for w in ws:
                o_sup[w] += 1
                i_sup[w] += 1
                for k in range(1, len(w)):
                    o_sup[w[:k]] += 1
                    i_sup[w[k:]] += 1
        tie = [min(50, o_sup[it]) * o_used[oi] for oi, it in enumerate(outer_pool)] + [
            min(50, i_sup[it]) * i_used[ii] for ii, it in enumerate(inner_pool)
        ]
        m.maximize(10000 * sum(obj) + sum(tie))
        solver = cp_model.CpSolver()
        solver.parameters.max_time_in_seconds = seconds
        solver.parameters.num_search_workers = 8
        solver.parameters.random_seed = SEED % 1000
        st = solver.solve(m)
        o_ring = [outer_pool[oi] for oi in range(no) if solver.value(o_used[oi])][:P]
        i_ring = [inner_pool[ii] for ii in range(ni) if solver.value(i_used[ii])][:P]
        covered = sum(wc[w] for w, d in obj_done if solver.value(d))
        return o_ring, i_ring, covered, solver.status_name(st)

    # Full placement model
    if every:
        pos_o = [m.new_int_var(0, P - 1, "") for _ in range(no)]
        pos_i = [m.new_int_var(0, P - 1, "") for _ in range(ni)]
        m.add_all_different(pos_o)
        m.add_all_different(pos_i)
        m.add(pos_o[0] == 0)
        o_used = None
        i_used = None
    else:
        o_at = [[m.new_bool_var("") for _ in range(P)] for _ in range(no)]
        i_at = [[m.new_bool_var("") for _ in range(P)] for _ in range(ni)]
        o_used = [m.new_bool_var("") for _ in range(no)]
        i_used = [m.new_bool_var("") for _ in range(ni)]
        pos_o = [m.new_int_var(0, P - 1, "") for _ in range(no)]
        pos_i = [m.new_int_var(0, P - 1, "") for _ in range(ni)]
        for p in range(P):
            m.add_exactly_one(o_at[oi][p] for oi in range(no))
            m.add_exactly_one(i_at[ii][p] for ii in range(ni))
        for oi in range(no):
            m.add(sum(o_at[oi]) == o_used[oi])
            m.add(pos_o[oi] == sum(p * o_at[oi][p] for p in range(P)))
        for ii in range(ni):
            m.add(sum(i_at[ii]) == i_used[ii])
            m.add(pos_i[ii] == sum(q * i_at[ii][q] for q in range(P)))
        if hint is not None:
            h_out, h_in = hint
            o_map = {it: p for p, it in enumerate(h_out)}
            i_map = {it: q for q, it in enumerate(h_in)}
            for oi, it in enumerate(outer_pool):
                if it in o_map:
                    m.add_hint(o_used[oi], 1)
                    m.add_hint(pos_o[oi], o_map[it])
                    for p in range(P):
                        m.add_hint(o_at[oi][p], 1 if p == o_map[it] else 0)
                else:
                    m.add_hint(o_used[oi], 0)
            for ii, it in enumerate(inner_pool):
                if it in i_map:
                    m.add_hint(i_used[ii], 1)
                    m.add_hint(pos_i[ii], i_map[it])
                    for q in range(P):
                        m.add_hint(i_at[ii][q], 1 if q == i_map[it] else 0)
                else:
                    m.add_hint(i_used[ii], 0)

    words_uniq = sorted({w for _, ws in lines for w in ws})
    o_solo, i_solo, pairs = build_pair_table(words_uniq, outer_pool, inner_pool)
    sw_cache: dict[int, list] = {}
    pair_diff: dict[tuple[int, int], cp_model.IntVar] = {}

    def get_diff(oi: int, ii: int) -> cp_model.IntVar:
        key = (oi, ii)
        if key not in pair_diff:
            df = m.new_int_var(0, P - 1, "")
            wr = m.new_bool_var("")
            m.add(pos_i[ii] - pos_o[oi] + P * wr == df)
            pair_diff[key] = df
        return pair_diff[key]

    obj = []
    for li, (_, ws) in enumerate(lines):
        t0 = m.new_int_var(0, P - 1, "")
        if li == 0 and every:
            m.add(t0 == 0)
        t0_bits = switches(m, t0, P, sw_cache)
        offs = line_offsets(ws, program)
        grouped = collections.Counter(zip(ws, offs))
        for (w, off), cnt in grouped.items():
            # If every=True and word is already a whole solo item on a ring, it's guaranteed written!
            if every and (o_solo[w] is not None or i_solo[w] is not None):
                obj.append(cnt)
                continue
            ways = []
            if not every:
                if o_solo[w] is not None:
                    ways.append(o_used[o_solo[w]])
                if i_solo[w] is not None:
                    ways.append(i_used[i_solo[w]])
            for oi, ii in (pairs[w] if every else pairs[w][:12]):
                used = m.new_bool_var("")
                if not every:
                    m.add_implication(used, o_used[oi])
                    m.add_implication(used, i_used[ii])
                df_bits = switches(m, get_diff(oi, ii), P, sw_cache)
                for v in range(P):
                    m.add_bool_or([~used, ~t0_bits[v], df_bits[(v + off) % P]])
                ways.append(used)
            if ways:
                done = m.new_bool_var("")
                m.add_bool_or(ways).only_enforce_if(done)
                obj.append(cnt * done)

    m.maximize(sum(obj))
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = seconds
    solver.parameters.num_search_workers = 8
    solver.parameters.random_seed = SEED % 1000
    solver.parameters.max_presolve_iterations = 1
    solver.parameters.symmetry_level = 0
    solver.parameters.cp_model_probing_level = 0
    st = solver.solve(m)

    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        if hint is not None:
            return hint[0], hint[1], 0, solver.status_name(st)
        return outer_pool[:P], inner_pool[:P], 0, solver.status_name(st)

    outer_ring = [outer_pool[0]] * P
    inner_ring = [inner_pool[0]] * P
    if every:
        for oi in range(no):
            outer_ring[solver.value(pos_o[oi])] = outer_pool[oi]
        for ii in range(ni):
            inner_ring[solver.value(pos_i[ii])] = inner_pool[ii]
    else:
        for p in range(P):
            for oi in range(no):
                if solver.value(o_at[oi][p]):
                    outer_ring[p] = outer_pool[oi]
                    break
            for ii in range(ni):
                if solver.value(i_at[ii][p]):
                    inner_ring[p] = inner_pool[ii]
                    break
    return outer_ring, inner_ring, int(round(solver.objective_value)), solver.status_name(st)


def fit_3step(
    lines: list[Line],
    program: str,
    outer_pool: list[Word],
    inner_pool: list[Word],
    seconds: float,
    verbose: bool = True,
) -> tuple[list[Word], list[Word], int]:
    t1 = max(2.0, seconds * 0.15)
    t2 = seconds * 0.50
    t3 = seconds * 0.35
    o1, i1, v1, s1 = solve_once(lines, "free", outer_pool, inner_pool, seconds=t1)
    if verbose:
        print(f"    step 1 (free items): {v1} ({s1})", flush=True)
    if program == "free":
        return o1, i1, v1
    o2, i2, v2, s2 = solve_once(lines, program, o1, i1, seconds=t2, every=True)
    c2 = count_corpus(o2, i2, lines, program)[0]
    if verbose:
        print(f"    step 2 (place 36+36 under {program}): reader={c2} (solver={v2}, {s2})", flush=True)
    if c2 >= sum(len(ws) for _, ws in lines):
        return o2, i2, c2
    wide_o = list(dict.fromkeys(o2 + outer_pool[:48]))
    wide_i = list(dict.fromkeys(i2 + inner_pool[:48]))
    o3, i3, v3, s3 = solve_once(lines, program, wide_o, wide_i, seconds=t3, every=False, hint=(o2, i2))
    c3 = count_corpus(o3, i3, lines, program)[0]
    if verbose:
        print(f"    step 3 (joint wide {len(wide_o)}+{len(wide_i)}): reader={c3} (solver={v3}, {s3})", flush=True)
    if c3 >= c2:
        return o3, i3, c3
    return o2, i2, c2


def make_planted(lines: list[Line], outer_pool: list[Word], inner_pool: list[Word], program: str, seed: int = 77) -> tuple[list[Line], list[Word], list[Word]]:
    """Hidden 36x36 wheel using 0..1 slicing under the thread."""
    rng = random.Random(seed)
    # Pick 36 distinct length>=2 items whose 0..1 slices do not collide on the same ring
    def pick_disjoint(pool: list[Word], slice_fn) -> list[Word]:
        cands = [it for it in pool if len(it) >= 2]
        rng.shuffle(cands)
        chosen: list[Word] = []
        used_slices: set[Word] = set()
        for it in cands:
            sls = set(slice_fn(it))
            if sls & used_slices:
                continue
            chosen.append(it)
            used_slices |= sls
            if len(chosen) == PLACES:
                return chosen
        # Fallback if fewer than PLACES strictly disjoint
        for it in cands:
            if it not in chosen:
                chosen.append(it)
                if len(chosen) == PLACES:
                    break
        return chosen

    o_ring = pick_disjoint(outer_pool, prefixes_01)
    i_ring = pick_disjoint(inner_pool, suffixes_01)
    out = []
    for loc, ws in lines:
        t = rng.randint(0, PLACES - 1)
        gen = []
        for idx, _ in enumerate(ws):
            if idx > 0:
                if program == "step1":
                    t = (t + 1) % PLACES
                elif program == "seam_turn":
                    t = (t + SEAM_DELTAS[sign_class(gen[-1][-1])]) % PLACES
            p = rng.randint(0, PLACES - 1)
            # 60% full item, 40% trimmed by 1 unit at the seam
            pr = o_ring[p] if rng.random() < 0.6 else o_ring[p][:-1]
            sf = i_ring[(p + t) % PLACES] if rng.random() < 0.6 else i_ring[(p + t) % PLACES][1:]
            gen.append(pr + sf)
        out.append((loc, gen))
    return out, o_ring, i_ring


def deal_lines(lines: list[Line], seed: int) -> list[Line]:
    rng = random.Random(seed)
    all_w = [w for _, ws in lines for w in ws]
    rng.shuffle(all_w)
    out = []
    pos = 0
    for loc, ws in lines:
        out.append((loc, all_w[pos:pos + len(ws)]))
        pos += len(ws)
    return out


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("cmd", choices=("floor", "plant", "fit", "holdout"))
    parser.add_argument("--program", choices=("held", "step1", "seam_turn", "free"), default="held")
    parser.add_argument("--seconds", type=float, default=36.0)
    parser.add_argument("--dealt", type=int, default=0)
    args = parser.parse_args()

    t0 = time.monotonic()
    size = load_mod(TABLE_SIZE_PATH, "fable_table_size")
    raw_lines = [ln for page in ("f66r", "f85r1") for ln in size.clean_lines(page)]
    clean_lines: list[Line] = [(loc, [size.units_of(w, True) for w in ws]) for loc, ws in raw_lines]
    n_tot = sum(len(ws) for _, ws in clean_lines)
    outer_pool, inner_pool = candidate_items(clean_lines, support=2, max_pool=260)

    if args.cmd == "floor":
        wc = collections.Counter(w for _, ws in clean_lines for w in ws)
        print(f"Prose: {len(clean_lines)} lines, {n_tot} words, {len(wc)} unique; candidates O={len(outer_pool)} I={len(inner_pool)}")
        print(f"Floor (72 whole solo words): {sum(c for _, c in wc.most_common(72))}/{n_tot}")
        o_fr, i_fr, _, st = solve_once(clean_lines, "free", outer_pool, inner_pool, seconds=4.0)
        c, p, s = count_corpus(o_fr, i_fr, clean_lines, "free")
        print(f"Ceiling FREE_SLICE (0..1 seam slice + whole solo): {c}/{n_tot} (pairs={p}, solo={s}, {st})")
        return

    if args.cmd == "plant":
        pl, ho, hi = make_planted(clean_lines, outer_pool, inner_pool, args.program, seed=77)
        true_c, true_p, true_s = count_corpus(ho, hi, pl, args.program)
        if args.dealt:
            pl = deal_lines(pl, seed=177 + args.dealt)
        pl_o, pl_i = candidate_items(pl, support=2, max_pool=260)
        label = f"PLANT_DEALT(d={args.dealt})" if args.dealt else "PLANT"
        print(f"[{label} | program={args.program} | true_wheel={true_c}/{n_tot}]", flush=True)
        o_f, i_f, _ = fit_3step(pl, args.program, pl_o, pl_i, seconds=args.seconds, verbose=True)
        c, p, s = count_corpus(o_f, i_f, pl, args.program)
        ov_o = len(set(o_f) & set(ho))
        ov_i = len(set(i_f) & set(hi))
        print(f"  => {label} {args.program}: {c}/{n_tot} (pairs={p}, solo={s}, item_overlap={ov_o}+{ov_i}/72) in {time.monotonic()-t0:.1f}s")
        return

    if args.cmd == "fit":
        target = deal_lines(clean_lines, seed=SEED + 200 + args.dealt) if args.dealt else clean_lines
        label = f"DEALT(d={args.dealt})" if args.dealt else "REAL"
        print(f"[{label} | program={args.program}]", flush=True)
        o_f, i_f, _ = fit_3step(target, args.program, outer_pool, inner_pool, seconds=args.seconds, verbose=True)
        c, p, s = count_corpus(o_f, i_f, target, args.program)
        ok_rt, uniq_rt = check_reversible(o_f, i_f, args.program, n_msg=200)
        print(f"  => {label} {args.program}: {c}/{n_tot} (pairs={p}, solo={s}) | RT={ok_rt}/200 (uniq={uniq_rt}) in {time.monotonic()-t0:.1f}s")
        if not args.dealt:
            by_loc = dict(clean_lines)
            for loc in SHOWN:
                ws = by_loc[loc]
                h, ph, sh, t_best, tr = read_line_with_wheel(o_f, i_f, ws, args.program)
                print(f"  LOCUS {loc} ({h}/{len(ws)} @t0={t_best:2d}, p={ph} s={sh}): {'  '.join(tr)}")
        return

    if args.cmd == "holdout":
        tr_lines = clean_lines[0::2]
        te_lines = clean_lines[1::2]
        n_te = sum(len(ws) for _, ws in te_lines)
        print(f"[HOLDOUT 34->34 | program={args.program}]", flush=True)
        o_t, i_t, _ = fit_3step(tr_lines, args.program, outer_pool, inner_pool, seconds=args.seconds, verbose=True)
        c_tr, _, _ = count_corpus(o_t, i_t, tr_lines, args.program)
        c_te, p_te, s_te = count_corpus(o_t, i_t, te_lines, args.program)
        c_fr, _, _ = count_corpus(o_t, i_t, te_lines, "free")
        mixed = [count_corpus(o_t, i_t, deal_lines(te_lines, SEED + 900 + k), args.program)[0] for k in range(20)]
        print(
            f"  => HOLDOUT {args.program}: seen={c_tr}/{n_tot-n_te} | unseen={c_te}/{n_te} ({100*c_te/n_te:.1f}%, p={p_te} s={s_te}) "
            f"| unseen_dealt_20={min(mixed)}..{max(mixed)} | unseen_any_turn={c_fr}/{n_te} in {time.monotonic()-t0:.1f}s"
        )


if __name__ == "__main__":
    main()
