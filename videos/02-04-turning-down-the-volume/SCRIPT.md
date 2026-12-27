# 2.4 · Turning Down the Volume: Scaling and Many Heads

- **Draft 2, after the audit.** Narration is plain text and matches [`scenes/`](scenes)`*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- The ten random keys are a real draw, made by [`experiments/random_keys.py`](experiments/random_keys.py) and stored in [`data/random_keys.json`](data/random_keys.json). GPT-2's patterns are real too, from [`experiments/real_heads.py`](experiments/real_heads.py), stored in [`data/real_heads.json`](data/real_heads.json). Everything else is sourced in [`FACTS.md`](FACTS.md). Invented pictures carry the tag "illustration" on screen.

**Objects that return**

- **The ten.** One orange query at the left, ten teal keys in a column, and a white bar for each key's share. The first thing we see, and it comes back at the end.
- **The fan.** The ten scores drawn as ten wandering lines that start at one point and spread, with the bars at the right edge following them live. This is the shot to remember, in section 3, when the fan is pressed flat and the bars relax. In section 4 it becomes one long walk that's cut into twelve short ones.
- **The dial** of 1.4, the same drawing. There it was marked T. Here it's marked √d.
- **The grid** of 2.2 and 2.3: a row for each word asking, a column for each word it can look at, night above the diagonal.
- **Gold** marks the favourite and whatever the voice is talking about. Blue is only ever the river, and the machine is 2.1's.

---

## 1 · A favourite from nowhere

*Within half a second: the ten. The query and every key are short strips of four cells with random numbers in them. Beams run across, the ten bars rise: 0%, 5%, 8%, **49%**, 3%, 19%, 5%, 4%, 2%, 4%. The fourth is gold. Tag: "random numbers". Counter: "4 numbers each".*

Here's a word with a question, and ten other words that might answer it. As before, there's one query, ten keys, and a softmax that shares out the attention. But this time I've filled all the lists with random numbers, so none of these ten has done anything to deserve more attention than the others.

With only four numbers in each list, the fourth word gets about half of it. Somebody has to be ahead, so that's no great surprise. Now I'm going to make the lists longer, still with random numbers in them. What do you think will happen to the favourite?

**[pause, two seconds]**

*The strips grow to the right, the counter runs: 8, 16, 32, 64 … 512. The bars jostle. Gold jumps from the fourth bar to the sixth, the eighth, the seventh, and stays there: 91% at 64, all of it at 512. The other nine are flat. Their beams go out.*

The lead changes hands, and then one word starts to pull away. At sixty-four numbers it has ninety-one percent of the attention, and at five hundred and twelve it has practically all of it. And it's the seventh word, which had five percent when we started.

*A chart: list length along the bottom, the favourite's share up the side. Three hundred thin lines, one per draw, crowd towards the top. The average runs through them in gold: 49% at 4, 95% at 512. Tag: "random numbers".*

I picked a lively example, but it isn't a freak. On average, the favourite gets about half with four numbers, and ninety-five percent with five hundred and twelve. So how can attention be this sure of itself, when there's nothing here to be sure about?

*Title. Behind it, the dial.*

The answer explains the one symbol we skipped in the attention formula, and it leads to the reason why GPT-2 runs attention twelve times side by side in every block.

## 2 · Ten wanderers

*The query and one key as two rows of cells. The first pair multiplies, and a teal line takes a step up. Second pair, a step down. The line wanders to the right, one step per pair.*

A score is a dot product, which means that we multiply the two lists number by number and add up as we go. Let's draw that running total as a line. Since the numbers are random, each product is as likely to push the line down as up, and you'd think that it all cancels out.

*The other nine lines join from the same starting point. The view pulls back in three stops: 4 numbers, 64, 512. The lines spread into a fan. Eight are thin and dim, the seventh is gold, the second is bright teal. At the right edge the ten bars, fed by the end points, sharpen as the fan opens.*

Over many tries it does. But any single line ends up somewhere above or below, and with all ten on screen, you can see that the longer they wander, the further they drift apart.

*The two highest end points: 33.9 and 24.7. A bracket between them. Then e to the 9, and the two bars.*

And the softmax takes those gaps and blows them up, because it raises e to the power of each score. Our winner finishes about nine points ahead of the runner-up, and that alone makes its share nearly ten thousand times as big.

*Zoom in on a line at height 3. Two ghost steps: to 2 and to 4. Beside them the squares: 9, then 4 and 16. They meet in the middle at 10.*

How fast does the fan open? Let's pretend that every step is exactly one, up or down. If you're at three, the next step takes you to two or to four. Now look at the squares, which go from nine to either four or sixteen. That averages out at ten, which is one more than before.

*The same from height 5: 25, then 16 and 36, average 26. A row of ones adds up to d. Then the fan again, with a soft band of light inside it that widens like a square root. Marks: 4 → 2, 64 → 8, 512 → 22.6.*

It works from any height you like, and every step adds one to the average square. So after d steps the average square is d, which makes the typical distance from zero the square root of d. That's eight for lists of sixty-four numbers, and almost twenty-three for five hundred and twelve.

*The gaps between the end points light up.*

And if all ten are typically that far from zero, in either direction, then the gaps between them grow just as fast. None of the words has become a better match, and only the sums have become louder.

## 3 · Turning it down

*The full fan with its spike of a bar at the right edge, the soft band glowing. The dial slides in under it.*

So if you wanted a fair start for all ten, what would you do about it?

**[pause, two seconds]**

If the scores grow like the square root of d, we divide them by the square root of d.

*The dial turns. The shot to remember: over four seconds the fan is pressed flat, each point divided by the square root of its own length, until the band lies level and the threads run along it, most inside, a few outside. At the edge the gold bar sinks and the others rise out of nothing: 3%, 19%, 2%, 16%, 4%, 12%, **29%**, 4%, 3%, 8%. No narration while it moves. Tag: "every height divided by the square root of its length".*

**[pause, five seconds]**

*A cursor runs along the length axis. The needle reads 2 at 4, 8 at 64, 22.6 at 512. The bars at the edge belong to the cursor: they flicker, but nobody runs away.*

The dial stands at the square root of whatever length we've reached, so the fan stays level, and the favourite averages about a third, with four numbers or with four thousand.

*1.4's dial, marked T, beside ours. Then 2.2's formula with its grey ring, which opens:* softmax(Q Kᵀ / √d) V.

You may recognise the dial, because dividing the scores before a softmax is what temperature did when we were choosing words. This one is set once, by the length of the lists, and then left alone. And that was the missing symbol, so now you know the entire formula.

*Two rows of bars, "as it was" and "divided". In each, the runner-up's number is lifted by 0.2 just before the softmax. Top: nothing stirs. Bottom: 19% → 22%, all ten move. Two blame arrows come back: one dies at the softmax, one gets through.*

But what's wrong with a favourite? A trained model will sometimes want to be sure, and it still can be, because it can learn to make its scores bigger. The trouble is being sure before you've learned anything. Take the runner-up, and nudge its number a little on its way into the softmax. In the loud version, you can hardly see anything move, and we know from the suitcases that where a nudge changes nothing, no blame gets through. In the quiet version, all ten shares respond, so there's something to learn from.

*Small citation: "Vaswani et al. 2017, page 4".*

At least, that's what the authors of the 2017 paper suspected, and it's why they put the division in.

## 4 · Two questions at once

*Our sentence on the strip, gold edge on "was". One thick beam goes to the second "cup", then thins as a second beam grows to "poured": 50%, 50%. Tag: "illustration".*

Now that nobody drowns out the others, a word can listen to several at once. But suppose that "was" would like to know what it's talking about, which is the cup, and also what's been going on, which is the pouring.

*Two violet blocks travel in along the beams and are stirred into one block of mixed cells.*

With a single query, it can give half of its attention to each. But then the two answers arrive stirred together in one list, like two people talking into the same microphone.

*The orange query splits in two. Two lookups, one above the other, each with its own three small grids. Two violet blocks land side by side, unmixed.*

So let's allow it to ask two questions, each with tables of its own for the queries, keys and values. Each of these separate lookups is called a head, and if two are good, we might as well have twelve. Doesn't that make attention twelve times as expensive?

**[pause, two seconds]**

*One line of the fan, 768 steps long, wanders across the whole screen. Eleven cuts fall. Each piece drops back to zero and starts again, twelve short walks side by side, each with its own small softmax. A thin bar below, "768 multiplications", doesn't change.*

It would, if every head were as wide as the river. But suppose you had one big lookup, with queries and keys of seven hundred and sixty-eight numbers. Cut those lists into twelve pieces of sixty-four, and give one piece to each head. In our picture, that's one long walk cut into twelve short ones, each starting again from zero. You're still multiplying the same number of pairs, and you've only stopped adding all of them into one total.

*The big table, 768 × 768, is sliced into twelve of 768 × 64: "589,824 weights" both times.*

The tables shrink in the same way, so twelve narrow ones hold as many weights as one wide one.

*A soft band, ±8, appears over each of the twelve walks. A small dial over each, all set to √64 = 8. Then twelve violet blocks go into one grey table and come out into the river.*

That's why the lists had sixty-four numbers when we met them. A walk of sixty-four steps typically drifts by eight, so eight is what each head divides its scores by. And at the end, one last table takes what the twelve have found and adds it all to the river.

## 5 · One word, twelve heads

*Black. One large grid, thirteen by thirteen, words down the side and along the top. One clean stripe just below the diagonal. Tag: "GPT-2 small, block 5, head 12".*

Here's one of them in real life. It sits in the fifth block of GPT-2, and it's reading our sentence. Every row is a word asking, and the bright squares are where it looks. After the first word, every single one is looking at the word right before it, and at practically nothing else.

We saw it at work two videos ago, when "was" looked at "cup". It's as sure of itself as our random favourite was, even after the division, but this one has learned to be.

*The grid shrinks into its place among twelve, for three seconds, as texture. Then the bottom row of each comes loose, and they stack up: twelve strips over one copy of the sentence. Tag: "GPT-2 small, block 5".*

And it has eleven neighbours, all at work on the same sentence at the same moment. So let's take a single word, "was", and see where all twelve of them look.

*Strip by strip, brightness for the share: 12 on "cup" 100%, 4 on "cup" 92%, 2 on "until" 79%, 8 on itself 38%, then the column of "She" lights up.*

The twelfth is on "cup", and so is the fourth. The second prefers "until", and the eighth looks mostly at "was" itself. Many of the others rest on the very first word, as if they had nothing better to do.

*A blank name plate at the end of each strip, as in 2.1. Only the twelfth fills in: "the word before".*

What are they all asking? I'd love to put a name on each of them, and I can't.

## 6 · Would you miss them?

*The twelfth plate alone. Beside it a second grid slides in, "block 1": the second "cup" lights the first. Its plate: "same word, earlier". Then blank plates run off to both sides, 144 of them.*

It's tempting to imagine that every head has a job with a name. A few do, like the one that looks at the word before, or the one in the first block that goes back to an earlier copy of the same word.

*GPT-2's 144 heads as small marks; 96 of them rise and become a wall of lamps, six rows of sixteen, for the other model. Citation: Michel, Levy, Neubig 2019. One lamp goes off, a needle marked "translation quality" is checked, the lamp comes back on. Then the next.*

But in 2019, Paul Michel and two colleagues tried something blunter. They took a finished translation model, switched off one head at a time, and measured whether the translations got worse. The part that reads the sentence has ninety-six heads. How many of them do you think made a real difference?

**[pause, three seconds]**

*Eight lamps stay lit, the rest dim. Caption: "statistically significant change". Then four of the eight turn over, with a small arrow up: "better without".*

It was eight. And for half of those eight, the translations got better without the head.

*A curve: share of heads removed along the bottom, quality up the side. Level to 20%, then falling away. "redrawn from their Figure 3a". Then two bars: "1 head: 24.9", "8 heads: 25.8", citation Vaswani et al. 2017, Table 3.*

That doesn't make the others useless, because when one of them goes, the rest may be able to cover for it. When the team ranked all the heads in the model and removed the least important ones first, about a fifth of them could go unnoticed, but beyond that the quality fell sharply. And when the authors of the 2017 paper built a version with one wide head instead of eight, it translated a little worse. So it helps to have many heads, even if you'd hardly miss most of them one at a time.

## 7 · Back to the ten

*The ten from the beginning, 512 numbers each, with the seventh word shouting. The dial turns, and the bars relax. Then the twelve strips of "was".*

So when our seventh word took everything, it wasn't because it had something to say. Its sum was long, and long sums are loud. Dividing by the square root of d makes sure that nobody starts out ahead just because the lists are long, and splitting into heads lets a word ask several questions at once.

*2.1's machine. In the gallery of block 1, arcs run into "was". The view rises past block after block, each pouring something in, and keeps going.*

All of it ends up in the river, and so does whatever the next block finds. It sounds as if you could go on stacking blocks for as long as you like, because if one of them has nothing useful to say, it can always add nothing. But before networks had a river, doing nothing turned out to be surprisingly hard to learn.

*The blocks go dark one by one and only the rivers stay. End card: "Next: The Residual Stream".*

---

## For the video description

- **Look back:** in 1.4, what happened to the bars when the temperature went up? And in 1.8, why couldn't the blame get through a hard choice?
- **Predict it:** the lists grow from 64 to 256 numbers. How much further do the scores spread? (Twice as far.)
- **Try it:** draw one random query and ten random keys with 4, 64, 512 and 4,096 numbers, and plot the favourite's share with and without the division. Ours is in the repository.
- **Fine print:** we picked the draw on screen from many, so that the lead changes hands early and the rest is typical. The averages come from ten thousand draws for each length. In seven draws out of ten, the favourite has more than 99% at 512 numbers. The rule of one up or one down stands in for products of random numbers, whose squares also average one, and "typical distance" is the root of the average square, so some lines lie outside it. We nudge the number that enters the softmax. The division itself also passes on only a twenty-third of the blame, but it does so evenly, for every draw. Trained queries and keys aren't random, so the division sets a sensible start and promises nothing about what training does next. The heads that were switched off belonged to a translation model, not to GPT-2, and "a real difference" means statistically significant.
- **Read a page:** page 4 of *Attention Is All You Need*, with footnote 4: the spread of the scores grows like the square root of d.
- **Papers:** Vaswani et al. 2017, *Attention Is All You Need*, [arXiv:1706.03762](https://arxiv.org/abs/1706.03762) · Michel et al. 2019, *Are Sixteen Heads Really Better than One?*, [arXiv:1905.10650](https://arxiv.org/abs/1905.10650) · Wang et al. 2022, *Interpretability in the Wild*, [arXiv:2211.00593](https://arxiv.org/abs/2211.00593)
