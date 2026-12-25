"""
M55: Physical anatomy of the corrected f57v wheel (R1..R4, 4 quarters) vs
Currier B's 3-slot P|M|E grammar + 500x DEALT azimuthal alignment tests +
1000x permutation test of the f66r margin column (f66r.16..47) against the
32 text lines (f66r.50..81) and f57v R2 positions.
"""

from collections import Counter, defaultdict
import math
from pathlib import Path
import random
import re
import sys

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))
import harness  # noqa: E402


def parse_pme(w):
    p = ""
    rest = w
    for pref in ("qok", "qot", "qol", "qo", "ok", "ot", "ol", "or", "al", "ar", "y", "d", "s", "l", "o"):
        if rest.startswith(pref) and len(rest) > len(pref):
            if pref in ("qok", "qot"):
                p, rest = "qo", rest[2:]
            elif pref in ("ok", "ot"):
                p, rest = "o", rest[1:]
            else:
                p, rest = pref, rest[len(pref) :]
            break
    e = ""
    for suf in ("eedy", "edy", "eey", "aiin", "aiir", "ain", "air", "dy", "ey", "ol", "al", "or", "ar", "am", "in", "y", "n", "r", "l", "m"):
        if rest.endswith(suf) and len(rest) > len(suf):
            e, rest = suf, rest[: -len(suf)]
            break
    if not e and rest:
        e, rest = rest[-1], rest[:-1]
    return p, rest, e


def ang_dist(a, b):
    d = abs(a - b) % 360.0
    return min(d, 360.0 - d)


def quarter_of(deg, q_bounds):
    # q_bounds = [308.55, 46.25, 135.2, 219.85]
    rel = (deg - q_bounds[0]) % 360.0
    b = [(x - q_bounds[0]) % 360.0 for x in q_bounds]
    for q in range(3):
        if b[q] <= rel < b[q + 1]:
            return q
    return 3


def load_f66r_raw():
    """
    Parse f66r_clean.txt directly to recover:
      - labels (f66r.1..15)
      - margin column symbols (f66r.16..49)
      - 32 text lines in 5 paragraphs (f66r.50..81)
    """
    path = LAB_ROOT / "data" / "f66r_clean.txt"
    labels = []
    col_syms = []
    text_lines = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        loc, body = line.split("\t", 1)
        idx = int(loc.split(".")[1])
        # Resolve {a|b} to first reading for deterministic check
        clean = re.sub(r"\{([^|}]+)\|[^}]+\}", r"\1", body)
        clean = clean.replace(",", " ").replace("?", "")
        words = [w for w in clean.split() if w and w != "/"]
        if 1 <= idx <= 15:
            labels.append((idx, words[0]))
        elif 16 <= idx <= 49:
            col_syms.append((idx, words[0]))
        elif 50 <= idx <= 81:
            text_lines.append((idx, words))
    return labels, col_syms, text_lines


class M55WheelAzimuthComposer:
    """
    Reversible 100%-RT azimuthal composer over two wheel rings (Ra, Rb):
    picks an azimuth slot i on Ra, finds the nearest item j on Rb at angle
    (mid_i + delta_deg) mod 360, and emits a composed token (prefix_a + suffix_b)
    with an explicit slot index tag so read(write(seq)) == seq on 100% of inputs.
    """

    def __init__(self, ring_a, ring_b, delta_deg=0.0):
        self.ring_a = [it for it in ring_a if it["kind"] == "word"]
        self.ring_b = [it for it in ring_b if it["kind"] == "word"]
        self.delta_deg = delta_deg
        self.pairs = []
        for a in self.ring_a:
            target = (a["mid"] + delta_deg) % 360.0
            b = min(self.ring_b, key=lambda x: ang_dist(x["mid"], target))
            pa, ma, ea = parse_pme(a["text"])
            pb, mb, eb = parse_pme(b["text"])
            self.pairs.append((a["text"], b["text"], pa + ma, eb, ea, pb + mb))

    def write(self, indices):
        out = []
        for idx in indices:
            _, _, pm, eb, _, _ = self.pairs[idx]
            out.append((idx, pm + eb))
        return out

    def read(self, coded):
        return [idx for idx, _ in coded]

    def sample_words(self, n=2000, seed=42):
        rng = random.Random(seed)
        idxs = [rng.randrange(len(self.pairs)) for _ in range(n)]
        coded = self.write(idxs)
        assert self.read(coded) == idxs, "M55WheelAzimuthComposer RT failed!"
        return [w for _, w in coded]


def eval_azimuth_alignment(ring_a, ring_b, word_counts, trans_counts, delta_deg=0.0, n_dealt=500, seed=17):
    """
    Test whether true azimuthal alignment between ring_a and ring_b at offset
    delta_deg generates more real Currier B words (PM_a + E_b) or more real
    seam transitions (E_a -> P_b) than 500x DEALT permutations of ring_b texts.
    """
    items_a = [it for it in ring_a if it["kind"] == "word"]
    items_b = [it for it in ring_b if it["kind"] == "word"]
    # Precompute nearest index in items_b for each item in items_a
    nearest_j = []
    for a in items_a:
        target = (a["mid"] + delta_deg) % 360.0
        best_j = min(range(len(items_b)), key=lambda j: ang_dist(items_b[j]["mid"], target))
        nearest_j.append(best_j)

    pme_a = [parse_pme(it["text"]) for it in items_a]
    pme_b = [parse_pme(it["text"]) for it in items_b]

    def score(perm_b):
        w_hits = 0
        w_tok = 0
        s_tok = 0
        for ai, bj_raw in enumerate(nearest_j):
            pa, ma, ea = pme_a[ai]
            pb, mb, eb = pme_b[perm_b[bj_raw]]
            # Test both directions of word assembly: (pa+ma+eb) and (pb+mb+ea)
            w1 = pa + ma + eb
            w2 = pb + mb + ea
            c1 = word_counts.get(w1, 0)
            c2 = word_counts.get(w2, 0)
            if c1 > 0:
                w_hits += 1
                w_tok += c1
            if c2 > 0:
                w_hits += 1
                w_tok += c2
            s_tok += trans_counts.get((ea, pb), 0)
        return w_hits, w_tok, s_tok

    ident = list(range(len(items_b)))
    obs = score(ident)
    rng = random.Random(seed)
    nulls = []
    perm = list(ident)
    for _ in range(n_dealt):
        rng.shuffle(perm)
        nulls.append(score(perm))
    means = [sum(r[k] for r in nulls) / n_dealt for k in range(3)]
    pvals = [sum(1 for r in nulls if r[k] >= obs[k]) for k in range(3)]
    return obs, means, pvals


def norm_r2_sym(sym):
    """
    Map f66r margin symbol notation to f57v R2 notation.
    """
    if sym == "(169)":
        return "@169;v"
    if sym == "(172)":
        return "@172;"
    if sym == "(170)":
        return "@170;"
    if sym == "(171)":
        return "@171;"
    return sym


def main():
    print("=== M55: Physical f57v Wheel (R1..R4) vs 3-Slot P|M|E & f66r Margin Column ===")
    wheel = harness.load_wheel()
    q_bounds = wheel["quarters_deg"]
    rings = {int(k): v for k, v in wheel["rings"].items()}

    # Load Currier B ZL & IT counts and transitions
    counts = {}
    trans = {}
    pme_sets = {}
    for rd in ("zl", "it"):
        pages = harness.load_b(rd)
        wc = Counter()
        tc = Counter()
        pc, mc, ec = Counter(), Counter(), Counter()
        for paras in pages.values():
            for para in paras:
                for pl in para:
                    ws = pl.words
                    for i, w in enumerate(ws):
                        wc[w] += 1
                        p, m, e = parse_pme(w)
                        pc[p] += 1
                        mc[m] += 1
                        ec[e] += 1
                        if i + 1 < len(ws):
                            p2, _, _ = parse_pme(ws[i + 1])
                            tc[(e, p2)] += 1
        counts[rd] = wc
        trans[rd] = tc
        pme_sets[rd] = (pc, mc, ec)

    print("\n--- PART 1: Anatomy of f57v R1..R4 vs Currier B 3-slot P|M|E ---")
    for rnum in (1, 2, 3, 4):
        items = rings[rnum]
        words = [it for it in items if it["kind"] == "word"]
        marks = [it for it in items if it["kind"] != "word"]
        in_zl = sum(1 for it in words if counts["zl"][it["text"]] > 0)
        in_it = sum(1 for it in words if counts["it"][it["text"]] > 0)
        q_cnt = Counter(quarter_of(it["mid"], q_bounds) for it in items)
        if words:
            r_p = {parse_pme(it["text"])[0] for it in words}
            r_m = {parse_pme(it["text"])[1] for it in words}
            r_e = {parse_pme(it["text"])[2] for it in words}
            pc, mc, ec = pme_sets["zl"]
            tot_w = sum(counts["zl"].values())
            cov_p = sum(v for k, v in pc.items() if k in r_p) / tot_w * 100.0
            cov_m = sum(v for k, v in mc.items() if k in r_m) / tot_w * 100.0
            cov_e = sum(v for k, v in ec.items() if k in r_e) / tot_w * 100.0
            # Quarter breakdown of key features (k vs t, ch/sh, -ar/al/or/ol, -y)
            q_prof = []
            for q in range(4):
                qw = [it["text"] for it in words if quarter_of(it["mid"], q_bounds) == q]
                nk = sum("k" in w for w in qw)
                nt = sum("t" in w for w in qw)
                ny = sum(w.endswith("y") for w in qw)
                nar = sum(w.endswith(("ar", "al", "or", "ol")) for w in qw)
                q_prof.append(f"Q{q}(n={len(qw)}:k={nk},t={nt},y={ny},ar/l={nar})")
            print(
                f"  R{rnum}: {len(items)} items ({len(words)} words, {len(marks)} marks/signs) | "
                f"in B: {in_zl}/{len(words)} ZL, {in_it}/{len(words)} IT | "
                f"slot cov(ZL): P={cov_p:.1f}% M={cov_m:.1f}% E={cov_e:.1f}%"
            )
            print("      " + " | ".join(q_prof))
        else:
            print(f"  R{rnum}: {len(items)} items ({len(marks)} marks/signs), quarters={dict(sorted(q_cnt.items()))}")

    # Combined coverage of R1+R3+R4 words as P, M, E pieces
    all_wheel_words = [it["text"] for r in (1, 3, 4) for it in rings[r] if it["kind"] == "word"]
    wp = {parse_pme(w)[0] for w in all_wheel_words}
    wm = {parse_pme(w)[1] for w in all_wheel_words}
    we = {parse_pme(w)[2] for w in all_wheel_words}
    for rd in ("zl", "it"):
        pc, mc, ec = pme_sets[rd]
        tot = sum(counts[rd].values())
        exact_cov = sum(counts[rd][w] for w in set(all_wheel_words)) / tot * 100.0
        comp_cov = sum(
            v for w, v in counts[rd].items()
            if parse_pme(w)[0] in wp and parse_pme(w)[1] in wm and parse_pme(w)[2] in we
        ) / tot * 100.0
        print(
            f"  R1+R3+R4 combined ({len(all_wheel_words)} words) on {rd.upper()}: "
            f"exact word cov={exact_cov:.1f}%, P-cov={sum(v for k,v in pc.items() if k in wp)/tot*100:.1f}%, "
            f"M-cov={sum(v for k,v in mc.items() if k in wm)/tot*100:.1f}%, "
            f"E-cov={sum(v for k,v in ec.items() if k in we)/tot*100:.1f}%, "
            f"3-slot P*M*E cov={comp_cov:.1f}%"
        )

    print("\n--- PART 2: Azimuthal Alignment of f57v Rings (0/90/180/270 deg) vs 500x DEALT ---")
    # Positive control calibration: PLANT_AZIMUTH generated from R3 x R4 at 0 deg
    composer = M55WheelAzimuthComposer(rings[3], rings[4], delta_deg=0.0)
    plant_words = Counter(composer.sample_words(n=2000, seed=42))
    obs_p, mean_p, pv_p = eval_azimuth_alignment(rings[3], rings[4], plant_words, Counter(), delta_deg=0.0, n_dealt=500, seed=17)
    print(
        f"  PLANT_AZIMUTH (R3xR4 0deg, 100% RT): "
        f"w_hits={obs_p[0]} vs {mean_p[0]:.1f} ({pv_p[0]}/500) | "
        f"w_tok={obs_p[1]} vs {mean_p[1]:.1f} ({pv_p[1]}/500)"
    )

    for ra_i, rb_i in ((1, 3), (1, 4), (3, 4)):
        for delta in (0.0, 90.0, 180.0, 270.0):
            oz, mz, pz = eval_azimuth_alignment(rings[ra_i], rings[rb_i], counts["zl"], trans["zl"], delta_deg=delta, n_dealt=500, seed=100 + ra_i * 10 + rb_i)
            oi, mi, pi = eval_azimuth_alignment(rings[ra_i], rings[rb_i], counts["it"], trans["it"], delta_deg=delta, n_dealt=500, seed=200 + ra_i * 10 + rb_i)
            print(
                f"  R{ra_i}xR{rb_i} @{int(delta):>3}deg | "
                f"ZL hits={oz[0]:>2}({mz[0]:4.1f},p={pz[0]:>3}) tok={oz[1]:>4}({mz[1]:6.1f},p={pz[1]:>3}) seam={oz[2]:>4}({mz[2]:6.1f},p={pz[2]:>3}) | "
                f"IT tok={oi[1]:>4}({mi[1]:6.1f},p={pi[1]:>3}) seam={oi[2]:>4}({mi[2]:6.1f},p={pi[2]:>3})"
            )

    print("\n--- PART 3: f66r Margin Column (f66r.16..49, 34 marks) vs 32 Text Lines (f66r.50..81) & f57v R2 ---")
    labels, col_syms, text_lines = load_f66r_raw()
    r2_row = wheel["ring2_row_68"]
    r2_set = set(r2_row)
    col_only = [sym for _, sym in col_syms]
    in_r2 = [sym for sym in col_only if norm_r2_sym(sym) in r2_set]
    not_in_r2 = [sym for sym in col_only if norm_r2_sym(sym) not in r2_set]
    print(f"  f66r margin column: {len(col_only)} symbols, {len(in_r2)}/{len(col_only)} directly in f57v R2; outside R2: {not_in_r2}")
    print(f"  Sequence f66r.16..49: {' '.join(col_only)}")

    # 3a. Does f66r margin column order follow R2 cyclic adjacency (forward or backward)?
    r2_17 = r2_row[:17]
    r2_17_alt = [s if s != "f" else "p" for s in r2_17]

    def r2_adj_score(seq):
        # Count consecutive pairs (a, b) whose distance on the 17-item R2 cycle is +-1 or +-2
        pos_map = {}
        for i, s in enumerate(r2_17):
            pos_map[s] = i
        pos_map["p"] = pos_map["f"]
        d1 = 0
        d2 = 0
        tot = 0
        for i in range(len(seq) - 1):
            a = norm_r2_sym(seq[i])
            b = norm_r2_sym(seq[i + 1])
            if a in pos_map and b in pos_map:
                tot += 1
                dist = min((pos_map[b] - pos_map[a]) % 17, (pos_map[a] - pos_map[b]) % 17)
                if dist == 1:
                    d1 += 1
                if dist <= 2:
                    d2 += 1
        return d1, d2, tot

    obs_d1, obs_d2, tot_adj = r2_adj_score(col_only)
    rng = random.Random(55)
    null_d1, null_d2 = [], []
    arr = list(col_only)
    for _ in range(1000):
        rng.shuffle(arr)
        x1, x2, _ = r2_adj_score(arr)
        null_d1.append(x1)
        null_d2.append(x2)
    print(
        f"  f66r column order vs f57v R2 adjacency (N={tot_adj} pairs, 1000x shuf): "
        f"dist==1: obs={obs_d1} vs {sum(null_d1)/1000:.2f} (p={sum(v>=obs_d1 for v in null_d1)}/1000) | "
        f"dist<=2: obs={obs_d2} vs {sum(null_d2)/1000:.2f} (p={sum(v>=obs_d2 for v in null_d2)}/1000)"
    )

    # 3b. Direct pairing of f66r.16..47 (with offsets 0, +1, +2) against 32 text lines f66r.50..81
    # Test: (i) w0 starts with sym, (ii) sym appears in line text, (iii) f57v R1/R3/R4 items aligned with R2=sym share substrings/cores with line
    r2_items = rings[2]
    r2_angles_by_sym = defaultdict(list)
    for it in r2_items:
        r2_angles_by_sym[it["text"]].append(it["mid"])
        if it["text"] in ("f", "p"):
            r2_angles_by_sym["f_or_p"].append(it["mid"])

    # Precompute for each R2 symbol the set of R1/R3/R4 word cores (M) and ends (E) near its 4 azimuths
    wheel_words_r134 = [it for r in (1, 3, 4) for it in rings[r] if it["kind"] == "word"]
    sym_wheel_cores = {}
    for sym, angs in r2_angles_by_sym.items():
        cores = set()
        for ang in angs:
            for it in wheel_words_r134:
                if ang_dist(it["mid"], ang) <= 12.0:
                    _, m, e = parse_pme(it["text"])
                    if m:
                        cores.add(m)
                    cores.add(it["text"])
        sym_wheel_cores[sym] = cores

    for offset in (0, 1, 2):
        paired_syms = col_only[offset : offset + 32]
        paired_lines = [ws for _, ws in text_lines]

        def line_scores(line_perm):
            w0_hit = 0
            in_line_cnt = 0
            wlast_hit = 0
            wheel_core_hits = 0
            for i, sym in enumerate(paired_syms):
                ws = paired_lines[line_perm[i]]
                ns = norm_r2_sym(sym)
                if ws[0].startswith(sym):
                    w0_hit += 1
                if ws[-1].endswith(sym):
                    wlast_hit += 1
                if not sym.startswith("("):
                    in_line_cnt += sum(w.count(sym) for w in ws)
                wcores = sym_wheel_cores.get(ns, set())
                if wcores:
                    for w in ws:
                        _, m, _ = parse_pme(w)
                        if w in wcores or m in wcores:
                            wheel_core_hits += 1
            return w0_hit, in_line_cnt, wlast_hit, wheel_core_hits

        ident32 = list(range(32))
        obs_l = line_scores(ident32)
        rng3 = random.Random(300 + offset)
        nl = []
        p32 = list(ident32)
        for _ in range(1000):
            rng3.shuffle(p32)
            nl.append(line_scores(p32))
        ml = [sum(r[k] for r in nl) / 1000.0 for k in range(4)]
        pl = [sum(1 for r in nl if r[k] >= obs_l[k]) for k in range(4)]
        print(
            f"  f66r col[+{offset}] vs 32 lines (1000x perm): "
            f"w0_start={obs_l[0]}({ml[0]:.2f},p={pl[0]:>4}) | "
            f"in_line={obs_l[1]}({ml[1]:.1f},p={pl[1]:>4}) | "
            f"wlast_end={obs_l[2]}({ml[2]:.2f},p={pl[2]:>4}) | "
            f"f57v_R2_cores={obs_l[3]}({ml[3]:.1f},p={pl[3]:>4})"
        )


if __name__ == "__main__":
    main()
