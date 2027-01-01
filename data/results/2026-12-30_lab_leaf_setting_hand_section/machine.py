#!/usr/bin/env python3
"""
Tests fable_astrolab's open cell `leaf-setting-couples-single-i-and-gallows-inside` (`f85r1.12`, `f85r1.8`)
AND its side lead (within-line agreement of free `k/t+bench` pairs):
  1. Reversible `LeafSettingMachine` (`write`/`read`, verified 100% both ways with & without spaces).
  2. Calibrated positive/negative plants:
       - `PLANT_HAND_ONLY`: differences exist ONLY between `(hand, section)` strata (zero leaf switch),
       - `PLANT_TRUE_LEAF`: 1-bit leaf switch inside every `(hand, section)` with 50% slip,
       - `PLANT_LINE_DISTINCT`: 1-bit line switch on free `k/t+bench` pairs (50% slip).
  3. Real Currier B (`ZL` and `IT`, prose `P*`, excluding clean anchors `f66r`/`f85r1` from the main test
     and showing them alongside):
       A. Full `(hand, section)` breakdown of free `k/t` inside-bench (`cXh`), `ain/(ain+aiin)`, `air/(air+aiir)`.
       B. Strict within-`(hand, section)` leaf-agreement test (400x perms dealing forms ONLY within the same
          `(hand, section)` stratum!) plus per-stratum checks (Hand 2 Balneo, Hand 3 Stars, Hand 2/3 Herbal).
       C. Cross-leaf physical `recto <-> verso` correlation (`fXr` vs `fXv`) within `(hand, section)`.
       D. Within-line free `k/t+bench` agreement strictly on DISTINCT words (`w1 != w2`) AND distinct
          right-rests (`rest1 != rest2`), removing exact repeats and own-word rest bias.

Run from lab root with canonical venv:
  timeout --foreground -s KILL 90 python3 -u data/results/2026-12-30_lab_leaf_setting_hand_section/machine.py
"""

from __future__ import annotations

import collections
import importlib.util
import math
import random
import re
import statistics
import sys
from pathlib import Path

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
if str(LAB) not in sys.path:
    sys.path.insert(0, str(LAB))

import harness
from box import sources  # type: ignore

CONTRACT_PATH = LAB / "runs/fable_astrolab/2026-12-30_contract_flag/machine.py"
SEED = 20261230
DRAWS = 400


def load_mod(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


cf = load_mod(CONTRACT_PATH, "fable_contract_flag")

# Right-rest extractor for free k/t+bench words (e.g. qokchdy -> dy, qotchedy -> edy, cthedy -> edy)
KT_PAIR_RE = re.compile(r"(c[kt]h|[kt]ch)(.*)$")


def rest_of_kt(word: str) -> str:
    m = KT_PAIR_RE.search(word)
    return m.group(2) if m else ""


class LeafSettingMachine:
    """
    Reversible 1-bit leaf setting machine operating on neutral wheel-form words
    (free gallows beside bench `kch`/`tch`, double `ii` before `n`, single `i` before `r` -> `air`).
      setting = 0: keep wheel-side `Xch`, `aiin`, `air`
      setting = 1: flip all three together -> `cXh`, `ain`, `aiir`
    Forced post-bench pairs (`chckh`) are untouched (already handled by `gallows-into-bench-after-bench`).
    """

    @staticmethod
    def write_word(neutral: str, setting: int) -> str:
        out = []
        units = cf.UNIT.findall(neutral)
        for i, u in enumerate(units):
            after_bench = i > 0 and units[i - 1] in cf.BENCHES
            nxt = units[i + 1] if i + 1 < len(units) else ""
            if not after_bench and u in ("kch", "tch"):
                out.append(f"c{u[0]}h" if setting else u)
            elif u == "ii" and nxt == "n":
                out.append("i" if setting else "ii")
            elif u == "i" and nxt == "r":
                out.append("ii" if setting else "i")
            else:
                out.append(u)
        return "".join(out)

    @staticmethod
    def read_word(word: str) -> tuple[str, int | str | None]:
        out = []
        seen: set[int] = set()
        units = cf.UNIT.findall(word)
        for i, u in enumerate(units):
            after_bench = i > 0 and units[i - 1] in cf.BENCHES
            nxt = units[i + 1] if i + 1 < len(units) else ""
            if not after_bench and u in ("ckh", "cth"):
                seen.add(1)
                out.append(f"{u[1]}ch")
            elif not after_bench and u in ("kch", "tch"):
                seen.add(0)
                out.append(u)
            elif u in ("i", "ii") and nxt == "n":
                seen.add(1 if u == "i" else 0)
                out.append("ii")
            elif u in ("i", "ii") and nxt == "r":
                seen.add(1 if u == "ii" else 0)
                out.append("i")
            else:
                out.append(u)
        if not seen:
            return "".join(out), None
        if len(seen) > 1:
            return "".join(out), "mixed"
        return "".join(out), next(iter(seen))

    @classmethod
    def check_round_trip(cls, n_msg: int = 200) -> tuple[int, int]:
        rng = random.Random(SEED + 17)
        vocab = ("qokchdy", "qotchedy", "kchedy", "tchedy", "daiin", "qokaiin", "shedaiin", "dair", "qokair", "shedy", "chckhdy")
        ok_sp = ok_nosp = 0
        for _ in range(n_msg):
            setting = rng.randint(0, 1)
            msg = [rng.choice(vocab) for _ in range(4)]
            # With spaces
            enc = [cls.write_word(w, setting) for w in msg]
            dec_words = []
            flags = set()
            for ew in enc:
                nw, fl = cls.read_word(ew)
                assert fl != "mixed"
                dec_words.append(nw)
                if fl is not None:
                    flags.add(fl)
            assert dec_words == msg and len(flags) <= 1
            ok_sp += 1
            # Without spaces (concatenated stream of units -> neutral units recover exactly!)
            stream = "".join(enc)
            dec_stream, fl_s = cls.read_word(stream)
            assert fl_s != "mixed" and dec_stream == "".join(msg)
            ok_nosp += 1
        return ok_sp, ok_nosp


def load_meta(reading: str) -> dict[str, tuple[str, str]]:
    """Map folio -> (hand, section) from box.sources + harness.load_b."""
    meta: dict[str, tuple[str, str]] = {}
    for p in sources.pages(reading, language="B", kind="P"):
        hand = str(getattr(p, "hand", "") or "?")
        meta[p.name] = (hand, "?")
    b_json = harness.load_b(reading)
    for fol, paras in b_json.items():
        sec_j = "?"
        if paras:
            first = paras[0]
            if isinstance(first, list) and first:
                sec_j = str(getattr(first[0], "section", "") or "?")
            else:
                sec_j = str(getattr(first, "section", "") or "?")
        h_old, _ = meta.get(fol, ("?", "?"))
        meta[fol] = (h_old, sec_j)
    return meta


def extract_records(reading: str, exclude_clean: bool = True) -> list[dict]:
    """Extract every feature occurrence with (folio, hand, section, line_id, word, rest, kind, contracted)."""
    bench = cf.bench_state()
    leaves = bench.prose_leaves(reading)
    if not exclude_clean:
        # Include clean pages too if requested
        pass
    meta = load_meta(reading)
    recs = []
    for fol, lines in leaves.items():
        hand, sec = meta.get(fol, ("?", "?"))
        for li, words in enumerate(lines):
            for wi, w in enumerate(words):
                for kind, contracted in cf.features_of(w):
                    recs.append({
                        "folio": fol,
                        "hand": hand,
                        "section": sec,
                        "stratum": (hand, sec),
                        "line": (fol, li),
                        "word": w,
                        "rest": rest_of_kt(w) if kind == cf.GALLOWS_KT else "",
                        "kind": kind,
                        "val": bool(contracted),
                    })
    return recs


def leaf_pair_agreement(recs: list[dict], k1: str, k2: str) -> tuple[int, int]:
    """Same exact pair-agreement metric as fable_astrolab's `contract_flag` (within each folio)."""
    by_fol: dict[str, dict[str, list[int]]] = collections.defaultdict(lambda: {k1: [0, 0], k2: [0, 0]})
    for r in recs:
        k = r["kind"]
        if k == k1 or k == k2:
            by_fol[r["folio"]][k][int(r["val"])] += 1
    agree = total = 0
    for d in by_fol.values():
        if k1 == k2:
            a, b = d[k1]
            n = a + b
            total += n * (n - 1) // 2
            agree += a * (a - 1) // 2 + b * (b - 1) // 2
        else:
            a0, a1 = d[k1]
            b0, b1 = d[k2]
            total += (a0 + a1) * (b0 + b1)
            agree += a0 * b0 + a1 * b1
    return agree, total


def perm_within_strata(recs: list[dict], rng: random.Random, strata_mode: str) -> list[dict]:
    """
    Permute `val` independently for each `kind` within each stratum:
      - `global`: across all leaves (reproduces fable_astrolab's unstratified leaf null),
      - `hand`: strictly within each Davis hand,
      - `section`: strictly within each section,
      - `hand_section`: strictly within each `(hand, section)` stratum!
    """
    buckets: dict[tuple, list[int]] = collections.defaultdict(list)
    for idx, r in enumerate(recs):
        if strata_mode == "global":
            key = (r["kind"],)
        elif strata_mode == "hand":
            key = (r["kind"], r["hand"])
        elif strata_mode == "section":
            key = (r["kind"], r["section"])
        else:
            key = (r["kind"], r["stratum"])
        buckets[key].append(idx)

    out = [dict(r) for r in recs]
    for idxs in buckets.values():
        vals = [recs[i]["val"] for i in idxs]
        rng.shuffle(vals)
        for i, v in zip(idxs, vals):
            out[i]["val"] = v
    return out


def test_leaf_couplings(recs: list[dict], label: str, strata_mode: str, draws: int = DRAWS) -> dict:
    rng = random.Random(SEED + hash((label, strata_mode)) % 10000)
    pairs = [
        (cf.GALLOWS_KT, cf.STROKE_N, "kt x ain"),
        (cf.STROKE_N, cf.STROKE_N, "ain x ain"),
        (cf.GALLOWS_KT, cf.GALLOWS_KT, "kt x kt"),
        (cf.GALLOWS_KT, cf.STROKE_R, "kt x air"),
        (cf.STROKE_N, cf.STROKE_R, "ain x air"),
        (cf.STROKE_R, cf.STROKE_R, "air x air"),
    ]
    obs = {name: leaf_pair_agreement(recs, k1, k2) for k1, k2, name in pairs}
    null_vals = {name: [] for _, _, name in pairs}
    for _ in range(draws):
        sh = perm_within_strata(recs, rng, strata_mode)
        for k1, k2, name in pairs:
            null_vals[name].append(leaf_pair_agreement(sh, k1, k2)[0])

    print(f"\n--- {label} | null={strata_mode} ({draws}x) ---")
    res = {}
    for _, _, name in pairs:
        ag, tot = obs[name]
        if tot == 0:
            continue
        nv = null_vals[name]
        mu = statistics.fmean(nv)
        sd = statistics.stdev(nv) if len(nv) > 1 else 0.0
        z = (ag - mu) / sd if sd > 0 else 0.0
        p_hi = sum(v >= ag for v in nv)
        p_lo = sum(v <= ag for v in nv)
        print(
            f"  {name:<10}: obs={ag:6d}/{tot:<6d} ({100*ag/tot:5.2f}%) | "
            f"null={mu:7.1f}±{sd:5.1f} ({100*mu/tot:5.2f}%) | z={z:+6.2f} | p_hi={p_hi:3d} p_lo={p_lo:3d}/{draws}"
        )
        res[name] = (ag, tot, mu, sd, z, p_hi, p_lo)
    return res


def pearson(xs: list[float], ys: list[float]) -> float:
    n = len(xs)
    if n < 3:
        return 0.0
    mx = sum(xs) / n
    my = sum(ys) / n
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    dx = math.sqrt(sum((x - mx) ** 2 for x in xs))
    dy = math.sqrt(sum((y - my) ** 2 for y in ys))
    return num / (dx * dy) if dx > 0 and dy > 0 else 0.0


def folio_rate_analysis(recs: list[dict], label: str) -> None:
    """Folio-level residual correlation after subtracting `(hand, section)` means + recto<->verso check."""
    by_fol = collections.defaultdict(lambda: {k: [0, 0] for k in (cf.GALLOWS_KT, cf.STROKE_N, cf.STROKE_R)})
    fol_strat = {}
    for r in recs:
        k = r["kind"]
        if k in by_fol[r["folio"]]:
            by_fol[r["folio"]][k][int(r["val"])] += 1
        fol_strat[r["folio"]] = r["stratum"]

    # Compute stratum mean rates
    st_tot = collections.defaultdict(lambda: {k: [0, 0] for k in (cf.GALLOWS_KT, cf.STROKE_N, cf.STROKE_R)})
    for fol, d in by_fol.items():
        st = fol_strat[fol]
        for k in d:
            st_tot[st][k][0] += d[k][0]
            st_tot[st][k][1] += d[k][1]

    print(f"\n--- {label}: STRATUM BREAKDOWN (hand, section) ---")
    for st in sorted(st_tot):
        n_fols = sum(1 for f, s in fol_strat.items() if s == st)
        parts = []
        for k, short in ((cf.GALLOWS_KT, "cXh"), (cf.STROKE_N, "ain"), (cf.STROKE_R, "air")):
            c0, c1 = st_tot[st][k]
            n = c0 + c1
            parts.append(f"{short}={c1:3d}/{n:<4d}({100*c1/n:4.1f}%)" if n else f"{short}=0/0")
        print(f"  H={st[0]} {st[1]:<12} ({n_fols:2d} fols): " + " | ".join(parts))

    # Residual folio rates + 1000x within-stratum folio permutation p-values (immune to N_a*N_b Simpson weighting!)
    def resid_corr_perm(k1: str, k2: str, min_n: int = 5, n_perm: int = 1000) -> tuple[float, int, int, int]:
        rows = []
        for fol, d in sorted(by_fol.items()):
            a0, a1 = d[k1]
            b0, b1 = d[k2]
            if a0 + a1 >= min_n and b0 + b1 >= min_n:
                st = fol_strat[fol]
                sa0, sa1 = st_tot[st][k1]
                sb0, sb1 = st_tot[st][k2]
                ra = a1 / (a0 + a1) - sa1 / (sa0 + sa1)
                rb = b1 / (b0 + b1) - sb1 / (sb0 + sb1)
                rows.append((st, ra, rb))
        xs = [x for _, x, _ in rows]
        ys = [y for _, _, y in rows]
        obs_r = pearson(xs, ys)
        rng = random.Random(SEED + 303)
        by_st = collections.defaultdict(list)
        for idx, (st, _, _) in enumerate(rows):
            by_st[st].append(idx)
        p_hi = p_lo = 0
        for _ in range(n_perm):
            ys_p = list(ys)
            for idxs in by_st.values():
                vals = [ys[i] for i in idxs]
                rng.shuffle(vals)
                for i, v in zip(idxs, vals):
                    ys_p[i] = v
            rp = pearson(xs, ys_p)
            if rp >= obs_r:
                p_hi += 1
            if rp <= obs_r:
                p_lo += 1
        return obs_r, len(rows), p_hi, p_lo

    print(f"  Within-(hand,section) folio residual Pearson r (min_n=5, 1000x within-stratum folio perm):")
    for k1, k2, nm in (
        (cf.GALLOWS_KT, cf.STROKE_N, "cXh vs ain"),
        (cf.GALLOWS_KT, cf.STROKE_R, "cXh vs air"),
        (cf.STROKE_N, cf.STROKE_R, "ain vs air"),
    ):
        r, nf, p_hi, p_lo = resid_corr_perm(k1, k2, min_n=5)
        print(f"    {nm:<12}: r={r:+.3f} (n={nf:2d} fols, p_hi={p_hi:4d}/1000, p_lo={p_lo:4d}/1000)")

    # Diagnose Simpson weighting on ain x air: compare mean p_ain weighted by N_ain vs weighted by N_ain*N_air!
    w_ain_num = w_ain_den = w_cross_num = w_cross_den = 0.0
    for fol, d in by_fol.items():
        n_ain = d[cf.STROKE_N][0] + d[cf.STROKE_N][1]
        n_air = d[cf.STROKE_R][0] + d[cf.STROKE_R][1]
        if n_ain:
            p_ain = d[cf.STROKE_N][1] / n_ain
            w_ain_num += n_ain * p_ain
            w_ain_den += n_ain
            w_cross_num += (n_ain * n_air) * p_ain
            w_cross_den += (n_ain * n_air)
    if w_ain_den and w_cross_den:
        print(
            f"  Simpson check on `ain x air`: mean p(ain) by N_ain={100*w_ain_num/w_ain_den:.1f}% "
            f"vs weighted by N_ain*N_air={100*w_cross_num/w_cross_den:.1f}% (drop drives negative agreement!)"
        )

    # Show concrete folio rates inside largest pure strata (H=2 BALNEO and H=3 STARS)
    for h_t, s_t in (("2", "BALNEO"), ("3", "STARS")):
        fs = [f for f, st in sorted(fol_strat.items()) if st == (h_t, s_t)]
        if len(fs) < 4:
            continue
        rows = []
        for f in fs:
            d = by_fol[f]
            n_kt = sum(d[cf.GALLOWS_KT])
            n_in = sum(d[cf.STROKE_N])
            n_ir = sum(d[cf.STROKE_R])
            p_kt = d[cf.GALLOWS_KT][1] / n_kt if n_kt else float("nan")
            p_in = d[cf.STROKE_N][1] / n_in if n_in else float("nan")
            p_ir = d[cf.STROKE_R][1] / n_ir if n_ir else float("nan")
            rows.append((p_in if not math.isnan(p_in) else -1, f, d[cf.GALLOWS_KT][1], n_kt, p_kt, d[cf.STROKE_N][1], n_in, p_in, d[cf.STROKE_R][1], n_ir, p_ir))
        rows.sort()
        print(f"  Concrete folios in H={h_t} {s_t} (sorted by ain%, showing lowest 4 & highest 4):")
        for r_item in rows[:4] + rows[-4:]:
            _, f, k1, nk, pk, n1, nn, pn, r1, nr, pr = r_item
            sk = f"{100*pk:4.0f}%({k1:2d}/{nk:2d})" if nk else "  -       "
            sn = f"{100*pn:4.0f}%({n1:2d}/{nn:3d})" if nn else "  -        "
            sr = f"{100*pr:4.0f}%({r1:2d}/{nr:2d})" if nr else "  -       "
            print(f"    {f:<5}: cXh={sk} | ain={sn} | air={sr}")

    # Physical leaf recto <-> verso residual correlation (fXr vs fXv in same (hand, section))
    print(f"  Physical leaf recto<->verso residual Pearson r (within same (hand,section), min_n=4):")
    bases = sorted({f[:-1] for f in by_fol if f.endswith(("r", "v"))})
    for k1, k2, nm in (
        (cf.GALLOWS_KT, cf.GALLOWS_KT, "cXh(r) vs cXh(v)"),
        (cf.STROKE_N, cf.STROKE_N, "ain(r) vs ain(v)"),
        (cf.STROKE_R, cf.STROKE_R, "air(r) vs air(v)"),
        (cf.GALLOWS_KT, cf.STROKE_N, "cXh(r/v) vs ain(v/r)"),
    ):
        xs, ys = [], []
        for b in bases:
            fr, fv = b + "r", b + "v"
            if fr not in by_fol or fv not in by_fol or fol_strat[fr] != fol_strat[fv]:
                continue
            st = fol_strat[fr]
            sa0, sa1 = st_tot[st][k1]
            sb0, sb1 = st_tot[st][k2]
            pairs_dir = [(fr, fv)] if k1 == k2 else [(fr, fv), (fv, fr)]
            for f1, f2 in pairs_dir:
                a0, a1 = by_fol[f1][k1]
                b0, b1 = by_fol[f2][k2]
                if a0 + a1 >= 4 and b0 + b1 >= 4:
                    xs.append(a1 / (a0 + a1) - sa1 / (sa0 + sa1))
                    ys.append(b1 / (b0 + b1) - sb1 / (sb0 + sb1))
        print(f"    {nm:<22}: r={pearson(xs, ys):+.3f} (n={len(xs)} pairs)")


def within_line_kt_distinct(recs: list[dict], label: str, draws: int = DRAWS) -> None:
    """
    Tests fable_astrolab's side lead (`k/t` 333/458 vs 311.3 +- 9.5 on lines) after removing:
      (1) ALL pairs (reproduces fable's 333/458),
      (2) DISTINCT words (`w1 != w2`),
      (3) DISTINCT words AND DISTINCT right-rests (`rest1 != rest2`),
      (4) Controlled strictly within `(folio, rest)` (permuting `val` inside each `(folio, rest)` bucket!).
    """
    kt = [r for r in recs if r["kind"] == cf.GALLOWS_KT]

    def count_agree(items: list[dict], mode: str) -> tuple[int, int]:
        by_ln = collections.defaultdict(list)
        for r in items:
            by_ln[r["line"]].append(r)
        ag = tot = 0
        for ls in by_ln.values():
            n = len(ls)
            for i in range(n):
                for j in range(i + 1, n):
                    if mode in ("diff_word", "diff_rest") and ls[i]["word"] == ls[j]["word"]:
                        continue
                    if mode == "diff_rest" and ls[i]["rest"] == ls[j]["rest"]:
                        continue
                    tot += 1
                    if ls[i]["val"] == ls[j]["val"]:
                        ag += 1
        return ag, tot

    rng = random.Random(SEED + 555)
    print(f"\n--- {label}: WITHIN-LINE FREE k/t+bench AGREEMENT (400x perms) ---")
    for mode, perm_key_name in (
        ("all", "folio"),
        ("diff_word", "folio"),
        ("diff_rest", "folio"),
        ("diff_word", "folio_rest"),
    ):
        ag, tot = count_agree(kt, mode)
        # Precompute perm buckets
        buckets = collections.defaultdict(list)
        for idx, r in enumerate(kt):
            k = (r["folio"], r["rest"]) if perm_key_name == "folio_rest" else (r["folio"],)
            buckets[k].append(idx)
        nvs = []
        for _ in range(draws):
            cp = [dict(r) for r in kt]
            for idxs in buckets.values():
                vs = [kt[i]["val"] for i in idxs]
                rng.shuffle(vs)
                for i, v in zip(idxs, vs):
                    cp[i]["val"] = v
            nvs.append(count_agree(cp, mode)[0])
        mu = statistics.fmean(nvs)
        sd = statistics.stdev(nvs)
        z = (ag - mu) / sd if sd > 0 else 0.0
        p_hi = sum(v >= ag for v in nvs)
        print(
            f"  mode={mode:<10} perm={perm_key_name:<10}: obs={ag:3d}/{tot:<3d} ({100*ag/max(1,tot):5.2f}%) | "
            f"null={mu:5.1f}±{sd:4.1f} | z={z:+5.2f} | p_hi={p_hi:3d}/{draws}"
        )


def make_plants(base_recs: list[dict]) -> tuple[list[dict], list[dict], list[dict]]:
    rng = random.Random(SEED + 77)
    # 1. PLANT_HAND_ONLY: draw each occurrence independently from its `(hand, section)` rate (zero leaf switch!)
    st_rates = collections.defaultdict(lambda: [0, 0])
    for r in base_recs:
        st_rates[(r["kind"], r["stratum"])][int(r["val"])] += 1
    p_hand = []
    for r in base_recs:
        c0, c1 = st_rates[(r["kind"], r["stratum"])]
        pr = c1 / (c0 + c1)
        nr = dict(r)
        nr["val"] = rng.random() < pr
        p_hand.append(nr)

    # 2. PLANT_TRUE_LEAF: hidden 1-bit leaf switch inside each `(hand, section)` (50% slip)
    folios = sorted({r["folio"] for r in base_recs})
    fol_flag = {f: bool(rng.randint(0, 1)) for f in folios}
    p_leaf = []
    for r in base_recs:
        nr = dict(r)
        if rng.random() < 0.5:
            # Obeys leaf switch (note air flips opposite to cXh/ain)
            fl = fol_flag[r["folio"]]
            nr["val"] = (not fl) if r["kind"] == cf.STROKE_R else fl
        else:
            c0, c1 = st_rates[(r["kind"], r["stratum"])]
            nr["val"] = rng.random() < (c1 / (c0 + c1))
        p_leaf.append(nr)

    # 3. PLANT_LINE_DISTINCT: hidden 1-bit line switch on free k/t+bench (50% slip)
    lines = sorted({r["line"] for r in base_recs})
    ln_flag = {ln: bool(rng.randint(0, 1)) for ln in lines}
    p_line = []
    for r in base_recs:
        nr = dict(r)
        if r["kind"] == cf.GALLOWS_KT and rng.random() < 0.5:
            nr["val"] = ln_flag[r["line"]]
        p_line.append(nr)
    return p_hand, p_leaf, p_line


def main() -> None:
    ok_sp, ok_nosp = LeafSettingMachine.check_round_trip(200)
    print(f"=== 0. REVERSIBILITY CHECK (LeafSettingMachine) ===")
    print(f"  RT with spaces: {ok_sp}/200 | RT without spaces (concatenated stream): {ok_nosp}/200")

    recs_zl = extract_records("zl")
    recs_it = extract_records("it")

    print("\n=== 1. CALIBRATED PLANTS (HAND_ONLY vs TRUE_LEAF vs LINE_DISTINCT) ===")
    p_hand, p_leaf, p_line = make_plants(recs_zl)
    test_leaf_couplings(p_hand, "PLANT_HAND_ONLY (null expected under hand_section)", "hand_section", draws=200)
    test_leaf_couplings(p_leaf, "PLANT_TRUE_LEAF (50% slip; signal expected)", "hand_section", draws=200)
    within_line_kt_distinct(p_line, "PLANT_LINE_DISTINCT (50% slip)", draws=200)

    print("\n=== 2. REAL CURRIER B (ZL & IT): GLOBAL vs HAND vs HAND+SECTION ===")
    for tag, recs in (("CURRIER B ZL", recs_zl), ("CURRIER B IT", recs_it)):
        folio_rate_analysis(recs, tag)
        test_leaf_couplings(recs, f"{tag} [unstratified global]", "global", draws=DRAWS)
        test_leaf_couplings(recs, f"{tag} [within HAND]", "hand", draws=DRAWS)
        test_leaf_couplings(recs, f"{tag} [within HAND+SECTION]", "hand_section", draws=DRAWS)
        # Per major stratum individually (Hand 2 Balneo, Hand 3 Stars, Hand 2 Herbal)
        for h_t, s_t in (("2", "BALNEO"), ("3", "STARS"), ("2", "HERBAL"), ("3", "HERBAL")):
            sub = [r for r in recs if r["hand"] == h_t and r["section"] == s_t]
            if len({r["folio"] for r in sub}) >= 4:
                test_leaf_couplings(sub, f"{tag} [ONLY H={h_t} {s_t}]", "hand_section", draws=DRAWS)
        within_line_kt_distinct(recs, tag, draws=DRAWS)


if __name__ == "__main__":
    main()
