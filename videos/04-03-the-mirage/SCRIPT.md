# 4.3 · The Mirage: Do Abilities Suddenly Emerge?

**Draft 1, as voiced and animated.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
Numbers marked "ours" come from [`data/`](data), made by the scripts in [`experiments/`](experiments). Everything else is sourced in [`FACTS.md`](FACTS.md).

---

## 1 · The takeoff

*Black. A strip of handwritten digits slides in, fifty of them, lit like a film strip. Behind it, a row of glowing points appears one by one, left to right.*

Here is a family of neural networks, from tiny to small. We gave them all the same job: read a handwritten number, fifty digits long.

The smallest one fails. Make it bigger, and it still fails. Bigger again. Almost nothing.

And then, somewhere around here, they start getting it right.

*The points climb. The curve glows as it leaves the floor.*

It looks as if an ability switched on.

Now watch closely. We'll keep the same networks, and the same answers. We only change how we mark them.

*The frame around the whole number becomes fifty small frames. One ruler slides out, another slides in, and the points glide up into a smooth curve.*

**[pause]**

The sudden start is gone.

So, did the networks jump? Or did the ruler?

*Title.*

## 2 · Why it mattered

*A smooth falling curve, drawn slowly.*

In 2022, this question mattered a great deal. One thing about language models had become reassuringly predictable. Make the model bigger, give it more text, and its average prediction error falls along a smooth curve. You could forecast it before you spent the money.

But nobody uses a model for its average error. We want to know whether it can add, or pass an exam. And there, the plots looked like this.

*Two cards ask the questions. Then GPT-3's arithmetic scores, point by point: flat, flat, flat, up. The plot shrinks into a wall of eight, and gets its name.*

On simple arithmetic, the smaller versions of GPT-3 score close to zero. Then, at thirteen billion parameters, the score lifts off the floor.

Sixteen researchers collected examples like this one, and gave them a name. Emergent abilities: not present in smaller models, but present in larger ones. They compared the pattern to a phase transition, like water turning to ice.

*Jostling dots freeze outwards from the centre into a crystal. Then a row of growing models, each with the abilities it has. The next one is a question mark.*

Think about what that would mean. If abilities switch on without warning, then nobody can tell you what the next, larger model will be able to do. That's exciting if the ability is translation. It's less comfortable if it's something dangerous.

## 3 · Another explanation

*The title page of Schaeffer, Miranda and Koyejo. One line is highlighted.*

A year later, three researchers at Stanford offered another explanation. Emergent abilities, they wrote, appear because of "the researcher's choice of metric rather than due to fundamental changes in model behavior with scale."

In other words: look at the ruler.

## 4 · Ten locks

*One handwritten digit, large. A ring around it fills to 90%.*

Take one of our networks. Show it a single digit, and it's right about nine times in ten.

Now show it a ten-digit number, and only give it the point if every digit is right. How often does it succeed? Take a guess.

*Ten digits in a row, each with its own small lock.* **[pause, four seconds]**

About thirty-five per cent of the time.

*A hundred real numbers, read by a real network, run at once as threads of light, passing lock after lock. Each goes dark at its first misread digit.*

The first digit has to survive, then the second, then the third. Each one lets nine tenths through. Nine tenths, multiplied by itself ten times, is roughly a third.

Now improve the network a little. At about ninety-five per cent per digit, nearly sixty per cent get through. At ninety-nine, it's ninety.

*The formula assembles from the picture:* p → p<sup>L</sup>

So if p is the chance of getting one digit right, and the answer is L digits long, the chance of a perfect answer is about p to the power L. That exponent is the whole trick.

*A knob labelled "digits in the answer". It turns from 1 to 50, and the smooth curve bends, sags and becomes the curve from the opening.*

With one digit, the curve is smooth. Five digits. Ten. Twenty. Fifty. The networks haven't changed at all. We just asked for more things to go right at the same time.

*Dots from the experiment land on the predicted curve.*

And these dots are the real networks. This one reads ninety per cent of single digits, so it should manage thirty-five per cent of ten-digit numbers. We tested it. Thirty-four point seven.

It fits this well because we built each number from separate, shuffled images, so one mistake tells you nothing about the next. In a language model, mistakes come in clusters, and the formula is only a rough guide.

There's something important here that isn't an illusion. If you really need all fifty digits, the small networks are useless to you, and the bigger ones aren't. The score is honest. The mistake is to look at that sudden start and conclude that something suddenly changed inside the network.

## 5 · The best move in the paper

*The GPT-3 plot from the paper, redrawn. The ruler is swapped, and the same four points glide to their new places.*

The Stanford team tried this with GPT-3. Same answers to the same sums. Instead of asking whether the whole answer was right, they counted how many tokens were wrong. Most of the cliff turned into a slope.

*A hundred tiles. More than ninety-two light up.*

Then they looked at a large public benchmark, at the abilities people had labelled as emergent. More than ninety-two per cent had been marked with one of two all-or-nothing scores.

And then came their best move. They went to image recognition, where they knew of no reports of sudden abilities, and set out to create one. They took ordinary networks that improve gradually, chose a harsh enough ruler, and there it was. An emergent ability, made to order.

That's the trick I opened with.

## 6 · Red pen

*"Emergent abilities", stamped DEBUNKED. A red pen strikes out the stamp.*

It's tempting to stop here, and say that emergence was debunked. But let's read this paper as carefully as it read the others.

*Red circles around the four points on the GPT-3 plot. Six very different curves all pass through them.*

First, count the points. The GPT-3 plots have four models. Between the third and the fourth there's nothing at all, and a jump in size of twenty-six times. With a gap like that, almost any improvement looks sudden.

*The 2022 paper slides alongside, one sentence highlighted.*

Second, the original authors had seen this coming. Their own paper warns that exact match may "disguise compounding incremental improvements as emergence." They tried a smoother measure too. The small models had indeed been improving quietly. But there was still a bend in the curve where the ability appeared.

*Back to the Stanford paper, last page. Highlight.*

And third, here is a sentence worth remembering. "Nothing in this paper should be interpreted as claiming that large language models cannot display emergent abilities."

## 7 · What a smooth curve can hide

*A new, empty stage. One small model, drawn as a grid of lights. An addition problem in front of it.*

There's one more thing to check. If a ruler can invent a cliff, can it also hide one?

We trained a tiny model to add four-digit numbers, and kept testing it as it learned. This is the average chance it gives to the correct digit.

*A white curve climbs, then levels off near 80%.*

It rises, reaches about eighty per cent, and settles. But its share of completely correct answers is stuck at around ten per cent. What is it waiting for?

*The white curve splits, like light through a prism, into five coloured curves, one per digit.*

Let's split the average into its five digits. The first one is solved. So is the last. And this one, the tens digit, sits at ten per cent. There are ten possible digits. It's guessing. *(Ten cards, one for each possible tens digit. One lights up.)* And a guess that's right one time in ten gives you a complete answer about one time in ten.

*Four curves near the top. One flat line at the bottom, for a long, quiet stretch.* **[pause]**

This isn't an all-or-nothing score. It's the probability the model gives to the right digit, about as smooth as a ruler can be. And for fifteen hundred steps, more than half of its training, it stays flat.

Then it starts to learn. And the complete answers rise with it.

We trained six more. Every time, the tens digit was the one left behind.

*The flat line lifts. The full-answer curve climbs at the same moment.*

So a harsh ruler can create a jump that isn't there. And an average can hide one that is.

*Small caption: "Tiny models, over training time. A demonstration, not evidence about large models."*

This is a toy, and it can't tell us what happened inside GPT-3. But in 2024, a team at Tsinghua University and Zhipu AI trained more than thirty language models and saw something similar. On hard exam questions, scores sat at chance until the training loss dropped below a certain level, and then climbed. They switched to smooth rulers. The flat stretch was still there.

*Du et al., Figure 4, redrawn: three rulers, one threshold.*

## 8 · The verdict

*Four lines, written one at a time.*

So here is our verdict.

**Claimed:** many sudden abilities come from the choice of metric.

**Shown:** for GPT-3's arithmetic, and in networks built to order. On the benchmark, the pattern points the same way.

**Over-read as:** "emergence isn't real." The authors never said so, and some thresholds survive a change of ruler.

**Still in use:** the habit. Before you believe a jump, or a smooth line, ask what the ruler rewards.

*Left, the average error, with its forecast. Right, a grid of skills, most of them question marks.*

And the harder question is still open. We can predict a model's average error remarkably well. Predicting which skill arrives next is still hard.

If you'd like to read one page of the paper yourself, make it page five. Cover the caption, look at the two rows of plots, and work out what changed between them.

*End card.*

---

## For the video description

- **Look back:** what does a scaling law predict, and what does it leave out?
- **Try it:** score one model's arithmetic by exact match and by digits correct, at four model sizes. Our code is in the repository.
- **Papers:** Wei et al. 2022, [arXiv:2206.07682](https://arxiv.org/abs/2206.07682) · Schaeffer et al. 2023, [arXiv:2304.15004](https://arxiv.org/abs/2304.15004) · Du et al. 2024, [arXiv:2403.15796](https://arxiv.org/abs/2403.15796)
