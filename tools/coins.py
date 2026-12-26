"""Draws the coins, for src/coins.inc.

    python3 tools/coins.py build/gen/coins.inc

A coin is 16 dots by 28 lines, five pictures of it: heads, tails, turning,
turned more, and edge on. Each half, 8 dots wide, has 20 empty lines over it and
under it, so that moving a pointer moves the coin up and down. Four halves
share a page, with the empty lines between them shared, because the display has
no time to read across the end of a page.
"""
import os, sys

W, H, ROOM, SHARE = 16, 28, 20, 4


def coin(wide, face):
    rows = []
    for y in range(H):
        v = (y + .5 - H / 2) / (H / 2)
        half = wide / 2 * max(0, 1 - v * v) ** .5
        row = [abs(x + .5 - W / 2) < half for x in range(W)]
        for x in range(W):                          # the square hole, and what is on each face
            u, d = abs(x + .5 - W / 2) / (wide / 14), abs(y + .5 - H / 2)
            if u < 2 and d < 3.5:
                row[x] = False
            if face == "heads" and ((u < 1 and 6 <= d < 10) or (3 <= u < 5 and d < 1.5)):
                row[x] = False                      # four marks, one on each side of the hole
            if face == "tails" and 8 <= d < 9.5 and u < 3:
                row[x] = False                      # a bar over it and a bar under it
        rows.append(row)
    return rows


FRAMES = [coin(14, "heads"), coin(14, "tails"), coin(10, ""), coin(6, ""), coin(2, "edge")]


def main(path):
    halves = [[sum(row[at + b] << (7 - b) for b in range(8)) for row in reversed(f)] for f in FRAMES for at in (0, 8)]
    out = ["; Made by tools/coins.py. Do not edit."]
    where = []
    for i, half in enumerate(halves):
        if i % SHARE == 0:
            out += ["        align 256", f"CoinPage{i // SHARE}", f"        ds {ROOM}, 0"]
        where.append((f"CoinPage{i // SHARE}", i % SHARE * (ROOM + H)))
        out.append("        .byte " + ",".join(f"${b:02x}" for b in half))
        out.append(f"        ds {ROOM}, 0")
    with open(path, "w") as f:
        f.write("\n".join(out) + "\n")
    with open(os.path.join(os.path.dirname(path), "coin_at.inc"), "w") as f:
        f.write(out[0] + "\nCoinLo  .byte " + ",".join(str(o) for _, o in where) + "\nCoinHi  .byte " + ",".join(f">{p}" for p, _ in where) + "\n")


if __name__ == "__main__":
    main(sys.argv[1])
    if "-v" in sys.argv:
        for f in FRAMES:
            print("\n".join("".join("##" if c else "  " for c in r) for r in f[::2]))
