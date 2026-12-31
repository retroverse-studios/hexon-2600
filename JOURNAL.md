# HEXON: the journal

**The question, 2026-12-26.** NUMERON, ASTRON and ARCANON were made, and Michael asked what else could join them: runes, the I Ching, oracle cards, Lenormand? Tea leaves and palms he ruled out himself, because each one has to work on the 2600. The I Ching was put first: six lines, solid or broken, are about the easiest thing the console can draw, and throwing coins is not like drawing cards.

**The brief.** Michael asked for a page on each of five. A quick search found no I Ching program called Hexon. He agreed to the name the same day, and asked for each to have a project of its own, public from the start.

**The first screen.** Built the same day, in 4K. Hold fire to shake, let go to throw, and a bar is laid. Michael had liked colour in rows from the start of this series, so when the sixth line is down the sky and ground behind the figure take colours from its two halves.

Two mistakes on the way. The frame in which the coins leave the hand stirred the random numbers four times, which took too long, and the picture jumped. One stir has bits enough for all three coins. And a timer set to end close to the end of a line sometimes ended after it, so a frame was a line short or long now and then. It was moved to the middle of a line.

**A page.** Made the same day, from the painting of its cabinet in the arcade. The coins can be thrown in it, with a button for a thumb or a mouse and Space on a keyboard.

**The words.** Michael threw the coins on the page and said it was fun, so the 64 figures got their names and readings the same day. The figure and its colours stay on the screen, and the words come under it, a page at a time. The line being read about glows and the others go dim.

They are our own words for the sense of the old book. A web copy of Legge's translation had figures 1 to 31 and no more, and two other sites do not allow programs to read them, so 32 to 64 still have to be compared with the book. A few first tries made fun of the book and not of the reader, and were taken out. So were those that said what will happen.

Two lines of 24 small letters is not much room. 158 lines were too long the first time. An M and a W take the space of two letters.

The first screen was a 4K cartridge. The words alone are 27K, so HEXON moved to the lab kit that the other three use, and the coins and bars were redrawn a little smaller to leave room for the words.

**Landscapes, a title, three sets of words and a phone.** Michael asked what the I Ching is, why the lines change later, and how you know which ones. The answer went into the manual, because he will not be the only one to ask.

He agreed to a landscape for each figure, a title screen and the code for a phone. He also asked if the words could be a setting: warmer, funnier or more serious. So there are three sets now. The first set had a few jokes in it. They came out, and it became the serious one. Two more sets of 512 were written, and left and right change the words of any page while you read it.

The landscapes came out better than expected. Eight skies and eight grounds are drawn once each, and the console puts them together. Figure 35 is called The rising sun, and there it is over a field, without anybody planning it. The first try at flames looked like a city at night.

When the lines change, the new landscape is painted over the old one from the top down. That is only because the console cannot copy it all at once, and it looks as if it were meant.

The words take most of the cartridge, so it grew from 64K to 128K.

**The second half, checked.** Michael found a full copy of Legge's translation of 1882. The serious words for figures 32 to 64 had been written without one, so each line was put beside his. Three changed. The most useful one was in figure 63, where Legge has rags kept ready for a leaking boat. Ours had fine clothes turning to rags, which is how a later and better known translation tells it, and that one may still be in copyright. The other two are a gourd that was a melon, and a heart that now glows.

**Credits.** Michael asked if the text and the earlier programs were acknowledged. Only in part, so the README, the manual and the front page name them now. The search turned up a program for the Apple in a 1983 magazine article by Michael Crichton.

**On to the big one (2026-12-26).** Michael wanted people to be able to stay with the Atari reading or take the same one to the full version. The reading page has a button for it now, See the full reading, and nothing has to be typed twice. HEXON already had a plain link for this, and it is a button now, as on the other three.

**Privacy first (2026-12-27).** Michael asked for this to be said clearly: private, and share it if you want to. The reading page, the front page and the manual now say that no server gets the reading, and why. The reading page has a button to copy the link.

**A box and labels, 2026-12-27.** Michael asked for box art, a label and a trailer, as the other three machines have. The first idea for the box was three coins in the air. The image model made them into red plates, cannonballs and a pile of change. Then it was asked for a dragon, because the book's first figure is about one, and the dragons were good. Twelve were painted. Several had a claw or a second head at the end of the tail. The one on the box has not.

- ARCANON's box has a column of cards down the side. This one has a figure, the last of the 64, in the colours of the cartridge's own screen.
- The trailer's three lines are three landscapes: thunder under a mountain, fire above a lake, and a dragon in heaven. All three turn up on the cartridge, and one becomes the next.

**A booklet, 2026-12-27.** Michael asked if the landscapes and their meanings could be a book to download. The cartridge shows one figure at a time, and somebody could play for a year and miss a few. The booklet has a page for each, with its landscape, its six lines on the right colours, and all three sets of words side by side. That is the first place where you can see the three together. It also has a chart for finding a figure from its two halves, so it works with coins and no Atari at all. It is made from the cartridge's own files, so it cannot disagree with it.

**How it works, 2026-12-28.** Michael asked for a short page on how it works in every Fortune Machine, all alike, with a colour for each part. ESPERON had it first. Down on the title opens it: what you do in yellow, what it does in blue, what it is for in green.

- The cartridge only ever said which button to press. It never said what the machine was doing, or what to do with the answer.
- The line under the bars takes turns: FIRE TO BEGIN, and DOWN: HOW IT WORKS.
- The page where HEXON plays in a browser had buttons for left, up and right, and none for down. It has one now. On a phone the buttons were also below the instructions, out of sight of the game, and they are straight under the picture now.
- **The manual, on your phone.** Michael asked if the page could have a code for the manual, for somebody at an emulator with a phone beside them. Down again draws it. The address never changes, so the finished squares are in the cartridge and the console works nothing out.

**White tells, yellow does, 2026-12-28.** Michael asked if the two lines of words could follow a standard: white for information, yellow for the stick and fire. There was none. So all five Fortune Machines have one rule now, in `tools/ink.py`, and one test for it.

- Both lines were always one colour, because the lab kit draws them together. HEXON has its own loop for them now, borrowed from ESPERON's page of words, and it changes colour in the blank row between.
- WARM, FUNNY and SERIOUS on the title were in the colour of those words. They are choices, so they are yellow. The words themselves keep their colours.

**2026-12-30, for fun.** Michael wanted to be sure that people know these are for fun. The manual and the web pages said so, and the cartridge did not. He asked for it to be done the same way in all seven. Under WHAT IT IS FOR, the page behind DOWN said "AN OLD BOOK DESCRIBES IT. DOES IT HELP YOU THINK?" It starts with FUN. IT IS NOT SCIENCE. now. The web page has a part called "What this is", in the same words as the others, where it had one line at the foot.

**A link to the book, 2026-12-31.** Michael asked whether the books for beginners were with the cartridges, the bigger web versions, or both. This one was only with the bigger HEXON, so the cartridge's page links to it now.
