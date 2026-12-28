"""Play the cartridge by its joystick, and read what it says.

    python3 tests/test_game.py [PART]    (after make) about a minute. PART is one of a, b, c, d: a quarter of it

In the kit's cycle-exact 6507. Every one of the 64 figures comes up with all six
lines changing. Every page the screen shows is compared with words/, in all three
voices, and every byte of both landscapes with tools/scenes.py. To save time the first
five lines of those are put in place and only the sixth is thrown. Then whole games
with real throws, the QR code square by square, and the kit's checks: every
frame 262 lines, no stray read or write, the stack clear.
"""
import os, random, sys
from concurrent.futures import ProcessPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(ROOT, "kit", "tools"), os.path.join(ROOT, "tools")]
from labtest import Lab, report     # noqa: E402
import data, qr, scenes, words as W # noqa: E402, E401
from font import G, uncells         # noqa: E402

ROM, SYM = (os.path.join(ROOT, "build", "hexon." + e) for e in ("bin", "sym"))
GLYPH = {tuple(rows): ch for ch, rows in G.items()}
FIGS = [W.figures(v) for v in W.VOICES]
WAIT, SHAKE, THROW, COUNT, READ, TURN, AFTER, TITLE, END = range(9)
TOLD = {7: 7, 8: 8, 6: 7, 9: 8}      # a line, and what it changes into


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

    def land(self):
        """What is in the bank a landscape is shown from: 48 lines of nine bytes, the top one first, and the sprites."""
        b = self.m.e3ram[self.sym["RAM_ART"]]
        at = [0, 48, 96, 144, 192, 256, 304, 352, 400]
        return [[b[a + 47 - y] for a in at] for y in range(48)], list(b[448:452])


def halves_of(lines):
    return [sum((v & 1) << i for i, v in enumerate(h)) for h in (lines[:3], lines[3:])]


def number(lines):
    return W.HALVES.index("".join(map(str, halves_of(lines))))


def scene(lines):
    lo, up = halves_of(lines)
    s, g = scenes.SKIES[up], scenes.GROUNDS[lo]
    return [scenes.line(h, y) for h in (s, g) for y in range(24)], [s.size, g.size, s.colour, g.colour]


def expect(lines):
    """Every page of the reading of these six numbers, each in the three voices, or once if it has no voice."""
    n = number(lines)
    lo, up = (W.HALF[int(c)] for c in W.HALVES[n])
    all_ = lambda f: [f(v[n]) for v in FIGS]
    out = [[(f"{up} ABOVE,", f"{lo} BELOW.")], [data.pages(FIGS[0][n])[0]], all_(lambda f: f.now)]
    moving = [i for i, v in enumerate(lines) if v in (6, 9)]
    if not moving:
        return out + [[data.SAY["NONE"]], [data.SAY["END"]]]
    out += [all_(lambda f, i=i: f.lines[i]) for i in moving] + [[data.SAY["TURN"]]]
    n = number([TOLD[v] for v in lines])
    return out + [[data.pages(FIGS[0][n])[0]], all_(lambda f: f.to), [data.SAY["END"]]]


def game(g, rng, want=None, phone=False):
    bad = []
    say = lambda what, got, ok: got == ok or bad.append(f"{what}: {str(got)[:90]} and not {str(ok)[:90]}")
    g.until(lambda: not g.z("clearing") and g.z("nextroom") == 0xFF and g.z("state") == WAIT and g.z("count") == 0)
    say("at first", g.said(), data.SAY["THINK"])
    lines = []
    if want:                            # five lines are there already
        for i in range(5):
            lines.append(want[i])
            g.poke("lines", i, want[i])
            g.poke("cast", i, want[i])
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
    pages = expect(lines)
    for n, page in enumerate(pages):
        if n and g.z("state") == TURN:                  # the new name comes by itself
            g.until(lambda: g.z("state") == AFTER)
        elif n:                                         # every other page wants fire
            g.fire()
        if len(page) == 1:
            say(f"page {n} of {lines}", g.said(), page[0])
            continue
        for _ in range(3):                              # the same page, in all the voices
            say(f"page {n} of {lines}, voice {g.z('voice')}", g.said(), page[g.z("voice")])
            was = g.z("voice")
            way = rng.choice("LR")
            g.press(way)
            say("the voice", g.z("voice"), (was + (1 if way == "R" else 2)) % 3)
        if n == 2:
            say(f"the landscape of {lines}", g.z("view") and g.land(), scene(lines))
    after = [TOLD[v] for v in lines]
    say(f"the landscape of {after}", g.land(), scene(after))
    if phone:
        g.press("U")
        g.until(lambda: g.z("room") == 1 and not g.z("clearing") and g.z("qready") and g.z("qstep") == g.sym["QS_DONE"], 300)
        text = qr.message(lines, g.z("voice"))
        size = qr.SIZES[qr.VERSION][0]
        say(f"the code for {text}", bytes(g.m.e3ram[g.sym["RAM_QR"]][:6 * size]), bytes(qr.picture(qr.VERSION, qr.hexon(text))))
        g.frames(30)
        g.press(fire=True)
        g.until(lambda: g.z("room") == 0 and not g.z("clearing") and g.z("state") == END)
        say("back from the phone", g.said(), data.SAY["END"])
        say("the figure again", ([g.z("lines", i) for i in range(6)], [g.z("style", i) for i in range(6)], g.z("fig")), (after, [3 if v & 1 else 1 for v in after], number(after)))
        say("its landscape again", g.land(), scene(after))
    g.fire()
    g.until(lambda: g.z("state") == WAIT and g.z("count") == 0)
    return bad, lines


def title(g):
    bad = []
    say = lambda what, got, ok: got == ok or bad.append(f"{what}: {str(got)[:90]} and not {str(ok)[:90]}")
    g.until(lambda: g.z("state") == TITLE and g.z("view"))
    top, low = scenes.title()
    say("the title", g.land()[0], [scenes.line(h, y) for h in (top, low) for y in range(24)])
    for _ in range(4):
        upper, voice = g.said()                 # the upper line is by turns what fire does and what down does
        say("the title's words", (upper in (data.SAY["WARM"][0], data.SAY["HOW"][0]), voice), (True, data.SAY[W.VOICES[g.z("voice")]][1]))
        g.press("R")
    g.press("L")
    say("the voice", g.z("voice"), 0)
    figs = set()
    for _ in range(5):
        g.frames(160)
        now = [g.z("lines", i) for i in range(6)]
        figs.add(tuple(now))
        say("the title's figure", (g.z("fig"), [g.z("style", i) for i in range(6)]), (number(now), [3 if v & 1 else 1 for v in now]))
    say("the title's figure changes", len(figs) > 2, True)
    g.press(fire=True)
    g.until(lambda: g.z("state") == WAIT)
    return bad


def run(job):
    seed, wants = job
    g, rng = Game(ROM, SYM), random.Random(seed)
    bad, seen = [], []
    if wants == "title":
        bad += title(g)
        g.throw(20)                     # RESET, in the middle of a figure and while the title is up
        g.press(reset=True)
        g.until(lambda: g.z("state") == WAIT and g.z("count") == 0, 5)
        g.poke("idle", 0, 27)           # nobody there for two minutes
        g.until(lambda: g.z("state") == TITLE and g.z("view"), 300)
        g.press(reset=True)
        g.until(lambda: g.z("state") == WAIT and not g.z("view"), 5)
    else:
        g.until(lambda: g.z("state") == TITLE and g.z("view"))
        g.frames(seed * 7)
        g.press(fire=True)
        for k, w in enumerate(wants):
            b, lines = game(g, rng, w, phone=k == 0)
            bad += b
            seen.append(lines)
    owed = []
    g.finish(owed)
    return bad, seen, owed, g.n


if __name__ == "__main__":
    solid = lambda h: [int(h[k // 3]) >> k % 3 & 1 for k in range(6)]
    every = [[9 if s else 6 for s in solid(h)] for h in W.HALVES]
    rng = random.Random(5)
    some = [[rng.choice((6, 7, 7, 8, 8, 9)) for _ in range(6)] for _ in range(4)] + [[7, 8, 8, 7, 7, 8]]
    jobs = [(30, "title")] + [(n + 1, (every + some)[n::16]) for n in range(16)] + [(20, [None]), (21, [None]), (22, [None])]
    if len(sys.argv) > 1:
        jobs = jobs["abcd".index(sys.argv[1])::4]
    with ProcessPoolExecutor(7) as pool:
        done = list(pool.map(run, jobs))
    bad = [b for d in done for b in d[0]]
    seen = [tuple(s) for d in done for s in d[1]]
    results = [(not bad, f"{len(seen)} readings: every page in three voices, every landscape, and the code for a phone" + "".join("\n          " + b for b in bad[:8]))]
    results.append((True, f"{sum(6 in s or 9 in s for s in seen)} with lines that change, {sum(d[3] for d in done):,} frames"))
    for k in range(3):
        results.append((all(d[2][k][0] for d in done), next((d[2][k][1] for d in done if not d[2][k][0]), done[0][2][k][1])))
    report(results)
