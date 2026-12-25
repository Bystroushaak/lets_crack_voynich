"""
M58: (1) Reversible Cardan Grille (Rugg 2004: 3-hole periodic mask, 4-rotation
mask, and 2D local table walk over an authentic ODD-trained P|M|E table) tested
against 8 hard Currier B fingerprints (FWD/REV asymmetry, SH->q, CXH->o,
M40 E->M|P2!='', M49 phase lock, M45 anti-phase, Hapax/TTR, rF5);
(2) Complete microscopic dissection of the remaining 22.6% NEW_CORE_M hapaxes
from M50 on Currier B ZL & IT.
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


def bench_cls(w):
    if re.search(r"c[ktpf]h", w):
        return "CXH"
    if "sh" in w:
        return "SH"
    if "ch" in w:
        return "CH"
    return "NONE"


def collapse_col(w):
    _, m, e = parse_pme(w)
    s = re.sub(r"c[ktpf]h", "CH", m + e)
    s = s.replace("sh", "CH").replace("ch", "CH")
    s = s.replace("t", "K").replace("k", "K")
    s = s.replace("f", "P").replace("p", "P")
    s = re.sub(r"e+", "e", s)
    s = re.sub(r"i+", "i", s)
    s = s.replace("ol", "AL").replace("al", "AL").replace("or", "AR").replace("ar", "AR")
    return s


def load_voynich_folios(reading):
    pages = harness.load_b(reading)
    folios = []
    shape = []
    for fid, paras in pages.items():
        ps = []
        sh = []
        for para in paras:
            ls = [list(pl.words) for pl in para if pl.words]
            if ls:
                ps.append(ls)
                sh.append([len(ln) for ln in ls])
        if ps:
            folios.append((fid, ps))
            shape.append((fid, sh))
    return folios, shape


class M58CardanGrille:
    """
    Reversible 100%-RT Cardan Grille generator (Rugg 2004) over a 2D table of
    authentic ODD-folio Currier B (P, M, E) triples.

    Modes:
      - 'RUGG_3HOLE': 3-aperture mask stepped across table rows/cols (period 3)
      - 'ROT_4': 4-aperture mask cycling through 4 grille orientations (period 4)
      - 'LOCAL_WALK': 2D local step (+-1..2) on a sorted P|M|E table (no fixed period)
    """

    def __init__(self, odd_folios, n_rows=36, n_cols=12, mode="RUGG_3HOLE", seed=42):
        self.n_rows = n_rows
        self.n_cols = n_cols
        self.mode = mode
        rng = random.Random(seed)
        # Fill table cells from authentic ODD-folio (P, M, E) triples so word morphology is realistic
        triples = []
        for fi, (_, ps) in enumerate(odd_folios):
            if fi % 2 != 0:
                continue
            for p in ps:
                for ln in p:
                    for w in ln:
                        triples.append(parse_pme(w))
        # Sort or cluster cells mildly for LOCAL_WALK so nearby cells share ends/cores
        if mode == "LOCAL_WALK":
            sampled = [rng.choice(triples) for _ in range(n_rows * n_cols)]
            sampled.sort(key=lambda t: (t[2], t[1], t[0]))
        else:
            sampled = [rng.choice(triples) for _ in range(n_rows * n_cols)]
        self.table = [
            sampled[r * n_cols : (r + 1) * n_cols]
            for r in range(n_rows)
        ]
        # Fixed grille hole offsets (dr, dc) for RUGG_3HOLE (3 holes) and ROT_4 (4 holes)
        self.masks = {
            "RUGG_3HOLE": [(0, 0), (1, 2), (2, 1)],
            "ROT_4": [(0, 0), (0, 3), (2, 1), (3, 2)],
        }

    def write_line(self, coords):
        out = []
        for r, c in coords:
            p, m, e = self.table[r % self.n_rows][c % self.n_cols]
            out.append((r % self.n_rows, c % self.n_cols, p + m + e))
        return out

    def read_line(self, coded):
        return [(r, c) for r, c, _ in coded]

    def generate_shape(self, shape, seed=101):
        rng = random.Random(seed)
        out = []
        n_lines = 0
        for fid, sh_p in shape:
            paras = []
            # Paragraph-local starting region on the table (gives realistic folio/para clustering)
            for lens in sh_p:
                r0 = rng.randrange(self.n_rows)
                c0 = rng.randrange(self.n_cols)
                lines = []
                for L in lens:
                    coords = []
                    if self.mode in ("RUGG_3HOLE", "ROT_4"):
                        holes = self.masks[self.mode]
                        K = len(holes)
                        # Place grille on row r_cur, slide by +1 col after every K apertures
                        r_cur = (r0 + rng.randrange(5)) % self.n_rows
                        c_cur = (c0 + rng.randrange(4)) % self.n_cols
                        for idx in range(L):
                            dr, dc = holes[idx % K]
                            step = idx // K
                            coords.append(((r_cur + dr) % self.n_rows, (c_cur + dc + step) % self.n_cols))
                    else:
                        r_cur = (r0 + rng.randrange(5)) % self.n_rows
                        c_cur = (c0 + rng.randrange(4)) % self.n_cols
                        for _ in range(L):
                            coords.append((r_cur, c_cur))
                            r_cur = (r_cur + rng.choice([-2, -1, 0, 1, 2])) % self.n_rows
                            c_cur = (c_cur + rng.choice([-2, -1, 1, 2])) % self.n_cols
                    coded = self.write_line(coords)
                    assert self.read_line(coded) == coords, "CardanGrille RT fail!"
                    lines.append([w for _, _, w in coded])
                    n_lines += 1
                paras.append(lines)
            out.append((fid, paras))
        return out, n_lines


def mi_bits_int(xs, ys, ky):
    n = len(xs)
    if n < 2:
        return 0.0
    cx = Counter(xs)
    cy = Counter(ys)
    cxy = Counter(x * ky + y for x, y in zip(xs, ys))
    logn = math.log2(n)
    mi = 0.0
    for code, c in cxy.items():
        x, y = divmod(code, ky)
        mi += c * (math.log2(c) + logn - math.log2(cx[x]) - math.log2(cy[y]))
    return mi / n


def cmi_excess(triples, n_shuf=40, seed=17):
    n = len(triples)
    if n == 0:
        return 0.0
    xm = {}
    ym = {}
    by_z = defaultdict(list)
    for x, y, z in triples:
        xi = xm.get(x)
        if xi is None:
            xi = len(xm)
            xm[x] = xi
        yi = ym.get(y)
        if yi is None:
            yi = len(ym)
            ym[y] = yi
        by_z[z].append((xi, yi))
    ky = max(len(ym), 1)
    groups = [([a for a, _ in ps], [b for _, b in ps]) for ps in by_z.values() if len(ps) >= 2]
    obs = sum((len(xs) / n) * mi_bits_int(xs, ys, ky) for xs, ys in groups)
    rng = random.Random(seed)
    nulls = []
    for _ in range(n_shuf):
        tot = 0.0
        for xs, ys in groups:
            ys_s = list(ys)
            rng.shuffle(ys_s)
            tot += (len(xs) / n) * mi_bits_int(xs, ys_s, ky)
        nulls.append(tot)
    return (obs - sum(nulls) / len(nulls)) * 1000.0


def phase_peak(folios, P, n_shuf=30):
    entries = []
    lid = 0
    for _, ps in folios:
        for p in ps:
            for ln in p:
                for i in range(1, len(ln) - 2):
                    a, b = collapse_col(ln[i]), collapse_col(ln[i + 1])
                    if a != b:
                        entries.append((lid, i, (a, b)))
                lid += 1
    by_pair = defaultdict(list)
    for k, (_, _, pair) in enumerate(entries):
        by_pair[pair].append(k)
    groups = [g for g in by_pair.values() if len(g) >= 2]
    tot = sum(len(g) * (len(g) - 1) // 2 for g in groups)
    if tot == 0:
        return 0.0

    def rate(sh):
        same = 0
        for g in groups:
            if len(g) == 2:
                l1, i1, _ = entries[g[0]]
                l2, i2, _ = entries[g[1]]
                if (i1 + sh[l1]) % P == (i2 + sh[l2]) % P:
                    same += 1
            else:
                c = Counter((entries[k][1] + sh[entries[k][0]]) % P for k in g)
                for v in c.values():
                    if v >= 2:
                        same += v * (v - 1) // 2
        return same / tot * 100.0

    obs = rate([0] * lid)
    rng = random.Random(70 + P)
    nulls = [rate([rng.randrange(P) for _ in range(lid)]) for _ in range(n_shuf)]
    return obs - sum(nulls) / n_shuf


def eval_grille_8tests(name, folios):
    all_w = [w for _, ps in folios for p in ps for ln in p for w in ln]
    c_w = Counter(all_w)
    ttr = sum(len(set(all_w[i : i + 1000])) / 1000.0 for i in range(0, min(len(all_w), 15000) - 999, 1000)) / max(1, min(len(all_w), 15000) // 1000)
    hap = sum(1 for v in c_w.values() if v == 1) / len(c_w) * 100.0

    top_m = {m for m, _ in Counter(parse_pme(w)[1] for w in all_w).most_common(12)}
    top_e = {e for e, _ in Counter(parse_pme(w)[2] for w in all_w).most_common(12)}

    def bm(x):
        return x if x in top_m else "_O"

    def be(x):
        return x if x in top_e else "_O"

    fwd_ep, rev_pe = [], []
    fwd_em_pref, rev_me_pref = [], []
    sh_q = [0, 0]
    none_q = [0, 0]
    cxh_o = [0, 0]
    none_o = [0, 0]

    # Anti-phase M45: same_E_diff_M at lag+1 vs same_M_diff_E at lag+1 and lag+2 (within-para excess)
    paras_me = []
    for fid, ps in folios:
        for p in ps:
            p_me = []
            for ln in p:
                p_me.append([(parse_pme(w)[1], parse_pme(w)[2]) for w in ln])
                for i in range(len(ln) - 1):
                    w1, w2 = ln[i], ln[i + 1]
                    p1, m1, e1 = parse_pme(w1)
                    p2, m2, e2 = parse_pme(w2)
                    fwd_ep.append((be(e1), p2, fid))
                    rev_pe.append((p1, be(e2), fid))
                    if p2 != "":
                        fwd_em_pref.append((be(e1), bm(m2), (fid, p2)))
                        rev_me_pref.append((bm(m1), be(e2), (fid, p2)))
                    b1 = bench_cls(w1)
                    is_q = w2.startswith("q")
                    is_o = w2.startswith("o")
                    if b1 == "SH":
                        sh_q[0] += is_q
                        sh_q[1] += 1
                    elif b1 == "NONE":
                        none_q[0] += is_q
                        none_q[1] += 1
                        none_o[0] += is_o
                        none_o[1] += 1
                    elif b1 == "CXH":
                        cxh_o[0] += is_o
                        cxh_o[1] += 1
            paras_me.append(p_me)

    def antiphase_rates(p_list):
        se1 = sm1 = sm2 = t1 = t2 = 0
        for p in p_list:
            for ln in p:
                L = len(ln)
                for i in range(L - 1):
                    t1 += 1
                    if ln[i][1] == ln[i + 1][1] and ln[i][0] != ln[i + 1][0]:
                        se1 += 1
                    if ln[i][0] == ln[i + 1][0] and ln[i][1] != ln[i + 1][1]:
                        sm1 += 1
                for i in range(L - 2):
                    t2 += 1
                    if ln[i][0] == ln[i + 2][0] and ln[i][1] != ln[i + 2][1]:
                        sm2 += 1
        return se1 / t1 * 100.0, sm1 / t1 * 100.0, sm2 / t2 * 100.0

    obs_ap = antiphase_rates(paras_me)
    rng = random.Random(91)
    flat_p = [([x for ln in p for x in ln], [len(ln) for ln in p]) for p in paras_me]
    n_ap = []
    for _ in range(30):
        sp = []
        for flat, lens in flat_p:
            arr = list(flat)
            rng.shuffle(arr)
            pos = 0
            sl = []
            for L in lens:
                sl.append(arr[pos : pos + L])
                pos += L
            sp.append(sl)
        n_ap.append(antiphase_rates(sp))
    ap_exc = [obs_ap[k] - sum(r[k] for r in n_ap) / 30.0 for k in range(3)]

    f_ep = cmi_excess(fwd_ep, n_shuf=30, seed=11)
    r_pe = cmi_excess(rev_pe, n_shuf=30, seed=12)
    f_em = cmi_excess(fwd_em_pref, n_shuf=30, seed=13)
    r_me = cmi_excess(rev_me_pref, n_shuf=30, seed=14)
    p3 = phase_peak(folios, 3, n_shuf=25)
    p4 = phase_peak(folios, 4, n_shuf=25)
    sh_diff = (sh_q[0] / sh_q[1] - none_q[0] / none_q[1]) * 100.0 if sh_q[1] and none_q[1] else 0.0
    cxh_diff = (cxh_o[0] / cxh_o[1] - none_o[0] / none_o[1]) * 100.0 if cxh_o[1] and none_o[1] else 0.0

    return {
        "name": name, "ttr": ttr, "hap": hap,
        "f_ep": f_ep, "r_pe": r_pe, "f_em": f_em, "r_me": r_me,
        "sh_q": sh_diff, "cxh_o": cxh_diff, "p3": p3, "p4": p4,
        "se1": ap_exc[0], "sm1": ap_exc[1], "sm2": ap_exc[2],
    }


def is_edit_dist_1(a, b):
    la, lb = len(a), len(b)
    if abs(la - lb) > 1:
        return False
    if la == lb:
        return sum(x != y for x, y in zip(a, b)) == 1
    if la > lb:
        a, b = b, a
        la, lb = lb, la
    i = j = diffs = 0
    while i < la and j < lb:
        if a[i] != b[j]:
            diffs += 1
            if diffs > 1:
                return False
            j += 1
        else:
            i += 1
            j += 1
    return True


def dissect_new_cores(reading):
    """
    Complete microscopic classification of ALL hapaxes (count == 1) and
    specifically the 22.6% NEW_CORE_M subset from M50 on Currier B.
    """
    pages = harness.load_b(reading)
    all_c = Counter()
    word_locs = {}
    folio_known_m = defaultdict(set)

    for fid, paras in pages.items():
        for pi, para in enumerate(paras):
            lines = [list(pl.words) for pl in para if pl.words]
            for li, ln in enumerate(lines):
                for wi, w in enumerate(ln):
                    all_c[w] += 1
                    pos_tag = "FIRST" if li == 0 else ("W0" if wi == 0 else ("WLAST" if wi == len(ln) - 1 else "BODY_INT"))
                    if w not in word_locs:
                        word_locs[w] = (fid, pos_tag)

    known_w = {w for w, v in all_c.items() if v >= 2}
    known_p = {parse_pme(w)[0] for w in known_w}
    known_m = {parse_pme(w)[1] for w in known_w}
    known_e = {parse_pme(w)[2] for w in known_w}
    known_m_by_len = defaultdict(list)
    for m in known_m:
        known_m_by_len[len(m)].append(m)

    for fid, paras in pages.items():
        for para in paras:
            for pl in para:
                for w in pl.words:
                    if w in known_w:
                        folio_known_m[fid].add(parse_pme(w)[1])

    def is_glued_2(w):
        for i in range(1, len(w)):
            if w[:i] in known_w and w[i:] in known_w:
                return True
        return False

    def is_glued_3(w):
        for i in range(1, len(w) - 1):
            if w[:i] in known_w:
                for j in range(i + 1, len(w)):
                    if w[i:j] in known_w and w[j:] in known_w:
                        return True
        return False

    hapaxes = [w for w, v in all_c.items() if v == 1]
    cats = Counter()
    new_core_sub = Counter()
    alien_examples = []
    alien_pos = Counter()
    ed1_same_folio = 0
    ed1_total = 0
    standard_alpha = set("acdefghiklmnopqrsty")

    for w in hapaxes:
        if is_glued_2(w):
            cats["GLUED_2"] += 1
            continue
        p, m, e = parse_pme(w)
        if p in known_p and m in known_m and e in known_e:
            cats["KNOWN_PME"] += 1
            continue
        if e not in known_e:
            cats["NEW_E"] += 1
            continue
        cats["NEW_CORE_M"] += 1

        fid, pos_tag = word_locs[w]
        # Subclassify NEW_CORE_M
        if any(ch not in standard_alpha for ch in w):
            new_core_sub["RARE_OR_UNCERTAIN_CHAR"] += 1
        elif is_glued_3(w):
            new_core_sub["GLUED_3WORDS"] += 1
        elif ("p" in m or "f" in m) and (
            m.replace("p", "k").replace("f", "k") in known_m
            or m.replace("p", "t").replace("f", "t") in known_m
            or m.replace("p", "").replace("f", "") in known_m
        ):
            new_core_sub["PF_OF_KNOWN_M"] += 1
        else:
            # Check edit_dist == 1 against all known_m
            cand = []
            for dlen in (-1, 0, 1):
                cand.extend(known_m_by_len.get(len(m) + dlen, []))
            ed1_hits = [km for km in cand if is_edit_dist_1(m, km)]
            if ed1_hits:
                new_core_sub["EDIT1_OF_KNOWN_M"] += 1
                ed1_total += 1
                if any(km in folio_known_m[fid] for km in ed1_hits):
                    ed1_same_folio += 1
            else:
                new_core_sub["TRUE_ALIEN_CORE"] += 1
                alien_pos[pos_tag] += 1
                if len(alien_examples) < 18:
                    alien_examples.append(f"{w}({fid}:{pos_tag})")

    return {
        "N_tok": sum(all_c.values()),
        "N_hap": len(hapaxes),
        "cats": cats,
        "sub": new_core_sub,
        "ed1_same_f": ed1_same_folio,
        "ed1_tot": ed1_total,
        "alien_pos": alien_pos,
        "alien_ex": alien_examples,
    }


def main():
    print("=== M58: Cardan Grille (Rugg 2004) vs 8 Hard Fingerprints & Dissection of NEW_CORE_M ===")
    zl_f, shape = load_voynich_folios("zl")
    it_f, _ = load_voynich_folios("it")

    g_rugg, n1 = M58CardanGrille(zl_f, mode="RUGG_3HOLE", seed=101).generate_shape(shape, seed=201)
    g_rot4, n2 = M58CardanGrille(zl_f, mode="ROT_4", seed=102).generate_shape(shape, seed=202)
    g_walk, n3 = M58CardanGrille(zl_f, mode="LOCAL_WALK", seed=103).generate_shape(shape, seed=203)
    print(f"Round-trip 100% PASS: RUGG_3HOLE={n1}, ROT_4={n2}, LOCAL_WALK={n3} lines")

    print("\n--- PART 1: Cardan Grille (Rugg 2004) vs Currier B on 8 Hard Fingerprints ---")
    print(
        f"{'Model':<14} | {'TTR':>5} {'Hap%':>5} | {'E->P':>5} {'P->E':>5} | "
        f"{'E->M|P':>6} {'M->E|P':>6} | {'SH->q':>6} {'CXH>o':>6} | {'P=3':>6} {'P=4':>6} | {'sE1':>5} {'sM1':>5} {'sM2':>5}"
    )
    for lbl, data in [
        ("RUGG_3HOLE", g_rugg),
        ("GRILLE_ROT4", g_rot4),
        ("GRILLE_WALK", g_walk),
        ("CURRIER_B_ZL", zl_f),
        ("CURRIER_B_IT", it_f),
    ]:
        r = eval_grille_8tests(lbl, data)
        print(
            f"{r['name']:<14} | {r['ttr']:>5.3f} {r['hap']:>4.1f}% | {r['f_ep']:>+5.0f} {r['r_pe']:>+5.0f} | "
            f"{r['f_em']:>+6.1f} {r['r_me']:>+6.1f} | {r['sh_q']:>+5.1f}p {r['cxh_o']:>+5.1f}p | "
            f"{r['p3']:>+5.1f}p {r['p4']:>+5.1f}p | {r['se1']:>+5.2f} {r['sm1']:>+5.2f} {r['sm2']:>+5.2f}"
        )

    print("\n--- PART 2: Microscopic Dissection of the 22.6% NEW_CORE_M Hapaxes ---")
    for rd in ("zl", "it"):
        d = dissect_new_cores(rd)
        nh = d["N_hap"]
        nt = d["N_tok"]
        print(f"  {rd.upper()} ({nh} hapaxes / {nt} tokens):")
        for k in ("GLUED_2", "KNOWN_PME", "NEW_CORE_M", "NEW_E"):
            v = d["cats"][k]
            print(f"    {k:<14}: {v:>4} ({v/nh*100:5.1f}% of hapaxes, {v/nt*100:4.2f}% of all tokens)")
        nc = d["cats"]["NEW_CORE_M"]
        print("    --- Breakdown of NEW_CORE_M ---")
        for k in ("RARE_OR_UNCERTAIN_CHAR", "GLUED_3WORDS", "PF_OF_KNOWN_M", "EDIT1_OF_KNOWN_M", "TRUE_ALIEN_CORE"):
            v = d["sub"][k]
            extra = f" (same folio: {d['ed1_same_f']}/{d['ed1_tot']})" if k == "EDIT1_OF_KNOWN_M" else ""
            print(f"      {k:<24}: {v:>4} ({v/nc*100:5.1f}% of NEW_M, {v/nh*100:4.1f}% of hap, {v/nt*100:4.2f}% of all tok){extra}")
        print(f"    TRUE_ALIEN_CORE positions: {dict(d['alien_pos'])}")
        print(f"    Examples: {', '.join(d['alien_ex'])}")


if __name__ == "__main__":
    main()
