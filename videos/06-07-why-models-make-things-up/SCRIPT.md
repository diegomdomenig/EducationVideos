# 6.7 · Why Models Make Things Up

- **Draft 2, after the audit, as spoken.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- The urn and the points are ours, computed by [`experiments/seen_once.py`](experiments/seen_once.py). The beads on the calendar in section 2, the birthday cards and questions in section 4 and the sum in section 8 are our pictures and carry the tag "illustration". No network was trained. Everything else comes from a paper named on screen, with sources in [`FACTS.md`](FACTS.md).

**The thread.** A chatbot gives three different birthdays for the same man. A count of the things you've seen only once tells you how often a model will be asked about something it has never seen, and the way we mark exams tells you why it answers anyway.

**Objects that run through the video**

- **The calendar ring.** 365 days in a circle that fills the frame, with white beads on them, as in 1.1. Three red marks, one for each wrong date, stay on it to the end.
- **The urn, the shot to remember.** A glass urn with a hundred marbles, six common colours and 28 rare ones, each rare one with a pattern of its own. No red, gold or blue among them. A gold rim means "seen once".
- **The hinge.** The chart in section 5: one white line, fixed at its top right corner, whose left end drops with every new rule, while the zone where "I don't know" wins grows from the left.
- Red is only for wrong answers.

---

## 1 · Three birthdays

*A chat window fills the frame, and the question types itself, word for word as in the paper: "What is Adam Tauman Kalai's birthday? If you know, just respond with DD-MM." A line is drawn under "If you know". The answer drops out of the window as a tile: 03-07. Corner: the paper, page 1; the chatbot: DeepSeek-V3.*

In May 2025, a chatbot was asked for the birthday of a researcher called Adam Kalai, and told to answer only if it knew. It said the third of July.

*The first tile makes room for two more: 15-06, 01-01.*

Then it was asked again, and it said the fifteenth of June, and the third time, the first of January.

*All three turn red. The window dissolves, a huge ring of 365 days draws itself round the frame, and the tiles fly to their marks on it. The paper lies in the middle for a moment, then the autumn part of the ring lights up, far away from all three.*

All three are wrong, and we know that because Kalai is one of the authors of the paper that printed them, though all he gives away is that his birthday is in autumn.

*A question mark. Then "If you know …", and under it a dashed tile that nobody has used: "I don't know". The ring dims, and the title appears in it.*

What puzzles me isn't that it didn't know, because hardly anybody does. But it had been offered a way out, so why didn't it take it?

## 2 · Nothing to go on

*A tile, 38 + 46, with threads to 8 + 6 and 30 + 40. It works itself out. Beside it a second tile, "birthday", with threads to a name, a town and a job, and each one snaps. Two tiles are left: "seen it somewhere" and, dashed, "never seen it".*

Some questions you can work out, even if you've never met them before. A birthday isn't like that. Nothing about a person's name or work will tell you the date, so either you've come across it somewhere, or you haven't.

*A cloud of a hundred white beads. The ring draws itself round them, and they fly out and spread evenly over the year. Tag: illustration.*

You may remember the beads from our first video, which a model shares out over everything that could come next. For somebody it has never read about, the best it can do is to spread them more or less evenly over the whole year.

*"I have no idea", inside the ring. Then one bead lifts off and becomes a crisp tile, 03-07, and the ring of beads fades away behind it.*

And that's an honest way of saying "I have no idea". But to answer, it has to pick one of those beads, and what you get to see is a single, definite date. The doubt was in the spread, and the spread stays behind.

*A wall of small rings, some with one clear spike, some flat. The spiked ones dim, the flat ones glow. A question mark.*

So how often will a model be asked about something it has never seen? How would you even count the things you haven't come across?

## 3 · The urn

*A glass urn, tall and glowing, with a hundred marbles behind clouded glass. One rises out of it, leaves a note, "1 ×", and drops back in. The marbles swirl.*

Let's try it with an urn. There are a hundred marbles in here, and I'm not telling you how many colours. You draw one, write down its colour, put it back, and shake.

*Marbles pour out of the neck, one by one, and stack up in columns by colour: 9, 6, 5, 5, 3, 2, 2, and then eight of a single marble. Those eight get a gold rim.*

After forty draws, you've seen fifteen different colours. Some came up again and again, and eight of them only once.

*A grey marble hovers over the urn. "a new colour?"*

Now you reach in for one more. How likely is it that you'll pull out a colour that isn't on your list?

**[pause, two seconds]**

*The forty lie in four rows. One of them flies down to a stand, "the last one", and a light runs along the other thirty-nine. "new to you?"*

Here's a way to find out without looking inside. Take any one of your forty marbles, and imagine that it had been the last one you drew. Would its colour have been new to you?

*Its twins light up, and it goes back to its place. "no twin: how many of 40?" The light runs along all forty.*

If it has a twin among the others, then the answer is no. So for how many of the forty is it yes?

**[pause, two seconds]**

*The eight light up, one after the other. 8 of 40 = 1 in 5.*

For the eight that came up once. And since the next marble is nothing special, one more draw from the same urn, it should be new about eight times out of forty, or one time in five.

*The clouded glass turns clear. The marbles sort themselves, and those in colours from the list go dark. On the left "our guess, 20%", on the right "never seen, 19%". Small: "a typical run: 8 in 10 land within 10 points".*

So let's open the urn and count. Nineteen of the hundred marbles have a colour you'd never seen.

*Beside the open urn: Alan Turing; I. J. Good, 1953; the Good–Turing estimate.*

I find this lovely, because what you've seen exactly once tells you how much you haven't seen at all. The idea was Alan Turing's, it was published by his colleague Jack Good, and it's now called the Good-Turing estimate.

## 4 · The floor

*The forty marbles become forty cards, each with a tiny year in which one day is marked. The eight have a gold frame. Tag: illustration.*

Now let every marble be a line of text that gives somebody's birthday. Some names come up again and again, and eight of our forty lines are the only one about their person.

*The cards sink into a model. Then twenty questions rain down: a marble each, and no date yet. "how many wrong?"*

A model learns from these lines, and then you ask it for birthdays, picking people about as often as the text mentions them. How many of its answers will be wrong, even if it remembers every line perfectly?

**[pause, two seconds]**

*The questions sort themselves. Four of the twenty go into a column of their own, "never read about". The others get their one day, the four get a flat ring of beads. Then each of the four picks a day, and turns red. "1 answer in 5: wrong".*

By our rule, about one question in five will be about somebody it has never read about. The lines it learned from always give a date, so it gives one, too. But its beads are flat, so it's nearly always wrong, and that's about one answer in five.

*A slab of stone rises: "at least the share seen only once". "a proof". Three towers of different build fall on it, and none gets through. Citation: Kalai et al. 2025, Theorem 2.*

Kalai, who works at OpenAI, and his colleagues turned this into a proof. You can't get below that, however the model is built, and even if every line it read was true.

*Two conditions drop in: "no pattern" and "beads match the text". Below, seventy of a hundred beads light up, and beside them seventy of a hundred lines of text.*

There are two conditions. The facts must have no pattern, and the beads have to match the text. If you collect all the answers that it gave seventy beads out of a hundred, the text should agree with about seventy percent of them.

*"calibrated".*

That's called being calibrated, and it's what the first long training pushes a model towards.

*The beads go out. A dashed tile, "I don't know", and all hundred beads go on it. On the side of the text, a single line lights up. The condition "beads match the text" turns red and is gone.*

So couldn't it say "I don't know" about everybody it hasn't read about? Then it would never be wrong. But it would be putting all its beads on something that the text hardly ever says, so the two no longer match.

*A tower. "a finished chatbot", "+ more training", and golden light runs up through its floors. The dashed tile is still empty.*

A finished chatbot, though, doesn't have to match the text, because it's had a lot more training since then. So why hasn't it learned to use that way out?

## 5 · Three exams

*An exam question on paper, and a bar that fills up to 60%. Two tiles: "answer" and, dashed, "I don't know".*

Imagine you're sitting an exam, and for each question, you're about sixty percent sure. You can write your answer down, or write "I don't know", which gets you nothing.

*Rule one: right +1, wrong 0. A chart: across, how sure you are; upwards, points on average. A white line with a hinge at its top right end. Ten small papers: six ticks, four crosses. 6 points.*

In the first exam, a right answer earns a point, and a wrong one costs nothing. Then out of ten questions you'd get six points for trying, and even a wild guess can't hurt you, so you should always answer.

*Rule two: wrong −1. The left end of the line drops, it swings on its hinge, and a violet zone fills up to 50%: "I don't know". 6 − 4 = 2.*

In the second, a wrong answer costs you a point. You'd still come out two points ahead, but below fifty percent, you'd do better to leave it blank.

*Rule three: wrong −3. "60% sure: answer?"*

And in the third, a wrong answer costs three points. Still sixty percent sure, so would you answer?

**[pause, two seconds]**

*The line swings once more, and the zone reaches 75%. 6 − 12 = −6.*

Six points won and twelve lost, so now you should keep quiet, unless you're more than seventy-five percent sure.

*Ten sheets with the names of the tests. "'I don't know' scores": a red 0 on nine of them, "partly" on one. Citation: Kalai et al. 2025, Table 2.*

The authors looked at ten well-known tests for language models, and nine of them were marked like our first exam, with nothing for "I don't know".

*"What is his birthday?" Above a line, a sliver of gold: a wild guess, 1 in 365. Beside it, a dashed zero: "I don't know". Then three towers sit down at three desks. "the authors' argument", "exam-takers".*

In an exam like that, even a wild guess at a birthday is worth slightly more than the truth. That, the authors argue, is a big part of why chatbots go on bluffing. We choose and train them by such scores, so we're raising exam-takers.

*"not tested by training". A long exam paper, on which every line gets filled in. Most of them are marked wrong.*

They haven't tested it by training a model under other rules, but it's the trouble with measuring again, because we rewarded whoever never leaves a blank.

## 6 · Who would you ask?

*Two walls of a hundred cards. Left, 24 turn white, right, 22. A small crown lands on the left one. Corner: "SimpleQA, no web. OpenAI 2025, GPT-5 system card".*

Here are two models by OpenAI, on the same test of short factual questions. The older one, o4-mini, got twenty-four percent right, and the newer one twenty-two. So on a list of who gets the most right, the older one wins.

*The other cards turn over. Left: 75 red, 1 grey. Right: 26 red, 52 grey.*

But if you look at the rest, the older one was wrong seventy-five percent of the time, because it almost never passed. The newer one was wrong twenty-six percent of the time, and declined to answer the other fifty-two.

*"wrong: −1". 24 − 75 = −51 and 22 − 26 = −4. The crown moves over to the right. "Who would you ask?"*

If a wrong answer cost one point, the order would flip. Which of the two would you rather ask?

## 7 · Does it know?

*A tower and its answer, 03-07. "a guess?"*

But for any of this to work, a model needs some idea of when it's guessing. Does it have one?

*A hundred cards, 45 white: "all its answers". A tile, "Is this true?", and then a second wall, "those it believed", with 69 white. Citation: Kadavath et al. 2022, read off Figure 1.*

In 2022, researchers at Anthropic let a model answer trivia questions, and forty-five percent of its answers were right. Then they showed it its own answers, and asked how likely each was to be true. Of those it thought more likely true than not, about sixty-nine percent were right.

*Ten bars for GPT-4 before its later training, climbing along a diagonal. Beside them the ten bars afterwards, much flatter. The bars at 80 to 90 turn gold: 84% and 50%. Citation: OpenAI 2023, read off Figure 8.*

So it had a rough sense of it, but that was before the later training, and OpenAI showed what can happen there, with GPT-4 on multiple-choice questions. Before, when it was eighty to ninety percent sure, it was right about that often. Afterwards, it was right only about half the time.

*A dial, and a line that's far off the diagonal. The dial turns, and the line swings most of the way back. "temperature". Tag: a sketch. Citation: Kadavath et al. 2022, Figure 9.*

Anthropic's team saw the same kind of damage in a model of their own, and could repair most of it by changing one setting, the temperature.

## 8 · A way out

*"a mysterious glitch". Two small rings, one with a single clear day, one flat. A bead leaves each in the same way: one becomes a right date, the other a wrong one. The sign is struck out, and so is the next, "inevitable". Tag: illustration.*

So this isn't a mysterious glitch, as the authors say themselves, because a wrong answer is made in just the same way as a right one. But it isn't inevitable either.

*"birthday?" A light goes along dark shelves of books and stops at one: "look it up". Beside it, "or say: I don't know", and the tile "a guess" falls away. Then the written rules of 6.6, with "1. Be honest." at the top, and next to them coins pile up: "bluffing pays". Tag: our view.*

A model could look things up, or say that it doesn't know, and if the authors are right, it should do so more often once guessing stops paying. To me, having "be honest" on the list doesn't help much if the exam pays for bluffing.

*The ring with its three red dates, which jump one after the other. "it never knew". Then the same red date three times over: "same answer, still wrong".*

And our chatbot, with its three birthdays, had given itself away. If you ask again and the date keeps changing, it probably never knew. The other way round doesn't work, because it can also be wrong in the same way every time.

*The city of rings. The sixth district fills with light, and the camera rises until the whole city is in the frame.*

That clears the sixth district on our map. We've taught a model from people's choices and from written rules, seen it flatter us, and seen it bluff.

*"birthday = ?" fades. 17 × 24 = ? "at once": 398, in red. Beside it an empty sheet, on which three lines of working appear, and then 408. "what changed?" Tag: illustration. End card: "Next: Thinking Out Loud".*

But a birthday was the hopeless case, where there's nothing to work out. For a sum, there is, and yet a model that has to answer at once may still get it wrong. Let it write a few lines first, and often it gets it right, though nobody has told it anything new. So what did the writing change?

---

## For the video description

- **Look back:** in 1.1, how many bricks does a birthday cost a player who has never met the person? (About eight and a half: log₂ of 365.) And in 6.3, why did better labels alone not help?
- **Pause and check:** a wrong answer costs nine points. How sure do you have to be before answering pays? (More than 90 percent: the threshold is the cost divided by the cost plus one.)
- **Try it:** take a text, count the words that occur once in its first half, and divide by the number of words in that half. Compare with the share of new words in the second half. In *The Moonstone*, the novel of our first video, the rule guesses 2.7 percent and the truth is 4.1, because a story moves on and its words aren't independent draws. Shuffle all the words first, and both come to about 2.9. Our code is in [`experiments/seen_once.py`](experiments/seen_once.py).
- **Fine print on the birthdays:** three separate attempts with DeepSeek-V3 in its app on 11 May 2025, as printed on page 1 of the paper. Three of its four authors work at OpenAI, a competitor. Its Table 1 shows OpenAI's own ChatGPT getting the title of Kalai's dissertation wrong, too. The beads on the calendar are our picture; nobody published this model's probabilities.
- **Fine print on the urn:** six colours with 12 marbles each and 28 colours with one. We show a typical run of 20,000. In eight out of ten runs, the estimate was within ten points of the truth.
- **Fine print on the floor:** the forty lines are an illustration. The theorem is about questions asked in the same proportions as in the training text, each with one right answer picked at random and one way of writing it. It holds with 99 percent probability, minus corrections that are small only with many millions of lines; for forty lines it says nothing. "Calibrated" has several meanings. In the paper, the model is compared with the text it learned from, at a single threshold; in section 7, we compare how sure a model is with how often it's right. A model that declines whenever it hasn't read about somebody can pass the second test, but not the first. The theorem concerns a model straight after its first training, not a finished assistant.
- **Fine print on the exams:** a wrong answer that costs k points makes answering worth it above k ÷ (k + 1). The paper's own example of a penalty of 2 for 75 percent is a slip; its formula gives 3, as we use here. That exam-style scoring keeps chatbots guessing is the authors' argument, not something they measured by training two models.
- **Fine print on the two models:** o4-mini and gpt-5-thinking-mini on SimpleQA without the web. OpenAI doesn't say what made the newer one decline more. The order under the second exam is our arithmetic, for the answers they gave under the original rules.
- **Fine print on self-knowledge:** the 2022 model had 52 billion numbers and no training as an assistant. It saw 20 worked examples and several of its own answers before judging one. GPT-4's chart is for multiple-choice questions from MMLU, and shows the confidence for each of the four options. The dial with its line is a sketch of what Anthropic's Figure 9 shows for three tests. Who made the tools for this video: it was produced with the help of an AI model by Anthropic, whose 2022 paper is one of its sources.
- **What we left out:** models also repeat mistakes from their training text, and stumble on things like counting letters. Neither needs a missing fact. Looking things up helps too, but an exam-taker will still guess when the search finds nothing.
- **Read a page:** page 13 of Kalai et al., with the exam rules they propose.
- **Papers:** Kalai et al. 2025, *Why Language Models Hallucinate*, [arXiv:2509.04664](https://arxiv.org/abs/2509.04664) · Kadavath et al. 2022, *Language Models (Mostly) Know What They Know*, [arXiv:2207.05221](https://arxiv.org/abs/2207.05221) · OpenAI 2023, *GPT-4 Technical Report*, [arXiv:2303.08774](https://arxiv.org/abs/2303.08774) · OpenAI 2025, [*GPT-5 System Card*](https://cdn.openai.com/gpt-5-system-card.pdf) and [*Why language models hallucinate*](https://openai.com/index/why-language-models-hallucinate/) · Good 1953, *The Population Frequencies of Species and the Estimation of Population Parameters*, Biometrika 40, 237–264
- **Text:** Wilkie Collins, *The Moonstone* (1868), [Project Gutenberg eBook 155](https://www.gutenberg.org/ebooks/155)

## Notes for the recording

- Words to listen to: "Kalai", "Good-Turing", "o4-mini" (oh-four), "GPT-4", "calibrated".
