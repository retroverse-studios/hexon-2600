# HEXON

An I Ching toy for the Atari 2600. Think of a question and throw three coins, six times. Each throw makes a line, and six lines make one of 64 figures. Some lines change, and turn it into another.

**[Throw the coins in your browser](https://hexon-2600.retroverse.studio/)**

**Status, 2026-12-26:** an early build that plays from the first throw to the last word. All 64 figures have their names and readings. There is no title screen, manual or phone code yet. The [brief](BRIEF.md) says what is planned and the [journal](JOURNAL.md) tells how it goes.

## Try it

`stella -type 3E downloads/hexon.bin`, a 64K cartridge. F2 starts it again (Fn+F2 on a Mac laptop). The arrow keys and the space bar are the joystick, and only fire is used.

1. Hold fire to shake the coins, and let go to throw them. Do that six times. The figure builds from the bottom up.
2. Press fire to turn the pages: the figure's two halves, its name, and how things are. A line that is about to change glows, and has a page of its own.
3. The lines change. The new figure has its name, and what it is all turning into. Fire starts another.

The coin with four marks round its hole is heads and counts 3. The one with two bars is tails and counts 2. A throw adds up to 7, a solid line, or 8, a broken one, or 9 or 6, which are the same and about to change into the other. The colours behind stand for the figure's two halves, each one of eight: heaven, earth, thunder, water, mountain, wind, fire and lake.

`make` builds it, with [dasm](https://dasm-assembler.github.io/) and Python 3. `make test` checks the coins, the shapes of the figures and every page of words. The words are in [`words/figures.txt`](words/figures.txt), and `kit/` is the lab kit that NUMERON, ASTRON and ARCANON are built on.

The coins are fair. The I Ching is a very old Chinese book that people still use, and its meaning belongs to that tradition. It is for fun: there is no scientific evidence that it tells anybody anything, and nothing here predicts anything.

## The family

HEXON is one of the Fortune Machines, with [NUMERON](https://github.com/retroverse-studios/numeron-2600), [ASTRON](https://github.com/retroverse-studios/astron-2600) and [ARCANON](https://github.com/retroverse-studios/arcanon-2600), which can be played now. [ESPERON](https://github.com/retroverse-studios/esperon-2600), [RUNON](https://github.com/retroverse-studios/runon-2600), [SABLON](https://github.com/retroverse-studios/sablon-2600) and [BIORON](https://github.com/retroverse-studios/bioron-2600) are planned with it.

## The page

`site/` is the page. It is written by `tools/soon.py` in [fortune-machines](https://github.com/retroverse-studios/fortune-machines), so change it there. `site/player/` is the emulator, built for [ASTRON](https://github.com/retroverse-studios/astron-2600). `make download` puts the cartridge there and in `downloads/`.

## Who made this, and how

HEXON is made with the help of generative AI models, under the direction of Michael Borck. [`AI-USE.md`](AI-USE.md) says which parts, and how the work is checked.

## Licence

MIT. See [`LICENSE`](LICENSE).
