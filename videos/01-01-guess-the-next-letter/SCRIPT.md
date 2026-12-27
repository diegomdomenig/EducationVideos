# 1.1 · Guess the Next Letter

- **New version, draft 1, before the audit.** It replaces the first film (14:36), which was written in our old, clipped style. Narration is plain text. *Italics* describe the picture. **[pause]** means real silence. Until the new voice is recorded, the files in [`scenes/`](scenes) still belong to the old version.
- Numbers marked "ours" come from [`data/`](data), made by the scripts in [`experiments/`](experiments): letter counts from one novel, no network trained. Everything else is sourced in [`FACTS.md`](FACTS.md). Invented pictures carry the tag "illustration" on screen.

**The thread.** You and a counting machine play the same sentence. You take the L of BUTLER in your stride, and the machine is thunderstruck. The video finds out why.

**Objects that run through the video, and through the series**

- **The tiles.** Seventeen rounded tiles hiding one sentence, THE BUTLER DID IT. Its three spaces are tiles too.
- **The beads.** A hundred white points of light, shared out over 27 columns (A to Z, then ␣ for the space). A column of beads is a probability. Where only a few letters matter they become solid white bars.
- **The bricks.** Surprise is a stack of gold bricks, one brick per bit. Partial bricks are allowed. Yours stand on top of the tiles, the machine's hang below them.
- **The tower.** The fourteen bricks under the L. It opens the video, and sections 5 and 6 explain it.
- **The branch.** The counts for our sentence as one gold limb that thins to a thread and stops. This is the shot to remember.
- **The stone and the red.** Grey stone is the floor. Hatched red is only ever the avoidable part of the surprise.

---

## 1 · The butler

*Within half a second: a row of seventeen dark tiles, softly lit from behind. The camera moves in on the first one.*

Behind these tiles there's a sentence, and I'd like you to guess it one letter at a time. What do you think the first one is?

**[pause]**

*T flips, then H, E and the space. Low stacks of gold bricks drop onto them. Tag: "illustration: your surprise".*

It's a T, and then an H, an E and a space, because spaces count as well. The gold shows how surprised you might have been, which so far isn't much, but now a new word starts, and that's a lot harder to call.

**[pause]**

*B flips, and its stack shoots up past four bricks. U, T. Under the open tile hang three faint endings: BUT-TER, BUT-TON, BUT-CHER.*

It's a B, and after that a U and a T, so would you say it's butter, or button, or perhaps butcher? Make up your mind before I turn the next one.

**[pause]**

*L flips. The three endings fall away.*

It's an L.

**[pause]**

*The last nine tiles flip in one quick wave. Their gold hardly leaves the row.*

And now I suspect you can do the rest without me. The butler did it. Once you'd seen that L, the other nine tiles told you almost nothing new, at least if you know the old joke about murder mysteries.

*The tiles stay. Along their lower edge a second row of bricks begins to grow downwards, letter by letter: "a machine that counts". Tag: "ours: counts from The Moonstone". It pauses at the T of BUT.*

Now here's the same sentence, played by a machine that has read most of a detective novel, nearly a million letters. Its surprise hangs below the tiles, and for the first seven letters it keeps up with you quite well, until it comes to the L.

*Brick after brick falls from the L, and the camera has to chase the tower down into the dark. Fourteen, and a bit. "1 in 20,000".* **[pause, two seconds, only the sound of the bricks]**

The machine had given that letter a chance of about one in twenty thousand. How can something that has read almost an entire mystery be so astonished by a butler?

*The camera pulls far back. The row is one line in a wall of text that lights up piece by piece. Title.*

I'd like to get to the bottom of that, because the systems that write essays and computer programs today started out by playing this same game, with pieces of words instead of letters. They had to get past whatever defeats our little machine, and that's where this series begins.

## 2 · A hundred beads

*THE BUT and a closed tile. A hundred points of light gather in a loose cloud above 27 columns.*

First we need a fair way to keep score, so let's go back to the moment before the L. You had several answers in mind, some stronger than others, so imagine I give you a hundred beads to share out over everything that could come next.

*They pour down: forty on T, twenty-five on L, twenty on C, twelve on the space, three scattered. Tag: "illustration". A frame closes round them: "probability distribution". Then the frame becomes the output of a box, "language model", with the tiles going in. The text changes to ONCE UPON A TIM, and the beads rush to E.*

Perhaps you'd put a big pile on T, for butter and button, some on L and C, and a few on the space in case the word was just "but". A spread of belief like that is called a probability distribution, and a language model is a machine that takes in some text and hands one back.

*The tile flips. L. One player has a single bead there, another has twenty-five. Everything but those beads goes dark.*

Then the tile turns over, and all that matters is how many beads you had on the right letter. How surprised should you be?

*A coin spins and lands. A white bar is cut in half, and a gold brick drops beside it. Two coins, a quarter, two bricks. Three coins, an eighth, three bricks.*

A coin gives us a good ruler. If I flip one and you call it, you had one chance in two, so let that be one brick of surprise. Calling two flips in a row has a chance of one in four, so that's two bricks, and three in a row is one in eight, so three. Every time the chance is cut in half you get another brick, and each brick is called a bit.

*Squares of a hundred beads with their stacks: 50 beads, one brick. One bead, 6.6. All hundred, none. Beside them: surprise = log₂(1/p). Then an empty square, and a stack with a question mark on top.*

With a single bead on the right letter you pay almost seven bits, and with all hundred you pay nothing, because you were certain and you were right. But what would you pay with no beads there at all? Hang on to that question, because our machine is going to run into it.

*Your skyline of gold over the seventeen tiles tips over into one ribbon, which folds into seventeen equal pieces. One stays. "average surprise", then "the loss", smaller: "in full: cross-entropy loss".*

Average the bricks over all the letters of a text, and you have one number for how well somebody plays, where lower is better. That's the average surprise, and you'll meet it all through this series under another name: the loss.

## 3 · A machine that counts

*The Moonstone, Wilkie Collins, 1868, with a diamond on the cover. Its lines in capitals run across the whole frame and shrink into one bar. The last tenth breaks off and gets a lock.*

Now let's build that machine. We'll give it The Moonstone, a detective story by Wilkie Collins from 1868, in capital letters and spaces, and we'll hold back the last tenth, which is where the mystery gets solved.

*Real lines from the book slide past a window, with TH in the middle of each. The letter after it lights up and drops into a tally. The tallies shrink to a hundred beads. 64 on E. "ours".*

All it does with the rest is count. Suppose it has just seen a T and an H. It finds that pair in the book more than twenty-one thousand times, and keeps a tally of which letter came next. Shrink the tallies to a hundred beads, and sixty-four of them land on the E.

*A gold frame slides over a row of tiles and opens from one letter to five: "memory".*

That's its guess, with no dictionary and no grammar behind it. The one thing you and I choose is how many letters it can look back at, which I'll call its memory.

*TH and a closed tile. One bead lights up, lifts off and becomes the next letter. The frame steps along, and the next letter falls in.*

And once it can guess, it can also write. Pick one of the beads at random, write down its letter, and let it guess again with that letter added to the text.

*Lines type themselves one below the other, for memory 0, 1, 2 and 3. Tag: "ours: excerpts from one draw per memory". SUDDENTER and DOUBLIGENT in gold.*

With no memory, it only knows which letters are common. With two letters you could nearly read it aloud, and with three it starts inventing words, like "suddenter" and "doubligent", which aren't anywhere in the book. So what do you think five letters will do?

**[pause, three seconds]**

*Memory 5: TO OCCURRED TO ALLOW ME THAT MR FRANKLIN. All the lines together, from noise to almost English.*

Now nearly every word is a real one, and a character from the novel has wandered in. It still makes no sense, but nobody ever told this thing what a word is. It only asks what usually follows the last five letters.

*The locked tenth opens and becomes a long row of tiles that turn over. Below, the stacks for "read nothing", 0, 1, 2, 3 and 5: 4.75, 4.06, 3.28, 2.62, 2.10, 1.79. Each step down drops with a click.*

To see how well it plays, we let it guess its way through the pages we held back. A player that has read nothing pays four and three quarter bits per letter, because it's choosing blindly among twenty-seven. Each letter of memory brings that down, and with five it pays about one point eight.

*27 thin equal bars merge into three and a half thick ones. "perplexity: 3.5".*

You can turn that back into a number of choices, called the perplexity. One bit is a choice between two equal options and two bits between four, so our machine is, in effect, always hesitating between three or four letters.

## 4 · The floor

*The falling stacks, continued as empty dashed outlines towards 0. A question mark. Then a cloth bag under THE BU and a closed tile. Eight wooden letters drop in. Tag: "illustration".*

Is that any good? You might expect a perfect player to get zero, so let's look at a tiny world where we know everything: a bag with four T's, two S's, an L and an N. One of them, drawn at random, comes next.

*Dashed bars show the bag. White bars rise and fill them exactly. Letters are drawn, each with its bricks, and the bricks level out into a slab of grey stone: 1.75.*

You've looked inside, so your beads match the bag exactly, and nobody can play this better. But each draw still costs you something, one bit for a T, two for an S and three for either of the others, which comes to one and three quarters on average. You did nothing wrong, because the surprise is in the bag.

*On the stone: "the floor", smaller "entropy". The white bars swap, most on N. The same eight draws again, and a red hatched layer grows on the stone: 2.63. "how wrong you are", smaller "KL divergence". The bars slide back and the red melts. The stone doesn't move.*

That's the floor, and its proper name is entropy. If you'd got the bag backwards and expected mostly N's, the same draws would cost you more than two and a half, and the red layer on top is there because you were wrong. Learning can melt the red, but it can't touch the stone.

*A huge tied bag, "English", with letters stirring inside. Then Shannon's 1951 paper, and his real test passage opening tile by tile, with the number of guesses under each letter. The ones light up in gold. "79 of 102 right on the first guess".*

For English, nobody can open the bag and count. So in 1951 Claude Shannon, the founder of information theory, used people instead. He had a reader play the game you've just played, and noted how many guesses each letter took. Out of a hundred and two letters, seventy-nine were right first time.

*The passage shrinks to the top. Under it a ruler in bits per letter, with a band from 0.6 to 1.3, "people", its edges wobbling. A coin lands beside it. Our machine drops onto the ruler at 1.79. Caption: "different texts, so compare loosely".*

From games like that he estimated that English holds between zero point six and one point three bits per letter, or roughly one coin flip for each. Our machine pays one point eight, so there should be plenty left to learn.

## 5 · More memory

*The two skylines from the beginning, yours above, the machine's below, and the camera sinks down the tower again. At the top of it the gold frame covers five tiles: E ␣ B U T. The TH to its left goes dark.*

Where is it losing those bits? Let's go back to its worst moment. You were looking at "the but", and you thought of butter and butchers. But the machine only sees five letters, so for it the text starts with the E, which could be the end of any word at all.

*Lines from the book flash past the frame, each with an E, a space and BUT. The beads fall: 97 on the space, 2 on C, 1 on T. "102 of 105 times". The L column stays empty.*

It has met those five letters a hundred and five times, and in all but three of them a space came next. As far as it could tell, the word was "but", and it was finished.

*The frame slides open to the left, from five letters to ten, and the T and the H light up again. The big bag "THE BU" from section 4 loses letters, and its stone sinks: "a lower floor".*

So the cure seems obvious, which is to let it look further back. As a rule, the more you can see, the fewer letters are left in the bag, and the lower the floor gets. Let's double its memory, from five letters to ten. How far down does the average go?

**[pause, three seconds]**

*A curve of surprise against memory, 0 to 5, falling. Two dashed futures. Then the real one: it turns, and climbs to 2.24. Caption: "a cleverer patch would soften the climb". Under the L, four more bricks fall off the tower: 18.2.*

It goes up, to more than two bits, and the L now costs eighteen bricks instead of fourteen.

*A second curve, in white, for the pages it has read. It keeps falling, through the band for people, to 0.49.*

And yet on the pages it has already read, the same machine pays less than half a bit per letter, which beats anything Shannon estimated for people. How can it play like a genius on one part of the book and fall apart on the next?

## 6 · The branch

*A thick gold limb fills the frame: "everything it has read, 177,675 words". Side branches for the other first letters. All widths are real counts. The camera flies along it: T 27,713, THE␣ 10,599, thinner and thinner.*

Let's follow our sentence through its tallies. This is everything the machine has read, and nearly twenty-eight thousand of those words begin with a T. The word "the" comes up more than ten thousand times, which is plenty to count from.

*B 510, U 27, now a thread. T 3: BUTCHER, BUTCHERS, BUTTON.*

Add a B, and five hundred and ten of those are left. Add a U and it's twenty-seven, and with a T it's three, two about butchers and one about a button. And now we need an L.

*The camera moves on past the end of the thread, into the dark. The L, faint and alone. "0".* **[pause, two full seconds, no music]**

*A column of beads with nothing over L. A stack of bricks grows out of the top of the frame and doesn't end.*

There isn't one, so a machine that only trusts its counts has no beads on the L at all. That's the question I asked you to hang on to. You can cut one in half for as long as you like without ever reaching zero, so the tower has no end, and one ordinary word ruins the score for good.

*The gold frame shrinks from five letters to one, and a crumb of light falls on every column. The endless tower snaps back to fourteen bricks.*

So we patched it. When the counts run thin it leans on its shorter memories, and it always keeps a crumb of belief for every letter. That one in twenty thousand was a crumb.

*A hundred ten-letter strings: 76 light up as occurring only once. The frame slides along a copied sentence, SEEMED TO SMILE AT ME IT SEEMED, with only one way on each time. A second hundred, from new pages: 48 go dark.*

Now you can see what ten letters do. Most ten-letter strings in the book occur there only once, so on the pages it knows, there's usually just one way to go on, and it has stopped guessing and started reciting. On new pages, almost half the time, it's looking at something it has never seen. So whenever someone shows you a low loss, ask on which text.

*The paper's title page, with "Large Language Models" marked. Counters run to 2,000,000,000,000 words. Then a hundred lamps, and 44 go out. Caption: "very rare words were left out". Citation: Brants et al. 2007.*

You might say that one novel is far too little to read. But in 2007, a team at Google counted phrases in two trillion words from the web, and called that a large language model. When they looked up the five-word phrases of some new text, forty-four out of every hundred weren't in their tables.

*The frame round THE BUTLER closes to five letters, and hundreds of branches crowd in. It opens to ten, and everything round it is dark.*

So that's what happened to our machine. With a short memory it can't tell where it is, and with a long one it's somewhere nobody has ever been, because almost every long stretch of text is new. And about something new, a machine that counts has nothing to say.

## 7 · The last tenth

*Your skyline over the tiles once more, low after the L. Then the locked tenth of the novel opens. A row of tiles: THE DIAMOND WAS STOLEN BY, and one closed tile. Five figures under one lamp, a question mark over each. Tag: "illustration".*

You weren't looking anything up when you played, though, because you know what a butler is and what people say about them. How far can that sort of knowledge take you? In the pages we held back, we learn who took the diamond, so suppose somebody finally says "the diamond was stolen by", and the next tile is still closed.

**[pause]**

*The five-letter frame over N␣BY␣, with real counts: A 15, T 15, M 8 of 64. Then the frame opens over the whole book, and threads of light run from marked lines all over its pages into the one dark tile.*

Our machine would go for an A or a T, because "by a" and "by the" are common. To put your beads on the right name, you'd have to follow the whole story, who was where, who lied, and who had something to hide. It's still only the next letter, but there's no cheap way to guess it well.

*A line from "reciting" to "following the story". "today's large models" and a question mark stand over a blur that covers the middle and favours neither end. Tag: "illustration".*

People like to say that a chatbot is only autocomplete, and this game is indeed how it started. But you can play it by reciting or by following the plot, and how much of each goes on inside today's models is one of the big questions of this series.

*THE BUTL goes into an empty box. The box fills with dials, row upon row. A shapeless spread of beads comes out at the bottom. "neural network".*

First we need a player with something sensible to say about a sentence it's never seen. So instead of a list of everything it has read, let's take a box with millions of dials that turns any text into a spread of beads. That's a neural network.

*The dials spin to random positions. THE BUT goes in, and the beads land all over the place. The tile flips: L. 6.6 bricks. Some of the dials light up, twitch one way, then the other. End card: "Next: Passing the Blame".*

At first the dials are set at random, so it plays terribly, and the L comes as a nasty surprise to this one too. Some of those dials ought to be turned. But which ones, and which way?

---

## For the video description

- **The one formula:** average surprise (cross-entropy loss) = the floor (entropy) + how wrong you are (KL divergence).
- **For statisticians:** minimising average surprise is maximum likelihood. Perplexity is two to the power of the average surprise in bits.
- **Predict it:** a player spreads its beads evenly over eight letters. What does every letter cost it, and what's its perplexity?
- **Try it:** take a public-domain novel, count which letter follows every two letters, and let it write. Then measure its bits per letter on pages it hasn't read, and compare with Shannon's estimate of roughly one. Our code is in the repository.
- **Fine print:** your own surprise is a guess of ours. More memory lowers the floor on average, not for every single letter. The best memory for one novel is five letters; with more text or a cleverer patch it moves further out. Google's tables left out words seen fewer than 200 times, so some of the missing phrases may have been in the web text.
- **Left out here:** a better guesser also makes a smaller file. `experiments/squeeze.py` packs the held-out tenth of the novel from 103 to 23 kilobytes with the five-letter machine.
- **Read a page:** page 7 of Shannon's 1948 paper, where the lines of text go from noise to almost English.
- **Papers:** Shannon 1948, *A Mathematical Theory of Communication* · Shannon 1951, *Prediction and Entropy of Printed English* · Brants et al. 2007, [*Large Language Models in Machine Translation*](https://aclanthology.org/D07-1090/)
- **Text:** Wilkie Collins, *The Moonstone* (1868), [Project Gutenberg eBook 155](https://www.gutenberg.org/ebooks/155)

## Notes for the recording

- Voice: Voxtral `gb_jane_neutral`. Write single letters as plain capitals ("It's a T", "four T's"). They came out as letter names last time.
- "Suddenter" and "doubligent" are spoken once, in section 3.
