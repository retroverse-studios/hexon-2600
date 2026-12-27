"""The booklet: all 64 landscapes, and everything the cartridge says about them, to read or print.

    python3 tools/booklet.py            writes site/print/hexon-booklet.pdf, 72 pages of A5

The landscapes come from tools/scenes.py, the colours behind the lines from src/cast.inc and the
words from words/, as they do on the cartridge. Needs Pillow, Chrome (set CHROME to its path if it is
elsewhere) and pdftotext. It fails if a page does not fit, or if a figure's words are not all on its page.
"""
import base64, html, io, os, re, subprocess, sys, tempfile
from collections import Counter

from PIL import Image

import scenes, words as W
from palette import rgb
from web_data import joined, small

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "site", "print", "hexon-booklet.pdf")
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
NTH = ["First line", "Second line", "Third line", "Fourth line", "Fifth line", "Top line"]
FIGS = {v: W.figures(v) for v in W.VOICES}
HALF = [small(h) for h in W.HALF]
# what is behind the three lines of each half, the lowest first
LAND = [[int(x, 16) for x in re.findall(r"\$([0-9A-F]{2})", row)] for row in
        re.search(r"^Land (.*?)^ +include", open(os.path.join(ROOT, "src", "cast.inc")).read(), re.S | re.M)[1].strip().splitlines()]
assert len(LAND) == 8 and all(len(r) == 3 for r in LAND)
css = lambda c: "#%02x%02x%02x" % tuple(rgb(c))
esc = lambda t: html.escape(t).replace("'", "’")


def uri(im, kind="PNG", **k):
    b = io.BytesIO()
    im.save(b, kind, **k)
    return f"data:image/{kind.lower()};base64," + base64.b64encode(b.getvalue()).decode()


def landscape(low, up):
    rows = scenes.paint(scenes.SKIES[up], scenes.GROUNDS[low])
    im = Image.new("RGB", (160, 48))
    im.putdata([tuple(rgb(c)) for r in rows for c in r])
    return uri(im.resize((1280, 384), Image.NEAREST), optimize=True)


def bars(low, up):
    """The six lines over their colours, the top one first, as on the screen."""
    solid = [low >> i & 1 for i in range(3)] + [up >> i & 1 for i in range(3)]
    behind = LAND[low] + LAND[up]
    return '<div class="bars">' + "".join(f'<div style="background:{css(behind[i])}"><i class="{"solid" if solid[i] else "broken"}"></i></div>' for i in range(5, -1, -1)) + "</div>"


def halves(n):
    return int(W.HALVES[n][0]), int(W.HALVES[n][1])


def figure(n):
    low, up = halves(n)
    f = FIGS["SERIOUS"][n]
    rows = [("How things are", lambda g: g.now), ("Turning into it", lambda g: g.to)] + [(NTH[i], lambda g, i=i: g.lines[i]) for i in range(6)]
    table = "".join(f'<tr><th scope="row">{name}</th>' + "".join(f"<td>{esc(joined(get(FIGS[v][n])))}</td>" for v in W.VOICES) + "</tr>" for name, get in rows)
    return f"""<section id="f{n + 1}">
<div class="screen"><img src="{landscape(low, up)}" alt="{HALF[up]} above, {HALF[low].lower()} below">{bars(low, up)}</div>
<h2><span>{n + 1}</span> {esc(small(f.name))}</h2>
<p class="under">{esc(f.chinese.title())}. {HALF[up]} above, {HALF[low].lower()} below.</p>
<table class="says"><thead><tr><td></td><th>Warm</th><th>Funny</th><th>Serious</th></tr></thead><tbody>{table}</tbody></table>
</section>"""


def finder():
    order = [7, 3, 5, 1, 6, 2, 4, 0]            # heaven, lake, fire, thunder, wind, water, mountain, earth
    at = {W.HALVES[n]: n + 1 for n in range(64)}
    sign = lambda h: '<span class="sign">' + "".join(f'<i class="{"solid" if h >> i & 1 else "broken"}"></i>' for i in (2, 1, 0)) + "</span>"
    head = "".join(f"<th scope=col>{sign(h)}{HALF[h]}</th>" for h in order)
    body = "".join(f"<tr><th scope=row>{sign(lo)}{HALF[lo]}</th>" + "".join(f'<td><a href="#f{at[f"{lo}{up}"]}">{at[f"{lo}{up}"]}</a></td>' for up in order) + "</tr>" for lo in order)
    return f'<table class="finder"><thead><tr><td>Below ↓<br>Above →</td>{head}</tr></thead><tbody>{body}</tbody></table>'


def page():
    art = Image.open(os.path.join(ROOT, "art", "box.png")).convert("RGB")
    font = lambda f: "data:font/woff2;base64," + base64.b64encode(open(os.path.join(ROOT, "site", "fonts", f), "rb").read()).decode()
    eight = "".join(f'<li><img src="{landscape(h, h)}" alt=""><b>{HALF[h]}</b> {what}</li>' for h, what in (
        (7, "strong, and always going"), (3, "open and glad"), (5, "bright, and it clings"), (1, "the jolt that starts things"),
        (6, "gentle, and gets in everywhere"), (2, "deep, and it finds a way"), (4, "still"), (0, "wide, and carries everything")))
    mine = '<div class="mine"><p>Date <u></u> My question <u class="long"></u></p><p>Six throws, the first one first: <b></b><b></b><b></b><b></b><b></b><b></b></p><p>Figure <u></u> turning into <u></u></p><p><u class="full"></u></p><p><u class="full"></u></p></div>' * 3
    return f"""<!doctype html><html lang="en"><meta charset="utf-8"><title>HEXON: the booklet</title><style>
@font-face {{ font-family: Limelight; src: url({font("limelight-latin-400-normal.woff2")}); }}
@font-face {{ font-family: Sans; src: url({font("alegreya-sans-latin-400-normal.woff2")}); }}
@font-face {{ font-family: Sans; font-weight: 700; src: url({font("alegreya-sans-latin-700-normal.woff2")}); }}
@page {{ size: 148mm 210mm; margin: 11mm 10mm 12mm; @bottom-center {{ content: counter(page); font: 9pt Sans, sans-serif; color: #7a1c14; }} }}
@page :first {{ margin: 0; @bottom-center {{ content: none; }} }}
* {{ box-sizing: border-box; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body {{ margin: 0; font: 11pt/1.38 Sans, sans-serif; color: #1c1208; }}
section {{ break-after: page; }} section:last-child {{ break-after: auto; }}
h1, h2 {{ font: 400 21pt/1.1 Limelight, serif; margin: 0 0 3mm; color: #8a1c12; }} h3 {{ font: 700 12.5pt/1.2 Sans, sans-serif; margin: 4.5mm 0 1mm; }}
p {{ margin: 0 0 2.2mm; }} a {{ color: inherit; }} ol {{ margin: 0 0 2mm; padding-left: 5mm; }} li {{ margin-bottom: 1.2mm; }}
table {{ border-collapse: collapse; }} th {{ text-align: left; }}
.cover {{ height: 210mm; background: #1e090a; color: #fbf3e4; position: relative; overflow: hidden; }}
.cover img {{ position: absolute; left: 0; bottom: 0; width: 148mm; height: 160mm; object-fit: cover; object-position: 50% 40%; }}
.cover h1 {{ font-size: 62pt; line-height: 1; color: #fbf3e4; margin: 0; padding: 10mm 10mm 0; }} .cover p {{ padding: 1mm 10.5mm 0; font-size: 14pt; color: #f4cf5c; }}
.screen {{ background: #000; margin-bottom: 3.5mm; }} .screen img {{ display: block; width: 128mm; height: 35mm; image-rendering: pixelated; border-bottom: 0.8mm solid #000; }}
.bars div {{ height: 5.6mm; display: grid; place-items: center; }} .bars i {{ width: 60%; height: 3.3mm; }}
i.solid {{ background: #e8e84a; }} i.broken {{ background: linear-gradient(90deg, #e8e84a 42%, #0000 0 58%, #e8e84a 0); }}
h2 span {{ margin-right: 2mm; }} section[id] h2 {{ margin-bottom: 0.6mm; }} .under {{ font-size: 11pt; margin-bottom: 2.6mm; }}
.says {{ width: 100%; font-size: 9.9pt; line-height: 1.24; table-layout: fixed; }} .says td, .says th {{ padding: 1.05mm 2.4mm 1.05mm 0; vertical-align: top; border-top: 0.2mm solid #d8c8b4; }}
.says thead td, .says thead th {{ border: 0; padding-top: 0; color: #8a1c12; font-size: 10.5pt; }} .says tr > :first-child {{ width: 21mm; }}
.odds {{ width: 100%; margin: 1mm 0 3mm; }} .odds td, .odds th {{ padding: 1.1mm 2mm 1.1mm 0; border-bottom: 0.2mm solid #d8c8b4; }}
.eight {{ list-style: none; padding: 0; display: grid; grid-template-columns: 1fr 1fr; gap: 4mm 6mm; margin-top: 4mm; }} .eight li {{ margin: 0; line-height: 1.25; }} .eight img {{ width: 100%; height: 20mm; image-rendering: pixelated; display: block; margin-bottom: 1mm; }}
.finder {{ width: 100%; table-layout: fixed; font-size: 9pt; text-align: center; margin: 4mm 0; }} .finder td, .finder th {{ border: 0.2mm solid #cbb79f; padding: 1.6mm 0; text-align: center; }} .finder tbody td {{ font: 14pt Limelight, serif; }} .finder a {{ text-decoration: none; display: block; }} .finder thead td {{ font-size: 7.6pt; }}
.sign {{ display: grid; gap: 0.7mm; width: 8mm; margin: 0 auto 1mm; }} .sign i {{ height: 1.1mm; }} .sign i.solid {{ background: #8a1c12; }} .sign i.broken {{ background: linear-gradient(90deg, #8a1c12 40%, #0000 0 60%, #8a1c12 0); }}
.pair {{ display: grid; grid-template-columns: 1fr 1fr; gap: 6mm; margin: 2mm 0 3mm; }} .pair .screen {{ margin: 0 0 1.5mm; }} .pair .screen img {{ width: 100%; height: 16mm; }} .pair .bars div {{ height: 3.6mm; }} .pair .bars i {{ height: 2.1mm; }} .pair p {{ margin: 0; }}
.mine {{ border-top: 0.4mm solid #8a1c12; padding-top: 4mm; margin-bottom: 5mm; }} .mine p {{ margin-bottom: 3.6mm; }} .mine u {{ display: inline-block; width: 27mm; border-bottom: 0.25mm solid #1c1208; text-decoration: none; height: 1em; }} .mine u.long {{ width: 64mm; }} .mine u.full {{ width: 100%; }} .mine b {{ display: inline-block; width: 7mm; height: 7mm; border: 0.25mm solid #1c1208; margin-left: 1.6mm; vertical-align: middle; }}
.about p {{ font-size: 10.4pt; }}
</style><body>
<section class="cover"><h1>HEXON</h1><p>The booklet: 64 landscapes, and all their words</p><img src="{uri(art, "JPEG", quality=88)}" alt="A golden dragon coiled on a rock before a huge yellow sun"></section>
<section><h2>Throw the coins</h2>
<p>HEXON is an I Ching toy for the Atari 2600. This booklet has everything the cartridge can say, so you can look up a figure you have seen, or throw real coins and leave the Atari off.</p>
<h3>On the cartridge</h3><ol><li>Choose the words with left and right: warm, funny or serious. Press the button to begin.</li><li>Think of a question. Hold the button to shake the coins, and let go to throw. Do that six times.</li><li>Press to turn the pages. A line that is about to change glows, and has a page of its own.</li><li>The lines change, and the new figure says what it is all turning into. Press up to send it to your phone.</li></ol>
<h3>With real coins</h3><ol><li>Any three coins will do. Decide which side is heads.</li><li>Think of a question, throw all three, and add them up: three for each head, and two for each tail.</li><li>Write the total down, and draw its line from the table on the next page. Do it six times, and <b>build from the bottom up</b>.</li><li>Find the figure in the chart on page 6, and read “How things are”.</li></ol>
<p>Your throws can also go in at <a href="https://hexon-2600.retroverse.studio/report.html#make">hexon-2600.retroverse.studio</a>.</p></section>
<section><h2>The four kinds of line</h2>
<table class="odds"><thead><tr><th>Total</th><th>The coins</th><th>The line</th><th>How often</th></tr></thead><tbody>
<tr><td>6</td><td>Three tails</td><td>Broken, and changing</td><td>1 in 8</td></tr><tr><td>7</td><td>One head, two tails</td><td>Solid, and staying</td><td>3 in 8</td></tr><tr><td>8</td><td>Two heads, one tail</td><td>Broken, and staying</td><td>3 in 8</td></tr><tr><td>9</td><td>Three heads</td><td>Solid, and changing</td><td>1 in 8</td></tr></tbody></table>
<p>So three coins the same make a line that changes.</p>
<h3>Why do they change?</h3><p>The idea is that anything pushed as far as it goes tips over into its opposite. The longest day of the year is when the days begin to get shorter. Three heads is as solid as a line can be, so it is about to break.</p>
<h3>Reading the change</h3><ol><li>The first figure is how things are now.</li><li>Each line that is changing is a place where it is moving. Read its words, under that figure.</li><li>Turn those lines over, solid to broken and broken to solid. Now you have a second figure. Find it in the chart, and read “Turning into it”.</li></ol>
<p>If no line is changing, nothing is moving, and the first figure is the whole answer.</p></section>
<section><h2>One reading, all the way through</h2>
<p>Say the throws come up 8, 7, 7, 7, 6, 7, from the bottom.</p>
<div class="pair">{"".join(f'<div><div class="screen"><img src="{landscape(*halves(n))}" alt="">{bars(*halves(n))}</div><p><b><a href="#f{n + 1}">{n + 1}. {small(FIGS["SERIOUS"][n].name)}</a></b></p></div>' for n in (49, 43))}</div>
<ol><li>From the bottom, the lines are broken, solid, solid, solid, broken, solid. The lower three make wind, and the upper three make fire.</li><li>Fire above wind is figure 50, The cooking pot. The serious words say: <i>{esc(joined(FIGS["SERIOUS"][49].now))}</i></li><li>Only the 6 is changing. It is the fifth line from the bottom, and its words are: <i>{esc(joined(FIGS["SERIOUS"][49].lines[4]))}</i></li><li>It turns solid. Now the upper half is heaven, and heaven above wind is figure 44, A chance meeting: <i>{esc(joined(FIGS["SERIOUS"][43].to))}</i></li></ol>
<p>What that has to do with your question is up to you. That is the part the coins cannot do.</p></section>
<section><h2>The eight halves</h2><p>The top three lines of a figure are a sky, and the bottom three are the ground. There are eight of each. These are the eight figures that have the same half twice.</p><ul class="eight">{eight}</ul></section>
<section><h2>Find your figure</h2><p>Look for the lower three lines down the side and the upper three along the top. The number where they meet is the figure, and it is on the page six further on: figure 1 is on page 7.</p>{finder()}<p>The figures are in the order of the book, which is a very old one. Most of them come in pairs: turn the first of a pair upside down, and you have the second.</p></section>
{"".join(figure(n) for n in range(64))}
<section><h2>Your own readings</h2>{mine}</section>
<section class="about"><h2>About this booklet</h2>
<p>The I Ching (say “ee ching”) is the Book of Changes. It is Chinese, and its oldest part was put together somewhere between 3,000 and 2,300 years ago. It belongs to the people who wrote it, kept it and read it for all that time, and people still use it.</p>
<p>The words here are HEXON’s own, and not a translation. The serious ones were compared with James Legge’s <i>The Yî King</i>, Oxford, 1882. The funny ones tease you, and leave the book alone. It is all for fun: there is no scientific evidence that it tells anybody anything, and nothing here predicts anything.</p>
<p>HEXON is made by RetroVerse Studios with the help of generative AI models, under the direction of Michael Borck. The models wrote the program, the words and this booklet, drew the landscapes and painted the cover. The landscapes are the cartridge’s own, square for square. The full account is at <a href="https://hexon-2600.retroverse.studio/ai-use.html">hexon-2600.retroverse.studio/ai-use.html</a>.</p>
<p>Mistakes may remain. If you find one, please <a href="https://github.com/retroverse-studios/hexon-2600/issues">open an issue or send a pull request</a>.</p>
<p>You can play HEXON in a browser at <a href="https://hexon-2600.retroverse.studio/">hexon-2600.retroverse.studio</a>. A bigger one, with ink landscapes, longer readings and yarrow stalks, is at <a href="https://hexon.retroverse.studio/">hexon.retroverse.studio</a>.</p>
<p>This booklet is under <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/">CC BY-NC-SA 4.0</a>. Atari and Atari 2600 are trademarks of their owner, which did not make or endorse this.</p></section>
</body></html>"""


def count(t):
    """How many of each word. The table's columns come out of a PDF mixed together."""
    return Counter(html.unescape(t).split())


def pdf(text, out, pages):
    with tempfile.TemporaryDirectory() as tmp:
        src, new = os.path.join(tmp, "b.html"), os.path.join(tmp, "b.pdf")
        open(src, "w", encoding="utf8").write(text)
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", f"--user-data-dir={tmp}/p", "--no-pdf-header-footer", "--generate-pdf-document-outline", f"--print-to-pdf={new}", "file://" + src], check=True, capture_output=True, timeout=110)
        said = [count(p) for p in subprocess.run(["pdftotext", new, "-"], capture_output=True, text=True, check=True).stdout.split("\f")[:-1]]
        if len(said) != pages:
            sys.exit(f"{len(said)} pages, not {pages}: something does not fit")
        for n in range(64):
            want = count(esc(" ".join([f"{n + 1} {small(FIGS['SERIOUS'][n].name)}"] + [joined(t) for v in W.VOICES for t in (FIGS[v][n].now, FIGS[v][n].to, *FIGS[v][n].lines)])))
            if want - said[n + 6]:
                sys.exit(f"Not on the page of figure {n + 1}: {want - said[n + 6]}")
        open(out, "wb").write(open(new, "rb").read())
    print(f"{os.path.relpath(out, ROOT)}: {pages} pages, {os.path.getsize(out) / 1e6:.1f} MB")


if __name__ == "__main__":
    pdf(page(), OUT, 72)
