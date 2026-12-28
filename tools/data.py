"""Everything the cartridge reads: the words, the table of figures, and the coins.

    python3 tools/data.py OUTDIR
"""
import os, sys

import art, coins, qr, words as W
from font import cells
from ink import ink

SAY = {                                 # what the screen says while the coins are thrown, two lines each
    "THINK": ("THINK OF YOUR QUESTION", "HOLD FIRE TO SHAKE"),
    "LETGO": ("", "LET GO TO THROW"),
    "SIX": ("SIX: A BROKEN LINE,", "ABOUT TO CHANGE"),
    "SEVEN": ("SEVEN: A SOLID LINE", ""),
    "EIGHT": ("EIGHT: A BROKEN LINE", ""),
    "NINE": ("NINE: A SOLID LINE,", "ABOUT TO CHANGE"),
    "END": ("FIRE: ANOTHER QUESTION", "UP: SEND TO MY PHONE"),
    "HOW": ("DOWN: HOW IT WORKS", ""),      # the title's upper line, by turns
    "WARM": ("FIRE TO BEGIN", "< WARM WORDS >"),
    "FUNNY": ("FIRE TO BEGIN", "< FUNNY WORDS >"),
    "SERIOUS": ("FIRE TO BEGIN", "< SERIOUS WORDS >"),
    "NONE": ("NO LINE IS CHANGING.", "THAT IS ALL OF IT."),
    "TURN": ("THE LINES CHANGE.", ""),
}
PAGES = 9                               # a figure's pages: its name, now, turning into, and six lines


def say(text):
    s = cells(text)
    assert len(s) <= 24, f"{text!r} is {len(s)} cells"
    return "        .byte " + ",".join(f"${ord(c):02X}" for c in s.center(24)) + f"   ; {text}\n"


def pages(f):
    return [(f"{f.number}. {f.name}", f.chinese), f.now, f.to, *f.lines]


def halves():
    return [f"{h} ABOVE," for h in W.HALF], [f"{h} BELOW." for h in W.HALF]


def main(out):
    head = "; Made by tools/data.py. Do not edit.\n"
    figs = [f for v in W.VOICES for f in W.figures(v)]
    with open(os.path.join(out, "figures.inc"), "w") as f:      # four figures to a slice, 432 bytes each
        f.write(head)
        for n, fig in enumerate(figs):
            if n % 4 == 0:
                f.write(f"        org (SL_WORDS+{n // 4}) * $800\n        rorg $F000\n")
            f.write(f"; {fig.number}\n" + "".join(say(t) for p in pages(fig) for t in p))
    with open(os.path.join(out, "say_ink.inc"), "w") as f:      # the colour of each line of them
        for name, n in (("SayUp", 0), ("SayDown", 1)):
            f.write(head * (n == 0) + f"{name}   .byte " + ",".join(f"${ink(p[n]):02X}" for p in SAY.values()) + "\n")
    with open(os.path.join(out, "say.inc"), "w") as f:
        f.write(head + "".join(f"SAY_{k} = {i}\n" for i, k in enumerate(SAY)))
        f.write(f"SAYS = {len(SAY)}\nSayWords\n" + "".join(say(t) for p in SAY.values() for t in p))
        above, below = halves()
        f.write("Above\n" + "".join(map(say, above)) + "Below\n" + "".join(map(say, below)))
    with open(os.path.join(out, "numbers.inc"), "w") as f:      # which figure: the lower half times 8, and the upper
        at = {h: i for i, h in enumerate(W.HALVES)}
        f.write(head + "Numbers\n" + "".join("        .byte " + ",".join(str(at[f"{lo}{up}"]) for up in range(8)) + "\n" for lo in range(8)))
        f.write("Halves                          ; and back\n" + "".join("        .byte " + ",".join(str(int(h[0]) * 8 + int(h[1])) for h in W.HALVES[i:i + 16]) + "\n" for i in range(0, 64, 16)))
    art.main(out)
    qr.tables(out)
    coins.main(os.path.join(out, "coins.inc"))


if __name__ == "__main__":
    main(sys.argv[1])
