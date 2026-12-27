# 1.1 · Guess the Next Letter

- **Second version, recorded and animated.** It replaces the first film (14:36), which was written in our old, clipped style. The narration below is exactly what is spoken. *Italics* describe the picture. **[pause]** means real silence. Section numbers are the scene numbers in [`scenes/`](scenes).
- Numbers marked "ours" come from [`data/`](data), made by the scripts in [`experiments/`](experiments): letter counts from one novel, no network trained. Everything else is sourced in [`FACTS.md`](FACTS.md). Invented pictures carry the tag "illustration" on screen.

**The thread.** THE BUT, and a closed tile. You take the L in your stride, and a machine that has read a detective novel is thunderstruck. The video finds out why, and it turns out that a butler had been telling it the story.

**Objects that run through the video, and through the series**

- **The tiles.** Seventeen rounded tiles, THE BUTLER DID IT. Its three spaces are tiles too.
- **The beads.** A hundred white points of light, shared out over 27 columns (A to Z, then ␣ for the space). A column of beads is a probability.
- **The bricks.** Surprise is a stack of gold bricks, one brick per bit. The last one may be cut.
- **The tower.** The fourteen bricks under the L. It opens the video, and sections 9 to 11 explain it.
- **The branch.** The counts for our sentence as one gold limb that thins to a thread and stops.
- **The stone and the red.** Grey stone is the floor. Hatched red is only ever the avoidable part of the surprise.
- **The pills.** The numbers of a neural network. 1.2 carries on with them.

---

## 1 · The butler

*Seventeen tiles, the first seven open: THE␣BUT. The camera rests on the T and the closed tile after it.*

Behind these tiles there's a sentence, and I've turned over the first few for you. So far it says "the but", so what do you think the next letter is?

*Under the closed tile three endings: TER, TON, CHER.* **[pause, about two seconds]**

*It flips: L. The endings fall away, and the last tiles turn over in one quick wave.*

It's an L. And now you may well have the rest of it too. The butler did it.

*The Moonstone, Wilkie Collins, 1868, with a gem on the cover. Its own lines slide past behind it. Then gold bricks begin to hang from the tiles, letter by letter. Tag: "ours".*

I gave the same sentence to a machine that has read most of a detective novel. The gold bricks show how surprised it was by each letter, and I'll explain in a moment what one brick is. Now watch the L.

*The bricks under the L keep falling and the camera has to follow them down.* **[pause]**

*"1 chance in 20,000", then the whole sentence with its one tower.*

It gave that letter about one chance in twenty thousand. How can something that has read nearly a whole mystery be so astonished by a butler?

*The camera pulls far back. The row is one line in a wall of text that lights up piece by piece. Title.*

I want to start this series with that question, because the systems that write essays and computer programs today began by playing this same game, with pieces of words instead of letters.

## 2 · A hundred beads

*THE BUT and the closed tile. Words come to mind, and turn into a hundred points of light above 27 columns. They pour down: forty on T, twenty-five on L, twenty on C, twelve on the space. Tag: "illustration".*

First we need a fair way to keep score, so let's go back to the moment before the L. Imagine I give you a hundred beads, and you share them out over everything that could come next. Perhaps you'd put a big pile on T, for butter and button, some on L and C, and a few on the space, in case the word was just "but".

*A frame closes round the beads: "probability distribution". A box, "language model", sits between tiles and beads. Other texts go in, TH and A STORMY NIGH, and the beads rush to new places.*

A spread of belief like that is called a probability distribution, and a language model is a machine that takes in some text and hands one back.

*The tile flips. L. Everything but the beads on L goes dark, and beside them stands an empty stack with a question mark.*

Then the tile turns over, and all that matters is how many beads you had on the right letter. So how surprised should you be?

## 3 · Surprise

*A coin spins and lands. A white bar is cut in half and a gold brick drops below it. Two coins, a quarter, two bricks. Three coins, an eighth, three bricks. "1 brick = 1 bit".*

A coin gives us a good ruler. If I flip one and you call it, you had one chance in two, so let that be one brick of surprise. Calling two flips in a row has a chance of one in four, so that's two bricks, and three in a row is one in eight, so three. Every time the chance is cut in half you get another brick, and each brick is called a bit.

*A square of a hundred beads, halved until one is left, with a brick for each halving: 6.6 bits. Beside it the machine's 14.3.*

Now suppose you'd put just one of your hundred beads on that L. To get from a hundred down to one, you have to cut it in half almost seven times, so you'd pay almost seven bricks. Our machine paid more than fourteen, so even a single bead would have cost you less than half as much.

*The machine's bricks stand on THE BUTLER DID IT and level out: 2.5 bits per letter. "average surprise", then "the loss", small: "in full: cross-entropy loss" and "surprise = log₂(1/p)".*

If you average the bricks over all the letters of a text, you get one number for how well somebody plays, where lower is better. That's the average surprise, and you'll meet it all through this series under another name, the loss.

## 4 · A machine that counts

*The book opens into lines of print that shrink to one bar. The last tenth breaks off and gets a lock.*

Now let's build that machine. We'll give it The Moonstone, a detective story by Wilkie Collins from 1868, and we'll hold back the last tenth, which is where the mystery gets solved.

*Real lines from the book slide past a window with TH in the middle of each. The letter after it drops into a tally, and the tallies shrink to a hundred beads: 64 on E.*

All it does with the rest is count. Suppose it has just seen a T and an H. It finds that pair in the book more than twenty-one thousand times, and keeps a tally of which letter came next. Shrink the tallies to a hundred beads, and sixty-four of them land on the E.

*A gold frame opens over the tiles from one letter to five.*

The one thing you and I choose is how many letters it can look back at, which I'll call its memory.

## 5 · It writes

*TH and a closed tile. One bead lifts off and becomes the next letter. The frame steps along.*

Once it can guess, it can also write. Pick one of the beads at random, write down its letter, and let it guess again with that letter added to the text.

*Lines type themselves one below the other, for memory 0, 2 and 3. Tag: "ours: excerpts from one draw per memory". SUDDENTER and DOUBLIGENT in gold.*

With no memory, it only knows which letters are common. With two letters you could nearly read it aloud, and with three it starts inventing words, like "suddenter" and "doubligent", which aren't anywhere in the book.

*A lamp on the 5 and a waiting cursor.*

So what do you think five letters will do?

**[pause, about three seconds]**

*Memory 5: TO OCCURRED TO ALLOW ME THAT MR FRANKLIN. Then all the lines together, from noise to almost English.*

Now nearly every word is a real one, and a character from the novel has wandered in. It still makes no sense, but nobody ever told this thing what a word is.

## 6 · The score

*The locked tenth opens. Stacks for "blind", 0, 1, 2, 3 and 5: 4.75, 4.06, 3.28, 2.62, 2.10, 1.79, each lower than the last. Then empty outlines that go on towards zero, with a question mark.*

Next, we let it guess its way through the pages we held back. A player that has read nothing is choosing blindly among twenty-seven, the letters and the space, and pays four and three quarter bits for each one. With five letters of memory, our machine pays about one point eight, which is as if it were always hesitating between three or four. That number of choices is called its perplexity.

## 7 · The floor

*A cloth bag. Eight wooden letters drop in. White bars fill the dashed bars of the bag exactly. Letters are drawn, each with its bricks, and the bricks level out into a slab of grey stone: 1.75. Tag: "illustration".*

Is that any good? You might expect a perfect player to pay nothing at all, so let's look at a tiny world where we know everything. Here's a bag with four T's, two S's, an L and an N, and one of them, drawn at random, comes next. You've looked inside, so your beads match the bag exactly, and nobody can play this better. But each draw still costs you something, one bit for a T, two for an S and three for either of the others, which comes to one and three quarters on average. The surprise is in the bag.

*On the stone: "the floor", smaller "entropy". The white bars swap, most on N, and a red hatched layer grows on the stone: "how wrong you are", smaller "KL divergence". The bars slide back and the red melts. The stone doesn't move.*

That's the floor, and its proper name is entropy. If you'd expected mostly N's instead, the same draws would cost you more than two and a half, and that extra red layer comes from being wrong. Learning can melt the red, but it can't touch the stone.

## 8 · Shannon's game

*A huge tied bag, "English". Then Shannon's 1951 paper and a reader with a row of closed tiles.*

For English, nobody can open the bag and count. So in 1951 Claude Shannon, the founder of information theory, used people instead.

*His real test passage opens tile by tile, with the number of guesses under each letter. The ones light up in gold. "79 of 102 right on the first guess".*

He had a reader guess a hidden text letter by letter, much as you did just now, and out of a hundred and two letters, seventy-nine were right on the first guess.

*A ruler in bits per letter with a band from 0.6 to 1.3, "people". A coin lands above it. Our machine stands at 1.79. Caption: "different texts, so compare loosely".*

From games like that he estimated that English holds between zero point six and one point three bits per letter, or roughly one coin flip for each. Our machine pays one point eight, so there should be plenty left to learn.

## 9 · More memory

*The tower again. The gold frame covers five tiles, E␣BUT, and the TH to its left goes dark.*

So where is it losing those bits? Let's go back to its worst moment. You could see "the but", but the machine only sees five letters, so for it the text starts with the E, which could be the end of any word at all.

*All 105 places in the book with an E, a space and BUT run past, the next letter in gold. The beads fall: 97 on the space, 2 on C, 1 on T. The L column stays empty.*

It has met those five letters a hundred and five times, and in all but three of them a space came next, so as far as it could tell, the word was "but", and it was finished.

*The frame opens from five letters to ten. A curve of surprise against memory, 0 to 5, falling, and two dashed futures.*

The obvious cure is to let it look further back, so let's double its memory, from five letters to ten. How far down does the average go?

**[pause, about two and a half seconds]**

*The real curve turns and climbs to 2.24. Caption: "a cleverer patch would soften the climb". The L: 14.3 → 18.2 bricks.*

It goes up, to more than two bits, and the L now costs eighteen bricks instead of fourteen.

*A second curve, in white, for the pages it has read. It keeps falling, through the band for people, to 0.49.*

And yet on the pages it has already read, the same machine pays less than half a bit per letter, which beats anything Shannon estimated for people. How can it play like a genius on one part of the book and fall apart on the next?

## 10 · The branch

*A thick gold limb fills the frame: everything it has read. All widths are real counts. The camera flies along it: T 27,713, THE␣ 10,599, thinner and thinner.*

Let's follow our sentence through its tallies. Of all the words the machine has read, nearly twenty-eight thousand begin with a T, and more than ten thousand are the word "the", so there's plenty to count.

*B 510, U 27, now a thread. T 3: BUTCHER, BUTCHERS, BUTTON. The camera moves on past the end of the thread, into the dark. The L, faint and alone.*

Add a B, and five hundred and ten of those are left. Add a U and it's twenty-seven, and with a T it's three, two about butchers and one about a button. And now we need an L.

**[pause, two full seconds, no music]**

*"0". Then a column with no beads, and a stack that grows out of the top of the frame and doesn't end.*

There isn't one. A machine that trusts only its counts would have no beads there at all, and its tower would never end.

*The frame shrinks from five letters to four. All 550 places where a word begins with BUT appear as small squares, and one of them lights up: L.*

So when the counts run thin, our machine leans on its shorter memories, and asks what has ever followed a space and the letters B, U, T. In everything it has read, there's an L there exactly once.

## 11 · The one butler

*The page. One line is marked, and the word "butler" swells. "Gabriel Betteredge, the narrator".*

It's a man called Gabriel Betteredge, talking about himself. "Being butler in my lady's establishment, as well as steward." And he isn't somebody we meet in passing. He's the narrator.

**[pause]**

*The whole of what the machine has read, as columns of print. Nearly half of it turns gold: "told by the butler". The L under it flips and wobbles.*

Nearly half of everything our machine has read was told by him, so it had been listening to a butler for eighty thousand words, and it still didn't see one coming.

*One speck near the start. From there, light runs over every page that follows.*

If you read that line, it changes every page that follows, because from then on you know who's talking.

*The pages go. The speck becomes one tally mark. A tower of 14 bricks, and beside it a dashed one of 28.*

To the machine it's one more tally, and that single tally is what kept the tower at fourteen. Without it, there would have been twenty-eight.

## 12 · Reciting

*A hundred ten-letter strings: 76 light up as occurring only once. The frame slides along a copied sentence, SEEMED TO SMILE AT ME IT SEEMED. A second hundred, from new pages: 48 go dark. Then 0.49 against 2.24 bits: "on which text?"*

And now you can also see what went wrong with ten letters. Most ten-letter strings in the book occur there only once, so on the pages it knows there's usually just one way to go on, and it's reciting rather than guessing. On new pages, almost half the time, it's looking at something it has never seen. So whenever someone shows you a low loss, ask on which text.

*The novel shrinks. The paper's title page, 2,000,000,000,000 words, then a hundred lamps, and 44 go out. Caption: "very rare words were left out of the tables". Citation: Brants et al. 2007.*

You might say that one novel is far too little to read, but in 2007, a team at Google counted phrases in two trillion words from the web, and of the five-word phrases in some new text, forty-four out of every hundred still weren't in their tables.

*BUT, 569 times. E BUT, 105. THE BUT, 3. ALL LOOKED AT THE BUT: never seen.*

The longer the stretch, the more certain you can be that it's new, and about something new, a machine that counts has nothing to say.

## 13 · The diamond

*A butler, and what you know about butlers. Then THE DIAMOND WAS STOLEN BY and a closed tile, under five figures with a question mark over each. Tag: "illustration".*

You weren't looking anything up when you played. You know what a butler is, and that kind of knowledge can take you a long way. In the pages we held back, we learn who stole the diamond, so suppose somebody finally says "the diamond was stolen by", and the next tile is still closed.

**[pause, about two seconds]**

*Pages of the book. Threads of light run from marked lines all over them into the one dark tile.*

To put your beads on the right name, you'd have to follow the whole story, who was where, who lied, and who had something to hide.

*Left a table of tallies, "reciting". Right a web of people, "following the plot". "today's models?": a light drifts between the two and never settles.*

People like to say that a chatbot is only autocomplete, and that is the game. But you can play it by reciting or by following the plot, and how much of each goes on inside today's models is one of the big questions of this series.

## 14 · Millions of numbers

*A box with a question mark, then with a list of tallies, which drops out. Numbers fill it, row upon row, in the pills that 1.2 uses, and some of them turn up or down. "neural network".*

First we need a player with something sensible to say about a sentence it's never seen. So instead of a list of everything it has read, let's take a machine whose guesses come from millions of numbers, each of which can be turned up or down. It's called a neural network.

*The beads land all over the place. The tile flips: L, 6.6 bits. Some of the numbers light up, try one way, then the other.*

At first the numbers are random, so it plays terribly, and the L is a nasty surprise to this one too. So some of those numbers ought to change. But which ones, and in which direction?

*End card: "Next: Passing the Blame".*

---

## For the video description

- **The two formulas:** the surprise of one letter is log₂(1/p), where p is the chance you gave it. And average surprise (cross-entropy loss) = the floor (entropy) + how wrong you are (KL divergence).
- **For statisticians:** minimising average surprise is maximum likelihood. Perplexity is two to the power of the average surprise in bits.
- **Predict it:** a player spreads its beads evenly over eight letters. What does every letter cost it, and what's its perplexity?
- **Try it:** take a public-domain novel, count which letter follows every two letters, and let it write. Then measure its bits per letter on pages it hasn't read, and compare with Shannon's estimate of roughly one. Our code is in the repository.
- **Fine print:** More memory lowers the floor on average, not for every single letter. The best memory for one novel is five letters; with more text or a cleverer patch it moves further out. Google's tables left out words seen fewer than 200 times, so some of the missing phrases may have been in the web text.
- **Left out here:** a better guesser also makes a smaller file. `experiments/squeeze.py` packs the held-out tenth of the novel from 103 to 23 kilobytes with the five-letter machine.
- **Read a page:** page 7 of Shannon's 1948 paper, where the lines of text go from noise to almost English.
- **Papers:** Shannon 1948, *A Mathematical Theory of Communication* · Shannon 1951, *Prediction and Entropy of Printed English* · Brants et al. 2007, [*Large Language Models in Machine Translation*](https://aclanthology.org/D07-1090/)
- **Text:** Wilkie Collins, *The Moonstone* (1868), [Project Gutenberg eBook 155](https://www.gutenberg.org/ebooks/155)

## Notes for the recording

- Voice: Voxtral `gb_jane_neutral`. The files the voice reads are `scenes/s*.txt`, one line per breath.
- Words to listen to: "suddenter", "doubligent", "Betteredge", "steward", single letters ("B, U, T").
