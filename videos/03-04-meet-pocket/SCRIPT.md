# 3.4 · Conducting a Training Run: Meet Pocket

- **Final, after the audit, and as spoken.** Narration is plain text and matches [`scenes/`](scenes)`*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- **Pocket is imagined.** Nobody trained it. Its curve, its settings and its writing are made up by us, the voice says so, and they carry the tag "illustration". The other run is real: Meta's OPT-175B. Its two curves are read from the paper by [`experiments/opt_curves.py`](experiments/opt_curves.py). The ball that can't settle is simulated by [`experiments/settle.py`](experiments/settle.py). Sources in [`FACTS.md`](FACTS.md).

**Objects that run through the video**

- **The line.** Surprise over time, in glowing gold, drawn live. It stops, leaps, is wound back, and returns whole at the end.
- **The dial**, "step size", from 3.2. It only moves when the voice says so.
- **Pocket's page**, a lit sheet on which it types.
- **The save**, a white marker on the line.
- **The ravine and the ball** of 3.2, in cross-section.
- **Two charts on one axis**, OPT's staircase above its perplexity: the shot to remember.
- Red only for a run or a ball that blows up, and for mistakes. No blue, because no river is shown.

---

## 1 · Don't panic

*A gold line draws itself over a floor of small lights that runs to the horizon, one light per chip.*

Late in 2021, a team at Meta was training a language model on about a thousand chips, and they kept a logbook, which they later published.

*A page of the logbook. Its heading types itself and gets a marker stroke, and the line shoots out of the frame in red.*

Towards the end of it is a guide for whoever is on duty, and one of its headings reads: "Uh oh. The loss exploded. We don't know why."

*The line starts again. "loss = surprise", and an arrow for the good direction.*

The loss is what we've been calling surprise, and this line is how you watch it. It should be going down.

*The numbered instructions, word for word. Below them a counter runs up to $2,500 an hour.*

The first instruction is not to panic. The second is to ask the others, but if nobody answers within ten minutes, you'll have to decide by yourself, because every hour that the machines stand idle costs two and a half thousand dollars.

*An hourglass, a marker for the save, and a dial.*

So what can you do? You can wait, you can go back to an earlier save, or you can turn a dial.

*The dial comes forward and turns down. "smaller steps = slower learning?"*

The dial they usually turned is the step size, and they turned it down, which sounds like the price you pay for safety, because smaller steps ought to mean slower learning.

*The real curve of OPT-175B, from Figure 2 of the paper. At the first big cut it bends down.*

But the first time they made a big cut, this is what happened: the line began to fall faster.

*The title, then the dial and a fresh line.*

To see how that can be, let's take a seat at the controls ourselves.

## 2 · Pocket

*A small tower of six layers full of static gets its name. Its size beside GPT-2 small, to scale. Characters go in one at a time. Tag: imagined for this series.*

For that I'd like something much smaller, so picture a little language model, and let's call it Pocket. It has about ten million numbers, a twelfth of the small GPT-2, and it reads one character at a time.

*"never trained", beside the invented line and a page of invented writing.*

I haven't trained it. I've made up its line and its writing, so that they look like what you'd see in a real run.

*The 64 characters, each with an equally high white bar. A question, and silence.*

Pocket knows sixty-four characters, and all its numbers are still random. Before we take a single step, can you say what its average surprise should be?

**[pause, three seconds]**

*The grid is cut in half six times: 32, 16, 8, 4, 2, 1. Each cut adds a gold brick.*

If it has no idea, every character is equally likely, and you have to cut sixty-four of them in half six times to get down to one.

*The first point of the chart lands at 6 bits. A red one at 9.*

So the line has to start at about six bits, and if your screen says nine, something is broken, and you've found it for free.

*The first page of writing: noise.*

This is how it writes at the start.

*Pages go into the tower, white arrows come back down, and one new point appears.*

Then a handful of pages goes in, the blame comes back, every number moves by a tiny step, and the screen gets one more point.

*The line wobbles downwards.*

The line wobbles, because each handful is different, and some pages are harder than others.

*The page is wiped and typed again, first with common letters, then with half-words.*

After a while Pocket has noticed which letters are common, much like our counting machine in the very first video, and a bit later you can nearly pronounce what it writes.

## 3 · One dial

*The ten million numbers as grain, edge to edge. The dial comes out of it.*

You can't reach in and help it, because nobody knows what any of those ten million numbers should be. What you can choose is how long the steps are.

*Three charts, three dials. The first line hardly falls.*

Here are three Pockets that differ in nothing else. The first takes tiny steps, and it'll get there some time next year.

*The third falls, shudders, and leaves the frame in red.*

The last one takes steps that are too long, so it overshoots, lands higher than it was, and is thrown out, just as we saw in the ravine.

*The middle one sweeps down.*

The one in the middle is what we want, and you find it by trying.

*A steep rim with gentler country beyond. With the dial high, the ball leaps back and forth and is thrown out. Then: "Adam: what's usual here?"*

But the longest step that Pocket can bear isn't the same all the way along. At the start the ground is steep. And Adam, which judges each step by what's usual, hasn't seen enough yet to know what that is.

*The dial starts near zero and turns up, and the ball's steps grow with it.*

So you begin with the dial close to zero, and turn it up over the first few thousand steps. That's called a warm-up.

*Pocket's line goes on to about two bits, and the page has words.*

With that behind it, Pocket makes good progress. It's writing in words now, although they don't add up to much yet.

## 4 · A bad night

*The line stops, and the tower goes dark.*

And then the line stops. Nothing is wrong with Pocket, but the machine it runs on has died.

*A hall of lights. One goes out, and then all of them.*

On a large run, this happens all the time, because the chips have to wait for each other at every step, so when one of them dies, they all stand still.

*The line rolls back to its marker and carries on. "every number, and Adam's two averages"*

You go back to the last save, which holds every number in the model and Adam's two averages, and carry on from there.

*419 small squares fall onto 54 days, with three of them in gold: "only 3 needed much help from a person". How they spread over the days is invented, and the frame says so.*

When Meta trained the largest Llama 3 on sixteen thousand chips, they counted four hundred and nineteen unplanned stops in fifty-four days. That's one every three hours, and programs dealt with nearly all of them.

*The line leaps. Hourglass, marker and dial stand beside it. Silence.*

But now the line has jumped, and that's the other kind of trouble. Do you wait, go back, or turn the dial?

**[pause, about two seconds]**

*The line sinks back. Then a second leap that doesn't, and the way back to the marker.*

Often it comes down again by itself, so you wait. When it doesn't, you go back to the save and try again.

## 5 · Step 37,000

*"size of the blame", redrawn from the logbook: nearly flat, and then a needle at step 37,400.*

At Meta, just before the first of December, the run broke down around step thirty-seven thousand four hundred.

*That run shrinks to a thin row at the top. Below it, large, the tries from the save at 37,000, one after another: other settings, then the old step size again, which ends in the same place.*

They went back to a save at thirty-seven thousand, and for two days they tried one thing after another. Some tries got a little further, and one broke down in almost exactly the same place.

*A row of pages stands below, and the one under the needle glows. "stopped by the blame, not the loss"*

After a restart, the model reads the same pages in the same order, so you'd suspect that there's a poisonous page in there. And the pages did have a part in it, because the blame kept jumping at the same spots.

*The last try moves up too. A new one, with the dial turned down by a quarter. It crosses the dashed line and runs on.*

Then they went back to that same save once more, and this time, as far as the log shows, all they changed was the step size, by a quarter. And the run went past.

*A ball on gentle ground, taking even steps.*

So it looks as if a page can give the push, while the length of your steps decides whether you fall.

*The ground drops away. The bar "blame now" is high, the bar "usual" still low, and the ball flies off.*

If the ground suddenly gets steeper, for instance, Adam's idea of what's usual is out of date, and it takes a step that's much too long.

*The page of the logbook again, with the marker on "We don't know why."*

That's one way it can happen. In a big run, nobody can always tell which it was, so the heading in the logbook is still an honest one.

## 6 · The staircase

*The sentence from the guide: "As of Dec 7, this seems to buy us a couple days."*

So the run was moving again, though not for good. According to the guide, a cut like that usually bought them a couple of days.

*The page goes, and two empty charts take its place.*

But that wasn't all the smaller step did.

*The shot to remember. Above, the step size over the whole run, a staircase; below, the perplexity, on the same axis.*

This is the step size over their whole run, and below it is the perplexity on text that the model wasn't trained on, which is our surprise turned back into a number of choices.

*A bright bar joins the first two big cuts to the bend below them.*

The first big cuts are here, and right below them, the line falls nearly four times as fast as before.

*Close-up of step 61,000. Above, the step goes up. The line below is hidden. Silence.*

And here, nine days later, they turned the dial up again. By now the line was only creeping down. What do you think it does?

**[pause, three seconds]**

*The cover fades. The line runs level, then falls again.*

It stops, for about five thousand steps.

## 7 · Why the line fell

*Inside the ravine, its cross-section drawn in white. The ball jumps from wall to wall, once per handful of pages. A dashed line marks its average height.*

Let's go back to the ravine and see why. Close to the bottom, every handful of pages gives you a slightly different idea of where the bottom is. So the ball keeps jumping from one wall to the other, and on average it stays at this height.

*"noise", while the ground sways.*

In our race, noise wasn't what held the slow ball back. But down here, it's what keeps any ball from settling, Adam's too.

*A small screen: the line goes flat.*

On your screen, that's a line that has almost gone flat, and it looks as if the model had learned all it can.

*"half the step". Silence.*

Now I cut the step in half, on the same ground, with the same noisy pages. Where does the ball go?

**[pause, three seconds]**

*The dial drops, the jumps shorten, and the dashed line sinks. On the screen, the line goes over a ledge.*

It sinks, because it had never been at the bottom, only as low as you can get with steps of that length.

*"learning faster?" is crossed out. "no more jumping from wall to wall"*

So the line didn't drop because the model was suddenly learning faster. It dropped because the ball had stopped jumping from wall to wall.

*"at Meta: probable, not tested"*

That's probably a good part of what happened at Meta too, although nobody there set out to test it.

## 8 · Long steps, then short ones

*The ravine from above, with the goal far to the left. Two balls: short steps crawl along the floor, long ones zigzag far ahead.*

Then why not take small steps from the beginning? Remember that a ravine also has a length. Adam evens out a lot of that, but not all of it, and with small steps you'd crawl.

*Near the goal, the ball with the long steps takes short ones.*

So you want long steps for travelling, and short ones for settling in.

*Two simulated lines. The one that cuts early drops first, then crawls. The other drops below it near the end.*

And most of that drop comes only once. If you cut early, you get a lovely one tonight, and then you crawl for the rest of the run, while the one who waited looks worse for a long time and ends up lower.

*The dial draws its plan: warm-up, long steps, cooling.*

That's one good reason why most runs follow a plan like this one, with a warm-up, a long stretch of long steps, and then a slow cooling.

*OPT's planned slope as a dashed line, and its real staircase over it.*

The team at Meta had planned a gentle slope as well, and the staircase is what the nights made of it.

## 9 · Ten million numbers

*The dial turns down, and Pocket's line goes over a ledge to 1.3 bits. The page is typed again: "The baker left the lamp on so that the boat could find the harbour."*

So let's cool Pocket down as well. It was writing in words, and now there's a sentence, with a lamp that's there for a reason.

*The whole run on one screen, with the pages along it, the leap, the way back, and the path of the dial. Then the ten million numbers, no longer static.*

Here's the entire run. The person at the controls chose a length for the steps, changed it when the line told them to, and a few times went back and tried again. Not one of the ten million numbers was set by hand.

*The last page, marked "invented". Then one guess: "The baker left the lamp o", and four bars for the next character.*

Pocket's lamp is my invention, but real models are trained in just this way. All they're ever scored on is what comes next, and whatever they pick up about spelling, or about bakers, they pick up because it makes the guessing a little easier.

*"What else is in there?" End card: Next, Three Papers and a Bet.*

So how much more could be hiding behind that one small task, and who was the first to bet on it?

---

## For the video description

- **Look back:** in 3.2, what limits the step size in a ravine? And in 1.1, how do you turn bits of surprise into a number of choices?
- **Pause and check:** a model that reads whole tokens, with GPT-2's vocabulary of 50,257, hasn't been trained yet. What should its surprise be? (The number of halvings from 50,257 to 1, about 15.6 bits. In the natural units that most training programs show, that's 10.8.)
- **Try it:** take any small training script. Make it blow up on purpose with a step size that's ten times too large, then rescue it in three ways: a smaller step, a warm-up, and a limit on the size of the blame.
- **Fine print:** Pocket was never trained; its curve, its settings and its writing are ours. What we call the step size is the learning rate. OPT-175B ran on 992 graphics chips from November 2021 to January 2022. Its runs around step 37,400 weren't stopped by the loss, which hardly moved. The run uses low-precision numbers with a scaling factor, and when the blame overflows, that factor collapses and training grinds to a halt. Between the two runs that broke down in the same place lay two others with changed optimiser settings, which got to steps 37,725 and 38,414; the repeat of the old step size also handled the scaling factor a little differently. After the first cut the team tried other settings for a day before they went on with that run, and more cuts followed. Only the first two cuts show a clear bend in the line. The rise at step 61,000 came together with a change of software, so it isn't a clean experiment either. The ball in the ravine is a simplified picture of why a smaller step lowers the loss. Not every recipe cools the step down, and newer methods try to do without. "Six bits" holds for 64 equally likely characters. Most programs count in natural units, where the right start is 4.2 rather than 6.
- **Read a page:** page 3 of the OPT paper, where the staircase and the curve are printed one above the other. Then pages 106 and 107 of the logbook.
- **Papers:** Zhang et al. 2022, *OPT: Open Pre-trained Transformer Language Models*, [arXiv:2205.01068](https://arxiv.org/abs/2205.01068), with its [logbook and notes](https://github.com/facebookresearch/metaseq/tree/main/projects/OPT/chronicles) · Llama Team 2024, *The Llama 3 Herd of Models*, [arXiv:2407.21783](https://arxiv.org/abs/2407.21783) · Wortsman et al. 2023, *Small-scale proxies for large-scale Transformer training instabilities*, [arXiv:2309.14322](https://arxiv.org/abs/2309.14322) · McCandlish et al. 2018, *An Empirical Model of Large-Batch Training*, [arXiv:1812.06162](https://arxiv.org/abs/1812.06162)
