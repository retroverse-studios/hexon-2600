"""The landscapes as the cartridge reads them: nine bytes a line, 24 lines a half.

    main(OUTDIR) writes sky.inc, ground.inc, title.inc and heads.inc
"""
import os

import scenes


def table(name, halves):
    out = ["; Made by tools/art.py. Do not edit.", name]
    for h in halves:
        for y in range(scenes.HIGH):
            out.append("        .byte " + ",".join(f"${b:02X}" for b in scenes.line(h, y)))
    return "\n".join(out) + "\n"


def main(out):
    for name, halves in (("Sky", scenes.SKIES), ("Ground", scenes.GROUNDS), ("Title", scenes.title())):
        with open(os.path.join(out, name.lower() + ".inc"), "w") as f:
            f.write(table(name + "Art", halves))
    with open(os.path.join(out, "heads.inc"), "w") as f:        # each one's sprite: its size and its colour
        f.write("; Made by tools/art.py. Do not edit.\n")
        for name, halves in (("Sky", scenes.SKIES), ("Ground", scenes.GROUNDS)):
            f.write(name + "Size   .byte " + ",".join(str(h.size) for h in halves) + "\n" + name + "Ink    .byte " + ",".join(f"${h.colour:02X}" for h in halves) + "\n")
