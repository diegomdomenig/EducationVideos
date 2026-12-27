# 2.3 · No Peeking: The Causal Mask

- **Draft 2, after the audit, as recorded.** Narration is plain text and matches [`scenes/`](scenes)`*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- We trained nothing. The loss curves, the brick stacks and everything in section 2 are invented and carry the tag "illustration". The grids come from tables set by hand ([`experiments/mask.py`](experiments/mask.py)). The bars in section 7 are GPT-2 small's own. Sources are in [`FACTS.md`](FACTS.md).

**Objects that return**

- **The strip and the rivers** of 2.1, drawn by its `machine.py`.
- **The grid.** Rows ask, columns are looked at. Every square has a slate base. Bright means attention, an even pale grey means "may look", and night leaves a dark square with a faint red hatch.
- **The bright line.** One square to the right of the diagonal: first the cheat, then the exam.
- **The loss chart with its living stack.** Sixteen places for gold bricks, filled to the height of the curve.
- **Red** marks only what a word isn't allowed to see.

---

## 1 · Too good

*The strip and rivers of 2.1, with the first block and, for a moment, last video's formula. A fourteenth tile, "full", since the sentence is finished. White bars over every river.*

Let's train the machine, built from last video's formula exactly as we wrote it down, with nothing added. When we flew over it, we threw away every guess except the last one, which seemed like a waste.

*The next word lands over each set of bars. White arrows run down all thirteen rivers.*

This time the sentence is already finished, so we know what comes after every word, and we can score all thirteen guesses at once and pass the blame down from each of them.

*The bars fall into a column of sixteen places for bricks, at the left edge of the loss chart. A faint line shows "what we'd hope for". Tag: "illustration: a sketch, nothing was trained".*

I've sketched this run rather than trained it, but the trouble it's heading for is real. Training time runs across, and going up is the average surprise per word, with one gold brick for each bit.

At first the machine knows nothing and pays almost sixteen bricks a word. Then it learns which words are common, and the curve comes down the way we'd hope.

*The curve drops like a stone, and the stack with it.*

And then it falls off a cliff, and settles at a tenth of a brick.

*In the empty part of the chart: "our machine", a bar of 93% and a sliver of a brick. "GPT-2, full", a bar of 12% and three bricks.*

On paper that's a miracle, because a tenth of a bit is what you'd pay for giving the right word about ninety-three percent, again and again. GPT-2 gave "full" only twelve percent, which costs three bricks, and that was an easy one.

So before we celebrate, what would you check? You may have a suspicion already, but let's see if we can prove it.

*Title.*

## 2 · Three tests

*A pile of pages, highlighted line by line, and a stack with a sliver in it. A light reads line by line, and the stack answers each time. The pile slides away and a page with a gold edge comes in. The average stays at 0.1. Tag for the whole section: "illustration".*

With our letter machine, we learned to ask which text a loss was measured on, because a machine can learn its pages by heart. So let's give this one a page it has never seen, where a good memory won't help.

The loss stays where it was, so it isn't living off its memory, and perhaps it really is that good.

*The strip up to "was" and an empty tile. One tall bar: "was". It drops in, again and again, and the strip runs off to the left.*

Then let's ask it to write, and give it our sentence up to the word "was".

It says "was". And then it says "was" again, and again, and it never says anything else.

*A written page beside a blank one that fills with "was was was". Then a gold die tumbles, and words drop onto a running strip. Counter: up to 1,000 words.*

So it's brilliant on a page that's already written, and hopeless on a blank one. Let's try something that nobody could be brilliant at.

We draw a thousand words from the vocabulary with a roll of the dice, and set them in a row.

*Two stacks: "the best any guesser can do", 15.6, and "our machine", empty, with a question mark.*

There's nothing here to understand, and no guesser, however clever, can expect to pay less than nearly sixteen bricks a word. So what will our machine pay?

**[pause, three seconds]**

*A sliver, with a flash of light.*

It pays next to nothing.

*Face-down tiles. From each open tile a beam reaches to the next one and turns it over.*

Skill can't explain that, because the only way to know how the dice fell is to have looked.

## 3 · The bright line

*Into the gallery of block 1, which gives way to the 13 × 13 grid. Beside it, the row being talked about as two large tiles with a beam.*

So let's see where its words are looking. This is the grid from last time, grown to thirteen words, with a row for every word that asks and a column for every word it can look at. In the row of "poured", nearly all the attention goes to "water".

*Row after row lights up: a bright line, one step to the right of the diagonal.*

The other rows do the same. "Bottle" looks at "into", "until" looks at "the", and together they draw a bright line, one step to the right of the diagonal.

Each word is looking at the very word that we've asked it to guess.

*Three large words with their rivers and places. An orange query, "place 3?", meets a teal key, "place 3". A violet block, "water", comes back and goes up the river of "poured".*

That isn't even hard to do, because each word was told its place at the bottom of the machine. So its query can ask for whoever stands one place further on, and the value hands over which word that is.

*The grid scattered at random, with a small loss curve. As the curve falls off its cliff, the scatter snaps into the bright line.*

I set those tables by hand, and more than ninety-nine percent of the attention landed on the next word. In training nobody has to think of it, because the blame only ever asks for a lower loss, and this is a very short way there.

*Only the last row. Its query reaches for an empty place and comes back as a loop.*

The grid also explains the stutter, if you look at the last row. "Was" asks for the word one place further on, but nobody's there, so the best match it can find is itself.

It's the one word that can't cheat, and when a machine writes, the last river is the only one we use.

## 4 · Cover the answers

*Night comes in from the upper right and stops at the diagonal. The bright line goes out. What's left turns an even, pale grey: "may look".*

So let's cover the answers. Each word may look at itself and at everything before it, and never at anything that comes after.

*An arrow from "later" back to "before", crossed out.*

This is called a causal mask, since what comes later isn't allowed to act on what came before.

*2.2's five words. The row of "into": 2, −1, 2, −3, 0, and its bars: 46%, 2%, 46%, 0%, 6%.*

But how do you stop a word from looking? Take "into", from the five words we worked out by hand. It scores two with "bottle", and also two with "cup", which happens to be the next word. So after the softmax, they get forty-six percent each.

*The shares as one long bar. Three pieces fall away: "only 48% left". The rest stretches.*

We could cut away everything to the right now, but then we'd be left with less than half of the attention, and the shares are supposed to add up to one. We could stretch what's left until it does. But the softmax does that kind of sharing out anyway.

*Back at the scores. −∞ over three of them, then e to the score, then 95% and 5%.*

So it's neater to step in a moment earlier, while they're still scores, and write minus infinity over the forbidden ones. When e is raised to that, nothing is left, and the whole hundred percent is shared among the words that remain. "Bottle" gets ninety-five, and "into" keeps five.

*A lit sheet: Vaswani et al. 2017, page 5. "(setting to −∞)" and "illegal connections" get the marker.*

The 2017 paper does exactly this in the half of its machine that writes, and it has a lovely name for the squares in the dark, which it calls "illegal connections".

*The last river, with dashed outlines to its right: "not written yet". Then the first river, with everything to its right in the dark.*

You might worry that we've made the machine weaker. For the river that does the writing we haven't, because the words to its right don't exist yet.

The earlier rivers do give something up, and in a moment we'll see what.

## 5 · One sentence, thirteen exercises

*The grid under its night, with a fourteenth column. Rows 1 and 2 are read out as strips with an empty gold tile.*

Now look at the squares that are left. The first row sees only "She", and has to guess "poured". The second sees "She poured", and has to guess "water". Every row is the beginning of our sentence, cut off in a different place.

*The shot to remember. The rows move apart. In each, the square after the last word has a gold rim: exactly where the bright line was. Bars grow out of all thirteen at once, and the thirteen answers drop onto the squares together. No narration.*

**[pause, five seconds]**

*"the cheat" turns into "the exam".*

Those are the squares where the machine used to look, and now they're the questions.

*A block of 2.1's machine and a counter. Thirteen pieces of the sentence rise through it, one by one. Then the whole sentence, once.*

Without the mask, we'd have to do that by hand, cutting the sentence after every word and sending each piece through on its own, which makes thirteen trips. With it, one trip is enough.

*Two texts, one that stops after "water" and one that goes on. Above "water", the same numbers.*

The river over "water" can't tell whether the text goes on or stops there, so it works out exactly what it would have worked out for the short piece alone.

*The staircase grows from 13 steps to 1,000.*

So scoring every guess at once is fine after all, and it scales. A text of a thousand tokens gives us about a thousand exercises, all marked in a single pass.

*Above, seven words that light up one by one: "when it writes". Below, the same words light up all at once, with beams to the left: "when it trains".*

When people say that such a model goes from left to right, one word at a time, that's true of how it writes. But in training all the words go in together, and the mask only decides who may look at whom.

## 6 · What does "it" mean?

*A two-handled trophy and an upright, soft travel case with a tag, which looks nothing like the lamps of 1.7. Citation: "after Levesque, Davis and Morgenstern 2012".*

I said that the earlier rivers give something up, and I think you can work out what it is.

Here's a well-known test of common sense, with a real suitcase this time, and not our memory.

*The trophy is lowered into the case and sticks out.*

"The trophy didn't fit in the suitcase because it was too big." So what was too big?

*Gold outlines around "it" and the trophy. The last tile flips, and the outline moves to the case. The drawing stays the same.*

It was the trophy. But if you change the last word to "small", it's the suitcase.

*Rivers over every word, with a red wall to the right of "it". Its river searches to the left and is left with two: "trophy" and "suitcase".*

Now our machine takes in this sentence, with its mask on. In the river above the word "it", can it have worked out which one is meant?

**[pause, four seconds]**

*A beam towards "big" stops at the wall. Then both sentences, one above the other, and the same numbers over both "it"s. Then two pairs of scales, leaning the same way.*

It can't, because the answer hangs on the last word, and that's in the dark. Up to "it", the two sentences are the same, so the two rivers are the same as well, digit for digit, in every block. The machine may lean towards one of the two, but it has to lean the same way both times.

*A pencil arrow from "big" back to "it", for us, and crossed out for the machine. Then beams from "big" to "trophy", "suitcase" and "it".*

You and I would go back and correct our idea of "it", but the machine never goes back.

If it works out the puzzle at all, it does so further on, in the river over "big" or in one after it, which can see the trophy, the suitcase and "it".

*The sentence's grid. A last row and column are added, and the earlier rows stand still. A gold square runs along the new row only.*

So with the mask on, a word's river never depends on what comes after it, and when the text grows, nothing that's already there has to change. Keep that in mind, because later on it will save us a great deal of work.

## 7 · The worse machine

*The first chart, with the old curve in grey and a new one that stays above it.*

Let's train the machine once more, with the mask on. The curve comes down, slows, and stays several bricks above the first one, so going by the chart alone, we've built a much worse machine.

*Two stacks for the random words: a sliver, and a full one.*

But on random words it pays the full price, as an honest guesser should.

*Five restless grey bars settle into GPT-2's real ones over "was": full 11.8%, empty 8.5%, filled 4.4%, completely 3.9%, clear 3.3%.*

And at the end of our sentence, a machine trained like this does have something to say. GPT-2 was trained with a mask, and its favourite is "full".

*Two grids: "reads the answer", "has to guess it".*

The first machine only had a better score because it was playing a different game. So when a result looks too good, it's worth asking what the machine could see.

*The formula with a dashed hole where the division belongs. Below it, ten scores that keep growing, and their shares, which tip over into one spike.*

There's still a hole in our formula, where the paper divides by something and we didn't. It looks like a detail, but as the lists of numbers get longer, that softmax gets more and more sure of itself, and sometimes it has no reason to be.

*End card: "Next: Turning Down the Volume".*

---

## For the video description

- **Look back:** in 1.1, why can no guesser get the surprise on ordinary text down to zero?
- **Pause and check:** in the five-word example, the first "cup" has scores of 2, −1, 4, −4 and 1. What are its shares once the mask is on? (About 12%, 1% and 88%.)
- **Try it:** train a tiny model without the mask, admire the loss, then ask it to write something.
- **Fine print:** we say "word" where models use tokens. The loss curves are invented. The cheating grid comes from tables we set by hand, to show that one layer of attention is enough. The last word of each training text can't cheat, so the loss without a mask stays a little above zero, and it needs a long text to get near a tenth. The thirteen exercises overlap, so they're worth less than thirteen separate sentences. In real training the text is one token longer than the row of rivers, so that the last river has an answer too. The 2017 translator uses the mask only in the half that writes; the half that reads the source sentence may look both ways, because nobody asks it to guess that sentence. Models such as BERT leave the mask off and play a different guessing game (2.13). GPT-2 small fails the trophy puzzle, even with the noun in place of "it".
- **Read a page:** page 5 of *Attention Is All You Need*, from "Similarly, self-attention layers in the decoder".
- **Papers:** Vaswani et al. 2017, *Attention Is All You Need*, [arXiv:1706.03762](https://arxiv.org/abs/1706.03762) · Levesque, Davis and Morgenstern 2012, [*The Winograd Schema Challenge*](https://cdn.aaai.org/ocs/4492/4492-21843-1-PB.pdf) · Radford et al. 2019, [*Language Models are Unsupervised Multitask Learners*](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf)
