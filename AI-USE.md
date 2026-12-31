# How AI was used

HEXON is made with the help of generative AI models. This page says what they did, what I did, and how the work is checked. It covers the work up to 2026-12-28: a brief, a cartridge that plays from beginning to end, a manual, a page to play it on, a box, labels, a trailer and a booklet.

## What generative AI models did

- **The brief.** Looked up the history, suggested the name and how it could work on the console, and wrote [`BRIEF.md`](BRIEF.md).
- **The program.** Wrote the 6502 assembly in `src/`, with its random numbers and its QR code taken from ARCANON, the lab kit it is built on, and the tests in `tests/`.
- **The words.** Chose a name for each of the 64 figures and wrote 512 short readings in each of three manners, warm, funny and serious. The serious ones keep closest to the old book. Those for figures 1 to 31 were written beside notes made from James Legge's translation of 1882. Those for 32 to 64 were written from what the model knows of the book, and then compared line by line with a full copy of Legge that I supplied. Three lines were changed. The warm and funny ones were written from the serious ones.
- **The pictures and sounds.** Drew the coins, in `tools/coins.py`, and the eight skies, eight grounds and title, in `tools/scenes.py`, chose the colours behind the figure, and made the rattle, the coins landing and the note for each line.
- **The pages.** Wrote the words, the HTML, the styles and the scripts, the page that a phone opens among them. An image model painted the cabinet and the dust sheets, from descriptions that a language model wrote.
- **The box, the labels and the trailer.** An image model painted the dragon on the box and the three scenes in the trailer. [The art page](art/README.md) has the words it was given. A program sets all the lettering. The trailer's music and voice come from generative AI models too, and its game footage is recorded from the cartridge.
- **The booklet.** Wrote its opening pages and the program that lays it out. The landscapes and readings in it are the cartridge's.
- **The documents.** Wrote the manual, the README, the journal and this page. The history in the manual was checked against two Wikipedia pages.

## What I did

I asked what could follow NUMERON, ASTRON and ARCANON, named the I Ching as one of them, and asked for a brief. I agreed to the name. I asked for every one to work on the Atari 2600. I threw the coins, said that it was fun, and that decided whether the words were worth writing. I agreed to a landscape for each figure, a title screen and the code for a phone. I asked what the I Ching is and why its lines change, and wanted the answer in the manual. I also asked whether the words could be warmer, funnier or more serious, and that is why there are three sets. I asked for a book of the landscapes and their meanings that people could download. I asked for a page about how it works in every Fortune Machine, the same in each, with a colour for each part, and for a code there that opens the manual on a phone. I asked for white words that tell you something and yellow ones for the stick and fire, the same on all five machines.

I have followed the Atari 2600 scene for years and I am not an expert on this machine. The people who worked out how to program it are.

## The song

*Three Coins, Six Times*, the song on the game's page, is not in the cartridge. Generative AI models wrote its words, from the cartridge's manual and README, and made its music and singing. Michael Borck picked it by ear from three takes. [How the song was made](https://third-voice.retroverse.studio/making-of.html) is told in the Third Voice project, which keeps a song for each game.

## What AI did not make

dasm, which builds the cartridge, and Stella, which plays it, were made by other people. So was [6502.ts](https://github.com/6502ts/6502.ts), by Christian Speckner and contributors, the emulator in the page. The fonts are Limelight, by Eben Sorkin, and Alegreya Sans, by Juan Pablo del Peral. James Legge's translation of 1882 is out of copyright, and Wikisource has part of it. The I Ching is thousands of years old and the work of many hands. The three coins and the yarrow stalks are old ways of asking it. Other people wrote I Ching programs long before this one, and [the manual](MANUAL.md#earlier-work) lists the ones we found. The brief lists where the facts came from.

## How the work is checked

- I play each of these games in Stella, in the browser, and from a Harmony cartridge on a real Atari 2600, early in the build and again when it is finished. This one is at the start. I plan to try it on an UnoCart and a Wi-Fi cartridge too.
- I check the work by playing it. I do not review the code line by line; the automated checks below do that job.
- `tests/test_fair.py` works out whether the 18 coins of a figure depend on each other, in 20,000 games with different waits between throws.
- `tests/test_words.py` compares the shapes of the 64 figures with the ones in Unicode, and checks that every page of words fits.
- `tests/test_game.py` plays 72 readings in an emulator, with the joystick. Every figure comes up. Every page is compared with the words, in all three manners, and every landscape and QR code with what it should be. Every frame is 262 lines, which is what a television expects.
- `tests/test_report.mjs` compares the page that a phone opens with the cartridge's words, for 3,000 readings.
- `tools/booklet.py` stops if any of a figure's words are missing from its page of the booklet.
- Two code readers read the QR code from a picture of the screen. The pages were opened by a program at phone and desktop sizes, which played a whole reading and looked for errors.
- `tests/test_ink.py` presses buttons at random, reads the small words off the screen, and checks the colour of each line against one rule. The same test is on all five machines.
- `tests/test_how.py` goes to the page about how it works and back 18 times, and compares it with its words, dot by dot and colour by colour. It compares the code for the manual square by square, and a program that reads QR codes reads it.

Mistakes may remain. If you find one, please [open an issue](https://github.com/retroverse-studios/hexon-2600/issues) or send a pull request.

## The project history

Commits that a model helped with carry a `Co-Authored-By` line. So far that is all of them.
