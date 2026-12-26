# How AI was used

HEXON is made with the help of generative AI models. This page says what they did, what I did, and how the work is checked. It covers the work up to 2026-12-26: a brief, an early build that plays from beginning to end, and a page to play it on.

## What generative AI models did

- **The brief.** Looked up the history, suggested the name and how it could work on the console, and wrote [`BRIEF.md`](BRIEF.md).
- **The program.** Wrote the 6502 assembly in `src/`, with its random numbers taken from ARCANON, the lab kit it is built on, and the tests in `tests/`.
- **The words.** Chose a name for each of the 64 figures and wrote the 512 short readings, from the sense of the old book. Those for figures 1 to 31 were written beside notes made from James Legge's translation of 1882. Those for 32 to 64 were written from what the model knows of the book, and have not been compared with it yet.
- **The pictures and sounds.** Drew the coins, in `tools/coins.py`, chose the colours behind the figure, and made the rattle, the coins landing and the note for each line.
- **The page.** Wrote the words, the HTML, the styles and the script. An image model painted the cabinet and the dust sheets, from descriptions that a language model wrote.
- **The documents.** Wrote the README, the journal and this page.

## What I did

I asked what could follow NUMERON, ASTRON and ARCANON, named the I Ching as one of them, and asked for a brief. I agreed to the name. I asked for every one to work on the Atari 2600. I threw the coins, said that it was fun, and that decided whether the words were worth writing.

I have followed the Atari 2600 scene for years and I am not an expert on this machine. The people who worked out how to program it are.

## What AI did not make

dasm, which builds the cartridge, and Stella, which plays it, were made by other people. So was [6502.ts](https://github.com/6502ts/6502.ts), by Christian Speckner and contributors, the emulator in the page. The fonts are Limelight, by Eben Sorkin, and Alegreya Sans, by Juan Pablo del Peral. James Legge's translation of 1882 is out of copyright, and Wikisource has part of it. The I Ching is thousands of years old and the work of many hands. The three coins and the yarrow stalks are old ways of asking it. Atar-I Ching, in Antic magazine in August 1989, did it on the Atari home computers. The brief lists where the facts came from.

## How the work is checked

- I play each of these games in Stella, in the browser, and from a Harmony cartridge on a real Atari 2600, early in the build and again when it is finished. This one is at the start. I plan to try it on an UnoCart and a Wi-Fi cartridge too.
- I check the work by playing it. I do not review the code line by line; the automated checks below do that job.
- `tests/test_fair.py` works out whether the 18 coins of a figure depend on each other, in 20,000 games with different waits between throws.
- `tests/test_words.py` compares the shapes of the 64 figures with the ones in Unicode, and checks that every page of words fits.
- `tests/test_game.py` plays 77 readings in an emulator, with the joystick. Every figure comes up, every page is compared with the words file, and every frame is 262 lines, which is what a television expects.
- The page was opened by a program at four screen sizes. It threw a whole figure on each, with the mouse and with the keyboard, and looked for errors.

Mistakes may remain. If you find one, please [open an issue](https://github.com/retroverse-studios/hexon-2600/issues) or send a pull request.

## The project history

Commits that a model helped with carry a `Co-Authored-By` line. So far that is all of them.
