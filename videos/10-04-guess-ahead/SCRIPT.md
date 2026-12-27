# 10.4 · Guess Ahead: Speculative Decoding

- **Draft 2, after the audit.** Narration is plain text and matches [`scenes/`](scenes)`*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- The two sets of bars, the four-word draft and the "four out of five" are invented and carry the tag "illustration". The counts that follow from them are worked out and played through in [`experiments/leftover.py`](experiments/leftover.py), with the results in [`data/leftover.json`](data/leftover.json). We timed nothing: every measured speed is from a paper or a company, named on screen and sourced in [`FACTS.md`](FACTS.md).

**The thread.** A big model wrote thirty-seven tokens in nine runs, because a much smaller one had guessed most of them, and still the text is exactly as likely as if the big one had written it alone. Checking is cheap for the reason in 10.1: five words can share one trip to the pantry. What makes it exact is what happens after a rejected guess. The obvious repair goes wrong, the count shows why, and the viewer finds the right one: draw only from what's still missing, which is always just as much as was thrown away.

**Objects that run through the video**

- **Pencil and ink.** A guessed word is a grey tile with a dashed outline. A settled word is the usual solid light tile. A rejected guess gets a red stroke and is rubbed out.
- **Two towers.** The big one of 2.10 and 10.1, and beside it a small one with a tiny door of its own.
- **The door, the chef and the time bar** of 10.1, with the same numbers on the same chip.
- **The hundred tiles.** Three bars, *full*, *empty*, *gone*, each a stack of square tiles, one for each of a hundred tries. The small model's tiles are pencil grey. The big model's bars are three white outlines, and they never move: they are the line that has to be reached. This is **the shot to remember**: forty tiles lift off the top of *full*, pour across the frame like water, and fill the two gaps exactly to the brim.
- **Colours.** Blue is only the river. White is the big model's probability. Gold marks the surprises: nine runs, 56, and the perfect fit. Red marks rejected guesses.

---

## 1 · Nine trips

*Within half a second: large tiles across the frame, flickering in pencil grey ahead of the pen, as at the end of 10.3. A flash, and the first five land in ink: "japan ' s benchmark n". The sentence grows line by line, and a counter of tokens runs with it. Corner: "Leviathan et al., 2022, Figure 1".*

Here's a sentence about the Tokyo stock market that a language model wrote at Google in 2022. It took thirty-seven tokens, counting the one that says stop, and since these models write one token at a time, the whole network should have had to run thirty-seven times.

*The thirty-seven tiles are counted, then the nine runs light up one after another, and a large 9 stands in gold.*

It ran nine times.

*Twenty-nine tiles turn to pencil grey. Eight stay in ink. The camera goes close, and above each hangs the word it replaced, struck through in red: "bond", ",", ".", ",", "0", "5", ".", "tokyo". Corner: "our count from the figure. The paper says 38, with the start mark".*

Twenty-nine of the tokens were guessed by a second model, sixteen times smaller, and the big one looked them over and replaced the other eight.

*Pencil and ink melt into the same light until nobody could tell them apart.*

You'd think the text must have suffered. But the authors say that nothing has changed, and that this sentence was exactly as likely to come out as if the big model had written every word alone. How can that be?

**[pause, two seconds. Title.]**

## 2 · Five words on one trip

*The tower of 10.1 between its two columns, door and chef. One river waits on every floor. The door's column is full, the chef's is dark.*

We know why writing is so slow. For every new word, all of the model's weights have to come through a narrow door, and if you're alone, the chef spends nearly the whole trip waiting.

*Strangers' rivers step in beside yours, one after another, then fade. The empty places stay open.*

While the weights are there, it costs next to nothing to use them for another word, and that's why strangers can share a trip. So why don't you fill the empty seats with your own next words?

*A strip of tiles: "into the cup", then four blank tiles, each hanging by a thread from the one before it.*

The trouble is that you don't have them yet, because each word depends on the one before. But suppose somebody handed you a guess.

*The small tower beside it pulses four times, quickly, and four pencil tiles fill in:* until · it · was · full.

A small model, with a hundredth of the weights, is so quick that it can run ahead and pencil in the next four. Some of them may be wrong, but now the big model has something to read, and reading is what it's fast at.

*"cup" and the four pencil words slide under the big tower. Five rivers rise together, one flash of weights on every floor. Below, the time bar: five white scratches on the grey. "4.8 ms".*

Together with the last word we're sure of, that makes five. They all go up on a single trip, which is no longer than before, since with five words, the chef is busy for less than two percent of it.

*The strip, large. Over each of the five words stand white bars for what should come next, joined to it by a chain. "it" is pulled out for a moment, and all the bars to its right go dark. It comes back, and they light up again.*

And when a model reads, it has an opinion at every word about what should come next. So for each guess, we find out how likely the big model would have been to write it, taking the guesses before it for granted.

Now we only have to decide which may stay.

## 3 · Which ones would you keep?

*A strip of pencil tiles with the words out of focus. Above each tile bars, only the tallest is lit. Three match and turn to ink. The fourth gets a red stroke, and another tile drops in from the tallest bar.*

If the big model always takes its favourite word, that's easy. We keep the guesses as long as they're its favourites, and at the first one that isn't, we put in the favourite instead.

*Two bars of almost the same height, very close. Their tops tremble, and for a moment the other one is ahead.*

On paper, that gives the same text, word for word, though in a real computer, rounding can still tip a close call.

*The gold ball of 1.4 hops over the bars, mostly over the favourites.*

But usually we roll dice, and then there isn't one right word, only chances. So when is a guess right?

*The sentence, large, in pencil with an empty tile; it lights up as it is read. Three stacks of pencil tiles grow: full 80, empty 10, gone 10. Tag: "illustration".*

Let's look at a single place, with numbers I've made up. "She poured water from the bottle into the cup until it was", and then comes a word. The small model thinks of the cup, and says "full" eighty times out of a hundred.

*Over them, the big model's bars as white outlines: 40, 40, 20.*

The big model has noticed that "it" could just as well be the bottle, so it gives "full" and "empty" forty each, and the last twenty go to "gone", in case it's the water.

*The hundred tiles shimmer one after another. The upper half of "full" sticks out of its outline and blinks.*

Imagine that we come to this place a hundred times. The small model pencils in "full" eighty times, and if they all stay, we'll read it twice as often as the big model would have written it. What would you do about that?

**[pause, three seconds]**

*Coins flip over the eighty tiles. Forty turn to ink and sink to the bottom of the outline. Forty get a red stroke and rise out of it.*

We only want forty of those eighty, so let's flip a coin for each, and rub it out if it's tails.

*The two short stacks turn to ink. Then the rule beside "full": 40 over 80, one half.*

"Empty" and "gone" can always stay, because the small model says them less often than we'd like. So for any word, the chance of staying is the big model's bar divided by the small one's, or certain if the big one is taller.

## 4 · Forty empty places

*Sixty ink tiles in the outlines, and above them a cloud of forty blank tiles.*

So sixty places are settled, and forty are empty. The obvious thing is to roll the big model's dice for those, forty, forty, twenty, and write down whatever comes up. Does that give us the big model's text?

**[pause, four seconds. The blank tiles fall, 16 on "full", 16 on "empty", 8 on "gone". "full" climbs past its outline.]**

*The number over "full" turns gold: 56. Then the sixteen glow red on top of the forty.*

In those empty places, we can expect "full" to come up another sixteen times. Together with the forty that we kept, that makes fifty-six, and the big model wanted forty.

What went wrong is that "full" had already had its share. The coin left us exactly as many as we needed, and then we put the word back on the dice.

*The sixteen, sixteen and eight fly back up into the cloud. The empty part of each outline begins to glow: nothing at "full", thirty at "empty", ten at "gone".*

So let's look at what's still missing. "Full" has all it needs. "Empty" has ten and should have forty, so it's thirty short, and "gone" is short by ten.

**[pause, three seconds]**

*"30 + 10 = 40" in gold, beside the cloud of forty.*

Thirty and ten make forty, and that's exactly how many we rubbed out.

*Both sets of bars, side by side, melt into two columns of the same height: 100 and 100.*

It has to be, because both sets of bars add up to a hundred, so whatever extra the small model gives to one word, it takes away from the others.

*The shot to remember. The forty lie on top of "full" again. They lift off, turn over and pour across the frame in an arc, into the gap over "empty" and the gap over "gone", and both fill exactly to the white line. The outlines flash gold. No narration.*

**[pause, seven seconds]**

*The thirty and the ten light up in turn: 10 + 30 = 40, 10 + 10 = 20.*

Thirty of the places we rubbed out go to "empty", which had ten and now has its forty, and ten go to "gone", which makes twenty.

So after a rejection, we roll only for what's missing, three to one for "empty" over "gone", and never "full".

*One tile, one coin, one ball. Then a million, sped up: the three bars tremble and stand still on the outlines, 40.0, 40.0, 20.0.*

In real life we're here only once, but one coin and one roll are enough, because the chances are the same. I had a computer play it a million times, and to the nearest tenth of a percent, it came out at forty, forty and twenty.

## 5 · What if the helper is hopeless?

*A few tiles turn over first. The outlines don't move. The pencil tiles stack up differently: full 5, empty 5, gone 90, far out of its outline.*

Suppose the small model is hopeless, and says "gone" ninety times out of a hundred. Would that spoil the text?

**[pause, two seconds]**

*Seventy tiles get a red stroke, lift off as a huge cloud and pour into two deep gaps, up to the same white line. A light runs over the three finished bars.*

We'd rub out seventy of them, and the gaps would be much larger, but we'd fill them up to the same line. So a bad helper costs us time, and that's all it can do.

## 6 · How far does a trip get you?

*The strip with the chain and its bars. "until" and "it" turn to ink, "was" gets a red stroke, and "overflowed" drops in. The chain breaks: "full" and its bars crumble, although nobody has found a fault with them.*

So we go through our four guesses from the left, and at the first one that fails, we roll for what's missing. Everything behind it goes as well, even if it was good, because those guesses, and the big model's opinions of them, were about a text that doesn't exist any more.

*Bars at one word fill to their line, then at the next, and the next, like locks on a canal.*

That way, each word gets exactly the chance that the big model would have given it. The dice fall differently, so you won't see the same text, but every possible text is as likely as before.

*Two strips. Above, the first guess fails: one word. Below, all four hold, and from the bars over the last one a fifth drops.*

So even the worst trip brings one new word. On the best one, all four stay, and since the big model has an opinion after the last one too, that gives you a fifth.

*Five large tiles, one of them struck: four out of five hold. Then five solid columns: 1, 0.8, 0.64, 0.51, 0.41. They stack into a single one: 3.4. Tag: "illustration: each guess holds four times out of five, independently".*

Let's say four out of five guesses hold, whatever happened to the others. One word is certain. For a second one, the first guess has to hold, for a third one, two in a row, and so on. Add it all up, and a trip brings about three point four words, on average.

*Two strips of tiles write themselves in slow motion, at the measured speeds: 14.1 ms a word, and 5.7 ms a word in bursts. Corner: "Chen et al., 2023, on computer code". Then Google's pair as a line on screen: "×2.3 to ×3.4, Leviathan et al.".*

Guessing takes time as well. When a team at DeepMind tried it, their big model needed fourteen thousandths of a second for a word, and the helper nearly two for each guess. They ended up about two to two and a half times as fast.

*The small tower dissolves. At the top of the big one, four sets of bars open instead of one. Corner: "Gloeckle et al., 2024".*

You can even do without the helper. A group at Meta trained a model to predict the next four words at once, so that every trip checks the last guesses and makes new ones. On computer code, it was three times as fast.

## 7 · Whose seats are they?

*The tower between its columns, your five rivers in it, much room beside them, the chef's column nearly dark.*

I've been generous, though, when I said that the seats next to you were empty.

*Rivers from strangers fill the tower to the edge, and the chef's column climbs to the top. Your guesses turn pencil grey among them.*

On a busy server, strangers sit there, each with a word that's certain to be needed, while yours are only guesses. Of the five words that the chef chops for you, fewer than three and a half count, on average.

*The chef, knives flying. Tiles with red strokes pile up at the end of the board.*

While there's nothing else to do, nobody minds, but once the chef is busy, every guess we throw away has cost somebody else time.

*Pages of notes flicker behind the name vLLM. Then three pairs of solid bars, seconds for an answer, without guesses on the left in white, with guesses on the right in grey: at 1, 8 and 10 requests a second. The pencil bar starts much shorter, draws level, and shoots past. Corner: "vLLM, October 2024 · Llama 3 70B, four H100 · heights read off their chart".*

In 2024, the people behind vLLM and its pages measured it. With one question coming in every second, answers came up to one and a half times as fast with guessing. At eight a second, it hardly made a difference, and at ten, they took one point four times as long.

*The three questions, each beside its picture: the tower, the chip, the guessed tiles. Then Meta's flat line: three times as fast, from 1 to 42 texts. Its end is open, dashed, with a question mark. Corner: "Gloeckle et al., 2024, Figure S10".*

Where that turns around depends on the model, the chip, and how often the guesses hold. In Meta's test, with forty-two texts on board, it hadn't happened yet.

## 8 · What still has to be carried

*The sentence of section 1 comes back, pencil and ink. A wave of white light runs over it, and every tile is the same.*

So that's how a big model can write thirty-seven tokens in nine trips. A small one makes suggestions, and a rule for what's missing keeps every trace of it out of the text.

*The door. The grey weights come through, and behind them your teal and violet basket. Close by, its keys and values. Five rivers share it. The trips thin out.*

One more thing comes along on every trip: your notes, the keys and values of the whole conversation. Your five words can share them, which five strangers couldn't do, and with fewer trips, they're fetched less often.

*But the basket keeps growing, until it's as tall as the sixteen grey blocks, and jams in the door. Behind it, the tower goes dark. Tag: "illustration".*

But that doesn't make them any smaller. They have to be kept for as long as you go on talking, and they grow with every word. So can we write smaller notes?

*End card: "Next: Shrinking the Memory".*

---

## For the video description

- **Look back:** in 10.1, why is a page read in the time of about three written words? And in 2.3, why does a model that reads a text have a guess after every single word?
- **Pause and check:** the big model says 50, 30, 20 and the small one 70, 10, 20. How many guesses stay, and what do you roll for after a rejection? (80 stay. Of the 70, you keep 50. The second word is 20 short, the others nothing, so after a rejection it's always the second word.)
- **Predict it:** four out of five guesses hold. How many words does a trip bring at most, however far ahead you guess? (Five on average: 1 + 0.8 + 0.64 + … never gets past 5.)
- **Try it:** write the rule in a few lines and play it a million times, once with what's missing and once rolling the big model's whole bars again after a rejection. Our version is [`leftover.py`](experiments/leftover.py).
- **The proof in two lines:** a word is kept with the smaller of the two chances, min(big, small). What's added after a rejection is big − min(big, small). Together that's big. What's missing adds up to exactly the share that was rejected, so nothing has to be stretched.
- **Its cousin:** this is close to rejection sampling, an old method from statistics. There you'd throw a failed guess away and start again with the same guesser, until one is accepted. Here you roll at most once more, for what's missing, so a trip never comes back empty.
- **Fine print:** "the same text, word for word" holds on paper, when the big model always takes its favourite word. In a real computer, reading five words at once can change the last digits of the sums (1.4), and with them now and then a word; DeepMind's team says so too. We say "word" where models use tokens. The big model takes up five words because the last settled one hasn't been read yet. The small model must use the same vocabulary, and both models' bars must be cut and turned in the same way before they're compared (1.4).
- **Thirty-seven or thirty-eight?** The paper says 38 tokens for its example. We counted the marks in its figure: 29 accepted guesses, 8 replacements and the start mark, which nobody has to write. The two models were small test models, with 97 and 6 million weights.
- **About the 3.4:** 1 + 0.8 + 0.64 + 0.512 + 0.41 = 3.36. It assumes that every guess holds with the same chance, whatever happened to the others, and it leaves out the time for guessing. In real text, easy and hard words come in clumps. Google's authors make the same assumption and call it simplifying.
- **About the trip:** the 4.8 thousandths of a second are for the small model and the one chip of 10.1, at their best. Five words are 0.08 thousandths of chopping.
- **How much faster?** DeepMind: ×1.9 to ×2.5, with 70 billion weights and a helper of 4 billion. Google: ×2.3 to ×3.4, with 11 billion and a helper of 77 million, on translations and summaries. Both for one text at a time. Meta's model predicts its own next words, was tested on batches of up to 42 texts, and always took its favourite word. That's a test in batches, not a server where questions keep coming in, so it doesn't show where the gain would end.
- **On a busy server:** vLLM's makers wrote in 2024 that they planned to guess less when the load is high.
- **Where the guesses can come from:** a small model, extra outputs on the big one, or plain copying. When a model sums up a text or edits code, the next words are often already in the prompt.
- **How often do guesses hold?** In Google's tests with a small model as the helper, between about half and nine in ten.
- **Read a page:** page 11 of Leviathan et al., Appendix A.1. It's the whole proof, and you've already seen it with tiles.
- **Papers:** Leviathan, Kalman & Matias 2022, *Fast Inference from Transformers via Speculative Decoding*, [arXiv:2211.17192](https://arxiv.org/abs/2211.17192) · Chen et al. 2023, *Accelerating Large Language Model Decoding with Speculative Sampling*, [arXiv:2302.01318](https://arxiv.org/abs/2302.01318) · Gloeckle et al. 2024, *Better & Faster Large Language Models via Multi-token Prediction*, [arXiv:2404.19737](https://arxiv.org/abs/2404.19737) · vLLM team 2024, [*How Speculative Decoding Boosts vLLM Performance*](https://vllm.ai/blog/2024-10-17-spec-decode)
