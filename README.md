# HEXON

An I Ching toy for the Atari 2600. Think of a question and throw three coins, six times. Each throw makes a line, and six lines make one of 64 figures. Some lines change, and turn it into another.

**[Throw the coins in your browser](https://hexon-2600.retroverse.studio/)**

**Status, 2026-12-28:** it plays from the title screen to the last word, with a landscape for each of the 64 figures, three sets of words, and a QR code that takes the reading to a phone. There are a [box, a booklet and labels to print, and a trailer](https://hexon-2600.retroverse.studio/). The [booklet](https://hexon-2600.retroverse.studio/print/hexon-booklet.pdf) has all 64 landscapes and all the words. `tools/booklet.py` makes it from the cartridge's own files. The [manual](MANUAL.md) explains it all, the [brief](BRIEF.md) says what is planned and the [journal](JOURNAL.md) tells how it goes.

## Try it

`stella -bs 3E downloads/hexon.bin`, a 128K cartridge. F2 starts it again (Fn+F2 on a Mac laptop). The arrow keys and the space bar are the joystick.

1. Choose warm, funny or serious words with left and right, and press fire. Down shows how it works, on one page, and down again draws a QR code that opens the manual on a phone.
2. Hold fire to shake the coins, and let go to throw them. Do that six times. The figure builds from the bottom up.
3. Press fire to turn the pages: the figure's two halves, its name, and how things are. A line that is about to change glows, and has a page of its own.
4. The lines change. The new figure has its name, and what it is all turning into. Then fire starts another, and up sends the reading to a phone.

The coin with four marks round its hole is heads and counts 3. The one with two bars is tails and counts 2. A throw adds up to 7, a solid line, or 8, a broken one, or 9 or 6, which are the same and about to change into the other. The colours behind stand for the figure's two halves, each one of eight: heaven, earth, thunder, water, mountain, wind, fire and lake.

`make` builds it, with [dasm](https://dasm-assembler.github.io/) and Python 3. `make test` checks the coins, the shapes of the figures, every page of words, every landscape and the QR code. The words are in [`words/`](words/) and the landscapes in [`tools/scenes.py`](tools/scenes.py), and `kit/` is the lab kit that NUMERON, ASTRON and ARCANON are built on.

The coins are fair. The I Ching is a very old Chinese book that people still use, and its meaning belongs to that tradition. It is for fun: there is no scientific evidence that it tells anybody anything, and nothing here predicts anything.

## Where the words come from

The I Ching is thousands of years old and the work of many hands. Our words are new and short, and they are not a translation. The serious ones were compared with James Legge's English one, *The Yî King*, volume 16 of *The Sacred Books of the East*, Oxford, 1882. It is out of copyright, and you can [read it at the Internet Archive](https://archive.org/details/sacredbooksofchi16conf).

## Earlier work

HEXON has none of these programs' code, words or pictures. They came first.

- **ching**, the Unix program that comes with [NetBSD](https://man.netbsd.org/ching.6). It takes your question into account when it throws the coins.
- **A program for the Apple** in ["Predicting the future"](https://www.atarimagazines.com/creative/v9n3/188_Predicting_the_future.php), by Michael Crichton, in *Creative Computing*, March 1983. It took your own coins or threw for you.
- [**I Ching**](https://timexsinclair.com/computer_media/i-ching/index.html) for the Timex Sinclair 2068, by Thomas Simon, 1980s.
- [**Atar-I Ching**](https://www.atarimagazines.com/v8n4/atariching.php) for the Atari home computers, by Patrick Harvey, in *Antic*, August 1989.

We looked for one on the Atari 2600 and did not find any. If you know of one, please tell us and we will add it.

## The family

There is a bigger HEXON for the web at [hexon.retroverse.studio](https://hexon.retroverse.studio/), and [its code](https://github.com/retroverse-studios/hexon) is open too.

HEXON is one of the Fortune Machines, with [NUMERON](https://github.com/retroverse-studios/numeron-2600), [ASTRON](https://github.com/retroverse-studios/astron-2600) and [ARCANON](https://github.com/retroverse-studios/arcanon-2600), which can be played now. [ESPERON](https://github.com/retroverse-studios/esperon-2600), [RUNON](https://github.com/retroverse-studios/runon-2600), [SABLON](https://github.com/retroverse-studios/sablon-2600) and [BIORON](https://github.com/retroverse-studios/bioron-2600) are planned with it.

## The page

`site/` is the page. The manual and the other documents are made into pages by `make site`, with the studio's landing-kit. `site/report.html` is where a phone goes: it has the cartridge's own words, and keeps saved readings in the browser. `site/player/` is the emulator, built for [ASTRON](https://github.com/retroverse-studios/astron-2600).

## Who made this, and how

HEXON is made with the help of generative AI models, under the direction of Michael Borck. [`AI-USE.md`](AI-USE.md) says which parts, and how the work is checked.

## Licence

The code and the cartridge are under the MIT licence ([`LICENSE`](LICENSE)). The manual, the booklet, the readings, the pictures and the documents are under CC BY-NC-SA 4.0 ([`LICENSE-DOCS`](LICENSE-DOCS)).
