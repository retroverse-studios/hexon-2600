"""Are the 64 figures the right shapes, under the right numbers?

    python3 tests/test_words.py

Unicode has all 64 in the book's order, from U+4DC0. This reads the lines off them as
a Mac's symbol font draws them, and compares. Without that font it says so and passes.
Then it checks that every page is different and fits. Needs Pillow for the first part.
"""
import os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
import words as W

FONT = "/System/Library/Fonts/Apple Symbols.ttf"


def drawn(n, font):
    from PIL import Image, ImageDraw
    im = Image.new("L", (500, 600), 0)
    ImageDraw.Draw(im).text((20, 60), chr(0x4DC0 + n), font=font, fill=255)
    im = im.crop(im.getbbox())
    w, h = im.size
    rows, y = [], 0
    while y < h:
        top = y
        while y < h and im.getpixel((w // 8, y)) > 128:
            y += 1
        if y > top:
            rows.append(im.getpixel((w // 2, (top + y) // 2)) > 128)    # solid in the middle, or not
        y += 1
    b = rows[::-1]
    return f"{b[0] + 2 * b[1] + 4 * b[2]}{b[3] + 2 * b[4] + 4 * b[5]}" if len(b) == 6 else "?"


figs = W.figures()
assert len(set(W.HALVES)) == 64
if os.path.exists(FONT):
    from PIL import ImageFont
    font = ImageFont.truetype(FONT, 400)
    bad = [n + 1 for n in range(64) if drawn(n, font) != W.HALVES[n]]
    print("the 64 shapes agree with Unicode's" if not bad else f"WRONG SHAPES: {bad}")
    assert not bad
else:
    print("no symbol font here: the shapes were not compared")
pages = [p for v in W.VOICES for f in W.figures(v) for p in (f.now, f.to, *f.lines)]
assert len(set(pages)) == 1536 and all(W.cells(t) <= W.WIDTH and not set(t) - W.CHARS for p in pages for t in p)
print(len(pages), "pages of words, all different, and all fit")
