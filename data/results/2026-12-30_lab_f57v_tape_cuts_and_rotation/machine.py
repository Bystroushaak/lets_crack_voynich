#!/usr/bin/env python3
"""
Reverse-engineering `f57v` as a compact piece tape & rotating multi-ring disc (`data/f57v_wheel.json`):
  1. Per-character piece-packing density (NO circular type-count artifact):
     Given the EXACT same character budget as `f57v` (`R1`, `R3`, `R4`, `R1+R3`, `R1+R3+R4`),
     compare how much of `BLIND EVEN` Currier B's character bigrams, trigrams, prefixes, and
     suffixes are packed into `f57v` vs 200x contiguous passages of B prose (`ODD`) AND 200x
     character-budget-matched unique-word lists from B (`ODD`), plus `Currier A`, plus a
     calibrated greedy De Bruijn `PLANT_PACKED_TAPE`.
  2. Frankenstein / forbidden-seam anatomy of `f57v`:
     Find EVERY within-item character bigram on `f57v` that is rare/forbidden in Currier B
     (`count <= 5` out of ~100k B bigrams, e.g. `rk`, `dk`, `dd`, `ef`, `fc`, `oe`, `shk`...):
       (a) Does `f57v` carry significantly MORE B-forbidden seams per character than real B or A?
       (b) When you CUT every `f57v` item at its B-forbidden seams, do the resulting slices turn
           into attested/high-frequency Currier B words & morphemes?
       (c) Do the exact angular coordinates of these forbidden seams on `R1` and `R3` align with
           the `R2` unwritten marks/beaks (`v`, `@169;v`, `@170;`, `@171;`, `@172;`) or the 4 red
           marks (`vs`, `ar`, `yf`, `vo`) vs 2000x random within-word cuts and 360-deg R2 rotations?
  3. Free-rotation multi-ring reading (`R1`, `R3`, `R4` allowed to rotate freely relative to each other)
     + exact radial alignment under the 4 red marks + `R4` single-letter inventory vs B word edges.

Run from lab root:
  timeout --foreground -s KILL 90 python3 -u data/results/2026-12-30_lab_f57v_tape_cuts_and_rotation/machine.py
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


def build_card() -> wheel_vm.OperationCard:
    # Reversible 2-mode slice-from-tape card (r|kedam vs d|kedar)
    w0 = ("kedam", "kedar")
    w1 = ("okedy", "otedy")

    def step(wh: wheel_vm.PhysicalWheel, st: wheel_vm.WheelState, inp: int) -> tuple[str, wheel_vm.WheelState]:
        nm = 1 - st.mode
        w = w0[inp] if st.mode == 0 else w1[inp]
        return w, wheel_vm.WheelState(place=inp, mode=nm)

    return wheel_vm.OperationCard(
        id="f57v-tape-cuts-rotation",
        description="Reversible 2-mode card for f57v piece-tape packing and forbidden-seam cut tests.",
        n_inputs=2,
        step=step,
        max_steps_per_word=1,
    )


def ang_dist(a: float, b: float) -> float:
    d = abs(a - b) % 360.0
    return min(d, 360.0 - d)


def load_wheel_raw() -> dict:
    return json.loads((LAB_ROOT / "data" / "f57v_wheel.json").read_text())


def load_tokens(reading: str, language: str = "B") -> tuple[list[str], list[str], dict[str, list[str]]]:
    harness.attach_voynich_box()
    from box import sources  # type: ignore

    odd_toks: list[str] = []
    ev_toks: list[str] = []
    by_fol: dict[str, list[str]] = {}
    for fi, p in enumerate(sources.pages(reading, language=language, kind="P")):
        ft = []
        for para in p.paragraphs:
            for ln in para:
                for w in ln:
                    if not w.uncertain and w.written and "?" not in w.written:
                        ft.append(w.written)
        by_fol[p.name] = ft
        if fi % 2 == 0:
            odd_toks.extend(ft)
        else:
            ev_toks.extend(ft)
    return odd_toks, ev_toks, by_fol


def ngram_sets_from_items(items: list[str]) -> tuple[set[str], set[str], set[str], set[str], set[str]]:
    """Return (chars, bg_within, tg_within, pref2, suf2) strictly inside written items (no cross-space glue)."""
    cs = set()
    bg = set()
    tg = set()
    p2 = set()
    s2 = set()
    for w in items:
        for ch in w:
            cs.add(ch)
        if len(w) >= 2:
            p2.add(w[:2])
            s2.add(w[-2:])
        for i in range(len(w) - 1):
            bg.add(w[i:i + 2])
        for i in range(len(w) - 2):
            tg.add(w[i:i + 3])
    return cs, bg, tg, p2, s2


def eval_packing(items: list[str], ev_bg: collections.Counter, ev_tg: collections.Counter, ev_p2: collections.Counter, ev_s2: collections.Counter) -> dict[str, float]:
    cs, bg, tg, p2, s2 = ngram_sets_from_items(items)
    tot_bg = max(1, sum(ev_bg.values()))
    tot_tg = max(1, sum(ev_tg.values()))
    tot_p2 = max(1, sum(ev_p2.values()))
    tot_s2 = max(1, sum(ev_s2.values()))
    return {
        "n_chars": float(sum(len(w) for w in items)),
        "uniq_ch": float(len(cs)),
        "uniq_bg": float(len(bg)),
        "uniq_tg": float(len(tg)),
        "cov_bg": sum(ev_bg[g] for g in bg) / tot_bg,
        "cov_tg": sum(ev_tg[g] for g in tg) / tot_tg,
        "cov_p2": sum(ev_p2[g] for g in p2) / tot_p2,
        "cov_s2": sum(ev_s2[g] for g in s2) / tot_s2,
    }


def sample_by_char_budget(stream: list[str], char_budget: int, rng: random.Random, contiguous: bool) -> list[str]:
    if contiguous:
        start = rng.randint(0, max(0, len(stream) - 120))
        out = []
        tot = 0
        for i in range(start, len(stream)):
            w = stream[i]
            if tot + len(w) > char_budget and tot > 0:
                break
            out.append(w)
            tot += len(w)
        return out
    else:
        # Random unique words drawn from vocab up to exact char_budget
        out = []
        seen = set()
        tot = 0
        n = len(stream)
        for _ in range(500):
            w = stream[rng.randint(0, n - 1)]
            if w in seen:
                continue
            if tot + len(w) > char_budget and tot >= char_budget - 3:
                break
            if tot + len(w) <= char_budget + 2:
                out.append(w)
                seen.add(w)
                tot += len(w)
            if tot >= char_budget:
                break
        return out


def make_packed_plant(ev_tg: collections.Counter, char_budget: int, seed: int = 42) -> list[str]:
    """Greedy De Bruijn-like packed tape of ~6-char pseudowords maximizing unique frequent B trigrams."""
    top_tgs = [tg for tg, _ in ev_tg.most_common(300)]
    used = set()
    items = []
    tot = 0
    while tot < char_budget - 2:
        # Pick highest-frequency unused trigram as seed, extend greedily by overlap
        seed_tg = next((t for t in top_tgs if t not in used), None)
        if not seed_tg:
            break
        s = seed_tg
        used.add(seed_tg)
        while len(s) < 6 and tot + len(s) < char_budget:
            nxt = next((t for t in top_tgs if t not in used and t[:2] == s[-2:]), None)
            if not nxt:
                break
            s += nxt[2]
            used.add(nxt)
        items.append(s)
        tot += len(s)
    return items


def main() -> None:
    print("=== 1. REVERSIBLE wheel_vm CARD CHECK ===")
    wh = wheel_vm.PhysicalWheel()
    card = build_card()
    vm = wheel_vm.WheelVM(wh, card)
    ok, nt = vm.verify_round_trip(
        [wheel_vm.WheelState(place=0, mode=0)], n_messages=200, words_per_msg=6, max_word_steps=1, seed=42
    )
    print("  card=%s: %d/%d unique RT" % (card.id, ok, nt))

    wdata = load_wheel_raw()
    odd_b_zl, ev_b_zl, by_fol_zl = load_tokens("zl", "B")
    odd_b_it, ev_b_it, _ = load_tokens("it", "B")
    odd_a_zl, ev_a_zl, _ = load_tokens("zl", "A")
    all_b_zl = odd_b_zl + ev_b_zl
    all_b_it = odd_b_it + ev_b_it
    all_a_zl = odd_a_zl + ev_a_zl

    # Build BLIND EVEN target ngram distributions (ZL)
    ev_bg = collections.Counter(w[i:i + 2] for w in ev_b_zl for i in range(len(w) - 1))
    ev_tg = collections.Counter(w[i:i + 3] for w in ev_b_zl for i in range(len(w) - 2))
    ev_p2 = collections.Counter(w[:2] for w in ev_b_zl if len(w) >= 2)
    ev_s2 = collections.Counter(w[-2:] for w in ev_b_zl if len(w) >= 2)

    # Extract written items per ring from f57v
    ring_items: dict[str, list[dict]] = {}
    for rk in ("1", "3", "4"):
        ring_items[rk] = [
            it for it in wdata["rings"][rk]
            if "@" not in it["text"] and it["text"] not in ("v", "vs", "vo")
        ]
    r1_txt = [x["text"] for x in ring_items["1"]]
    r3_txt = [x["text"] for x in ring_items["3"]]
    r4_txt = [x["text"] for x in ring_items["4"]]
    r134_txt = r1_txt + r3_txt + r4_txt
    r13_txt = r1_txt + r3_txt
    r134_words = [x["text"] for rk in ("1", "3", "4") for x in ring_items[rk] if x["kind"] == "word"]

    print("\n=== 2. PER-CHARACTER PIECE-PACKING DENSITY (EXACT SAME CHAR BUDGET) ===")
    budget_all = sum(len(w) for w in r134_txt)
    budget_w = sum(len(w) for w in r134_words)
    print("  f57v written char budgets: R1=%d, R3=%d, R4=%d | R1+R3=%d | R1+R3+R4=%d | WORDS_ONLY=%d" % (
        sum(len(w) for w in r1_txt), sum(len(w) for w in r3_txt), sum(len(w) for w in r4_txt),
        sum(len(w) for w in r13_txt), budget_all, budget_w
    ))

    # Calibrated De Bruijn packed plant on exact same char budget
    plant_items = make_packed_plant(ev_tg, budget_all)
    odd_uniq_b = sorted(set(odd_b_zl))
    odd_uniq_a = sorted(set(odd_a_zl))
    rng = random.Random(42)

    for label, target_items, budget in (
        ("PLANT_PACKED_TAPE", plant_items, budget_all),
        ("f57v R1+R3+R4 (all written)", r134_txt, budget_all),
        ("f57v R1+R3 (outer+mid)", r13_txt, sum(len(w) for w in r13_txt)),
        ("f57v WORDS_ONLY (55 words)", r134_words, budget_w),
    ):
        obs = eval_packing(target_items, ev_bg, ev_tg, ev_p2, ev_s2)
        print("\n  [%s | chars=%d items=%d]:" % (label, int(obs["n_chars"]), len(target_items)))
        print("    OBS: uniq_ch=%2d | uniq_bg=%3d (cov=%.3f) | uniq_tg=%3d (cov=%.3f) | p2_cov=%.3f | s2_cov=%.3f" % (
            obs["uniq_ch"], obs["uniq_bg"], obs["cov_bg"], obs["uniq_tg"], obs["cov_tg"], obs["cov_p2"], obs["cov_s2"]
        ))
        for cname, stream, contig in (
            ("CONTIG B PROSE (200x)", odd_b_zl, True),
            ("UNIQ B WORDS   (200x)", odd_uniq_b, False),
            ("CONTIG A PROSE (200x)", odd_a_zl, True),
            ("UNIQ A WORDS   (200x)", odd_uniq_a, False),
        ):
            res_list = [eval_packing(sample_by_char_budget(stream, budget, rng, contig), ev_bg, ev_tg, ev_p2, ev_s2) for _ in range(200)]
            parts = []
            for k in ("uniq_bg", "cov_bg", "uniq_tg", "cov_tg", "cov_p2", "cov_s2"):
                mean_v = sum(r[k] for r in res_list) / 200.0
                p_hi = sum(1 for r in res_list if r[k] >= obs[k] - 1e-12)
                if k.startswith("uniq"):
                    parts.append("%s=%.1f(p=%d)" % (k, mean_v, p_hi))
                else:
                    parts.append("%s=%.3f(p=%d)" % (k, mean_v, p_hi))
            print("    vs %-22s: %s" % (cname, " | ".join(parts)))

    # =========================================================================
    # SECTION 3: FRANKENSTEIN / FORBIDDEN-SEAM ANATOMY & R2 BEAK ALIGNMENT
    # =========================================================================
    print("\n=== 3. FORBIDDEN-SEAM ('FRANKENSTEIN') ANATOMY OF f57v vs CURRIER B & A ===")
    b_bg_zl = collections.Counter(w[i:i + 2] for w in all_b_zl for i in range(len(w) - 1))
    b_bg_it = collections.Counter(w[i:i + 2] for w in all_b_it for i in range(len(w) - 1))
    a_bg_zl = collections.Counter(w[i:i + 2] for w in all_a_zl for i in range(len(w) - 1))
    b_vocab_zl = collections.Counter(all_b_zl)
    a_vocab_zl = collections.Counter(all_a_zl)
    tot_b_bg = sum(b_bg_zl.values())
    tot_a_bg = sum(a_bg_zl.values())

    # Rate of B-rare bigrams (`count_in_B_ZL <= 10`, i.e. < 0.01%) on f57v vs B prose & A prose
    def rare_bg_rate(items: list[str], ref_bg: collections.Counter, thresh: int = 10) -> tuple[int, int]:
        rare = tot = 0
        for w in items:
            for i in range(len(w) - 1):
                tot += 1
                if ref_bg[w[i:i + 2]] <= thresh:
                    rare += 1
        return rare, tot

    r_f57, t_f57 = rare_bg_rate(r134_txt, b_bg_zl, 10)
    r_b_ev, t_b_ev = rare_bg_rate(ev_b_zl, collections.Counter(w[i:i + 2] for w in odd_b_zl for i in range(len(w) - 1)), 5)
    r_a, t_a = rare_bg_rate(all_a_zl, b_bg_zl, 10)
    # Also check how many of f57v's 55 words are completely absent from B AND absent from A!
    in_b = sum(1 for w in r134_words if b_vocab_zl[w] > 0)
    in_a = sum(1 for w in r134_words if a_vocab_zl[w] > 0)
    in_either = sum(1 for w in r134_words if b_vocab_zl[w] > 0 or a_vocab_zl[w] > 0)
    print("  Rare/forbidden within-word bigrams (<=10x in all %d B bigrams):" % tot_b_bg)
    print("    f57v (R1+R3+R4): %2d/%3d (%.2f%%) | Currier B EVEN (vs ODD<=5): %d/%d (%.2f%%) | Currier A: %d/%d (%.2f%%)" % (
        r_f57, t_f57, 100 * r_f57 / max(1, t_f57),
        r_b_ev, t_b_ev, 100 * r_b_ev / max(1, t_b_ev),
        r_a, t_a, 100 * r_a / max(1, t_a),
    ))
    print("  f57v 55 words attested in: B=%d/55 (%.1f%%), A=%d/55 (%.1f%%), B_or_A=%d/55 (%.1f%%)" % (
        in_b, 100 * in_b / 55, in_a, 100 * in_a / 55, in_either, 100 * in_either / 55
    ))

    # Dump EVERY rare/forbidden seam on f57v and what slices remain when cut there!
    print("\n  [EVERY B-RARE/FORBIDDEN SEAM (<=20x in B ZL) INSIDE f57v ITEMS & ITS CUT SLICES]:")
    cut_angles_r13: list[tuple[str, str, int, float]] = []
    all_internal_angles_r13: list[tuple[str, str, int, float]] = []
    for rk in ("1", "3", "4"):
        for it in ring_items[rk]:
            w = it["text"]
            n = len(w)
            if n < 2:
                continue
            s_deg = float(it["start"])
            e_deg = float(it["end"])
            arc = (e_deg - s_deg) % 360.0
            for i in range(n - 1):
                bg = w[i:i + 2]
                c_zl = b_bg_zl[bg]
                c_it = b_bg_it[bg]
                c_a = a_bg_zl[bg]
                # Interpolated angular coordinate of the cut between char i and i+1
                cut_deg = (s_deg + arc * ((i + 1) / n)) % 360.0
                if rk in ("1", "3"):
                    all_internal_angles_r13.append((rk, w, i + 1, cut_deg))
                if c_zl <= 20:
                    left, right = w[:i + 1], w[i + 1:]
                    lb, rb = b_vocab_zl[left], b_vocab_zl[right]
                    la, ra = a_vocab_zl[left], a_vocab_zl[right]
                    # Check if right or left is a high-freq B suffix/prefix/substring
                    r_sub = sum(cnt for wd, cnt in b_vocab_zl.items() if wd.endswith(right))
                    print("    R%s %-10s @%5.1fd : cut `%s|%s` (bg=`%s` B_ZL=%2d B_IT=%2d A=%2d) -> L_in_B=%4d R_in_B=%4d (R_suf_B=%5d) | L_A=%3d R_A=%3d" % (
                        rk, w, cut_deg, left, right, bg, c_zl, c_it, c_a, lb, rb, r_sub, la, ra
                    ))
                    if rk in ("1", "3") and c_zl <= 10:
                        cut_angles_r13.append((rk, w, i + 1, cut_deg))

    # Test angular alignment of forbidden cuts on R1/R3 against R2 unwritten marks & red marks!
    r2_unwritten = [float(x["mid"]) for x in wdata["unwritten_marks_and_signs"] if x["ring"] == 2]
    r2_v_only = [float(x["mid"]) for x in wdata["unwritten_marks_and_signs"] if x["ring"] == 2 and x["text"] == "v"]
    red_mids = [float(x["mid"]) for x in wdata["red_items"]]
    q_mids = [float(x) for x in wdata["quarters_deg"]]

    print("\n  [ALIGNMENT OF %d B-FORBIDDEN CUTS ON R1+R3 vs R2 UNWRITTEN BEAKS / RED MARKS / QUARTERS]:" % len(cut_angles_r13))
    if cut_angles_r13:
        for tname, targets in (
            ("R2 ALL UNWRITTEN (20)", r2_unwritten),
            ("R2 `v` BEAKS ONLY (4)", r2_v_only),
            ("RED MARKS (4)", red_mids),
            ("QUARTER BOUNDS (4)", q_mids),
        ):
            def mean_min_d(angles: list[float], rot: float = 0.0) -> float:
                return sum(min(ang_dist(a, (t + rot) % 360.0) for t in targets) for a in angles) / len(angles)

            obs_angs = [x[3] for x in cut_angles_r13]
            obs_d = mean_min_d(obs_angs, 0.0)
            # 1) 360-deg rigid rotation of targets
            rot_lo = sum(1 for deg in range(360) if mean_min_d(obs_angs, float(deg)) <= obs_d + 1e-12)
            # 2) 2000x random subset of same size from all internal bigram positions on R1+R3
            pool = [x[3] for x in all_internal_angles_r13]
            perm_lo = 0
            k = len(obs_angs)
            for _ in range(2000):
                samp = rng.sample(pool, k)
                if mean_min_d(samp, 0.0) <= obs_d + 1e-12:
                    perm_lo += 1
            print("    %-22s: mean_dist=%5.2f deg | 360-rot p_lo=%3d/360 | 2000x cut-perm p_lo=%4d/2000" % (
                tname, obs_d, rot_lo, perm_lo
            ))

    # =========================================================================
    # SECTION 4: RED MARKS RADIAL DUMP & R4 SINGLE-LETTER INVENTORY vs B EDGES
    # =========================================================================
    print("\n=== 4. WHAT SITS RADIALLY UNDER THE 4 RED MARKS & R4 SINGLE-LETTER INVENTORY ===")
    for rm in wdata["red_items"]:
        ang = float(rm["mid"])
        near = []
        for rk in ("1", "2", "3", "4"):
            best = min(wdata["rings"][rk], key=lambda x: ang_dist(float(x["mid"]), ang))
            near.append("R%s:%s(%.1fd)" % (rk, best["text"], ang_dist(float(best["mid"]), ang)))
        print("  RED R%d `%s` @%5.1fd -> %s" % (rm["ring"], rm["text"], ang, " | ".join(near)))

    r4_singles = collections.Counter(x["text"] for x in ring_items["4"] if len(x["text"]) == 1)
    r1_singles = collections.Counter(x["text"] for x in ring_items["1"] if len(x["text"]) == 1)
    r3_singles = collections.Counter(x["text"] for x in ring_items["3"] if len(x["text"]) == 1)
    b_first1 = collections.Counter(w[0] for w in all_b_zl)
    b_last1 = collections.Counter(w[-1] for w in all_b_zl)
    b_all1 = collections.Counter(ch for w in all_b_zl for ch in w)
    print("\n  Single-char marks on f57v:")
    print("    R4 (%d): %s" % (sum(r4_singles.values()), dict(r4_singles.most_common())))
    print("    R1 (%d): %s" % (sum(r1_singles.values()), dict(r1_singles.most_common())))
    print("    R3 (%d): %s" % (sum(r3_singles.values()), dict(r3_singles.most_common())))
    r4_set = set(r4_singles.keys())
    print("  R4 single-letter set (%d unique: %s) covers:" % (len(r4_set), "".join(sorted(r4_set))))
    print("    B_ZL word-FINAL chars: %.1f%% | B_ZL word-INITIAL chars: %.1f%% | B_ZL ALL chars: %.1f%%" % (
        100 * sum(b_last1[c] for c in r4_set) / sum(b_last1.values()),
        100 * sum(b_first1[c] for c in r4_set) / sum(b_first1.values()),
        100 * sum(b_all1[c] for c in r4_set) / sum(b_all1.values()),
    ))
    missing_final = [(c, b_last1[c]) for c, _ in b_last1.most_common(12) if c not in r4_set]
    missing_init = [(c, b_first1[c]) for c, _ in b_first1.most_common(12) if c not in r4_set]
    print("    Top B FINAL chars MISSING from R4: %s" % missing_final[:6])
    print("    Top B INITIAL chars MISSING from R4: %s" % missing_init[:6])

    # =========================================================================
    # SECTION 5: FREE-ROTATION 3-RING RADIAL COMPOSITION (R1 + R3 + R4)
    # =========================================================================
    print("\n=== 5. FREE-ROTATION RADIAL 3-RING COMPOSITION (R1, R3, R4 ROTATING FREELY) ===")
    # If rings R1, R3, R4 rotate freely relative to each other, ANY item on R1 can align with ANY
    # item on R3 and ANY item on R4. Test TWO concrete piece-copying rules per ring:
    #   Rule A (prefix/suffix/whole): take a prefix (len 1..3) or whole item from each ring in order R1->R3->R4 (or R4->R3->R1)
    #   Rule B (2-ring + 1-char): take a 1..3-char prefix from R1, a 1..3-char substring from R3, and a single char from R4
    # Compare REAL f57v rings vs 100x character-frequency-matched scrambled rings (destroying real f57v bigrams)!
    r1_p = {w[:L] for w in r1_txt for L in (1, 2, 3) if L <= len(w)} | set(r1_txt)
    r3_m = {w[i:i + L] for w in r3_txt for L in (1, 2, 3) for i in range(len(w) - L + 1)}
    r4_t = {w[-L:] for w in r4_txt for L in (1, 2, 3) if L <= len(w)} | set(r4_txt)

    def radial_3ring_cover(target_words: list[str], p1: set[str], p3: set[str], p4: set[str]) -> tuple[float, float]:
        """Fraction writable as (a + b + c) with a in p1, b in p3, c in p4 (optional empty on 1 ring)."""
        p1e = p1 | {""}
        p3e = p3 | {""}
        p4e = p4 | {""}
        hit_tok = 0
        # Evaluate on unique types cached
        cache: dict[str, int] = {}
        for w in target_words:
            ways = cache.get(w)
            if ways is None:
                n = len(w)
                ways = 0
                for i in range(0, min(n, 4) + 1):
                    if w[:i] not in p1e:
                        continue
                    for j in range(i, min(n, i + 4) + 1):
                        if w[i:j] in p3e and w[j:] in p4e:
                            ways += 1
                cache[w] = ways
            if ways > 0:
                hit_tok += 1
        uniq_ways = sum(1 for v in cache.values() if v == 1)
        return hit_tok / max(1, len(target_words)), uniq_ways / max(1, len(cache))

    f66_85 = by_fol_zl.get("f66r", []) + by_fol_zl.get("f85r1", [])
    cov_cl, uniq_cl = radial_3ring_cover(f66_85, r1_p, r3_m, r4_t)
    cov_ev, uniq_ev = radial_3ring_cover(ev_b_zl, r1_p, r3_m, r4_t)

    # Compare vs 60x char-shuffled f57v rings (exact same characters & item lengths, shuffled across items inside each ring!)
    sh_cl = []
    sh_ev = []
    for _ in range(60):
        def shuf_ring(txts: list[str]) -> list[str]:
            chars = list("".join(txts))
            rng.shuffle(chars)
            out = []
            pos = 0
            for w in txts:
                out.append("".join(chars[pos:pos + len(w)]))
                pos += len(w)
            return out
        s1 = shuf_ring(r1_txt)
        s3 = shuf_ring(r3_txt)
        s4 = shuf_ring(r4_txt)
        sp1 = {w[:L] for w in s1 for L in (1, 2, 3) if L <= len(w)} | set(s1)
        sp3 = {w[i:i + L] for w in s3 for L in (1, 2, 3) for i in range(len(w) - L + 1)}
        sp4 = {w[-L:] for w in s4 for L in (1, 2, 3) if L <= len(w)} | set(s4)
        sh_cl.append(radial_3ring_cover(f66_85, sp1, sp3, sp4)[0])
        sh_ev.append(radial_3ring_cover(ev_b_zl, sp1, sp3, sp4)[0])

    print("  Free-rotation R1(pref1-3) + R3(sub1-3) + R4(suf1-3) [sizes: %d x %d x %d]:" % (len(r1_p), len(r3_m), len(r4_t)))
    print("    f66r+f85r1 (n=%3d): cov=%.3f (uniq_type=%.3f) vs char-shuf_f57v=%.3f (p_hi=%2d/60)" % (
        len(f66_85), cov_cl, uniq_cl, sum(sh_cl) / 60.0, sum(1 for x in sh_cl if x >= cov_cl - 1e-12)
    ))
    print("    BLIND EVEN (n=%d): cov=%.3f (uniq_type=%.3f) vs char-shuf_f57v=%.3f (p_hi=%2d/60)" % (
        len(ev_b_zl), cov_ev, uniq_ev, sum(sh_ev) / 60.0, sum(1 for x in sh_ev if x >= cov_ev - 1e-12)
    ))


if __name__ == "__main__":
    main()
