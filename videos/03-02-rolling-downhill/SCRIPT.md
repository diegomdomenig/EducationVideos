# 3.2 · Rolling Downhill: From SGD to AdamW

- **Draft 2, after the audit, and as spoken.** Narration is plain text and matches [`scenes/`](scenes)`*.txt`. *Italics* describe the picture.
- Nothing was trained or downloaded. Landscapes, lamps and balls carry the tag "illustration". Curves are redrawn from the papers and named as such on screen. The arithmetic of the two weights is exact, by [`experiments/two_weights.py`](experiments/two_weights.py). Sources in [`FACTS.md`](FACTS.md).

**Objects that run through the video**

- **The landscape.** Height is surprise: high ground glows gold, low ground is dark. It takes up where 3.1 ended.
- **The two balls.** Plain descent is a grey ball, Adam a bright white one. Both leave one dot per step.
- **The ravine**, a landscape of two weights only: across is "loud", along is "quiet".
- **The ten tanks of lamps**, the shot to remember. Each tank is one tenth of the text, each lamp one word, and gold stands as high as the surprise that is left.
- **The ferret**, from 1.2 and 1.3, beside "the". What happens to the quiet weight happens to the ferret.
- Red is for errors: the ball that is thrown out, the misplaced pull, the mistake in the proof. Blue doesn't appear.

---

## 1 · The race

*Night landscape of gold hills and a dark valley, drawn from height lines. A grey ball and a white ball stand on the same ledge, then roll: the white one runs down the valley, the grey one takes shorter and shorter steps. One dot per step.*

Same model, same articles, same starting point. Only one thing is different between these two, so watch what it does.

*The white ball is out of sight in the dark end of the valley. The grey one hardly moves.*

One of them runs right down the valley, and the other soon hardly moves at all.

*An arrow shows that height is surprise. Then the two curves from the 2024 paper.*

Height is surprise here, so learning means getting down, one step at a time. And this race is real: in 2024, a group in Vancouver trained a small GPT-2 both ways.

*A dashed line links the two points of equal surprise: 1,350 steps and 15,000.*

The fast one needed fewer than fifteen hundred steps to get where the slow one got in fifteen thousand.

*Back on the ledge. The grey ball is named, then the white one.*

The slow one walks downhill almost exactly as we did in Part 1. The fast one follows a rule called Adam, and the only difference is how they turn blame into a step.

*Title over the landscape: Rolling Downhill. From SGD to AdamW.*

So what does Adam do that rolling downhill doesn't?

## 2 · The first suspect: noise

*Every batch of pages tilts the ground its own way, and the ball's arrow swings with it.*

For years, a main suspect was noise. A model can't read everything before each step, so it works out its blame from a small batch of pages, and every batch gives it a slightly different idea of where downhill is.

*The ground shakes harder, then calms a little.*

With text, it's sometimes a wildly different one, and it seemed plausible that Adam copes better with such jolts.

*Pages fill the whole frame and pack into one block. The ground goes still.*

That's an idea you can test. In 2023, the same group let small models read the entire training text before every single step.

*The ball creeps on. Empty axes, with a gold bracket that wavers: the gap?*

If noise was the culprit, what should happen to the gap?

*The curves of the full-text experiment. The bracket opens wide.*

It should close, and it didn't. On the language tasks it even tended to get wider.

*The still landscape, and the grey ball that is still slow.*

So most of the trouble must lie somewhere else, and the obvious place to look is the shape of the ground.

## 3 · Two weights

*A ravine seen from above. A cut across it is a steep U; the ball swings up and down in it.*

Let's take a landscape with only two weights in it. The first one is loud, which means that if you move it a little, the surprise changes a lot.

*A cut along it is nearly flat.*

The second one is quiet, and its slope is a thousand times gentler. Together they make a ravine, with steep walls and an almost level floor.

*step = step size × blame, with one step size.*

Plain descent multiplies the blame by a step size, and all the weights share that one number. Let's set it to one.

*Step size 1: the ball drops to the floor in one step. Then a counter runs along the floor to 693, halfway.*

The loud weight lands at the bottom in a single step. The quiet one has only a thousandth of the blame, so it covers a thousandth of the way, and it will need about seven hundred steps just to get halfway.

*The ball is back at the start. The step size changes to 2.2.*

Then why not take larger steps? Let's try a step size a little above two.

*The ball jumps from wall to wall, higher each time, in red, and out of the frame.*

Now the loud weight overshoots, and ends up higher on the opposite wall than where it began. So its next step is longer still, until the ball is thrown right out of the ravine.

*limit: 2, set by the loud weight. The ball crawls.*

So the loudest weight sets the speed limit, and all the others have to keep to it.

## 4 · Momentum

*The ball zigzags and grows heavier. An arrow, the step before, shrinks to nine tenths, and the new blame is added at its tip.*

The oldest cure is to give the ball some weight of its own. Every step keeps nine tenths of the step before and adds the new blame to that, which is called momentum.

*Above, pushes up and down that cancel to a short arrow. Below, pushes laid end to end, as long as ten of them.*

Across the ravine, the pushes keep changing sides, so they mostly cancel out. Along the floor they all point the same way, and build up to a step ten times as long.

*Two balls race along the floor, with and without momentum, while a counter runs from 73 to 693. Then the valley, where the slow ball gets the label: with momentum.*

So the quiet weight now moves ten times faster, but it was a thousand times behind. And there's something I haven't told you: the slow model at the start had momentum all along, and it still got stuck.

## 5 · Why so quiet?

*The word table, a row of weights for each word. Blame arrows rain on the top rows and never reach the ferret's.*

So what could make some weights in a language model so loud, and others so quiet? Think of the word table from Part 2, where every word has a row of weights to itself.

*One arrow for the row 'river', the right answer. Then the rain again.*

A row gets most of its useful blame when its own word was the right answer. Which rows will hear from us all the time, and which hardly ever?

*A field of 524,288 specks, one for each word a step reads.*

It depends on how common the word is. In the race we saw, one step averages the blame over half a million words.

*Twenty thousand specks light up for 'the', a single gold one for 'ferret'. Both become arrows, and the ferret's shrinks to a point when it's divided by 524,288.*

If "the" was the right answer twenty thousand times, and "ferret" once, then the ferret's share of that average is tiny. It's one loud shout, watered down to a whisper.

*Bars for how often words turn up, zoomed out until the tail runs across the frame.*

You might object that rare words can't do much harm, precisely because they're rare. But there are so many of them.

*Ten equal boxes fill with lamps, one per word: two huge ones in the first, 34,187 specks in the last.*

Let's cut the text into ten equal parts. The first holds the most common words, and two of them nearly fill it. The last one holds the rarest, and there are tens of thousands, each hardly more than a speck.

*Two rows of ten tanks, plain descent above and Adam below. Gold stands as high as the surprise that is left.*

Now watch the surprise in each part separately.

*The upper row drains from the left. The last tank stays full and gets a red frame.*

With plain descent, the common words are learned quickly, and the ones in the middle follow slowly. But for the rarest tenth, after fifteen thousand steps, the model is still no better than before it had read a single page.

*The lower row drains everywhere.*

With Adam, all ten of them come down.

*The first tank, 'the', is dark. The last, 'ferret', glows.*

The slow model had learned "the" long ago, and it was still waiting for the ferret.

## 6 · Adam

*One large dial splits into forty-five, and each turns to its own setting.*

By now you could almost come up with the cure yourself, which is to stop sharing one step size. Adam, published in 2014 by Diederik Kingma and Jimmy Ba, gives every weight its own.

*Two strips of arrows as the blame comes in: a loud weight, and a quiet one that is hardly more than a line. An average arrow beside each.*

For each weight it keeps two running averages. The first is momentum again, the average of the recent blame, which tells you which way to go.

*A gold frame grows round each strip to its usual size. average ÷ usual size.*

The second keeps track of how large that blame usually is, in either direction. Then Adam divides the first by the second.

*1 ÷ 1 = 1, and 0.001 ÷ 0.001 = 1. The quiet strip is enlarged until its frame is as big as the loud one's.*

For our loud weight, the blame is about one, and it's usually about one, so the result is one. For the quiet weight, the blame is a thousandth, but it's usually about a thousandth too, and that's one again.

*The ravine becomes a round bowl. Ten even dots straight towards the bottom, past it, and back.*

With a step size of a tenth, both of them cover a tenth of the way. After about ten steps the ball reaches the bottom, runs a bit too far, and swings back.

*A grey ball falls down the loud side in one step.*

The loud weight on its own would have been quicker with plain descent, but now the quiet one gets there at the same time.

*A field of arrows of every size. They all become equally long, then the ones that keep turning round shrink.*

So Adam doesn't need to know what a rare word is. It hardly cares how loud the blame is, only whether it keeps pointing the same way.

## 7 · The W

*The fraction, and a tile: ferret.*

But that division has a side effect, and the ferret pays for it.

*Forty-four weights as bars. With every beat they all shrink a little.*

Large models are usually trained with a bit of housekeeping called weight decay. After every step, each weight shrinks by the same tiny fraction, which keeps the model from leaning too heavily on any single one.

*Two bars, a pull in the blame and a shrink after the step, sink equally far.*

An old way to get that is to add a small pull towards zero to the blame, and let the optimiser do the rest. With plain descent, it comes out exactly the same.

*The pull stands inside Adam's fraction. Two bars: the, ferret.*

So that's what people did with Adam as well. Can you see what goes wrong?

*0.01 ÷ 10 = 0.001 and 0.01 ÷ 0.1 = 0.1. One pull vanishes, the other grows, in red.*

The pull gets divided too. The loud weight's pull is divided by something large, and all but disappears. The quiet one's is divided by something small, and that makes it stronger.

*The ferret's bar is pressed down. × 100.*

So in this example, the ferret is pressed towards zero a hundred times harder than "the".

*The red term slides out of the fraction. Both bars shrink alike.*

In 2017, Ilya Loshchilov and Frank Hutter pointed this out, and their repair was to move that one term. First Adam does its dividing, and then every weight shrinks by the same fraction.

*AdamW, with a gold W.*

That's the W in AdamW, the version you'll usually meet today.

## 8 · How sure are we?

*The tanks again, with 'rare words?'. A turning double helix, the four letters, and how common each is. Then Adam's lead on DNA for growing batches.*

How sure are we about the rare words, though? It's still debated. In 2026, another team trained models on human DNA, where there are only four letters and none of them is rare, and Adam still came out ahead.

*The line for text is added. At the left it drops below zero: plain descent wins.*

They also found that when each step reads only a few passages, plain descent can keep up, or even win. So rare words are a leading explanation, but not the whole one.

*A page with a theorem, its last line marked.*

And Adam comes without a guarantee. The original paper had a proof that it gets there in the end, at least on simple landscapes.

*Two red strokes. A slope with one ball, from best to worst: one strong push left, two weak ones right, and the ball climbs towards the worst end.*

In 2018, three researchers at Google showed that the proof was wrong, with a problem so small that it has only one weight. On that one, Adam drifts to the worst point there is.

*The white ball runs down the valley.*

People kept using it anyway, because on real networks it tends to work.

## 9 · Within reach

*The grey ball in its valley, the common words beside it and the ferret far away.*

So our slow model never did anything wrong. It kept following the steepest way down, which for a very long time is to get better at the common words, and leave the ferret for later.

*Two square patches of the same slope, a ball on each.*

Both balls take the best step within reach. They just don't agree on what's within reach.

*A circle, and the ball goes to its lowest point. A square, and the ball goes to the corner.*

For plain descent, it's a circle around you. For Adam it's closer to a square, where every weight may go as far as any other, so it heads for the corner.

*A line of weights folds into a table. Circle, square, question mark. End card: Next, Muon.*

But neither of them cares that in the machine, the weights sit together in tables. So if we're free to choose what counts as a step, what would be the right step for a table?

---

## For the video description

- **Look back:** in 1.2, which two separate jobs did we split learning into, and which of them does this video belong to? And in 2.9, which table held a row for every word?
- **Pause and check:** in our ravine, the limit for the step size is 2. Suppose we choose 1.9. How does the loud weight move? (From 1 to −0.9, then to 0.81: it jumps from wall to wall and still settles, slowly. Above 2 it never does.)
- **Try it:** minimise ½(x² + y²/1000) from (1, 1) with plain descent, momentum and Adam, and draw the three trails. If you have a graphics card, train a small language model both ways and plot the surprise separately for common and rare words.
- **Fine print:** in the papers, "surprise" is the training loss in natural units, not bits, and the curves are the best of several step sizes for each method. The experiment of 2024 used batches of 512 passages, the one of 2023 the whole training text. The curves we drew from the 2023 paper are a run with dropout, another source of randomness, switched off as well (its Figure 11). The sizes of the ten lamp tanks follow Zipf's rule, by which the second most common word turns up half as often as the first, the third a third as often, and so on. In our ravine the momentum adds up blame, which makes steps ten times as long; Adam's version is a true average, which doesn't. Both of Adam's averages start at zero, and it corrects for that. It also adds a tiny number before dividing, so that it never divides by zero. After its ten steps the ball overshoots by about a quarter of the way and swings back. A row of the word table also gets a little blame when its word was wrongly expected, and in many models the table is used twice. For every weight, Adam has to store two extra numbers, and it builds on earlier methods that gave each weight its own step, above all AdaGrad and RMSProp. How far ahead it is depends on the size of the batches: with small ones, plain descent can catch up. The square is exact for a simplified Adam without averages. In our W example, "usually" stands for a blame that keeps changing sides.
- **Read a page:** page 2 of Kunstner et al. 2024, where Figure 1 has the whole argument in four small charts.
- **Papers:** Kingma & Ba 2014, *Adam*, [arXiv:1412.6980](https://arxiv.org/abs/1412.6980) · Loshchilov & Hutter 2017, *Decoupled Weight Decay Regularization*, [arXiv:1711.05101](https://arxiv.org/abs/1711.05101) · Reddi, Kale & Kumar 2018, *On the Convergence of Adam and Beyond*, [arXiv:1904.09237](https://arxiv.org/abs/1904.09237) · Zhang et al. 2019, *Why are Adaptive Methods Good for Attention Models?*, [arXiv:1912.03194](https://arxiv.org/abs/1912.03194) · Kunstner et al. 2023, *Noise Is Not the Main Factor Behind the Gap Between SGD and Adam on Transformers*, [arXiv:2304.13960](https://arxiv.org/abs/2304.13960) · Kunstner et al. 2024, *Heavy-Tailed Class Imbalance and Why Adam Outperforms Gradient Descent on Language Models*, [arXiv:2402.19449](https://arxiv.org/abs/2402.19449) · Zhang, Islamov et al. 2026, *Beyond a Single Explanation of the Adam–SGD Gap*, [arXiv:2606.14259](https://arxiv.org/abs/2606.14259)
