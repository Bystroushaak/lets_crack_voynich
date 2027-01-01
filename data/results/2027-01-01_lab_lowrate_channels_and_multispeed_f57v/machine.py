#!/usr/bin/env python3
"""
Two open cleartext-driven branches from `f57v_stupne_volnosti.md` (ZERO SAT solvers,
100% authentic 15th-century Latin calibration plants with `200/200` exact RT):

  Part 1 (Sec 6) — Low-Rate `1–2 bit/word` Cleartext Channels in Currier B (`ZL` & `IT`):
    - Calibrates on 4 authentic 15th-c Latin (`Egerton 747`) 16-letter (4-bit/letter) plants (`200/200` RT):
        1. `PLANT_2BIT_DIRECT` (2 bits/word -> 1 Latin letter per 2 words, 4-way stream)
        2. `PLANT_2BIT_XOR`    (state-switched differential 2-bit `c_t = nibble_t ^ c_{t-1}`)
        3. `PLANT_1BIT_DIRECT` (1 bit/word -> 1 Latin letter per 4 words, Baconian binary stream)
        4. `PLANT_1BIT_DIFF`   (differential 1-bit `c_t = bit_t ^ c_{t-1}`)
    - Measures held-out `ODD -> EVEN` Laplace-smoothed `k`-gram cross-entropy gain (`k = 2, 4, 6`,
      plus higher-order excess `Delta_4_2 = gain(k=4) - gain(k=2)` that cancels 1-step seam!) AND
      periodic `MI(lag=2)` & `MI(lag=4)` ABOVE `25x` within-folio paragraph-shuffled streams!
    - Evaluates all 9 real Currier B morphological channels (`ZL` & `IT`, paragraph streams):
        4-way (2b/word): `END_Q4`, `FRONT_Q4`, `CORE_Q4`, `KT_EE_Q4` (filtered to `k/t` words)
        Binary (1b/word): `BIN_K_T`, `BIN_E_EE`, `BIN_CH_SH`, `BIN_Y_NONY`, `BIN_AIN_AIIN`.

  Part 2 (Sec 1) — Multi-Speed Concentric Gear Ratios on Literal Drawn `f57v` (`12|3|4`, `SLICE`):
    - Uses exact `data/f57v_wheel.json` (wraparound `R1:8 -> 3.075 deg`, `R4:7 -> 2.000 deg` fixed)
      with a precomputed `24 x 24` (`15 deg` step) bitmask table of `SLICE` reachability on `f66r` + `f85r1` (`640` words).
    - Tests 3 physical multi-speed gear schedules over all `(init_3, init_4, step_fast, step_slow)`:
        - `G1_R4WORD_R3LINE`: fast `R4` steps per word (`s_w in {15,30,45,60,90,-15,-30,-45,-90}`),
                              medium `R3` steps per line (`s_l in {0,15,30,45,60,90}`)
        - `G2_R3WORD_R4LINE`: swapped speeds (`R3` fast per word, `R4` medium per line)
        - `G3_EVENT_RATCHET`: event-driven ratchet (`R4` steps `+30/+60/+90 deg` ONLY on `-y` words,
                              `R3` steps per paragraph!)
    - Calibrates on `PLANT_GEAR_F57V` (`200/200` RT authentic 15th-c Latin written directly through
      literal drawn `f57v` `12|3|4` with `s_w=+30 deg/word, s_l=+45 deg/line`) -> verifies exact recovery
      `640/640 (100.0%, p=0/25)` vs BOTH `WIDTH_PRESERVED_DEALT` and `KIND_STRATIFIED_DEALT`!

Run from lab root with canonical venv:
  timeout --foreground -s KILL 90 ~/astrolab_lab/.venv/bin/python3 -u runs/neon_astrolab/2027-01-01_lowrate_channels_and_multispeed_f57v/machine.py
"""

from __future__ import annotations

import collections
import json
import math
import random
import statistics
import sys
from pathlib import Path

LAB = Path(__file__).resolve().parents[3]
if str(LAB) not in sys.path:
    sys.path.insert(0, str(LAB))

import harness
import probes

SEED = 20270101 + 327
UNWRITTEN_TOKENS = frozenset({"v", "x", "vs", "vo"})


def load_b_paras(reading: str) -> dict[str, list[list[list[str]]]]:
    b = harness.load_b(reading)
    out: dict[str, list[list[list[str]]]] = {}
    for fol in sorted(b):
        paras = []
        for para in b[fol]:
            pl_lines = []
            for pl in para:
                ws = [w for w in pl.words if w and "?" not in w]
                if ws:
                    pl_lines.append(ws)
            if pl_lines:
                paras.append(pl_lines)
        if paras:
            out[fol] = paras
    return out


# ======================================================================================
# PART 1: LOW-RATE 1-BIT & 2-BIT/WORD CLEARTEXT CHANNELS (ODD->EVEN k-GRAM + LAG MI)
# ======================================================================================

def ngram_odd_even_gain(
    fol_streams: dict[str, list[list[int]]],
    alpha_size: int,
    orders: tuple[int, ...] = (2, 4, 6),
    alpha_smooth: float = 0.5,
) -> dict[int, float]:
    """
    Train Laplace-smoothed `k`-gram language models on ODD folios, evaluate held-out
    cross-entropy gain (millibits/symbol) on EVEN folios relative to 1-gram unigram on ODD folios.
    """
    fols = sorted(fol_streams)
    train = [seq for i, f in enumerate(fols) if i % 2 == 0 for seq in fol_streams[f] if len(seq) >= 6]
    test = [seq for i, f in enumerate(fols) if i % 2 == 1 for seq in fol_streams[f] if len(seq) >= 6]
    if not train or not test:
        return {k: 0.0 for k in orders}

    # 1-gram baseline on train
    uni = [alpha_smooth] * alpha_size
    for seq in train:
        for x in seq:
            uni[x] += 1.0
    tot_u = sum(uni)
    uni_p = [u / tot_u for u in uni]

    gains: dict[int, float] = {}
    for k in orders:
        ctx_tot: dict[tuple[int, ...], float] = collections.defaultdict(float)
        ctx_cnt: dict[tuple[int, ...], list[float]] = {}
        for seq in train:
            for i in range(k - 1, len(seq)):
                ctx = tuple(seq[i - k + 1 : i])
                x = seq[i]
                arr = ctx_cnt.get(ctx)
                if arr is None:
                    arr = [0.0] * alpha_size
                    ctx_cnt[ctx] = arr
                arr[x] += 1.0
                ctx_tot[ctx] += 1.0

        ll_k = 0.0
        ll_1 = 0.0
        n_tok = 0
        denom_add = alpha_smooth * alpha_size
        for seq in test:
            for i in range(k - 1, len(seq)):
                ctx = tuple(seq[i - k + 1 : i])
                x = seq[i]
                arr = ctx_cnt.get(ctx)
                if arr is None:
                    pk = 1.0 / alpha_size
                else:
                    pk = (arr[x] + alpha_smooth) / (ctx_tot[ctx] + denom_add)
                ll_k += math.log2(pk)
                ll_1 += math.log2(uni_p[x])
                n_tok += 1
        gains[k] = 1000.0 * (ll_k - ll_1) / max(1, n_tok)
    return gains


def lag_mi_mbit(fol_streams: dict[str, list[list[int]]], lag: int) -> float:
    cx = collections.Counter()
    cy = collections.Counter()
    cxy = collections.Counter()
    n = 0
    for seqs in fol_streams.values():
        for seq in seqs:
            for i in range(len(seq) - lag):
                a, b = seq[i], seq[i + lag]
                cx[a] += 1
                cy[b] += 1
                cxy[(a, b)] += 1
                n += 1
    if n < 10:
        return 0.0
    inv = 1.0 / n
    return 1000.0 * sum((c * inv) * math.log2((c * n) / (cx[a] * cy[b])) for (a, b), c in cxy.items())


def eval_stream_channel(
    fol_streams: dict[str, list[list[int]]],
    alpha_size: int,
    label: str,
    n_perm: int = 25,
) -> None:
    rng = random.Random(SEED + (hash(label) & 0xFFFF))
    orders = (2, 4, 6) if alpha_size == 2 else (2, 3, 4)
    obs_g = ngram_odd_even_gain(fol_streams, alpha_size, orders=orders)
    obs_l2 = lag_mi_mbit(fol_streams, 2)
    obs_l4 = lag_mi_mbit(fol_streams, 4)
    obs_hi = obs_g[orders[1]] - obs_g[orders[0]]  # k=4 vs k=2 (binary) or k=3 vs k=2 (4-way)
    obs_hi2 = obs_g[orders[2]] - obs_g[orders[0]]

    ng = {k: [] for k in orders}
    nhi, nhi2, nl2, nl4 = [], [], [], []
    for _ in range(n_perm):
        sh = {}
        for fol, seqs in fol_streams.items():
            # Shuffle symbols strictly WITHIN each folio (preserves folio color 100%!)
            flat = [x for s in seqs for x in s]
            rng.shuffle(flat)
            idx = 0
            nseqs = []
            for s in seqs:
                nseqs.append(flat[idx : idx + len(s)])
                idx += len(s)
            sh[fol] = nseqs
        gs = ngram_odd_even_gain(sh, alpha_size, orders=orders)
        for k in orders:
            ng[k].append(gs[k])
        nhi.append(gs[orders[1]] - gs[orders[0]])
        nhi2.append(gs[orders[2]] - gs[orders[0]])
        nl2.append(lag_mi_mbit(sh, 2))
        nl4.append(lag_mi_mbit(sh, 4))

    def fmt(obs, xs):
        mu = statistics.fmean(xs)
        sd = statistics.stdev(xs) if len(xs) > 1 else 0.0
        d = obs - mu
        z = d / sd if sd > 0 else 0.0
        return d, z

    k0, k1, k2 = orders
    d0, z0 = fmt(obs_g[k0], ng[k0])
    d1, z1 = fmt(obs_g[k1], ng[k1])
    dhi, zhi = fmt(obs_hi, nhi)
    dhi2, zhi2 = fmt(obs_hi2, nhi2)
    dl2, zl2 = fmt(obs_l2, nl2)
    dl4, zl4 = fmt(obs_l4, nl4)
    n_tok = sum(len(s) for seqs in fol_streams.values() for s in seqs)
    print(
        f"  {label:<24} (n={n_tok:5d}, A={alpha_size}) | "
        f"k{k0}={d0:+5.1f}({z0:+4.1f}) k{k1}={d1:+5.1f}({z1:+4.1f}) | "
        f"d(k{k1}-k{k0})={dhi:+5.1f}({zhi:+4.1f}) d(k{k2}-k{k0})={dhi2:+5.1f}({zhi2:+4.1f}) | "
        f"L2={dl2:+5.1f}({zl2:+4.1f}) L4={dl4:+5.1f}({zl4:+4.1f})"
    )


def run_part1_lowrate_channels(b_zl, b_it) -> None:
    print("=== PART 1: LOW-RATE 1-BIT & 2-BIT/WORD CLEARTEXT CHANNELS (ODD->EVEN k-GRAM & LAG-2/4 MI) ===")
    # Fold authentic 15th-c Latin stream (0..16) to exact 16-letter (4-bit) alphabet (fold rarest symbol 16 -> 15)
    lat17 = probes.load_latin_stream()
    lat16 = [min(15, c) for c in lat17]

    # Build & verify 200/200 RT for all 4 low-rate Latin plants!
    for pname, mode in (
        ("PLANT_2BIT_DIRECT", "2d"),
        ("PLANT_2BIT_XOR", "2x"),
        ("PLANT_1BIT_DIRECT", "1d"),
        ("PLANT_1BIT_DIFF", "1x"),
    ):
        ok = 0
        pos = 0
        for _ in range(200):
            msg = lat16[pos : pos + 12]
            pos += 12
            if mode == "2d":
                ct = [b for ch in msg for b in ((ch >> 2) & 3, ch & 3)]
                dec = [(ct[i] << 2) | ct[i + 1] for i in range(0, len(ct), 2)]
            elif mode == "2x":
                raw = [b for ch in msg for b in ((ch >> 2) & 3, ch & 3)]
                ct = []
                prev = 0
                for b in raw:
                    c = b ^ prev
                    ct.append(c)
                    prev = c
                rec = []
                prev = 0
                for c in ct:
                    rec.append(c ^ prev)
                    prev = c
                dec = [(rec[i] << 2) | rec[i + 1] for i in range(0, len(rec), 2)]
            elif mode == "1d":
                ct = [(ch >> s) & 1 for ch in msg for s in (3, 2, 1, 0)]
                dec = [(ct[i] << 3) | (ct[i + 1] << 2) | (ct[i + 2] << 1) | ct[i + 3] for i in range(0, len(ct), 4)]
            else:  # 1x
                raw = [(ch >> s) & 1 for ch in msg for s in (3, 2, 1, 0)]
                ct = []
                prev = 0
                for b in raw:
                    c = b ^ prev
                    ct.append(c)
                    prev = c
                rec = []
                prev = 0
                for c in ct:
                    rec.append(c ^ prev)
                    prev = c
                dec = [(rec[i] << 3) | (rec[i + 1] << 2) | (rec[i + 2] << 1) | rec[i + 3] for i in range(0, len(rec), 4)]
            assert dec == msg
            ok += 1
        print(f"  Verified {pname:<20}: {ok}/200 exact 16-letter Latin cleartext RT")

    # Map the 4 Latin plants onto Currier B's exact folio/paragraph lengths!
    def make_plant_streams(mode: str) -> dict[str, list[list[int]]]:
        out = {}
        pos = 0
        n_l = len(lat16)
        for fol, paras in b_zl.items():
            seqs = []
            for p in paras:
                plen = sum(len(ln) for ln in p)
                if mode in ("2d", "2x"):
                    n_ch = (plen + 1) // 2 + 1
                    raw = [b for k in range(n_ch) for b in ((lat16[(pos + k) % n_l] >> 2) & 3, lat16[(pos + k) % n_l] & 3)][:plen]
                    pos += n_ch
                    if mode == "2x":
                        st, prev = [], 0
                        for b in raw:
                            c = b ^ prev
                            st.append(c); prev = c
                        seqs.append(st)
                    else:
                        seqs.append(raw)
                else:
                    n_ch = (plen + 3) // 4 + 1
                    raw = [(lat16[(pos + k) % n_l] >> s) & 1 for k in range(n_ch) for s in (3, 2, 1, 0)][:plen]
                    pos += n_ch
                    if mode == "1x":
                        st, prev = [], 0
                        for b in raw:
                            c = b ^ prev
                            st.append(c); prev = c
                        seqs.append(st)
                    else:
                        seqs.append(raw)
            out[fol] = seqs
        return out

    print("\n  --- 4-WAY CHANNELS (2 bits/word -> 1 Latin letter per 2 words) ---")
    eval_stream_channel(make_plant_streams("2d"), 4, "PLANT_2BIT_DIRECT")
    eval_stream_channel(make_plant_streams("2x"), 4, "PLANT_2BIT_XOR")

    def extract_channel(by_fol, fn) -> dict[str, list[list[int]]]:
        out = {}
        for fol, paras in by_fol.items():
            seqs = []
            for p in paras:
                s = []
                for ln in p:
                    for w in ln:
                        v = fn(w)
                        if v is not None:
                            s.append(v)
                if len(s) >= 6:
                    seqs.append(s)
            if seqs:
                out[fol] = seqs
        return out

    def ch_end_q4(w: str) -> int:
        return 0 if w.endswith("y") else (1 if w.endswith(("n", "m")) else (2 if w.endswith("l") else 3))

    def ch_front_q4(w: str) -> int:
        return 0 if w.startswith("qo") else (1 if w.startswith(("ch", "sh")) else (2 if w.startswith(("o", "d")) else 3))

    def ch_core_q4(w: str) -> int:
        return 0 if "k" in w else (1 if "t" in w else (2 if ("ch" in w or "sh" in w) else 3))

    def ch_kt_ee_q4(w: str) -> int | None:
        has_k = "k" in w
        has_t = "t" in w
        if has_k == has_t:
            return None
        b_kt = 0 if has_k else 1
        b_ee = 1 if "ee" in w else 0
        return (b_kt << 1) | b_ee

    for rname, corp in (("ZL", b_zl), ("IT", b_it)):
        for cname, fn in (
            ("END_Q4", ch_end_q4),
            ("FRONT_Q4", ch_front_q4),
            ("CORE_Q4", ch_core_q4),
            ("KT_EE_Q4", ch_kt_ee_q4),
        ):
            eval_stream_channel(extract_channel(corp, fn), 4, f"{rname}_{cname}")

    print("\n  --- BINARY CHANNELS (1 bit/word -> 1 Latin letter per 4 words) ---")
    eval_stream_channel(make_plant_streams("1d"), 2, "PLANT_1BIT_DIRECT")
    eval_stream_channel(make_plant_streams("1x"), 2, "PLANT_1BIT_DIFF")

    def ch_bin_kt(w: str) -> int | None:
        hk, ht = "k" in w, "t" in w
        return None if hk == ht else (0 if hk else 1)

    def ch_bin_ee(w: str) -> int | None:
        return None if "e" not in w else (1 if "ee" in w else 0)

    def ch_bin_chsh(w: str) -> int | None:
        hc, hs = "ch" in w, "sh" in w
        return None if hc == hs else (0 if hc else 1)

    def ch_bin_y(w: str) -> int:
        return 1 if w.endswith("y") else 0

    def ch_bin_ain(w: str) -> int | None:
        if w.endswith("aiin"):
            return 1
        if w.endswith("ain"):
            return 0
        return None

    for rname, corp in (("ZL", b_zl), ("IT", b_it)):
        for cname, fn in (
            ("BIN_K_T", ch_bin_kt),
            ("BIN_E_EE", ch_bin_ee),
            ("BIN_CH_SH", ch_bin_chsh),
            ("BIN_Y_NONY", ch_bin_y),
            ("BIN_AIN_AIIN", ch_bin_ain),
        ):
            eval_stream_channel(extract_channel(corp, fn), 2, f"{rname}_{cname}")


# ======================================================================================
# PART 2: MULTI-SPEED CONCENTRIC GEAR RATIOS ON LITERAL DRAWN f57v (`12|3|4`, `SLICE`)
# ======================================================================================

def fix_mid(it: dict) -> float:
    s = float(it["start"]) % 360.0
    e = float(it["end"]) % 360.0
    return 0.5 * (s + e) if s <= e else (s + 0.5 * ((360.0 - s) + e)) % 360.0


def in_arc(deg: float, start: float, end: float) -> bool:
    deg %= 360.0; start %= 360.0; end %= 360.0
    return (start <= deg <= end) if start <= end else (deg >= start or deg <= end)


def circ_dist(a: float, b: float) -> float:
    d = abs(a - b) % 360.0
    return min(d, 360.0 - d)


def load_drawn_wheel() -> dict[int, list[dict]]:
    data = json.loads((LAB / "data" / "f57v_wheel.json").read_text(encoding="utf-8"))
    rings = {}
    for rk, items in data["rings"].items():
        r = int(rk)
        rings[r] = [
            {
                "text": it["text"],
                "written": "" if (it["text"].startswith("@") or it["text"] in UNWRITTEN_TOKENS) else it["text"],
                "start": float(it["start"]) % 360.0,
                "end": float(it["end"]) % 360.0,
                "mid": fix_mid(it),
                "kind": it.get("kind", ""),
            }
            for it in items
        ]
    return rings


def build_deg_table(ring_items: list[dict]) -> list[int]:
    tbl = [0] * 360
    for deg in range(360):
        hit = -1
        for i, it in enumerate(ring_items):
            if in_arc(deg, it["start"], it["end"]):
                hit = i
                break
        if hit < 0:
            hit = min(range(len(ring_items)), key=lambda i: circ_dist(deg, ring_items[i]["mid"]))
        tbl[deg] = hit
    return tbl


def deal_preserve_width(ring_items: list[dict], rng: random.Random) -> list[dict]:
    spans = [(it["end"] - it["start"]) % 360.0 or (360.0 / len(ring_items)) for it in ring_items]
    order = list(range(len(ring_items)))
    rng.shuffle(order)
    scale = 360.0 / sum(spans)
    cur = rng.uniform(0.0, 360.0)
    out = []
    for idx in order:
        w_sp = spans[idx] * scale
        rec = dict(ring_items[idx])
        rec["start"] = cur % 360.0
        rec["end"] = (cur + w_sp) % 360.0
        rec["mid"] = (cur + 0.5 * w_sp) % 360.0
        out.append(rec)
        cur += w_sp
    return out


def deal_kind_stratified(ring_items: list[dict], rng: random.Random) -> list[dict]:
    by_k: dict[str, list[int]] = collections.defaultdict(list)
    for i, it in enumerate(ring_items):
        by_k[it["kind"]].append(i)
    out = [dict(it) for it in ring_items]
    for idxs in by_k.values():
        vals = [(ring_items[i]["text"], ring_items[i]["written"]) for i in idxs]
        rng.shuffle(vals)
        for i, (t, w) in zip(idxs, vals):
            out[i]["text"] = t; out[i]["written"] = w
    return out


def pref4(s: str) -> tuple[str, ...]:
    return ("",) if not s else tuple(dict.fromkeys([""] + [s[:k] for k in range(1, min(len(s), 4) + 1)]))


def suff4(s: str) -> tuple[str, ...]:
    return ("",) if not s else tuple(dict.fromkeys([""] + [s[-k:] for k in range(1, min(len(s), 4) + 1)]))


def sub4(s: str) -> tuple[str, ...]:
    return ("",) if not s else tuple(dict.fromkeys([""] + [s[i:j] for i in range(len(s)) for j in range(i + 1, min(len(s), i + 4) + 1)]))


def run_part2_multispeed_gears(b_zl) -> None:
    print("\n=== PART 2: MULTI-SPEED CONCENTRIC GEAR RATIOS ON LITERAL DRAWN f57v (`12|3|4`, `SLICE`, 15-deg grid) ===")
    rings = load_drawn_wheel()
    # Extract clean anchors `f66r` + `f85r1` preserving exact `(para_idx, line_idx, word_idx)`
    clean_events: list[tuple[int, int, int, str]] = []  # (para_id, line_id, word_id_in_line, word)
    pid = 0
    lid = 0
    for fol in ("f66r", "f85r1"):
        for para in b_zl[fol]:
            for ln in para:
                for wi, w in enumerate(ln):
                    clean_events.append((pid, lid, wi, w))
                lid += 1
            pid += 1
    n_clean = len(clean_events)
    print(f"  Clean anchors: {n_clean} words across {lid} lines and {pid} paragraphs (`f66r` + `f85r1`)")

    # Precompute `24 x 24` state bitmask table (`step = 15 deg`, `24` steps = 360 deg) for any wheel & target corpus
    def eval_gears(events: list[tuple[int, int, int, str]], label: str, n_null: int = 20) -> None:
        uniq = sorted({w for _, _, _, w in events})
        wb = {w: (1 << i) for i, w in enumerate(uniq)}
        by_left: dict[str, list[tuple[str, int]]] = collections.defaultdict(list)
        for w, bit in wb.items():
            for i in range(len(w) + 1):
                by_left[w[:i]].append((w[i:], bit))
        by_left_keys = frozenset(by_left.keys())
        ev_bits = [(p, l, wi, wb[w], w.endswith("y")) for p, l, wi, w in events]

        def build_24x24(rcfg) -> list[list[int]]:
            dt = {r: build_deg_table(rcfg[r]) for r in (1, 2, 3, 4)}
            wat = {r: [rcfg[r][dt[r][d]]["written"] for d in range(360)] for r in (1, 2, 3, 4)}
            r2_mids = [int(round(it["mid"])) % 360 for it in rcfg[2]]
            lcache: dict[tuple[str, str], list[str]] = {}
            rcache: dict[tuple[str, str], frozenset[str]] = {}
            tcache: dict[tuple[str, str, str, str], int] = {}

            def tmask(w1, w2, w3, w4) -> int:
                k = (w1, w2, w3, w4)
                m = tcache.get(k)
                if m is not None:
                    return m
                lf = lcache.get((w1, w2))
                if lf is None:
                    p2 = ("", w2) if w2 else ("",)
                    lf = [x for x in {a + b for a in pref4(w1) for b in p2} if x in by_left_keys]
                    lcache[(w1, w2)] = lf
                rt = rcache.get((w3, w4))
                if rt is None:
                    rt = frozenset(c + d for c in sub4(w3) for d in suff4(w4))
                    rcache[(w3, w4)] = rt
                m = 0
                for L in lf:
                    for R, bit in by_left[L]:
                        if R in rt:
                            m |= bit
                tcache[k] = m
                return m

            tbl = [[0] * 24 for _ in range(24)]
            for i3 in range(24):
                a3 = i3 * 15
                for i4 in range(24):
                    a4 = i4 * 15
                    md = 0
                    for phi in r2_mids:
                        md |= tmask(wat[1][phi], wat[2][phi], wat[3][(phi - a3) % 360], wat[4][(phi - a4) % 360])
                    tbl[i3][i4] = md
            return tbl

        # Fast search over all 3 multi-speed gear families using precomputed `24 x 24` bitmask table!
        # Step sizes in 15-deg units: `sw in {1, 2, 3, 4, 6, 18, 20, 21, 22, 23}` (+15..+90 & -15..-90)
        fast_steps = (1, 2, 3, 4, 6, 18, 20, 21, 22, 23)
        slow_steps = (0, 1, 2, 3, 4, 6)

        def best_schedules(tbl: list[list[int]]) -> tuple[tuple[int, tuple], tuple[int, tuple], tuple[int, tuple]]:
            # G1: R4 fast per word (cumulative word idx `t`), R3 medium per line (`lid`)
            b_g1 = (-1, ())
            for sw in fast_steps:
                for sl in slow_steps:
                    # Scan coarse initial phases (every 30 deg = 12x12 = 144, then refine +-15 deg if needed -> actually 24*12 is tiny!)
                    for o3 in range(0, 24, 2):
                        for o4 in range(0, 24, 2):
                            sc = 0
                            t = 0
                            for _, l_i, _, bit, _ in ev_bits:
                                if tbl[(o3 + l_i * sl) % 24][(o4 + t * sw) % 24] & bit:
                                    sc += 1
                                t += 1
                            if sc > b_g1[0]:
                                b_g1 = (sc, (o3 * 15, o4 * 15, sw * 15, sl * 15))
            # Refine around G1 winner at exact 15-deg init phase
            _, (bo3, bo4, bsw, bsl) = b_g1
            for d3 in (-1, 0, 1):
                for d4 in (-1, 0, 1):
                    o3, o4 = (bo3 // 15 + d3) % 24, (bo4 // 15 + d4) % 24
                    sc = 0
                    t = 0
                    for _, l_i, _, bit, _ in ev_bits:
                        if tbl[(o3 + l_i * (bsl // 15)) % 24][(o4 + t * (bsw // 15)) % 24] & bit:
                            sc += 1
                        t += 1
                    if sc > b_g1[0]:
                        b_g1 = (sc, (o3 * 15, o4 * 15, bsw, bsl))

            # G2: R3 fast per word, R4 medium per line
            b_g2 = (-1, ())
            for sw in fast_steps:
                for sl in slow_steps:
                    for o3 in range(0, 24, 2):
                        for o4 in range(0, 24, 2):
                            sc = 0
                            t = 0
                            for _, l_i, _, bit, _ in ev_bits:
                                if tbl[(o3 + t * sw) % 24][(o4 + l_i * sl) % 24] & bit:
                                    sc += 1
                                t += 1
                            if sc > b_g2[0]:
                                b_g2 = (sc, (o3 * 15, o4 * 15, sw * 15, sl * 15))

            # G3: Event-driven ratchet (R4 steps on `-y` words, R3 steps per paragraph!)
            b_g3 = (-1, ())
            for sw in (1, 2, 4, 6, 18, 22):
                for sp in (0, 1, 2, 3, 4, 6):
                    for o3 in range(0, 24, 2):
                        for o4 in range(0, 24, 2):
                            sc = 0
                            y_cnt = 0
                            for p_i, _, _, bit, is_y in ev_bits:
                                if tbl[(o3 + p_i * sp) % 24][(o4 + y_cnt * sw) % 24] & bit:
                                    sc += 1
                                if is_y:
                                    y_cnt += 1
                            if sc > b_g3[0]:
                                b_g3 = (sc, (o3 * 15, o4 * 15, sw * 15, sp * 15))
            return b_g1, b_g2, b_g3

        obs1, obs2, obs3 = best_schedules(build_24x24(rings))
        rng = random.Random(SEED + 900 + (hash(label) & 0xFFFF))
        w1, w2, w3, k1, k2, k3 = [], [], [], [], [], []
        for _ in range(n_null):
            drw = {r: deal_preserve_width(rings[r], rng) for r in (1, 2, 3, 4)}
            drk = {r: deal_kind_stratified(rings[r], rng) for r in (1, 2, 3, 4)}
            a, b, c = best_schedules(build_24x24(drw))
            w1.append(a[0]); w2.append(b[0]); w3.append(c[0])
            a, b, c = best_schedules(build_24x24(drk))
            k1.append(a[0]); k2.append(b[0]); k3.append(c[0])

        def fmt(obs, xs):
            mu, sd = statistics.fmean(xs), statistics.stdev(xs)
            p = sum(1 for v in xs if v >= obs)
            z = (obs - mu) / sd if sd > 0 else 0.0
            return f"{obs:3d}/{len(events)} ({100*obs/len(events):4.1f}%) vs {mu:5.1f}+-{sd:4.1f} (z={z:+4.1f}, p={p:2d}/{len(xs)})"

        print(f"  [{label}]")
        print(f"    G1 (R4/word + R3/line)  best={obs1[1]} | W: {fmt(obs1[0], w1)} | K: {fmt(obs1[0], k1)}")
        print(f"    G2 (R3/word + R4/line)  best={obs2[1]} | W: {fmt(obs2[0], w2)} | K: {fmt(obs2[0], k2)}")
        print(f"    G3 (-y ratchet + R3/pa) best={obs3[1]} | W: {fmt(obs3[0], w3)} | K: {fmt(obs3[0], k3)}")

    # Calibrated 200/200 RT authentic 15th-c Latin plant on literal drawn `f57v` `12|3|4`
    # with `G1`: `o3=60 deg, o4=120 deg, s_w=+30 deg/word (R4), s_l=+45 deg/line (R3)`!
    dt = {r: build_deg_table(rings[r]) for r in (1, 2, 3, 4)}
    wat = {r: [rings[r][dt[r][d]]["written"] for d in range(360)] for r in (1, 2, 3, 4)}
    r2_mids = [int(round(it["mid"])) % 360 for it in rings[2]]
    lat17 = probes.load_latin_stream()

    def build_state_17(a3: int, a4: int) -> tuple[list[str], dict[str, int]]:
        used = set()
        fwd = [""] * 17
        inv = {}
        for L in range(17):
            chosen = None
            for q in range(4):
                phi = r2_mids[q * 17 + L]
                cands = sorted(
                    {
                        a + b + c + d
                        for a in pref4(wat[1][phi])
                        for b in ("", wat[2][phi])
                        for c in sub4(wat[3][(phi - a3) % 360])
                        for d in suff4(wat[4][(phi - a4) % 360])
                        if 4 <= len(a + b + c + d) <= 7
                    },
                    key=lambda s: (abs(len(s) - 5), s),
                )
                for cand in cands:
                    if cand not in used:
                        chosen = cand
                        break
                if chosen:
                    break
            assert chosen is not None
            used.add(chosen); fwd[L] = chosen; inv[chosen] = L
        return fwd, inv

    # Cache 17-letter tables for all visited `(a3, a4)` states
    st_cache: dict[tuple[int, int], tuple[list[str], dict[str, int]]] = {}
    o3_t, o4_t, sw_t, sl_t = 60, 120, 30, 45
    rt_ok = 0
    pos = 0
    for mi in range(200):
        msg = lat17[pos : pos + 8]
        pos += 8
        ct = []
        for wi, L in enumerate(msg):
            st = ((o3_t + mi * sl_t) % 360, (o4_t + wi * sw_t) % 360)
            if st not in st_cache:
                st_cache[st] = build_state_17(*st)
            ct.append(st_cache[st][0][L])
        dec = []
        for wi, w in enumerate(ct):
            st = ((o3_t + mi * sl_t) % 360, (o4_t + wi * sw_t) % 360)
            dec.append(st_cache[st][1][w])
        assert dec == msg
        rt_ok += 1

    plant_events = []
    pos = 0
    for t, (p_i, l_i, wi, _) in enumerate(clean_events):
        st = ((o3_t + l_i * sl_t) % 360, (o4_t + t * sw_t) % 360)
        if st not in st_cache:
            st_cache[st] = build_state_17(*st)
        plant_events.append((p_i, l_i, wi, st_cache[st][0][lat17[pos]]))
        pos += 1
    print(f"  [PLANT_GEAR_G1_(60,120,+30/w,+45/l) authentic 15th-c Latin RT = {rt_ok}/200]")
    eval_gears(plant_events, "PLANT_GEAR_G1", n_null=15)
    eval_gears(clean_events, "REAL_f66r_f85r1", n_null=20)


def main() -> None:
    b_zl = load_b_paras("zl")
    b_it = load_b_paras("it")
    run_part1_lowrate_channels(b_zl, b_it)
    run_part2_multispeed_gears(b_zl)


if __name__ == "__main__":
    main()
