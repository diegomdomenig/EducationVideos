# 3.3 · Muon: Treating a Matrix Like a Matrix

- **Draft 2, after the audit, and as spoken.** Narration is plain text and matches [`scenes/`](scenes)`*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- The four numbers, the needle, the rounds and the long row of bars are worked out by [`experiments/needle.py`](experiments/needle.py), stored in [`data/needle.json`](data/needle.json). Nothing was trained. Everything else is sourced in [`FACTS.md`](FACTS.md). Invented pictures carry the tag "illustration" on screen.

**Objects that return**

- **The four numbers.** A two-by-two table, 1, 0.9, 0.9, 1. It opens the video, stands beside the plane while things move, and closes the video.
- **The plane.** A flat sheet of **signals**, not of steps. A circle of them flows through a table and lands somewhere else. White points went in along the loud direction, gold ones along the quiet one, and two points, one full and one hollow, stay marked. The shot to remember: the needle opens until it fills the ring.
- **The ring.** Dashed, the furthest that any answer may move. The circle and square of 3.2, which meant steps, only appear small and labelled "last time".
- **The track.** One track for all studies. Muon's finish line moves with each of them.
- **Colours.** Gold for Muon and for the quiet direction. Red only for "too far", for zero and for the loss that shoots up. No blue, because the river isn't in this video.

---

## 1 · Two numbers go missing

*Four empty cells. A white blame arrow drops a number into each: 1, 0.9, 0.9, 1.*

Here are four numbers from one step of training: one, nought point nine, nought point nine, one. Each of them says how hard to push one weight in a tiny table. Adam, from last time, gives every weight a step of its own, and on its very first step it makes all four of them one.

*The table slides left. A copy, "Adam", turns into four ones. A second copy, "?", turns into 1, 0, 0, 1, and two gold 0.9s fall out of it.*

But here's another optimiser, and it makes them one, zero, zero, one. Two of those pushes were nearly as strong as the others, and it has thrown them away.

*"a mistake?" in red. Two bars: 31.4 and 24.9 minutes. Then a field of points, and the camera pulls back until it is a shimmer: 1,000,000,000,000 weights.*

That looks like a mistake. But in October 2024 it broke the record in a public race to train a small language model, and by the next summer, a version of it had trained a model with a trillion weights.

*The table with its two gold holes. Title.*

It's called Muon, so what does it know about those two numbers that Adam doesn't?

## 2 · What a table does to a circle

*The four cells spread into a list and snap back into a square. Two points of light run through it.*

I've shown them to you as a list, and that's where the trouble starts. A table of numbers, or a matrix, is something that a signal goes through, so let's send one through and see where it comes out.

*The plane. The full point glides from (1, 0) to (1, 0.9), the hollow one from (0, 1) to (0.9, 1). 90° becomes 6°.*

Our signal has only two numbers, so we can draw it as a point on a flat sheet. If I put in one and zero, I get the first column back, and the point moves to one and nought point nine. Zero and one gives me the second column. The two started out at a right angle, and now they're practically on top of each other.

*The circle lights up. "last time: steps" is struck out, "now: signals". A question mark.*

So what happens if I send in a whole circle of points? These aren't steps, like the circle last time. They're signals, one for every direction there is.

**[pause, three seconds. The circle collapses into a long thin needle.]**

They all land on this needle. A table like this turns a circle into an ellipse, and ours happens to be a very thin one.

*The two sums, 1 + 0.9 and 1 − 0.9, and the two axes with their lengths, 1.9 and 0.1.*

When the two numbers going in agree, say one and one, everything adds up to one point nine. When they disagree, one and minus one, they nearly cancel, and all that's left is nought point one.

*"19 : 1". Then a table with one quiet weight, 0.001, which Adam turns up a thousandfold. Then our four numbers again, and "a quiet combination: 1 and −1".*

So one direction comes through nineteen times louder than the other. Last time, it was single weights that were quiet, and Adam could turn each of them up. Here no weight is quiet. The quiet thing is a combination, and Adam never looks at combinations.

## 3 · The tip sets the pace

*Weights + step = new weights. The step's needle beside it.*

Now remember that this table isn't the weights themselves, it's the step we're about to add to them. So the needle shows how far this one step will move the layer's answer, for every signal that might come in.

*A signal rides round the circle, and an arrow shows how far its answer moves: far along the needle, hardly at all across it.*

A signal that points along it is about to get a very different answer, while one that points across it will hardly notice that we've trained at all.

*The needle grows out of the frame and turns red. A small curve with its tangent, which leaves the curve. Then the dashed ring.*

Then why not take a larger step? Because the gradient only describes the slope right where we're standing, and if any answer moves too far, the step can do more harm than good. Let's draw that limit as a ring.

*The needle stretches until its tips touch the ring. The loud and the quiet axis.*

We can stretch the needle until its tips touch the ring. By then, the loud direction has used up its whole allowance, and the quiet one has barely left the middle.

*Adam's four ones, and the signal 1, −1 at the entrance.*

And how does Adam do, with its four ones? What comes out if I put in one and minus one?

**[pause, two seconds. 1 − 1 = 0, and the needle closes into a line.]**

It's nothing at all. Adam evened out the numbers, and by doing that it wiped out the quiet direction completely.

*The page with "dominated by just a few directions", and needles that change their tilt (illustration).*

It isn't always this extreme, because I picked these numbers to make the point. But Keller Jordan, who led the work on Muon, looked at real updates inside transformers. He reports that a few directions typically drown out the rest, with Adam too, although he shows no measurements.

## 4 · Fill the ring

*Small, at the side: 3.2's circle and square. The needle in its ring.*

Last time we asked what should count as a step for a table, and here's one answer. A step is as big as the furthest it moves any signal on our circle. If that's the only rule, what's the best step you could take?

**[pause, two and a half seconds]**

*The shot to remember. The needle opens, gold light streams out to both sides, and the whole ring is lit.*

You'd fill the ring. You leave every direction pointing where the gradient wants it, and let each of them go as far as it's allowed to.

*The needle closes again, with the two marked points side by side.*

And which of our four numbers were holding those two points together?

**[pause, two seconds. The two 0.9s go out, and the points swing back to a right angle.]**

It's the two that are gone. They made the table loud when the inputs agreed, and quiet when they didn't, and without them we get one, zero, zero, one.

*The axes with their lengths, 1.9 and 0.1. Both become 1.*

The lengths of the axes are called singular values, and any table can be taken apart into its directions and these lengths. Muon keeps the directions and sets all the lengths to about one.

*Three other needles open side by side. The marked points end up in different places.*

But if every step ends up as the same circle, haven't we thrown away everything the gradient had to say? Keep an eye on the two marked points. The circles look alike, but each of them has been turned or flipped differently. So the gradient still decides where everything goes, but not how far.

*Two bars, "needle" and "full ring", nearly equally long: + 5%. Then "why bother?" in a gold frame, which moves to the corner.*

You may also ask why we should bother, since a quiet direction is quiet because the surprise hardly changes along it. With only two directions, that's a fair point, and filling the ring gains about five percent. Hold on to that doubt, because first we have to be able to do this at all.

## 5 · Five rounds

*A gold beam sweeps round the needle in search of its axes, and a counter of tables runs.*

Finding the exact axes of a large table is slow, and we'd have to do it for every table at every step.

*Through, back, through. The lengths: 1.9, 3.61, 6.86 and 0.1, 0.01, 0.001. The axes never move.*

But watch what happens if I send the circle through our table, back through the same table turned on its side, and through again. The axes stay exactly where they were, and each length has been cubed.

*Table, cube and fifth power, and the curve, with length in along the bottom and length out up the side.*

So just by multiplying tables, we can change the lengths without ever finding the axes. Muon mixes the table with its cube and its fifth power, and out comes this curve, which makes short lengths about three and a half times as long, and leaves the long ones close to one.

*Two dots, white and gold, on the bottom axis.*

So let's run it again and again, and keep an eye on the gold one.

**[pause, six seconds. Five rounds: up to the curve, across, and down again, while the needle opens in its ring.]**

*The rounds go on, up to nine, and the dots keep jumping about in a band from 0.7 to 1.2.*

After five rounds, it has caught up. The lengths never quite settle, and keep bouncing between about nought point seven and one point two, but in Jordan's tests that was good enough.

*One long bar with a gold sliver at its end. Then a line from the 1970s to 2024, and the name, with M, U, O and N in gold.*

And multiplying tables is what graphics chips do best, so he puts the extra arithmetic at less than one percent. The trick is about fifty years old and it's called Newton-Schulz. Muon applies it to the momentum, and that's its full name: momentum, orthogonalized by Newton-Schulz.

## 6 · Hundreds of quiet directions

*"why bother?" returns. Two bars become 768: a few white towers and a long, low gold tail (illustration).*

So, back to your doubt. Our table had two directions, but a square table in the small GPT-2 has seven hundred and sixty-eight. If you line up their strengths, you might see something like this, with a few towers and a very long tail.

*The dashed limit rests on the tallest tower. Arrows point down at the quiet bars.*

The tallest tower decides how large the step can be, and everything else gets next to nothing. One quiet direction is worth very little. But here there are hundreds of them, all held back by the same tower, so what could they be worth together?

**[pause, three seconds. The gold tail rises in a wave from left to right, up to the limit. Above it, a gold bar of promised progress grows to five needles.]**

In this made-up example, filling the ring promises five times as much progress as the needle. Whether a real tail is worth that much is a fair question, because a faint direction can also be noise. Jordan himself calls it speculation that some of them are rare, but matter for learning.

*The tables inside the blocks light up gold, "Muon". The word table and the exit stay grey, "AdamW". Single rows of the word table light up as words look themselves up.*

You wouldn't do this everywhere. No signal goes through the word table, because each word just looks up its row, so that one usually stays with AdamW. So does the table at the exit, and there Jordan says plainly that it's just what worked best.

## 7 · How much faster?

*Two lanes, AdamW and Muon. 31.4 and 24.9 minutes. Then twelve gold flags.*

So how much do you gain? In that public race, everybody trains to the same loss on the same eight graphics chips, and Muon took the record from about thirty-one minutes to twenty-five. Anyone could have put AdamW back in to beat it, and through the next twelve records, nobody did.

*The same lanes: 100% and 52%.*

A few months later, a company called Moonshot AI reported that Muon needed only fifty-two percent of the computation. So is it twice as fast?

**[pause, two seconds]**

*Eleven dials, all being turned. Then the lanes again: about 70% for small models, about 90% at 1.2 billion weights.*

Later that year, four researchers at Stanford put Muon, a range of rivals and AdamW itself through careful tuning. With small models, methods like Muon needed as little as seventy percent of the text to get equally far. At just over a billion weights, that had crept up to about ninety.

*Twice the same recipe with AdamW. In the second lane the step size is turned, and it stops half way. Then 52% or 90%.*

And whenever you hear "twice as fast", it's worth asking how hard anybody tried with the old method. In the same study, one popular recipe with AdamW became up to twice as fast when they changed nothing but its step size. Moonshot did tune its AdamW, though, so the matter isn't settled.

*The field of weights, with a tenth of it broken off in gold, and the three models.*

Still, even ten percent is a lot when a run keeps thousands of chips busy for weeks. DeepSeek-V4, GLM-4.5 and Moonshot's own Kimi K2 were all trained with some form of Muon.

## 8 · The same four numbers

*The list with two dark cells, the square again, the needle in its ring, and once more it opens.*

So let's go back to our four numbers. If they were only a list, throwing two of them away would make no sense. But they're a table that signals go through, and those two were the reason why one direction shouted and the other could hardly be heard.

*The text, the machine, the two ways to step. Then a screen with one line that falls and suddenly shoots up red, a dial beside it, and a question mark. End card: "Next: Conducting a Training Run".*

By now we have the text, the machine, and two good ways to take a step. But a real run keeps taking them for weeks, and somebody has to watch over it. Next time we'll sit down at the controls, where you mostly see one line on a screen. And when that line suddenly goes the wrong way, you have to decide what to do.

---

## For the video description

- **Look back:** in 3.2, what does Adam divide by, and why does that help a quiet weight? And in 1.2, why does the blame on a weight depend on the signal that comes up its wire?
- **Predict it:** a gradient of 1, −0.9, −0.9, 1. Which signals are loud now, and what does Muon make of it? (One and minus one is loud, one and one is quiet, and the answer is again 1, 0, 0, 1.)
- **Try it:** write the update with a plain singular value decomposition, and compare it with AdamW on a small model. Give both the same number of tries at tuning.
- **Fine print:** a gradient points uphill, so the step is taken against it; we leave out the minus sign. Adam's first step is each number divided by its own size, which gives four equal steps. On later steps it depends on the history, and needn't be this extreme. Muon's result is only fixed up to an overall scale, which the step size sets. The exact version gives 1, 0, 0, 1, and five rounds of the fast version give 0.74, −0.05, −0.05, 0.74. The ring is a simplified picture of how a step can go wrong; that filling it is the steepest way down under such a limit was shown by Bernstein and Newhouse. "Promised progress" is what the slope alone predicts: the strength of each direction times how far you go along it. In our made-up row of 768, filling the ring exactly promises 5.0 times as much as the needle, and five fast rounds 3.7 times. The curve is 3.4445x − 4.7750x³ + 2.0315x⁵, and the lengths are first divided by the size of the whole table. Repeating a table and its cube with fixed amounts is the method from the 1970s; the amounts in Muon's curve were tuned for speed in 2024. Lengths of 100, 1 and 0.1 come out as 0.70, 0.70 and 0.47, so a direction a thousand times fainter than the loudest isn't quite level after five rounds. GPT-2 uses its word table again at the exit; many newer models have a separate table there, and GLM-4.5 gives that one to Muon too. Evening out directions wasn't new: Shampoo (2018) comes close to it, Carlson and colleagues tried it on other networks in 2015, and Tuddenham and colleagues proposed a close relative in 2022. The three comparisons measure different things: the race counts minutes, Moonshot counts arithmetic, and the Stanford group counts the text needed to reach the same loss. One step of Muon takes a little longer than one of AdamW. Moonshot's 52% comes from models of up to 1.5 billion weights, not counting the word table, and it added weight decay and a rescaling of each table's step. The Stanford group tuned fully up to about half a billion weights; the settings for its largest models were predicted from those. There, "methods like Muon" are the ones that work on whole tables, and with a lot of text for the model's size, two others overtook Muon.
- **Read a page:** Jordan's post, from "Why is it good to orthogonalize the update?" on.
- **Papers:** Jordan et al. 2024, [*Muon: An optimizer for hidden layers in neural networks*](https://kellerjordan.github.io/posts/muon/) · Liu et al. 2025, *Muon is Scalable for LLM Training*, [arXiv:2502.16982](https://arxiv.org/abs/2502.16982) · Bernstein & Newhouse 2024, *Old Optimizer, New Norm*, [arXiv:2409.20325](https://arxiv.org/abs/2409.20325) · Wen et al. 2025, *Fantastic Pretraining Optimizers and Where to Find Them*, [arXiv:2509.02046](https://arxiv.org/abs/2509.02046) · Kimi Team 2025, *Kimi K2*, [arXiv:2507.20534](https://arxiv.org/abs/2507.20534) · GLM-4.5 Team 2025, [arXiv:2508.06471](https://arxiv.org/abs/2508.06471) · DeepSeek-AI 2026, *DeepSeek-V4*, [arXiv:2606.19348](https://arxiv.org/abs/2606.19348)
- **The race:** [modded-nanogpt](https://github.com/KellerJordan/modded-nanogpt)
