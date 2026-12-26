# 2.4 · Turning Down the Volume: Scaling and Many Heads

- **Draft 1.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- The ten random keys are a real experiment, run by [`experiments/random_keys.py`](experiments/random_keys.py) and stored in [`data/random_keys.json`](data/random_keys.json). GPT-2's twelve patterns are real too, from [`experiments/real_heads.py`](experiments/real_heads.py), stored in [`data/real_heads.json`](data/real_heads.json). Everything else is sourced in [`FACTS.md`](FACTS.md). Invented pictures carry the tag "illustration" on screen.

**Objects that return**

- **The ten.** One orange query at the left, ten teal keys in a column, and a white bar for each key's share. The first thing we see, and the last.
- **The fan.** The ten scores drawn as ten wandering lines that start at one point and spread. The bars stand at its right edge and follow it live. This is the shot to remember, in section 3, when the whole fan is squeezed flat and the bars relax.
- **The dial** of 1.4, the same drawing. There it was marked T. Here it's marked √d.
- **The triangle.** One attention pattern, the lit half of 2.3's 13 × 13 grid: a row for each word asking, a column for each word it can look at, bright where it looks, night above the diagonal.
- **Gold** marks the favourite and whatever the voice is talking about. Blue is only ever the river.

---

## 1 · A favourite from nowhere

*Within half a second: the ten. The query and every key are short strips of four cells with random numbers in them. Beams run across, the ten bars rise: 1%, 0%, 3%, 9%, **49%**, 1%, 1%, 0%, 1%, 35%. The fifth is gold. Tag: "random numbers, one real draw". Counter: "4 numbers each".*

Here's a word with a question, and ten other words that might answer it. It works as it did two videos ago, with one query, ten keys, and a softmax that shares out the attention. But this time I've filled all the lists with random numbers, so none of these ten has done anything to deserve more attention than the others.

With only four numbers in each list, the fifth word gets about half of it. Somebody has to be ahead, so that's no great surprise. Now I'm going to make the lists longer, still with nothing but random numbers in them. What do you think will happen to the favourite?

**[pause, two seconds]**

*The strips grow to the right, the counter runs: 8, 16, 32, 64 … 512. The bars jostle. Gold jumps from the fifth bar to others and settles on the third, which climbs: 87% at 64, 99.9% at 512. The other nine are flat. Their beams go out.*

The lead changes hands, and then one word starts to pull away. At sixty-four numbers it has eighty-seven percent of the attention, and at five hundred and twelve it has practically all of it. And look who it is. It's the third word, which had three percent when we started.

*A curve builds from thousands of thin runs: list length along the bottom, the favourite's share up the side. Four points light up: 49% at 4, 87% at 64, 95% at 512, 98% at 4,096. Caption: "average of 10,000 draws each".*

I picked this draw because it's fun to watch, but it isn't a freak. On average, the favourite gets about half of the attention with four numbers, and ninety-five percent with five hundred and twelve. So how can attention be this sure of itself, when there's nothing here to be sure about?

*Title. Behind it, the dial, turned all the way up.*

The answer explains the one symbol we skipped in the attention formula. And once we've dealt with that, we'll see why GPT-2 runs attention not once in each block, but twelve times side by side.

## 2 · Ten wanderers

*The third key lies under the query. The first pair of cells multiplies, and a teal line takes a step up. Second pair, a step down. The line wanders to the right, one step per pair.*

A score is a dot product, which means that we multiply the two lists number by number and add up as we go. Let's draw that running total as a line. Since the numbers are random, each product is as likely to push the line down as up, and you'd think that it all cancels out.

*The other nine lines join from the same starting point. They spread into a fan. At the right edge the ten bars, fed by the ten end points, sharpen as the fan opens.*

On average it does, but no single line has to end up at the average, and when we draw all ten of them, you can see that the longer they wander, the further they drift apart. The softmax takes those gaps and blows them up, because it raises e to the power of each score. Our winner finishes about seven points ahead of the runner-up, and that alone makes its share more than a thousand times as big.

*Zoom in on a line at height 3. Two ghost steps: to 2 and to 4. Beside them the squares: 9, then 4 and 16. They meet in the middle at 10.*

How fast does the fan open? Let's pretend for a moment that every step is exactly one, up or down. If you're at three, the next step takes you to two or to four. Now look at the squares, which go from nine to either four or sixteen. That averages out at ten, which is one more than before.

*The same from height 5: 25, then 16 and 36, average 26. Then a dotted curve grows along the fan's edge, above and below. Marks: 4 → 2, 64 → 8, 512 → 22.6.*

It works from any height you like, and every step adds one to the average square. So after d steps the average square is d, which makes the typical distance from zero the square root of d. That's two for lists of four numbers, eight for sixty-four, and almost twenty-three for five hundred and twelve. None of the words has become a better match, and only the sums have become louder.

## 3 · Turning it down

*The full fan with its spike of a bar at the right edge. The dotted curve glows. The dial slides in under it, pointing at 1.*

So if you wanted a fair start for all ten, what would you do about it?

**[pause, two seconds]**

*The dial turns from 1 to √512 = 22.6. The shot to remember: over four seconds, the whole fan is squeezed towards the middle, harder the further right it goes, until the dotted curve lies flat as two level lines and ten threads run quietly between them. At the edge the gold bar sinks and the other nine rise out of nothing: 13%, 8%, **31%**, 6%, 2%, 1%, 23%, 1%, 0%, 17%. No narration while it moves.*

**[pause, four seconds]**

If the scores grow like the square root of d, we divide them by the square root of d. Now the fan stays level however long the lists get, and the favourite averages about a third, with four numbers or with four thousand.

*The dial beside a small copy of 1.4's, marked T. Then 2.2's formula with its grey ring, which opens:* softmax(Q Kᵀ / √d) V.

You may recognise the dial, because dividing the scores before a softmax is what temperature did when we were choosing words. This one is set once, by the length of the lists, and then left alone. And that was the missing symbol, so now you know the entire formula.

*Two rows, "as it was" and "divided". In each, a finger lifts the number of the seventh key, the runner-up, by 0.2 just before the softmax. Top: 0.08% → 0.10%, the bars don't stir. Bottom: 23% → 26%, all ten move. Two blame arrows come back: one dies at the softmax, one gets through.*

But what's wrong with a favourite? A trained model will sometimes want to be sure, and it still can be, because it can learn to make its scores bigger. The trouble is being sure before you've learned anything. Take the runner-up, and nudge its number a little on its way into the softmax. In the loud version, you can hardly see anything move, and we know from the suitcases that where a nudge changes nothing, no blame gets through. In the quiet version, all ten shares respond, so there's something to learn from.

*A lit sheet: Vaswani et al. 2017, page 4. The words "We suspect" light up, then footnote 4.*

The people who wrote the 2017 paper only said that they suspected this was the problem. The sum that we just did is their footnote.

## 4 · Two questions at once

*Our sentence on the strip, thirteen words with their rivers, gold edge on "was". One thick beam goes to the second "cup", then thins as a second beam grows to "poured": 50%, 50%. Tag: "illustration".*

Now that nobody drowns out the others, a word can listen to several at once. But there's still a problem. Suppose that "was" would like to know what it's talking about, which is the cup, and also what's been going on, which is the pouring.

*Two violet blocks travel in along the beams and are stirred into one block of mixed cells. Then the shares slide: 80 and 20, 20 and 80.*

With a single query, it can give half of its attention to each. But then the two answers arrive stirred together in one list, like two people talking into the same microphone. And the shares have to add up to a hundred percent, so the more it hears of one, the less it hears of the other.

*The orange query splits in two. Two thin sheets of beams, one behind the other, each with its own three small grids. Two violet blocks land side by side, unmixed.*

So let's allow it to ask two questions, each with tables of its own for the queries, keys and values. Each of these separate lookups is called a head, and if two are good, we might as well have twelve. Doesn't that make attention twelve times as expensive?

**[pause, two seconds]**

*One long query of 768 cells above one key of 768. Twelve clean cuts fall. Twelve pairs of 64 drift slightly apart. Under them, "768 multiplications" doesn't change. The big table, 768 × 768, is sliced into twelve of 768 × 64: "589,824 weights" both times.*

It would, if every head were as wide as the river. But suppose you have one big lookup, with queries and keys of seven hundred and sixty-eight numbers. Now cut those lists into twelve pieces of sixty-four, and give one piece to each head. You're still multiplying the same number of pairs, and you've only stopped adding all of them into one total. There are twelve small softmaxes instead of one, but that's loose change.

*A dial over each of the twelve pieces, all set to √64 = 8.*

Each head then divides its scores by eight, the square root of sixty-four. And at the end, one last table takes what the twelve have found and adds it all to the river.

## 5 · Twelve conversations

*Black. Twelve triangles light up one by one, in two rows of six, all for our sentence. Corner tag: "GPT-2 small, block 5". The real patterns, brightness for the share. The first column glows in most of them. The twelfth is one clean stripe, and turns gold.*

And here they are. These are the twelve heads in the fifth block of GPT-2, all reading our sentence at the same moment. Every row is a word asking, the bright spots are where it looks, and each one's a triangle because nobody may look ahead. The last one is easy to read, because it's one clean stripe just below the edge, so every word is looking at the one right before it.

*Gold moves to the eighth, a broken diagonal with specks around it, then to the second, a bright first column with scattered spots. A blank name plate under each, as in 2.1. Then all the first columns light up together.*

But what is this one doing, or that one over there? Many of them mostly rest on the very first word, as if they had nothing better to do here. I'd love to put a name under each of the eleven, and I can't.

## 6 · Would you miss them?

*The twelve plates. Two get a name, "the word before" and "same name, earlier", then the pen stops.*

It's tempting to imagine that every head has a job. A few do, and the pieces of GPT-2 that we met two videos ago, the ones that look back from a repeated name to its first mention, were heads.

*A wall of 96 lamps, six rows of sixteen. Citation: Michel, Levy, Neubig 2019. A finger flips one off, a needle marked "translation quality" is checked, the lamp comes back on. Then the next.*

But in 2019, Paul Michel and two colleagues tried something blunter. They took a finished translation model, switched off one head at a time, and measured whether the translations got worse. The part that reads the sentence has ninety-six heads. How many of them do you think made a real difference?

**[pause, three seconds]**

*Eight lamps stay lit, the rest dim. Then four of the eight turn round, with a small arrow up: "better without".*

It was eight. And for half of those eight, the translations got better without the head.

*A curve drops: share of heads removed along the bottom, quality up the side. Level to 20%, then falling away. Redrawn from their Figure 3a. Then two bars: "1 head: 24.9", "8 heads: 25.8", citation Vaswani et al. 2017, Table 3.*

That doesn't make the others useless, because when one of them goes, the rest may be able to cover for it. When the team removed many heads together, about a fifth of them could go unnoticed, but beyond that the quality fell sharply. And when the authors of the 2017 paper built a version with one wide head instead of eight, it translated a little worse. So it helps to have many heads, even if you'd hardly miss any single one.

## 7 · Back to the ten

*The ten from the beginning, 512 numbers each, with the third word shouting. The dial turns, and the bars relax. Then the sheet of beams splits into twelve thin sheets, each with a different favourite. Tag: "illustration".*

So when our third word took everything, it wasn't because it had something to say. Its sum was long, and long sums are loud. Dividing by the square root of d makes sure that nobody wins by being loud, and splitting into heads lets a word follow several conversations at once.

*Twelve small violet streams pour into the blue river of "was". The view rises past block after block, each pouring something in. It keeps going, past twelve, past fifty, into the dark.*

All of it ends up in the river, and so does whatever the next block finds, and the one after that. It sounds as if you could go on stacking blocks for as long as you like, because if one of them has nothing useful to say, it can always say nothing. But how easy is it for a network to learn to do nothing?

*One block, its lamp trembling, trying to go out. End card: "Next: The Residual Stream".*

---

## For the video description

- **Look back:** in 1.4, what happened to the bars when the temperature went up? And in 1.8, why couldn't the blame get through a hard choice?
- **Predict it:** the lists grow from 64 to 256 numbers. How much further do the scores spread? (Twice as far.)
- **Try it:** draw one random query and ten random keys with 4, 64, 512 and 4,096 numbers, and plot the favourite's share with and without the division. Ours is in the repository.
- **Fine print:** we picked the draw on screen, so that the lead changes hands and the end result is typical. The averages come from ten thousand draws for each length. In seven draws out of ten, the favourite has more than 99% at 512 numbers. The rule of one up or one down stands in for products of random numbers, whose squares also average one. Trained queries and keys aren't random, so the division sets a sensible starting point and promises nothing about what training does next. The heads that were switched off belonged to a translation model, not to GPT-2, and "a real difference" means statistically significant.
- **Read a page:** page 4 of *Attention Is All You Need*, with footnote 4.
- **Papers:** Vaswani et al. 2017, *Attention Is All You Need*, [arXiv:1706.03762](https://arxiv.org/abs/1706.03762) · Michel et al. 2019, *Are Sixteen Heads Really Better than One?*, [arXiv:1905.10650](https://arxiv.org/abs/1905.10650) · Voita et al. 2019, *Analyzing Multi-Head Self-Attention*, [arXiv:1905.09418](https://arxiv.org/abs/1905.09418) · Wang et al. 2022, *Interpretability in the Wild*, [arXiv:2211.00593](https://arxiv.org/abs/2211.00593)
