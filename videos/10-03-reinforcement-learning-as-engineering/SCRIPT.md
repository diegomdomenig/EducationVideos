# 10.3 · Why Reinforcement Learning Became an Engineering Problem

- **Draft 2, after the audit.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- No network was trained. The timeline is ours: a light simulation with random answer lengths, [`experiments/timeline.py`](experiments/timeline.py), stored in [`data/timeline.json`](data/timeline.json). Wherever it's on screen, it carries the tag "illustration". The same dice make the answers in all four versions, so every grey gap follows from the rules alone. Results named on screen come from the papers, listed in [`FACTS.md`](FACTS.md).

**The thread.** Two hours of a machine that trains a reasoning model, and more than half of the picture is grey. The viewer knows the cure from 10.2, which is to fill an empty seat at once. So why does nobody get on? Because each page is supposed to come from the newest model: the grey is the price of fresh pages. Each trick then gives up a little freshness for a lot of time, until the model is swapped in the middle of an answer. And the last twist is that even a perfectly fresh page can be off, because the two halves of the machine do their sums differently. For old pages, the ratio of 5.8 is the right tool. For the rounding, it's only a patch, and nobody quite knows why something so small can do so much harm.

**Objects that run through the video**

- **The wall. This is the shot to remember.** Thirty-two rows for the writing, a thicker band below for the learner, two hours from left to right, as wide as the frame. One image, painted from the data. Bright: somebody's writing. Grey: waiting. It's the same wall five times, and each time the bright strips slide left into the gaps: 6 steps, then 7, 9, 14. In section 4 it fills up completely, with music.
- **Model versions** are shades of the same warm white, one step brighter with each update, so you can see where an answer changes its writer half-way.
- **The step counter** in the corner of the wall, a row of ticks, one for each update.
- **The seats** and the passenger at the door come from 10.2.
- **The learner** is 5.7's tower. A pile goes in, light runs up and back down.
- **The tag**: a small number under every word, the chance it had when it was written. (We don't call it a note, because notes are the KV cache of 10.2.) A thin dark line crosses the wall at each swap, where the pen stops.
- White bars: chances, dashed for "when it was written", as in 5.8. Gold: the longest answer, and what surprises. Waiting is grey here, not red as in 10.1, because red is needed for the run that falls apart. No blue.

---

## 1 · Two hours, mostly grey

*Colours for the whole film: answers run from amber (the oldest model) to cream (the newest), chips glow while they work, empty seats are blue-grey, gold is the surprise.*

*Within half a second, as large as the frame: the wall, already filling from the left. Thirty-two bright strips start together, break off one by one, and leave grey behind them. A thin pause, and they all start again. After six rounds, the frame is full. Tag: "illustration".*

These are two hours in the life of a machine that's teaching a language model to reason. It has thirty-two seats, one for each row, and wherever a row is bright, somebody's writing an answer. Wherever it's grey, the seat is empty, and more than half of this picture is grey.

*Close on the first round. One strip is still going, alone, and turns gold. When it ends, all rows start again. Then outlines crowd into the grey, the next ones who'd like to get on, and are sent away again.*

You can see what they're waiting for, because in every round there's one answer that takes longer than all the others. But last time, we found the cure for that, which is to let the next one on as soon as somebody gets off. The people who built this machine know that as well as you do. So why would they leave these seats empty?

**[pause, two seconds. The picture draws back to the whole grey wall. Title.]**

This one is simulated, but real machines have the same trouble.

## 2 · One round

*Ten pages are written, get a tick or a cross, and the learner's tower beside them takes one step. Then the two jobs: large tokens appear one by one, with a flash of the weights for each, while whole pages drop into the tower. At the end, four writing chips above and the learner below.*

Let's follow a single round. A model writes a pile of answers, a checker scores them, and then it takes one small step. Writing goes token by token, with a trip to memory for each, while learning takes in whole pages at once. They're such different jobs that I've given each its own chips, with the writers on top and the learner below.

*One round, large. A clock. Strips end at 2, 5, 8 minutes. The gold one reaches 16.7. The pile falls into the tower, the band lights up for two minutes, and now the whole upper part is grey.*

The first answers are done after two minutes, but a model like this may think for as long as it likes, and the last one takes nearly seventeen. Then the learner needs about two minutes for its step, and in the meantime all the writers are waiting for the learner.

*The rows become twice as many: "64 seats, the same 32 answers". The clock goes back to 0, and a gold question mark lies over the empty rows.*

What if we buy more chips? Let's take twice as many seats for the same thirty-two answers. How much sooner is the round over?

**[pause, a good second]**

*The 32 new rows stay grey from end to end. The gold strip ends where it ended before.*

It isn't any sooner. An answer is written one token after the other, so a second chip can't make a start on its ending, and all we've bought is more grey.

## 3 · Fresh pages

*One page, "written by model 1", travels to the learner, whose sign changes from "model 1" to "model 2" on the way. The page turns grey. Then the wall: "the price of fresh pages".*

So why don't we fill the seats? It goes back to our small steps, where a page only spoke for the model that had written it. If somebody gets on now, the answer comes from the old model, and by the time we learn from it, there's a new one, and the page is out of date. So all this grey is the price of fresh pages, and we can ask how fresh they really have to be.

*The wall again, whole. The rounds slide together until each learning band lies under the next round. Counter: 6, then 7.*

Let's say a page may be one step old. Then the writers can start on the next pile while the learner works on this one, and in our two hours, we get seven steps instead of six. But those ragged edges are still there.

*The rows fill up: each strip gets a neighbour at once. The learner takes the first 32 that are done. At the left stands one plate of weights, with a thread to every row. Then "model 2 is ready": a small glowing plate knocks at it from below and isn't let in. A red cross on a single thread.*

So let's say one step old, or two, and fill the empty seats as well, with the learner taking any thirty-two answers as soon as they're done. That looks much better, until there's a new model to hand over. Everybody on board shares the same weights, so you can't change them for one passenger alone, and all thirty-two are in the middle of something.

*No strip starts any more. One after another they end, and a wedge of grey opens up. The last strip turns gold. Counter: 9.*

The careful way is to let nobody new get on, and wait until the last one's off. And there it is again, the longest answer. We've got to nine steps, but a third of the time is still lost.

Is there any way not to wait for it at all?

**[pause, three seconds]**

## 4 · In the middle of a sentence

*One answer, as large as the frame, its tokens appearing in one shade. Mid-sentence, a line of light sweeps through the chip behind it, and the next token comes in a brighter shade. The sentence goes on. Tag: "illustration". Citation: Piché et al., PipelineRL, 2025.*

In 2025, a group at ServiceNow published a way of doing just that for language models, which is to swap the model while it's writing. The pen stops for a moment, the new weights go in, and it carries on with the next word, as a slightly different model.

*The wall from close up, four models side by side, 5 to 8, from amber to cream. Many strips run across a border.*

So now there are answers that were begun by one model and finished by another. Doesn't that spoil them?

*Two towers, "before" and "after", almost the same. The strip of text lies in front of both, and both read it.*

Much less than you'd think, because one small step hardly changes the model, and the words so far are just text that it reads on from. It even keeps the old model's notes on them, and that hardly matters. The rest of the answer even comes out fresher, since it's written by the new model instead of the old one. And when the group measured it, answers with several authors stayed close to what the newest model would have written alone.

*The shot to remember, five seconds, with music. The wedges of grey close from left to right, the strips interlock like bricks, shades run through them in vertical waves. No empty seat is left in the upper part, only a thin dark line at each swap, where the pen stops. Counter: 9, 10, 11, 12, 13, 14.*

**[pause, five seconds]**

And this is our wall now, with fourteen steps in the same two hours, where we began with six.

## 5 · What the bill says

*Sixteen chips, eight write and eight learn. Then four lanes of tokens, the first one running: "the old system, 881 tokens a second". The other three appear as they're named, empty, each with a gold question mark. Citation: Olmo 3, 2025, Table 23.*

For a real case, the Allen Institute for AI timed its own machine, for a model called Olmo 3. It was the same two-hour test each time, on sixteen chips, with one more change switched on. The old system managed eight hundred and eighty-one tokens a second. Then they refilled the seats, tidied up how the writers pick up new weights, and swapped the model in the middle of the answer. Which one do you think made the big difference?

**[pause, a good second]**

*The lanes fill one after another, each as long as its number: 975, 1,358, and the last one in gold right across the frame, 2,949.*

Refilling the seats brought only about a tenth, and the tidying up helped more. And once the rest was in place, the swap more than doubled it. That makes it over three times as fast, without a new learning rule anywhere on the list.

*Eleven answers of one pile and their grey rest: "the average", "the longest" in gold, "up to 54% empty". Then the lengths even out, and the grey shrinks away.*

And are half of the chips really idle without all this? For their own answers, they worked out that it would've been up to fifty-four percent, because the longest were more than twice the average. But that's one model, and no law. If all the answers are about equally long, there's hardly any grey.

## 6 · Seven eighths

*The writer's chip, a fresh page, the learner's tower, both with the same sign: "model 5". Below: "chance now ÷ chance then = 1".*

There's a bug left, though, and it's a maddening one, because it hits even pages that are perfectly fresh, with writer and learner on the same weights, down to the last digit. I once told you about a ratio, the chance now divided by the chance then, and that for a fresh page, it's one.

*A strip: "The problem states", and an open slot. Two white bars grow over it: "writer 50%", dashed, and "learner 44%", solid. Citation: Zhong et al. 2026, Table 1.*

Here's a real page. The text so far is "The problem states", and the next word is "that". The writer gives it fifty percent, and the learner, with the same text and the same weights, says forty-four. So the ratio isn't one, it's seven eighths. How can that be?

**[pause, three seconds]**

*Two stacks of number tiles, the same tiles in a different order. Then a ruler of large steps: 1, 1.0078. Left: 1, and three crumbs of 0.003 fall on it one by one; each time the pointer jumps back to 1. Right: the crumbs roll together, 0.009, and the pointer climbs a step.*

The two halves run different programs, each built to be quick at its own job, and they may add up the same numbers in a different order. On paper, that changes nothing. But we round every number to two bytes, and just above one, the next number that fits is almost eight thousandths away. So take a one, and add three thousandths to it, three times over. If you go one by one, each crumb gets rounded away, and you're still at one. But if you sweep the crumbs together first, there's enough for a step up.

*A pair of bars for each word of the sentence, dashed for the writer, solid for the learner. All are level but one, and that one lights up.*

Most words still come out nearly alike, and only now and then, one doesn't. Is that worth worrying about?

*Two curves grow side by side, "hard maths problems solved", with the updates along the bottom. Together at first. After update 280 one turns red and drops from 29 to 7. The other climbs to 53. Citation: Zhong et al. 2026, Figure 2.*

A team at ByteDance and the University of Virginia trained the same model twice, and by their account, the only difference was whether the two halves agreed down to the last bit. With the usual mismatch, it got better for two hundred and eighty steps and then fell apart, from twenty-nine percent on a set of hard maths problems to seven. The one whose halves agreed got to fifty-three.

*The red curve, and beside it a page of code with every line ticked.*

People still argue about why something so small does so much. But imagine looking for that bug, when every line of your learning rule is right.

## 7 · A number under every word

*Two bars are made level, and the stream of words beside them slows down. Then "The problem states that", with an arrow under each word for how much it counts. Tags drop in between: 0.76, 0.94, 0.73, 0.50. The learner divides: 0.44 ÷ 0.50 = 7/8. The last arrow visibly shortens.*

You could force the two halves to agree, but then you give up the quickest way of doing the sums. Or you use that ratio. Under every word, the writer puts down the chance it had at that moment, and the learner divides by it, so here, the word counts for seven eighths.

*An old page as a field of arrows, each as long as its own ratio. Then the view draws back over hundreds of words of a fresh page: nearly all are equally long, and here and there, one isn't.*

For old pages, that's what the ratio was made for, but for the rounding, it's more of a patch.

*Two answers side by side, with two bars under every word, writer and learner. In one they match. In the other, several flash red, and the whole page drops out: "disagreed too much".*

One group found that it kept their training alive, while in the ByteDance runs, it wasn't enough by itself, and they also had to throw out answers where the two halves disagreed too much.

## 8 · Who waits for whom

*The very first wall, ragged and grey, and under it the last one, full. The same dice. 6 and 14.*

So those seats were empty because each page was supposed to be fresh, and that meant waiting for the longest answer. Once you accept pages that are a little out of date, most of the waiting goes away.

*A fan of pulls gathers into one average arrow, and a dot takes a small step along it. Then two staircases grow: 6 steps, fresh, and 14 in gold, each a tenth smaller.*

It's easy to think that the learning rule is the hard part, but it's still the one you know, with a pull, an average and a small step. What's decided here is how many of those steps you get for your money, even if each of them is a little less fresh.

*The learner's band fills the frame, three quarters grey. Then one single answer in gold, token by token, "at the pace it always had", until full rows appear all around it.*

There's still some grey at the bottom. At the Allen Institute, too, the learner spent three quarters of its time waiting for the next pile, so everything hangs on the writing. And nothing we did today has made a single answer come any sooner, because we've only filled the seats around it.

*One token, a long trip to memory, the next token. Then, in pencil grey, five words flicker ahead of the pen. End card: "Next: Guess Ahead".*

Every word still has to wait for the one before it, unless somebody could guess what's coming.

---

## For the video description

- **Look back:** in 5.8, why does a page that has become likelier need a bend? And in 4.6, what gets lost when a number has to fit into two bytes?
- **Pause and check:** four answers take 2, 3, 4 and 15 minutes, and nobody may start a new one before all are done. How much of the writing time is grey? (24 of 60 minutes are used, so 60 percent.)
- **Try it:** run [`experiments/timeline.py`](experiments/timeline.py), and give all the answers nearly the same length by turning `SIGMA` down. Which of the tricks is still worth it?
- **Fine print on the wall:** 32 places for writing, piles of 32 answers, 2.1 minutes for a step, six seconds to load new weights. Lengths are random, 7.8 minutes on average and 16.7 at most, set to resemble the Olmo 3 report (about 1,000 seconds to write a batch, 125 to learn from it). In the run we show, the writers are busy 44, 48, 66 and 100 percent of the time, with 6, 7, 9 and 14 steps; other seeds give 6, 7, 9 to 10 and 14 to 15. All 32 seats share one set of weights and switch together, which is our choice: if each seat could change its weights as soon as it's empty, refilling alone would give 14 to 15 steps, and in groups of eight, 10. Loading new weights counts as writing. All four start with empty seats, so over a longer time, the last way gets 15 steps in two hours and the first a little over 6. We count a place as busy or not. In reality, a chip with half of its places empty writes a bit faster for the others, so the real loss is somewhat smaller, and it's never quite 100 percent busy.
- **How much the tricks gain depends on the answers.** With nearly equal lengths, it's 11 steps against 16 or 17. With many short answers and a few long ones, 6 to 8 against 28 to 30. So from about 1.5 times to about 4 times, in our simulation.
- **How old are the pages?** In our simulation, between writing a word and learning from it, there's one update on average with "one behind" and with the careful refill, and 0.9 with the swap in mid-answer. The oldest answers were begun three updates earlier. Three in four have more than one author. Fourteen steps like that aren't worth quite as much as fourteen with fresh pages.
- **Don't you learn mostly from short answers, if you take the first 32?** At the very start, yes. After that, the long ones arrive as often as they're started, only later.
- **Fine print on Olmo 3:** two machines with eight A100 chips each, one writing and one learning, two hours per setting. The report counts tokens per second and doesn't say which model was used for the test. The changes were switched on one after another, so each bar includes those before it. A different order could divide the gain differently. Their first version of refilling was even slower than none, until a helper kept the queue full. In a full training run of their model with 7 billion numbers, the new machinery needed about six days instead of fifteen, with a similar result; it also had the ratio of section 7, so not all of that was about speed.
- **Who's idle, in other papers:** with separate chips for the two jobs and no overlap, each half waits while the other works (Noukhovitch et al.). At Alibaba and in Hong Kong, the longest answer took 25 to 32 times as long as the middle one (Gao et al.). For large batches in general, another group reports that uneven lengths cost 10 to 70 percent of what the chips could do (Xu et al.). There's no single number for everybody.
- **Fine print on the mismatch:** the sentence is from Table 1 of Zhong et al., a model with 8 billion numbers and the same weights in both programs. The learner's own first choice there was a colon and a new line, with 56 percent. The two curves are for a mixture-of-experts model with 30 billion numbers and a plain learning rule, scored on AIME 2024. A small model fell apart in the same way, and GRPO suffered too. Our sum with the crumbs is the principle, in the two-byte format that most models use; real chips often add up in finer numbers and round at the end.
- **When the ratio is enough:** at Thinking Machines, a run without it collapsed, one with it went smoothly, and so did one whose halves agreed exactly. At ByteDance, the writer's chance in the usual rule of 5.8 wasn't enough; a capped ratio together with throwing out whole answers came close to the exact version. The ratio corrects how much a word counts, but the learner still improves its own version of the model, not quite the one that writes.
- **Other remedies, and an open question:** Zhang et al. kept such runs alive by making the steps smaller. Qi et al. blame the number format, and use another two-byte format with finer steps, but Zhang et al. saw runs collapse with that one as well.
- **How old is too old?** In AReaL, pages up to eight steps old did almost no harm to a small model, once PPO's bend was centred on a recent model instead of the one that wrote the page.
- **A name you know:** one of the authors of PipelineRL is Dzmitry Bahdanau, who gave us attention in 1.8.
- **Read a page:** pages 48 and 49 of the Olmo 3 report, about how a real team chased the grey away.
- **Papers:** Noukhovitch et al. 2024, *Asynchronous RLHF*, [arXiv:2410.18252](https://arxiv.org/abs/2410.18252) · Fu et al. 2025, *AReaL*, [arXiv:2505.24298](https://arxiv.org/abs/2505.24298) · Piché et al. 2025, *PipelineRL*, [arXiv:2509.19128](https://arxiv.org/abs/2509.19128) · Olmo Team 2025, *Olmo 3*, [arXiv:2512.13961](https://arxiv.org/abs/2512.13961) · Zhong et al. 2026, *Diagnosing Training-Inference Mismatch*, [arXiv:2605.14220](https://arxiv.org/abs/2605.14220) · Zhang et al. 2026, *Beyond Precision*, [arXiv:2602.01826](https://arxiv.org/abs/2602.01826) · Qi et al. 2025, *Defeating the Training-Inference Mismatch via FP16*, [arXiv:2510.26788](https://arxiv.org/abs/2510.26788) · He et al. 2025, [*Defeating Nondeterminism in LLM Inference*](https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/) · Gao et al. 2025, *RollPacker*, [arXiv:2509.21009](https://arxiv.org/abs/2509.21009) · Xu et al. 2026, *BatchGen*, [arXiv:2606.21712](https://arxiv.org/abs/2606.21712)

## Notes for the recording

- Words to listen to: "Olmo" (OHL-moh), "ServiceNow", "ByteDance".
- "It isn't any sooner" is dry, not dramatic.
