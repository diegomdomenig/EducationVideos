# 2.3 · No Peeking: The Causal Mask

- **Draft 1.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- We trained nothing. The loss curves, the brick stacks beside them and the cheating machine's bars are invented and carry the tag "illustration". The grids are computed in [`experiments/mask.py`](experiments/mask.py) from tables set by hand and carry "illustration: tables set by hand". The bars in section 7 are GPT-2 small's own. Sources are in [`FACTS.md`](FACTS.md).

**Objects that return**

- **The strip, the rivers and the bars** of 2.1. The strip has fourteen tiles here, since the finished sentence ends in "full".
- **The grid.** 2.2's grid, now 13 × 13. Rows are the words that ask, top to bottom; columns are the words they look at, left to right. A bright square is a lot of attention.
- **The bright line.** One square to the right of the diagonal in every row. It's the cheat.
- **The night.** A dark triangle that covers everything above the diagonal. Its lit half then comes apart into a staircase of thirteen exercises. This is the shot to remember, in section 5.
- **The loss chart.** One axis from section 1 to the end, so the two curves can be compared. Gold bricks are bits, as in 1.1.
- **Red** marks only what a word isn't allowed to see.

---

## 1 · Too good

*Within half a second: the strip with fourteen tiles,* She poured water from the bottle into the cup until the cup was full, *and thirteen rivers rising from all but the last. On top of each river, small white bars. Then the next word drops into place over each set of bars:* poured, water, from … full.

Let's train the machine. When we flew over it, we threw away every guess except the last one, which seemed like a waste. But this time the sentence is already finished, so we know what comes after every word, and we can score all thirteen guesses at once and pass the blame down from each of them.

*The machine shrinks to the left. A chart opens. Across: "training". Up: "surprise per word, in bits", marked with gold bricks from 0 to 16. A white curve starts at 15.6. Tag: "illustration".*

I've drawn this curve rather than measured it, but it's how the loss might go. Training time runs across, and going up is the average surprise per word, with one gold brick for each bit. At first the machine knows nothing and pays almost sixteen bricks a word. Then it learns which words are common, and the curve comes down the way we'd hope.

*The curve bends, starts to flatten near 8, then drops like a stone and lies flat just above zero.*

**[pause, two seconds]**

And then it falls off a cliff, and settles at a tenth of a brick.

*Beside the flat curve: "0.1 bits ≈ 93% on the right word". Next to it, 2.1's bars: "full" 12%, a stack of three bricks.*

On paper that's a miracle, because a tenth of a bit is what you'd pay for giving the right word ninety-three percent, every single time. GPT-2 gave "full" only twelve percent, which costs three bricks, and that was an easy one. So before we celebrate, what would you check?

*Title.*

## 2 · Two tests

*The training pages, in a pile. One slides out and is swapped for a page with a different edge: "never seen". A brick stack stands beside it. Tag, for this whole section: "illustration".*

With our letter machine, we learned to ask which text a low loss was measured on, because a machine can learn its pages by heart. So let's give this one a page it has never seen, where a good memory won't help.

*The stack stands still. The curve runs on, flat.*

The loss stays where it was, so it hasn't memorised anything, and perhaps it really is that good.

*A twenty-sided die rolls, and tiles drop out one by one:* lantern · of · seven · although · Tuesday · grip ·

Then let's make the job impossible, by drawing words from the vocabulary with a roll of the dice and setting them in a row. There's nothing here to understand, and no guesser, however clever, can expect to pay less than nearly sixteen bricks a word. What will our machine pay?

*A stack of nearly sixteen bricks, dashed: "the best anyone can do". Beside it an empty place for the machine's own stack.* **[pause, three seconds]** *A sliver appears: 0.1.*

It still pays a tenth, and skill can't explain that, because the only way to know how the dice fell is to have looked.

*The strip again, ending in "was", and an empty tile. Low, nearly equal bars over it:* the · , · of · and · a. *Tag: "illustration".*

There's another strange thing, too. If we ask it to write, and give it our sentence up to "was", the machine that never misses has nothing sensible to say.

## 3 · The bright line

*The first block's gallery opens, and its beams fold down into the 13 × 13 grid. Words down the side and along the top. The row "poured" lights up: one bright square under "water".*

So let's see where its words are looking. This is the grid from last time, grown to thirteen words, with a row for every word that asks and a column for every word it can look at. In the row of "poured", nearly all the attention goes to "water".

*Row after row lights up, top to bottom, slowly and then faster. A bright line, one step to the right of the diagonal.*

**[pause, two seconds]**

The other rows do the same. "Bottle" looks at "into", "the" looks at "cup", and together they draw a bright line, one step to the right of the diagonal. Every word is looking at the very word that we've asked it to guess.

*On one row: an orange query with the label "place + 1", a teal key "place 3", a violet block "water" sliding back along the beam and up the river into the bars.*

That isn't even hard to do, because each word was told its place at the bottom of the machine. So its query can ask for whoever stands one place further on, and the value hands over which word that is. I set those tables by hand, and more than ninety-nine percent of the attention landed on the next word. In training nobody has to think of it, because the blame only ever asks for a lower loss, and this is the shortest way there.

*The last row, "was". The bright line has run out of the grid; the row only lights its own square. Its river turns gold at the edge, the others dim.*

The grid also explains the bad writing, if you look at the last row. "Was" has nobody to its right, so it's the one word that can't cheat, and when a machine writes, the last river is the only one we use.

## 4 · Cover the answers

*The grid, bright line glowing. A dark triangle comes in from the upper right, like night falling over a map, and stops at the diagonal. The bright line goes out, square by square, with a red flicker.*

So let's cover the answers. Each word may look at itself and at everything before it, and never at anything that comes after.

**[pause, two seconds]**

*Label: "causal mask".*

This is called a causal mask, since what comes later isn't allowed to act on what came before. But how do you stop a word from looking?

*The five words of 2.2:* bottle · into · cup · until · cup. *The row of "into" with scores 2, −1, 2, −3, 0. Softmax: 46%, 2%, 46%, 0%, 6%. "cup" pulses.*

Take "into", from the five words we worked out by hand. It scores two with "bottle", and also two with "cup", which happens to be the next word. So after the softmax, they get forty-six percent each.

*The three shares to the right are cut off. What remains is a bar less than half full: "48%". The pieces go back.*

We could cut away everything to the right now, but then we'd be left with less than half of the attention, and the shares are supposed to add up to one.

*One step back, at the scores. The three on the right are overwritten with −∞. They pass through e to the score and come out as 0. The softmax fills the row: 95%, 5%, 0, 0, 0.*

So we step in earlier, while they're still scores, and write minus infinity over the forbidden ones. The softmax raises e to that power, which gives nought, and then shares out the whole hundred percent among the words that are left. "Bottle" gets ninety-five percent, and "into" keeps five.

*A lit sheet: Vaswani et al. 2017, page 5, section 3.2.3. The words "illegal connections" and "setting to −∞" highlighted.*

The 2017 paper does exactly this in the half of its machine that writes, and it has a lovely name for the squares in the dark, which it calls "illegal connections".

*The writing machine: the last river, and to its right only empty black. The mask slides over the black and changes nothing.*

You might worry that we've made the machine weaker. But when it's writing, the words to its right don't exist yet, so all we've taken away is something it could never have had when it mattered.

## 5 · One sentence, thirteen exercises

*The grid under its night. Only the lower left triangle is lit. Row 1 glows, then 2, then 3, each read out as a strip with an empty tile:* She ▢ · She poured ▢ · She poured water ▢.

Now look at the part that's still lit. The first row sees only "She", and has to guess "poured". The second sees "She poured", and has to guess "water". Every row is the beginning of our sentence, cut off in a different place.

*The shot to remember. The lit rows come loose from the grid and slide apart, one above the other, and their squares turn into word tiles: a staircase of thirteen beginnings, each ending in an empty tile. Bars rise over all thirteen at once, and the thirteen answers drop in together. No narration.*

**[pause, four seconds]**

Without the mask, we'd have to do that by hand, cutting the sentence after every word and sending each piece through on its own, thirteen trips in all. With it, one trip is enough. The river over "water" can't tell whether the text goes on or stops there, so it works out exactly what it would have worked out for the short piece alone.

*The view pulls back. The staircase grows from 13 steps to 1,000 and becomes a smooth lit triangle, with a fringe of small bars along its edge.*

So the greedy idea we started with is fine after all, and it scales. A text of a thousand tokens gives us about a thousand exercises, all marked in a single pass.

*The machine from 2.1. A white light starts to run along the strip from left to right, and goes out. All rivers light up at once. The night triangle lies over the gallery.*

People often say that a model like this reads from left to right, one word at a time, but when it trains, that isn't what happens. All the words go in together, and the mask only decides who may look at whom.

## 6 · What does "it" mean?

*A new strip:* The trophy didn't fit in the suitcase because it was too big. *Above it, a plain drawing of a gold cup and a travel case with a handle and straps. It must not look like 1.7's row of lamps. Citation: "after Levesque et al. 2012".*

That rule has a consequence, and I think you can find it yourself. Here's a well-known test of common sense: "The trophy didn't fit in the suitcase because it was too big." So what was too big?

*An arc from "it" to the trophy. The last tile flips to "small", and the arc swings to the suitcase. Then the arc fades.*

It was the trophy, but if you change the last word to "small", it's the suitcase. Now our machine takes in this sentence, with its mask on. In the river above the word "it", can it have worked out which one is meant?

*The river over "it" with a gold edge, and a question mark at its top.* **[pause, four seconds]**

*Two copies, "big" and "small", one above the other. Everything right of "it" goes dark in both. What's left is the same, tile for tile. The two rivers slide over each other and match all the way up.*

It can't, because the answer hangs on the last word, and that's in the dark. Up to "it", the two sentences are the same, so the two rivers are the same as well, digit for digit, in every block. The machine may lean towards one of them, but it has to lean the same way both times.

*The dark lifts from the last tile. From "big", three beams go back: to "it", "trophy", "suitcase". The river over "it" stays as it was.*

You and I would go back and correct our idea of "it", but the machine never goes back. If it works out the puzzle at all, it does so further on, in the river over "big", which can see the trophy, the suitcase and "it".

*The grid of this sentence, night over it. A new row and column are added at the end; every earlier row stands still.*

So a word's river never depends on what comes after it, and when the text grows, nothing that's already there has to change. Keep that in mind, because later on it will save us a great deal of work.

## 7 · The worse machine

*The chart of section 1, same axes, with the cheating curve in grey. A second, white curve starts at 15.6, falls beside it, and goes its own way where the other one drops. It bends slowly and ends near 6. Tag: "illustration".*

Let's train it once more, with the mask on. The curve comes down, slows, and stays several bricks above the first one, so going by the chart alone, we've built a much worse machine.

*Two empty places again. Random words: a full stack of nearly sixteen. Then the strip ending in "was", and the bars of 2.1 rise:* full 11.8%, empty 8.5%, filled 4.4%. *Tag: "GPT-2 small, 2019".*

But on random words it pays the full price, as anybody should. And at the end of our sentence, a machine trained like this does have something to say. GPT-2 was trained with a mask, and its favourite is "full".

*Both curves. The grey one turns into the bright line and is covered by the night.*

The first machine only had a better score because it was playing a different game. So when a result looks too good, it's worth asking what the machine could see.

*The formula* softmax(Q Kᵀ) V *with the small grey ring from 2.2, where a piece is missing. One row of a grid beside it: soft shares, which sharpen until a single square is left.*

There's still a hole in our formula, where the paper divides by something and we didn't. It looks like a detail, but as the arrows get longer, that softmax gets more and more sure of itself, and sometimes it has no reason to be.

*End card: "Next: Turning Down the Volume".*

---

## For the video description

- **Look back:** in 1.1, why can no guesser get the surprise on ordinary text down to zero?
- **Pause and check:** in the five-word example, the first "cup" has scores of 2, −1, 4, −4 and 1. What are its shares once the mask is on? (About 12%, 1% and 88%.)
- **Try it:** train a tiny model without the mask, admire the loss, then ask it to write something.
- **Fine print:** we say "word" where models use tokens. The loss curves are invented. The cheating grid comes from tables we set by hand, to show that one layer of attention is enough. The last word of each training text can't cheat, so the loss without a mask stays a little above zero. In real training the text is one token longer than the row of rivers, so that the last river has an answer too. The 2017 translator uses the mask only in the half that writes; the half that reads the source sentence may look both ways, because nobody asks it to guess that sentence. Models such as BERT leave the mask off and play a different guessing game (2.13).
- **Read a page:** page 5 of *Attention Is All You Need*, from "Similarly, self-attention layers in the decoder".
- **Papers:** Vaswani et al. 2017, *Attention Is All You Need*, [arXiv:1706.03762](https://arxiv.org/abs/1706.03762) · Levesque, Davis and Morgenstern 2012, [*The Winograd Schema Challenge*](https://cdn.aaai.org/ocs/4492/4492-21843-1-PB.pdf) · Radford et al. 2019, [*Language Models are Unsupervised Multitask Learners*](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf)
