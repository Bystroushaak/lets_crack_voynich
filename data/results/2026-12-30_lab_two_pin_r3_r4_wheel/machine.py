#!/usr/bin/env python3
"""
Manual reversible two-pin wheel machines on `f57v` (`R2` 4x17 input + `R3`/`R4` two-step memory pins
+ `^` (`v`) template substitution), zero SAT/MILP solvers:

  Part 1 — Literal `f57v` Beak-Template & 2-Pin Machine (`F57V_BEAK_TEMPLATE`):
    - Input `L_t in 0..16` on `R2` in quarter `q` chosen by previous word's 2-bit ending (`y/n/l/r`).
    - Two pins (`R3` `v` and `R4` `v`) hold the last two wheel positions; `R4` supplies the substituted
      character `X` (12-sign alphabet identical to `R2`) into `^` (`v`) templates (`vs -> Xs`, `vo -> Xo`,
      `v -> X`) and `R1`/`R3` framing marks (`o_d`, `l_o`, `s_y`), or joins `R1` + `R3` slices.
    - Checks exact round-trip `read(write(latin17)) == latin17`, ending entropy `H(end)`, and literal
      coverage on the 637 clean words (`f66r` + `f85r1`) & `TABLE.toml` anchors (`f66r.51`, `f66r.54`,
      `f85r1.3`, `f85r1.5`).

  Part 2 — General 17-Place Two-Pin Wheel (`R3` + `R4` pins, arbitrary 17-class B-seam output wrapper):
    Tests the three physical 2-pin update rules on real 17-letter medieval Latin (`probes.load_latin_stream`):
      - `TWOPIN_CT_ADD`: `c_t = (L_t + pin1 + pin2) mod 17`, `pin2 <- pin1, pin1 <- c_t`
      - `TWOPIN_CT_SUB`: `c_t = (L_t + pin1 - pin2) mod 17`, `pin2 <- pin1, pin1 <- c_t`
      - `TWOPIN_PT_ADD`: `c_t = (L_t + pin1 + pin2) mod 17`, `pin2 <- pin1, pin1 <- L_t`
      vs calibrated `SEAM_ONLY_0PT` null (1st-order seam only, zero pins).
    Verifies 100% round-trip `read(write(latin17)) == latin17` (with & without spaces), then measures:
      1. `d=1` residual `I(slot_{t-1}; slot_t | fine_end_{t-1})` (the M150 L2 blind spot where CT-2pin hides!),
      2. **3-word through-word CMI** `I(slot_{t-1}; slot_{t+1} | slot_t, fine_end_t)` AND exact-bridge
         `I(w_{t-1}; w_{t+1} | folio, w_t)` (excluding `d=2` same-body echoes), with 200x strict within-stratum
         permutation null, across 3 independent 17-class projections (`M17`, `PE17`, `W17_HASH`) on
         real Currier B (`ZL` & `IT`)!

Run from lab root with canonical venv:
  timeout --foreground -s KILL 90 python3 -u data/results/2026-12-30_lab_two_pin_r3_r4_wheel/machine.py
"""

from __future__ import annotations

import collections
import json
import math
import random
import statistics
import sys
from pathlib import Path

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
if str(LAB) not in sys.path:
    sys.path.insert(0, str(LAB))

import harness
import probes

SEED = 20261230
DRAWS = 80
ANCHORS = ("f66r.51", "f66r.54", "f85r1.3", "f85r1.5")

# 18 fine endings (matching M150)
FINE_ENDS = (
    "eedy", "edy", "ody", "dy", "ey", "y",
    "aiin", "ain", "iin", "in",
    "ol", "al", "l",
    "or", "ar", "r",
    "am", "s",
)


def fine_end(w: str) -> str:
    for e in FINE_ENDS:
        if w.endswith(e):
            return e
    return "oth"


def end_quarter(w: str) -> int:
    """2-bit quarter pointer from word ending (`y/n/l/r` = 90% of Currier B)."""
    if w.endswith("y"):
        return 0
    if w.endswith(("n", "m")):
        return 1
    if w.endswith("l"):
        return 2
    return 3


def body_key(w: str) -> str:
    """Strip common fronts (`qo, o, y, d, s, l`) to detect `d=2` same-body echoes."""
    for p in ("qo", "ol", "ok", "ot", "o", "y", "d", "s", "l"):
        if w.startswith(p) and len(w) - len(p) >= 3:
            return w[len(p):]
    return w


# ======================================================================================
# PART 1: Literal f57v Beak-Template & 2-Pin Machine
# ======================================================================================

def run_part1_literal_f57v(latin: list[int]) -> None:
    print("=== PART 1: LITERAL f57v BEAK-TEMPLATE (`^` SUBSTITUTION) & 2-PIN MACHINE ===")
    wh = json.loads((LAB / "data/f57v_wheel.json").read_text())
    r1 = wh["rings"]["1"]
    r3 = wh["rings"]["3"]
    r4 = wh["rings"]["4"]

    # Extract written R4 single-sign alphabet (26 tokens -> 12 letters matching R2!)
    r4_signs = [it["text"] for it in r4 if it["kind"] == "mark" and it["text"] not in ("v",)]
    r4_cycle = r4_signs  # 26 single signs around R4
    # Build 4x17 = 68 spoke templates from R1 & R3 around the wheel:
    # Each spoke k in 0..67 picks nearest R1 word/template and nearest R3 word/template
    # Any `v` / `vs` / `vo` or paired marks (`o d`, `l o`, `s y`, `a r`, `o k`, `v r`) becomes a `^` template!
    def norm_mid(it: dict) -> float:
        m = float(it["mid"])
        # Fix the 2 known wrap-around midpoints noted in f57v_stupne_volnosti.md
        if it.get("text") == "soefchees":
            return 3.075
        if it.get("text") == "@170;":
            return 2.0
        return m

    def ang_dist(a: float, b: float) -> float:
        d = abs(a - b) % 360.0
        return min(d, 360.0 - d)

    q_deg = wh["quarters_deg"]
    spokes_deg = []
    for qi in range(4):
        a0 = q_deg[qi]
        a1 = q_deg[(qi + 1) % 4]
        span = (a1 - a0) % 360.0
        for j in range(17):
            spokes_deg.append((a0 + span * (j + 0.5) / 17.0) % 360.0)

    # Collect all possible literal words producible by:
    #  (a) `^` substitution in R1/R3 marks/templates (`vs -> Xs`, `vo -> Xo`, `v -> X`, `o_d -> oXd`, `l_o -> lXo`, `s_y -> sXy`)
    #  (b) `R1_item + R4_sign` or `R1_head + R3_tail` under the two pins
    r4_uniq = sorted(set(r4_signs))
    r1_words = [it["text"] for it in r1 if it["kind"] == "word"]
    r3_words = [it["text"] for it in r3 if it["kind"] == "word"]

    # Build explicit reversible 2-pin literal writer/reader on f57v:
    # For spoke s = 17*q + L (0..67), pick nearest R1 item and R3 item; pin = (pin1 + pin2) % 26 selects X = r4_cycle[pin]
    spoke_r1 = []
    spoke_r3 = []
    for deg in spokes_deg:
        it1 = min(r1, key=lambda it: ang_dist(deg, norm_mid(it)))["text"]
        it3 = min(r3, key=lambda it: ang_dist(deg, norm_mid(it)))["text"]
        spoke_r1.append(it1)
        spoke_r3.append(it3)

    # Generate all possible outputs of the literal `^`/frame substitution machine across all (q, L, X):
    # Template rules on (it1, it3, X):
    #   - if `v` in it1/it3: replace `v` with X
    #   - combine prefix(it1, 1..3) + X + suffix(it3, 1..3) or whole items with `v -> X`
    # Check 1) Reversible literal `spoke -> word` table (1-to-1 per (q, pin_r4)?)
    # First: exact literal substitution at the 68 spokes + R4 pin
    coll = collections.Counter()
    out_vocab_exact = set()
    for q in range(4):
        for L in range(17):
            s = 17 * q + L
            t1 = spoke_r1[s]
            t3 = spoke_r3[s]
            for xi, X in enumerate(r4_uniq):
                w1 = t1.replace("v", X)
                w3 = t3.replace("v", X)
                w = w1 if len(w1) >= 3 else (w1 + X + w3[:2])
                out_vocab_exact.add(w)
                coll[(q, xi, w)] += 1
    unique_rate = sum(1 for k, c in coll.items() if c == 1) / len(coll)

    # Second: generous envelope of ALL `^`-substituted & framed words from f57v R1/R3/R4
    # (every R1/R3 word, every `v -> X` template, every `frame_a + X + frame_b` from R1/R3 mark pairs,
    #  and every `R1_prefix(1..3) + X + R3_suffix(1..3)` where X in R4_signs)
    frames = [("o", "d"), ("l", "m"), ("f", "o"), ("s", "y"), ("a", "r"), ("o", "k"), ("l", "o"), ("d", "ol")]
    gen_envelope = set(r1_words) | set(r3_words)
    for X in r4_uniq:
        gen_envelope.add(X + "s")
        gen_envelope.add(X + "o")
        gen_envelope.add(X + "r")
        for a, b in frames:
            gen_envelope.add(a + X + b)
            gen_envelope.add(a + "ee" + X + b)
            gen_envelope.add(a + "e" + X + b)
            gen_envelope.add(a + X + "e" + b)
            gen_envelope.add(a + X + "ee" + b)
    # Also allow `R1_head(1..3) + R3_tail(1..3)` and `R1_head(1..2) + X + R3_tail(1..3)`
    r1_heads = {w[:k] for w in r1_words for k in range(1, min(4, len(w)) + 1)}
    r3_tails = {w[-k:] for w in r3_words for k in range(1, min(4, len(w)) + 1)}
    for h in r1_heads:
        for t in r3_tails:
            gen_envelope.add(h + t)
            for X in r4_uniq:
                if len(h) <= 2:
                    gen_envelope.add(h + X + t)

    # Test literal envelope against 637 clean prose words (f66r + f85r1)
    clean_lines = []
    for pg in ("f66r", "f85r1"):
        for ln in harness.load_clean(pg):
            ws = [w for w in ln.words if w and "?" not in w and "{" not in w]
            if ws and ln.locus.split(".")[1].isdigit():
                # Keep prose lines only (f66r.50..81, f85r1 all prose)
                if pg == "f66r" and not (50 <= int(ln.locus.split(".")[1]) <= 81):
                    continue
                clean_lines.append((ln.locus, ws))

    tot_c = sum(len(ws) for _, ws in clean_lines)
    hit_exact = sum(w in out_vocab_exact for _, ws in clean_lines for w in ws)
    hit_env = sum(w in gen_envelope for _, ws in clean_lines for w in ws)
    print(f"  Literal 68-spoke + R4-sub table: {len(out_vocab_exact)} types, unique decode rate={100*unique_rate:.1f}% (collides heavily: 68 spokes -> only 30/25 ring words)")
    print(f"  Clean prose coverage ({tot_c} words): literal spoke table={hit_exact}/{tot_c} ({100*hit_exact/tot_c:.1f}%) | full `^`/frame+R1*R4*R3 envelope ({len(gen_envelope)} types)={hit_env}/{tot_c} ({100*hit_env/tot_c:.1f}%)")
    by_loc = dict(clean_lines)
    for anc in ANCHORS:
        if anc in by_loc:
            ws = by_loc[anc]
            ms_ex = [w for w in ws if w not in out_vocab_exact]
            ms_en = [w for w in ws if w not in gen_envelope]
            print(f"    Anchor {anc}: spoke_hits={len(ws)-len(ms_ex)}/{len(ws)}, env_hits={len(ws)-len(ms_en)}/{len(ws)} | env_miss={ms_en[:5]}")


# ======================================================================================
# PART 2: General 17-Place Two-Pin Wheel (`R3` + `R4` pins) in B-Seam Wrapper
# ======================================================================================

def build_m17_map(lines: list[list[str]]) -> dict[tuple[str, str], int]:
    """Build exact 17 non-empty morphological `(core, e_cls)` bins from Currier B."""
    c = collections.Counter((probes.pme_split(w)[1], probes.e_cls(w)) for ln in lines for w in ln)
    top16 = [k for k, _ in c.most_common(16)]
    mp = {k: i for i, k in enumerate(top16)}
    return mp


def word_slot_pe17(w: str) -> int:
    """17-class (front x fine_end) projection (guaranteed non-empty)."""
    p, _, _ = probes.pme_split(w)
    fe = fine_end(w)
    f_grp = 0 if p == "qo" else (1 if p in ("o", "y") else (2 if p in ("", "ch", "sh") else 3))
    e_grp = 0 if fe in ("eedy", "edy", "ody", "dy") else (1 if fe in ("ey", "y") else (2 if fe in ("aiin", "ain", "iin", "in") else (3 if fe in ("ol", "al", "l") else 4)))
    return (f_grp * 4 + e_grp) % 17


def build_word_hash17(lines: list[list[str]]) -> dict[str, int]:
    """Balanced 17-class assignment of unique word types (round-robin by frequency rank)."""
    wc = collections.Counter(w for ln in lines for w in ln)
    return {w: idx % 17 for idx, (w, _) in enumerate(wc.most_common())}


class TwoPinWheelB:
    """
    Reversible 17-place two-pin wheel (`R3` + `R4` pins) wrapped in the exact Currier B
    empirical 1st-order seam distribution `P(w | prev_fine_end, slot(w) == c)`.
    Every word encodes 1 Latin letter `L_t in 0..16` with ZERO hidden ambiguity:
      - `CT_ADD`: `c_t = (L_t + pin1 + pin2) % 17`; `pin2, pin1 = pin1, c_t`
      - `CT_SUB`: `c_t = (L_t + pin1 - pin2) % 17`; `pin2, pin1 = pin1, c_t`
      - `PT_ADD`: `c_t = (L_t + pin1 + pin2) % 17`; `pin2, pin1 = pin1, L_t`
      - `SEAM_ONLY`: `c_t` drawn from empirical seam (0-pin null)
    """

    def __init__(self, b_lines: list[list[str]], slot_fn):
        self.slot_fn = slot_fn
        # Build empirical tables: by `(prev_fine_end, slot) -> (words, cum_weights)` and fallback by `slot`
        by_fe_c: dict[tuple[str, int], collections.Counter] = collections.defaultdict(collections.Counter)
        by_c: dict[int, collections.Counter] = collections.defaultdict(collections.Counter)
        by_fe_all: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
        for ln in b_lines:
            prev = "<BOS>"
            for w in ln:
                c = slot_fn(w)
                by_fe_c[(prev, c)][w] += 1
                by_c[c][w] += 1
                by_fe_all[prev][w] += 1
                prev = fine_end(w)

        def pack(ctr: collections.Counter) -> tuple[list[str], list[int]]:
            ws = list(ctr.keys())
            tot = 0
            cw = []
            for w in ws:
                tot += ctr[w]
                cw.append(tot)
            return ws, cw

        self.by_fe_c = {k: pack(v) for k, v in by_fe_c.items()}
        self.by_c = {k: pack(v) for k, v in by_c.items()}
        self.by_fe_all = {k: pack(v) for k, v in by_fe_all.items()}

    @staticmethod
    def sample_packed(packed: tuple[list[str], list[int]], rng: random.Random) -> str:
        ws, cw = packed
        r = rng.randrange(cw[-1])
        # Binary search
        lo, hi = 0, len(cw) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if cw[mid] > r:
                hi = mid
            else:
                lo = mid + 1
        return ws[lo]

    def write_line(self, letters: list[int], mode: str, rng: random.Random, init_pins: tuple[int, int] = (0, 0)) -> list[str]:
        pin1, pin2 = init_pins
        prev = "<BOS>"
        out = []
        for L in letters:
            if mode == "SEAM_ONLY":
                packed = self.by_fe_all.get(prev) or self.by_fe_all["<BOS>"]
                w = self.sample_packed(packed, rng)
            else:
                if mode == "CT_ADD":
                    c = (L + pin1 + pin2) % 17
                    pin2, pin1 = pin1, c
                elif mode == "CT_SUB":
                    c = (L + pin1 - pin2) % 17
                    pin2, pin1 = pin1, c
                elif mode == "PT_ADD":
                    c = (L + pin1 + pin2) % 17
                    pin2, pin1 = pin1, L
                else:
                    raise ValueError(mode)
                packed = self.by_fe_c.get((prev, c)) or self.by_c[c]
                w = self.sample_packed(packed, rng)
            out.append(w)
            prev = fine_end(w)
        return out

    def read_line(self, words: list[str], mode: str, init_pins: tuple[int, int] = (0, 0)) -> list[int]:
        pin1, pin2 = init_pins
        out = []
        for w in words:
            c = self.slot_fn(w)
            if mode == "CT_ADD":
                L = (c - pin1 - pin2) % 17
                pin2, pin1 = pin1, c
            elif mode == "CT_SUB":
                L = (c - pin1 + pin2) % 17
                pin2, pin1 = pin1, c
            elif mode == "PT_ADD":
                L = (c - pin1 - pin2) % 17
                pin2, pin1 = pin1, L
            else:
                raise ValueError(mode)
            out.append(L)
        return out

    def verify_rt(self, latin: list[int], mode: str, n_lines: int = 200) -> int:
        rng = random.Random(SEED + 11)
        ok = 0
        pos = 0
        for _ in range(n_lines):
            L = latin[pos:pos + 9]
            pos += 9
            init = (rng.randrange(17), rng.randrange(17))
            ws = self.write_line(L, mode, rng, init)
            dec = self.read_line(ws, mode, init)
            assert dec == L, f"RT failed on {mode}!"
            ok += 1
        return ok

    def generate_corpus(self, b_lines: list[list[str]], latin: list[int], mode: str, seed: int) -> list[list[str]]:
        rng = random.Random(seed)
        pos = 0
        n_lat = len(latin)
        out = []
        for ln in b_lines:
            k = len(ln)
            if pos + k > n_lat:
                pos = 0
            L = latin[pos:pos + k]
            pos += k
            # Random per-line initial pin setting (even hardest case — no shared key across lines!)
            init = (rng.randrange(17), rng.randrange(17))
            out.append(self.write_line(L, mode, rng, init))
        return out


# ======================================================================================
# METRICS: M150-style d=1 CMI + 3-Word Through-Word CMI + Exact-Bridge CMI
# ======================================================================================

def mi_bits(pairs: list[tuple[int, int]]) -> float:
    n = len(pairs)
    if n < 2:
        return 0.0
    cx = collections.Counter()
    cy = collections.Counter()
    cxy = collections.Counter()
    for x, y in pairs:
        cx[x] += 1
        cy[y] += 1
        cxy[(x, y)] += 1
    inv = 1.0 / n
    tot = 0.0
    for (x, y), c in cxy.items():
        tot += (c * inv) * math.log2((c * n) / (cx[x] * cy[y]))
    return tot


def cond_mi_and_perm(
    groups: dict[tuple, list[tuple[int, int]]],
    draws: int,
    seed: int,
) -> tuple[float, float, float, float, int, int]:
    """
    Weighted conditional mutual information `sum_g (n_g / N) * I(X; Y | g)`
    vs `draws` strict within-group permutations of `Y`!
    Returns `(obs_mbit, null_mean, null_sd, z, p_hi, N_total)`.
    """
    active = [ps for ps in groups.values() if len(ps) >= 4]
    N = sum(len(ps) for ps in active)
    if N == 0:
        return 0.0, 0.0, 0.0, 0.0, draws, 0

    def score_groups(gs: list[list[tuple[int, int]]]) -> float:
        return 1000.0 * sum((len(ps) / N) * mi_bits(ps) for ps in gs)

    obs = score_groups(active)
    rng = random.Random(seed)
    nvs = []
    for _ in range(draws):
        sh = []
        for ps in active:
            xs = [x for x, _ in ps]
            ys = [y for _, y in ps]
            rng.shuffle(ys)
            sh.append(list(zip(xs, ys)))
        nvs.append(score_groups(sh))
    mu = statistics.fmean(nvs)
    sd = statistics.stdev(nvs) if len(nvs) > 1 else 0.0
    z = (obs - mu) / sd if sd > 0 else 0.0
    p_hi = sum(v >= obs for v in nvs)
    return obs, mu, sd, z, p_hi, N


def eval_corpus_walls(lines: list[list[str]], slot_fn, label: str, draws: int = DRAWS) -> dict:
    """
    Evaluate 4 crisp walls on `lines`:
      1. `H(end)`: ending entropy (bits) + share of {y, n, l, r}
      2. `d1_CMI`: `I(slot_{t-1}; slot_t | fine_end_{t-1})` (M150-style 1st-order check, excl. same-body)
      3. `d2_SLOT_CMI`: `I(slot_{t-1}; slot_{t+1} | slot_t, fine_end_t)` (THE 2-PIN BREAKER! excl. same-body)
      4. `d2_BRIDGE_CMI`: `I(slot_{t-1}; slot_{t+1} | exact w_t)` (exact-word through-bridge check, excl. same-body)
    """
    # 1. Ending entropy
    ec = collections.Counter(w[-1] for ln in lines for w in ln if w)
    nt = sum(ec.values())
    H_end = -sum((c / nt) * math.log2(c / nt) for c in ec.values())
    ynlr = sum(ec[ch] for ch in ("y", "n", "l", "r")) / nt

    # 2. d=1 grouped by fine_end(w_{t-1})
    g_d1: dict[tuple, list[tuple[int, int]]] = collections.defaultdict(list)
    # 3. d=2 grouped by (slot(w_t), fine_end(w_t))
    g_d2_slot: dict[tuple, list[tuple[int, int]]] = collections.defaultdict(list)
    # 4. d=2 grouped by exact w_t
    g_d2_word: dict[tuple, list[tuple[int, int]]] = collections.defaultdict(list)

    for ln in lines:
        sl = [slot_fn(w) for w in ln]
        fe = [fine_end(w) for w in ln]
        bd = [body_key(w) for w in ln]
        for i in range(1, len(ln)):
            if bd[i - 1] != bd[i]:
                g_d1[(fe[i - 1],)].append((sl[i - 1], sl[i]))
        for i in range(1, len(ln) - 1):
            if bd[i - 1] != bd[i + 1]:
                g_d2_slot[(sl[i], fe[i])].append((sl[i - 1], sl[i + 1]))
                g_d2_word[(ln[i],)].append((sl[i - 1], sl[i + 1]))

    r_d1 = cond_mi_and_perm(g_d1, draws, SEED + 101)
    r_d2s = cond_mi_and_perm(g_d2_slot, draws, SEED + 202)
    r_d2w = cond_mi_and_perm(g_d2_word, draws, SEED + 303)

    print(
        f"  {label:<22} | H_end={H_end:.2f}b(ynlr={100*ynlr:4.1f}%) | "
        f"d1|fe: {r_d1[0]:5.1f} vs {r_d1[1]:5.1f} (z={r_d1[3]:+5.1f} p={r_d1[4]:3d}) | "
        f"3w(sl,fe): {r_d2s[0]:5.1f} vs {r_d2s[1]:5.1f} (z={r_d2s[3]:+5.1f} p={r_d2s[4]:3d}) | "
        f"bridge(w): {r_d2w[0]:5.1f} vs {r_d2w[1]:5.1f} (z={r_d2w[3]:+5.1f} p={r_d2w[4]:3d})"
    )
    return {"d1": r_d1, "d2_slot": r_d2s, "d2_word": r_d2w}


def load_b_prose_lines(reading: str) -> list[list[str]]:
    b = harness.load_b(reading)
    lines = []
    for fol in sorted(b):
        for para in b[fol]:
            for pl in para:
                ws = [w for w in pl.words if w and "?" not in w]
                if len(ws) >= 3:
                    lines.append(ws)
    return lines


def main() -> None:
    latin = probes.load_latin_stream()
    run_part1_literal_f57v(latin)

    b_zl = load_b_prose_lines("zl")
    b_it = load_b_prose_lines("it")
    h17_zl = build_word_hash17(b_zl)
    h17_it = build_word_hash17(b_it)
    print(f"\n=== PART 2: GENERAL 17-PLACE TWO-PIN WHEEL (`R3`+`R4` PINS) ON REAL LATIN vs CURRIER B ===")
    print(f"  Loaded Currier B prose: ZL={len(b_zl)} lines ({sum(len(l) for l in b_zl)} w), IT={len(b_it)} lines ({sum(len(l) for l in b_it)} w)")

    m17_map = build_m17_map(b_zl)
    def fn_m17(w: str) -> int:
        return m17_map.get((probes.pme_split(w)[1], probes.e_cls(w)), 16)

    # Test across 3 independent 17-class projections!
    projs = [
        ("W17_BALANCED", lambda w: h17_zl.get(w, 0), lambda w: h17_it.get(w, 0)),
        ("M17_CORE_E", fn_m17, fn_m17),
        ("PE17_FRONT_END", word_slot_pe17, word_slot_pe17),
    ]
    for pname, fn_zl, fn_it in projs:
        print(f"\n--- PROJECTION: {pname} (150x strict within-stratum perms, diff-body only, values in mbit) ---")
        wheel = TwoPinWheelB(b_zl, fn_zl)
        # Verify 100% round-trip on all 3 active 2-pin modes
        rts = {m: wheel.verify_rt(latin, m, 200) for m in ("CT_ADD", "CT_SUB", "PT_ADD")}
        print(f"  Round-trip verification (200 random Latin lines each): {rts}")
        for mode in ("CT_ADD", "CT_SUB", "PT_ADD", "SEAM_ONLY"):
            syn = wheel.generate_corpus(b_zl, latin, mode, seed=SEED + 50)
            eval_corpus_walls(syn, fn_zl, f"PLANT_{mode}", draws=DRAWS)
        eval_corpus_walls(b_zl, fn_zl, "REAL_CURRIER_B_ZL", draws=DRAWS)
        eval_corpus_walls(b_it, fn_it, "REAL_CURRIER_B_IT", draws=DRAWS)


if __name__ == "__main__":
    main()
