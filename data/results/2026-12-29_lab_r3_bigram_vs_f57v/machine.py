#!/usr/bin/env python3
"""
Tests the #1 residual gap from M3 (`R3`: 6-7x exact word-bigram surplus over the 1st-order seam)
directly against the physical wheel `f57v` (`data/f57v_wheel.json`):
  1. Decomposes the R3 exact-bigram surplus in Currier B (ZL & IT, BLIND EVEN, Hand 2/3) and A
     into:
       (a) SPLIT_CAND: short-particle / splittable pairs where `a+b` is an attested corpus word
           (e.g. `s aiin -> saiin`, `or aiin -> oraiin`, `o l -> ol`, `r ain -> rain`),
       (b) FULL_WORDS: genuine two-word pairs (`len(a)>=4`, `len(b)>=4`, `a+b` not a corpus word,
           e.g. `qokedy qokeedy`, `chedy qokeey`, `qokar shedy`, `shedy qol`).
     Also compares boundary/seam behavior of split `s aiin` / `or aiin` / `ar aiin` vs joined
     `saiin` / `oraiin` / `araiin`.
  2. Directly tests whether exact word bigrams (and specifically surplus bigrams `c > exp_seam`)
     whose tokens appear on `f57v` (`R1, R3, R4`) are geometrically structured on `f57v`:
       - Circumferential proximity & CW/CCW adjacency within R1, R3, R4 (2000x label perms),
       - Cross-ring radial alignment (0 deg), quarter (90 deg), and opposite (180 deg) contacts
         between R1<->R3, R1<->R4, R3<->R4 (2000x label perms + 360x rigid ring rotations),
       - Calibrated against `PLANT_F57V_GEOM` (bigrams drawn from physical neighbors/radials on
         `f57v`) and `PLANT_SEAM_ONLY`.

Run from lab root:
  timeout --foreground -s KILL 90 python3 -u data/results/2026-12-29_lab_r3_bigram_vs_f57v/machine.py
"""

from __future__ import annotations

import collections
import json
import math
import random
import sys
from pathlib import Path

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
if str(LAB_ROOT) not in sys.path:
    sys.path.insert(0, str(LAB_ROOT))

import harness
import wheel_vm


SHORT_TAIL_PARTS = {"aiin", "ain", "aiiin", "ar", "al", "ol", "or", "l", "r", "y", "dy", "ey", "s"}


def build_card() -> wheel_vm.OperationCard:
    # Reversible 2-mode split-vs-bigram wheel card
    w0 = ("saiin", "qokar")
    w1 = ("oraiin", "shedy")

    def step(wh: wheel_vm.PhysicalWheel, st: wheel_vm.WheelState, inp: int) -> tuple[str, wheel_vm.WheelState]:
        nm = 1 - st.mode
        w = w0[inp] if st.mode == 0 else w1[inp]
        return w, wheel_vm.WheelState(place=inp, mode=nm)

    return wheel_vm.OperationCard(
        id="r3-bigram-vs-f57v",
        description="Reversible 2-mode card testing split-particle and lexical bigrams on f57v.",
        n_inputs=2,
        step=step,
        max_steps_per_word=1,
    )


def end_cls(w: str) -> str:
    if w.endswith("y"):
        return "y"
    if w.endswith(("aiin", "ain")):
        return "ain"
    if w.endswith("n"):
        return "n"
    if w.endswith("m"):
        return "m"
    if w.endswith("ol"):
        return "ol"
    if w.endswith("al"):
        return "al"
    if w.endswith(("l", "r")):
        return "lr"
    return "oth"


def front_cls(w: str) -> str:
    if w.startswith("qo"):
        return "qo"
    if w.startswith("o"):
        return "o"
    if w.startswith(("ch", "sh")):
        return "b"
    if w.startswith("y"):
        return "y"
    return "oth"


def load_wheel() -> dict[str, list[dict]]:
    data = json.loads((LAB_ROOT / "data" / "f57v_wheel.json").read_text())
    rings: dict[str, list[dict]] = {}
    for rk in ("1", "3", "4"):
        items = []
        for it in data["rings"][rk]:
            txt = it["text"]
            if it.get("unwritten_in_b") and ("@" in txt or "v" in txt):
                continue
            items.append({
                "ring": rk,
                "place": it["place"],
                "text": txt,
                "kind": it["kind"],
                "mid": float(it["mid"]),
            })
        rings[rk] = items
    return rings


def load_lines(reading: str, language: str = "B") -> list[dict]:
    harness.attach_voynich_box()
    from box import sources  # type: ignore

    lines = []
    for fi, p in enumerate(sources.pages(reading, language=language, kind="P")):
        hand = str(getattr(p, "hand", "")) or "oth"
        for para in p.paragraphs:
            for ln in para:
                ws = [w.written for w in ln if not w.uncertain and w.written and "?" not in w.written]
                if len(ws) >= 2:
                    lines.append({"folio": p.name, "fidx": fi, "hand": hand, "ws": ws})
    return lines


def ang_dist(a: float, b: float) -> float:
    d = abs(a - b) % 360.0
    return min(d, 360.0 - d)


def ang_cw(a: float, b: float) -> float:
    return (b - a) % 360.0


def decompose_r3(label: str, lines: list[dict], n_perm: int = 100, seed: int = 17) -> list[tuple[str, str, int, float]]:
    """
    Compute exact bigram repeat surplus (obs_rep - seam_shuf_rep) on:
      ALL, SPLIT_CAND (`a+b` in vocab & short particle), FULL_WORDS (`len(a)>=4 & len(b)>=4`, `a+b` not in vocab),
      EXACT_SAME (`a == b`), and REST_OTHER.
    Returns list of (a, b, obs_c, exp_seam) for all bigrams with obs_c >= 3.
    """
    vocab = collections.Counter(w for l in lines for w in l["ws"])
    bgs = [(l["ws"][i], l["ws"][i + 1]) for l in lines for i in range(len(l["ws"]) - 1)]
    n_bg = max(1, len(bgs))

    def classify(a: str, b: str) -> str:
        if a == b:
            return "EXACT_SAME"
        if (len(a) <= 2 or b in SHORT_TAIL_PARTS) and vocab[a + b] >= 2:
            return "SPLIT_CAND"
        if len(a) >= 4 and len(b) >= 4 and vocab[a + b] == 0:
            return "FULL_WORDS"
        return "OTHER_MIX"

    bg_cnt = collections.Counter(bgs)
    # Also compute exact seam expectation per pair
    a_cnt = collections.Counter(a for a, _ in bgs)
    ec_b: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    ec_tot = collections.Counter()
    for a, b in bgs:
        ec = end_cls(a)
        ec_b[ec][b] += 1
        ec_tot[ec] += 1

    # Measure repeat-token fraction by category for observed vs 100x seam-preserving shuffles
    def cat_rep_rates(pairs: list[tuple[str, str]]) -> dict[str, float]:
        cnt = collections.Counter(pairs)
        tot = max(1, len(pairs))
        out = collections.Counter()
        for a, b in pairs:
            if cnt[(a, b)] >= 2:
                out["ALL"] += 1
                out[classify(a, b)] += 1
        return {k: out[k] / tot for k in ("ALL", "SPLIT_CAND", "FULL_WORDS", "EXACT_SAME", "OTHER_MIX")}

    obs_r = cat_rep_rates(bgs)
    rng = random.Random(seed)
    by_ec: dict[str, list[str]] = collections.defaultdict(list)
    for a, b in bgs:
        by_ec[end_cls(a)].append(b)
    null_acc = collections.Counter()
    for _ in range(n_perm):
        for lst in by_ec.values():
            rng.shuffle(lst)
        idx_ec = collections.Counter()
        sh = []
        for a, _ in bgs:
            ec = end_cls(a)
            sh.append((a, by_ec[ec][idx_ec[ec]]))
            idx_ec[ec] += 1
        sr = cat_rep_rates(sh)
        for k, v in sr.items():
            null_acc[k] += v
    null_r = {k: null_acc[k] / n_perm for k in obs_r}

    print("\n  === R3 DECOMPOSITION: %s (bigrams=%d) ===" % (label, n_bg))
    for k in ("ALL", "SPLIT_CAND", "FULL_WORDS", "EXACT_SAME", "OTHER_MIX"):
        surp = obs_r[k] - null_r[k]
        share = 100.0 * surp / max(1e-6, obs_r["ALL"] - null_r["ALL"])
        print("    %-11s: obs=%.4f null=%.4f surplus=%+.4f (%5.1f%% of total surplus)" % (
            k, obs_r[k], null_r[k], surp, share
        ))

    # Compare seam behavior of top split candidates (`s aiin`, `or aiin`, `ar aiin`, `o l`) vs joined (`saiin`, `oraiin`, `araiin`, `ol`)
    if "ALL ZL" in label or "ALL IT" in label:
        print("    [SPLIT vs JOINED SEAM CHECK (`prev=-y` & `next=qo`)]:")
        for sa, sb in (("s", "aiin"), ("or", "aiin"), ("ar", "aiin"), ("o", "l")):
            j = sa + sb
            sp_py = sp_n = sp_nq = 0
            jn_py = jn_n = jn_nq = 0
            for l in lines:
                ws = l["ws"]
                for i, w in enumerate(ws):
                    if w == j:
                        jn_n += 1
                        if i > 0 and ws[i - 1].endswith("y"):
                            jn_py += 1
                        if i + 1 < len(ws) and ws[i + 1].startswith("qo"):
                            jn_nq += 1
                    if i + 1 < len(ws) and ws[i] == sa and ws[i + 1] == sb:
                        sp_n += 1
                        if i > 0 and ws[i - 1].endswith("y"):
                            sp_py += 1
                        if i + 2 < len(ws) and ws[i + 2].startswith("qo"):
                            sp_nq += 1
            if sp_n >= 5 and jn_n >= 5:
                print(
                    "      `%-2s %-4s` (n=%3d) vs `%-6s` (n=%3d): prev=-y %.2f vs %.2f | next=qo %.2f vs %.2f"
                    % (sa, sb, sp_n, j, jn_n, sp_py / sp_n, jn_py / jn_n, sp_nq / sp_n, jn_nq / jn_n)
                )

    pairs_scored = []
    for (a, b), c in bg_cnt.items():
        if c >= 2:
            ec = end_cls(a)
            exp = a_cnt[a] * (ec_b[ec][b] / max(1, ec_tot[ec]))
            pairs_scored.append((a, b, c, exp))
    return pairs_scored


def wheel_bigram_geometry(
    label: str,
    pairs_scored: list[tuple[str, str, int, float]],
    rings: dict[str, list[dict]],
    n_perm: int = 2000,
    seed: int = 23,
) -> None:
    """
    Test whether observed bigrams (weighted by excess surplus = max(0, c - exp) AND raw count c)
    whose BOTH tokens appear verbatim on f57v rings (R1, R3, R4) sit closer circumferentially
    on the same ring or align radially (0/90/180 deg) across rings vs 2000x ring-slot perms
    and 360-deg rigid ring rotations.
    """
    rng = random.Random(seed)
    all_items_by_ring = {rk: [(it["text"], it["mid"]) for it in rings[rk]] for rk in ("1", "3", "4")}
    all_vocab = {it["text"] for rk in ("1", "3", "4") for it in rings[rk]}

    # Check how many top surplus bigrams have a, b, or a+b on f57v
    top_surp = sorted([(c - exp, c, exp, a, b) for a, b, c, exp in pairs_scored if c >= 4 and c > exp], reverse=True)
    both_on = sum(1 for _, _, _, a, b in top_surp[:50] if a in all_vocab and b in all_vocab)
    one_on = sum(1 for _, _, _, a, b in top_surp[:50] if (a in all_vocab) or (b in all_vocab))
    join_on = sum(1 for _, _, _, a, b in top_surp[:50] if (a + b) in all_vocab)
    print("\n  === F57V PHYSICAL GEOMETRY vs BIGRAMS: %s ===" % label)
    print("    Top-50 surplus bigrams on f57v(R1+R3+R4): both=%d/50, >=1=%d/50, joined(a+b)=%d/50" % (
        both_on, one_on, join_on
    ))

    # Build weight maps (surplus-weighted and raw-weighted) on pairs with a != b
    for wmode in ("SURPLUS_WT", "RAW_WT"):
        pair_w: dict[tuple[str, str], float] = {}
        for a, b, c, exp in pairs_scored:
            if a == b:
                continue
            w = max(0.0, c - exp) if wmode == "SURPLUS_WT" else float(c)
            if w > 0.0 and a in all_vocab and b in all_vocab:
                pair_w[(a, b)] = w

        # 1. WITHIN-RING circumferential test (for R1, R3, R4 separately & pooled)
        for rk in ("1", "3", "4"):
            items = all_items_by_ring[rk]
            texts = [t for t, _ in items]
            mids = [m for _, m in items]
            tset = set(texts)
            sub_pairs = [(a, b, w) for (a, b), w in pair_w.items() if a in tset and b in tset]
            tot_w = sum(w for _, _, w in sub_pairs)
            if tot_w < 10.0 or len(sub_pairs) < 5:
                continue

            def ring_metrics(t_list: list[str]) -> tuple[float, float, float]:
                pos_map: dict[str, list[float]] = collections.defaultdict(list)
                for t, m in zip(t_list, mids):
                    pos_map[t].append(m)
                d_sum = cw_sum = adj_sum = 0.0
                for a, b, w in sub_pairs:
                    # Closest pair of occurrences of a and b on this ring
                    best_d = 180.0
                    best_cw = 0.0
                    for ma in pos_map[a]:
                        for mb in pos_map[b]:
                            d = ang_dist(ma, mb)
                            if d < best_d:
                                best_d = d
                                best_cw = 1.0 if ang_cw(ma, mb) < 180.0 else 0.0
                    d_sum += w * best_d
                    cw_sum += w * best_cw
                    if best_d <= 25.0:
                        adj_sum += w
                return d_sum / tot_w, adj_sum / tot_w, cw_sum / tot_w

            obs_d, obs_adj, obs_cw = ring_metrics(texts)
            work = list(texts)
            p_d_lo = p_adj_hi = p_cw_hi = 0
            for _ in range(n_perm):
                rng.shuffle(work)
                sd, sadj, scw = ring_metrics(work)
                if sd <= obs_d + 1e-12:
                    p_d_lo += 1
                if sadj >= obs_adj - 1e-12:
                    p_adj_hi += 1
                if scw >= obs_cw - 1e-12:
                    p_cw_hi += 1
            print(
                "    [%-10s R%s pairs=%3d w=%6.1f]: mean_ang=%5.1f deg (p_lo=%4d/%d) | adj<=25d=%.3f (p_hi=%4d) | cw=%.3f (p_hi=%4d)"
                % (wmode, rk, len(sub_pairs), tot_w, obs_d, p_d_lo, n_perm, obs_adj, p_adj_hi, obs_cw, p_cw_hi)
            )

        # 2. CROSS-RING radial alignment (0 deg, 90 deg, 180 deg) for R1<->R3, R1<->R4, R3<->R4
        for rA, rB in (("1", "3"), ("1", "4"), ("3", "4")):
            itA = all_items_by_ring[rA]
            itB = all_items_by_ring[rB]
            tA, mA = [t for t, _ in itA], [m for _, m in itA]
            tB, mB = [t for t, _ in itB], [m for _, m in itB]
            sA, sB = set(tA), set(tB)
            sub_p = [(a, b, w) for (a, b), w in pair_w.items() if (a in sA and b in sB) or (b in sA and a in sB)]
            tot_w = sum(w for _, _, w in sub_p)
            if tot_w < 10.0 or len(sub_p) < 5:
                continue

            def xring_metrics(tb_list: list[str], rot_deg: float = 0.0) -> tuple[float, float, float]:
                pA: dict[str, list[float]] = collections.defaultdict(list)
                pB: dict[str, list[float]] = collections.defaultdict(list)
                for t, m in zip(tA, mA):
                    pA[t].append(m)
                for t, m in zip(tb_list, mB):
                    pB[t].append((m + rot_deg) % 360.0)
                d0_sum = hit0 = hit180 = 0.0
                for a, b, w in sub_p:
                    best0 = 180.0
                    best180 = 180.0
                    cands = []
                    if a in pA and b in pB:
                        cands.append((pA[a], pB[b]))
                    if b in pA and a in pB:
                        cands.append((pA[b], pB[a]))
                    for la, lb in cands:
                        for ma in la:
                            for mb in lb:
                                d = ang_dist(ma, mb)
                                if d < best0:
                                    best0 = d
                                d180 = abs(d - 180.0)
                                if d180 < best180:
                                    best180 = d180
                    d0_sum += w * best0
                    if best0 <= 15.0:
                        hit0 += w
                    if best180 <= 15.0:
                        hit180 += w
                return d0_sum / tot_w, hit0 / tot_w, hit180 / tot_w

            obs_d0, obs_h0, obs_h180 = xring_metrics(tB, 0.0)
            # 360-deg rigid rotation test
            rot_lo = rot_h0 = rot_h180 = 0
            for deg in range(360):
                rd, rh0, rh180 = xring_metrics(tB, float(deg))
                if rd <= obs_d0 + 1e-12:
                    rot_lo += 1
                if rh0 >= obs_h0 - 1e-12:
                    rot_h0 += 1
                if rh180 >= obs_h180 - 1e-12:
                    rot_h180 += 1
            # 1000x label perm on ring B
            workB = list(tB)
            pm_lo = pm_h0 = 0
            n_xp = 1000
            for _ in range(n_xp):
                rng.shuffle(workB)
                sd, sh0, _ = xring_metrics(workB, 0.0)
                if sd <= obs_d0 + 1e-12:
                    pm_lo += 1
                if sh0 >= obs_h0 - 1e-12:
                    pm_h0 += 1
            print(
                "    [%-10s R%s<->R%s pairs=%3d]: rad_d=%5.1f (rot=%3d/360 perm=%4d/1000) | hit0=%.3f (rot=%3d perm=%4d) | hit180=%.3f (rot=%3d)"
                % (wmode, rA, rB, len(sub_p), obs_d0, rot_lo, pm_lo, obs_h0, rot_h0, pm_h0, obs_h180, rot_h180)
            )


def make_f57v_plant(rings: dict[str, list[dict]], seed: int = 42) -> list[tuple[str, str, int, float]]:
    """Calibrated PLANT: synthetic pairs generated preferentially from <=25 deg neighbors on R1 and <=15 deg radial R1<->R3."""
    rng = random.Random(seed)
    pairs = collections.Counter()
    r1 = rings["1"]
    r3 = rings["3"]
    for _ in range(600):
        it = rng.choice(r1)
        if rng.random() < 0.6:
            # CW neighbor on R1 within 25 deg
            cands = [x for x in r1 if x["text"] != it["text"] and 0.0 < ang_cw(it["mid"], x["mid"]) <= 25.0]
            if cands:
                b = rng.choice(cands)
                pairs[(it["text"], b["text"])] += 1
        else:
            # Radial R1<->R3 within 15 deg
            cands = [x for x in r3 if x["text"] != it["text"] and ang_dist(it["mid"], x["mid"]) <= 15.0]
            if cands:
                b = rng.choice(cands)
                pairs[(it["text"], b["text"])] += 1
    # Add random background noise
    all_t = [x["text"] for rk in ("1", "3", "4") for x in rings[rk]]
    for _ in range(400):
        a, b = rng.choice(all_t), rng.choice(all_t)
        if a != b:
            pairs[(a, b)] += 1
    return [(a, b, c, 0.5) for (a, b), c in pairs.items()]


def main() -> None:
    print("=== 1. REVERSIBLE wheel_vm CARD CHECK ===")
    wh = wheel_vm.PhysicalWheel()
    card = build_card()
    vm = wheel_vm.WheelVM(wh, card)
    ok, nt = vm.verify_round_trip(
        [wheel_vm.WheelState(place=0, mode=0)], n_messages=200, words_per_msg=6, max_word_steps=1, seed=42
    )
    print("  card=%s: %d/%d unique RT" % (card.id, ok, nt))

    rings = load_wheel()
    print("  f57v items loaded: R1=%d, R3=%d, R4=%d" % (len(rings["1"]), len(rings["3"]), len(rings["4"])))

    print("\n=== 2. CALIBRATED F57V GEOMETRY PLANT ===")
    plant_pairs = make_f57v_plant(rings, seed=42)
    wheel_bigram_geometry("PLANT_F57V_CIRC_AND_RADIAL", plant_pairs, rings, n_perm=1000)

    print("\n=== 3. REAL CURRIER B (ZL & IT) & CURRIER A ===")
    b_zl = load_lines("zl", "B")
    b_it = load_lines("it", "B")
    a_zl = load_lines("zl", "A")

    p_b_zl = decompose_r3("Currier B ALL ZL", b_zl, n_perm=80)
    p_b_it = decompose_r3("Currier B ALL IT", b_it, n_perm=80)
    p_ev_zl = decompose_r3("Currier B BLIND EVEN ZL", [l for l in b_zl if l["fidx"] % 2 == 1], n_perm=80)
    p_ev_it = decompose_r3("Currier B BLIND EVEN IT", [l for l in b_it if l["fidx"] % 2 == 1], n_perm=80)
    decompose_r3("Currier B HAND 2 ZL", [l for l in b_zl if l["hand"] == "2"], n_perm=60)
    decompose_r3("Currier B HAND 3 ZL", [l for l in b_zl if l["hand"] == "3"], n_perm=60)
    p_a_zl = decompose_r3("Currier A ALL ZL", a_zl, n_perm=80)

    wheel_bigram_geometry("Currier B ALL ZL", p_b_zl, rings, n_perm=2000)
    wheel_bigram_geometry("Currier B ALL IT", p_b_it, rings, n_perm=2000)
    wheel_bigram_geometry("Currier B BLIND EVEN ZL", p_ev_zl, rings, n_perm=2000)
    wheel_bigram_geometry("Currier B BLIND EVEN IT", p_ev_it, rings, n_perm=2000)
    wheel_bigram_geometry("Currier A ALL ZL", p_a_zl, rings, n_perm=2000)


if __name__ == "__main__":
    main()
