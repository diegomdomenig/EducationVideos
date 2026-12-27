# 10.1 · Reading Is Fast, Writing Is Slow

- **Draft 2, after the audit.** Narration is plain text and matches [`scenes/`](scenes)`*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- We timed nothing. The race in section 1 was measured by Pope et al. at Google. The times for the small model on an H100 are the best the chip could do, worked out in [`experiments/door.py`](experiments/door.py) from two numbers on NVIDIA's specification page. Prices are from 27 December 2026. Everything is sourced in [`FACTS.md`](FACTS.md).

**The thread.** A large model was timed reading two thousand tokens in a third of a second, and writing sixty-four in almost two seconds. The reason is the narrow door of 4.4: every written word is a trip to the pantry for the whole model, and by that count a written word should cost three hundred times as much as one that was read. The price list says five. The missing factor is company, because the person waiting for a word was never alone on that trip. What company can't share, everybody's own notes, is the part of the gap that stays.

**Objects that run through the video**

- **The kitchen of 4.4**: pantry at the left, a narrow door, the chef at the right. Orange carrots in the kitchen, pale grey numbers in the chip. The same chip, the H100.
- **The tower of 2.10**, with its floors dark and its teal and violet notes glowing.
- **The two meters. This is the shot to remember.** Two tall glass columns, as high as the frame, left and right of the tower: "door" (pale grey light) and "chef" (white-hot). When a page is read, a whole sheet of rivers goes up, and the chef's column is full to the top. When writing starts, a single river goes up, and the columns swap in one movement. Later a hundred rivers climb, and the chef's column creeps up again. In section 6 the door's column splits into grey for the weights and teal and violet for the notes.
- **The time bar**: one trip, drawn to scale along the bottom. Grey is the door, white is the chopping, red is the chef waiting. Teal and violet join when notes have to be fetched.
- **Colours.** Blue is only the river, gold is for what surprises, red for waiting.

---

## 1 · A third of a second

*Within half a second: a wall of 2,048 small tiles, filling the frame, all dark. A flash runs over it and all of them are lit. The clock beside it ran in real time: 0.29 s. Citation: Pope et al. 2022, PaLM, 540 billion weights, 64 chips.*

In 2022, a team at Google took one of their large models and timed how fast it reads. About two thousand tokens went in, and it was through all of them in less than a third of a second.

*The wall shrinks upwards to make room. Below it large tiles appear one after another, in real time, growing out of the dark without flicker, until there are 64. The clock: 1.82 s.*

They also timed it writing. The same model, on the same number of chips, needed almost two seconds for just sixty-four tokens.

*A chat window, large. A long text drops in and is swallowed at once. The answer types itself behind a blinking cursor.*

You see the same thing whenever you talk to one of these models. You can paste in page after page, and then the answer comes out word by word, as if somebody were sitting there typing. It does look as if that's done for effect.

*Two price tags swing in, each as tall as the frame: one pale gold coin for "1 million tokens read", a stack of five for "1 million tokens written". Below: "list prices, newest models of OpenAI and Anthropic, prompts of ordinary length, 27 December 2026".*

But it's on the bill as well. At the end of 2026, the newest models from OpenAI and Anthropic all cost five times as much for a token they write as for one that they read. So what is it about writing that's so much harder?

**[pause, two seconds. Title.]**

## 2 · One word, all alone

*The tower of 2.10. A page of a thousand words lies on the strip, and all thousand rivers go up at once, a single blue sheet of light. It leaves teal and violet notes on every floor.*

When the model reads, all the words are already there, so they can go up through the tower together, and each of them leaves its notes behind for later.

*The sheet is gone. One tile appears at the end of the strip, and one river climbs. Only when it reaches the top does the next tile appear.*

When it writes, there's nothing to go up together, because the second word of the answer depends on the first. So a single word climbs, and only when it's all the way through can the next one start.

*Close on a floor: the river meets a square of weights, and each weight flares twice, "multiply", "add". A counter: 16,000,000,000.*

Let's put numbers on that, with a small model of eight billion weights on a single chip, the H100 that we know from Part 4. For each word, every weight is used for one multiplication and one addition, which makes sixteen billion operations.

*The time bar. One hair-thin white line: 0.016 ms. A thousand of them line up into a solid block: 16 ms. Tag: "at the chip's best".*

The chip can do nearly a thousand trillion of those in a second. So at its very best, it needs sixteen millionths of a second for one word, and for a page of a thousand words, sixteen thousandths.

*The block fades to an outline. The single thin line is left, with a question mark.*

And now a single word goes up on its own. That should take a thousandth of the time, shouldn't it?

**[pause, three seconds. The river climbs in slow motion, and on every floor it stops and waits.]**

## 3 · The trip to the pantry

*The kitchen of 4.4 opens behind the waiting river. The chef, knives still, looks at the door.*

It would, if the weights were already lying in front of the chef. But they're in the pantry next door, and the door is narrow.

*The kitchen turns into the chip. Sixteen glowing blocks of a gigabyte push through the bundle of wires, one after another. The time bar fills with grey: 4.8 ms.*

At two bytes for each weight, this model weighs sixteen gigabytes. A little over three thousand gigabytes come through that door in a second, so to fetch the whole model once takes four point eight thousandths of a second.

*The thin white line, 0.016 ms, is laid on the grey bar, 4.8 ms. It's hardly wider than a scratch. The rest turns red. "99.7 % waiting".*

Compare that with the chopping. For this one word, the chef has sixteen millionths of a second's worth of work, and spends more than ninety-nine percent of the trip waiting for something to do.

*The strip of counter beside the cells, drawn to scale against the sixteen blocks. One small slice lies on it, is used, and is pushed off by the next.*

You might wonder why nobody leaves the weights out on the counter for the next word. The trouble is that the counter is about three hundred times too small. By the time the last weights come in, the first ones have long been cleared away, and the next word has to send for them all over again.

*The shot to remember. The tower in the middle, the two columns left and right, as high as the frame. The sheet of a thousand rivers rises, and "chef" blazes to the top while "door" stands at less than a third. The sheet is through. One river sets off, and the two columns swap: the door full, the chef dark but for a spark at the bottom. No narration while they swap.*

So here are the two at work, the chef and the door. While the page is being read, it's the chef who sets the pace, and the weights still make their trip, but they come in behind all that chopping, and nobody has to wait for them.

**[pause, three seconds. The columns swap.]**

And when it starts to write, it's the door.

*Two bars to scale: one word 4.8 ms, a page 16 ms.*

That's why this one word, which should have been a thousand times quicker than the page, takes nearly a third as long.

## 4 · The bill doesn't fit

*Two pages of a thousand words. The left is lit in one flash: 0.016 s. The right fills word by word, in real time, for as long as the voice speaks: 4.8 s.*

If you ask it to write a page of its own, that's a thousand trips. It takes nearly five seconds, where reading took sixteen thousandths of a second, and that's about three hundred times as long.

*The 295 of 4.4 comes back, the field of cells round the door with a single cell lit.*

You may remember this number. In the kitchen, two hundred and ninety-five was how many things the chef has to do with every byte to be kept busy, and a word that travels alone brings one.

*The two price tags again. Beside the five coins, a stack of three hundred grows out of the top of the frame, and the camera has to climb after it. Gold question mark.*

But then the price list looks very odd. A price isn't a cost, of course, but a gap that large should show. If a written word keeps the chip busy for three hundred times as long as one that it reads, why does it only cost five times as much?

**[pause, four seconds. The camera comes back down the tall stack to the five.]**

## 5 · Company

*One river waits on a floor while the weights come through the door. A second river, from another strip, steps up beside it. Then a third.*

It's because you aren't the only one who's waiting. If somebody else, somewhere else, needs their next word at the same moment, it can climb right next to yours. The weights are the same for everybody, so they have to be fetched once.

*The time bar, grey 4.8 ms. White lines are laid on it one by one, then dozens at a time, until a hundred of them cover a third. Its length doesn't change.*

As far as the weights go, the trip doesn't get any longer. Even with a hundred people on that trip, the chopping takes less than two thousandths of a second, and it's done while the weights are still coming in.

*The meters. A hundred rivers from a hundred chat windows rise through one plane of weights, which flashes once for all of them. The chef's column climbs from a spark to a third.*

So for the weights, nobody has to wait any longer than before, and one trip has now produced a hundred words instead of one, and the cost of it is split a hundred ways.

*Back to the opening: 64 large tiles ticking in, 1.82 s. The camera pulls back, and it's one of 64 answers, eight by eight, all ticking in step. Gold.*

I left something out at the beginning, by the way. When Google's model took two seconds to write its sixty-four tokens, it was writing sixty-four answers at once. That many made hardly any difference to the time, they say, and the chips were used far better.

*The white lines reach the end of the grey bar: 295. The two price tags stand side by side, one coin and one coin, with a question mark.*

And if you let two hundred and ninety-five people on, the chopping takes just as long as the trip. The chef never stands still, and a written word should cost the chip no more than one that's read. So why is there any gap left at all?

## 6 · What you can't share

*The tower, close. Beside each river hang its own notes, teal and violet, floor by floor. Many different sets of them, each lit by one river only.*

Because there's something on that trip that you can't share. Every word that climbs has to look back at the notes on its own conversation, and those are kept in the pantry too.

*Left: the sheet of a thousand rivers, and one set of notes behind it that lights up for all of them. Right: single rivers, each with a whole set of its own.*

You might say that reading has to look back as well. It does, but when a page is read, all thousand words look back at the same notes, so one set serves them all. A word that's being written needs a whole set for itself.

*A person's page of notes as a small teal and violet basket at the door: 0.13 GB, next to the sixteen grey blocks. Then 295 baskets pile up, until they're more than twice as tall: 39 GB.*

In our small model, the notes on a page come to a hundred and thirty megabytes, which is nothing beside the weights. But two hundred and ninety-five people bring two hundred and ninety-five sets of notes, and together those weigh more than twice as much as the model.

*The two columns again, as high as the frame. The door's column splits: grey for the weights, and on top of it teal and violet, pushing up. The chef's column, which was full a moment ago, sinks to under a third. "16.3 ms".*

So the trip takes over three times as long, and the chef, who was never going to stand still, is waiting again for about seventy percent of it.

*More rivers join, 295, 500, 1,000. The columns hardly move, and neither does the price of a word: 3.4 × a read one. Tag: "if they all fitted in".*

And now it doesn't help to let more people on, because each of them brings their own notes along. If you split this trip between everybody, a written word still costs the chip over three times as much as a word it reads.

*The number of people runs back to 100, and the price of a word climbs to 5.4. "A hundred people, a page each: my choice". Then two pages each: 7.8.*

With only a hundred on board, it's a little over five. I'd love to tell you that this is where the five on the price list comes from, but I picked the hundred people myself, and with longer conversations you'd get seven or eight.

*Google's measured pair: 43 % and 14 % of the chips' arithmetic used. Around them 64 chips, with threads of light running between them. "measured, other causes too". Then a line from 1 × to 300 ×, and the coin of the price list stands at five.*

On Google's chips it was about three, though there, sixty-four chips also have to talk to each other on every trip, so it isn't only the door. And a price is something that a company decides, for reasons it doesn't have to tell us. But you can see why it's nowhere near three hundred, and also why it isn't one.

## 7 · Bring a book

*One basket swells. A novel of 300 pages is laid on the strip, 120,000 tiles stream past, and the teal and violet grows until it stands beside the sixteen grey blocks, just as tall.*

So far, everybody has only brought a page. Now suppose you hand it a whole book, three hundred pages or so, and ask a question about it. The notes on that book take up nearly sixteen gigabytes, about as much as the model itself.

*For every tile of the answer, the whole tower of notes is dragged through the door again. One river. A hundred others wait on the floor below, the red on their time bars growing.*

And for every word of the answer, all of that goes through the door again, for you alone, while everybody who's travelling with you has to wait.

*The pantry's shelves in one glance: the model, four towers of notes, and a fifth that doesn't fit. 80 GB.*

And as all of it has to be kept for as long as you go on talking, this pantry has room for the model and at most four such readers.

## 8 · Who else is here?

*The chat window of section 1. The cursor blinks, and a word comes in. The window turns to glass, and behind it the river climbs, with the weights streaming through the door.*

So when you watch an answer arrive word by word, nobody's typing for effect. For each of those words, our whole model has been carried out of the pantry and through the door, and the way we've built it so far, a word can't come any faster than that. And ours is a small one. The ones you talk to can be far larger, and their trips take longer.

*The view widens: more chat windows round yours, dozens, then hundreds, a whole wall of cursors, all blinking in step.*

And you can afford it because you were never the only one on that trip.

*The wall loses its step. Windows open at odd moments. One gets a short "Yes." and goes dark, another runs on and on. Holes appear in the pattern, red.*

There's just one thing I've made too easy. I had a hundred people who all turned up at the same moment and all wanted the same amount. In reality somebody has just come in, somebody else needs one word and is gone, and the next one wants an essay. How do you keep a crowd like that climbing together?

*End card: "Next: Serving a Million Conversations".*

---

## For the video description

- **Look back:** in 2.10, why does a written word need only one climb? And in 4.4, what happens to dinner if the new chef is twice as fast?
- **Pause and check:** the same model on a chip whose memory is twice as fast, with the same arithmetic. How long does a word take when you're alone? (2.4 ms, half as long.) And if the arithmetic is twice as fast instead? (Still 4.8.)
- **Predict it:** the weights are rounded from two bytes to one (4.6). What happens to the speed of writing? (Half as much to fetch, so nearly twice as fast.)
- **Try it:** run a small model on your own computer and time two things separately: how long it takes until the first word appears after a long prompt, and how many words a second come after that. Then double the length of the prompt. Many programs print both numbers.
- **What we assumed:** 8 billion weights at two bytes each, one H100 SXM with 989 trillion operations a second (16-bit, without sparsity) and 3.35 terabytes a second. Everything at its best, with fetching and arithmetic overlapping perfectly. Real programs stay below both speeds (Erdil assumes 70 and 75 percent), so real times are longer. The notes are those of Llama 3.1 with 8 billion weights, 131 kilobytes for each token, in 32 layers with 8 shared sets of keys and values (10.5). A conversation has a thousand tokens on average.
- **Fine print:** we often say "word" where models use tokens. "Sixteen billion operations" leaves out the looking back, which adds under two percent for a page. For a whole book it's more than the rest: at the chip's best, reading 120,000 tokens would take about six seconds, two for the weights and four for the looking back. A word travelling alone keeps the chef busy for a third of a percent of the time, and that already leaves out its notes. The "over three times" is about 3.4, from 295 people upwards, if notes are fetched while the chef waits. With perfect overlap it would be nearer 3. No more than about 488 such conversations would fit into the memory. With a hundred people, over half of the "little over five" still comes from the weights. The length of the conversations matters most: 300 tokens each would give 3.7, 2,000 tokens 7.8.
- **Some apps do smooth the text** as it appears on your screen. The limit in the video is the model's own.
- **The race in section 1:** PaLM, 540 billion weights rounded to one byte, on 64 TPU v4 chips. Reading: one text of 2,048 tokens in 0.29 s, with 43 percent of the peak arithmetic. Writing: 64 tokens in 1.82 s, for 64 texts at once, with 14 percent (Pope et al., Table 2). For each token that's about three times as much chip time. These were two separate measurements, and the writing one starts after the text has been read. The model keeps very few notes for its size, so much of the gap probably comes from traffic between the chips and other overhead, not from the door. In the paper's settings for high throughput, the gap is 76 to 33 percent, so 2.3.
- **About the prices:** list prices from 27 December 2026, without discounts, for prompts of ordinary length (for very long ones, OpenAI's gap shrinks to under four). Five to one holds for the newest models of OpenAI and Anthropic. Some of OpenAI's models from earlier in 2026 were at six to one. For small open models, the gap can be much smaller: for an 8-billion-weight Llama, the reseller OpenRouter lists twice the price at one provider and no difference at another. Parts of a prompt that have been read before are often much cheaper still (10.2). Who made this matters too: an Anthropic model helps make this series.
- **An estimate from outside:** Ege Erdil at Epoch worked out in 2025 that at practical speeds, the arithmetic is used three to five times less well when writing than when reading, and argued that this fits the prices of the time.
- **Ways to need fewer trips:** guess several words and check them in one go (10.4), or write several at once (10.8).
- **Read a page:** page 10 of Pope et al., Table 2. Look at the row "MFU", the share of the arithmetic that's really used, and compare the first two columns.
- **Papers and sources:** Pope et al. 2022, *Efficiently Scaling Transformer Inference*, [arXiv:2211.05102](https://arxiv.org/abs/2211.05102) · Austin et al. 2025, [*How to Scale Your Model*, Part 7](https://jax-ml.github.io/scaling-book/inference/) · Erdil 2025, *Inference Economics of Language Models*, [arXiv:2506.04645](https://arxiv.org/abs/2506.04645) · [NVIDIA H100](https://www.nvidia.com/en-us/data-center/h100/) · Prices: [OpenAI](https://developers.openai.com/api/docs/pricing), [Anthropic](https://platform.claude.com/docs/en/about-claude/pricing)

## Notes for the recording

- "Four point eight thousandths of a second" and "sixteen millionths of a second" need a calm, even pace. "Millionths" and "thousandths" must be easy to tell apart.
- "It would, if the weights were already lying in front of the chef" answers the question before the pause.
- "I left something out at the beginning, by the way" is light, not dramatic.
- Words to listen to: H100 ("H one hundred"), "OpenAI", "Anthropic".
