"""What the web page needs to give the cartridge's own readings: site/report/data.js.

    python3 tools/web_data.py site/report/data.js
    python3 tools/web_data.py --cases 300           readings and what is right for them, for tests/test_report.mjs

The words are the cartridge's, from the files it is built from. It has only
capitals; the page has small letters too.
"""
import json, random, re, sys

import qr, words as W

PEOPLE = r"\b(gary|brian|kevin|houdini|sunday)\b"


def small(text):
    """A capital at the start of each sentence, for I, and for the few who have names."""
    t = re.sub(r"\bi\b", "I", text.lower())
    t = re.sub(PEOPLE, lambda m: m[1].title(), t)
    return re.sub(r"(^|[.?!] )([a-z])", lambda m: m[1] + m[2].upper(), t)


def joined(pair):
    return small(" ".join(t for t in pair if t))


def data():
    figs = W.figures()
    return {
        "halves": W.HALVES,                             # each figure's lower half and upper half, as numbers of these
        "half": [small(h) for h in W.HALF],
        "names": [small(f.name) for f in figs],
        "chinese": [f.chinese.title() for f in figs],
        "voices": [{"name": v.lower(), "says": [[joined(f.now), joined(f.to), *map(joined, f.lines)] for f in W.figures(v)]} for v in W.VOICES],
    }


def cases(n):
    rng, out = random.Random(5), []
    bits = lambda ls: W.HALVES.index("".join(str(sum((v & 1) << i for i, v in enumerate(h))) for h in (ls[:3], ls[3:])))
    for i in range(n):
        lines = [rng.choice((6, 7, 7, 7, 8, 8, 8, 9)) for _ in range(6)]
        voice = i % 3
        figs = W.figures(W.VOICES[voice])
        a, b = figs[bits(lines)], figs[bits([{6: 7, 9: 8}.get(v, v) for v in lines])]
        moving = [k for k, v in enumerate(lines) if v in (6, 9)]
        out.append({"code": qr.message(lines, voice), "number": a.number, "name": a.name, "now": " ".join(a.now).strip(),
                    "lines": [[k + 1, " ".join(a.lines[k]).strip()] for k in moving],
                    "then": [b.number, b.name, " ".join(b.to).strip()] if moving else None})
    return out


if __name__ == "__main__":
    if sys.argv[1] == "--cases":
        print(json.dumps(cases(int(sys.argv[2]))))
    else:
        with open(sys.argv[1], "w") as f:
            f.write("// Made by tools/web_data.py from the cartridge's own words. Do not edit.\nexport default "
                    + json.dumps(data(), ensure_ascii=False, indent=0) + ";\n")
