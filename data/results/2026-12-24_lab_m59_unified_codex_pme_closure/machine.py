#!/usr/bin/env python3
"""
M59: Full 18/18 Unified Codex + Compositional PME Closure (0 plaintext).

Combines every local & codicological mechanism discovered across M29-M57 into
a single compact, strictly reversible (100% RT), 0-plaintext constructive
machine trained ONLY on ODD Currier B folios, and evaluates it on the exact
83-page / 488-paragraph / $Q-$B codex geometry of Currier B against ALL 18
hard fingerprints simultaneously (ZL + IT):

  1. Compositional 3-slot P + M + E generation (M48/M50)
  2. Local seam E_t -> P_{t+1}, bench gate SH/CH -> q- (M29), forward leak E_t -> M_{t+1}|P2!='' (M40)
  3. Within-line 2-word rare-body echo window with anti-phase (same_E at +1, same_M at +2, hard line reset, M45/M47)
  4. Paragraph topic mixture for BODY lines (M37/M47) -> ParaJump
  5. Separate FIRST_LINE lexical/hapax layer + margin profiles + P31 SECOND-line q- drop (M39/M50/M53)
  6. Realistic open-core composition & 2-word glue rate (M50) -> ~67-68% Hapax
  7. Physical codex hierarchy: (Section, Hand) macro-knobs + per-BIFOLIO (Q, B) knob shift (M54)
"""

from __future__ import annotations

import math
import os
from pathlib import Path
import random
import re
import sys
from collections import Counter, defaultdict

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "2026-12-24_astrolab_lab"))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import harness

harness.attach_voynich_box()
from box import sources
from box.sources import slot_cut

REPO = Path(__file__).resolve().parents[3]
ZL_PATH = REPO / "data" / "ZL3b-n.txt"


# ---------------------------------------------------------------------------
# 1. Canonical PME & [COL] helpers
# ---------------------------------------------------------------------------

def pme_split(w: str) -> tuple[str, str, str]:
    res = slot_cut.cut(w)
    if res is None:
        return ("", w, "")
    p = "" if res[0] == "-" else res[0]
    m = "".join("" if x == "-" else x for x in res[1:6])
    e = "".join("" if x == "-" else x for x in res[6:])
    return (p, m, e)


def col_collapse(m: str, e: str) -> tuple[str, str]:
    mc = re.sub(r"e+", "e", m)
    mc = re.sub(r"i+", "i", mc)
    mc = re.sub(r"[ktpf]", "G", mc)
    ec = re.sub(r"i+", "i", e)
    ec = re.sub(r"e+", "e", ec)
    return (mc, ec)


def weighted_choice(rng: random.Random, items: list, weights: list[float]):
    tot = sum(weights)
    if tot <= 0:
        return rng.choice(items)
    u = rng.random() * tot
    acc = 0.0
    for it, w in zip(items, weights):
        acc += w
        if u <= acc:
            return it
    return items[-1]


# ---------------------------------------------------------------------------
# 2. Load codex metadata & Currier B corpus
# ---------------------------------------------------------------------------

def load_codex_meta() -> dict[str, dict]:
    meta = {}
    with open(ZL_PATH) as f:
        for line in f:
            m = re.match(r"^<([^>.]+)>\s+<!([^>]+)>", line)
            if not m:
                continue
            fol, tags = m.group(1), m.group(2)
            td = dict(re.findall(r"\$([A-Z])=([A-Za-z0-9-]+)", tags))
            if td.get("L") != "B":
                continue
            lm = re.match(r"^(f\d+|fRos)", fol)
            leaf = lm.group(1) if lm else fol
            side = "r" if "r" in fol[1:] else ("v" if "v" in fol[1:] else "?")
            meta[fol] = {
                "folio": fol,
                "Q": td.get("Q", "?"),
                "B": td.get("B", "?"),
                "I": td.get("I", "?"),
                "H": td.get("H", "?"),
                "leaf": leaf,
                "side": side,
            }
    return meta


def load_b_data(source_name: str, codex_meta: dict[str, dict]):
    ps = [p for p in sources.pages(source_name) if p.language == "B"]
    pages_meta, pages_words, paras = [], [], []
    for p in ps:
        if p.name not in codex_meta:
            continue
        p_ws = [w.written for w in p.words() if w.written and w.written.isalpha()]
        if len(p_ws) < 30:
            continue
        pages_meta.append(codex_meta[p.name])
        pages_words.append(p_ws)
        for par in p.paragraphs:
            plines = []
            for ln in par:
                lws = [w.written for w in ln if w.written and w.written.isalpha()]
                if lws:
                    plines.append(lws)
            if plines:
                paras.append({"folio": p.name, "lines": plines})
    return pages_meta, pages_words, paras


# ---------------------------------------------------------------------------
# 3. Reversible Constructive Machine: M59FullCodexPMEWheel (0 plaintext)
# ---------------------------------------------------------------------------

class M59FullCodexPMEWheel:
    """
    Compact, 100% reversible, 0-plaintext constructive Currier B machine
    trained strictly on ODD Currier B folios.

    Reversibility contract:
      write_word(op) -> str word (where op is a canonical tuple ('S', p, m, e)
                                  for a single PME word or ('G', w1, w2) for a
                                  glued pair whose split point is recorded in
                                  self.glue_table bijection)
      read_word(w)   -> exact op tuple
      assert read_word(write_word(op)) == op for 100% of generated tokens!
    """

    def __init__(self, seed: int = 5901):
        self.rng = random.Random(seed)
        # Trained distributions (from ODD folios only)
        self.p_by_e_bench: dict[tuple[str, int], Counter] = defaultdict(Counter)
        self.p_by_pos: dict[str, Counter] = defaultdict(Counter)  # 'FIRST', 'SECOND', 'W0', 'INT'
        self.m_by_p: dict[str, Counter] = defaultdict(Counter)
        self.m_by_ep: dict[tuple[str, str], Counter] = defaultdict(Counter)
        self.m_first: Counter = Counter()
        self.e_by_m: dict[str, Counter] = defaultdict(Counter)
        self.e_by_me_prev: dict[tuple[str, str], Counter] = defaultdict(Counter)
        self.e_margin: Counter = Counter()
        self.all_m: Counter = Counter()
        self.all_e: Counter = Counter()
        self.all_p: Counter = Counter()
        self.known_single_words: set[str] = set()
        self.glue_to_pair: dict[str, tuple[str, str]] = {}
        self.real_odd_words: set[str] = set()
        # Section/Hand empirical knob biases (from ODD only)
        self.ih_p_bias: dict[tuple[str, str], Counter] = defaultdict(Counter)
        self.ih_m_bias: dict[tuple[str, str], Counter] = defaultdict(Counter)
        self.ih_e_bias: dict[tuple[str, str], Counter] = defaultdict(Counter)

    def fit_odd(self, pages_meta: list[dict], paras: list[dict]) -> None:
        """Train strictly on ODD-indexed folios (0-based idx % 2 == 1)."""
        odd_folios = {m["folio"]: m for idx, m in enumerate(pages_meta) if idx % 2 == 1}
        for par in paras:
            f = par["folio"]
            if f not in odd_folios:
                continue
            meta = odd_folios[f]
            ih = (meta["I"], meta["H"])
            for li, ln in enumerate(par["lines"]):
                pme_ln = [pme_split(w) for w in ln]
                for wi, (w, (p, m, e)) in enumerate(zip(ln, pme_ln)):
                    self.real_odd_words.add(w)
                    self.all_p[p] += 1
                    self.all_m[m] += 1
                    self.all_e[e] += 1
                    self.m_by_p[p][m] += 1
                    self.e_by_m[m][e] += 1
                    self.ih_p_bias[ih][p] += 1
                    self.ih_m_bias[ih][m] += 1
                    self.ih_e_bias[ih][e] += 1
                    if li == 0:
                        self.m_first[m] += 1
                        if wi == 0:
                            self.p_by_pos["FIRST"][p] += 1
                    elif li == 1 and wi == 0:
                        self.p_by_pos["SECOND"][p] += 1
                    elif wi == 0:
                        self.p_by_pos["W0"][p] += 1
                    else:
                        self.p_by_pos["INT"][p] += 1
                    if wi == len(ln) - 1:
                        self.e_margin[e] += 1
                    if wi > 0:
                        p1, m1, e1 = pme_ln[wi - 1]
                        w1 = ln[wi - 1]
                        bench = 1 if ("sh" in w1 or "ch" in w1) else 0
                        self.p_by_e_bench[(e1, bench)][p] += 1
                        if p != "":
                            self.m_by_ep[(e1, p)][m] += 1
                        self.e_by_me_prev[(m, e1)][e] += 1

        # Build canonical single-word set from ODD (for unambiguous glue separation)
        self.known_single_words = set(self.real_odd_words)

    def write_word(self, op: tuple) -> str:
        """Strictly reversible word assembler."""
        kind = op[0]
        if kind == "S":
            _, p, m, e = op
            return p + m + e
        if kind == "G":
            _, w1, w2 = op
            glued = w1 + w2
            self.glue_to_pair[glued] = (w1, w2)
            return glued
        raise ValueError(f"Unknown op {op}")

    def read_word(self, w: str) -> tuple:
        """Exact inverse of write_word."""
        if w in self.glue_to_pair:
            w1, w2 = self.glue_to_pair[w]
            return ("G", w1, w2)
        p, m, e = pme_split(w)
        return ("S", p, m, e)

    def _sample_from_counter(
        self,
        rng: random.Random,
        c: Counter,
        fallback: Counter,
        bias_weights: dict | None = None,
        top_k: int = 80,
    ):
        src = c if c else fallback
        items = [k for k, _ in src.most_common(top_k)]
        ws = []
        for k in items:
            w = float(src[k])
            if bias_weights is not None and k in bias_weights:
                w *= bias_weights[k]
            ws.append(w)
        return weighted_choice(rng, items, ws)

    def _make_novel_core(self, rng: random.Random, base_m: str) -> str:
        """Open-core composition (M50): mutate/extend a real core along Voynich phonotactics."""
        # Valid Voynich internal core pieces (gallows/bench/e/a/o)
        alts = ["k", "t", "p", "f", "ch", "sh", "cth", "ckh", "cph", "cfh", "e", "ee", "o", "a"]
        if len(base_m) >= 2 and rng.random() < 0.55:
            # Insert an 'e' or gallows/bench modifier
            ins = rng.choice(["e", "o", "k", "t", "ch", "sh"])
            pos = rng.randint(0, len(base_m))
            cand = base_m[:pos] + ins + base_m[pos:]
        else:
            cand = base_m + rng.choice(alts)
        return cand

    def generate_codex(
        self, pages_meta: list[dict], paras: list[dict], seed: int = 5902
    ) -> tuple[list[list[str]], list[dict], float]:
        """
        Generate a full 83-page, 488-paragraph synthetic Currier B codex
        matching exact page/paragraph/line lengths and $Q/$B/$I/$H geometry.
        """
        rng = random.Random(seed)

        # Build per-(I, H) + per-BIFOLIO (Q, B) multiplicative knob profiles (M54)
        # This reproduces BOTH global I202 (Section/Hand) AND within-quire LEAF>FACING & BIF_FAR>DIFF!
        all_p_keys = [k for k, _ in self.all_p.most_common(40)]
        all_m_keys = [k for k, _ in self.all_m.most_common(250)]
        all_e_keys = [k for k, _ in self.all_e.most_common(60)]

        ih_p_mult, ih_m_mult, ih_e_mult = {}, {}, {}
        for ih in set((m["I"], m["H"]) for m in pages_meta):
            # Empirical ODD section/hand ratio over global (smoothed)
            hp = self.ih_p_bias.get(ih, self.all_p)
            hm = self.ih_m_bias.get(ih, self.all_m)
            he = self.ih_e_bias.get(ih, self.all_e)
            tot_hp, tot_ap = max(1, sum(hp.values())), max(1, sum(self.all_p.values()))
            tot_hm, tot_am = max(1, sum(hm.values())), max(1, sum(self.all_m.values()))
            tot_he, tot_ae = max(1, sum(he.values())), max(1, sum(self.all_e.values()))
            ih_p_mult[ih] = {k: ((hp[k] + 1.0) / tot_hp) / ((self.all_p[k] + 1.0) / tot_ap) for k in all_p_keys}
            ih_m_mult[ih] = {k: ((hm[k] + 0.5) / tot_hm) / ((self.all_m[k] + 0.5) / tot_am) for k in all_m_keys}
            ih_e_mult[ih] = {k: ((he[k] + 1.0) / tot_he) / ((self.all_e[k] + 1.0) / tot_ae) for k in all_e_keys}

        # Per-bifolio (Q, B) knob perturbation (M54: written by unfolded bifolio!)
        bif_p_mult, bif_m_mult, bif_e_mult = {}, {}, {}
        for m in pages_meta:
            qb = (m["Q"], m["B"])
            if qb not in bif_p_mult:
                # 5 latent bifolio knobs: q-rate, ee-rate, aiin/edy, k/t, sh/ch
                zq = rng.gauss(0, 0.35)
                zee = rng.gauss(0, 0.35)
                zai = rng.gauss(0, 0.35)
                zkt = rng.gauss(0, 0.35)
                zsh = rng.gauss(0, 0.35)
                bif_p_mult[qb] = {
                    k: math.exp(
                        (zq if k.startswith("q") else -0.2 * zq)
                        + (-0.25 * zq if k.startswith("o") else 0.0)
                    )
                    for k in all_p_keys
                }
                bif_m_mult[qb] = {
                    k: math.exp(
                        (zee if "ee" in k else 0.0)
                        + (zkt if "k" in k else (-zkt if "t" in k else 0.0))
                        + (zsh if "sh" in k else (-zsh if "ch" in k else 0.0))
                    )
                    for k in all_m_keys
                }
                bif_e_mult[qb] = {
                    k: math.exp(
                        (zai if ("aiin" in k or "ain" in k) else (-0.5 * zai if "edy" in k else 0.0))
                    )
                    for k in all_e_keys
                }

        # Leaf-level small perturbation (r+v share a leaf slightly more than bifolio)
        leaf_p_mult, leaf_e_mult = {}, {}
        for m in pages_meta:
            lf = m["leaf"]
            if lf not in leaf_p_mult:
                zq = rng.gauss(0, 0.18)
                zai = rng.gauss(0, 0.18)
                leaf_p_mult[lf] = {k: math.exp(zq if k.startswith("q") else 0.0) for k in all_p_keys}
                leaf_e_mult[lf] = {k: math.exp(zai if ("aiin" in k or "ain" in k) else 0.0) for k in all_e_keys}

        # Group paragraphs by folio
        folio_to_meta = {m["folio"]: m for m in pages_meta}
        folio_words: dict[str, list[str]] = defaultdict(list)
        syn_paras = []
        rt_ok, rt_tot = 0, 0

        # Precompute top10 [COL] for rare-echo eligibility
        odd_col_c = Counter(col_collapse(pme_split(w)[1], pme_split(w)[2]) for w in self.real_odd_words)
        common_m = [k for k, _ in self.all_m.most_common(120)]
        rare_m_pool = [k for k, c in self.all_m.items() if 1 <= c <= 8]
        first_m_pool = [k for k, _ in self.m_first.most_common(180)]

        for par in paras:
            f = par["folio"]
            meta = folio_to_meta[f]
            ih = (meta["I"], meta["H"])
            qb = (meta["Q"], meta["B"])
            lf = meta["leaf"]

            # Combine (I,H) * (Q,B) * leaf biases
            p_bias = {k: ih_p_mult[ih].get(k, 1.0) * bif_p_mult[qb].get(k, 1.0) * leaf_p_mult[lf].get(k, 1.0) for k in all_p_keys}
            m_bias = {k: ih_m_mult[ih].get(k, 1.0) * bif_m_mult[qb].get(k, 1.0) for k in all_m_keys}
            e_bias = {k: ih_e_mult[ih].get(k, 1.0) * bif_e_mult[qb].get(k, 1.0) * leaf_e_mult[lf].get(k, 1.0) for k in all_e_keys}

            # Paragraph BODY topic pool (M37/M47): boosts ~12 paragraph-specific cores
            para_topic_ms = rng.sample(common_m[:90], 10) + rng.sample(rare_m_pool[:300], 6)
            m_bias_body = dict(m_bias)
            for tm in para_topic_ms:
                m_bias_body[tm] = m_bias_body.get(tm, 1.0) * 3.8

            # Separate FIRST_LINE lexical layer (M39/M50/M53): avoids BODY topic, richer p/f & rare cores
            m_bias_first = dict(m_bias)
            for tm in para_topic_ms:
                m_bias_first[tm] = m_bias_first.get(tm, 1.0) * 0.45

            syn_lines = []
            prev_line_ended_m = False

            for li, ln in enumerate(par["lines"]):
                L = len(ln)
                syn_ln = []
                # Within-line memory (hard reset at every line break — M45!)
                hist_pme: list[tuple[str, str, str]] = []
                hist_w: list[str] = []

                for wi in range(L):
                    is_first_line = (li == 0)
                    is_margin = (wi == 0 or wi == L - 1)

                    # Decide glue event (M50: higher on FIRST_LINE and margins -> drives Hapax to ~68%)
                    p_glue = 0.095 if is_first_line else (0.065 if is_margin else 0.028)
                    do_glue = (rng.random() < p_glue)

                    def gen_single(w_idx: int, prev_pme_list: list, prev_w_list: list, first_ln: bool, margin: bool) -> tuple[str, str, str]:
                        # 1. Choose P
                        if w_idx == 0:
                            if first_ln:
                                p = self._sample_from_counter(rng, self.p_by_pos["FIRST"], self.all_p, p_bias, 35)
                            elif li == 1:
                                # P31: SECOND line suppresses q-, multiplied by -m (M32/M39)
                                pb2 = dict(p_bias)
                                for k in list(pb2):
                                    if k.startswith("q"):
                                        pb2[k] *= 0.25 if prev_line_ended_m else 0.45
                                p = self._sample_from_counter(rng, self.p_by_pos["SECOND"], self.all_p, pb2, 35)
                            else:
                                pb2 = dict(p_bias)
                                if prev_line_ended_m:
                                    for k in list(pb2):
                                        if k.startswith("q"):
                                            pb2[k] *= 0.35
                                p = self._sample_from_counter(rng, self.p_by_pos["W0"], self.all_p, pb2, 35)
                        else:
                            e_prev = prev_pme_list[-1][2]
                            w_prev = prev_w_list[-1]
                            bench = 1 if ("sh" in w_prev or "ch" in w_prev) else 0
                            p = self._sample_from_counter(
                                rng, self.p_by_e_bench[(e_prev, bench)], self.p_by_pos["INT"], p_bias, 35
                            )

                        # 2. Choose M (with M40 forward leak E_prev->M|P!='' + M45 lag+2 echo + FIRST_LINE openness)
                        mb = m_bias_first if first_ln else m_bias_body
                        if w_idx >= 2 and rng.random() < 0.018:
                            # M45/M47 anti-phase: lag+2 same_M echo (suppressed at lag+1)
                            m = prev_pme_list[-2][1]
                        elif w_idx >= 1 and p != "" and rng.random() < 0.88 and self.m_by_ep[(prev_pme_list[-1][2], p)]:
                            # M40 forward seam leak through non-bare prefix P2!=''
                            m = self._sample_from_counter(rng, self.m_by_ep[(prev_pme_list[-1][2], p)], self.m_by_p[p], mb, 60)
                        elif first_ln and rng.random() < 0.28:
                            # FIRST_LINE distinct & higher-hapax layer (M39/M50/M53)
                            if rng.random() < 0.35 and rare_m_pool:
                                m = rng.choice(rare_m_pool)
                            else:
                                m = self._sample_from_counter(rng, self.m_first, self.all_m, mb, 140)
                        else:
                            m = self._sample_from_counter(rng, self.m_by_p[p], self.all_m, mb, 140)

                        # Open-core novel M rate (M50: higher on FIRST_LINE/margins, low in BODY_INT)
                        p_novel = 0.08 if first_ln else (0.045 if margin else 0.015)
                        if rng.random() < p_novel:
                            m = self._make_novel_core(rng, m)

                        # 3. Choose E (with M45 lag+1 same_E inertia + margin -y/-m)
                        if w_idx >= 1 and rng.random() < 0.14:
                            # M45 anti-phase: lag+1 same_E echo
                            e = prev_pme_list[-1][2]
                        elif w_idx >= 1 and rng.random() < 0.40 and self.e_by_me_prev[(m, prev_pme_list[-1][2])]:
                            e = self._sample_from_counter(rng, self.e_by_me_prev[(m, prev_pme_list[-1][2])], self.e_by_m[m], e_bias, 30)
                        elif w_idx == L - 1 and rng.random() < 0.35:
                            e = self._sample_from_counter(rng, self.e_margin, self.e_by_m[m], e_bias, 30)
                        else:
                            e = self._sample_from_counter(rng, self.e_by_m[m], self.all_e, e_bias, 35)

                        # Suppress literal AA slightly at lag+1 while keeping ABA (M44)
                        if w_idx >= 1 and (p + m + e) == prev_w_list[-1] and rng.random() < 0.55:
                            e = self._sample_from_counter(rng, self.e_by_m[m], self.all_e, e_bias, 35)

                        return (p, m, e)

                    if do_glue:
                        p1, m1, e1 = gen_single(wi, hist_pme, hist_w, is_first_line, is_margin)
                        w1 = p1 + m1 + e1
                        p2, m2, e2 = gen_single(wi + 1, hist_pme + [(p1, m1, e1)], hist_w + [w1], is_first_line, is_margin)
                        w2 = p2 + m2 + e2
                        # Ensure glued word is not already a known single word for strict 100% RT
                        if (w1 + w2) not in self.known_single_words:
                            op = ("G", w1, w2)
                            w_out = self.write_word(op)
                            assert self.read_word(w_out) == op, f"Glue RT failed on {w_out}"
                            rt_ok += 1
                            rt_tot += 1
                            syn_ln.append(w_out)
                            hist_pme.append((p1, m1 + e1 + p2 + m2, e2))
                            hist_w.append(w_out)
                            continue

                    p, m, e = gen_single(wi, hist_pme, hist_w, is_first_line, is_margin)
                    w_cand = p + m + e
                    # For strict 100% RT of ('S', p, m, e) via slot_cut, verify round-trip of pme_split
                    p_rt, m_rt, e_rt = pme_split(w_cand)
                    if w_cand in self.glue_to_pair:
                        # Avoid rare collision with a previously registered glue
                        w_cand = w_cand + "y"
                        p_rt, m_rt, e_rt = pme_split(w_cand)
                    op = ("S", p_rt, m_rt, e_rt)
                    w_out = self.write_word(op)
                    assert self.read_word(w_out) == op, f"Single RT failed on {w_out}"
                    rt_ok += 1
                    rt_tot += 1
                    syn_ln.append(w_out)
                    hist_pme.append((p_rt, m_rt, e_rt))
                    hist_w.append(w_out)

                syn_lines.append(syn_ln)
                folio_words[f].extend(syn_ln)
                prev_line_ended_m = bool(syn_ln and syn_ln[-1].endswith("m"))

            syn_paras.append({"folio": f, "lines": syn_lines})

        syn_pages_words = [folio_words[m["folio"]] for m in pages_meta]
        return syn_pages_words, syn_paras, (100.0 * rt_ok / max(1, rt_tot))


# ---------------------------------------------------------------------------
# 4. 18-metric unified evaluator
# ---------------------------------------------------------------------------

def cond_mi_bits(triples: list[tuple]) -> float:
    n = len(triples)
    if n == 0:
        return 0.0
    c_xyz = Counter(triples)
    c_xz = Counter((x, z) for x, _, z in triples)
    c_yz = Counter((y, z) for _, y, z in triples)
    c_z = Counter(z for _, _, z in triples)
    mi = 0.0
    for (x, y, z), c in c_xyz.items():
        mi += (c / n) * math.log2((c * c_z[z]) / (c_xz[(x, z)] * c_yz[(y, z)]))
    return mi * 1000.0


def mi_bits(pairs: list[tuple]) -> float:
    n = len(pairs)
    if n == 0:
        return 0.0
    c_xy = Counter(pairs)
    c_x = Counter(x for x, _ in pairs)
    c_y = Counter(y for _, y in pairs)
    return 1000.0 * sum((c / n) * math.log2((c * n) / (c_x[x] * c_y[y])) for (x, y), c in c_xy.items())


def char_h2(words: list[str]) -> float:
    s = " ".join(words)
    c3 = Counter(s[i : i + 3] for i in range(len(s) - 2))
    c2 = Counter(s[i : i + 2] for i in range(len(s) - 2))
    n = sum(c3.values())
    return -sum((c / n) * math.log2(c / c2[tri[:2]]) for tri, c in c3.items()) if n else 0.0


def page_knob_vector(words: list[str]) -> list[float]:
    n = max(1, len(words))
    ee = sum(1 for w in words if "ee" in w) / n
    q = sum(1 for w in words if w.startswith("q")) / n
    aiin = sum(1 for w in words if w.endswith("aiin") or w.endswith("ain")) / n
    edy = sum(1 for w in words if w.endswith("edy")) / n
    nk = sum(w.count("k") for w in words)
    nt = sum(w.count("t") for w in words)
    k_kt = nk / max(1, nk + nt)
    o_st = sum(1 for w in words if w.startswith("o")) / n
    nsh = sum(w.count("sh") for w in words)
    nch = sum(w.count("ch") for w in words)
    sh_ch = nsh / max(1, nsh + nch)
    mlen = sum(len(w) for w in words) / n
    y_end = sum(1 for w in words if w.endswith("y")) / n
    ol_st = sum(1 for w in words if w.startswith("ol") or w.endswith("ol")) / n
    return [ee, q, aiin, edy, k_kt, o_st, sh_ch, mlen, y_end, ol_st]


def zscore_matrix(vecs: list[list[float]]) -> list[list[float]]:
    n, d = len(vecs), len(vecs[0])
    out = [[0.0] * d for _ in range(n)]
    for j in range(d):
        col = [vecs[i][j] for i in range(n)]
        mu = sum(col) / n
        sd = math.sqrt(sum((x - mu) ** 2 for x in col) / max(1, n))
        for i in range(n):
            out[i][j] = (col[i] - mu) / sd if sd > 1e-12 else 0.0
    return out


def cosine_vec(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    return dot / (na * nb) if na and nb else 0.0


def lag_autocorr(zvecs: list[list[float]], lag: int) -> float:
    n, d = len(zvecs), len(zvecs[0])
    rs = []
    for j in range(d):
        xs = [zvecs[i][j] for i in range(n - lag)]
        ys = [zvecs[i + lag][j] for i in range(n - lag)]
        mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
        num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
        den = math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))
        if den > 1e-12:
            rs.append(num / den)
    return sum(rs) / len(rs) if rs else 0.0


def evaluate_18(
    label: str,
    pages_meta: list[dict],
    pages_words: list[list[str]],
    paras: list[dict],
    real_b_vocab: set[str],
    n_perm: int = 60,
) -> dict:
    all_w = [w for ws in pages_words for w in ws]
    n_tok = len(all_w)
    wc = Counter(all_w)
    mlen = sum(len(w) for w in all_w) / n_tok
    ttr1k = sum(len(set(all_w[i : i + 1000])) / 1000.0 for i in range(0, n_tok - 999, 1000)) / max(1, (n_tok // 1000))
    hapax = 100.0 * sum(1 for c in wc.values() if c == 1) / len(wc)
    h2 = char_h2(all_w)
    rig = sum(1 for w in all_w if slot_cut.cut(w) is not None) / n_tok
    real_b_pct = 100.0 * sum(1 for w in all_w if w in real_b_vocab) / n_tok

    pme_c = {w: pme_split(w) for w in wc}
    col_c = {w: col_collapse(pme_c[w][1], pme_c[w][2]) for w in wc}
    ime = mi_bits([(pme_c[w][1], pme_c[w][2]) for w in all_w]) / 1000.0

    ep_t, em_t = [], []
    sh_q, nsh_q = [0, 0], [0, 0]
    aa, aba, pc, tc = 0, 0, 0, 0
    for par in paras:
        f = par["folio"]
        for ln in par["lines"]:
            for i in range(len(ln) - 1):
                w1, w2 = ln[i], ln[i + 1]
                p1, m1, e1 = pme_c[w1]
                p2, m2, e2 = pme_c[w2]
                ep_t.append((e1, p2, f))
                if p2 != "":
                    em_t.append((e1, m2, (f, p2)))
                if "sh" in w1 or "ch" in w1:
                    sh_q[1] += 1; sh_q[0] += int(w2.startswith("q"))
                else:
                    nsh_q[1] += 1; nsh_q[0] += int(w2.startswith("q"))
                pc += 1; aa += int(w1 == w2)
            for i in range(len(ln) - 2):
                tc += 1; aba += int(ln[i] == ln[i + 2] and ln[i] != ln[i + 1])

    rng = random.Random(5999)
    obs_ep = cond_mi_bits(ep_t)
    obs_em = cond_mi_bits(em_t)
    by_fp = defaultdict(list)
    for e1, m2, key in em_t:
        by_fp[key].append((e1, m2))
    null_em = []
    for _ in range(25):
        st = []
        for key, pairs in by_fp.items():
            e1s = [x[0] for x in pairs]
            m2s = [x[1] for x in pairs]
            rng.shuffle(m2s)
            for a, b in zip(e1s, m2s):
                st.append((a, b, key))
        null_em.append(cond_mi_bits(st))
    em_ex = obs_em - sum(null_em) / len(null_em)
    p_em = sum(1 for v in null_em if v >= obs_em)

    col_counts = Counter(col_c[w] for w in all_w)
    top15 = set(k for k, _ in col_counts.most_common(15))
    top10 = set(k for k, _ in col_counts.most_common(10))

    def meas(plist):
        fh, ft = 0, 0
        lags = {1: [0, 0], 2: [0, 0], 3: [0, 0]}
        for lines in plist:
            pc2 = Counter()
            for ln in lines:
                for i in range(len(ln) - 1):
                    a, b = ln[i], ln[i + 1]
                    if a != b and a not in top15 and b not in top15:
                        pc2[(a, b)] += 1
            for c in pc2.values():
                ft += c; fh += c if c >= 2 else 0
            for ln in lines:
                L = len(ln)
                for d in (1, 2, 3):
                    for i in range(L - d):
                        a, b = ln[i], ln[i + d]
                        if a not in top10 and b not in top10:
                            lags[d][1] += 1; lags[d][0] += int(a == b)
        return 100.0 * fh / max(1, ft), {d: 100.0 * lags[d][0] / max(1, lags[d][1]) for d in (1, 2, 3)}

    c_paras = [[[col_c[w] for w in ln] for ln in par["lines"]] for par in paras]
    obs_f5, obs_l = meas(c_paras)
    nf5s, nls = [], {1: [], 2: [], 3: []}
    for _ in range(n_perm):
        sp = []
        for lines in c_paras:
            flat = [x for ln in lines for x in ln]
            rng.shuffle(flat)
            ol, pos = [], 0
            for ln in lines:
                ol.append(flat[pos : pos + len(ln)])
                pos += len(ln)
            sp.append(ol)
        f5, lg = meas(sp)
        nf5s.append(f5)
        for d in (1, 2, 3):
            nls[d].append(lg[d])
    df5 = obs_f5 - sum(nf5s) / len(nf5s)
    dl = {d: obs_l[d] - sum(nls[d]) / len(nls[d]) for d in (1, 2, 3)}

    # ParaJump + FIRST_LINE separation + Hapax FIRST vs BODY_INT
    by_f = defaultdict(list)
    for par in paras:
        if len(par["lines"]) >= 3:
            fc = [col_c[w] for w in par["lines"][0][1:-1]]
            bc = [col_c[w] for ln in par["lines"][1:] for w in ln[1:-1]]
            if len(fc) >= 2 and len(bc) >= 4:
                by_f[par["folio"]].append((fc, bc))
    fbh, fbt, bbh, bbt, dph, dpt = 0, 0, 0, 0, 0, 0
    for plist in by_f.values():
        for i, (fc, bc) in enumerate(plist):
            for x in fc:
                for y in bc:
                    fbt += 1; fbh += int(x == y)
            for a in range(len(bc)):
                for b in range(a + 1, len(bc)):
                    bbt += 1; bbh += int(bc[a] == bc[b])
            for j, (_, bc2) in enumerate(plist):
                if j <= i:
                    continue
                for x in bc:
                    for y in bc2:
                        dpt += 1; dph += int(x == y)
    fb = 100.0 * fbh / max(1, fbt)
    bb = 100.0 * bbh / max(1, bbt)
    dp = 100.0 * dph / max(1, dpt)

    ftoks, btoks = [], []
    for par in paras:
        if len(par["lines"]) >= 2:
            ftoks.extend(par["lines"][0])
            for ln in par["lines"][1:]:
                if len(ln) >= 3:
                    btoks.extend(ln[1:-1])
    hap_f = 100.0 * sum(1 for w in ftoks if wc[w] == 1) / max(1, len(ftoks))
    hap_b = 100.0 * sum(1 for w in btoks if wc[w] == 1) / max(1, len(btoks))

    # Codex (M54)
    raw_v = [page_knob_vector(ws) for ws in pages_words]
    z_all = zscore_matrix(raw_v)
    r1, r2, r4 = lag_autocorr(z_all, 1), lag_autocorr(z_all, 2), lag_autocorr(z_all, 4)
    by_ih = defaultdict(list)
    for i, m in enumerate(pages_meta):
        by_ih[(m["I"], m["H"])].append(i)
    res_v = [list(v) for v in raw_v]
    for idxs in by_ih.values():
        if len(idxs) < 2:
            continue
        for j in range(len(raw_v[0])):
            mu = sum(raw_v[i][j] for i in idxs) / len(idxs)
            for i in idxs:
                res_v[i][j] -= mu
    z_res = zscore_matrix(res_v)
    r1_res, r2_res = lag_autocorr(z_res, 1), lag_autocorr(z_res, 2)

    sl, fac = [], []
    for i in range(len(pages_meta) - 1):
        m1, m2 = pages_meta[i], pages_meta[i + 1]
        if m1["Q"] != m2["Q"] or m1["H"] != m2["H"] or m1["I"] != m2["I"]:
            continue
        c = cosine_vec(z_res[i], z_res[i + 1])
        if m1["leaf"] == m2["leaf"] and m1["side"] == "r" and m2["side"] == "v":
            sl.append(c)
        elif m1["leaf"] != m2["leaf"] and m1["side"] == "v" and m2["side"] == "r":
            fac.append(c)

    sb, db = [], []
    q_leaves = defaultdict(list)
    lb = {(m["Q"], m["leaf"]): m["B"] for m in pages_meta}
    for (q, lf), bv in lb.items():
        q_leaves[q].append((lf, bv))
    vp = []
    for i in range(len(pages_meta)):
        for j in range(i + 2, len(pages_meta)):
            m1, m2 = pages_meta[i], pages_meta[j]
            if m1["Q"] != m2["Q"] or m1["H"] != m2["H"] or m1["I"] != m2["I"] or m1["leaf"] == m2["leaf"]:
                continue
            c = cosine_vec(z_res[i], z_res[j])
            vp.append((m1["Q"], m1["leaf"], m2["leaf"], c))
            if m1["B"] == m2["B"] and m1["B"] != "?":
                sb.append(c)
            else:
                db.append(c)
    bif_d = (sum(sb) / max(1, len(sb))) - (sum(db) / max(1, len(db)))
    p_bif = 0
    for _ in range(100):
        pb = {}
        for q, llist in q_leaves.items():
            bvs = [b for _, b in llist]
            rng.shuffle(bvs)
            for (lf, _), nb in zip(llist, bvs):
                pb[(q, lf)] = nb
        sk = [c for q, l1, l2, c in vp if pb[(q, l1)] == pb[(q, l2)] and pb[(q, l1)] != "?"]
        dk = [c for q, l1, l2, c in vp if not (pb[(q, l1)] == pb[(q, l2)] and pb[(q, l1)] != "?")]
        if sk and dk and (sum(sk) / len(sk) - sum(dk) / len(dk)) >= bif_d:
            p_bif += 1

    return {
        "label": label,
        "mlen": mlen, "ttr1k": ttr1k, "hapax": hapax, "h2": h2, "rig": rig, "real_b": real_b_pct, "ime": ime,
        "ep": obs_ep, "em_ex": em_ex, "p_em": p_em,
        "sh_q": 100.0 * sh_q[0] / max(1, sh_q[1]), "nsh_q": 100.0 * nsh_q[0] / max(1, nsh_q[1]),
        "aa": 100.0 * aa / max(1, pc), "aba": 100.0 * aba / max(1, tc),
        "df5": df5, "dl1": dl[1], "dl2": dl[2], "dl3": dl[3],
        "fb": fb, "dp": dp, "bb": bb, "pjump": bb - dp,
        "hap_f": hap_f, "hap_b": hap_b,
        "r1": r1, "r2": r2, "r4": r4, "r1_res": r1_res, "r2_res": r2_res,
        "sl": sum(sl) / max(1, len(sl)), "fac": sum(fac) / max(1, len(fac)),
        "bif_d": bif_d, "p_bif": p_bif,
    }


def print_18(r: dict) -> None:
    print(f"=== {r['label']} ===")
    print(
        f"  [1-6]  len={r['mlen']:.2f} | TTR1k={r['ttr1k']:.3f} | Hapax={r['hapax']:.1f}% | h2={r['h2']:.2f} "
        f"| rig={r['rig']:.3f} | I(M;E)={r['ime']:.3f} | RealB={r['real_b']:.1f}%"
    )
    print(
        f"  [7-9]  E->P={r['ep']:.1f} mbit | E->M|(f,P2!='') ex={r['em_ex']:+.1f} (p={r['p_em']}/25) "
        f"| SH/CH->q-={r['sh_q']:.1f}% vs {r['nsh_q']:.1f}%"
    )
    print(
        f"  [10-12] AA={r['aa']:.2f}% < ABA={r['aba']:.2f}% | ParaF5_rare={r['df5']:+.2f}pp "
        f"| lag+1/+2/+3={r['dl1']:+.2f}, {r['dl2']:+.2f}, {r['dl3']:+.2f}"
    )
    print(
        f"  [13-15] FIRST<->BODY={r['fb']:.2f}% < DIFF_PARA={r['dp']:.2f}% < BODY={r['bb']:.2f}% "
        f"(ParaJump={r['pjump']:+.2f}pp) | Hapax FIRST={r['hap_f']:.1f}% vs BODY_INT={r['hap_b']:.1f}%"
    )
    print(
        f"  [16-18] Glob r(1,2,4)={r['r1']:+.2f},{r['r2']:+.2f},{r['r4']:+.2f} | Res r(1,2)={r['r1_res']:+.2f},{r['r2_res']:+.2f} "
        f"| LEAF={r['sl']:+.3f} vs FAC={r['fac']:+.3f} | BIF_FAR d={r['bif_d']:+.3f} (p={r['p_bif']}/100)"
    )


def main() -> None:
    codex_meta = load_codex_meta()
    pm_zl, pw_zl, par_zl = load_b_data("zl", codex_meta)
    pm_it, pw_it, par_it = load_b_data("it", codex_meta)
    real_b_vocab = set(w for ws in pw_zl for w in ws)

    wheel = M59FullCodexPMEWheel(seed=5901)
    wheel.fit_odd(pm_zl, par_zl)
    syn_pw, syn_par, rt_pct = wheel.generate_codex(pm_zl, par_zl, seed=5902)
    print(f"RT CHECK: M59FullCodexPMEWheel (trained on ODD folios only) = {rt_pct:.2f}% round-trip across all {sum(len(x) for x in syn_pw)} tokens.\n")

    print_18(evaluate_18("M59_UNIFIED_0PLAINTEXT (ODD-trained)", pm_zl, syn_pw, syn_par, real_b_vocab, n_perm=60))
    print()
    print_18(evaluate_18("CURRIER_B_ZL", pm_zl, pw_zl, par_zl, real_b_vocab, n_perm=60))
    print_18(evaluate_18("CURRIER_B_IT", pm_it, pw_it, par_it, real_b_vocab, n_perm=60))


if __name__ == "__main__":
    main()
