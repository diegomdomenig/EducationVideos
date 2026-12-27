# 10.10 · Rebuilding the River: Beyond Residual Connections

- **Draft 2, after the review, as recorded.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- We trained nothing. The sixty tables in sections 3 and 4 are computed by [`experiments/mixing.py`](experiments/mixing.py); shares, strengths and the training curve are read out of the papers' own figures by [`experiments/read_figures.py`](experiments/read_figures.py) and [`experiments/loss_curve.py`](experiments/loss_curve.py). Everything else is sourced in [`FACTS.md`](FACTS.md). The drawings in the river are our illustration.

**The thread.** Every floor pours into one river, and all the next floor gets is the total. More room helps, once a rule stops the channels from swelling, but each channel is still one thing of fixed size, handed on and added to: the suitcase of Part One, stood upright. So the cure is the old one. Keep everything, and look back.

**Left out after the review:** models that go round their floors several times. It was a second subject after the ending had already begun. It's in the description.

## 1 · Seven

*Two wide streams come in from the left, each with a question mark, and leave as one river with a large 7 on it. Then silence. [pause]*

I'm thinking of two numbers. I've added them up, and the result is seven. Can you tell me which two they were?

*3 and 4, 5 and 2, 100 and −93 take turns on the two streams. The river and its 7 stay as they are.*

You can't, because it could have been three and four, or five and two, or a hundred and minus ninety-three, and the seven would look the same every time.

*The river stands upright and climbs past ninety floors, two streams a floor, while a counter runs to 180. Near the top everything goes dark but the river: What did floor 3 write? It only shows the total.*

A language model adds things up as well. On every floor, two steps pour something into the river, so near the top of a model with ninety floors, close to a hundred and eighty streams have gone in. If a floor up there needs what the third one wrote, what it gets to see is the total.

*A large plus sign in the river, with the year running from 2015 to 2025. In 2026 it breaks loose and turns. Title: Rebuilding the River. Beyond Residual Connections.*

That plus sign goes back to 2015, and for ten years practically every large model kept it as it was. In 2026, several of the largest open models, Kimi K3 among them, rebuilt it. So what's wrong with adding things up?

## 2 · Fog

*The river fills the frame like a window. A drawing of a cup falls in. Tag: illustration.*

To see what that does, let's have every floor pour in a picture. The first one brings a cup, and right after that, the cup is all there is in the river.

*Key, fish, house, then sixty drawings, averaged. The window goes to fog.*

A few floors on, there's also a key in there, and a fish, and a house, and the cup is hard to make out. After sixty floors, it's fog.

*A lone 7 beside the foggy river, in which a gold line finds the cup.*

That's a little too gloomy, though. With a single number, the parts are gone for good, but a river has thousands of numbers, so a floor can often still pick out an old note, as we saw in Part Two. That's why this has worked for so long.

*The river on its side, floor 1 at the left. The cup's share is a gold wedge that thins to a thread, while the streams joining from above get wider.*

But every new stream makes the old note a smaller part of the whole, and whoever wants to be heard has to pour harder.

*27 columns of water from the paper's Figure 5b, 1.07 and 12.15 marked.*

Moonshot, the company behind Kimi, measured that in one of its own models. Here are its twenty-seven floors from left to right, and upwards, how strongly they pour. The lowest ones only whisper, and the top one pours about eleven times as hard as the one in the middle.

*The columns dim but for the top one, whose light doesn't get through to the first floors.*

That's how the people who rebuilt the river explain it: by the time you get to the top, the early notes are too hard to get back.

## 3 · Four channels

*The river splits into four braided channels. At each floor, gold frames mark the ones it uses.*

What would you do with a crowded river? One idea is to make more room, and let it split into four channels. Each floor learns which of them to use, and between floors, the channels swap some of their water.

*One crossing, large, and beside it its table. Column after column lights up with the water it stands for.*

A team at ByteDance published this in 2024, as hyper-connections, and it made their models better. But at each crossing there's now a small table, saying how much of every channel goes where.

*The old river again, × 1, then × 1.05. Sixty floors: × ? [pause]*

On the old river, the water went past every floor untouched, multiplied by exactly one. Suppose each of these tables lets through five percent too much. You'd hardly notice that on a single floor, but how much is it after sixty of them?

*The river swells until it fills the frame: × 18.7.*

It's almost nineteen times as much.

*Should be 1. The water rises to × 3,000 with a red edge. Then the training curve of Figure 2, which jumps.*

DeepSeek saw this in a model with twenty-seven billion weights. All the tables together should multiply the water by about one, but at the worst point it was three thousand, and the training suddenly lurched.

## 4 · Nothing lost, nothing added

*Two glasses, 8 and 4, a table of ¾ and ¼, two more glasses. The water crosses in pipes and stands in layers: 6 and 1, 2 and 3.*

Their cure is a rule for these tables, and you can check it by hand. Take two channels, with eight in one and four in the other. Each keeps three quarters of its water and sends a quarter across. The first one now has six of its own plus one from its neighbour, which makes seven, and the second has two plus three, so five.

*8 + 4 = 12, 7 + 5 = 12. The columns of the table light up.*

There were twelve before, and there are twelve now, because every column of the table adds up to one, so each channel gives away exactly what it has.

*The rows light up. A dashed line at the height of the 8, and nothing rises above it.*

The rows add up to one as well, and nothing is below zero. So each new channel is an average of the old ones, and an average is never larger than the largest thing in it.

*Sixty random tables, bottom to top, without the rule and with it. The left one bursts out of its frame, × 18.5; the right one stays at × 1.0. Computed by our script.*

Here are sixty random tables that let through about five percent too much, and beside them the same sixty, corrected to follow the rule. On the left, it floods again. On the right, there's exactly as much water at the top as at the start.

*DeepSeek-V4, April 2026, 4 channels.*

With that rule, training ran smoothly, and in April 2026, DeepSeek released a giant model with four of these channels.

*Four channels with a cup, a fish, a tree and a star. At floors 3, 8 and 60 the drawings are mixed as our tables mix them, until all four look the same. A fresh boat enters one channel at the top and stands out.*

But look at what happens to the four of them on the way up. They started out different, and at the top, they're all the same. The rule keeps how much water there is, not who poured it. New streams can still choose their channel, so there's more room than before, but whatever went in early has been stirred together.

## 5 · Where have you seen this?

*One foggy mixture becomes four foggy mixtures.*

So our floor near the top, which needs what the third one wrote, used to get one mixture, and now it gets four.

*The tower with one channel. A box of fixed size is handed from floor to floor, and each one adds a drawing. Then, without a word: the tower tips over on its side, the floors become word tiles, and the box becomes 1.7's suitcase. [pause]*

Each of these channels is something of fixed size that gets handed on, and everyone who has it adds something and hands it on again. Where have you seen that before?

*The suitcase goes from word to word. The tower stands up again, and the box goes from floor to floor.*

It's the suitcase from Part One. There, it was carried from word to word, and here from floor to floor.

*Plus signs on the river and blame arrows that come down unchanged. Then the second trouble: a suitcase that gets wider and wider.*

We even stood it upright once, in Part Two, because its plus sign hands the blame down unchanged. But the suitcase had a second trouble, which was how much fits, and for that, all we've done is build a bigger case.

*The question alone. [pause]*

So what did we do about it in Part One?

*1.8's row of open suitcases, with gold beams from the small network to all of them.*

We kept every suitcase, and let the network look back at all of them.

## 6 · Looking back down

*The shot to remember. Ten drawings hang on their own, floor by floor. A higher floor opens like a window at the right, and gold beams fall from it to all of them. [pause]*

So let's do the same thing here. Whatever a floor pours is kept on its own, and when a higher floor starts its work, it looks back down.

*The beams turn into shares, 71% for the cup, and the cup comes up clear in the window. Attention residuals. Moonshot, March 2026.*

Each floor has a question of its own, which it learned in training. It holds that against every stream that came before, a softmax turns the scores into shares, and it takes from each stream by its share, so our cup comes up clear. Moonshot published this in March 2026, as attention residuals.

*A hundred thousand points beside ninety-three thin floors.*

A book has more than a hundred thousand words to look back at, but even their giant, Kimi K3, has only ninety-three floors.

*The 93 floors as drawings, which sink into eight small foggy heaps with a beam to each.*

To save memory, it still adds up the streams of twelve floors at a time, and looks back at those sums. So there's some fog again, but in eight small heaps instead of one big one.

## 7 · Real shares

*The panel of Figure 8 as gold on black, 16 floors by 32 streams.*

These are real shares, from a small model of theirs with sixteen floors, which keeps every stream. Every row is one floor, with all the streams poured before it from left to right, and brighter means a larger share.

*A line along the edge, then all rows dim but the top one.*

In the lower half, the light mostly runs along the edge, so a floor takes what was poured just below it. But look at the top row.

*60%, floor 14. 15%, first step.*

It takes sixty percent from floor fourteen, and almost nothing from what came after. And fifteen percent comes from the very first step of all.

*The columns of section 2 as empty glasses, and in front of them the low water of the model that looks back, below a line at 2.*

Nobody has to shout any more, either. In the model from before, the strongest floor poured at about twelve. When the same design looks back, the adding starts afresh with every heap, and no floor even gets to two.

## 8 · Says who?

*Fifteen pairs of glasses, grey for the plain sum and blue for looking back, a gold lamp on the higher one: 14 of 15. Then DeepSeek's eight pairs: 8 of 8.*

Does it make a better model? Moonshot trained one with forty-eight billion weights in both ways, and looking back did better on fourteen of fifteen tests, mostly by less than two points. DeepSeek's four channels won all eight of theirs, and so did the version without the rule.

*Measured by the inventors across all of it. Then three large glasses. An outside check.*

But in both cases, it was the inventors who did the measuring. The closest thing to an outside check I've found comes from another group in China, who trained models with twenty-eight billion weights in all three ways.

*44.6, 47.4, 49.4, and dashed the testers' own design, 52.4.*

On average over twelve tests, the plain sum got about forty-five, four channels forty-seven, and looking back forty-nine. They had a rival design of their own, though, and for the giants, I haven't found a twin with the old river to compare.

*Four channels at the left with DeepSeek-V4, GLM-5.3-Flash, Hy4; beams at the right with Kimi K3, Inkling 2 Small. As of December 2026.*

Still, other labs have taken up both ideas, so the part of the transformer that seemed most settled is open again.

## 9 · Three and four

*The opening again, but the 3 and the 4 each keep their stream, and gold light reaches both.*

It was three and four, by the way. I can still tell you, because I kept the two of them as well as the sum. That's what looking back does for a floor, too. The more it keeps apart, the less it has to fish for in the total.

*One of today's towers, whose rooms and river light up one after another, and next to it GPT-2's. End card: Next: How a Frontier Model Is Built Today.*

And with the river, we've now rebuilt almost every part of the machine. So if you opened up one of today's models and put it next to GPT-2, how much would you still recognise?

---

## For the video description

- **Look back:** in 1.7, which of the two troubles did adding instead of multiplying cure? And in 1.8, why do we take a mixture instead of opening the best suitcase only?
- **Pause and check:** send our seven and five through the same table once more. What do you get? (6.5 and 5.5, still twelve.) And what if you keep going? (Both channels approach six.)
- **The other way round:** what's left after sixty floors if every table lets through five percent too little? (Less than a twentieth.)
- **Try it:** [`experiments/mixing.py`](experiments/mixing.py) multiplies sixty random tables with and without the rule. Then keep only half of the rule, columns that add up to one. The total stays the same, but can all the water end up in one channel?
- **What the rule costs:** follow all sixty corrected tables to the end, and each channel holds a quarter of everything, whatever it started with. In DeepSeek's own model, the tables did nearly the same (every entry between 0.21 and 0.29 after sixty steps, Figure 8). A floor also reads its own mixture and pours by its own weights, which is where the channels can still differ. A later relative, identity hyper-connections, leaves out the mixing between channels altogether. That's the kind in Tencent's Hy4.
- **Fine print on the crowded river:** the pictures are ours. In a real river, a note is a direction among thousands, and floors can and do read notes from far below (2.5). "How strongly it pours" is the average size of what a floor adds. A normalising step before each floor (2.7) keeps the numbers it reads in a sensible range, but it scales everything alike, so it doesn't bring back a note's share.
- **Fine print on the rule:** in our picture, the columns say where the water goes and the rows what a channel receives. The rows keep the water from swelling on the way up. The blame travels down through the same tables the other way round, so for it the two swap places, and that's why DeepSeek asks for both.
- **Fine print on the three thousand:** measured in a model with 27 billion weights, as the largest row sum of all tables multiplied together. The model with unruled channels still beat the plain river on all eight tests. The rule made it steadier, and slightly better on seven of the eight. In real models the tables sit at every step, two to a floor, and depend on the word.
- **Fine print on the shares:** they show the step that looks at other words, and they're averages over many words. We read them off the figure's colours. A share says how much of a stream is taken, not why, and streams differ in size. The question is the same for every word; the shares still differ, because the streams do.
- **Fine print on the comparisons:** the averages hide exceptions. In the outside check, looking back lost to the plain river on one of the twelve tests (BBH), and four channels lost on another (HumanEval), with both model sizes. Moonshot also trained five smaller sizes, and estimates from them that a model with one plain sum needs 1.25 times the computation to get as far. In the group from Shanghai Jiao Tong University, Xiaohongshu and Peking University, the figures are 1.30 for four channels and 1.35 for looking back. Kimi K3's report gives only a joint gain for all its changes together.
- **Going round again:** some new models send every word through the same middle floors several times. Inkling 2 Mini (Thinking Machines, November 2026) goes round twelve of its 24 floors three times, and looks back at what those floors wrote the time before. The idea is older (*Universal Transformers*, 2018). It touches Part Seven: with five rounds instead of one, a sister model wrote less than half as much reasoning (1,661 tokens instead of 3,703), though its makers saw no meaningful loss for anyone who reads along. GLM-5.4, almost thirty times as large, sends words through 28 of its 78 floors twice; we haven't found a test like that for it.
- **Fine print on going round:** the test without any writing went from tasks that take a person 16 seconds, with one round, to 37 with three, and then levelled off. The rewards were trained at three rounds only, so a model that learns with more might squeeze its reasoning harder; the makers say so themselves. Whether going round beats simply adding fresh floors is disputed.
- **Read a page:** page 3 of *Attention Residuals*, "The Duality of Time and Depth".
- **Papers:** He et al. 2015, *Deep Residual Learning*, [arXiv:1512.03385](https://arxiv.org/abs/1512.03385) · Zhu et al. 2024, *Hyper-Connections*, [arXiv:2409.19606](https://arxiv.org/abs/2409.19606) · Xie et al. 2025, *mHC: Manifold-Constrained Hyper-Connections*, [arXiv:2512.24880](https://arxiv.org/abs/2512.24880) · Kimi Team 2026, *Attention Residuals*, [arXiv:2603.15031](https://arxiv.org/abs/2603.15031) · DeepSeek-AI 2026, *DeepSeek-V4*, [arXiv:2606.19348](https://arxiv.org/abs/2606.19348) · Kimi Team 2026, *Kimi K3*, [arXiv:2607.24653](https://arxiv.org/abs/2607.24653) · Qin et al. 2026, *Multi-Stream Attention Residuals*, [arXiv:2610.13630](https://arxiv.org/abs/2610.13630) · Thinking Machines 2026, [*Inkling 2 Mini*](https://thinkingmachines.ai/news/inkling-2-mini/) · Dehghani et al. 2018, *Universal Transformers*, [arXiv:1807.03819](https://arxiv.org/abs/1807.03819) · Raschka's [LLM Architecture Gallery](https://sebastianraschka.com/llm-architecture-gallery/)

## Notes for the recording

- "Seven" at the start needs a real pause after the question.
- Words to listen to: ByteDance, Moonshot, Kimi K3, DeepSeek, GPT-2.
