"""Are the coins fair, and is each throw free of the last?

    python3 tests/test_fair.py

The cartridge's random numbers are a 32-bit shift register, stirred eleven steps
a frame. Every coin is a sum, odd or even, of the 32 bits it started with. If
the sums for all 18 coins of a figure are independent, then over every start each of
the 262,144 ways for the coins to fall comes up equally often. The one start the
register never has, all zeros, is the only exception. This works the sums
out for games with many different waits between the throws.
"""
import random


def step(v):
    out, w = v[0], v[1:] + [0]
    for b in (31, 21, 1, 0):            # the bits Stir turns over
        w[b] ^= out
    return w


def rank(rows):
    basis = []
    for r in rows:
        for b in basis:
            r = min(r, r ^ b)
        if r:
            basis.append(r)
    return len(basis)


v = [1 << i for i in range(32)]
at = [v]
for frame in range(3000):
    for _ in range(11):
        v = step(v)
    at.append(v)
r, short, GAMES = random.Random(1), 0, 20000
for _ in range(GAMES):
    t, coins = 0, []
    for throw in range(6):
        t += r.randint(100, 400)        # no two throws can be closer than 100 frames
        coins += at[t][:3]
    short += rank(coins) < 18
print(f"{GAMES} games: {GAMES - short} with all 18 coins independent, {short} with one tied to others")
assert short < GAMES / 1000
