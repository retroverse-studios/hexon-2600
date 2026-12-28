# HEXON for the Atari 2600: brief

Written 2026-12-26. Michael agreed to the name. Everything marked *proposed* is open. "The big one" is a web version, which would come later in a project of its own, `hexon`.

## What it is

Think of a question. Throw three coins six times. Each throw makes a line, solid or broken, and six lines make one of 64 figures. Some lines are about to change, and changing them makes a second figure. So a reading has two halves: how things are, and what they are turning into.

## What is real

- The I Ching is a very old Chinese book, and people still use it. It should be treated as a living tradition and not as a joke. The readers can joke about you; they do not joke about the book.
- The coins are fair. A line changes one time in four, so a throw has 1.5 changing lines on average, and none at all about 18 times in 100.
- The older way, with yarrow stalks, gives different odds: a broken line changes 1 time in 16, and a solid one 3 in 16. *Proposed:* an option for stalks, with the odds shown. Few programs explain this.

## On the Atari, *proposed*

- **The coins.** Hold fire to shake them and let go to throw. They spin, land and make a line, from the bottom up, with a sound for each.
- **The figure.** Six wide bars down the screen. A solid or broken bar is what the console draws most easily.
- **The picture.** A figure is two halves of three lines, and each half has an image: heaven, earth, thunder, water, mountain, wind, fire, lake. Draw eight skies and eight grounds, and the two together make 64 landscapes: fire over the lake, thunder under the mountain.
- **The change.** The changing lines flash, and then the figure turns into the second one while you watch.
- **The words.** Two lines for each figure as it is now, two for what it becomes, and two for each changing line: 512 readings. ARCANON holds 780.
- **The phone.** The link is six digits, each from 6 to 9.
- Size: a guess of 32K to 64K, not measured.

## Built since, 2026-12-26

- The words: a name, how things are, what they are turning into, and six lines for each figure, two lines of the screen each. 512 readings, and three sets of them since Michael asked if they could be warmer, funnier or more serious: 1,536, in `words/`.
- A landscape for each figure, where the coins fly: eight skies and eight grounds, in `tools/scenes.py`.
- A title screen, where the words are chosen, and a manual that explains the book and the changing lines.
- The phone. The link is seven digits: the six lines, and whose words.
- It is a 128K cartridge now, on the lab kit. 56 of its 64 slices are used.
- The box, the labels and the trailer. **Built.**
- A page about how it works, behind down on the title, the same in every Fortune Machine, with a QR code behind it for the manual. **Built,** 2026-12-28.
- A booklet of the 64 landscapes and all their words, with how to throw real coins. **Built,** 2026-12-27.
- Next, *proposed*: the stalks. The words of figures 32 to 64 have been compared with Legge, and three lines changed.

## The big one, *proposed*

A painting for each of the 64, in the way of ink on paper. A page for each figure with its name in Chinese, its two halves and what each line says. Enter coins you threw yourself. The stalks done slowly, all eighteen divisions, for somebody with ten minutes.

## Sources and care

- James Legge's translation of 1882 is out of copyright and good for checking. The well-known Wilhelm and Baynes one is probably still in copyright: do not copy from it.
- Names of the figures differ between translators. Give the number and the Chinese name beside ours.
- A BASIC program, Atar-I Ching, was in Antic magazine in August 1989, for the Atari home computers. Credit it as earlier work. No 2600 version turned up in two searches; look on AtariAge too. The README lists the other early programs.
- A quick search found no I Ching program called Hexon. There is a Hexora. In biology a hexon is part of a virus's shell.

## First step

**Built, 2026-12-26.** Michael found it fun, so the words were next.

One screen: throw the coins, build the figure, watch it change. No words yet. If that is good to do ten times, the rest is worth making.

## Where the facts came from

Found by searching on 2026-12-26, mostly in secondary pages. Check again at the source before any of it goes on a public page or into the cartridge.

- Coins and stalks: [Wikipedia, I Ching divination](https://en.wikipedia.org/wiki/I_Ching_divination). Legge, 1882: [sacred-texts](https://www.sacred-texts.com/ich/ictp.htm). Atar-I Ching: [Antic, August 1989](https://www.atarimagazines.com/v8n4/atariching.php).
