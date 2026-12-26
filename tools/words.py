"""What the figures say, from words/figures.txt.

    python3 tools/words.py          checks that every line fits, and prints what does not

A line is 24 cells, and an M or a W takes two of them. A reading is two lines.
None of it says what will happen: a figure says how things look, or suggests
something to try.
"""
import os
from collections import namedtuple

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
Figure = namedtuple("Figure", "number name chinese now to lines")
WIDTH = 24
# The two halves of each figure, lower and then upper, as numbers: the bottom line of a
# half counts 1, the middle 2 and the top 4, if it is solid. tests/test_words.py compares
# them with the figures in Unicode, as a font draws them.
HALVES = """77 00 12 24 72 27 20 02 76 37 70 07 57 75 40 01 13 64 30 06 15 54 04 10 17 74 14 63 22 55 43 61
            47 71 05 50 56 35 42 21 34 16 73 67 03 60 23 62 53 65 11 44 46 31 51 45 66 33 26 32 36 41 52 25""".split()
HALF = "EARTH THUNDER WATER LAKE MOUNTAIN FIRE WIND HEAVEN".split()
CHARS = set(" ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.,?!':-")


def cells(t):
    return len(t) + t.count("M") + t.count("W")


def two(t):
    a = t.strip().split("/")
    assert len(a) in (1, 2), t
    return tuple(a + [""] * (2 - len(a)))


def figures():
    rows = [r for r in open(os.path.join(HERE, "words", "figures.txt")).read().splitlines() if r and r[0] != "#"]
    out = []
    for head, lines in zip(rows[::2], rows[1::2]):
        n, name, chinese, now, to = head.split("|")
        lines = [two(x) for x in lines.split("|")]
        assert int(n) == len(out) + 1 and len(lines) == 6, (n, len(lines))
        out.append(Figure(int(n), name, chinese, two(now), two(to), lines))
    assert len(out) == 64
    return out


if __name__ == "__main__":
    bad, seen, all_ = 0, {}, 0
    for f in figures():
        for where, pair in [("name", (f"{f.number}. {f.name}", f.chinese)), ("now", f.now), ("to", f.to)] + [(i + 1, p) for i, p in enumerate(f.lines)]:
            all_ += 1
            for t in pair:
                if cells(t) > WIDTH or set(t) - CHARS:
                    bad += 1
                    print(f.number, where, cells(t), t, set(t) - CHARS or "")
            seen.setdefault(pair, []).append((f.number, where))
    print(all_, "pages,", bad, "lines too long;", "the same twice:", [v for v in seen.values() if len(v) > 1])
