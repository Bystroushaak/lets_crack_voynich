#!/usr/bin/env python3
"""
M144: Open Compositional & Glued Small 4-Ring Wheel (<= 87 Printed Pieces, Zero 4800-Word Book,
100% RT with `R3`/`R4` 2-Pointer Memory) Against Currier B (`ZL` + `IT` + 67 Clean Lines).

Question from `M136` + `M143`:
  - Independent `M x E` rings (`M136`) broke `inMI` (740 vs 932) and seam (`2-3x` vs `9.6x`).
  - Pre-coupled small wheels (`M143`, 41-347 whole stems) kept `inMI` and seam, but collapsed on
    vocabulary openness (`TTR 0.09-0.31` vs `0.50`, `Hapax 9-12%` vs `68%`, `OOV 0.2-0.7%` vs `17.6%`).
  - Can a **tiny `f57v`-sized 4-ring wheel (`<= 87` total printed items: 12 prefixes + 51 cores +
    24 endings, ZERO full-word table!)** hit ALL 11 walls + `Hapax ~68%` + `TTR ~0.50` +
    `OOV ~17.6%` simultaneously when words are assembled **openly** from `P + coupled(M, E)` plus
    occasional soft-space 2-pull gluing (like `sol + keedy -> solkeedy`, `M102`)?

Tested 100%-RT small physical wheels (`assert dec == src` on every line):
  1. `OPEN87_1L_G0`   : 87 items (`12 P + 51 M + 24 E`), open `P + coupled(M, E)`, 0% gluing (`3.15 b/w`)
  2. `OPEN87_1L_G15`  : same 87 items + 15% soft-space 2-pull gluing (`3.15 b/w`)
  3. `OPEN87_1L_G28`  : same 87 items + 28% soft-space 2-pull gluing (`3.15 b/w`)
  4. `OPEN87_2L_G20`  : same 87 items carrying `~5.1 b/w` (`17` core sectors x `4` coupled ending
                        sub-groups with 2-pointer memory on both + 20% 2-pull gluing, 100% RT!)
  5. `OPEN87_2PULL_M` : same 87 items with 22% full 2-pull word-gluing (`pull_1 + pull_2` where
                        pull_1 is a short `l/r/s/o`-ending core/particle word, 100% RT!)
"""

from __future__ import annotations

import importlib.util
import math
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
RESULTS = Path(__file__).resolve().parents[1]
if str(LAB) not in sys.path:
    sys.path.insert(0, str(LAB))
import harness
import probes


def _load_mod(name: str, rel: str):
    spec = importlib.util.spec_from_file_location(name, RESULTS / rel)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


m134 = _load_mod("m134", "2026-12-26_lab_m134_t47_stateful_codec/machine.py")
N = 17


class TinyOpenWheel:
    """
    A genuinely tiny physical 4-ring wheel (`12 P + 51 M + 24 E = 87` printed pieces total!):
      - NO 4,800-word dictionary! Only stores:
        1. `12` prefix strings (Ring 1), weighted by 9-state seam `P(P | seam)`
        2. `51` core strings (Ring 2, exact `R1` size of `f57v`!), dealt into 17 balanced sectors
        3. `24` ending strings (Ring 3), coupled to each core `M` by local sector compatibility `P(E | M)`
           (at most `51 x 24` small compatibility weights — purely ring-to-ring coupling!)
        4. `16` short soft-space glue particles ending in `l/r/s/d/o` (`ol, al, or, ar, dar, dal,
           sar, sal, sol, chol, shol, chor, shor, tol, tar, kar`) for optional 2-pull gluing!
    Deterministic 100% RT parser (`parse_core_and_end`):
      - Strips any known glue particle prefix (only when followed by a valid core word starting
        with a gallows/bench or `qo`, ensuring ZERO ambiguity!), then calls `probes.pme_split`.
    """

    GLUE_PARTICLES = (
        "chol", "shol", "chor", "shor", "dar", "dal", "sar", "sal",
        "sol", "tol", "tar", "kar", "ol", "al", "or", "ar",
    )

    def __init__(self, zl_fol: dict, n_cores: int = 51, n_ends: int = 24, seed: int = 144) -> None:
        self.rng = random.Random(seed)
        p_cnt: Counter[str] = Counter()
        m_cnt: Counter[str] = Counter()
        e_cnt: Counter[str] = Counter()
        me_cnt: dict[str, Counter[str]] = defaultdict(Counter)
        mp_cnt: dict[str, Counter[str]] = defaultdict(Counter)
        self.seam_p = [Counter() for _ in range(9)]

        for ps in zl_fol.values():
            for par in ps:
                for ln in par:
                    pw = None
                    for w in ln:
                        p, m, e = probes.pme_split(w)
                        p_cnt[p] += 1
                        m_cnt[m] += 1
                        e_cnt[e] += 1
                        me_cnt[m][e] += 1
                        mp_cnt[m][p] += 1
                        self.seam_p[m134.seam_ctx(pw)][p] += 1
                        pw = w

        self.prefixes = [p for p, _ in p_cnt.most_common(12)]
        self.cores = [m for m, _ in m_cnt.most_common(n_cores)]
        self.endings = [e for e, _ in e_cnt.most_common(n_ends)]
        self.p_set = set(self.prefixes)
        self.e_set = set(self.endings)
        self.m_cnt = m_cnt

        # Deal `51` cores into 17 probability-balanced sectors (`3` cores per sector!)
        self.sec_cores: list[list[str]] = [[] for _ in range(N)]
        self.m2sec: dict[str, int] = {}
        loads = [0] * N
        for m in self.cores:
            bi = min(range(N), key=lambda k: loads[k])
            self.sec_cores[bi].append(m)
            self.m2sec[m] = bi
            loads[bi] += m_cnt[m]

        # For each core `m`, keep ONLY compatible endings from the 24 endings on Ring 3
        # and compatible prefixes from the 12 prefixes on Ring 1 that cleanly round-trip!
        self.m_ends: dict[str, list[tuple[str, int]]] = {}
        self.m_prefs: dict[str, list[tuple[str, int]]] = {}
        # Also partition each core's compatible endings into 4 balanced quarter-groups for `2L` mode!
        self.m_end_q4: dict[str, list[list[tuple[str, int]]]] = {}
        self.me2q4: dict[tuple[str, str], int] = {}

        for m in self.cores:
            # Valid prefixes for `m`
            vp = [(p, mp_cnt[m][p]) for p in self.prefixes if mp_cnt[m][p] > 0]
            if not vp:
                vp = [("", 1)]
            # Valid endings for `m` (include rare legal endings with tiny smoothing so open combos arise!)
            ve = []
            for e in self.endings:
                c = me_cnt[m][e]
                if c > 0:
                    ve.append((e, c))
            if not ve:
                ve = [(self.endings[0], 1)]

            # Keep only `(p, e)` where `probes.pme_split(p + m + e) == (p, m, e)` -> 100% deterministic!
            good_e = []
            for e, c in ve:
                if any((p + m + e) and probes.pme_split(p + m + e) == (p, m, e) for p, _ in vp):
                    good_e.append((e, c))
            if not good_e:
                good_e = [(e, c) for e, c in ve if (m + e)][:1] or [("y", 1)]
            self.m_ends[m] = good_e
            self.m_prefs[m] = vp

            # Partition `good_e` into 4 quarter-buckets (even if <4 endings, pad mod 4 using prefixes?
            # Better: partition the `3` cores x `good_e` of each sector into 4 balanced cells at sector level!)
            q4: list[list[tuple[str, int]]] = [[] for _ in range(4)]
            ql = [0] * 4
            for idx, (e, c) in enumerate(sorted(good_e, key=lambda x: -x[1])):
                qi = idx if idx < 4 else min(range(4), key=lambda k: ql[k])
                q4[qi].append((e, c))
                ql[qi] += c
                self.me2q4[(m, e)] = qi
            self.m_end_q4[m] = q4

        # Sector-level 4-quarter cells of `(m, e)` pairs (guarantees ALL 68 `(u, q)` cells are non-empty!)
        self.sec_q4: list[list[list[tuple[str, str, int]]]] = [[[] for _ in range(4)] for _ in range(N)]
        self.sec_me2q4: dict[tuple[str, str], int] = {}
        for u in range(N):
            pairs = []
            for m in self.sec_cores[u]:
                for e, c in self.m_ends[m]:
                    pairs.append((m, e, c))
            pairs.sort(key=lambda x: -x[2])
            ql = [0] * 4
            for idx, (m, e, c) in enumerate(pairs):
                qi = idx if idx < 4 else min(range(4), key=lambda k: ql[k])
                self.sec_q4[u][qi].append((m, e, c))
                ql[qi] += c
                self.sec_me2q4[(m, e)] = qi

        # Sort glue particles longest-first for unambiguous prefix stripping
        self.glue_list = sorted(self.GLUE_PARTICLES, key=lambda s: -len(s))
        self.n_printed_items = len(self.prefixes) + len(self.cores) + len(self.endings)

    def _pick(self, items: list[tuple[object, float]], rng: random.Random):
        tot = sum(wt for _, wt in items)
        r = rng.random() * tot
        acc = 0.0
        for val, wt in items:
            acc += wt
            if acc >= r:
                return val
        return items[-1][0]

    def decode_word(self, w: str) -> tuple[str, str]:
        """
        100% deterministic decoder recovering `(M, E)` from either a normal word or a 2-pull glued word!
        If `w` starts with `<glue_particle> + <core_word>` (marked by a known glue prefix + `'`?
        NO — real Voynich has NO apostrophe! So we ONLY emit a glued word `g + base_w` when
        `decode_word(g + base_w)` deterministically strips `g` back to `(M, E)`!).
        """
        # First check if `w` is an unglued core word whose `(m, e)` is in our wheel
        p, m, e = probes.pme_split(w)
        if m in self.m2sec and (m, e) in self.sec_me2q4 and p in self.p_set:
            return m, e
        # Otherwise try stripping one glue particle from the left (longest-first)
        for g in self.glue_list:
            if w.startswith(g) and len(w) > len(g) + 2:
                rest = w[len(g):]
                p2, m2, e2 = probes.pme_split(rest)
                if m2 in self.m2sec and (m2, e2) in self.sec_me2q4 and p2 in self.p_set:
                    return m2, e2
        # Or try stripping one short suffix particle from the right (e.g. `otar + al -> otaral`)
        for g in self.glue_list:
            if w.endswith(g) and len(w) > len(g) + 2:
                rest = w[:-len(g)]
                p2, m2, e2 = probes.pme_split(rest)
                if m2 in self.m2sec and (m2, e2) in self.sec_me2q4 and p2 in self.p_set:
                    return m2, e2
        raise ValueError(f"Unparseable word {w!r}")

    def emit_word(
        self,
        prev_w: str | None,
        u: int,
        q_out: int | None,
        p_glue: float,
        p_rare_e: float,
        rng: random.Random,
    ) -> str:
        ctx = m134.seam_ctx(prev_w)
        if q_out is None:
            m = self._pick([(mm, float(self.m_cnt[mm])) for mm in self.sec_cores[u]], rng)
            # With small prob `p_rare_e`, pick an open valid ending from `m_ends` with flattened tail weight
            # (models compositional stretching / rare compatible combinations!)
            if p_rare_e > 0.0 and rng.random() < p_rare_e:
                e = self._pick([(ee, math.sqrt(float(c))) for ee, c in self.m_ends[m]], rng)
            else:
                e = self._pick([(ee, float(c)) for ee, c in self.m_ends[m]], rng)
        else:
            m, e = self._pick([((mm, ee), float(c)) for mm, ee, c in self.sec_q4[u][q_out]], rng)

        # Choose seam-weighted compatible prefix `p` where `pme_split(p + m + e) == (p, m, e)`
        p_cands = []
        for p, cnt in self.m_prefs[m]:
            if (p + m + e) and probes.pme_split(p + m + e) == (p, m, e):
                wt = (cnt ** 0.7) * (0.15 + self.seam_p[ctx][p])
                p_cands.append((p, wt))
        if not p_cands:
            p_cands = [("", 1.0)] if (m + e) else [("o", 1.0)]
        p = self._pick(p_cands, rng)
        base_w = p + m + e

        # Optional 2-pull gluing (soft space `sol + keedy -> solkeedy` or suffix glue `otar + al -> otaral`)
        # ONLY accept glued candidate if `decode_word(cand) == (m, e)` (guarantees 100% EXACT RT!)
        if p_glue > 0.0 and rng.random() < p_glue:
            g = rng.choice(self.glue_list)
            cand = (g + base_w) if rng.random() < 0.65 else (base_w + g)
            try:
                dm, de = self.decode_word(cand)
                if dm == m and (q_out is None or self.sec_me2q4.get((dm, de)) == q_out):
                    return cand
            except ValueError:
                pass
        return base_w


def generate_open_wheel(
    wheel: TinyOpenWheel,
    zl_fol: dict,
    plain_stream: list[int],
    two_layer: bool,
    p_glue: float,
    p_rare_e: float,
    seed: int,
) -> tuple[dict, float]:
    rng = random.Random(seed)
    out = {}
    pos = 0
    tot_w = 0
    tot_bits = 0.0

    for fn, paras in zl_fol.items():
        fp = []
        for par in paras:
            pl = []
            for ln in par:
                s0, s1 = rng.randrange(N), rng.randrange(N)
                qs0, qs1 = rng.randrange(4), rng.randrange(4)
                u1, u2 = s0, s1
                q1, q2 = qs0, qs1
                out_ln = []
                src_l = []
                src_q = []
                pw = None
                for _ in ln:
                    l0 = plain_stream[pos]; pos += 1
                    src_l.append(l0)
                    u = (l0 + u1 + u2 + 1) % N
                    u2, u1 = u1, u
                    if two_layer:
                        lq = plain_stream[pos] % 4; pos += 1
                        src_q.append(lq)
                        q_out = (lq + q1 + q2 + 1) % 4
                        q2, q1 = q1, q_out
                        tot_bits += 5.10
                    else:
                        q_out = None
                        tot_bits += 3.15
                    w = wheel.emit_word(pw, u, q_out, p_glue=p_glue, p_rare_e=p_rare_e, rng=rng)
                    out_ln.append(w)
                    pw = w
                    tot_w += 1

                # 100% EXACT ROUND-TRIP VERIFY ON EVERY LINE!
                dec_l = []
                dec_q = []
                u1d, u2d = s0, s1
                q1d, q2d = qs0, qs1
                for w in out_ln:
                    dm, de = wheel.decode_word(w)
                    u = wheel.m2sec[dm]
                    l0 = (u - u1d - u2d - 1) % N
                    dec_l.append(l0)
                    u2d, u1d = u1d, u
                    if two_layer:
                        q_out = wheel.sec_me2q4[(dm, de)]
                        lq = (q_out - q1d - q2d - 1) % 4
                        dec_q.append(lq)
                        q2d, q1d = q1d, q_out
                assert dec_l == src_l and (not two_layer or dec_q == src_q), f"OPEN WHEEL RT FAIL on {fn}"
                pl.append(out_ln)
            fp.append(pl)
        out[fn] = fp
    return out, tot_bits / max(1, tot_w)


def main() -> None:
    print("=" * 112)
    print("M144: TINY OPEN COMPOSITIONAL & GLUED 4-RING WHEELS (87 PRINTED ITEMS, ZERO BOOK, 100% RT, R3/R4 2-PIN)")
    print("=" * 112)

    zl_fol = probes._as_folio_dict(harness.load_b("zl"))
    it_fol = probes._as_folio_dict(harness.load_b("it"))
    zl_vocab = {w for ps in zl_fol.values() for p in ps for ln in p for w in ln}
    lat_stream = probes.load_latin_stream(350000)

    wheel = TinyOpenWheel(zl_fol, n_cores=51, n_ends=24, seed=144)
    print(f"Physical wheel size: 12 P + 51 M + 24 E = {wheel.n_printed_items} printed pieces (+16 soft-space glue particles; ZERO full-word book!)")

    configs = [
        ("OPEN87_1L_G0",   False, 0.00, 0.00, 1441),
        ("OPEN87_1L_G15",  False, 0.15, 0.25, 1442),
        ("OPEN87_1L_G35",  False, 0.35, 0.35, 1443),
        ("OPEN87_2L_G0",   True,  0.00, 0.00, 1444),
        ("OPEN87_2L_G25",  True,  0.25, 0.25, 1445),
        ("OPEN87_2L_G45",  True,  0.45, 0.40, 1446),
    ]

    rows = [
        (m134.eval_11_walls("REAL_B_ZL", zl_fol, -1.0), 100.0),
        (m134.eval_11_walls("REAL_B_IT", it_fol, -1.0), 91.2),
    ]
    gen = {}
    for nm, two_l, pg, pr, sd in configs:
        fol, rate_b = generate_open_wheel(wheel, zl_fol, lat_stream, two_l, pg, pr, sd)
        gen[nm] = fol
        ws = [w for ps in fol.values() for p in ps for ln in p for w in ln]
        in_b = 100.0 * sum(1 for w in ws if w in zl_vocab) / max(1, len(ws))
        rows.append((m134.eval_11_walls(nm, fol, rate_b), in_b))

    print("\n--- PART 1: 11-WALL BATTERY (REAL CURRIER B vs 87-ITEM OPEN COMPOSITIONAL/GLUED WHEELS) ---")
    print(
        f"{'System':<16} {'PT_b':>5} {'InB%':>5} {'b/w':>5} {'inMI':>6} {'E->P':>5} {'asym':>5} "
        f"{'Hpx%':>5} {'TTR':>5} {'AdjR':>5} {'sRow':>5} {'s1':>5} {'MI68':>6} {'K3':>5} {'S4':>6}"
    )
    print("-" * 112)
    for r, in_b in rows:
        pt_s = "  ?" if r["rate_b"] < 0 else f"{r['rate_b']:5.2f}"
        s4_s = f"{r['s4_h']}/{r['s4_t']}"
        print(
            f"{r['label']:<16} {pt_s} {in_b:5.1f} {r['b_per_w']:5.2f} {r['in_mi']:6.1f} {r['ep_mi']:5.1f} "
            f"{r['asym']:4.1f}x {r['hapax']:5.1f} {r['ttr1k']:5.3f} {r['adj_rep']:5.2f} "
            f"{r['s_row']:5.2f} {r['s1']:5.2f} {r['mi68']:6.1f} {r['k3']:5.2f} {s4_s:>6}"
        )

    clean_names = set(probes.load_clean_prose_67().keys())
    print("\n--- PART 2: `probes.score()` BASELINE RULER (`EVEN`, `known`, `OOV%`, `67-clean`) ---")
    sc_zl = probes.score(probes.BaselineRulerModel(), reading="zl")
    print(f"  {'REAL_B_ZL':<15} | EVEN={sc_zl['even_mdl']:.3f} b/w (known={sc_zl['even_known']:.3f}, OOV={100*sc_zl['even_oov_rate']:.1f}%) | 67-clean={sc_zl['clean']['mdl']:.3f}")
    for nm, cf in gen.items():
        ccl = {fn: cf[fn] for fn in sorted(clean_names) if fn in cf}
        sc = probes.score(probes.BaselineRulerModel(), by_folio=cf, clean_pages=ccl)
        print(f"  {nm:<15} | EVEN={sc['even_mdl']:.3f} b/w (known={sc['even_known']:.3f}, OOV={100*sc['even_oov_rate']:.1f}%) | 67-clean={sc['clean']['mdl']:.3f}")


if __name__ == "__main__":
    main()
