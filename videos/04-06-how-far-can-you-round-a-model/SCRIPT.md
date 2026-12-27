# 4.6 · How Far Can You Round a Model?

- **Draft 2, after the audit.** Narration is plain text and matches [`scenes/`](scenes)`*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- We trained nothing. Everything GPT-2 small does here is its own: we rounded its released weights and ran it on the CPU, with [`experiments/look.py`](experiments/look.py) and [`experiments/giant.py`](experiments/giant.py), stored in [`data/`](data). Its surprise is an average over one short text of 122 tokens, in bits per token. The results for the large model are Frantar et al.'s, and those of the last section Kumar et al.'s. Sources in [`FACTS.md`](FACTS.md). Invented pictures carry the tag "illustration".

**Objects that run through the video**

- **The ruler.** A bar of lit glass with a comb of marks. Weights are small warm lights that drop to the nearest mark. It's stretched in section 3, breaks into thousands of small ones in section 4, and lies still in section 5, while the weights learn to choose.
- **The giant.** One weight, 17.1, a gold light far out. The flight from the heap to the giant is the shot to remember, in section 3.
- **The table.** A real table of GPT-2 as one large image, which goes dark when its weights land on the same mark.
- **The voice of GPT-2.** Always the cup sentence, large, and what the model adds to it, exactly as it came. Gold bricks for its surprise, as in 1.1.
- **The leftover.** A short red sliver, what rounding took away from a weight or added to it. In section 5 it's handed from one weight to the next.
- Gold is for surprise, the giant and the results in numbers, red for errors. No blue.

---

## 1 · Cameron

*Within half a second: the end of the cup sentence in large type, over a dim wall of real weights with seven digits each, and GPT-2 goes on typing:* full. "I'm not going to drink it *Then the wall comes forward and fills the frame.*

Here's GPT-2, finishing our sentence about the cup. Every one of its weights is a number with about seven digits, and I'd like to know how many of those digits it really needs.

*The digits spin like the wheels of a counter and click to coarser values. Label: "256 values". The sentence returns, and the text is typed again:* hot water on the water into the cup and poured it over

So let's round them, until each weight can only take one of two hundred and fifty-six values. It loses the thread a little, but that's still more or less English.

*The digits click again: "16 values". The same few numbers now stand all over the wall. The sentence is back, with a blinking cursor.*

Now I'll give it only sixteen values, and ask again. What's in the cup?

**[pause, two seconds]**

*Then, one at a time at first, and then all over the frame:* Cameron Cameron Cameron Cameron

I've no idea who Cameron is, but this model is broken.

*A far larger wall of weights, calm, writing fluent grey lines (illustration). Label: "gpt-oss-120b, over 90% of its weights on 16 values". Title.*

And yet in 2025, OpenAI released a model with more than a hundred billion weights, and over ninety percent of them can only take one of sixteen values. That one writes perfectly good sentences. So what does it do that we didn't?

## 2 · Half a byte

*4.5's chip with its glass tank, 80 GB. Beside it a single weight as sixteen little switches, clicking. The tank fills up and runs over, in red: 140 GB.*

First, why would anyone want this? Last time, we spent two bytes on every working weight, which is sixteen little switches, each on or off. A model with seventy billion weights then takes up a hundred and forty gigabytes, and it doesn't fit on our chip.

*Eight switches: 70 GB, just under the rim. Four: 35. The comb of values under them thins out: 256, then 16.*

If you use half as many switches, the model takes up half the space, and with only four of them, it's down to thirty-five gigabytes, so there's room to spare. But four switches only have sixteen different settings, so every weight has to be content with one of sixteen values.

*The sixteen settings of four switches line up under a glass bar, and each belongs to a mark: the ruler. Weights drop onto it like rain and snap to the nearest mark. Then the ruler shrinks and stretches.*

You can think of those values as the marks on a ruler. Each weight goes to the nearest mark, and all we write down is which mark it was. So the only thing left to decide is how long the ruler should be.

## 3 · The giant

*One table fills the frame, a fine shimmer. "2,359,296 weights". Its cells rain down on a number line and pile up as a steep, glowing heap around zero.*

GPT-2 keeps most of its weights in forty-eight large tables, so let's take one of those, from its fourth block. It has more than two million weights, and here they are on a number line. They're all crowded around zero, and ninety-seven percent of them are smaller than nought point two.

*A ruler slides in under the heap, exactly as wide. Then its right end starts to twitch, like something on a lead.*

So a ruler of about this length would do nicely. But it has to reach every weight in the table, and we haven't met the largest one yet.

*The shot to remember. The camera pulls away to the right. The heap shrinks to a needle behind us, a thin dusting of weights runs out, and then there's only the scale passing by. A lonely light at 6.8, one at 8.6. Dark. 13.7. And at 17.1, the giant. No narration.*

**[pause, five seconds]**

It's all the way out here, at seventeen.

*The whole line in view. The ruler's ends are drawn out to the lowest weight and to the giant, and the marks move apart. "gap: 1.4, heap: 0.4".*

So the ruler has to stretch, from the lowest weight in the table to the highest. We still have only sixteen marks, and the gap between two of them is now three times as wide as the heap.

*Everything rises off the ruler and hangs there, ready to drop.*

Now let all the weights drop onto the nearest mark. Out of more than two million, how many do you think will land anywhere other than this one mark?

**[pause, four seconds]**

*They fall. A flash at one mark. Then a few gold dots stack up on the others, and a counter stops at 555.*

Five hundred and fifty-five.

**[pause, one and a half seconds]**

*The table again. The shimmer goes out, and 555 points are left. Most of them lie in one thin line, right across.*

This is what's left of the table. A handful of weights pulled the ruler out so far that nearly all the others ended up on the same mark, and whatever those two million numbers knew has been rounded away.

*All forty-eight tables, going dim one after another, some to black. Beside them the bricks: 5.4, then 18.6, which breaks through a red line at 15.6, "knows nothing".*

It isn't always this bad, but it happens all over the model. On a short paragraph of text, GPT-2's surprise goes from five and a half bits per word to more than eighteen. Even a machine that has learned nothing at all, and thinks every word equally likely, would pay less than sixteen.

## 4 · Keep it in the neighbourhood

*The giant hops in to one half, and the end of the ruler snaps back, but only to 13.7. Then the bricks: 5.4 as released, 6.7 with every large weight cut down.*

You might think of cutting that giant down to size. But then the next one, at nearly fourteen, takes over the ruler. And when I cut down the large weights in all the tables, GPT-2 got a good deal worse, so it does need them.

*The giant is back, and the ruler strains between it and the heap like rubber.*

Besides, the giant isn't really the trouble. It's that two million others have to share a ruler with it. What would you change?

**[pause, three seconds]**

*The table falls apart into strips of 32 cells. Under each, a small ruler of its own slides in, as long as its weights need.*

We could cut the table into groups of thirty-two weights, and give each group a ruler of its own.

*Close to the giant's strip: its ruler shoots out of the frame and most of its cells go dark. The others don't notice. Then the old gap and the new ones on one scale: two marks, and a dense comb.*

The giant still ruins things for its neighbours, but it only has thirty-one of them now. In a typical group, the marks are more than fifty times closer together than they were before.

*The bricks: 5.4, 18.6, 5.6. The sentence is typed again:* full. "I was like, 'I don *Below: "16 values, in all 48 tables" and "the word table stays exact".*

And GPT-2 can talk again, still on sixteen values. Its surprise is back down to five point six bits, almost where it was before we started.

*Thirty-two lights with four switches each. Under them one ruler with eight. "8 ÷ 32 = ¼". Then the sum with the words of OpenAI's model card: "(32 × 4 + 8) ÷ 32 = 4.25".*

This isn't quite free, because we also have to write down every ruler. If that takes eight more switches, and thirty-two weights share them, it comes to a quarter of a switch each. And if you look up that OpenAI model, you'll read that its rounded weights take up four and a quarter bits. The four are for the mark, and the quarter is the ruler.

## 5 · The wrong mark

*The ruler loses marks: eight, and GPT-2 writes* full. "I'm not going to be able *Surprise 5.9. Then four:* , the last, the last, the last, the last *Surprise 9.4.*

Could we go further? With eight marks, GPT-2 still copes. With only four, this is all it has to say.

*Thirty-two real weights over a ruler with four marks. They slide to their marks and drag long red slivers behind them.*

There's no giant to blame this time. Every ruler fits its thirty-two weights, but the marks are now so far apart that most weights end up noticeably off.

*One light between two marks, very large. It leans left, then right.*

And it looks as if there's nothing left to decide, because every weight goes to the nearest mark, and surely you can't do better than that?

*Four inputs of 1, four weights on short rulers from 1 to 2, and a box with the sum: 5.6. Tag: "illustration".*

Let's look at what a weight is for. It gets multiplied by a number coming in, and added to a sum with all the others. Take four weights, each one point four, and let the same input, a one, come in for all of them, so that the sum should be five point six.

*All four drop to the mark at 1, each with a red sliver on the same side. Sum: 4. A bar below falls short of its line by a long red piece.*

If they all go to the nearest mark, they become ones, and we get four. Each error is small, but they all point the same way, so they add up. What would you do instead, if the only marks you're allowed are one and two?

**[pause, four seconds]**

*Rewind. The first drops to 1. Its sliver flies to the second weight and lifts it to 1.8, and it goes to 2. The next sliver pulls the third down to 1.2, so 1. The fourth: 1.6, so 2.*

Here's one way. The first weight goes down to one, and we hand the missing nought point four on to the next. Now that's at one point eight, so it goes up to two, which is a bit too much, and we hand that on as well.

We end up with one, two, one, two, and the sum is six. That's much closer than four.

*The four errors come back in red, two of them longer than before, on alternating sides. The bar below misses its line only by a little.*

And look at the single weights, because two of them went to the wrong mark. They're further from the truth than before, but their errors cancel, and the sum is the only thing that the rest of the network ever gets to see.

## 6 · Same rulers, same marks

*Two inputs as rolling waves, in step, and a red sliver that drops from the first weight into the second. Then the waves fall out of step, and the sliver bounces off.*

There's a catch, though, because this only worked while all four inputs were the same. If the first is large while the second is nothing, then the second can't make up for anything. So you have to know which inputs tend to rise and fall together.

*Pages of text run in, and six inputs of one table answer to them as waves. The ones that move together take the same colour, and glowing threads join them.*

You can find out by letting the model read some text. In 2022, four researchers in Austria and Zurich gave a model a hundred and twenty-eight passages from the web, and noted for each table which inputs move together.

*A wall of weights. A line passes over it, column by column, and red slivers leap ahead of it to weights that haven't been rounded yet. Tag: "illustration".*

Then they went through the weights one after another, and handed every leftover on to those that could make up for it. They called the method GPTQ.

*"OPT-175B". Under its wall the ruler, first with sixteen marks ("nearest: 3.4"), then with eight. Bricks: 3.1.*

They tried it on a large model from Meta, with a hundred and seventy-five billion weights. With sixteen marks, going to the nearest one does fairly well there, so they made it harder, and used only eight. Before rounding, it had a surprise of three point one bits.

*The errors light up red all over the wall, and the second stack shoots up: 12.8.*

With every weight on the nearest mark, that goes to almost thirteen, so this model is broken too. Now they keep the same rulers with the same eight marks, and only change which mark each weight goes to.

**[pause, three and a half seconds]**

*The line passes over the wall, and the red goes out behind it. The third stack: 3.1. A white line shows that it's level with the first.*

It's three point one again, and you'd have to look at the second decimal to tell the two apart.

**[pause, one and a half seconds]**

There was no more training in this. It took about four hours on a single chip, and the whole time, the answer had been sitting there on the same eight marks.

## 7 · Is it faster?

*Sixteen switches, and four of them left. "4 × as fast?"*

So if a weight takes up a quarter of the space, does the model run four times as fast?

*4.4's chip: the pantry, the narrow door, the field of arithmetic cells. Large grains pass the door one by one. They shrink to a quarter, four fit side by side, and more cells light up.*

Not in general, since there are just as many multiplications as before. What shrinks is the carrying. But you'll remember that a model writing for one person spends nearly all its time waiting at the pantry door, and that's where smaller weights help.

*Two lanes, slowed ten times. Above, a light walks through five chips, and a word drops out. Below, one chip, three words in the same time.*

That big model used to be spread over five chips, which take turns, and needed two hundred and thirty milliseconds for each word. On eight marks it fitted on one, and took seventy-one.

*Two bars: weights 5.3 times smaller, speed 3.2 times faster. The missing piece is hatched red: "unpacking".*

So the weights had shrunk more than five times, and it ran a little over three times as fast, because unpacking the small numbers takes some work as well.

## 8 · How far?

*The long ruler with the giant at its end, and "Cameron Cameron Cameron" above. It breaks into eight short ones, the slivers begin to run from light to light, and the sentence is back.*

So how far can you round a model? Much further than it looks at first, as long as you don't let one weight set the ruler for everybody, and when a weight has to be wrong, you let its neighbours make up for it.

*Small squares fill the screen until there are 465 of them, and a line rounds them all. Then two towers of the same size: a few pages go into the left one and a stream of them into the right one, and the right one glows red. Then five numbers of each, with the pages piled on top: the right ones sag under theirs. Tag: "illustration".*

But there is a limit, and it moves. In 2024, researchers at Harvard, Stanford and elsewhere trained more than four hundred small models and rounded them. The more text a model of a given size had read, the more it suffered from the rounding. Their guess is that every number then has more to carry.

*Surprise against text read, as a sketch: without rounding the curve keeps falling, and with rounding it turns up again. Then a huge tank full of pages, and its level is sinking. End card: "Next: Running Out of Internet".*

Past some point, the rounded model even got worse with every extra page. But for years, more text has been the first thing anybody reached for. What happens when there isn't any more?

---

## For the video description

- **Look back:** in 4.4, how many operations does a chip do for each byte when a model writes one word at a time? What happens to that number if a weight takes half a byte?
- **Predict it:** a group of 32 weights has a ruler of eight marks (three bits for each weight) and eight bits for its length. How many bits is that per weight? (3.25.)
- **Try it:** round GPT-2 to 8, 4, 3 and 2 bits, with one ruler per table and then one per 32 weights. Ours is [`experiments/look.py`](experiments/look.py). Leave the word table alone at first, or cut it down its columns; along its rows, it breaks.
- **Fine print:** we say "word" where the models use tokens. Our numbers come from one text of 122 tokens; a second one of about the same length gives the same picture (4.8 bits as released, 18.9 with one ruler per table, 4.8 with one per 32). We rounded the 48 large tables of attention and the MLPs, 85 of the 124 million weights, and left the word table alone, as the GPTQ paper does. It can be rounded as well, as long as each ruler covers 32 words in the *same* column: then GPT-2 pays 5.7 bits. If you cut it along each word's row instead, it's nearly 9. Our rulers run from the lowest weight to the highest, with evenly spaced marks. With one ruler per table, that leaves no mark at zero itself, which makes things worse; a ruler with zero in the middle uses only fifteen of the sixteen values and gets GPT-2 to 10.8 bits and a row of commas. In the table of section 3, 459 of the 555 lie in a single column. In the tables we rounded, between 42 and over 99.9 percent of the weights end up on one mark. "Cut down" means to at most 0.5: doing that to the giant alone changes nothing on our text, and doing it in all 48 tables takes the surprise from 5.4 to 6.7. Our rulers' lengths are kept exactly, and each needs two numbers. OpenAI's format, MXFP4, has one eight-bit scale for 32 weights, and its sixteen values aren't evenly spaced but lie closer together near zero. OpenAI's model also got its last training with the coarse values. The four weights of 1.4 are the extreme case, with inputs that always agree; GPTQ works out how much each remaining weight should move from how the inputs vary together. The surprise of the large model is the base-two logarithm of the perplexities in the paper, 8.34, 7,300 and 8.68 on WikiText-2 (10.54 with sixteen marks and nearest rounding), and can't be compared directly with GPT-2's on another text. That paper uses one ruler per row of a table. The two times, 230 and 71 milliseconds, are for A100 chips with 80 GB and one text at a time.
- **What we left out:** the numbers *flowing through* a model can be rounded too, and there the giants are a bigger problem. In large models, from about 6.7 billion weights, Dettmers and colleagues found that a few features, about one in a thousand, become up to twenty times as large as the others. LLM.int8() keeps those in sixteen bits. AWQ is another popular way to four bits: it protects the weights that meet the largest inputs. Low precision is also used during training now, not only afterwards.
- **Read a page:** page 7 of the GPTQ paper. In Table 3, follow the column "175B" down, and compare the two rows with three bits.
- **Papers:** Frantar et al. 2022, *GPTQ*, [arXiv:2210.17323](https://arxiv.org/abs/2210.17323) · OpenAI 2025, *gpt-oss-120b & gpt-oss-20b Model Card*, [arXiv:2508.10925](https://arxiv.org/abs/2508.10925) · Rouhani et al. 2023, *Microscaling Data Formats for Deep Learning*, [arXiv:2310.10537](https://arxiv.org/abs/2310.10537) · Kumar et al. 2024, *Scaling Laws for Precision*, [arXiv:2411.04330](https://arxiv.org/abs/2411.04330) · Dettmers et al. 2022, *LLM.int8()*, [arXiv:2208.07339](https://arxiv.org/abs/2208.07339) · Lin et al. 2023, *AWQ*, [arXiv:2306.00978](https://arxiv.org/abs/2306.00978)
