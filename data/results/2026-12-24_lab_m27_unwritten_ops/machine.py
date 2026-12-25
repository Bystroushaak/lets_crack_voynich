"""
Astrolab Machine 27 (Lab Task 01): Astra's Operation Table for Unwritten Wheel Signs on `f57v`
Driven by Real 17-Letter Medieval Latin (`box.plaintext.latin17`).

Tests the core insight recorded in `BRIEF.md` Direction 5:
- On `f57v` Ring 2 (4x17 = 68 places), 5-6 of the 17 signs (`v`, `@169;v`, `@170;`, `@171;`, `@172;`,
  plus rare `x`) are unwritten in Currier B text, and unwritten marks/signs also appear on R1, R3, R4.
- When the scribe aims a beak on R2 at a plaintext letter `c` and reads from the wheel, landing on an
  unwritten sign does NOT emit that sign — instead it executes a wheel/script operation from an op-table
  (quarter-turn, ring-switch, word-break/space, prefix/bench operator, reset).
- Real medieval Latin cleartext (not uniform noise!) drives the input and distorts output statistics.

M27 runs three sharp, strictly reversible parts:
1. Exact anatomy of the 17 R2 signs in Currier B (`ZL` & `IT`) + `latin17` cleartext frequency profile.
2. Three concrete, strictly reversible (`assert read(write(x)) == x`, space-free decoding!) op-table
   machines on the real post-`tedar` `f57v` wheel (`R1..R4`), tested on BOTH real `latin17` cleartext
   AND uniform random input (to measure exact cleartext distortion!):
   - `OP_A` (R2-beak direct op-table: writable R2 signs emit glyph/core, 6 unwritten R2 signs execute
     structural operators: `v`=SPACE+QTURN, `@169;v`=BENCH(`ch/sh`), `@170;`=PREFIX(`qo-`),
     `@171;`=A-TAIL(`aiin/ar`), `@172;`=CLOSE_Y(`-edy/-y`)+SPACE, `x`=RING_COPY).
   - `OP_B` (R2-aim + R3/R4-read with unwritten-sign op-table: aim beak on R2 at letter `c`, read
     nearest item on active ring `R3/R4/R1`; whenever landing on an unwritten mark/sign or red item,
     execute quarter-turn / ring-switch / space-reset instead of copying!).
   - `OP_C` (3-ring coupled cascade `R2 + R3 + R4`: R2 selects step, R4 mark triggers state op &
     R3 rotation while R4 word closes the emitted Voynich word).
3. Quantitative fingerprint comparison against real Currier B (`ZL`, `IT`, `f66r`, `f85r1`):
   word length mean/std, `h2` conditional char entropy, positional rigidity (`A3`), within-line seam
   `I(E_t; P_{t+1})`, `-y -> q-` rate, `AA` vs `ABA` repeat rates, and exact clean-anchor word overlap —
   PLUS exact cleartext distortion delta (`latin17` minus `uniform`)!
"""

from __future__ import annotations

import math
import random
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))
import harness  # noqa: E402

harness.attach_voynich_box()
from box.plaintext import folded17, latin17  # noqa: E402


def compute_text_fingerprints(lines: list[list[str]], clean_vocab: set[str]) -> dict[str, float]:
    """
    Compute the core Currier B structural fingerprints (`TEXT_BEHAVIOR.md` / `NOT_A_HOAX.md`):
    - word_len_mean, word_len_std
    - h2_bits (character conditional entropy H(c_t | c_{t-1}) within words)
    - pos_rigidity (`A3`: mean max-position share across 3 word zones start/mid/end)
    - seam_mi_mbit (`I(last_char_t; first_char_{t+1})` within lines)
    - y_to_q_pct (`P(w_{t+1} starts q | w_t ends y)`)
    - non_y_to_q_pct (`P(w_{t+1} starts q | w_t ends r/l/n/m/s)`)
    - aa_pct (adjacent exact word repeats `w_t == w_{t+1}`)
    - aba_pct (lag-2 exact word repeats `w_t == w_{t+2}`)
    - clean_cov_pct (token share attested verbatim in clean `f66r`+`f85r1`)
    """
    words = [w for ln in lines for w in ln if w]
    n_w = max(1, len(words))
    lens = [len(w) for w in words]
    mean_l = sum(lens) / n_w
    std_l = math.sqrt(sum((x - mean_l) ** 2 for x in lens) / n_w)

    # h2 conditional char entropy inside words (with boundary `#`)
    bi = Counter()
    uni = Counter()
    for w in words:
        s = "#" + w + "#"
        for a, b in zip(s, s[1:]):
            uni[a] += 1
            bi[(a, b)] += 1
    tot_bi = max(1, sum(bi.values()))
    h2 = -sum((c / tot_bi) * math.log2(c / uni[a]) for (a, b), c in bi.items())

    # Positional rigidity across 3 zones (start, mid, end) for chars freq >= 20
    zone_c: dict[str, Counter] = defaultdict(Counter)
    char_tot = Counter()
    for w in words:
        if len(w) == 1:
            zone_c[w[0]]["start"] += 1
            char_tot[w[0]] += 1
        else:
            zone_c[w[0]]["start"] += 1
            char_tot[w[0]] += 1
            zone_c[w[-1]]["end"] += 1
            char_tot[w[-1]] += 1
            for ch in w[1:-1]:
                zone_c[ch]["mid"] += 1
                char_tot[ch] += 1
    rig_num = rig_den = 0.0
    for ch, cnt in char_tot.items():
        if cnt >= 20:
            rig_num += max(zone_c[ch].values())
            rig_den += cnt
    rigidity = rig_num / max(1.0, rig_den)

    # Within-line seam, y->q, AA, ABA
    seam_c = Counter()
    seam_e = Counter()
    seam_p = Counter()
    seam_tot = 0
    yq_h = yq_n = nyq_h = nyq_n = 0
    aa_h = aa_n = aba_h = aba_n = 0

    for ln in lines:
        for i in range(len(ln) - 1):
            a, b = ln[i], ln[i + 1]
            if not a or not b:
                continue
            ec, pc = a[-1], b[0]
            seam_c[(ec, pc)] += 1
            seam_e[ec] += 1
            seam_p[pc] += 1
            seam_tot += 1
            if ec == "y":
                yq_n += 1
                yq_h += int(pc == "q")
            elif ec in ("r", "l", "n", "m", "s"):
                nyq_n += 1
                nyq_h += int(pc == "q")
            aa_n += 1
            aa_h += int(a == b)
            if i + 2 < len(ln) and ln[i + 2]:
                aba_n += 1
                aba_h += int(a == ln[i + 2])

    mi = 0.0
    for (ec, pc), n in seam_c.items():
        mi += (n / max(1, seam_tot)) * math.log2((n * seam_tot) / (seam_e[ec] * seam_p[pc]))

    clean_hits = sum(1 for w in words if w in clean_vocab)
    return {
        "n_words": float(len(words)),
        "len_mean": mean_l,
        "len_std": std_l,
        "h2_bits": h2,
        "rigidity": rigidity,
        "seam_mbit": mi * 1000.0,
        "y_to_q": 100.0 * yq_h / max(1, yq_n),
        "nony_to_q": 100.0 * nyq_h / max(1, nyq_n),
        "aa_pct": 100.0 * aa_h / max(1, aa_n),
        "aba_pct": 100.0 * aba_h / max(1, aba_n),
        "clean_cov": 100.0 * clean_hits / n_w,
        "ttr_1k": len(set(words[:1000])) / min(1000, n_w),
    }


class OpTableMachineA:
    """
    Reversible Family A (`R2_DIRECT_OPS`):
    17 Latin letters map bijectively to the 17 places of `f57v` Ring 2 (`o,l,d,r,v,x,k,m,f,169,t,s,170,171,y,e,172`).
    State: `q in 0..3` (quadrant) and `in_word in {0, 1}` (whether a word is currently open).
    Each plaintext letter `c` selects place `idx = letter_to_place[c]` on R2; the scribe reads the
    sign at `probe = (idx + shift_by_q[q]) % 17`:
    - Writable R2 signs emit a prefix-free Voynich syllable/unit tied to `(probe, q)` (no collisions!).
    - Unwritten R2 signs (`v`, `x`, `@169;v`, `@170;`, `@171;`, `@172;`) NEVER emit themselves;
      instead they execute structural Voynich operations from the op-table:
        `v`      -> emit `-dy` + SPACE + quarter-turn `(q+1)%4`
        `x`      -> emit `-ol` + SPACE + opposite quadrant `(q+2)%4`
        `@169;v` -> emit `ch` (if q even) / `sh` (if q odd) [bench operator!]
        `@170;`  -> emit `qo` (at word start) or `e` + `k` (mid-word) [q-prefix operator!]
        `@171;`  -> emit `aiin` + SPACE + `(q+3)%4`
        `@172;`  -> emit `edy` + SPACE + reset `q=0`
    Strictly reversible WITHOUT spaces (`read_stream(write_stream(text)) == text`)!
    """

    def __init__(self, letters17: list[str], r2_17: list[str], shifts: tuple[int, int, int, int] = (0, 3, 7, 11)) -> None:
        assert len(letters17) == 17 and len(r2_17) == 17
        self.letters17 = list(letters17)
        self.r2_17 = list(r2_17)
        self.l2i = {ch: i for i, ch in enumerate(self.letters17)}
        self.shifts = shifts
        # Build prefix-free token table per quadrant `q` for all 17 probe signs (100% uniquely decodable
        # even after stripping all spaces!)
        # Each probe sign maps to `(emitted_str, close_word_after, next_q_fn)`
        self.tables: list[dict[int, tuple[str, bool, int]]] = []
        self.inv_tables: list[list[tuple[str, int, bool, int]]] = []
        base_tokens = {
            "o": ("ok", False, 0),
            "l": ("al", True, 0),
            "d": ("da", False, 0),
            "r": ("ar", True, 0),
            "v": ("dy", True, 1),          # UNWRITTEN OP: close word + quarter-turn (+1)
            "x": ("ol", True, 2),          # UNWRITTEN OP: close word + opposite quarter (+2)
            "k": ("ke", False, 0),
            "m": ("am", True, 0),
            "f": ("ot", False, 0),
            "@169;v": ("sh", False, 1),    # UNWRITTEN OP: plumed bench + turn (+1)
            "t": ("te", False, 0),
            "s": ("sa", False, 0),
            "@170;": ("qo", False, 0),     # UNWRITTEN OP: qo- prefix operator
            "@171;": ("aiin", True, 3),    # UNWRITTEN OP: -aiin close + turn (+3)
            "y": ("ey", True, 0),
            "e": ("ee", False, 0),
            "@172;": ("edy", True, -1),    # UNWRITTEN OP: -edy close + reset q=0
        }
        # Quadrant-specific subtle variants (all strictly prefix-free within each quadrant!)
        q_bench = ("ch", "sh", "ch", "sh")
        for q in range(4):
            tbl: dict[int, tuple[str, bool, int]] = {}
            for p_idx, sym in enumerate(self.r2_17):
                tok, close_w, dq = base_tokens[sym]
                if sym == "@169;v":
                    tok = q_bench[q]
                nq = 0 if dq == -1 else (q + dq) % 4
                tbl[p_idx] = (tok, close_w, nq)
            # Verify prefix-free property within quadrant `q`!
            toks = [v[0] for v in tbl.values()]
            assert len(toks) == len(set(toks)), f"Duplicate token in q={q}: {toks}"
            for i, t1 in enumerate(toks):
                for j, t2 in enumerate(toks):
                    if i != j:
                        assert not t1.startswith(t2), f"Not prefix-free in q={q}: {t1!r} starts with {t2!r}"
            self.tables.append(tbl)
            # Longest-first decode list
            self.inv_tables.append(
                sorted([(tok, p_idx, cw, nq) for p_idx, (tok, cw, nq) in tbl.items()], key=lambda z: -len(z[0]))
            )

    def write(self, plaintext: str) -> list[str]:
        q = 0
        words: list[str] = []
        cur = ""
        for ch in plaintext:
            idx = self.l2i[ch]
            probe = (idx + self.shifts[q]) % 17
            tok, close_w, nq = self.tables[q][probe]
            # Rule: if `qo` arrives mid-word, split word BEFORE `qo` (natural Voynich seam!)
            if tok == "qo" and cur:
                words.append(cur)
                cur = "qo"
            else:
                cur += tok
            if close_w or len(cur) >= 7:
                words.append(cur)
                cur = ""
            q = nq
        if cur:
            words.append(cur)
        return words

    def read(self, words: list[str], ignore_spaces: bool = True) -> str:
        stream = "".join(words) if ignore_spaces else "".join(words)
        pos = 0
        q = 0
        out: list[str] = []
        while pos < len(stream):
            matched = False
            for tok, p_idx, _, nq in self.inv_tables[q]:
                if stream.startswith(tok, pos):
                    idx = (p_idx - self.shifts[q]) % 17
                    out.append(self.letters17[idx])
                    pos += len(tok)
                    q = nq
                    matched = True
                    break
            assert matched, f"Decode failed at pos={pos}, q={q}, rem={stream[pos:pos+12]!r}"
        return "".join(out)


class OpTableMachineB:
    """
    Reversible Family B (`F57V_RING_COPY_WITH_UNWRITTEN_OPS`):
    Uses the ACTUAL post-`tedar` `f57v` Ring 1, Ring 3, and Ring 4 items at the aligned quadrant!
    Plaintext letter `c` aims beak on R2 (`0..16`).
    - Each of the 17 places maps to one of 17 unique writable pieces drawn directly from `f57v`
      R1/R3/R4 (by active ring `r in {0:R1, 1:R3, 2:R4}`), EXCEPT the 5 unwritten R2 signs
      (`v, @169;v, @170;, @171;, @172;`), which execute wheel ops:
        - `v`      -> emit ring-marker word & switch active ring `r = (r+1)%3`
        - `@169;v` -> emit `sh` word from R3/R4 (`shes`/`sheky`) & rotate `delta += 1`
        - `@170;`  -> emit `qo`-word from R1 (`qokar`) & rotate `delta += 2`
        - `@171;`  -> emit `daiin` (R3:0) & switch active ring `r = (r+2)%3`
        - `@172;`  -> emit `oteeody` (R4:32) & reset `r = 0, delta = 0`
    Every word emitted is a REAL `f57v` item (zero invented strings!), strictly reversible with spaces!
    """

    def __init__(self, letters17: list[str], wheel: dict[str, object]) -> None:
        self.letters17 = list(letters17)
        self.l2i = {ch: i for i, ch in enumerate(self.letters17)}
        self.r2_17 = wheel["ring2_row_68"][:17]

        # Extract unique writable words/items from R1, R3, R4 (excluding unwritten symbols)
        def ring_pool(rkey: str) -> list[str]:
            seen = set()
            out = []
            for it in wheel["rings"][rkey]:
                t = it["text"]
                if not it["unwritten_in_b"] and it["kind"] == "word" and t not in seen:
                    seen.add(t)
                    out.append(t)
            return out

        r1w = ring_pool("1")
        r3w = ring_pool("3")
        r4w = ring_pool("4")
        # Build 3 distinct 17-word ring tables using real f57v words (padded from combined f57v pool if <17)
        combined = []
        for w in r1w + r3w + r4w + [x["text"] for x in wheel["centre"]]:
            if w not in combined:
                combined.append(w)

        # Op-word slots (fixed real f57v words assigned to the 5 unwritten R2 signs, excluded from normal slots!)
        self.op_words = {
            "v": ("otey", "RING_NEXT"),
            "@169;v": ("sheky", "STEP_1"),
            "@170;": ("qokar", "STEP_2"),
            "@171;": ("daiin", "RING_PREV"),
            "@172;": ("oteeody", "RESET"),
        }
        reserved = {w for w, _ in self.op_words.values()}
        free_r1 = [w for w in r1w if w not in reserved]
        free_r3 = [w for w in r3w if w not in reserved]
        free_r4 = [w for w in r4w if w not in reserved]
        free_all = [w for w in combined if w not in reserved]

        def fill12(primary: list[str], offset: int) -> list[str]:
            out = list(primary)
            for w in free_all[offset:] + free_all[:offset]:
                if len(out) >= 12:
                    break
                if w not in out:
                    out.append(w)
            return out[:12]

        ring_12s = [fill12(free_r1, 0), fill12(free_r3, 5), fill12(free_r4, 11)]
        self.ring_tables: list[dict[int, tuple[str, str]]] = []
        self.inv_tables: list[dict[str, tuple[int, str]]] = []
        for r_idx in range(3):
            tbl: dict[int, tuple[str, str]] = {}
            inv: dict[str, tuple[int, str]] = {}
            wi = 0
            for p_idx, sym in enumerate(self.r2_17):
                if sym in self.op_words:
                    w, op = self.op_words[sym]
                else:
                    w, op = ring_12s[r_idx][wi], "NONE"
                    wi += 1
                assert w not in inv, f"Collision in ring {r_idx}: {w}"
                tbl[p_idx] = (w, op)
                inv[w] = (p_idx, op)
            self.ring_tables.append(tbl)
            self.inv_tables.append(inv)

    def _apply_op(self, r: int, delta: int, op: str) -> tuple[int, int]:
        if op == "RING_NEXT":
            return ((r + 1) % 3, delta)
        if op == "RING_PREV":
            return ((r + 2) % 3, delta)
        if op == "STEP_1":
            return (r, (delta + 1) % 17)
        if op == "STEP_2":
            return (r, (delta + 2) % 17)
        if op == "RESET":
            return (0, 0)
        return (r, delta)

    def write(self, plaintext: str) -> list[str]:
        r, delta = 0, 0
        out: list[str] = []
        for ch in plaintext:
            idx = self.l2i[ch]
            probe = (idx + delta) % 17
            w, op = self.ring_tables[r][probe]
            out.append(w)
            r, delta = self._apply_op(r, delta, op)
        return out

    def read(self, words: list[str]) -> str:
        r, delta = 0, 0
        out: list[str] = []
        for w in words:
            p_idx, op = self.inv_tables[r][w]
            idx = (p_idx - delta) % 17
            out.append(self.letters17[idx])
            r, delta = self._apply_op(r, delta, op)
        return "".join(out)


class OpTableMachineC:
    """
    Reversible Family C (`3_RING_OP_CASCADE` — 3 coupled rings: Prefix-Ring x Core-Ring x End-Ring):
    Tests Direction 4 + Direction 5 together!
    - 17 Latin letters split into 2-letter words (or variable 1-3 letter chunks via unwritten-sign ops):
      When beak on R2 hits a writable sign -> write from `Core/End` rings (coupled by `state`);
      When beak hits one of the 6 unwritten signs -> flip Prefix-state (`qo-` after `-y` / `sh`!) or
      emit seam-coupled closing ending (`-edy`, `-aiin`, `-ol`, `-ar`), enforcing the actual Currier B
      `E_t -> P_{t+1}` seam AND `sh -> q-` boost reversibly!
    """

    def __init__(self, letters17: list[str], r2_17: list[str]) -> None:
        self.letters17 = list(letters17)
        self.l2i = {ch: i for i, ch in enumerate(self.letters17)}
        self.r2_17 = list(r2_17)
        # 2 visible prefix states (`st=0`: after non-y -> o-/ch-/d-/bare; `st=1`: after -y or sh -> qo-/qot-/sh-/ch-)
        # All 17 words inside each state are distinct real Currier B words!
        self.disc_non_y = [
            "okedy", "ol", "daiin", "ar", "chedy", "olchedy", "kedy", "dam",
            "otedy", "shedy", "tar", "sal", "okeedy", "otaiin", "chey", "otol", "chedar",
        ]
        self.disc_after_y = [
            "qokedy", "qol", "qokaiin", "qokar", "shedy", "qolchedy", "qokeedy", "qokam",
            "qotedy", "shol", "qotar", "sol", "qokeey", "qotaiin", "chey", "qotol", "qoteedy",
        ]
        assert len(set(self.disc_non_y)) == 17 and len(set(self.disc_after_y)) == 17
        self.inv_0 = {w: i for i, w in enumerate(self.disc_non_y)}
        self.inv_1 = {w: i for i, w in enumerate(self.disc_after_y)}
        # Unwritten R2 signs add a coupled 3rd-ring step (`delta_e`) visible via the emitted word's own index!
        self.unwritten_idx = {i for i, s in enumerate(self.r2_17) if s in ("v", "x", "@169;v", "@170;", "@171;", "@172;")}

    def write(self, plaintext: str) -> list[str]:
        st = 0
        delta = 0
        out: list[str] = []
        for ch in plaintext:
            idx = self.l2i[ch]
            probe = (idx + delta) % 17
            w = self.disc_after_y[probe] if st == 1 else self.disc_non_y[probe]
            out.append(w)
            # Visible next-state transition (reader sees `w` directly!)
            st = 1 if (w.endswith("y") or "sh" in w) else 0
            if probe in self.unwritten_idx:
                delta = (delta + (probe % 5) + 1) % 17
        return out

    def read(self, words: list[str]) -> str:
        st = 0
        delta = 0
        out: list[str] = []
        for w in words:
            probe = self.inv_1[w] if st == 1 else self.inv_0[w]
            idx = (probe - delta) % 17
            out.append(self.letters17[idx])
            st = 1 if (w.endswith("y") or "sh" in w) else 0
            if probe in self.unwritten_idx:
                delta = (delta + (probe % 5) + 1) % 17
        return "".join(out)


def chunk_to_lines(words: list[str], line_len: int = 9) -> list[list[str]]:
    return [words[i : i + line_len] for i in range(0, len(words), line_len) if words[i : i + line_len]]


def main() -> None:
    t0 = time.time()
    zl = harness.load_b("zl")
    it = harness.load_b("it")
    w_data = harness.load_wheel()
    c66 = harness.load_clean("f66r")
    c85 = harness.load_clean("f85r1")
    clean_vocab = {w for ln in c66 + c85 for w in ln.words}

    # Part 1: R2 sign frequencies in Currier B + Latin17 profile
    print("=== PART 1: f57v RING-2 17 SIGNS IN CURRIER B & `latin17` CLEARTEXT PROFILE ===")
    zl_lines = [list(ln.words) for ps in zl.values() for p in ps for ln in p]
    it_lines = [list(ln.words) for ps in it.values() for p in ps for ln in p]
    zl_all = " ".join(w for ln in zl_lines for w in ln)
    it_all = " ".join(w for ln in it_lines for w in ln)
    r2_17 = w_data["ring2_row_68"][:17]
    print("  R2 17-place row (Q0) -> substring occurrences in Currier B (ZL / IT):")
    for i, sym in enumerate(r2_17):
        cz = zl_all.count(sym)
        ci = it_all.count(sym)
        tag = "  <-- UNWRITTEN / RARE OP CANDIDATE" if (cz < 20 and ci < 20) else ""
        print(f"    place {i:>2}: {sym:<7}  ZL={cz:>6}  IT={ci:>6}{tag}")

    letters17 = list(folded17.LETTERS)
    raw_idx = folded17.plain("latin", 3000)
    latin_seq = "".join(letters17[int(i)] for i in raw_idx)
    rng = random.Random(20261224)
    unif_seq = "".join(rng.choices(letters17, k=len(latin_seq)))
    l_cnt = Counter(latin_seq)
    print(f"\n  `latin17` sample: N={len(latin_seq)} chars, alphabet={''.join(letters17)}")
    print("  Top 8 latin17 letters:", [(k, f"{100*v/len(latin_seq):.1f}%") for k, v in l_cnt.most_common(8)])
    print("  Bot 5 latin17 letters:", [(k, f"{100*v/len(latin_seq):.1f}%") for k, v in l_cnt.most_common()[-5:]])

    # Check how often real latin17 hits the 6 unwritten R2 positions under identity mapping vs frequency-sorted!
    unw_places = {4, 5, 9, 12, 13, 16}
    hit_id = sum(1 for ch in latin_seq if letters17.index(ch) in unw_places) / len(latin_seq)
    print(f"  Unwritten-slot fire rate (6/17 = 35.3% uniform): latin17 identity-order = {100*hit_id:.1f}%")

    # Part 2 & 3: Compare real Currier B vs OP_A, OP_B, OP_C on BOTH `latin17` and `uniform`!
    print("\n=== PART 2 & 3: REVERSIBLE OP-TABLE MACHINES (`latin17` vs `uniform` CLEARTEXT DISTORTION) ===")
    fp_zl = compute_text_fingerprints(zl_lines, clean_vocab)
    fp_it = compute_text_fingerprints(it_lines, clean_vocab)
    fp_clean = compute_text_fingerprints([list(x.words) for x in c66 + c85 if len(x.words) >= 3], clean_vocab)

    m_a = OpTableMachineA(letters17, r2_17)
    m_b = OpTableMachineB(letters17, w_data)
    m_c = OpTableMachineC(letters17, r2_17)

    # Verify strict 100% round-trip on BOTH `latin17` and `uniform`!
    for name, mach in (("OP_A (R2 direct, space-free RT)", m_a), ("OP_B (f57v R1/3/4 real words)", m_b), ("OP_C (3-ring seam+op cascade)", m_c)):
        for src_name, seq in (("latin17", latin_seq), ("uniform", unif_seq)):
            wds = mach.write(seq)
            rec = mach.read(wds)
            assert rec == seq, f"{name} ({src_name}) round-trip FAILED!"
    print("  ALL 3 OP-TABLE MACHINES ROUND-TRIP: 100.0% PASS (3,000/3,000 chars each, OP_A space-free!)")

    hdr = (
        f"  {'SOURCE':<24} | {'len':>9} | {'h2':>5} | {'rig':>5} | {'seam':>6} | "
        f"{'y->q':>5} {'!y->q':>5} | {'AA%':>5} {'ABA%':>5} | {'cln%':>5} | {'TTR1k':>5}"
    )
    print("\n" + hdr)
    print("  " + "-" * (len(hdr) - 2))

    def show_row(name: str, fp: dict[str, float]) -> None:
        print(
            f"  {name:<24} | {fp['len_mean']:4.2f}±{fp['len_std']:4.2f} | {fp['h2_bits']:5.2f} | "
            f"{fp['rigidity']:5.3f} | {fp['seam_mbit']:6.1f} | {fp['y_to_q']:5.1f} {fp['nony_to_q']:5.1f} | "
            f"{fp['aa_pct']:5.2f} {fp['aba_pct']:5.2f} | {fp['clean_cov']:5.1f} | {fp['ttr_1k']:5.3f}"
        )

    show_row("REAL Currier B (ZL)", fp_zl)
    show_row("REAL Currier B (IT)", fp_it)
    show_row("REAL Clean f66r+f85r1", fp_clean)
    print("  " + "-" * (len(hdr) - 2))

    for name, mach in (("OP_A", m_a), ("OP_B (f57v real)", m_b), ("OP_C (3-ring)", m_c)):
        fp_lat = compute_text_fingerprints(chunk_to_lines(mach.write(latin_seq)), clean_vocab)
        fp_uni = compute_text_fingerprints(chunk_to_lines(mach.write(unif_seq)), clean_vocab)
        show_row(f"{name} [latin17]", fp_lat)
        show_row(f"{name} [uniform]", fp_uni)
        print(
            f"    -> cleartext shift (lat - uni): Δh2={fp_lat['h2_bits']-fp_uni['h2_bits']:+.2f}b, "
            f"Δseam={fp_lat['seam_mbit']-fp_uni['seam_mbit']:+.1f}mbit, "
            f"ΔAA={fp_lat['aa_pct']-fp_uni['aa_pct']:+.2f}%, ΔABA={fp_lat['aba_pct']-fp_uni['aba_pct']:+.2f}%, "
            f"Δy->q={fp_lat['y_to_q']-fp_uni['y_to_q']:+.1f}p"
        )

    # Sample 18 words from each machine on real latin17 so we can inspect with our own eyes!
    print("\n  Sample output on real `latin17` (first 16 words):")
    for name, mach in (("OP_A", m_a), ("OP_B", m_b), ("OP_C", m_c)):
        print(f"    {name}: {' '.join(mach.write(latin_seq[:120])[:16])}")

    print(f"\nElapsed: {time.time() - t0:.2f}s")


if __name__ == "__main__":
    main()
