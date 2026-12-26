"""Play the cartridge by its joystick, and read what it says.

    python3 tests/test_game.py          (after make)

In the kit's cycle-exact 6507. Every one of the 64 figures comes up with all six
lines changing, and every page the screen shows is compared with
words/figures.txt. To save time the first five lines of those are put in place and
only the sixth is thrown. Then whole games with real throws, and the kit's checks:
every frame 262 lines, no stray read or write, the stack clear.
"""
import os, random, sys
from concurrent.futures import ProcessPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(ROOT, "kit", "tools"), os.path.join(ROOT, "tools")]
from labtest import Lab, report     # noqa: E402
import data, words as W             # noqa: E402, E401
from font import G, uncells         # noqa: E402

ROM, SYM = (os.path.join(ROOT, "build", "hexon." + e) for e in ("bin", "sym"))
GLYPH = {tuple(rows): ch for ch, rows in G.items()}
FIGS = W.figures()
WAIT, SHAKE, THROW, COUNT, READ, TURN, AFTER = range(7)


class Game(Lab):
    def until(self, what, limit=400):
        for _ in range(limit):
            if what():
                return
            self.frame()
        raise AssertionError("never happened")

    def said(self):
        self.until(lambda: not self.z("whalf"))
        lit = self.picture()
        out = []
        for row in (67, 74):
            cell = [tuple("".join("#" if (c * 4 + i, row + r) in lit else "." for i in range(4)) for r in range(5)) for c in range(24)]
            out.append(uncells("".join(GLYPH.get(c, "?") for c in cell)).strip())
        return tuple(out)

    def fire(self):
        self.until(lambda: self.z("clock") >= 21)
        self.press(fire=True)

    def poke(self, name, i, v):
        self.m.ram[((self.sym[name] & 0x7F) + i) & 0x7F] = v

    def throw(self, frames, want=None):
        """Shake for some frames and let go. want: make it land as this number."""
        for _ in range(frames):
            self.frame(fire=True)
        self.until(lambda: self.z("state") == THROW)
        if want:
            for i in range(3):
                self.poke("faces", i, int(i < 9 - want))
        coins = [self.z("faces", i) for i in range(3)]
        self.until(lambda: self.z("state") == COUNT and self.z("clock") > 1)
        return 9 - sum(coins)


def expect(lines):
    """Every page of the reading of these six numbers."""
    n = lambda ls: W.HALVES.index("".join(str(sum((v & 1) << i for i, v in enumerate(h))) for h in (ls[:3], ls[3:])))
    a = FIGS[n(lines)]
    lo, up = (W.HALF[int(c)] for c in W.HALVES[a.number - 1])
    out = [(f"{up} ABOVE,", f"{lo} BELOW."), data.pages(a)[0], a.now]
    moving = [i for i, v in enumerate(lines) if v in (6, 9)]
    if not moving:
        return out + [data.SAY["NONE"]]
    b = FIGS[n([{6: 7, 9: 8}.get(v, v) for v in lines])]
    return out + [a.lines[i] for i in moving] + [data.SAY["TURN"], data.pages(b)[0], b.to]


def game(g, rng, want=None):
    bad = []
    say = lambda what, got, ok: got == ok or bad.append(f"{what}: {got} and not {ok}")
    g.until(lambda: not g.z("clearing") and g.z("nextroom") == 0xFF and g.z("state") == WAIT and g.z("count") == 0)
    say("at first", g.said(), data.SAY["THINK"])
    lines = []
    if want:                            # five lines are there already
        for i in range(5):
            lines.append(want[i])
            g.poke("lines", i, want[i])
            g.poke("style", i, 3 if want[i] & 1 else 1)
        g.poke("count", 0, 5)
    for i in range(len(lines), 6):
        for _ in range(rng.randrange(4)):
            g.frame()
        v = g.throw(rng.randint(12, 40), want and want[i])
        lines.append(v)
        say("the throw", g.said(), data.SAY[("SIX", "SEVEN", "EIGHT", "NINE")[v - 6]])
        g.until(lambda: g.z("state") in (WAIT, READ))
    say("the lines", [g.z("lines", i) for i in range(6)], lines)
    for n, page in enumerate(expect(lines)):
        if n and g.z("state") == TURN:                  # the new name comes by itself
            g.until(lambda: g.z("state") == AFTER)
        elif n:                                         # every other page wants fire
            g.fire()
        say(f"page {n} of {lines}", g.said(), page)
    g.fire()
    g.until(lambda: g.z("state") == WAIT and g.z("count") == 0)
    return bad, lines


def run(job):
    seed, wants = job
    g, rng = Game(ROM, SYM), random.Random(seed)
    for _ in range(seed * 7):
        g.frame()
    bad, seen = [], []
    for w in wants:
        b, lines = game(g, rng, w)
        bad += b
        seen.append(lines)
    owed = []
    g.finish(owed)
    return bad, seen, owed, g.n


if __name__ == "__main__":
    solid = lambda h: [int(h[k // 3]) >> k % 3 & 1 for k in range(6)]
    every = [[9 if s else 6 for s in solid(h)] for h in W.HALVES]
    rng = random.Random(5)
    some = [[rng.choice((6, 7, 7, 8, 8, 9)) for _ in range(6)] for _ in range(6)] + [[7, 8, 8, 7, 7, 8]]
    jobs = [(n, (every + some)[n::14]) for n in range(14)] + [(20, [None] * 2), (21, [None] * 2), (22, [None] * 2)]
    with ProcessPoolExecutor(7) as pool:
        done = list(pool.map(run, jobs))
    bad = [b for d in done for b in d[0]]
    seen = [tuple(s) for d in done for s in d[1]]
    results = [(not bad, f"{len(seen)} readings, every page as words/figures.txt has it" + "".join("\n          " + b for b in bad[:6]))]
    results.append((True, f"{sum(6 in s or 9 in s for s in seen)} with lines that change, {sum(d[3] for d in done):,} frames"))
    for k in range(3):
        results.append((all(d[2][k][0] for d in done), next((d[2][k][1] for d in done if not d[2][k][0]), done[0][2][k][1])))
    report(results)
