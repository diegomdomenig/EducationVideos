# 2.12 · Attention Is All You Need: What It Actually Claimed

- **Final narration, as recorded** (draft 2, after the audit). *Italics* describe the picture.
- Every score, cost and count is the papers' own, copied into [`data/papers.json`](data/papers.json) and sourced in [`FACTS.md`](FACTS.md). Nothing was trained.
- The river, the building and the suitcases are the ones of 2.5, 2.1 and 1.7. Gold marks attention, red the pen, blue only the river.

## 1 · Four words covered up

*The referee's sentence on a lit sheet. A black bar covers four words: "… getting it to work ▇▇▇▇ is a major achievement."*

I've covered up four words in this sentence.

*The paper's first page rises in front of it. Lines run from it to BERT, GPT-2, T5, GPT-3 and LLaMA, and on over the edge.*

It's from a referee's report of 2017, on a paper called "Attention Is All You Need", and nearly every language model you've heard of descends from that paper.

*Back to the sentence. Five small drawings of the parts below it, then a gold frame round all of them, and a question mark.*

The referee says that none of its techniques are "strikingly novel in themselves", and yet getting them to work together is "a major achievement". So if the parts weren't new, what was?

*Title. The famous diagram, rebuilt in glass, and a red pen that hovers over it.*

We'll look for it in the paper's own evidence, and then take a red pen to its most famous picture, to see how much is still in use.

## 2 · A name on every part

*The two towers light up in turn, water runs up through both.*

This is that picture. It was made for translating, so there are two towers, one that reads the English and one that writes the German. You know nearly every box in it by now, so let's pin a name on each of them.

*Each part gets a plate with its year: 2014, 2015, 2016, long ago.*

Letting one text look back at another goes back to Dzmitry Bahdanau and his colleagues in 2014. The river comes from the picture networks of 2015, and the normaliser is from 2016. The little networks in the rooms are far older than that, and the paper itself says that letting a text look at itself had been tried before.

*The authors' own three: the division, the heads, the clock hands. Then the reviewers' arrows turn towards the root.*

Three of the parts are the authors' own, the division that keeps the scores quiet, the heads, and the clock hands. They're clever, but it's hard to believe that a whole field turned round for the sake of a square root.

*One floor is still a question mark. English words with their rivers below, German ones above, and an empty place.*

There's one floor we haven't met, though, in the tower that writes. Suppose it has to translate "She has poured water into the cup". German keeps the verb for the end, so after "Sie hat Wasser in die Tasse", where should the last river look?

*An orange query goes down, teal keys stand up, a beam falls on "poured", and a violet value comes back.*

Its query crosses over to the other tower, where the English words hold out their keys, and it finds "poured". The value comes back, and out comes "gegossen". This is called cross-attention, and it's Bahdanau's looking back in newer words, so that's an old part as well.

## 3 · What is missing

*The old translator above, 1.7's suitcases on their wires, and the new one below, a river over each word.*

So let's put it next to the machine it was up against, the translator of our first part, which was built from LSTMs. That one also has a half that reads and a half that writes, with attention in between. So what has the new one got that the old one hasn't?

*Silence. A pulse walks along the wires, word by word. Below, everything lights up at once.*

That was an unfair question, because it's the old one that has something extra. There's a wire from every word to the next, which carries the suitcase along, and in the new one those wires are gone.

*The wires are cut in one second. The title, and the four parts it doesn't mention. Then only the arcs carry anything from word to word.*

We've cut them once before, and that's what the title is about. It doesn't say that there's nothing in the machine but attention. It says that for carrying something from one word to another, attention is all you need.

*The footnote, with its sentence marked. The arcs of the others reach a few words, this group's reach all.*

According to a footnote on the first page, it was Jakob Uszkoreit who proposed the swap. Others had cut the wires as well, with networks in which a word hears from a few others at a time, but this group bet on attention.

## 4 · Twelve hours

*The quotation, and a moving picture for each of its three claims.*

And here's what they claim for it, in their own summary. The new models are "superior in quality while being more parallelizable and requiring significantly less time to train". So it's better, and it's faster, and we'll take those one at a time.

*The chart: score up, computing to the right, every gridline ten times more. A question mark looks for its place. Silence.*

Here are the systems they compare it with, from English to German. Going up is the translation score, and going right is the computing that went into the training, estimated from the hours and the processors. Each gridline means ten times more, so where would you put the newcomer?

*The gold dot falls in at the upper left. Twelve hours, eight processors, 23 times. Then the big one.*

The small version landed up here. It trained for twelve hours, on one machine with eight processors, and it beat all of them, even the two teams of networks that vote on every word. The better team had needed more than twenty times as much computing. The big version took three and a half days, and came out another point higher.

*The black bar, and a guess on it: "better?"*

So is that the achievement, that it's better?

## 5 · Page nine

*One floor is pulled out, the water runs, the score sinks. Then the table on its page.*

That chart compares whole machines, so it can't tell you which part did the work. For that, you change one thing, train it all again, and see what happens to the score. It's known as an ablation, and page nine has a whole table of them.

*Five panels that change before our eyes. A gold frame jumps from one to the next. Silence.*

Here are five of their changes. You can keep only two of the six blocks, leave out dropout, which is a trick against learning by heart, use a single wide head, swap the clocks for a table like GPT-2's, or double the neurons in the MLPs. Only one of these five made it better, so which would you bet on?

*Each falls on the ruler as a bar, to the left of "unchanged".*

Having two blocks costs about two points, no dropout more than one, and a single head nearly one. With the table, hardly anything happens.

*The fifth goes to the right. It belongs to the MLP, under a title that only mentions attention. Then 65 and 90 million weights as squares.*

And the one that helped was to double the neurons. So in a paper called "Attention Is All You Need", the best change on page nine is to a part with no attention in it. To be fair, that also makes the model bigger, so it may only be the size that helped.

*Three dashed frames: the river, the MLPs, the wires. The last one turns gold.*

Now look for what isn't on the board. Nobody took out the river or the MLPs, and nobody put the wires back in, so the one thing the title is about was never tested here.

*The second referee's sentence. Two dots a tenth apart start to sway in a haze (illustration).*

The second referee would have liked to see significance tests, too. There are no error bars, so when a score moves by a tenth of a point, we can't tell whether that's the change or luck.

## 6 · Putting the wires back

*From 2017 to 2018. The new machine's tricks fly down into the old one, and its wires light up. Silence.*

A year later, somebody ran something close to the missing test. A group at Google, with two of the original authors among them, pointed out that the new machine had arrived with a whole bag of tricks, such as the heads, the normaliser and a better recipe for training. None of those needs the wires to be gone, so they rebuilt a network of the old kind around them, with its wires in place. How do you think it did?

*Three bars race along the ruler. The one with wires wins.*

It won, by about half a point. That's only one study, but it means that better can't be the whole story, because you can have it and keep the wires.

*Two halves: nearly the same amount of arithmetic, 30 pages against 50.*

Which leaves faster. For each sentence, the network with the wires needed slightly less arithmetic than the big transformer, and yet a single processor got through thirty examples a second with it, and through fifty with the transformer.

*The missing twenty pages in gold outline. Then numbers over the words, one after the other.*

As I read it, that gap is the price of the wires. They don't add any work, but they force it into an order.

*The shot to remember: two pages of sentences. On the left a column of light creeps from wire to wire and the processor stays nearly dark, on the right the whole page lights up (illustration).*

Here's a page of sentences being trained together. With the wires, no word can start before the one to its left is done, so a processor made for thousands of sums at once spends much of its time waiting. Without them, it can take on the whole page in one go.

*Two rectangles, processors times hours.*

Altogether, the old kind used about two thirds more processor time.

## 7 · The red pen

*The diagram, and the pen comes in. Silence.*

So now let's get the pen out, and see how much of the picture is left in LLaMA, a language model that Meta published in 2023. How much of it do you think survives?

*Strike by strike, with a list of what is gone and what has moved.*

The tower that reads goes, as it already had in GPT, and the floor that looks across goes with it. The clocks at the bottom go, and their hands now turn inside attention. The normaliser comes off the river, and the bend in the MLP becomes a gate.

*An index card with four drawings, then a stack that grows out of the frame.*

What's left would fit on an index card. The words look back, in several heads and under a mask, then each one works alone, and both add to a river. And you stack that as high as you can afford.

*2.1's building from close up. Dashed lines where wires could be fade away before the pen gets there.*

You won't find any wires in here, and the pen never had to touch them, because they were gone from the start. Some newer designs bring a kind of wire back, as we'll see in Part 10, but most language models still do without.

## 8 · Four words

*The first sheet. Two guesses flicker on the bar. Silence, and it lifts.*

So let's go back to our referee, and lift the bar. "As well as LSTMs", which are the networks with the wires. This sentence doesn't say better, although elsewhere the same review does praise the results as state of the art.

*The other line, and under it the wires dissolve.*

But there's another line, a little further up. Taking out the wires, it says, "removes a serial training bottleneck", so that "the whole system can be trained much more efficiently".

*Both quotations in one frame. Rivers without wires. One page becomes a wall of pages.*

Put the two together, and I think you have the achievement. If you can take the wires out and lose next to nothing, you have a machine that never has to wait for the previous word while it learns. For one translator that's a convenience, but LLaMA was trained on more than a trillion tokens, and then you can't afford to wait.

*Three cards: claimed, left open, never claimed.*

So what did this paper actually claim? That a translator can do without the wires, and be both better and faster to train. It showed that for the whole machine, and left open which part did it. It never claimed to have invented attention, or that there's nothing else in there.

*The struck-out tower lights up again. End card: "The Road Not Taken: BERT".*

There's one stroke of the pen that I went over rather quickly, though, when we kept the tower that writes and threw away the one that reads. A year after this paper, there was a model built from each of them, and for quite a while it looked as if we'd kept the wrong one.

---

## For the video description

- **Look back:** in 1.7, why did every word have to wait for the one before it? And in 2.3, why does the half that reads need no mask?
- **Pause and check:** two networks each need the same arithmetic per sentence. One must do it in 50 steps, one after the other, the other in 12. Which one keeps a large processor busier? (The second.)
- **Predict it:** the standard model has eight heads. What happens to its score with 16 narrower ones, and with 32? (25.8, the same, and then 25.4.)
- **Try it:** read section 3 of the paper. You'll recognise every idea in it. Then find a recent paper and look for the row that its ablation table leaves out.
- **Did nobody improve on it?** Many tried. In 2021, a team at Google tested a long list of proposed changes side by side, and found that most "do not meaningfully improve performance" (Narang et al.).
- **Fine print:** we say "word" where the models use tokens, "examples" are sentence pairs, and "processor" means a GPU. The chart in section 4 shows English to German, where the paper's small model beat everything listed; from English to French only the big one did better than the earlier single networks. One listed system, ByteNet, has no training cost in the paper, so it isn't on the chart. Costs are the authors' estimates. The scores on page nine come from a different test set than those on page eight, so 25.8 and 27.3 are the same design. Doubling the neurons also makes the model bigger, but doubling the width of the river makes it bigger still, and helped less (26.0). The big model changes several things at once and got 26.4. In the 2018 study, the wired network differed from the older Google system in more than the tricks we show, and it used 32 GPUs to the transformer's 16. The two machines were also fed in different ways, so reading the whole gap in speed as waiting is our interpretation; the 2017 paper names the same cause. The study measured scores without some of the finishing touches of the 2017 paper, so they're a little lower. Its best systems of all mixed both kinds.
- **Read a page:** page 9 of *Attention Is All You Need*, with Table 3.
- **Papers:** Vaswani et al. 2017, *Attention Is All You Need*, [arXiv:1706.03762](https://arxiv.org/abs/1706.03762) · [the NIPS reviews](https://papers.nips.cc/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Reviews.html) · Chen et al. 2018, *The Best of Both Worlds*, [arXiv:1804.09849](https://arxiv.org/abs/1804.09849) · Narang et al. 2021, *Do Transformer Modifications Transfer Across Implementations and Applications?*, [arXiv:2102.11972](https://arxiv.org/abs/2102.11972) · Touvron et al. 2023, *LLaMA*, [arXiv:2302.13971](https://arxiv.org/abs/2302.13971) · Dong et al. 2021, *Attention is not all you need*, [arXiv:2103.03404](https://arxiv.org/abs/2103.03404), on what happens without the river and the MLPs
