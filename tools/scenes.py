"""The landscapes: eight skies and eight grounds, which make 64, and the title.

    python3 tools/scenes.py SHEET.png           look at all of them (needs Pillow)

A half is 24 lines of the screen. Each line has a colour behind, a colour in
front, 40 squares of playfield in the one in front, and 8 dots of a sprite. The
sky's sprite stands at the right and the ground's at the left.
"""
import math, sys

HIGH = 24                               # lines in a half
SKY_X, GROUND_X = 114, 36               # the dot each sprite begins at. src/cart_fixed.inc puts them there


class Half:
    def __init__(self, behind, front, squares, sprite=(), at=0, colour=0x0E, size=0):
        """behind, front: colours, spread over the lines. squares(x, y). sprite: rows, the first at line `at`."""
        self.behind, self.front = spread(behind), spread(front)
        self.squares = [[bool(squares(x, y)) for x in range(40)] for y in range(HIGH)]
        rows = [int(r.replace(".", "0").replace("#", "1").ljust(8, "0"), 2) for r in sprite]
        assert at + len(rows) < HIGH, "the sprite's last line must be empty"
        self.sprite = [0] * at + rows + [0] * (HIGH - at - len(rows))
        self.colour, self.size = colour, size


def spread(colours, n=HIGH):
    """`colours` as n of them. An item may be (colour, how many lines)."""
    fixed = [c for c in colours if isinstance(c, tuple)]
    if fixed:
        out = [c for c, k in colours for _ in range(k)]
        assert len(out) == n, len(out)
        return out
    return [colours[i * len(colours) // n] for i in range(n)]


def land(*points):
    """Squares at and under a line through (x, y) points, y from the top."""
    def f(x, y):
        for (x0, y0), (x1, y1) in zip(points, points[1:]):
            if x0 <= x <= x1:
                return y >= y0 + (y1 - y0) * (x - x0) / max(1, x1 - x0)
        return False
    return f


def rows(spec):
    """{line: "...##.."}, repeated across the 40 squares."""
    return lambda x, y: y in spec and spec[y][x % len(spec[y])] == "#"


def double(r):
    return [line for line in r for _ in (0, 1)]


SUN = ["..####..", "..####..", ".######.", ".######.", "########", "########", "########", "########", "########", "########", "########", "########", ".######.", ".######.", "..####..", "..####.."]
BOLT = double(["....###.", "...###..", "..###...", ".######.", "....##..", "...##...", "..##....", ".##.....", ".#......"])
clouds = lambda x, y: y < 5 + 3 * math.sin(x * .55) + 2 * math.sin(x * 1.3 + 1)

SKIES = [                               # in the order of words.HALF
    # earth: a high plain, and a house on it
    Half([0x2C, 0x2A, 0x2A, 0x28, 0x28, 0x26], [0xF8, 0xF8, 0xF8, 0xF6, 0xF6, 0xF4, 0xF4, 0xF2], land((0, 13), (5, 9), (12, 9), (18, 14), (26, 12), (33, 12), (39, 8)),
         ["...##...", "..####..", ".######.", "########", ".######.", ".##..##.", ".##..##.", ".##..##."], 4, 0x42),
    # thunder: heavy cloud, and lightning
    Half([0x50, 0x50, 0x52, 0x52, 0x54, 0x56], [0x04, 0x06, 0x06, 0x08, 0x58], clouds, BOLT, 5, 0x1E),
    # water: rain
    Half([0x90, 0x92, 0x92, 0x94, 0x94, 0x96], [0x06, 0x08, 0x0A, 0x9A, 0x9C, 0x9C],
         lambda x, y: clouds(x, y + 1) or y > 11 and (x * 5 + y // 2) % 11 == 0 and y % 4 < 3, ["#...#...", "#...#...", "........", "..#...#.", "..#...#.", "........"] * 2, 10, 0x9E, 6),
    # lake: far water, under a pale sky, and a boat
    Half([(0xAC, 5), (0xAA, 5), (0xA8, 2), (0xA6, 3), (0xA4, 4), (0xA2, 5)], [(0xB4, 12), (0xAC, 12)],
         lambda x, y: land((0, 6), (8, 8), (16, 12), (22, 12), (39, 12))(x, y) if y < 12 else {15: 3 < x < 14, 19: 10 < x < 24, 22: x < 9}.get(y, False),
         ["...#....", "...##...", "...##...", "...###..", "...###..", "...####.", "...####.", "...#....", "########", ".######.", "..####.."], 5, 0x0E),
    # mountain: snow on the tops
    Half([0x9A, 0x9C, 0x9C, 0x0C, 0x0C, 0x0E], [(0x0E, 9), (0x0A, 3), (0x08, 4), (0x06, 4), (0x04, 4)],
         land((0, 17), (6, 10), (9, 12), (17, 1), (24, 13), (27, 15), (33, 7), (39, 16)), ["#......#", ".##..##.", "...##..."], 3, 0x02),
    # fire: the sun going down
    Half([0x40, 0x42, 0x44, 0x36, 0x38, 0x28, 0x2A, 0x2C], [0x42, 0x44, 0x46, 0x36],
         rows({5: "....#######.....................###.....", 6: "..########################......######..", 13: "################........................", 14: "....########............................", 20: ".................######################."}), SUN, 5, 0x1E, 5),
    # wind: long streaks, and a kite
    Half([0xCA, 0xCA, 0xCC, 0xCC, 0xCE], [0xDE, 0xDE, 0xCE, 0x0E, 0x0E],
         rows({3: "..############..........................", 4: "............###.........................", 5: "..............##........................", 6: ".........#####..........................",
               11: "###################.....................", 12: "..................###...................", 13: "....................##..............####", 14: "................####.................###",
               19: ".....##########################.........", 20: "..............................###......."}), ["...#....", "..###...", ".#####..", "#######.", ".#####..", "..###...", "...#....", "....#...", ".....#..", "....#...", "...#....", "....#..."], 4, 0x46),
    # heaven: open blue, small clouds, geese
    Half([0x82, 0x84, 0x86, 0x88, 0x8A, 0x8C], [0x0E], rows({9: "....####................................", 10: "..########..............................", 11: "############............................", 17: "..................#####.................", 18: "................#########...............", 19: "...............############.............."}),
         ["#.....#.", ".#...#..", "..#.#...", "...#...."], 5, 0x00, 3),
]

FLAMES = [19, 16, 12, 17, 20, 15, 9, 4, 11, 16, 21, 18, 14, 8, 13, 18, 20, 17, 11, 6, 2, 8, 14, 19]     # how far down each begins
waves = lambda x, y: y % 6 == int(2.4 + 2 * math.sin(x * .8 + y // 6 * 2)) or y % 6 == int(2.4 + 2 * math.sin(x * .8 + y // 6 * 2)) + 1 and x % 5 < 2
GROUNDS = [
    # earth: a plowed field, and an ox
    Half([0xF6, 0xF4, 0xF4, 0xF2, 0xF2], [0xF8, 0xF8, 0xF6, 0xF6], lambda x, y: y in (2, 5, 6, 10, 11, 12, 17, 18, 19, 20),
         double([".....#.#", "#######.", "########", "#######.", "#######.", "##..##..", "##..##.."]), 5, 0x20, 5),
    # thunder: dark hills, split open
    Half([0x60, 0x60, 0x62, 0x62], [0x66, 0x64, 0x64, 0x62, 0x60], land((0, 9), (7, 4), (12, 6), (20, 11), (28, 3), (33, 5), (39, 10)), BOLT, 5, 0x1C),
    # water: a river in a hurry, and a fish
    Half([0x94, 0x92, 0x92, 0x90, 0x90], [0x9C, 0x9A, 0x98, 0x98], waves, ["....##..", ".#.####.", "########", "#######.", ".#.####.", "....#..."], 8, 0x2C, 5),
    # lake: still water, reeds, a duck
    Half([0xAA, 0xA8, 0xA6, 0xA6, 0xA4, 0xA4], [0xC4, 0xC4, 0xB4, 0xAA, 0xAA],
         lambda x, y: y < 15 and y > (x * 7) % 5 + 1 and x > 30 and x % 2 or {10: 16 < x < 25, 17: 2 < x < 20, 20: 14 < x < 36}.get(y, False),
         ["...###..", "...#.##.", "...####.", "#...##..", "#######.", "#######.", ".#####.."], 8, 0x02, 5),
    # mountain: bare rock and a pine
    Half([0x0A, 0x0A, 0x08, 0x08], [(0x06, 6), (0x04, 6), (0x02, 6), (0x00, 6)], land((0, 11), (5, 14), (12, 14), (17, 9), (24, 1), (30, 10), (34, 6), (39, 12)),
         ["...#....", "...#....", "..###...", "..###...", ".#####..", "..###...", ".#####..", "#######.", "...#....", "...#...."], 4, 0xC2),
    # fire: flames
    Half([0x40, 0x42, 0x42, 0x44], [(0x36, 6), (0x38, 5), (0x2A, 5), (0x1A, 4), (0x1C, 4)],
         lambda x, y: y >= FLAMES[x % len(FLAMES)], ["...#....", "...##...", "..##....", "..###...", ".####...", ".#####..", "######..", "#######.", "###.###.", "##...##.", ".#...#.."], 1, 0x0E),
    # wind, which is wood too: trees, leaning
    Half([0xCA, 0xC8, 0xC6, 0xC4], [(0xC4, 4), (0xC2, 10), (0xF2, 7), (0xC0, 3)],
         lambda x, y: y > 20 or (y < 14 and abs((x + 2 - y // 6) % 9 - 4) < (y + 3) / 3.4 and x > 15 or y < 14 and x < 7 and abs(x + 1 - y // 6 - 3) < (y + 3) / 3.4) or 14 <= y <= 20 and (x + 2) % 9 == 3 and (x > 15 or x < 7),
         ["....###.", "...####.", "..#####.", ".######.", "..#####.", ".######.", "...#####", "...##...", "...##...", "..##....", "..##....", "..##....", ".##.....", ".##....."], 6, 0xDA),
    # heaven: above the clouds, where the dragon is
    Half([0x8A, 0x88, 0x86, 0x84], [0x0E, 0x0E, 0x0C, 0x0C, 0x0A], lambda x, y: y >= 15 + 3 * math.sin(x * .7) + 2 * math.sin(x * 1.7),
         ["#...#...", ".#.#....", ".####...", "##.####.", "#######.", ".####.#.", "..###...", "..####..", "...###..", "...####.", "....###.", "...####.", "..####..", ".####..."], 2, 0xCA, 5),
]

LETTERS = ["##...##.#######.##...##..#####..##...##", "##...##.#######.##...##.#######.###..##", "##...##.##.......##.##..##...##.####.##", "#######.#####.....###...##...##.#######",
           "#######.#####.....###...##...##.##.####", "##...##.##.......##.##..##...##.##..###", "##...##.#######.##...##.#######.##...##", "##...##.#######.##...##..#####..##...##"]


def title():
    """Two halves, one picture: the name, in all the colours of the figures."""
    top, n = 8, 4
    square = lambda dy: lambda x, y: 0 <= (y + dy - top) // n < 8 and x < 39 and LETTERS[(y + dy - top) // n][x] == "#"
    hues = [0x42, 0x44, 0x36, 0x38, 0x28, 0x2A, 0x1C, 0x1E, 0xDC, 0xCA, 0xC8, 0xB8, 0xAA, 0xA8, 0x9A, 0x98]
    front = [hues[max(0, min(15, (y - top) // 2))] for y in range(48)]
    return [Half([0], front[:24], square(0)), Half([0], front[24:], square(24))]


def line(h, y):
    """A line as the cartridge keeps it: behind, front, the six bytes of playfield, the sprite."""
    s, out = h.squares[y], []
    for side in (s[:20], s[20:]):
        out += [sum(side[i] << (4 + i) for i in range(4)), sum(side[4 + i] << (7 - i) for i in range(8)), sum(side[12 + i] << i for i in range(8))]
    return [h.behind[y], h.front[y], *out, h.sprite[y]]


def paint(sky, ground):
    """The colour of every dot, 160 by 48."""
    out = []
    for h, x0 in ((sky, SKY_X), (ground, GROUND_X)):
        wide, copies = {0: (1, (0,)), 3: (1, (0, 16, 32)), 5: (2, (0,)), 6: (1, (0, 32, 64)), 7: (4, (0,))}[h.size]
        for y in range(HIGH):
            row = [h.front[y] if h.squares[y][x // 4] else h.behind[y] for x in range(160)]
            for c in copies:
                for i in range(8 * wide):
                    if h.sprite[y] >> (7 - i // wide) & 1:
                        row[(x0 + c + i) % 160] = h.colour
            out.append(row)
    return out


if __name__ == "__main__":
    from PIL import Image
    from palette import rgb
    W, H = 160, 48
    sheet = Image.new("RGB", (8 * (W + 6), 9 * (H + 5) + 4), (60, 60, 60))
    for i in range(65):
        px = paint(SKIES[i % 8], GROUNDS[i // 8]) if i < 64 else paint(*title())
        im = Image.new("RGB", (W, H))
        im.putdata([rgb(c) for r in px for c in r])
        sheet.paste(im, (i % 8 * (W + 6) + 3, i // 8 * (H + 5) + 3))
    sheet.resize((sheet.width * 3 // 2, sheet.height * 2), 0).save(sys.argv[1])
