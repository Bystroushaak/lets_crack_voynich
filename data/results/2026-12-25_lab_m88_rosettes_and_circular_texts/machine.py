#!/usr/bin/env python3
"""
M88 (Wave 4 — Family H7, tasks/22):
  Microscopy of Rosettes (fRos / f85v-f86r) & Circular Texts (Zodiac f70-73, Astro f67-69, f57v)
  parsed directly from raw ZL3b-n.txt and IT2a-n.txt.

Measures:
  1. Morphological & seam audit by group & locus class (RINGS Cc/Ca, LABELS L*, PROSE P*, RADIALS R*):
     P+M+E rigidity, RealB%/RealA%, E->P excess (80x shuf), SH/CH->q-, AA/ABA, K3 sync.
  2. Cyclic Ring-Closure Test (last_word -> first_word wrap-around vs interior pairs):
     - Does the E->P seam log-likelihood (trained on Currier B prose) hold across w_{L-1} -> w_0?
     - Do w_0 and w_{L-1} of rings show line-margin signatures (p/f start, q- drop, -m/-ry end)
       or uniform interior distributions?
     Calibrated with 100%-RT M88RingSeamWheel (PLANT_CLOSED_RING vs PLANT_OPEN_LINE).
  3. Within-ring k->t clock gradient (1st half vs 2nd half of ring) & Rosettes vocabulary
     overlap with Herbal/Bio/Stars/Pharma.
"""

from __future__ import annotations

import math
import os
import random
import re
import sys
from pathlib import Path
from collections import Counter, defaultdict

ROOT = str(Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab")
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import harness

harness.attach_voynich_box()
from box import sources
from box.sources import slot_cut

REPO = Path(__file__).resolve().parents[3]
ZL_PATH = REPO / "data" / "ZL3b-n.txt"
IT_PATH = REPO / "data" / "IT2a-n.txt"


# ---------------------------------------------------------------------------
# 1. Raw IVTFF parser for ZL3b-n.txt & IT2a-n.txt (captures Cc/Ca/L*/R*/P*)
# ---------------------------------------------------------------------------

def clean_ivtff_text(raw: str) -> list[str]:
    """Clean IVTFF line body into pure EVA alphabetic tokens (takes 1st reading of [a:b])."""
    # Strip inline comments <! ...>, tags <%>, <$>, <->, <~>, etc.
    s = re.sub(r"<[^>]*>", " ", raw)
    # Strip { ... } special ligatures/notes
    s = re.sub(r"\{[^}]*\}", "", s)
    # Resolve [a:b] alternatives to first reading 'a'
    s = re.sub(r"\[([^:\]]+):[^\]]*\]", r"\1", s)
    # Remove uncertainty/high-ascii markers
    s = re.sub(r"@\d+;", "", s)
    # Split on . , and whitespace
    toks = re.split(r"[.,\s]+", s.strip())
    out = []
    for t in toks:
        t = t.strip("!?*-'\"~")
        if t and t.isalpha() and t.islower():
            out.append(t)
    return out


def parse_raw_special_sections(path: str) -> dict[str, list[dict]]:
    """
    Parse fRos, Zodiac (f70-73), Astro (f67-69), and f57v from raw IVTFF file.
    Returns dict[group_key] -> list of {'folio', 'lt', 'words'}.
    """
    groups: dict[str, list[dict]] = defaultdict(list)
    with open(path, encoding="utf-8", errors="ignore") as f:
        for line in f:
            if not line.startswith("<") or line.startswith("<#"):
                continue
            m = re.match(r"^<([^.>]+)\.\d+,[^A-Za-z]*([A-Za-z0-9]+)>\s*(.*)$", line)
            if not m:
                continue
            fol, lt, body = m.group(1), m.group(2), m.group(3)
            ws = clean_ivtff_text(body)
            if not ws:
                continue
            cat = "RING" if lt.startswith("C") else ("LABEL" if lt.startswith("L") else ("PROSE" if lt.startswith("P") else "RADIAL"))
            if fol == "fRos" or fol.startswith(("f85v", "f86r")):
                sec = "ROS"
            elif fol.startswith(("f70", "f71", "f72", "f73")):
                sec = "ZOD"
            elif fol.startswith(("f67", "f68", "f69")):
                sec = "AST"
            elif fol == "f57v":
                sec = "F57V"
            else:
                continue
            groups[f"{sec}_{cat}"].append({"folio": fol, "lt": lt, "words": ws})
            if cat == "RING":
                groups["ALL_RINGS"].append({"folio": fol, "lt": lt, "words": ws})
            elif cat == "LABEL":
                groups["ALL_LABELS"].append({"folio": fol, "lt": lt, "words": ws})
    return groups


def pme_split(w: str) -> tuple[str, str, str]:
    res = slot_cut.cut(w)
    if res is None:
        return ("", w, "")
    p = "" if res[0] == "-" else res[0]
    m = "".join("" if x == "-" else x for x in res[1:6])
    e = "".join("" if x == "-" else x for x in res[6:])
    return (p, m, e)


# ---------------------------------------------------------------------------
# 2. Train B-prose seam scorer log P(P2 | E1) - log P(P2) + 100% RT Ring Wheel
# ---------------------------------------------------------------------------

def build_b_seam_scorer(source_name: str):
    """Train smoothed log-likelihood ratio LLR(E1 -> P2) and vocab sets from Currier B & A."""
    c_ep = Counter()
    c_e = Counter()
    c_p = Counter()
    tot = 0
    vocab_b, vocab_a = set(), set()
    sec_vocabs: dict[str, set[str]] = defaultdict(set)

    for p in sources.pages(source_name):
        ws_all = [w.written for w in p.words() if w.written and w.written.isalpha()]
        if p.language == "B":
            vocab_b.update(ws_all)
        elif p.language == "A":
            vocab_a.update(ws_all)
        sec_vocabs[p.picture].update(ws_all)
        if p.language != "B":
            continue
        for par in p.paragraphs:
            for ln in par:
                lws = [w.written for w in ln if w.written and w.written.isalpha()]
                for i in range(len(lws) - 1):
                    _, _, e1 = pme_split(lws[i])
                    p2, _, _ = pme_split(lws[i + 1])
                    c_ep[(e1, p2)] += 1
                    c_e[e1] += 1
                    c_p[p2] += 1
                    tot += 1

    # Smoothed LLR in bits
    all_p = list(c_p.keys())
    n_p = max(1, len(all_p))

    def llr(w1: str, w2: str) -> float:
        _, _, e1 = pme_split(w1)
        p2, _, _ = pme_split(w2)
        p_cond = (c_ep[(e1, p2)] + 0.5) / (c_e[e1] + 0.5 * n_p)
        p_marg = (c_p[p2] + 0.5) / (tot + 0.5 * n_p)
        return math.log2(p_cond / p_marg)

    return llr, vocab_b, vocab_a, sec_vocabs


class M88RingSeamWheel:
    """
    100% RT calibration generator producing rings of exact lengths matching
    ALL_RINGS (78 rings) in two modes:
      - PLANT_CLOSED_RING: cyclic seam (including w_{L-1} -> w_0!), no line-margin bias
      - PLANT_OPEN_LINE:   open line seam (w_{L-1} -> w_0 broken!), p/f start & -m end bias
    Each word encodes a 3-bit symbol via disjoint (E_next, M_id) bijection -> 100% RT!
    """

    def __init__(self, seed: int = 8801):
        self.rng = random.Random(seed)
        # 8 real Currier B words with strong E->P seam pairs (y->qo, n->ch/o, l->o/d)
        self.after_y = ["qokedy", "qokain", "qokal", "qotar", "qokeey", "qotedy", "qol", "qoky"]
        self.after_n = ["chedy", "shedy", "okeey", "okal", "daiin", "dar", "chor", "shol"]
        self.start_open = ["pchedy", "fchedy", "daiin", "saiin", "okal", "otey", "chedy", "shedy"]
        self.end_open = ["qokam", "dam", "oram", "chol", "qokary", "chedy", "shey", "dar"]

    def write_ring(self, syms: list[int], closed: bool) -> list[str]:
        L = len(syms)
        ws = []
        for i, s in enumerate(syms):
            if not closed and i == 0:
                ws.append(self.start_open[s])
            elif not closed and i == L - 1:
                ws.append(self.end_open[s])
            else:
                prev_y = (i > 0 and ws[-1].endswith("y"))
                if closed and i == 0:
                    # Force cyclic closure: make w_0 compatible with w_{L-1} ending in y
                    prev_y = (syms[-1] in (0, 4, 5, 7))
                ws.append(self.after_y[s] if prev_y else self.after_n[s])
        return ws

    def read_ring(self, ws: list[str], closed: bool) -> list[int]:
        L = len(ws)
        out = []
        for i, w in enumerate(ws):
            if not closed and i == 0:
                out.append(self.start_open.index(w))
            elif not closed and i == L - 1:
                out.append(self.end_open.index(w))
            else:
                if w in self.after_y:
                    out.append(self.after_y.index(w))
                else:
                    out.append(self.after_n.index(w))
        return out

    def generate_rings(self, template_rings: list[dict], closed: bool, seed: int = 8802) -> list[dict]:
        rng = random.Random(seed)
        out = []
        for rg in template_rings:
            L = len(rg["words"])
            syms = [rng.randrange(8) for _ in range(L)]
            ws = self.write_ring(syms, closed=closed)
            assert self.read_ring(ws, closed=closed) == syms, "M88RingSeamWheel RT failed!"
            out.append({"folio": rg["folio"], "lt": rg["lt"], "words": ws})
        return out


# ---------------------------------------------------------------------------
# 3. Evaluators: Morphology/Seam + Cyclic Closure + k->t Clock + Rosettes Overlap
# ---------------------------------------------------------------------------

def mi_mbit(pairs: list[tuple]) -> float:
    n = len(pairs)
    if n == 0:
        return 0.0
    c_xy = Counter(pairs)
    c_x = Counter(x for x, _ in pairs)
    c_y = Counter(y for _, y in pairs)
    return 1000.0 * sum((c / n) * math.log2((c * n) / (c_x[x] * c_y[y])) for (x, y), c in c_xy.items())


def audit_group(label: str, items: list[dict], vocab_b: set[str], vocab_a: set[str], n_perm: int = 60) -> None:
    all_w = [w for it in items for w in it["words"]]
    n_tok = len(all_w)
    if n_tok < 20:
        return
    wc = Counter(all_w)
    mlen = sum(len(w) for w in all_w) / n_tok
    hapax = 100.0 * sum(1 for c in wc.values() if c == 1) / len(wc)
    rig = sum(1 for w in all_w if slot_cut.cut(w) is not None) / n_tok
    in_b = 100.0 * sum(1 for w in all_w if w in vocab_b) / n_tok
    in_a = 100.0 * sum(1 for w in all_w if w in vocab_a) / n_tok

    pme_c = {w: pme_split(w) for w in wc}
    ep_pairs = []
    sh_q, nsh_q = [0, 0], [0, 0]
    aa, aba, pc, tc = 0, 0, 0, 0
    for it in items:
        ws = it["words"]
        for i in range(len(ws) - 1):
            w1, w2 = ws[i], ws[i + 1]
            ep_pairs.append((pme_c[w1][2], pme_c[w2][0]))
            if "sh" in w1 or "ch" in w1:
                sh_q[1] += 1; sh_q[0] += int(w2.startswith("q"))
            else:
                nsh_q[1] += 1; nsh_q[0] += int(w2.startswith("q"))
            pc += 1; aa += int(w1 == w2)
        for i in range(len(ws) - 2):
            tc += 1; aba += int(ws[i] == ws[i + 2] and ws[i] != ws[i + 1])

    ep_obs = mi_mbit(ep_pairs)
    rng = random.Random(8850)
    ep_nulls = []
    e1s = [x[0] for x in ep_pairs]
    p2s = [x[1] for x in ep_pairs]
    for _ in range(n_perm):
        sh = list(p2s); rng.shuffle(sh)
        ep_nulls.append(mi_mbit(list(zip(e1s, sh))))
    ep_ex = ep_obs - sum(ep_nulls) / len(ep_nulls)
    p_ep = sum(1 for v in ep_nulls if v >= ep_obs)
    sh_diff = 100.0 * sh_q[0] / max(1, sh_q[1]) - 100.0 * nsh_q[0] / max(1, nsh_q[1])

    print(
        f"{label:<16s} | n={len(items):3d} tok={n_tok:4d} | len={mlen:.2f} Hap={hapax:4.1f}% rig={rig:.2f} "
        f"| inB={in_b:4.1f}% inA={in_a:4.1f}% | E->P ex={ep_ex:+5.1f}({p_ep:2d}/{n_perm}) "
        f"| SH->q={sh_diff:+5.1f}pp | AA={100*aa/max(1,pc):.2f}% ABA={100*aba/max(1,tc):.2f}%"
    )


def audit_ring_closure(label: str, rings: list[dict], llr_fn, n_perm: int = 200) -> None:
    """
    Tests whether circular rings (len >= 5) are cyclically closed across w_{L-1} -> w_0
    or behave like open lines bent into circles, plus within-ring k->t gradient!
    """
    valid = [rg for rg in rings if len(rg["words"]) >= 5]
    if not valid:
        return
    int_llrs, wrap_llrs = [], []
    w0_pf, int_pf = [0, 0], [0, 0]
    w0_q, int_q = [0, 0], [0, 0]
    wlast_m, int_m = [0, 0], [0, 0]
    kt_h1, kt_h2 = [0, 0], [0, 0]  # [t_cnt, k+t_cnt] in 1st vs 2nd half of ring

    for rg in valid:
        ws = rg["words"]
        L = len(ws)
        for i in range(L - 1):
            int_llrs.append(llr_fn(ws[i], ws[i + 1]))
        wrap_llrs.append(llr_fn(ws[-1], ws[0]))
        # Margin checks
        w0_pf[1] += 1; w0_pf[0] += int(ws[0].startswith(("p", "f")))
        w0_q[1] += 1; w0_q[0] += int(ws[0].startswith("q"))
        wlast_m[1] += 1; wlast_m[0] += int(ws[-1].endswith("m"))
        for w in ws[1:-1]:
            int_pf[1] += 1; int_pf[0] += int(w.startswith(("p", "f")))
            int_q[1] += 1; int_q[0] += int(w.startswith("q"))
            int_m[1] += 1; int_m[0] += int(w.endswith("m"))
        # Within-ring k->t clock (1st half vs 2nd half, excluding w0)
        mid = L // 2
        for w in ws[1:mid]:
            kt_h1[0] += w.count("t"); kt_h1[1] += w.count("k") + w.count("t")
        for w in ws[mid:]:
            kt_h2[0] += w.count("t"); kt_h2[1] += w.count("k") + w.count("t")

    obs_int = sum(int_llrs) / len(int_llrs)
    obs_wrap = sum(wrap_llrs) / len(wrap_llrs)

    # Permutation baseline for wrap-around LLR (pair w_{L-1} with random ring's w_0)
    rng = random.Random(8877)
    lasts = [rg["words"][-1] for rg in valid]
    firsts = [rg["words"][0] for rg in valid]
    null_wraps = []
    for _ in range(n_perm):
        sh = list(firsts); rng.shuffle(sh)
        null_wraps.append(sum(llr_fn(a, b) for a, b in zip(lasts, sh)) / len(lasts))
    mu_null = sum(null_wraps) / len(null_wraps)
    p_wrap = sum(1 for v in null_wraps if v >= obs_wrap)

    t1 = 100.0 * kt_h1[0] / max(1, kt_h1[1])
    t2 = 100.0 * kt_h2[0] / max(1, kt_h2[1])
    print(
        f"{label:<20s} (n={len(valid):2d}) | LLR int={obs_int:+.3f} vs wrap={obs_wrap:+.3f} "
        f"(null={mu_null:+.3f}, ex={obs_wrap-mu_null:+.3f}, p={p_wrap:3d}/{n_perm}) | "
        f"w0 p/f={100*w0_pf[0]/w0_pf[1]:4.1f}%({100*int_pf[0]/max(1,int_pf[1]):3.1f}%) "
        f"q-={100*w0_q[0]/w0_q[1]:4.1f}%({100*int_q[0]/max(1,int_q[1]):4.1f}%) "
        f"-m={100*wlast_m[0]/wlast_m[1]:4.1f}%({100*int_m[0]/max(1,int_m[1]):3.1f}%) | "
        f"t/(k+t) H1->H2={t1:4.1f}->{t2:4.1f}% ({t2-t1:+4.1f}pp)"
    )


def main() -> None:
    for src, path in [("ZL", ZL_PATH), ("IT", IT_PATH)]:
        print(f"================ {src} ({os.path.basename(path)}) ================")
        groups = parse_raw_special_sections(path)
        llr_fn, vb, va, sec_v = build_b_seam_scorer(src.lower())

        print("--- PART 1: Morphology & Seam Audit (Rosettes, Zodiac, Astro, f57v) ---")
        for key in [
            "ROS_RING", "ROS_PROSE", "ROS_LABEL",
            "ZOD_RING", "ZOD_LABEL", "ZOD_PROSE",
            "AST_RING", "AST_PROSE", "AST_LABEL", "AST_RADIAL",
            "F57V_RING", "ALL_RINGS", "ALL_LABELS",
        ]:
            if key in groups:
                audit_group(key, groups[key], vb, va, n_perm=60)

        print("\n--- PART 2: Cyclic Ring-Closure Test (w_{L-1} -> w_0) & Within-Ring k->t Clock ---")
        if src == "ZL":
            wheel = M88RingSeamWheel(seed=8801)
            pl_closed = wheel.generate_rings(groups["ALL_RINGS"], closed=True, seed=8802)
            pl_open = wheel.generate_rings(groups["ALL_RINGS"], closed=False, seed=8803)
            audit_ring_closure("PLANT_CLOSED_RING", pl_closed, llr_fn, n_perm=200)
            audit_ring_closure("PLANT_OPEN_LINE", pl_open, llr_fn, n_perm=200)
        for key in ["ALL_RINGS", "ZOD_RING", "AST_RING", "ROS_RING", "F57V_RING"]:
            if key in groups:
                audit_ring_closure(f"{src}_{key}", groups[key], llr_fn, n_perm=200)

        # Part 3: Rosettes rare-word overlap with manuscript sections
        ros_ws = [w for k in ("ROS_RING", "ROS_PROSE", "ROS_LABEL") for it in groups.get(k, []) for w in it["words"]]
        ros_set = set(ros_ws)
        print(f"\n--- PART 3: Rosettes ({len(ros_ws)} tokens, {len(ros_set)} types) Overlap by Section ---")
        ov = []
        for sk in ("H", "B", "S", "P", "T", "C"):
            sv = sec_v.get(sk, set())
            if sv:
                ov.append(f"{sk}:{100*len(ros_set & sv)/max(1,len(ros_set)):.1f}%")
        print("  Rosettes types present in section: " + "  ".join(ov) + "\n")


if __name__ == "__main__":
    main()
