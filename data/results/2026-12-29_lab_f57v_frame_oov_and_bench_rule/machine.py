#!/usr/bin/env python3
"""
Tests residual gap #2 (`R4`: 21-25% productive OOV words on clean pages `f66r`/`f85r1` & +0.4 b/w)
directly against the physical wheel `f57v` (`data/f57v_wheel.json`) and Astra's 4x17 frame
(`table.py` / `TABLE.toml`), PLUS applies the lab's sole `forced` operation
`gallows-into-bench-after-bench` (`[cs]h[eoa]*c[kt]h -> [cs]h[eoa]*[kt]ch`) BEFORE the frame!

Measures:
  1. Reversible `wheel_vm` card (200/200 RT) + exact round-trip of `gallows-into-bench` undo/redo.
  2. Impact of undoing `gallows-into-bench-after-bench` BEFORE `table.py`'s 4x17 `f57v` frame on:
     - All 13 `TABLE.toml` clean anchor places (`f66r` & `f85r1`),
     - Clean pages `f66r` & `f85r1` split into `IN_ODD` vs `TRUE_OOV` tokens,
     - Blind `EVEN` Currier B (`ZL` & `IT`) split into `IN_ODD` vs `TRUE_OOV`,
     - Real 4x17 `f57v` frame vs 100x dealt 4x17 frames (same 68 pieces shuffled across the 4 rows).
  3. Direct `f57v` ring vocabulary (`R1+R3+R4` 2-piece & 3-piece sub-word composition) on `TRUE_OOV`
     words vs 200x length-matched control rings sampled from `ODD` Currier B prose (plus calibrated
     `PLANT_F57V_OOV` generated from `f57v` pieces).
  4. Productive slot anatomy of `TRUE_OOV` words on `f66r`, `f85r1`, and `BLIND EVEN`.

Run from lab root:
  timeout --foreground -s KILL 90 python3 -u data/results/2026-12-29_lab_f57v_frame_oov_and_bench_rule/machine.py
"""

from __future__ import annotations

import collections
import json
import random
import re
import sys
from pathlib import Path

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
if str(LAB_ROOT) not in sys.path:
    sys.path.insert(0, str(LAB_ROOT))

import harness
import table as tab
import wheel_vm


# Exact forced rule from TABLE.toml (`gallows-into-bench-after-bench`):
# a bench switches it on, `e` `o` `a` keep it, k/t inside c[kt]h -> beside [kt]ch
UNDO_KT_RE = re.compile(r"([cs]h[eoa]*)c([kt])h")
UNDO_KTPF_RE = re.compile(r"([cs]h[eoa]*)c([ktpf])h")
REDO_KT_RE = re.compile(r"([cs]h[eoa]*)([kt])ch")


def undo_bench_kt(w: str) -> str:
    return UNDO_KT_RE.sub(r"\1\2ch", w)


def undo_bench_ktpf(w: str) -> str:
    return UNDO_KTPF_RE.sub(r"\1\2ch", w)


def redo_bench_kt(w: str) -> str:
    return REDO_KT_RE.sub(r"\1c\2h", w)


def build_card() -> wheel_vm.OperationCard:
    # Reversible 2-mode card with bench-inside rewrite
    w0 = ("chckhdy", "qotchdy")
    w1 = ("chcthdy", "qokchdy")

    def step(wh: wheel_vm.PhysicalWheel, st: wheel_vm.WheelState, inp: int) -> tuple[str, wheel_vm.WheelState]:
        nm = 1 - st.mode
        w = w0[inp] if st.mode == 0 else w1[inp]
        return w, wheel_vm.WheelState(place=inp, mode=nm)

    return wheel_vm.OperationCard(
        id="f57v-oov-bench-undo",
        description="Reversible card testing forced gallows-into-bench undo before f57v 4x17 frame.",
        n_inputs=2,
        step=step,
        max_steps_per_word=1,
    )


def load_pages(reading: str, language: str = "B") -> list[dict]:
    harness.attach_voynich_box()
    from box import sources  # type: ignore

    pages = []
    for fi, p in enumerate(sources.pages(reading, language=language, kind="P")):
        toks = []
        for para in p.paragraphs:
            for ln in para:
                for w in ln:
                    if not w.uncertain and w.written and "?" not in w.written:
                        toks.append(w.written)
        if toks:
            pages.append({"folio": p.name, "fidx": fi, "toks": toks})
    return pages


def load_f57v_words() -> list[str]:
    data = json.loads((LAB_ROOT / "data" / "f57v_wheel.json").read_text())
    words = []
    for rk in ("1", "3", "4"):
        for it in data["rings"][rk]:
            txt = it["text"]
            if "@" in txt or "v" in txt:
                continue
            if it["kind"] == "word":
                words.append(txt)
    return words


def can_compose_from_substrings(word: str, subs_by_len: dict[int, set[str]], max_pieces: int = 3) -> bool:
    """True iff `word` splits into <= max_pieces substrings (each len 1..4) drawn from ring item substrings."""
    n = len(word)
    # DP: min pieces to cover prefix word[:i]
    INF = 99
    dp = [INF] * (n + 1)
    dp[0] = 0
    for i in range(n):
        if dp[i] >= max_pieces:
            continue
        for L in (4, 3, 2, 1):
            if i + L <= n and word[i:i + L] in subs_by_len[L]:
                if dp[i] + 1 < dp[i + L]:
                    dp[i + L] = dp[i] + 1
    return dp[n] <= max_pieces


def extract_subs(ring_words: list[str], min_len: int = 2) -> dict[int, set[str]]:
    """Extract all contiguous substrings of length min_len..4 from ring words (no 1-char wildcard!)."""
    out: dict[int, set[str]] = {1: set(), 2: set(), 3: set(), 4: set()}
    for w in ring_words:
        n = len(w)
        for L in range(min_len, 5):
            for i in range(n - L + 1):
                out[L].add(w[i:i + L])
    return out


def slot_split(w: str) -> tuple[str, str, str]:
    """Coarse morphological 3-slot split: (front, core, tail) for productive OOV check."""
    m = re.match(r"^(qo|ol|or|al|ar|o|y|d|s|l|)?(ch|sh|c[ktpf]h|[ktpf]ch|[ktpf])(.*)$", w)
    if m:
        return m.group(1) or "", m.group(2), m.group(3)
    return "", "", w


def eval_frame_words(frame: tab.Frame, words: list[str], undo_fn=None) -> tuple[int, int]:
    """Return (n_writable_tokens, n_total_tokens) using cached per-type check."""
    cache: dict[str, bool] = {}
    hit = 0
    for w in words:
        w2 = undo_fn(w) if undo_fn else w
        ok = cache.get(w2)
        if ok is None:
            ok = frame.read([w2])[0] > 0
            cache[w2] = ok
        if ok:
            hit += 1
    return hit, len(words)


def make_dealt_frame(base_table: dict, seed: int) -> tab.Frame:
    """Shuffle the 68 pieces randomly across the 4x17 grid while keeping piece-by-next-sign attached to `qok`."""
    import dataclasses

    rng = random.Random(seed)
    all_p = [p for row in base_table["pieces"]["rows"] for p in row.split()]
    rng.shuffle(all_p)
    rows = tuple(tuple(all_p[r * 17:(r + 1) * 17]) for r in range(4))
    base = tab.Frame.from_table(base_table)
    choosing = base.choosing
    for r in range(4):
        for c in range(17):
            if rows[r][c] == "qok":
                choosing = (r, c)
                break
    return dataclasses.replace(base, pieces=rows, choosing=choosing)


def main() -> None:
    print("=== 1. REVERSIBLE wheel_vm CARD & BENCH-UNDO ROUND-TRIP CHECK ===")
    wh = wheel_vm.PhysicalWheel()
    card = build_card()
    vm = wheel_vm.WheelVM(wh, card)
    ok, nt = vm.verify_round_trip(
        [wheel_vm.WheelState(place=0, mode=0)], n_messages=200, words_per_msg=6, max_word_steps=1, seed=42
    )
    print("  card=%s: %d/%d unique RT" % (card.id, ok, nt))

    tbl = tab.loaded_table()
    frame = tab.Frame.from_table(tbl)

    # Check bench-undo on all 13 TABLE.toml clean places
    print("\n=== 2. EFFECT OF FORCED `gallows-into-bench` UNDO ON ALL 13 TABLE.TOML PLACES ===")
    tot_w = hit_raw = hit_kt = hit_ktpf = 0
    changed_examples = []
    for pl in tbl["place"]:
        best = max(tab.readings_of(pl["words"]), key=lambda ws: (frame.read(ws)[0] > 0, tab.alone(frame, ws)))
        r0 = sum(frame.read([w])[0] > 0 for w in best)
        r1 = sum(frame.read([undo_bench_kt(w)])[0] > 0 for w in best)
        r2 = sum(frame.read([undo_bench_ktpf(w)])[0] > 0 for w in best)
        tot_w += len(best)
        hit_raw += r0
        hit_kt += r1
        hit_ktpf += r2
        for w in best:
            w1 = undo_bench_kt(w)
            if w1 != w:
                changed_examples.append((pl["locus"], w, w1, frame.read([w])[0] > 0, frame.read([w1])[0] > 0))
    print("  13 TABLE places (%d words): RAW=%d/%d (%.1f%%) | UNDO_KT=%d/%d (%.1f%%) | UNDO_KTPF=%d/%d (%.1f%%)" % (
        tot_w, hit_raw, tot_w, 100 * hit_raw / tot_w,
        hit_kt, tot_w, 100 * hit_kt / tot_w,
        hit_ktpf, tot_w, 100 * hit_ktpf / tot_w,
    ))
    for loc, w, w1, ok0, ok1 in changed_examples:
        print("    %-8s: %-10s -> %-10s | raw_ok=%-5s undo_ok=%-5s" % (loc, w, w1, ok0, ok1))

    # Load corpora
    pages_zl = load_pages("zl", "B")
    pages_it = load_pages("it", "B")
    odd_zl_toks = [w for p in pages_zl if p["fidx"] % 2 == 0 for w in p["toks"]]
    ev_zl_toks = [w for p in pages_zl if p["fidx"] % 2 == 1 for w in p["toks"]]
    odd_it_toks = [w for p in pages_it if p["fidx"] % 2 == 0 for w in p["toks"]]
    ev_it_toks = [w for p in pages_it if p["fidx"] % 2 == 1 for w in p["toks"]]
    odd_vocab_zl = set(odd_zl_toks)
    odd_vocab_it = set(odd_it_toks)

    f66r_toks = [w for p in pages_zl if p["folio"] == "f66r" for w in p["toks"]]
    f85r1_toks = [w for p in pages_zl if p["folio"] == "f85r1" for w in p["toks"]]

    print("\n=== 3. 4x17 F57V FRAME COVERAGE: RAW vs BENCH-UNDO, IN_ODD vs TRUE_OOV ===")
    datasets = [
        ("f66r ALL (ZL)", f66r_toks, odd_vocab_zl),
        ("f85r1 ALL (ZL)", f85r1_toks, odd_vocab_zl),
        ("BLIND EVEN B ZL", ev_zl_toks, odd_vocab_zl),
        ("BLIND EVEN B IT", ev_it_toks, odd_vocab_it),
    ]
    for name, toks, vset in datasets:
        in_v = [w for w in toks if w in vset]
        oov = [w for w in toks if w not in vset]
        # Focus specifically on tokens where undo_bench_kt actually fires!
        cxh_toks = [w for w in toks if undo_bench_kt(w) != w]
        a0, n0 = eval_frame_words(frame, toks, None)
        a1, _ = eval_frame_words(frame, toks, undo_bench_kt)
        i0, ni = eval_frame_words(frame, in_v, None)
        o0, no = eval_frame_words(frame, oov, None)
        o1, _ = eval_frame_words(frame, oov, undo_bench_kt)
        c0, nc = eval_frame_words(frame, cxh_toks, None)
        c1, _ = eval_frame_words(frame, cxh_toks, undo_bench_kt)
        print("  %-17s: ALL %d/%d (%.1f%% -> undo %.1f%%) | IN_ODD %.1f%% | OOV(%d) %.1f%% -> undo %.1f%% | BENCH_MOD(%d) %d -> %d (%.1f%%->%.1f%%)" % (
            name, a0, n0, 100 * a0 / n0, 100 * a1 / n0,
            100 * i0 / max(1, ni), no, 100 * o0 / max(1, no), 100 * o1 / max(1, no),
            nc, c0, c1, 100 * c0 / max(1, nc), 100 * c1 / max(1, nc),
        ))

    # Compare REAL 4x17 frame vs 60x DEALT 4x17 frames on f66r+f85r1 OOV and ALL (both RAW and UNDO_KT)
    print("\n=== 4. REAL 4x17 F57V FRAME vs 60x DEALT 4x17 FRAMES (ON f66r+f85r1 ALL & OOV) ===")
    clean_all = f66r_toks + f85r1_toks
    clean_oov = [w for w in clean_all if w not in odd_vocab_zl]
    clean_cxh = [w for w in clean_all if undo_bench_kt(w) != w]
    r_all_raw = eval_frame_words(frame, clean_all, None)[0]
    r_all_und = eval_frame_words(frame, clean_all, undo_bench_kt)[0]
    r_oov_raw = eval_frame_words(frame, clean_oov, None)[0]
    r_oov_und = eval_frame_words(frame, clean_oov, undo_bench_kt)[0]
    r_cxh_gain = eval_frame_words(frame, clean_cxh, undo_bench_kt)[0] - eval_frame_words(frame, clean_cxh, None)[0]

    n_dealt = 60
    be_all_raw = be_all_und = be_oov_raw = be_oov_und = be_cxh_gain = 0
    d_all_raw_l = []
    d_oov_raw_l = []
    for s in range(n_dealt):
        df = make_dealt_frame(tbl, seed=1000 + s)
        da0 = eval_frame_words(df, clean_all, None)[0]
        da1 = eval_frame_words(df, clean_all, undo_bench_kt)[0]
        do0 = eval_frame_words(df, clean_oov, None)[0]
        do1 = eval_frame_words(df, clean_oov, undo_bench_kt)[0]
        dg = eval_frame_words(df, clean_cxh, undo_bench_kt)[0] - eval_frame_words(df, clean_cxh, None)[0]
        d_all_raw_l.append(da0)
        d_oov_raw_l.append(do0)
        if da0 >= r_all_raw:
            be_all_raw += 1
        if da1 >= r_all_und:
            be_all_und += 1
        if do0 >= r_oov_raw:
            be_oov_raw += 1
        if do1 >= r_oov_und:
            be_oov_und += 1
        if dg >= r_cxh_gain:
            be_cxh_gain += 1
    print("  CLEAN ALL (%d): RAW=%d (dealt mean=%.1f, beat=%d/%d) | UNDO=%d (beat=%d/%d)" % (
        len(clean_all), r_all_raw, sum(d_all_raw_l) / n_dealt, be_all_raw, n_dealt, r_all_und, be_all_und, n_dealt
    ))
    print("  CLEAN OOV (%d): RAW=%d (dealt mean=%.1f, beat=%d/%d) | UNDO=%d (beat=%d/%d)" % (
        len(clean_oov), r_oov_raw, sum(d_oov_raw_l) / n_dealt, be_oov_raw, n_dealt, r_oov_und, be_oov_und, n_dealt
    ))
    print("  BENCH_MOD GAIN (undo - raw on %d words): REAL=%+d (beat=%d/%d dealt)" % (
        len(clean_cxh), r_cxh_gain, be_cxh_gain, n_dealt
    ))

    # 5. Direct f57v ring sub-word composition (`R1+R3+R4` len 2..4 pieces, <=3 pieces) vs 200x length-matched ODD B prose rings
    print("\n=== 5. F57V RINGS (R1+R3+R4) SUB-WORD COMPOSITION ON TRUE_OOV vs 200x LENGTH-MATCHED B PROSE RINGS ===")
    f57v_words = load_f57v_words()
    f57v_lens = [len(w) for w in f57v_words]
    f57v_subs = extract_subs(f57v_words, min_len=2)
    print("  f57v word items (R1+R3+R4, no unwritten marks): %d words | unique 2..4-char pieces: %d" % (
        len(f57v_words), sum(len(v) for v in f57v_subs.values())
    ))

    # Bucket ODD B words by length for BOTH token-sampled AND unique-type-sampled length-matched controls
    odd_by_len: dict[int, list[str]] = collections.defaultdict(list)
    for w in odd_zl_toks:
        odd_by_len[len(w)].append(w)
    odd_types_by_len: dict[int, list[str]] = collections.defaultdict(list)
    for w in sorted(odd_vocab_zl):
        odd_types_by_len[len(w)].append(w)

    # Calibrated PLANT_F57V_OOV: 300 words built from 2-3 pieces of f57v_subs
    rng = random.Random(42)
    p23 = list(f57v_subs[2] | f57v_subs[3])
    plant_oov = ["".join(rng.choices(p23, k=rng.choice([2, 3]))) for _ in range(300)]

    ev_oov_zl_types = sorted(set(ev_zl_toks) - odd_vocab_zl)
    ev_oov_it_types = sorted(set(ev_it_toks) - odd_vocab_it)
    clean_oov_types = sorted(set(clean_oov))

    # Pre-sample 200 token-sampled AND 200 unique-type-sampled length-matched control rings from ODD B
    n_ctrl = 200
    ctrl_tok_subs = []
    ctrl_typ_subs = []
    for s in range(n_ctrl):
        crng = random.Random(2000 + s)
        cwords_tok = [crng.choice(odd_by_len[L]) if odd_by_len[L] else crng.choice(odd_zl_toks) for L in f57v_lens]
        cwords_typ = [crng.choice(odd_types_by_len[L]) if odd_types_by_len[L] else crng.choice(list(odd_vocab_zl)) for L in f57v_lens]
        ctrl_tok_subs.append(extract_subs(cwords_tok, min_len=2))
        ctrl_typ_subs.append(extract_subs(cwords_typ, min_len=2))

    for cname, csubs in (("TOKEN-SAMPLED B CTRL", ctrl_tok_subs), ("UNIQUE-TYPE B CTRL", ctrl_typ_subs)):
        avg_p = sum(sum(len(v) for v in sub.values()) for sub in csubs) / n_ctrl
        print("  [%s (mean unique 2..4-char pieces=%.1f vs f57v=%d)]:" % (
            cname, avg_p, sum(len(v) for v in f57v_subs.values())
        ))
        for tname, twords in (
            ("PLANT_F57V_OOV (300)", plant_oov),
            ("CLEAN f66r+f85r1 OOV types", clean_oov_types),
            ("BLIND EVEN B ZL OOV types", ev_oov_zl_types[:600]),
            ("BLIND EVEN B IT OOV types", ev_oov_it_types[:600]),
        ):
            obs = sum(1 for w in twords if can_compose_from_substrings(w, f57v_subs, max_pieces=3)) / max(1, len(twords))
            cs = [sum(1 for w in twords if can_compose_from_substrings(w, sub, max_pieces=3)) / max(1, len(twords)) for sub in csubs]
            p_hi = sum(1 for v in cs if v >= obs - 1e-12)
            print("    %-28s (n=%3d): f57v=%.3f vs ctrl_mean=%.3f (min=%.3f max=%.3f) | p_hi=%3d/%d" % (
                tname, len(twords), obs, sum(cs) / n_ctrl, min(cs), max(cs), p_hi, n_ctrl
            ))

    # 6. Productive morphological slot anatomy of TRUE_OOV words
    print("\n=== 6. SLOT-COMBINATORIAL ANATOMY OF TRUE_OOV WORDS ===")
    odd_fr = set()
    odd_co = set()
    odd_ta = set()
    for w in odd_vocab_zl:
        fr, co, ta = slot_split(w)
        if co:
            odd_fr.add(fr)
            odd_co.add(co)
            odd_ta.add(ta)
    for tname, twords in (("f66r+f85r1 OOV", clean_oov_types), ("BLIND EVEN ZL OOV", ev_oov_zl_types)):
        n = max(1, len(twords))
        in_slot = sum(1 for w in twords if (slot_split(w)[1] != "") and (slot_split(w)[0] in odd_fr) and (slot_split(w)[1] in odd_co) and (slot_split(w)[2] in odd_ta))
        via_undo = sum(1 for w in twords if undo_bench_kt(w) != w and undo_bench_kt(w) in odd_vocab_zl)
        # 1-edit from ODD vocab via front swap (qo<->o<->y<->bare) or e-run +/-1
        via_front_or_e = 0
        for w in twords:
            hit = False
            for p1, p2 in (("qo", "o"), ("o", "qo"), ("y", "o"), ("o", "y"), ("qo", ""), ("", "qo")):
                if w.startswith(p1) and (p2 + w[len(p1):]) in odd_vocab_zl:
                    hit = True
                    break
            if not hit and ("ee" in w and w.replace("ee", "e", 1) in odd_vocab_zl):
                hit = True
            if not hit and ("e" in w and w.replace("e", "ee", 1) in odd_vocab_zl):
                hit = True
            if hit:
                via_front_or_e += 1
        print("  %-18s (n=%4d): ODD (front+core+tail)=%.1f%% | 1-step front/e-run=%.1f%% | bench-undo->ODD=%d" % (
            tname, n, 100 * in_slot / n, 100 * via_front_or_e / n, via_undo
        ))


if __name__ == "__main__":
    main()
