"""The web page's pictures of the landscapes, from tools/scenes.py. Needs Pillow.

    python3 tools/site_art.py
"""
import os

from PIL import Image

import scenes
from palette import rgb

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "site", "img")


def picture(rows):
    im = Image.new("RGB", (160, len(rows)))
    im.putdata([rgb(c) for r in rows for c in r])
    return im


for i in range(8):
    both = scenes.paint(scenes.SKIES[i], scenes.GROUNDS[i])
    picture(both[:24]).save(os.path.join(OUT, f"sky-{i}.png"))
    picture(both[24:]).save(os.path.join(OUT, f"ground-{i}.png"))
sheet = Image.new("RGB", (8 * 164 - 4, 8 * 51 - 3))         # all 64: a column for each sky, a row for each ground
for i in range(64):
    sheet.paste(picture(scenes.paint(scenes.SKIES[i % 8], scenes.GROUNDS[i // 8])), (i % 8 * 164, i // 8 * 51))
sheet.resize((sheet.width, sheet.height * 7 // 4), 0).save(os.path.join(OUT, "landscapes.png"), optimize=True)
