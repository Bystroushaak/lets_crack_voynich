"""
Read and write the three lines f66r.54–56 on the one-home wheel.
Choose the meaning of the bench once. The letter names are for demonstration.
"""

import argparse
from one_home import use
from one_home import LABELS
from one_home import SELECTED
from one_home import normalize

ORDERS = ("tch", "cht", "t")
SAMPLE = SELECTED + " chctho rotaiin / dsheol okaiin sheodaiin"
ALTERNATE = SAMPLE.replace("choekeey", "choekchy")


def rules(order, also_k=False):
    """The underlying spelling and the visible bench."""
    if order not in ORDERS:
        raise ValueError("Choose one bench order")
    return tuple((order.replace("t", x), "c" + x + "h") for x in ("tk" if also_k else "t"))


def pen(raw, order="tch", also_k=False):
    """After visible ch or sh nest the next eligible ordinary piece. Stop at word ends."""
    pairs = rules(order, also_k)
    result = []
    pos = 0
    while pos < len(raw):
        if result and result[-1] in ("ch", "sh"):
            matched = next(((a, b) for a, b in pairs if raw.startswith(a, pos)), None)
            if matched:
                part, ink = matched
                result.append(ink)
                pos += len(part)
                continue
        atom = raw[pos : pos + 2] if raw.startswith(("ch", "sh"), pos) else raw[pos]
        result.append(atom)
        pos += len(atom)
    return "".join(result)


def expand(ink, order="tch", also_k=False):
    raw = ink
    for part, visible in rules(order, also_k):
        raw = raw.replace(visible, part)
    if pen(raw, order, also_k) != ink:
        raise ValueError("The chosen rule would spell this differently")
    return raw


def transcribe(text, start=1, reading=True, order="tch", also_k=False, names=LABELS, trace=False):
    text = normalize(text)
    raw = expand(text, order, also_k) if reading else text
    value, end = use(raw, start, reading, names, trace)
    return (value if reading else pen(value, order, also_k)), end


def example(opts):
    if opts.read is not None or opts.write is not None:
        reading = opts.write is None
        text = opts.read if reading else opts.write
        order = opts.order or "tch"
        other, end = transcribe(text, opts.start, reading, order, opts.also_k, opts.names, opts.trace)
        assert transcribe(other, opts.start, not reading, order, opts.also_k, opts.names) == (normalize(text), end)
        print(other, "->", end)
        return
    print("order  reading   after word 6    word 7    after word 7   after line 55   start/end 56")
    for reading, example_text in (("RF+ZL", SAMPLE), ("IT", ALTERNATE)):
        for mode in ([opts.order] if opts.order else ORDERS):
            source, end = transcribe(example_text, opts.start, True, mode, opts.also_k, opts.names, opts.trace)
            assert transcribe(source, opts.start, False, mode, opts.also_k, opts.names) == (example_text, end)
            left, right, last = source.split(" / ")
            mid = right.split()
            _, top = use(left + " / " + " ".join(mid[:6]), opts.start, False, opts.names)
            _, after = use(mid[6], top, False, opts.names)
            _, finish = use(mid[7], after, False, opts.names)
            initial = (finish - 19) % 68 + 1
            assert use(last, initial, False, opts.names) == (example_text.split(" / ")[-1], end)
            print(
                f"{mode:>5}  {reading:>7}     {top:>10}   {mid[6]:>7}  {after:>13}   {finish:>13}   {initial:>6} / {end}"
            )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--names", default=LABELS)
    parser.add_argument("--order", choices=ORDERS)
    parser.add_argument("--also-k", action="store_true", help="Apply the same convention to k.")
    parser.add_argument("--start", type=int, default=1)
    parser.add_argument("--trace", action="store_true")
    side = parser.add_mutually_exclusive_group()
    side.add_argument("--read")
    side.add_argument("--write")
    try:
        example(parser.parse_args())
    except ValueError as err:
        parser.error(str(err))
