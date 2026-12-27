# 10.8 · Filling In the Blanks: Diffusion Language Models

- **As recorded and filmed.** *Italics* describe the picture. **[pause]** means real silence. "LLaDA" is spelled "Lahda" for the voice.
- We ran no model and timed nothing. The hundred stories and their bars are invented and carry the tag "illustration". The sums are in [`experiments/clash.py`](experiments/clash.py), with the results in [`data/clash.json`](data/clash.json). Everything that a paper or a company measured is named on screen and sourced in [`FACTS.md`](FACTS.md).

**The thread.** A copy of one of Google's models writes 256 words at a time, all over the page. It's seven times as fast as the original, and worse at every test. Three blanks show one way in which that can go wrong: each one gets its best word, and the sentence is nonsense, because blanks that are filled in the same step can't see each other. What saves the sentence is looking again. So it takes several steps, and how many you dare to fill at once decides both the speed and the mistakes.

**Objects that run through the video**

- **The typewriter and the crossword.** Two pages side by side, each half the frame. On the left, solid tiles appear one after another at a bright cursor. On the right, tiles light up all over the page in waves. They race three times: in section 1, in section 5 (the typewriter wins) and in section 6, to scale. **The race in section 6 is the shot to remember.**
- **The blank** of 2.13: a tile lying face down with a gold rim.
- **The bottle and the cup.** Two large drawings act the sentence out. When "cup" and "empty" are both chosen, water pours and the cup stays empty. When the model looks again, the cup fills. The hundred stories are small cups and bottles.
- **The hundred threads.** Between the second blank and the third run a hundred thin threads of light, one for every story: 35 from *cup* to *full*, 20 from *cup* to *overflowing*, 45 from *bottle* to *empty*. The white bar at each word is as tall as its bundle is thick, so the bars and the threads are the same thing. From *cup* to *empty* there's no thread. When *cup* is settled, the 45 threads of the bottle fall away, and the bars on the right change by themselves.
- **The door, the chef and the time bar** of 10.1, with the same chip and the same small model.
- **Colours.** White bars are chances, gold is the blank's rim and what surprises, red is a clash. Warm amber is the crossword, or the copy, and the water. White and grey are the typewriter, or the original. Teal and violet are notes, blue is only the river.


---

## 1 · All over the page

*10.7's dark strip, now a page as wide as the frame. Its tiles light up one after another behind a bright cursor.*

This is how the models in this series have written so far. They put down one word after another like a typewriter, always at the end of what's already there.

*Two pages, close up, so that only a part of each is in the frame. The view pulls back as they fill. At the right, 256 random words flicker. In every round more of them stand still, first in the middle, then at the end, then at the beginning. A counter runs from round 1 to 12. Tag: "illustration".*

And this is another way to do it. The page starts out with two hundred and fifty-six random words, and the model goes over all of them at once, again and again. After about a dozen rounds, there's a text, and it comes out of the middle, the end and the beginning, like a crossword that solves itself.

*"DiffusionGemma", then "the original" and "a retrained copy". Both pages start again at their true ratio: the right one is full when the left one has 36 words. "7 ×" in gold. Then two tall bars, 88 and 69.*

In June 2026, Google released a model that writes like this. They had taken one of their own that goes from left to right, and retrained a copy. On the same chip, the copy was seven times as fast. But in a maths contest, the original had eighty-eight percent right, and the copy sixty-nine.

*A dark page lights up from the middle. At the end a few words glow red. The title.*

So a text doesn't have to be written from the beginning, but it seems that you lose something if it isn't. What is it?


## 2 · Three blanks

*The random words turn into blanks with gold rims.*

Let's take a simpler kind, where the page is full of blanks instead of random words. We know that game from BERT, in Part Two, where a model that may look both ways tells you what was there.

*The sentence, large: She poured ▢ from the bottle into the cup / until the ▢ was ▢.*

Here's our old sentence with three of them. She poured something from the bottle into the cup, until the something was something.

*A large bottle and cup, then a hundred small ones, one for each story. They sort themselves into two crowds and become a hundred threads below the last two blanks. The bundles get their names: cup–full 35, cup–overflowing 20, bottle–empty 45. Tag: "illustration".*

I'll make up some numbers. Imagine a hundred stories that go like this, nearly all of them about water. In fifty-five, it ends with the cup, which is full thirty-five times and overflowing twenty times. In the other forty-five, it ends with the bottle, and the bottle is empty.

*White bars grow at the ends of the bundles, each as tall as its bundle is thick. A bar for the water at the left.*

Now the model looks at the page once, and tells us its chances for each blank. The first is almost certainly water. For the second, the cup is ahead, and for the last one, it's "empty".

The tallest bar at each blank stays bright. **[pause, four seconds.]** All three blanks turn over at once.

We're in a hurry, so let's fill all three at once and take the favourite each time. What does the sentence say?

*The words of the sentence swell as they're spoken.*

She poured water from the bottle into the cup, until the cup was empty.

*"cup" and "empty" get red rims. Then the bottle and the cup, large: the water pours and pours, and the cup stays empty.*

Not one of our hundred stories says that, and yet every blank got its best word. The bars weren't wrong, either. "Cup" really is the best guess for one place, and "empty" for the other, but they come out of different stories, and blanks that are filled in the same step can't see each other.

*Sixteen rolled pairs shoot across, white where there's a thread and red where there's none. Eight are red.*

Rolling dice doesn't help either, because then about every second sentence comes out broken.


## 3 · Look again

The bottle, the cup and a red question mark. **[pause, three seconds.]**

So what would you do about that?

*"cup" turns over. The bottle's 45 threads fall out of the picture, and the rest spreads out: "35 of 55", then 64%.*

You could settle the more certain one of the two and then look again. As soon as "cup" stands there, the forty-five stories about the bottle are out. Of the other fifty-five, thirty-five say "full", so that's now at sixty-four percent, and "empty" is gone.

*Everything back. Now "empty" turns over first, the 55 threads of the cup fall, and "bottle" is left with 100%, and it runs dry. "look again" in gold.*

You could also have begun at the other end. "Empty" leaves only the bottle, and that's a good story too. What saves the sentence is that we looked again.

*Back once more. "water", at 96%, and "cup" turn over in the same moment, and the cup fills.*

And the water could have gone in together with the cup, because it was as good as certain, and there was nothing to wait for.

*"full" follows. Small numbers: 1, 1, 2. Then a whole page fills like this, step by step, with "put in the surest", "leave the rest open", "look again".*

So that's three words in two steps, and most of these models go on like this, one way or another. In every step, they put in what they're surest of, leave the rest open, and look again.

*"LLaDA", then two bars, 70 and 21, with "both looked again after every word".*

With a real model, the order matters as well. LLaDA, an early large one from Renmin University, solved seventy percent of a set of school maths problems when it filled the surest blank first, and only twenty-one when it filled them in random order, although it looked again after every word both times.


## 4 · Any number of blanks

*One page, more and less hidden as the voice says it: all, hardly any, BERT's one in seven, then random shares. At "writing" it goes from all blanks to the full text.*

To do this, a model has to cope with a page at every stage, from all blanks to hardly any. BERT only ever had about one word in seven taken away. So these models are trained with BERT's game and one change: for every text, you first draw at random how much of it to hide, anything between almost nothing and all of it. Writing is then the same road backwards.

*A picture of a cup dissolves into grain, beside the word "cup". Then "cup" and "bottle" with a question mark between them. Both turn over and are blanks.*

They're called diffusion models, after the ones that make images, and so you'll often hear that they add noise to the words. But while you can make a picture a little noisier, there isn't a word that's halfway from "cup" to "bottle", so most of these models just hide the words.

*A page of random words. "until the cup was river": the river falls out, and "full" comes. Then two random words change in the same moment, to "cup" and "empty", with a red wall between them.*

Google's model swaps them for random words instead, so one that turns out not to fit can still be thrown out later. But two words that change in the same step still can't see each other.


## 5 · What does a step cost?

*10.1's tower between the door and the chef: "4.8 ms a word". The notes light up and stay.*

So let's race them. In the first film of this part, the typewriter needed four point eight thousandths of a second for a word, because all of the model's weights had to come through the door. It didn't have to read the old words again, since its notes stay good.

*A page with teal and violet notes under every word. A new word lights up, a ring runs outwards, and the notes that it meets turn red and fall. Then the sheet of a whole page climbs through the tower: "16 ms a step".*

The crossword can't keep any notes. Every word may look at every other, so when a new one turns up in the middle, all the others would have to change their notes, and the whole page has to be read again. For a thousand words, that's sixteen thousandths of a second.

Two pages, slowed down a hundred times: a word at the left every half second, one at the right every 1.6 seconds. **[pause, two seconds, while they run.]**

If it fills in one blank at a time, who wins?

*"3.4 times as fast". The race again, 50 times slower, with four words a step, and the right side is just ahead.*

It's the typewriter, by more than three to one, and the crossword has to get four words out of each step before it's ahead at all.

*Four rows with 1, 2, 4 and 8 tiles a step fill at once. Then a chart that arrives with its first point: words a second across, school maths problems solved upwards.*

LLaDA's makers measured what happens when you fill in more at once. Along the bottom you see how fast it writes, and upwards how many of those maths problems it gets right.

*Four points, of which the voice names the first, the third and the last, and a gold mark for Llama 3, "a typewriter of its size".*

At one word per step, it solves seventy percent, but it's less than half as fast as a typewriter of its size. At four words, it has overtaken, and it's down to about fifty, which is just where that typewriter stands. And at eight, it's three times as fast, and solves only about one in five.


## 6 · Block by block

*A page of blanks as wide as the frame comes apart into four blocks. The first fills all over, gets its notes, and then the second begins. A light rereads only the open one.*

But couldn't it keep some of its notes? Suppose you cut the page into blocks, and finish one before you begin the next. That's a typewriter from block to block, and a crossword inside each. A finished block never changes again, so its notes stay good, and only the open one has to be read again.

*One step to scale: 4.1 ms of reading, 4.8 ms for the weights, and below it the typewriter's step, just as long, with one word in it.*

Say that a block has two hundred and fifty-six words. In our small model, reading those keeps the chef busy for about four thousandths of a second, and the weights take four point eight to come in anyway. So a step now takes no longer than one of the typewriter's, and any extra word is a gain.

**The shot to remember.** Both pages, 40 times slower, as it says in the corner. Left: about five words a second. Right: about 21 tiles every half second, so the page is full after some six and a half seconds. **[pause until the right page is full.]** Then "7 ×".

Google's model does it like that, and here it is next to the original, slowed down forty times. One of its steps takes nearly three times as long as a step on the left, but on average, it brings about twenty words.

*Three rows of tiles: 20 for the copy, not quite 3 for the original in the same time, 4 if it guesses ahead.*

So it gets twenty words in the time that the other one needs for not quite three, and that's our seven. If the original may guess ahead, as we did a few films ago, it's still about five.


## 7 · The price

*Twenty pairs of bars like a skyline, the gaps in red. The smallest is 0.4, the contest's is 19.*

So what did it pay for that? On all of Google's twenty tests, the copy is behind, sometimes by less than a point, and in that maths contest by nineteen.

Three places: 88, 69, and an empty one with a question mark. **[pause, three seconds.]**

You could say that the retraining did the damage. But the copy can still write from left to right, so they had it sit the same contest again, with the same weights, one word after another. Where would you expect it to land?

*84 in gold. Then the skyline again, and the gaps fill with gold by about half.*

It got eighty-four, so most of that gap was gone. Over all the tests, it was about half.

*"cup" and "empty", large, with the wall between them: "its share: nobody has measured it". Then ten bars with one lit: "the short retraining, under a tenth of the original's words".*

I'd put part of that down to our clash, but nobody has measured how much, and Google's team also blames the short retraining.

*The tower: the sheet of your own words spreads over all the seats. Then bars for 1, 2, 4, 8 and 16 people, sinking from 4.1 to 1.35, and a dashed one at 32, level with the original.*

And the speed only holds as long as you have the chip to yourself. A crossword fills the empty seats with your own words, over and over, until the block is done. With sixteen people on board, it's only a third ahead of the original with its guesses, and from around thirty-two, at least so far, the typewriter gets more done.


## 8 · Who says so?

*The dark page lights up all over, and gold threads join its words. Two of them get red rims. Then the two pages again, close up: "pays with time", "pays with clashes".*

So who says that a text has to be written from the beginning? Nobody does, but its words depend on each other, and those that you write in the same moment can't know about each other. The typewriter never has that trouble, and it pays with its time. The crossword saves the time, and pays with words that don't fit together, unless it stops often enough to look.

*Several rivers climb through one tower. Then the weights from above, all bright, until only one word's share stays awake: "25 billion weights", "one word: under 4 billion", "other models: 4%". End card: "Next: Using 4% of the Model".*

There's one thing I've drawn too simply. I said that all these words share the same trip for the weights, but in Google's model, each word sends for its own small share of them. It has twenty-five billion weights, and any one word uses fewer than four billion. For that word, the rest of the model is asleep.

---

## For the video description

- **Look back:** in 2.13, why couldn't BERT keep anything from its last trip? And in 10.1, what makes an extra word on a trip nearly free?
- **Pause and check:** the model settles "cup" first. How likely is "overflowing" now, and what would it be if it settled "bottle" instead? (36 percent, 20 of 55. And none.)
- **Predict it:** the page has 3,000 words instead of 1,000 and there are no blocks. How many words must a step bring to draw level? (About ten, because reading the page again takes three times as long.)
- **Try it:** write the hundred stories into a small table, fill both blanks at once by rolling dice, and count the broken sentences. Then fill one, look again and fill the other. Our version is [`clash.py`](experiments/clash.py). (49.5 percent, and none.)
- **Noise after all?** You can blur the vectors behind the words, and some models do. That has been harder to get right, because the result has to be turned back into real words in the end.
- **Why one at a time is safe:** if you roll dice, settle one blank, look again and roll for the next, every sentence comes up exactly as often as in the hundred stories, whichever blank you begin with. Real models only estimate those chances, and for them, the order does matter.
- **A curiosity:** in 2023, Berglund and colleagues found that models trained on "A is B" often can't tell you who B is. A left-to-right model only ever practises one direction. LLaDA's makers gave a line of a famous Chinese poem and asked for the line after it, or the one before. GPT-4o got 83 percent and 34. LLaDA got 52 and 46: much worse forwards, better backwards, and nearly even.
- **Similar size, left to right:** LLaDA has 8 billion weights. Its makers compared it with Meta's Llama 3 of the same size, which had read over six times as much, and different, text. Before chat training, it was level on general knowledge (66 and 65), ahead on school maths (70 and 49), and behind on common sense (71 and 79). After it, it was behind on school maths (69 and 78) and on code (49 and 60). Llama's had also had reinforcement learning. With so many differences, we've used Google's pair in the film.
- **Fine print on Google's pair:** Gemma 4 (26B A4B) and DiffusionGemma, measured by their makers. Speed: 1,456 against 204 tokens a second, worked out from a timed step and the average number of tokens a step settles, one text at a time on one H100, 4,096 tokens read and 1,024 written, without the time for reading. The people behind vLLM, together with Google, had measured 1,008 tokens a second in June, about five times the original. Tests: both with thinking switched on. "Eighty-four" is DiffusionGemma's own weights writing left to right. It then also wrote about 30 percent more on average, which may have helped. The makers name several causes for the gap: retraining instead of starting afresh, a short training, choosing speed over quality, and shorter answers. We think the clash is a part of it, but nobody has measured how large. Over the 19 tests with a score from 0 to 100, the copy lost 8.8 points on average, and 4.6 of them came back (our sum from Table 3). Figure 12, with several people on board, assumes 16 tokens a step instead of the average of 19.7. Its line ends at 16 people, "around 32" is from the text, and larger groups aren't tuned yet, they say.
- **Fine print on 70 against 21:** in both runs, LLaDA filled one blank a step and looked at the page again after each. The authors suspect that taking the surest first makes its texts less varied but more often right.
- **Fine print on LLaDA's chart:** 256 blanks, after a prompt of about 900 tokens, one text at a time on one A100. Only the 70 is printed in the paper; we read the others off the chart. With 2 words a step it's still a little slower than Llama 3.
- **A second opinion on speed:** another group at Renmin University timed LLaDA, a block model and Llama 3.1 in 2025. At one word a step, left to right won at every length and with every number of texts. With several words a step, the block model was fastest for one text, and fell behind from a handful upwards.
- **Fine print on the sums:** the 4.8, 16 and 4.1 thousandths are for the small model and the chip of 10.1, at their best, and leave out the looking back at older notes. We say "word" where models use tokens. After each block, Google's model makes one more trip to write its notes. In LLaDA, a filled blank stays filled.
- **Not in the film: Mercury 3,** a commercial model of this kind, from October 2026. Its maker, Inception, gives 1,068 tokens a second. A blogger who made over 48,000 calls got 850 to 900 (Bruce Li, 2026; one person's setup). Speeds that customers saw through OpenRouter on 20 October were 160 to 254, as reported by eesel. So the speed depends a lot on where you stand, and we found no figure from a testing lab for this version. How it works inside hasn't been published in detail.
- **Mixing both:** in December 2026, Zyphra released a model that fills in blanks to make a guess and then checks it from left to right, as in 10.4. By its makers' account, that's up to about twice as fast, with the same text distribution.
- **Read a page:** page 18 of the DiffusionGemma report, Figure 12. Follow the violet line and the orange one from right to left.
- **Papers and sources:** Sahoo et al. 2024, *Simple and Effective Masked Diffusion Language Models*, [arXiv:2406.07524](https://arxiv.org/abs/2406.07524) · Nie et al. 2025, *Large Language Diffusion Models* (LLaDA), [arXiv:2502.09992](https://arxiv.org/abs/2502.09992) · Arriola et al. 2025, *Block Diffusion*, [arXiv:2503.09573](https://arxiv.org/abs/2503.09573) · Berglund et al. 2023, *The Reversal Curse*, [arXiv:2309.12288](https://arxiv.org/abs/2309.12288) · Peng et al. 2025, *How Efficient Are Diffusion Language Models?*, [arXiv:2510.18480](https://arxiv.org/abs/2510.18480) · DiffusionGemma Team 2026, *DiffusionGemma Technical Report*, [arXiv:2608.00146](https://arxiv.org/abs/2608.00146) · vLLM 2026, [*DiffusionGemma*](https://vllm.ai/blog/2026-06-10-diffusion-gemma) · Inception 2026, [*Mercury 3*](https://www.inceptionlabs.ai/blog/introducing-mercury-3) · Bruce Li 2026, [test of Mercury 3](https://hackernoon.com/the-ai-model-that-promised-to-crush-gpt-6-has-a-surprising-weakness)
- Who made this matters: an Anthropic model helps make this series, and Anthropic's models compete with some of those named here.

## Notes for the recording

- "until the something was something" is light, almost sung, with the same weight on both.
- "until the cup was empty" is read quite normally. The listener should trip over it.
- Words to listen to: LLaDA ("LAH-dah"), Renmin ("ren-min"), DiffusionGemma, "maths contest".
