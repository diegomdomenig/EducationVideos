# 1.1 · Guess the Next Letter

**Final narration, recorded** (2,494 words). Narration is plain text and matches [`scenes/`](scenes)`*.txt` word for word. *Italics* describe the picture as it is animated. **[pause]** means real silence.
Numbers marked "ours" come from [`data/`](data), made by the scripts in [`experiments/`](experiments): letter counts from one novel, no network trained. Everything else is sourced in [`FACTS.md`](FACTS.md). Invented pictures carry the tag "illustration" on screen.

**Objects that run through the whole video**
- **The tiles.** Seventeen rounded tiles hiding one sentence, THE BUTLER DID IT. Its three spaces are tiles too.
- **The beads.** A hundred points of light, shared out over 27 columns (A to Z, then ␣ for the space). A column of beads is a probability. Where only a few letters matter they become solid white bars.
- **The bricks.** Surprise is a stack of gold bricks, one brick per bit. Partial bricks are allowed.
- **Red** is only ever the avoidable part of the surprise. The floor is grey stone.

---

# Chapter 1 · The game

## 1 · Seventeen tiles

*Black. Within half a second, a row of seventeen dark tiles, softly lit from behind.*

There's a sentence behind these tiles.

*The camera moves in until the first tile fills the middle. It breathes.*

You uncover it one letter at a time, and before each one, you guess. What's the first letter?

**[pause]**

*The tile flips. T. Gold bricks drop onto it, one and a half high.*

It's a T. And the next?

**[pause]**

*H, then E, then the space. Small stacks.*

An H. Then an E. You probably had those. Then a space, because spaces count too. Now it gets harder. A new word.

*The light waits on the next tile.*

Any idea?

**[pause]**

*B flips. The stack shoots up to more than four bricks. Label: "surprise". Tag: "illustration".*

It's a B. The gold bar shows how surprised you might have been. For this one, quite a lot.

*U. T.*

Then a U, and a T.

*Three faint endings hang under the open tile: BUT-TER, BUT-TON, BUT-CHER.*

So: butter? Button? Butcher? Make your guess now.

**[pause]**

*The next tile flips. L. The three endings fall away.*

An L.

**[pause]**

*The camera eases back over the row.*

Did you feel that? The rest of the word fell into place. And perhaps the rest of the sentence did too.

**[pause]**

*The last nine tiles flip in one quick wave. Their gold hardly leaves the row.*

The butler did it. Nine more tiles, and almost no surprise. If you've never met that old joke about murder mysteries, it took you a little longer.

*The full sentence under its skyline of gold.*

Nobody showed you what was behind those tiles. And yet, most of the time, you had a good idea.

*The camera pulls far back. The row is one line in a wall of text that lights up word by word. Then the wall sinks away and the title comes: Guess the Next Letter.*

The machines that write essays and computer programs today started out by playing this game. They played it over and over, on more text than anyone could read in a lifetime.

## 2 · A hundred beads

*Close up on BUTL. The L turns back over and glows, then the view widens to the whole row.*

Let's go back to the moment before the L.

*Ghost words float up: butter, butcher, button.*

You didn't have one answer in mind. You had several, some stronger than others.

*A hundred points of light gather in a loose cloud, over 27 columns.*

So here are a hundred beads. Share them out over everything that could come next.

*They pour down: forty on T, twenty-five on L, twenty on C, twelve on the space, three scattered. "illustration"*

The more you believe in a letter, the more beads it gets.

*Each pile lights up in gold and gets its word.*

A big pile on T, for butter and button. Some on L. Some on C, for butcher. A few on the space, because the word could be "but".

*The empty column over Q, and a white 0.*

And on Q? None at all. Remember that "none". It will cost us something later.

*A frame closes around the beads: "probability distribution".*

This spread of belief is called a probability distribution.

*Tiles, a box labelled "language model", and the beads, joined by arrows.*

And a language model is a machine that makes one. Text goes in. Out comes a spread over what could come next.

*TH: the beads rush to E (ours). Then Q, and ONCE UPON A TIM (illustration).*

Change the text, and the beads move.

*The sentence writes itself on, one tile after another.*

That's the whole job. Answering, translating, writing a poem: it all comes out of this one move, repeated.

*The 27 columns multiply into thousands of thin ones that run off both sides (illustration), then fold back to 27.*

Today's models share their beads over larger pieces of text, often whole words. We'll stay with twenty-six letters and a space, so that you can see them all.

## 3 · How surprised were you?

*Two players side by side, both tallest on T. A closed tile above them. "illustration"*

Now we need a way to keep score. These two players both bet mainly on T.

*The tile flips. L. One bead lights up on the left, twenty-five on the right.*

But look at the L. One of them had a single bead there. The other had twenty-five. So all that counts is how many beads were on the letter that turned up.

*A coin spins and lands. A bar of light is cut in half.*

Here's a ruler for that. I flip a coin, and you call it. You're right.

*One gold brick: "one unit of surprise".*

How surprised should you be? A little. Let's call that one unit of surprise.

*Two coins, a quarter, two bricks.*

Call two coins in a row, and the chance was one in four. Two units.

*Three coins, an eighth, three bricks.*

Three coins, one in eight. Three units.

*Arrows: ÷ 2 along the bars, + 1 along the bricks.*

Each time the chance halves, the surprise goes up by one. That unit is called a bit.

*Squares of a hundred beads with their stacks: 50 beads, one brick. One bead, 6.6. All hundred, none.*

Half your beads on the right letter costs you one bit. A single bead, almost seven. All hundred, nothing. You were certain, and you were right.

*surprise = log₂(1/p), above the three examples. Then a bar is cut in half three times: three bricks.*

In symbols, surprise is the logarithm of one over p. Read it as a question: how many times do you have to cut one in half to get down to p?

*The tiles return with their gold stacks. "illustration"*

And counting in halvings has a lovely side effect.

*The seventeen chances line up under the tiles. Their product, 0.000044, counts down below.*

To get a whole sentence right, you multiply the chances of all its letters, and the result is hopelessly small.

*The stacks tip over and lie down end to end: one gold ribbon.*

But surprises just add up. Lay them end to end, and you have the surprise of the whole sentence. So making the ribbon shorter, and making the text more probable, are the same thing.

*The ribbon folds into seventeen equal pieces. One stays.*

Divide by the number of letters, and you get the average surprise. One number that says how good a player is. Lower is better.

*"the loss". Smaller: "in full: cross-entropy loss" and "code often uses another logarithm: the same length in other units".*

It has another name, and you'll hear it in almost every video of this series: the loss.

# Chapter 2 · A machine that counts

## 4 · One novel

*A tile over beads that lie perfectly flat. Then a book: The Moonstone, Wilkie Collins, 1868, with a diamond on the cover.*

Let's build a player of our own. It has to have read something, so we gave it a novel. The Moonstone, by Wilkie Collins, from 1868. A detective story about a stolen diamond.

*Lines of the novel in capitals run across the whole screen, then shrink into one bar: 1,028,225 letters and spaces.*

We stripped it down to capital letters and spaces. That leaves about a million characters.

*The last tenth breaks off and gets a lock: "hidden".*

And we hid the last tenth of it, the part where the mystery is solved.

*The novel on the left, and rows of tally marks filling up beside it.*

Our machine learns in the plainest way you can think of. It counts.

*Real lines from the book slide past a window, with TH in the middle of each.*

Say it sees a T and an H. It goes through the book and finds that pair every time, more than twenty-one thousand of them.

*The letter after each TH lights up, and the tallies grow.*

And each time, it writes down which letter came next.

*The tallies shrink to a hundred beads. 64 on E. "ours"*

Shrink those tallies to a hundred beads, and there's its guess. Sixty-four of them on the E.

*"dictionary" and "grammar", each struck out.*

It has no dictionary, and no grammar. Nothing but tallies.

*A gold frame slides over a row of tiles and opens from one letter to five: "memory".*

We only choose one thing: how many letters it can look back at. Let's call that its memory.

## 5 · Now let it speak

*TH and a closed tile. One bead lights up, lifts off, and becomes the next letter.*

And once it can guess, it can also write. Pick one bead at random. Write down its letter.

*The frame steps along, the beads change, the next letter falls in.*

Then let it guess again, with that letter now part of the text.

*Six lines appear one below the other, each typed letter by letter. Memory "none". Tag: "ours: excerpts from one draw per memory".*

This is what you get with no knowledge at all. Every letter is as likely as any other.

*Memory 0.*

Now it knows how common each letter is, but it can't look back. The rare letters have almost vanished.

*Memory 1.*

It sees one letter back. Vowels and consonants begin to take turns.

*Memory 2.*

Two letters. You could read this aloud.

*Memory 3. SUDDENTER and DOUBLIGENT in gold.*

Three. Suddenter. Doubligent. Neither of them is in the book. The machine made them up, and still you can almost tell what they mean.

*The label 5, and an empty line.*

So what do you think five letters will do?

**[pause, three seconds]**

*Memory 5: TO OCCURRED TO ALLOW ME THAT MR FRANKLIN.*

Nearly every word is a real one. A character from the novel has walked in. It still makes no sense, but from across the room, you'd take it for English.

*All six lines together, from noise to almost English.*

Nobody taught it a single word. All of this came from asking what usually comes next.

*Shannon 1948, page 7.*

The idea comes from Claude Shannon, the founder of information theory. In 1948, he did this by hand.

*An open book. A letter is found, the one after it is written down, the page turns.*

Open a book anywhere, find the letter you need, write down the one after it. Then another page.

*His sentence, highlighted.*

After a few lines, he stopped. "The labor involved," he wrote, "becomes enormous at the next stage."

## 6 · Keeping score

*The novel as one bar. Its locked last tenth widens into a row of tiles, and they turn over. The six players wait below.*

Now for the test. They all play the guessing game on the last tenth of the novel, the pages no machine has seen.

*Memory "none": 4.75 bricks, and 27 equal bars.*

With no knowledge, four and three quarter bits per letter. That's the price of spreading your beads evenly.

*Memory 0, 1, 2, 3: 4.06, 3.28, 2.62, 2.10. Beside each, a scrap of its writing.*

Every letter of memory brings it down.

*Memory 5: 1.79.*

With five, one point eight.

*The six scraps in one column.*

We never scored the writing, only the guessing.

*An arrow down the column, from noise to words.*

And so far, the better guesser is also the better writer.

*1.79 bits turns 27 thin equal bars into three and a half thick ones.*

You can turn bits back into choices. One point eight bits is like picking between three or four equally likely letters, instead of twenty-seven.

*"perplexity: 3.5"*

That number of choices is called the perplexity.

# Chapter 3 · The floor

## 7 · A bag of letters

*The falling stacks, continued as empty dashed outlines towards 0. A question mark.*

How far down can this go? Could a perfect player reach zero?

*A cloth bag under THE BU and a closed tile. Eight wooden letters. "illustration"*

Let's look at a tiny world where we know the whole truth. A bag with eight letters in it.

*They drop into the bag. One is drawn and held up to the tile.*

Four T's, two S's, one L and one N. One of them, drawn at random, comes next.

*Dashed bars show the bag. White bars rise and fill them exactly.*

You've counted what's in the bag, so your beads match it perfectly. No one can play this better.

*Letters are drawn, each with its bricks.*

And still, every draw surprises you a bit.

*Eight draws, in the bag's own proportions. The bricks level out into a slab of grey stone: 1.75.*

One bit for a T, two for an S, three for an L. On average, one and three quarters. You did nothing wrong. The surprise is in the bag.

*The white bars swap: most on N.*

Now suppose you've got the bag backwards, and expect mostly N's. Same bag, same draws.

*The same eight draws cost more. Above the stone sits a red, hatched layer: 2.63.*

Your average climbs to more than two and a half.

*average surprise = floor. On the stone: "the floor", "entropy".*

So the average surprise has two parts. There's a floor, which comes from the bag. That's its entropy.

*+ how wrong you are. "KL divergence".*

And on top there's an extra, because your beads don't match it. That's called the KL divergence.

*The white bars slide back into place. The red melts to nothing. The stone doesn't move.*

Learning can melt the red part. Nothing you do to your beads will move the stone.

*A line slides in before the tiles: "The guests were dead, and everyone looked at".*

But one thing does change the floor, and that's seeing more.

*The bag now holds seven T's and an S.*

If you know there's been a murder, this is a different bag.

*The stone sinks: "a lower floor".*

That's why memory helped our machines. On average, looking further back can only lower the floor. It never raises it.

## 8 · The bag nobody can open

*A huge tied bag, "English". Letters stir inside. "illustration"*

So where is the floor for real English? Nobody can open that bag and count.

*Shannon's 1951 paper.*

In 1951, Shannon found a way around it. He used people.

*A reader in front of closed tiles.*

He gave a reader a hidden text, the way I did with you, and had them guess each letter until they got it right.

*His real test passage opens tile by tile, with the number of guesses under each letter.*

Then he wrote down how many guesses they needed.

*The ones light up in gold. "79 of 102 right on the first guess".*

Look how many ones there are. Over the whole passage, the first guess was right seventy-nine times out of a hundred and two.

*The passage shrinks to the top. Under it, a ruler in bits per letter, with our machines on it. Caption: "different texts, so compare loosely".*

From guesses like these, with a hundred letters in view, he worked out a range for English.

*A band from 0.6 to 1.3: "people". A coin lands beside it.*

Somewhere between zero point six and one point three bits per letter. That's about one coin flip for each letter.

*The edges of the band wobble.*

It's a rough estimate, and he said so himself.

*Our best machine flashes: 1.79.*

But our machine still pays one point eight.

## 9 · The same number, as a file

*Bricks, an arrow, a file full of zeros and ones.*

There's another way to see that number. It's the size of a file.

*"you" and "me", joined by a wire. Digits cross it. Then the same machine appears on both sides.*

Suppose you want to send me a sentence, using as few zeros and ones as possible. And we both own the same guessing machine.

*A line of light is cut into 27 slices, sized by the machine's beads. "ours"*

Take a line, and cut it up the way the machine shares out its beads. A likely letter gets a wide slice. An unlikely one, a sliver.

*A dive into the T slice. Its bricks land on the tile. "1 part in 6"*

The first letter is a T, so step into its slice.

*Inside it, 27 new slices. Into the H.*

Cut that up again, with the machine's next guess. The H gets a nice wide slice.

*E, then the space.*

Then the E. Then the space.

*B, U and T go by in silence. Then the L: a hair-thin sliver, and a dive that goes on for four seconds while fourteen bricks pile up.*

A sliver costs you a long dive. And our machine did not see that L coming. We'll find out why.

*The other nine letters, quickly. One gold stretch is left: "THE BUTLER DID IT …", 1 part in 8,000,000,000,000.*

After seventeen tiles we've arrived in one tiny stretch of the line, and only text that starts with this sentence leads there.

*A pin drops into it.*

So all I need from you is a number that points to it.

*The full line again. Each half is a 0 or a 1, and every digit cuts it in two.*

Each binary digit cuts the line in half. And surprise was how many times you have to halve.

*44 digits, and 43 gold bricks beside them. Caption: "as plain text: 136".*

So forty-three bits of surprise become forty-four zeros and ones.

*The tiles close. The digits stream into a machine, and the tiles open again.*

And my machine can follow your number back down, slice by slice, to the sentence.

*103 white squares, one per thousand bytes, become 23 gold ones. Caption: "gzip: 35 kB" and "xz, after reading the same nine tenths: 25 kB".*

We tried it on the hidden part of the novel. A hundred and three kilobytes went in, and twenty-three came out.

*The paper's first page, then a machine labelled "a large language model". A hundred squares of Wikipedia become 8.3. Citation: Delétang et al. 2023. Caption: "Wikipedia was part of the model's training text".*

In 2023, researchers at Google DeepMind and their colleagues did the same with a large language model. A gigabyte of Wikipedia shrank to about eight percent.

*gzip: 32.3. Then the text shrinks to one small square next to the 140 squares of the model.*

A standard zip program managed thirty-two. The catch: the model itself is about a hundred and forty times larger than the text.

*Five gold stacks, labelled above in bits and below in kilobytes.*

But the principle holds. Predicting better and compressing better are the same thing.

# Chapter 4 · Running out

## 10 · More memory

*The curve of surprise against memory, 0 to 5. The marker jumps to 10.*

Let's go back to our machine. More memory helped every time. So let's give it ten letters.

*Two dashed futures, one down, one up.*

Does it get better, or worse?

**[pause, three seconds]**

*The curve turns up: 1.79, then 2.24. Caption: "a cleverer patch would soften the climb".*

Worse. With one book to learn from, five was the best it ever got. By ten letters, it's back above two bits.

*A second curve, in white, for the pages it has read. It keeps falling.*

And look at the same machine on the pages it has read. There, it only gets better.

*0.49, below the band for people.*

Less than half a bit per letter. That's below anything Shannon found for people.

*A line written with memory 10 is typed out.*

And its writing looks better than ever.

*One curve lights up, then the other.*

So on one side it's a genius, and on the other it's falling apart. What's happening?

## 11 · The thinning tree

*A thick gold branch: "everything it has read, 177,675 words". Grey side branches for the other first letters. All branch widths are real counts.*

Let's follow our own sentence through its counts. This is everything the machine has read.

*T: 27,713.*

In the book, nearly twenty-eight thousand words begin with a T.

*TH: 17,423. THE: 12,504. THE␣: 10,599. The gold gets thinner.*

The word "the", and a space: more than ten thousand times. Plenty to count.

*B: 510.*

Add a B: five hundred and ten.

*U: 27. A thread.*

Add a U: twenty-seven.

*T: 3. BUTCHER, BUTCHERS, BUTTON.*

Add a T: three. Twice a butcher, and once a button.

*The camera moves on, past the end of the branch, into the dark. The L.*

And then the L.

*0.* **[Two full seconds of silence, no music.]**

Zero.

*The L, small and fading.*

It has never seen this.

*The counts after THE BUT as beads. An empty column over L.*

Remember the letter with no beads at all? To a machine that only trusts its counts, this can't happen. Its chance is zero.

*A stack of bricks with no top. "average surprise = ∞"*

And when it does happen, the surprise is infinite. One ordinary word, and its score is ruined.

*The gold frame shrinks from five letters to one. Then a crumb of gold falls on every letter.*

So people patch it. When the counts get thin, ours leans on its shorter memories, and always keeps a crumb of belief for everything else.

*The L flips. 14.3 bits, "about 1 chance in 20,000".*

All our scores include that patch. The L still costs it fourteen bits, a chance of about one in twenty thousand.

*A hundred ten-letter strings: 76 occur only once.*

And that's what goes wrong at ten letters. Most ten-letter strings in the book occur only once.

*The frame slides along a copied sentence. There's only ever one way on.*

So on the pages it knows, it isn't predicting any more. It's reciting.

*A second hundred, from new pages: 48 go dark.*

And in the new pages, almost half the time, it has never seen what's in front of it.

*Memory 5 becomes memory 10: the stone sinks, the red hatching grows, and the total rises. "illustration"*

The floor sank, but the red part grew faster.

*Five slots spin through random words. 50,000 five times over: 300,000,000,000,000,000,000,000.*

Would whole words help, and far more text? With fifty thousand words to choose from, the number of five-word phrases is a three with twenty-three zeros.

*A field of grey dots with a few gold clusters. "illustration"*

Most are nonsense. But the ones people do write are also far too many.

*The paper's title page. "Large Language Models" gets the marker. 2,000,000,000,000 words.*

In 2007, a team at Google counted phrases in two trillion words of web text. They already called it a large language model.

*A hundred lamps. 44 go out. Caption: "very rare words were left out". Citation: Brants et al. 2007.*

Then they checked some new sentences. Out of every hundred five-word phrases, forty-four weren't in its tables.

*A frame around BUT: seen 569 times. E␣BUT: 105. ␣THE␣BUT: 3. ALL LOOKED AT THE BUT: never seen. The tiles fade. Dark.*

Look back far enough, and almost every stretch of text is a new one. And about something new, a machine that only counts has nothing to say.

## 12 · It's only autocomplete

*A phone keyboard that keeps choosing the middle suggestion and goes round in circles. "illustration"*

You may be thinking: so that's all it is. Autocomplete.

*Five figures under one lamp.*

Then try this. You're near the end of a detective novel. Everyone's in the room.

*THE DIAMOND WAS STOLEN BY, and a closed tile.*

The detective says: the diamond was stolen by...

*A question mark over every head.*

Where do you put your beads?

*A five-letter frame over N␣BY␣, with real counts: T 15, M 8, A 15 out of 64. "ours"*

With five letters of memory, you'd guess "by the", or "by my".

*The frame opens over the pages of the whole book. Threads of light run from marked lines into the one dark tile. "illustration"*

To put your beads on the right name, you'd have to follow the whole story. Who was where, who lied, who had something to hide.

*"what comes next?" Light runs along the threads.*

The question is still only "what comes next?" But for some letters, there's no cheap way to answer it well.

*STOLEN BY, the tile, and "one simple rule: guess the next letter".*

So the game is simple. Playing it well isn't.

*Ten letters of memory, pages it has read: 0.49 bits.*

But be careful in the other direction too. A low score doesn't prove understanding.

*The copied sentence, highlighted.*

On the pages it knew, our ten-letter machine paid less than half a bit. It understood nothing. It remembered.

*"on which text?" Beside it, new pages: 2.24 bits.*

So when somebody shows you a low loss, first ask: on which text?

*A line from "reciting" to "following the story". "today's large models" and a question mark stand over a blur that covers the middle and favours neither end. "illustration"*

What sits between those two, in the large models we have now, is one of the big questions of this series.

## 13 · The last tile

*The sentence. Your bricks above (illustration), the machine's below (ours, memory 5).*

Here's our sentence one last time. Your surprise is above, and the machine's below.

*14.3 bits.*

That tower is the L.

*Only DID stays lit. The machine: 6.2 bits.*

But look at the word "did". You were hardly surprised, because you knew the joke. The machine jumps.

*The frame opens from five letters to ten. The stack under the D grows to 9.2.*

Would a longer memory help? No. With ten letters it does even worse.

*The whole book as grey lines, and one gold speck: BUTLER.*

In everything it has read, the word "butler" comes up exactly once.

*The sentence goes into an empty box. A question mark.*

To do better, we need a machine that can say something sensible about a sentence it has never seen.

*The box fills with dials. A shapeless spread of beads comes out. "illustration"*

Not a list of everything it read, but a box full of dials, millions of them, that turns any text into a spread of beads.

*"neural network"*

It's called a neural network.

*THE BUT. The beads bet on the wrong letters. The tile flips: L. 6.6 bits.*

At first the dials are set at random, and its guesses are terrible. It plays one letter, and it's very surprised.

*Some of the dials light up.*

So some of those dials should turn.

*They twitch one way, then the other. End card: "Next: Passing the Blame".*

But which ones? And which way?

---

## For the video description

- **Chapters:** The game · A machine that counts · The floor · Running out
- **The one formula:** average surprise (cross-entropy loss) = the floor (entropy) + how wrong you are (KL divergence).
- **For statisticians:** minimising average surprise is maximum likelihood. Perplexity is two to the power of the average surprise in bits.
- **Try it:** take a public-domain novel, count which letter follows every two letters, and let it write. Then measure its bits per letter on pages it hasn't read, and compare with Shannon's estimate of roughly one. Our code is in the repository.
- **Read a page:** page 7 of Shannon's 1948 paper, where the six lines of text go from noise to almost English.
- **Papers:** Shannon 1948, *A Mathematical Theory of Communication* · Shannon 1951, *Prediction and Entropy of Printed English* · Brants et al. 2007, [*Large Language Models in Machine Translation*](https://aclanthology.org/D07-1090/) · Delétang et al. 2023, *Language Modeling Is Compression*, [arXiv:2309.10668](https://arxiv.org/abs/2309.10668)
- **Text:** Wilkie Collins, *The Moonstone* (1868), [Project Gutenberg eBook 155](https://www.gutenberg.org/ebooks/155)

## Notes for the recording

- Voice: Voxtral `gb_jane_neutral`. Single letters are written as plain capitals ("It's a T.", "Four T's") and came out as letter names.
- "Suddenter" and "Doubligent" are spoken once, in section 5.
- In section 4 the recogniser ends "characters" half a second early, inside the word. The saved word time in the voice folder is corrected by hand. If that paragraph is ever listened to again, `tools/speak.py` prints "CHECK THE CUT between b1 and b2", and "characters" has to end at 5.03 s and "and" begin at 5.48 s.
