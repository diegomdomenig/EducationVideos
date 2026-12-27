# 3.4 · Conducting a Training Run: Meet Pocket

- **Draft 1, before the audit.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- **Pocket is imagined.** Nobody trained it. Its curve, its settings and its writing are made up by us, and carry the tag "illustration" whenever they're on screen. The other logbook is real: Meta's notes on OPT-175B. Its two curves are read from the paper by [`experiments/opt_curves.py`](experiments/opt_curves.py), stored in [`data/opt.json`](data/opt.json). The ball that can't settle is simulated by [`experiments/settle.py`](experiments/settle.py), stored in [`data/settle.json`](data/settle.json). Sources in [`FACTS.md`](FACTS.md).

**Objects that run through the video**

- **The line.** Surprise over time, one glowing gold point per step, drawn live from left to right across the whole frame, with a wobble. Pocket's line is the spine of the video. It stops, leaps and is wound back, and the whole of it returns at the end.
- **The dial.** One large round dial, "step size", at the lower right whenever somebody is at the controls. It's the dial from 3.2, and it only moves when the voice says so.
- **Pocket's page.** A lit sheet beside the line, on which Pocket types. The same sheet each time, so you can see its writing improve.
- **The save.** A small bright marker pinned to the line. Going back means that the line rolls up to its marker like a tape measure.
- **The ravine and the ball** of 3.2, first from the side, then from the air. This is where the "aha" happens.
- **Two charts, one clock.** OPT's step size above, its perplexity below, sharing one time axis. This is the shot to remember.
- Red only for a run that blows up. No blue, because no river is shown.

---

## 1 · Don't panic

*Within half a second: a gold line falling gently from the left, close up, wobbling. Behind it, out of focus, a thousand small lights. The line runs level for a moment, and then goes straight up, out of the frame, in red.*

Late in 2021, a team at Meta was training a language model on about a thousand chips, and they kept a logbook, which they later published. Towards the end of it is a guide for whoever is on duty, and one of its headings reads, "Uh oh. The loss exploded. We don't know why."

*The page of the logbook as a lit sheet, the heading under a marker. Then "Don't panic." and "10 minutes" light up, and a meter starts to run: $2,500 per hour. Citation: OPT-175B Logbook, p. 106.*

The first instruction is not to panic. The second is to ask the others, but if nobody answers within ten minutes, you'll have to decide by yourself, because every hour that the machines stand idle costs two and a half thousand dollars.

*The page slides off. Three large objects are left in front of the line: an hourglass, "wait"; the save marker, "go back"; the dial, "step size". The dial turns down a notch.*

So what can you do? You can wait, you can go back to an earlier save, or you can turn a dial. The dial they usually turned is the step size, and they turned it down, which sounds like the price you pay for safety, because smaller steps ought to mean slower learning.

*The real perplexity curve of OPT, large. It comes in gently, the dial clicks down at 37,000, and the curve bends and drops. Freeze on the bend. Citation: Zhang et al. 2022, Figure 2.*

But when they did it, this is what happened: the line on their screen began to fall faster.

**[pause, one second. Title.]**

To see how that can be, let's take a seat at the controls ourselves.

## 2 · Pocket

*A small tower, 2.9's machine shrunk until it fits in a hand, turning slowly in the middle of the frame, its tables full of static. Its name appears under it. Tag: "imagined for this series". Next to it, GPT-2 small to scale, twelve times the area.*

For that I'd like something much smaller, so picture a little language model, and let's call it Pocket. It has about ten million numbers, a twelfth of the small GPT-2, and it reads one character at a time. I haven't trained it. I've made up its curve and its writing, so that they look like what you'd see in a real run.

*The 64 characters fly in and stand as a grid, eight by eight: A to Z, a to z, 0 to 9, a space, a full stop. All 64 white bars equally high. Then the grid is cut in half, again and again: 32, 16, 8, 4, 2, 1. Six gold bricks stack up.*

Pocket knows sixty-four characters, and all its numbers are still random. Before we take a single step, can you say what its average surprise should be?

**[pause, three seconds]**

If it has no idea, then every character is equally likely, and you have to halve sixty-four of them six times to get down to one. So the line has to start at about six bits, and if your screen says nine, something is broken and you've found it for free.

*The first gold point lands at 6 on the big empty chart. On the page: "kQ7vZ mB2xUe.9RtWq0jLh". Then the round as one fluid loop: a handful of pages in, white blame arrows down, the tower twitches, one new point. The loop speeds up until it's a hum, and the points become a line.*

And this is how it writes. Then we start: a handful of pages goes in, the blame comes back, every number moves by a tiny step, and the screen gets one more point. The line wobbles, because each handful is different and some pages are harder than others.

*The line falls steeply to 4.3. The page is wiped and typed again: "e taoh n si rnea. otd el i hsa". A little further, 3.1: "the wos ther an boun he ting. Sall".*

After a while Pocket has noticed which letters are common, much like our counting machine in the very first video, and a bit later you can nearly pronounce what it writes.

## 3 · One dial

*The tower's ten million numbers as a field of fine grain, edge to edge, shimmering. A hand reaches in, and the grain closes over it. The field shrinks away, and the dial is left.*

You can't reach in and help it, because nobody knows what any of those ten million numbers should be. What you can choose is how long the steps are.

*Three charts grow out of one starting point, across the whole frame. Left: the line sags hopelessly slowly. Right: it dives, shudders, and shoots out at the top in red. Middle: down in a smooth sweep. Under each its page: noise, a single letter repeated, half-words. Tag: "illustration".*

So here are three Pockets that differ in nothing else. The first takes tiny steps, and it'll get there some time next year. The last one takes steps that are too long, so it overshoots, lands higher than it was, and is thrown out, just as we saw in the ravine. The one in the middle is what we want, and you find it by trying.

*The middle dial by itself. Behind it, the ground: a steep, jagged rim at the left, gentler country to the right. A band, "how much it can bear", narrow at the rim, wide beyond. The dial starts near zero and turns up with the band.*

But the longest step that Pocket can bear isn't the same all the way along. At the start the ground is steep and changes quickly, and Adam, which scales each step by how loud the blame usually is, has only seen a few handfuls and hardly knows what's usual. So you begin with the dial close to zero, and turn it up over the first few thousand steps. That's called a warm-up.

*The dial reaches its top. The line pours down to 2.4, the camera running along with it. The page: "the boat was under a morning and the lamp said no." The save marker is pinned to the line.*

With that behind it, Pocket makes good progress. It's writing in words now, although it has no idea yet what they're for.

## 4 · A bad night

*The gold point stops in mid-air. Nothing follows it. The dial and the page dim. Then the back of the room comes into focus: sixteen thousand small lights, one image, and they all go dark in a wave that spreads from a single one.*

And then the line stops. Nothing is wrong with Pocket, but on a large run, this is what you'd see most often. All the chips have to wait for each other at every step, so when one of them dies, they all stand still. You go back to the last save, which holds every number in the model and Adam's two averages, and carry on from there.

*A strip of 54 days across the frame. 419 white ticks rain down onto it. Three of them turn gold. The line of the strip keeps running through them. Citation: Llama 3, 2024, p. 13.*

When Meta trained the largest Llama 3 on sixteen thousand chips, they counted four hundred and nineteen unplanned stops in fifty-four days, which is one every three hours. By then, programs dealt with nearly all of them, and only three needed much help from a person.

*The line runs again. A wobble, and then a leap to twice the height. The point hangs there. The three objects of section 1 glide in: hourglass, marker, dial.*

But now the line has leapt, and that's the other kind of trouble. Do you wait, go back, or turn the dial?

**[pause, three seconds. The line sinks back by itself. Relief. Then a second leap, and this one keeps climbing, red.]**

Often it comes down again by itself, so you wait. When it doesn't, you go back to the save and try again. Around the first of December, the team at Meta did that from step thirty-seven thousand, and the run died again in almost exactly the same place.

*OPT's own gauge, "size of the blame", from 36,000 to 37,400, almost flat, then a needle up to 16. Rewind to 37,000. Again, flat, and a needle at the same spot. A stack of pages runs along below, and the page under the needle glows. Citation: OPT-175B Logbook, pp. 44–46.*

You can guess what they suspected, because after a restart the model reads the same pages in the same order. Surely there's a poisonous page in there. And the pages did have a part in it, since the blame kept jumping at the same spots.

*Rewind a third time. The dial clicks down by a quarter. The same stack of pages runs along below, over the glowing page, and on, past the dashed line where the others ended.*

But then they went back to the same save once more, and as far as the log shows, all they changed was the step size, by a quarter. This time the run went straight past.

*The ball of 3.2 on gentle ground, with its two gauges, "which way" and "how loud, usually". The ground ahead suddenly folds into a steep wall. The gauge "usually" creeps up far too slowly, the step stays long, and the ball flies.*

So a page can give the push, but how long your steps are decides whether you fall. We know some of the ways that can happen. If the ground suddenly gets steeper, for instance, Adam's idea of what's usual is out of date, and it takes a step that's much too long. In a big run, though, nobody can always tell which it was, and the heading in the logbook is still an honest one.

## 5 · Faster by slowing down

*The shot to remember. Two charts, one above the other, sharing one clock, the full width: "step size" and "perplexity". A vertical light sweeps from the left through both. Above, a steep ramp, a long gentle slope, then a cliff, and another. At each cliff the light pauses, and the line below bends down. Citation: Zhang et al. 2022, Figures 1 and 2.*

So the run was saved, but that wasn't all the smaller step did. This is the step size over the whole of their run, and below it is the perplexity on text that the model wasn't trained on, which is our surprise turned back into a number of choices. The first big cut is here, and right below it the line suddenly falls nearly four times as fast as before.

*The light stops at 61,000. Above, the step size jumps up. The line below is hidden behind a curtain of mist.*

And here, ten days and several cuts later, they turned the dial up again. What do you think the line does?

**[pause, three seconds. The mist lifts: the line stops falling, and stumbles along level.]**

It stops coming down, and for about five thousand steps it stays where it is.

*Down into the ravine, from the side, walls gold, the ball close to the bottom. Page tiles flash past, and with each handful the ground tilts a little the other way. The ball hops from wall to wall and never gets lower. A dashed line marks its average height.*

Let's go back to the ravine and see why. Close to the bottom, every handful of pages gives you a slightly different idea of where the bottom is. So the ball keeps jumping from one wall to the other, and on average it stays at this height. On your screen, that's a line that has almost gone flat, and it looks as if the model had learned all it can.

*The dial comes down to half. Freeze, with the ball in mid-air.*

Now I cut the step in half, on the same ground, with the same noisy pages. Where does the ball go?

**[pause, three seconds. The hops shorten, and the ball sinks between the walls. The dashed line drops to less than half. Beside it the curve goes over a ledge.]**

It sinks, because it had never been at the bottom, only as low as you can get with steps of that length. So a flat line doesn't have to mean that there's nothing left to learn. It can also mean that your steps have become too long for the place you're in. That's probably a good part of what happened at Meta too, although nobody there set out to test it.

*The camera rises, and the ravine runs on for miles. Two balls in it: one with small steps, tucked in low between the walls and barely moving along; one with long ones, clattering from side to side and far ahead.*

Then why not take small steps from the beginning? Remember that a ravine also has a length. Along its floor the slope is gentle and the way is long, and with small steps you'd crawl. So you want long steps for travelling and short ones for settling in.

*Two curves race, "cut early" and "cut late". The early one drops first and looks like the winner, then crawls. The late one hangs above it for a long while, then falls right through it. Tag: "illustration".*

And most of that drop comes only once. If you cut early, you get a lovely one tonight, and then you crawl for the rest of the run, while the one who waited looks worse for a long time and ends up lower.

*The dial draws its own path: up quickly, a long high arc, slowly down. Over it OPT's staircase in pale white. Citation: Llama 3, 2024, p. 14.*

That's why most runs follow a plan like this one, with a warm-up, a long stretch of long steps, and then a slow cooling. Llama 3 went down to a hundredth of its longest step. The team at Meta had planned a gentle slope as well, and the staircase is what the nights made of it.

## 6 · Ten million numbers

*Pocket's line again, on its high, level stretch. The dial starts to turn down, slowly, by itself. The line goes over the ledge: 1.7. The page is wiped, and Pocket types, one character at a time: "The baker left the lamp on so that the boat could find the harbour."* **[pause, two seconds]**

So let's cool Pocket down as well. It was writing in words, and now there's a sentence, with a lamp that's there for a reason.

*The camera pulls back until the whole line fills the frame from edge to edge: the six bits at the start, the warm-up, the gap, the leap and the rewind, the ledge. Five pages hang along it, from noise to sentence. The dial's path runs below. The marks of a person's hand are few, and gold.*

Here's the entire run. If you count what the person at the controls did, there isn't much to count. They chose a length for the steps and changed it when the line told them to, and a few times they went back and tried again. Not one of the ten million numbers was set by hand.

*Behind the line the field of fine grain returns, and it isn't static any more: slow patterns move through it. The last page glows, "The baker left the lamp on…". One question mark after the harbour, blinking like a cursor. End card: "Next: Three Papers and a Bet".*

All we ever scored it on was the next character. It learned about spelling and baker's lamps only because that made the guessing a little easier. So how much more could be hiding behind that one small task, and who was the first to bet on it?

---

## For the video description

- **Look back:** in 3.2, what limits the step size in a ravine? And in 1.1, how do you turn bits of surprise into a number of choices?
- **Pause and check:** a model that reads whole tokens, with GPT-2's vocabulary of 50,257, hasn't been trained yet. What should its surprise be? (The number of halvings from 50,257 to 1, about 15.6 bits. In the natural units that most training programs show, that's 10.8.)
- **Try it:** take any small training script. Make it blow up on purpose with a step size that's ten times too large, then rescue it in three ways: a smaller step, a warm-up, and a limit on the size of the blame.
- **Fine print:** Pocket was never trained; its curve, its settings and its writing are ours. What we call the step size is the learning rate. OPT-175B ran on 992 graphics chips from November 2021 to January 2022. The guide in the logbook is also meant for a warning sign that comes before the loss itself: the run uses low-precision numbers with a scaling factor, and when the blame overflows, that factor collapses and training grinds to a halt. That's how the runs around step 37,400 ended, and the loss line itself hardly showed it. Between the second and the third try, the log mentions no change apart from the step size (its peak went from 1.2 to 0.9 in units of 1/10,000). The jumps in the blame came back at the same places, which the team put down to the data. In between, two tries with other changes to the optimiser had got a little further before they failed as well. Restarts weren't perfectly repeatable, and one try at each setting isn't a proof. The step size of the paper also slopes down gently between the cliffs. When it went up again at step 61,000, the team had just repaired something in their software, and wanted to be back at GPT-3's value. "Four times as fast" compares the two thousand steps after the first cut with the four thousand before it; afterwards the curve goes on at about its old pace. That smaller steps let the model settle is the standard picture, shown here on two weights, and not something the OPT team measured. They did note that activations and gradients became calmer, and that this surprised them. Reading more pages before each step also calms the ball, at the price of more work per step: McCandlish et al. show how much that's worth. Loss spikes are still being studied. Another known trouble is attention scores that keep growing, though that tends to spoil a run slowly.
- **Read a page:** page 3 of the OPT paper, where the staircase and the curve are printed one above the other. Then pages 106 and 107 of the logbook.
- **Papers:** Zhang et al. 2022, *OPT: Open Pre-trained Transformer Language Models*, [arXiv:2205.01068](https://arxiv.org/abs/2205.01068), with its [logbook and notes](https://github.com/facebookresearch/metaseq/tree/main/projects/OPT/chronicles) · Llama Team 2024, *The Llama 3 Herd of Models*, [arXiv:2407.21783](https://arxiv.org/abs/2407.21783) · Wortsman et al. 2023, *Small-scale proxies for large-scale Transformer training instabilities*, [arXiv:2309.14322](https://arxiv.org/abs/2309.14322) · McCandlish et al. 2018, *An Empirical Model of Large-Batch Training*, [arXiv:1812.06162](https://arxiv.org/abs/1812.06162)
