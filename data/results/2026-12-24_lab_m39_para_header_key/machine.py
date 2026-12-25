"""
Astrolab Machine 39: Paragraph-Header Key Hypothesis (`FIRST` line & initial `p/f/t/k` vs
`BODY` lines) + Root Cause of `P31` (2nd Paragraph Line Avoiding `q-`).

Anchors:
- `f66r_clean.txt` (`f66r.50 pdaiin...`, `f66r.57 tocpheey...`, `f66r.63 pchof...`,
  `f66r.67 psheody...`, `f66r.70 todeeey...`) & `f85r1_clean.txt` (`10` paragraphs).
- Directly follows up `M37` (which proved `ME_col` clustering jumps at the PARAGRAPH boundary,
  `+0.8-1.05 pp`) and `M32` (`-m` blocks `q-` on next `w0`).

Three falsifiable questions (calibrated on `PLANT_PARA_KEY` + real Currier B ZL & IT):
1. **Does the paragraph's opening sign (`p/f` vs `t/k` vs other on `w0` of line 0) act as a
   KEY selecting the vocabulary/knobs of the rest of the paragraph (`lines 1..end`)?**
   - Build strictly reversible `M39ParaHeaderKeyWheel` (`assert read(write(para)) == para` on 100%
     of synthetic and anchor paragraphs).
   - Calibrate on `PLANT_PARA_KEY`: opening key `p` vs `t` selects distinct body tables; blind
     `ODD -> EVEN` prediction of `ME_col` in `BODY` from `header_key` must be strongly positive.
   - Test on Currier B (`zl` + `it`): blind `ODD -> EVEN` gain AND 200x within-folio shuffle
     comparing `p/f`-opened vs `t/k`-opened vs other paragraphs on `BODY` (`lines 1..end` ONLY):
     `q-`, `ee`, `-aiin/-ain`, `-edy/-dy`, `t/(k+t)`, `ME_col`!
2. **Is `FIRST` line (`line 0`) lexically distinct from `BODY` (`lines 1..end`) — like a rubric
   or header — or does it share the same paragraph vocabulary?**
   - Compare interior-word `ME_col` match rate: `FIRST <-> BODY` vs `BODY <-> BODY` vs
     `DIFF_PARA_SAME_FOLIO`!
3. **What causes `P31` (2nd line of paragraph has only ~6% `q-` on `w0` vs ~21% on 3rd+ lines)?**
   - Stratify `w0` of `line 1 (SECOND)` vs `line 2+ (MIDDLE/LAST)` by whether the previous line
     ended in **`-m`** vs **non-`-m`**! Does `FIRST` end in `-m` more often, OR does `SECOND`
     suppress `q-` even after non-`-m` (and does it affect only `w0` or also `w1..end`)?
"""

from __future__ import annotations

import math
import random
import re
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))
import harness  # noqa: E402


CXH_RE = re.compile(r"c[tkpf]h")


def split_pme(word: str) -> tuple[str, str, str]:
    p = ""
    rest = word
    for pref in ("qo", "q", "o", "d", "y", "s", "l"):
        if pref == "s" and rest.startswith("sh"):
            continue
        if rest.startswith(pref) and len(rest) > len(pref):
            p = pref
            rest = rest[len(pref) :]
            break

    e = ""
    m = rest
    m_end = re.search(r"(e*(?:edy|dy|ey|y|aiin|ain|iin|in|ol|al|ar|or|am|om|m|n|r|l|s))$", rest)
    if m_end and m_end.start() > 0:
        m = rest[: m_end.start()]
        e = m_end.group(1)
    elif m_end and not p:
        m = ""
        e = m_end.group(1)
    return (p or "_", m or "_", e or "_")


def me_col(word: str) -> tuple[str, str]:
    _, m, e = split_pme(word)
    mc = CXH_RE.sub("CXH", m)
    mc = mc.replace("sh", "CH").replace("ch", "CH")
    mc = mc.replace("t", "k").replace("f", "p")
    ec = re.sub(r"e+", "e", e)
    ec = re.sub(r"i+", "i", ec)
    if ec in ("ol", "al"):
        ec = "AL"
    elif ec in ("ar", "or"):
        ec = "AR"
    return (mc, ec)


def header_key(first_line: harness.ParaLine) -> str:
    w0 = first_line.first_word
    if w0.startswith("p"):
        return "p"
    if w0.startswith("f"):
        return "f"
    if w0.startswith("t"):
        return "t"
    if w0.startswith("k"):
        return "k"
    if w0.startswith(("s", "d", "o", "y")):
        return w0[0]
    return "oth"


# ---------------------------------------------------------------------------
# Strictly Reversible Paragraph-Header Key Machine (`M39ParaHeaderKeyWheel`)
# ---------------------------------------------------------------------------


class M39ParaHeaderKeyWheel:
    """
    Strictly reversible paragraph-keyed wheel:
    - Paragraph header key `k in {0, 1}` is signaled by opening prefix `p` (`k=0`) vs `t` (`k=1`)
      on `w0` of line 0.
    - All subsequent body words (`lines 1..end`) encode symbols `0..16` using `table[k]`.
    - Reader reads `k` from line 0's `w0` and decodes every body symbol losslessly (`assert`).
    """

    def __init__(self) -> None:
        self.tables = [
            [
                "qokedy", "okedy", "qokeey", "okeey", "qokal", "okal", "qokar", "okar",
                "shedy", "chedy", "qokdy", "okdy", "qokey", "okey", "qokor", "okor", "qokam",
            ],
            [
                "otaiin", "daiin", "otar", "dar", "otal", "dal", "otain", "dain",
                "shol", "chol", "otdy", "dydy", "otey", "dey", "otor", "dor", "otam",
            ],
        ]
        self.invs = [{w: i for i, w in enumerate(t)} for t in self.tables]
        self.key_pref = {0: "p", 1: "t"}
        self.pref_key = {"p": 0, "t": 1}

    def write_para(self, key: int, header_rest: list[str], body_lines: list[list[int]]) -> list[list[str]]:
        line0 = [self.key_pref[key] + header_rest[0]] + list(header_rest[1:])
        out = [line0]
        for syms in body_lines:
            out.append([self.tables[key][x] for x in syms])
        return out

    def read_para(self, para: list[list[str]]) -> tuple[int, list[str], list[list[int]]]:
        w0 = para[0][0]
        key = self.pref_key[w0[0]]
        header_rest = [w0[1:]] + list(para[0][1:])
        body_lines = [[self.invs[key][w] for w in ln] for ln in para[1:]]
        return key, header_rest, body_lines


def cond_ce_gain_mbit(train_pairs: list[tuple[str, tuple]], test_pairs: list[tuple[str, tuple]], alpha: float = 0.5) -> float:
    vocab = sorted({y for _, y in train_pairs} | {y for _, y in test_pairs})
    V = max(len(vocab), 1)
    y_cnt = Counter(y for _, y in train_pairs)
    tot = len(train_pairs) + alpha * V
    xy: dict[str, Counter] = defaultdict(Counter)
    xt = Counter()
    for x, y in train_pairs:
        xy[x][y] += 1
        xt[x] += 1
    ce_u = 0.0
    ce_c = 0.0
    for x, y in test_pairs:
        ce_u -= math.log2((y_cnt[y] + alpha) / tot)
        ce_c -= math.log2((xy[x][y] + alpha) / (xt[x] + alpha * V))
    return 1000.0 * (ce_u - ce_c) / max(len(test_pairs), 1)


def within_folio_binary_shuffle(
    records: list[tuple[str, int, float]],
    n_shuf: int = 200,
    seed: int = 42,
) -> tuple[float, float, float, int]:
    by_f: dict[str, list[tuple[int, float]]] = defaultdict(list)
    for f, k, v in records:
        by_f[f].append((k, v))
    active = [g for g in by_f.values() if any(k == 1 for k, _ in g) and any(k == 0 for k, _ in g)]
    v1 = [v for g in active for k, v in g if k == 1]
    v0 = [v for g in active for k, v in g if k == 0]
    if not v1 or not v0:
        return 0.0, 0.0, 0.0, n_shuf
    m1 = sum(v1) / len(v1)
    m0 = sum(v0) / len(v0)
    obs = m1 - m0
    rng = random.Random(seed)
    ge = 0
    for _ in range(n_shuf):
        s1 = s0 = 0.0
        c1 = c0 = 0
        for g in active:
            ks = [k for k, _ in g]
            rng.shuffle(ks)
            for k, (_, v) in zip(ks, g):
                if k == 1:
                    s1 += v
                    c1 += 1
                else:
                    s0 += v
                    c0 += 1
        if abs((s1 / c1) - (s0 / c0)) >= abs(obs):
            ge += 1
    return m1, m0, obs, ge


def analyze_paragraphs(name: str, by_folio: dict[str, list[list[harness.ParaLine]]]) -> None:
    odd_f, even_f = harness.odd_even_split(by_folio)

    # 1. Blind ODD -> EVEN prediction of BODY ME_col from paragraph header_key
    tr_hk, te_hk = [], []
    # Also per-paragraph body feature vectors for within-folio shuffle (`p/f` vs `non-p/f`)
    para_feats: list[tuple[str, str, int, list[str]]] = []  # (folio, hkey, has_pf_line0, body_words)
    for f, paras in sorted(by_folio.items()):
        tgt = tr_hk if f in odd_f else te_hk
        for para in paras:
            if len(para) < 2:
                continue
            hk = header_key(para[0])
            has_pf0 = 1 if any(("p" in w or "f" in w) for w in para[0].words) else 0
            body_words = [w for ln in para[1:] for w in ln.words]
            para_feats.append((f, hk, has_pf0, body_words))
            for w in body_words:
                tgt.append((hk, me_col(w)))

    hk_gain = cond_ce_gain_mbit(tr_hk, te_hk)
    print(f"\n=== {name} (multi-line paras={len(para_feats)}) ===")
    print(f"  1. Blind ODD->EVEN gain (header_key(w0) -> BODY ME_col, test words={len(te_hk)}): {hk_gain:+6.2f} mbit/word")

    # Within-folio shuffle: `p/f`-opened vs other paragraphs on BODY (`lines 1..end`)
    print("  2. Within-folio shuffle: `p/f`-opened vs non-`p/f` paragraphs on BODY (`lines 1..end`, 200x):")
    for fname, fn in [
        ("body q-", lambda ws: sum(1 for w in ws if w.startswith("q")) / len(ws)),
        ("body has ee", lambda ws: sum(1 for w in ws if "ee" in w) / len(ws)),
        ("body -aiin/ain", lambda ws: sum(1 for w in ws if w.endswith(("aiin", "ain"))) / len(ws)),
        ("body -edy/-dy", lambda ws: sum(1 for w in ws if w.endswith(("edy", "dy"))) / len(ws)),
        ("body t/(k+t)", lambda ws: sum(1 for w in ws if "t" in w and "k" not in w) / max(sum(1 for w in ws if ("t" in w) ^ ("k" in w)), 1)),
    ]:
        recs = [(f, 1 if hk in ("p", "f") else 0, fn(ws)) for f, hk, _, ws in para_feats if ws]
        m1, m0, diff, pcnt = within_folio_binary_shuffle(recs, n_shuf=200, seed=39)
        print(f"    {fname:16s}: pf={100*m1:5.1f}%  other={100*m0:5.1f}%  diff={100*diff:+5.2f}pp  (p={pcnt:3d}/200)")

    # 3. Lexical scope: FIRST <-> BODY vs BODY <-> BODY vs DIFF_PARA_SAME_FOLIO (interior words w1..w_{-2} only!)
    fb_m = fb_n = bb_m = bb_n = dp_m = dp_n = 0
    for f, paras in sorted(by_folio.items()):
        p_first = []
        p_body = []
        for para in paras:
            if len(para) < 3:
                continue
            f_ws = [me_col(w) for w in para[0].words[1:-1]] if len(para[0].words) >= 4 else []
            b_lines = [[me_col(w) for w in ln.words[1:-1]] for ln in para[1:] if len(ln.words) >= 4]
            if not f_ws or len(b_lines) < 2:
                continue
            p_first.append(f_ws)
            b_all = [w for ln in b_lines for w in ln]
            p_body.append(b_all)
            # FIRST <-> BODY
            c_f, c_b = Counter(f_ws), Counter(b_all)
            fb_n += len(f_ws) * len(b_all)
            fb_m += sum(c_f[k] * c_b[k] for k in set(c_f) & set(c_b))
            # BODY <-> BODY (different lines in same para)
            for i in range(len(b_lines)):
                for j in range(i + 1, len(b_lines)):
                    ci, cj = Counter(b_lines[i]), Counter(b_lines[j])
                    bb_n += len(b_lines[i]) * len(b_lines[j])
                    bb_m += sum(ci[k] * cj[k] for k in set(ci) & set(cj))
        for i in range(len(p_body)):
            for j in range(i + 1, len(p_body)):
                ci, cj = Counter(p_body[i]), Counter(p_body[j])
                dp_n += len(p_body[i]) * len(p_body[j])
                dp_m += sum(ci[k] * cj[k] for k in set(ci) & set(cj))
    print("  3. FIRST line vs BODY lexical match (ME_col, interior words w1..w_{-2}):")
    print(f"    FIRST <-> BODY:        {100*fb_m/max(fb_n,1):5.2f}% (n={fb_n})")
    print(f"    BODY <-> BODY (same):  {100*bb_m/max(bb_n,1):5.2f}% (n={bb_n})")
    print(f"    BODY <-> BODY (diff p):{100*dp_m/max(dp_n,1):5.2f}% (n={dp_n})")

    # 4. Root cause of P31 (2nd paragraph line avoiding q- on w0): stratify by prev_line ends -m!
    sec_m_q = sec_m_n = sec_nm_q = sec_nm_n = 0
    mid_m_q = mid_m_n = mid_nm_q = mid_nm_n = 0
    sec_body_q = sec_body_n = mid_body_q = mid_body_n = 0
    first_ends_m = first_n = mid_ends_m = mid_n = 0
    for f, paras in sorted(by_folio.items()):
        for para in paras:
            if len(para) < 3:
                continue
            for li in range(len(para) - 1):
                prev_m = para[li].last_word.endswith("m")
                nxt = para[li + 1]
                q0 = 1 if nxt.first_word.startswith("q") else 0
                if li == 0:
                    first_n += 1
                    first_ends_m += int(prev_m)
                    if prev_m:
                        sec_m_n += 1
                        sec_m_q += q0
                    else:
                        sec_nm_n += 1
                        sec_nm_q += q0
                    for w in nxt.words[1:]:
                        sec_body_n += 1
                        sec_body_q += int(w.startswith("q"))
                else:
                    mid_n += 1
                    mid_ends_m += int(prev_m)
                    if prev_m:
                        mid_m_n += 1
                        mid_m_q += q0
                    else:
                        mid_nm_n += 1
                        mid_nm_q += q0
                    for w in nxt.words[1:]:
                        mid_body_n += 1
                        mid_body_q += int(w.startswith("q"))
    print("  4. Root cause of P31 (2nd para line `q-` drop), stratified by prev_line `-m`:")
    print(f"    Prev line ends -m: FIRST={100*first_ends_m/max(first_n,1):4.1f}% (n={first_n}) vs MIDDLE={100*mid_ends_m/max(mid_n,1):4.1f}% (n={mid_n})")
    print(f"    w0 is q- | prev!=-m: SECOND={100*sec_nm_q/max(sec_nm_n,1):4.1f}% (n={sec_nm_n}) vs 3rd+={100*mid_nm_q/max(mid_nm_n,1):4.1f}% (n={mid_nm_n})")
    print(f"    w0 is q- | prev==-m: SECOND={100*sec_m_q/max(sec_m_n,1):4.1f}% (n={sec_m_n}) vs 3rd+={100*mid_m_q/max(mid_m_n,1):4.1f}% (n={mid_m_n})")
    print(f"    Body w1..end is q-:  SECOND={100*sec_body_q/max(sec_body_n,1):4.1f}% vs 3rd+={100*mid_body_q/max(mid_body_n,1):4.1f}%")


def make_planted_para_corpus(wheel: M39ParaHeaderKeyWheel, seed: int = 39) -> dict[str, list[list[harness.ParaLine]]]:
    rng = random.Random(seed)
    by_folio: dict[str, list[list[harness.ParaLine]]] = {}
    for fi in range(40):
        fname = f"f{100+fi}r"
        paras = []
        for pi in range(6):
            key = rng.randrange(2)
            header = ["cheol", "daiin", "shedy", "qokedy", "otar", "chedy"]
            body_syms = [[rng.randrange(17) for _ in range(8)] for _ in range(4)]
            written = wheel.write_para(key, header, body_syms)
            plines = [
                harness.ParaLine(fname, "SYN", pi, li, len(written), f"{fname}.{pi*5+li}", tuple(ws))
                for li, ws in enumerate(written)
            ]
            paras.append(plines)
        by_folio[fname] = paras
    return by_folio


def main() -> None:
    t0 = time.time()
    print("Astrolab M39: Paragraph-Header Key (`FIRST` & `p/f` -> `BODY`) & `P31` Root Cause")

    # 1. Verify 100% round-trip of M39ParaHeaderKeyWheel
    wheel = M39ParaHeaderKeyWheel()
    rng = random.Random(39)
    samples = [
        (rng.randrange(2), ["daiin", "shedy", "otar", "chedy"], [[rng.randrange(17) for _ in range(7)] for _ in range(3)])
        for _ in range(100)
    ]
    for k, h, b in samples:
        w = wheel.write_para(k, h, b)
        assert wheel.read_para(w) == (k, h, b)
    print("  [ROUND-TRIP PASS] M39ParaHeaderKeyWheel: 100/100 paragraphs (100%)")

    # 2. Calibration on PLANT_PARA_KEY
    analyze_paragraphs("PLANT_PARA_KEY (header p/t selects body table)", make_planted_para_corpus(wheel, seed=39))

    # 3. Real Currier B (ZL and IT)
    for reading in ("zl", "it"):
        analyze_paragraphs(f"CURRIER B ({reading.upper()})", harness.load_b(reading, min_words=3))

    print(f"\nDone in {time.time() - t0:.2f}s.")


if __name__ == "__main__":
    main()
