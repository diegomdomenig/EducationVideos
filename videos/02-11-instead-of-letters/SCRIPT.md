# 2.11 · What a Model Sees Instead of Letters

- **Final narration, as recorded.** *Italics* describe the picture.
- Nothing was trained. Every cut, token number and step in the queue comes from the real tokenisers, worked out in [`experiments/tokens.py`](experiments/tokens.py) and stored in [`data/tokens.json`](data/tokens.json). Sources are in [`FACTS.md`](FACTS.md).

## 1 · Eight numbers

*Eight large tiles with numbers across the frame. 374 rises, 41236 turns gold.*

How many three-seven-fours are there in four-one-two-three-six?

*374 slides along the digits of a huge 41236 and fits nowhere.*

Take a moment, because it's a real question and it has an answer.

*The tiles flip to How | many | r | 's | are | in | strawberry | ?. The r's of a large strawberry are counted.*

If you said none, you've looked carefully, but the answer is three.

*What you type above, what the machine gets below, joined by threads.*

What you just read is one of the best-known questions that anyone has put to a chatbot, in the form in which a machine receives it.

*A chat: a sonnet next to the fruit, then the question, and a big 2 struck out in red.*

In the summer of 2024, people noticed that chatbots which could write you a sonnet would look at "strawberry" and count two r's.

*strawberry falls into st | raw | berry.*

You may have seen the usual explanation, where the word gets cut into three pieces and the model never has a clean look at it.

*A space joins on the left and all of it melts into one tile, for all three models.*

But type it in a sentence, with a space in front, and GPT-2 doesn't cut it at all, and neither do GPT-4 and GPT-4o.

*The tile turns over: 41236.*

The whole word is one token, and all that goes into the machine is its number.

*The ten letters drop out of the frame.*

So the letters haven't been chopped up. They're gone.

*The number in front of the queue as it fills up. Title.*

So where does a number like that come from, and if there are no letters in it, how can a model ever spell?

## 2 · Four words

*Sixteen words made of single-letter tiles, in Sennrich's counts.*

Let's make some tokens ourselves.

Suppose that all the text in the world is these four words, some more common than others, and that we start with single letters.

*Light runs over all pairs of neighbours.*

We'll follow one rule, which is to find the two neighbours that stand side by side most often, and fuse them into one tile.

*A question mark; pairs go on flickering while you think.*

Which pair would you fuse first?

*e + s counts up to nine. s + t shows the same nine.*

I'd go for e and s, which meet nine times. If you said the s and the t, that's nine as well, and I'm just taking the first pair.

*es fuses, then est.*

From now on, e and s are one tile, so we count again, and this time it's that tile and the t that meet most often.

*The endings glow.*

Nobody told our rule that English likes to end words that way, because all it ever does is count.

*low, new, newest, with step and count.*

Then l, o and w join up, and so do n, e and w, and in the seventh step "new" meets "est".

*newest whole, lower in three tiles.*

That word is now a single piece, while "lower", which is rarer, still has two loose letters.

*abcabc... shrinks, together with the bar for the size of the file.*

The method is called byte-pair encoding, and Philip Gage published it in 1994 as a way of making files smaller.

*A page of Sennrich et al., with our four words marked.*

About twenty years later, Rico Sennrich, Barry Haddow and Alexandra Birch used it to cut up words for a translation machine. Our four words are theirs.

## 3 · The queue

*A wall of 50,000 small cells fills row by row.*

Now let's do the same with a huge pile of web pages, and stop after fifty thousand steps instead of seven.

*The first eight steps, and their token numbers.*

What you get is GPT-2's list. In the first step a space fuses with a t, the seventh gives us "the", and every new tile takes the next free number.

*strawberry in letters, with a running step counter.*

Let's watch what happens to our word.

*The r's go dim one after the other.*

In step eight, e and r fuse, because so many words have them, and one of our three r's vanishes into a bigger tile.

The second goes a little later, and the third soon after that.

Then we get "raw", and "berry", and "straw".

*straw and berry wait, while real fusions of those steps pass by.*

And then "straw" and "berry" stand next to each other while tens of thousands of other pairs get their turn.

*Step 40,981: one tile.*

Only in step forty thousand, nine hundred and eighty-one do they become one.

*40,981 + 255 = 41,236.*

The single bytes had already taken the numbers up to two hundred and fifty-five, so our step lands on four-one-two-three-six.

*The wall, and our tile among its neighbours in the queue.*

That number doesn't describe a strawberry, and it doesn't describe a spelling either. It's a place in a queue.

*A river over every letter; most of them dry up as the letters fuse.*

Why go to all this trouble? Every token costs a climb through the whole machine.

Letter by letter, The Moonstone would take more than a million of them. With GPT-2's tokens, it's about a quarter of that.

*Whole words only, against GPT-2's tokens: Zaphira and strawbery.*

Whole words would be cheaper still, but then a new name or a typo would have no tile at all, whereas here it falls apart into smaller ones.

## 4 · What the queue doesn't care about

*The tile turns over and the wall comes closer.*

So the queue has hidden our letters. What else does it hide?

*A sum on squared paper. The cuts of the two rows don't meet.*

It only knows what often stands together, not what the pieces are for. Here's how GPT-2 cuts two numbers that you might want to add.

*830 | 208 | 0: threes from the left.*

GPT-4's tokeniser was tidier and took digits three at a time, but from the left, so its cuts still fell in the wrong places.

*With commas the cuts line up. Bars for 84.4 and 98.9 percent.*

When two researchers put commas in, which moves the cuts to the thousands, GPT-4's score on long additions went from eighty-four percent to almost ninety-nine.

*The Hindi greeting, large.*

It also matters whose text gets counted.

*The English one in six tiles.*

If "Hello, how are you?" is six tokens for GPT-2, how many do you think it needs for the same greeting in Hindi?

*32 tiles, showing the raw bytes.*

Thirty-two.

*Two of them make up one letter.*

The pages that GPT-2 learned from had been filtered to keep the English ones, so Hindi hardly got into the queue, and most of these tiles are smaller than a single letter.

*20 tiles, then 9.*

GPT-4's list brings it down to twenty, and GPT-4o's to nine.

*Three lists as blocks, drawn to scale by area.*

So the price was never in the language. It depends on whose text you count, and on how long you let the queue grow.

## 5 · A tile with nothing behind it

*From strawberry along the queue to SolidGoldMagikarp.*

Not far behind our strawberry, there's something odd.

*Invented counting posts scroll by, faster and faster.*

SolidGoldMagikarp was somebody on Reddit, one of a small group who had set out to count to infinity together, one post at a time.

*The name fuses into a tile.*

It seems they posted so much that the name earned a tile of its own.

*The folded machine; the rivers over the name stay dark. On top: distribute.*

GPT-3 used the same list, and when Jessica Rumbelow and Matthew Watkins asked a version of it to repeat that name, in early 2023, it answered "distribute".

*43453 picks a row.*

To see what probably went wrong, remember that a token's number picks a row in the table.

*All rows learn, except that one.*

That row begins as random noise, and training slowly turns it into something useful, a little each time the token comes up.

But the list was made for GPT-2, and GPT-3 learned from a different mix of texts, in which that name most likely almost never came up.

*The tile lifts off a grey row of noise.*

So the tile was there, with next to nothing behind it.

## 6 · Hearsay

*The row of 41236 lights up.*

That tells us something about the strawberry as well.

*The table, back to noise and learned again.*

Its row is full, but everything in there had to come from training, because the number itself says nothing.

*Threads from the row to red, to cream, and to an r with a question mark.*

It may well have picked up that this thing is red and goes with cream, but could it know that there's an r in it?

*The paper's title.*

In 2022, Ayush Kaushal and Kyle Mahowald tested exactly that.

*One row goes into a small network, and the letters of strawberry light up in the alphabet.*

They took nothing but the rows, and trained a small network to say, for every letter, whether it's in the token.

*93.7 on GPT-J's rows against 48.4 on random numbers.*

With the best table it scored almost ninety-four out of a hundred. On rows of random numbers, the same test got about forty-eight.

*The letters bounce off the number and settle in the row.*

So the letters aren't in the number, and yet the row has heard of them.

*Scraps of text appear and sink into the row.*

The likely source is everything that people write around the word, with their typos, their crossword clues, and the times they spell things out for each other.

*One tile and three pieces, tied to the same company.*

And when the word turns up without its space, in three pieces, the company it keeps gives away that it's the same thing.

*The eight numbers of the opening. [pause, three seconds]*

So let me ask you again, how many three-seven-fours are there in four-one-two-three-six?

*A gold 3.*

Three.

*The number, and under it the spelled word.*

You can't see that in the number. You know it because somebody told you, a few minutes ago, how this one is spelled.

*The word fades into the row.*

Whatever the model knows about its letters, it has from hearsay as well.

## 7 · Counting needs a walk

*An r in it? Yes. How many? Open.*

But that test only asked whether there's an r in it, and not how many.

*A house cut open at night. A small light walks through the rooms and counts the windows.*

How many windows does your home have? You probably don't have that number ready, although you know every room, so you'd walk through them in your head and count.

*The light is still at the door when the answer has to come.*

A chatbot that has to answer on the spot doesn't get to take that walk.

*Ten letters, handed over one by one.*

You'd think the cure is to hand it the letters, one by one.

*The same answer either way.*

Two researchers tried that with several models, and it made no noticeable difference.

*All rooms lit, and no number. Then the walk, with a tally.*

That's less strange than it sounds, because lighting up every room doesn't count the windows. You still have to walk through and keep a tally.

*One letter per step, a running count, and arcs back to the last r.*

What helped most was letting the model reason its way through in writing, so that each step lands on the strip, where the next one can look back at it.

## 8 · A place in a queue

*The queue is swept aside for a row of bytes.*

Couldn't we throw the queue away, and give the machine plain bytes?

*A curve for how hard each next byte is to guess; blades fall at its peaks.*

In 2024, a team at Meta got surprisingly far with that, by cutting wherever the next byte was hard to guess.

*The queue is back, and the question turns into its eight numbers.*

But as far as I know, nobody has yet shown it in one of the very largest models, so what you type still goes through a queue like ours.

*41236.*

So what does a model see when you type a word?

*Into the queue, to the gold cell, and through it to the row, with red, cream, jam around it.*

A place in a queue, and behind it, a row that holds whatever the model has picked up about that word, from the company it kept.

*The whole machine, down to its tiles.*

And with that, we've been through the whole machine, down to the tiles it stands on.

*The paper of 2017, page 7, line by line in yellow.*

Its plan comes from a single paper of 2017, which cut its own text in this same way, using a list of about thirty-seven thousand pieces.

*A red line under its title, and a question mark. End card.*

You've now met nearly every idea in it, so how much of that paper is still in use?

---

## For the video description

- **Look back:** in 2.10, what is a climb? And in 2.1, what does a token's number pick out?
- **Pause and check:** in our four words, after e and s have fused, how often do w and e still stand side by side? (Twice, in "lower". Before that it was eight times, but in "newest" the e now belongs to "es".)
- **Predict it:** " the" is token 262 in GPT-2. In which step did it fuse? (The seventh: 262 − 255.)
- **Try it:** write byte-pair encoding in forty lines, then compare how three real tokenisers cut your name, a phone number and a sentence in another language.
- **Fine print:** the numbers are GPT-2's. With a quote mark in front instead of a space, *strawberry* is cut in three after all. Chatbots use other lists with other numbers, and wrap your question in some extra tokens, but the question works in the same way. The tile 374 is an r with a space in front; inside a word the letter would be another token. In our toy, e and s tie with s and t in the first step, and we take the pair that turns up first; there are more ties later on. GPT-2 fuses bytes, not letters, which for English is the same thing. It also cuts text into words and numbers first, so nothing fuses across a space. GPT-2's list has 50,257 entries: 256 bytes, 50,000 fusions and one marker for the end of a text. The newer lists aren't only counted on other text, they're also longer: 100,277 entries for GPT-4 and 200,019 for GPT-4o, which helps Hindi too. Counting tokens for the greeting depends on the wording. GPT-3's reply is one that Rumbelow and Watkins report for the version called davinci-instruct-beta, and their explanation is the likely one, not a proven one. The letter test gives an F1 score, averaged over the 26 letters, which isn't quite the same as the share of right answers. "As far as I know" was written in December 2026.
- **Read a page:** page 4 of Sennrich et al., Algorithm 1: the whole method in a few lines of Python, with our four words in it.
- **Papers:** Sennrich et al. 2015, *Neural Machine Translation of Rare Words with Subword Units*, [arXiv:1508.07909](https://arxiv.org/abs/1508.07909) · Singh & Strouse 2024, *Tokenization counts*, [arXiv:2402.14903](https://arxiv.org/abs/2402.14903) · Rumbelow & Watkins 2023, [*SolidGoldMagikarp (plus, prompt generation)*](https://www.lesswrong.com/posts/aPeJE8bSo6rAFoLqg/solidgoldmagikarp-plus-prompt-generation) · Land & Bartolo 2024, *Fishing for Magikarp*, [arXiv:2405.05417](https://arxiv.org/abs/2405.05417) · Kaushal & Mahowald 2022, *What do tokens know about their characters and how do they know it?*, [arXiv:2206.02608](https://arxiv.org/abs/2206.02608) · Xu & Ma 2024, *LLM The Genius Paradox*, [arXiv:2410.14166](https://arxiv.org/abs/2410.14166) · Pagnoni et al. 2024, *Byte Latent Transformer*, [arXiv:2412.09871](https://arxiv.org/abs/2412.09871) · Petrov et al. 2023, on unequal costs between languages, [arXiv:2305.15425](https://arxiv.org/abs/2305.15425)
