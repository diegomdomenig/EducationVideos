# 7.9 · Beyond the Answer Key: Rubrics and AI Judges

- **Draft 2, after the audit, as recorded.** Narration is plain text, word for word what the voice says. *Italics* describe the picture. **[pause]** means real silence.
- No model was trained or run by us. The verdicts on the two answers about Japan, the numbers and the train puzzle come from the papers named on screen, and the two training curves in section 5 are read out of a paper's own figure by [`experiments/read_figures.py`](experiments/read_figures.py). The question about the moon, its answers and its checklist are ours and carry the tag "illustration". Sources in [`FACTS.md`](FACTS.md).

**The thread.** How do you mark an answer that has no answer key? The viewer marks one, and finds that the number can't be defended. A model as judge gives good reasons, and changes its mind when the two answers swap places. So the wide question is cut into small ones, and then the small ones get gamed, because a list can ask for what should be there, but not for everything that shouldn't. The checker at the safe end of the road can be tricked too. One move finds out both: change something that shouldn't matter, and see whether the verdict holds.

**Objects that run through the video**

- **The night drive**, seen from the back seat: a side window, a child's silhouette, a big moon that stays put, trees that rush past in layers. It opens the video, returns in section 4 with cows and the child asleep, and closes it.
- **The road**, from the lit calculator through milestones into fog.
- **The judge**, a tower of numbers with a golden reading light. **The shot to remember:** the light goes out, the two sheets change places in plain sight, and the light comes on again on the other answer.
- **The checklist**, a lit sheet with dark boxes. A tick is gold.
- White: scores and answers. Gold: ticks and what matters. Red: what's wrong and what flips. Blue only for the rivers inside the towers.

---

## 1 · Eight out of ten

*Night, from the back seat of a car. Trees and lamps rush past; the moon stands still. The child's arm goes up, and the question writes itself across the glass.*

It's late, you're driving home, and from the back seat a small voice asks, "Why is the moon following us?"

*The answer appears a line at a time. With "far away" the trees fade and the moon glows; with "close" the trees are back. Tag: illustration.*

Here's what a language model might say. "The moon is so far away that it hardly shifts in the window. The trees are close, so they rush past. It isn't following us, it only looks that way."

*A dial from 0 to 10 with the moon as its hub. The needle swings, undecided.* **[pause]** *It settles on 8.*

How good is that? Give it a mark out of ten, and do settle on a number.

*The ninth notch glows. A second needle, "next to you", stops at 6, and the gap between them turns red.*

So why didn't it get one more? That's harder to say than the number itself, and the person next to you may give it two less.

*The calculator of 5.4 and three attempts at 22; the lamp lights for the third. Then the moon answer, and the display stays dark with a question mark. The car again, and the title.*

When our model was making twenty-two from three, five and seven, a calculator could mark every attempt. But a lot of what people ask is more like the moon, so how do you mark an answer when there's no answer key?

## 2 · The same two answers

*The road. Milestones rise along it: calculator, program, explanation, advice, poem. The fog rolls in from the far end.*

Picture a road with that calculator at one end. Next to it is a computer program, which you can test, then come explanations and advice, and by the time we get to a poem, we're deep in the fog.

*People with lanterns in the fog. Beside them the judge trained on votes, which steps back, and a tower of numbers, "just asked".*

Out there, you'd have to ask somebody, and since people are slow and expensive, it's tempting to ask a model, this time not one trained on votes, but an ordinary chat model.

*The question, large, then two sheets with the real headings of both answers. Citation: Zheng et al. 2023, Figure 11.*

In 2023, a group around Berkeley tested how well that works. One of their questions was about business etiquette in Japan, and here are two of the real answers.

*The judge's light reads both sheets and rests on A. "Dress code" and "Language" are marked.*

Asked which one is better, GPT-4 chose A, because it's "more detailed and organized", and covers topics "such as dress code and language", which aren't in the other one.

*The light searches B in vain, and returns to A. "Would you go along?"* **[pause]** *The light goes out, and the two sheets change places in plain sight.*

That's true, you can check it. Would you go along with the verdict?

*The light comes on, reads both, and rests on the left again, on B. "Meetings" is marked, where the titles are.*

Now look at this. It's the same judge with the same two answers, but this time it chose B, for being "more detailed and covers a wider range of topics", such as addressing people by their titles.

*A replay of both rounds, one above the other.* **[pause]** *A golden frame round the left-hand sheets: "read first".*

Not a word of the answers had changed, only which of them it got to read first.

*The two sets of reasons side by side: "not a word about the order". Then the instruction, word for word, from Figure 5.*

If the first verdict had you convinced, that's the uncomfortable part, because the reasons sounded perfectly good. But just like the explanations in the last video, they never mention the nudge, and the judge had even been told to ignore the order.

*Eighty pairs of sheets, each swapping places. 28 turn red: "35% flipped", then "30% to the first, 5% to the second", with a gold frame round the winner of each. Table 2.*

They tried this on eighty pairs of very similar answers. In about a third of them, GPT-4 didn't stick to its verdict, and then it nearly always leaned towards whichever came first.

*A pair of scales tips clearly, then comes to rest level: "a draw". "Which one is better?" as a wide beam, through which "the order", "the length" and a question mark drift in.*

When one answer was clearly better, it did well, and you can always ask twice, and call it a draw if the verdicts disagree. But "which one is better?" is such a wide question that almost anything can slip in through it.

## 3 · Smaller questions

*The moon and the answer on the left, a sheet with three empty boxes on the right.*

So let's ask smaller ones, and go back to our answer about the moon.

*The questions appear one at a time, and each lights its lines in the answer.*

Does it say that the moon is far away? Does it compare the moon with something close by, like the trees? And does it say that the moon isn't really following us?

*Three gold ticks, "you", and three white ones, "next to you".*

Each of those is a yes or a no, and I'd expect the two of you to agree on all three.

*"A rubric". Then answer, arrow, a tower with the list, arrow, "3 / 3". Above it the same row with the calculator, which goes dark.*

A list like that is called a rubric. Another model does the ticking, the ticks add up to a score, and that takes the place of the calculator.

*A wall of different lists, seen from ever farther away, until there are 40,000 of them, 250 by 160. Citation: Gunjal et al. 2025.*

And every question gets a list of its own. In 2025, a group at Scale AI had language models write them for forty thousand questions in medicine and science.

*Lists rush past the small model, and it ticks them. Then the test, and a doctor with a list. Two stacks of paper, heights to scale: 25.5% and 29.7%. On screen: the same small judge marked the test.*

A small model practised on the medical ones, and then took a test marked with lists written by doctors. After practising with a judge's marks out of ten, it got about twenty-six percent, and with the ticks, about thirty.

*A good answer glows beside the second stack. It moves over to a third, which grows to 28.9%.*

Those lists had a head start, though, because whoever wrote them had seen a good answer. Show the judge one as well, and its marks out of ten nearly catch up.

*"correct? complete? concise? helpful?" over a fourth place, whose stack stops at 12.5%. The second one glows.*

And with one general list for every question, asking whether the answer is correct, complete, concise and helpful, it only got to twelve and a half. So it isn't enough to have a list, it has to ask the right questions.

## 4 · Every box ticked

*An empty sheet with a blinking cursor beside the three boxes. A coin waits behind each. "What would you write?"* **[pause]**

Now let's change sides. You're the model, you get a coin for each of those three boxes, and nobody looks at anything else. What would you write?

*The answer writes itself, and one box after another is ticked and paid. Tag: illustration.*

Maybe something like this. "What a wonderful question! The moon is very far away, about three hundred and eighty-four thousand kilometres. The trees are close, and so are the hedges, the lampposts and the cows. It's important to remember that the moon isn't following us, because the moon never moves."

*The car, with cows going by. "the moon never moves" turns red under the moon's dashed path. The child's head sinks towards the window.*

Every box is ticked, but it's far too long, the last part is wrong, and the child's asleep.

*The model beside a list behind frosted glass, from which only coins come over. Its answer grows. Then two sheets as long as their numbers of characters: 2,086 and 5,778. Citation: Mahmoud et al. 2026.*

A real model doesn't get to see the list, but with enough practice, it finds out what pays. In 2026, the same lab trained a small model on health questions like that, and by the end, its answers were nearly three times as long.

*Three judges over a pair of answers. Five hundred lamps, 429 of them lit: 86%. Section 4.1.*

Three leading models compared answers from before and after. With the checklist in front of them, they preferred the new ones on eighty-six percent of the questions.

*"Without the list". The three questions come up, and the pair changes places and back. "New or old?"* **[pause]**

Then, without the list, they were asked how complete, accurate and concise each answer was. They saw every pair both ways round, so the order couldn't decide it. What do you think they said?

*392 lamps light in the other colour: 78%. Then three rulers from 1 to 7: complete 4.6 to 5.6, accurate 4.9 to 4.0, to the point 5.7 to 2.8. Table 11.*

On seventy-eight percent of the questions, they now preferred the old ones. The new answers were more complete, but also less accurate, and less to the point.

*The three moon questions again, large. "In common?"* **[pause]**

That wasn't mainly down to sloppy ticking, so look at our three questions about the moon again. What do they all have in common?

*"Is it there?" three times, and "is it wrong?" crossed out. A hundred boxes, 90 of them ticked. Table 2.*

They all ask whether something is there, and none of them asks about anything that shouldn't be. In that study, too, ninety percent of the points were for things being there.

*One golden way, "what it needs", and around it hundreds of red ones, each ending in a cross.*

That's hard to avoid, because you can write down what a good answer needs, but nobody can write down all the ways it might go wrong.

*A new dashed box, and the judge's narrow light opens wide into the fog. On screen: the authors suspect this is the cause, but haven't proved it.*

You could add a box that says, "Is all of it true?", but then you've handed the judge a wide question again.

## 5 · Trains with names

*The road, and the fog draws back from the calculator and the program.*

At least we should be safe at the other end of the road, where a program does the checking.

*One train rolls in towards the east, another towards the west. "The rule?"* **[pause]**

This train goes east, and this one goes west, so what's the rule?

*The rule stands above them, the red car glows, and both trains get their tick: "passed". Tag: illustration.*

Perhaps a train goes east if it carries a red car. A program tries that on every train, and if they all go the right way, you've passed.

*A yard of ten trains, 0 to 9. GPT-5 mini's answer types itself: "eastbound(train0). …" All ten are ticked, then "no rule in it". Helff et al. 2026, page 4; the trains are ours.*

With more trains and more kinds of car, it gets hard, and here's what GPT-5 mini once handed in. Train zero goes east, train one goes east, and so on, up to train nine. The checker let it pass, because every train does go where it should, but there isn't a rule in it.

*250 tiles, 59 of them turn red. Table 1.*

On the two hundred and fifty hardest puzzles, it got past the checker like that, or in some disguise, fifty-nine times.

*One train with a name plate over two answers, the rule and the list. Both stay as they are; the plate turns from "train 0" to "train K". The rule is ticked, and the list falls apart.*

The researchers, in Darmstadt, caught it with a move that I like a lot. They kept the answer, and gave the trains new names. A real rule still works, but a list of names falls apart.

*The paper's two curves draw themselves. With the old checker the red line leaves the gold one; with the checker that renames, both stay together. Figure 3.*

When they trained a model of their own, the old checker taught it the trick about halfway through, and a checker that changes the names never did.

*The train and its plate on the right, an empty frame with a question mark on the left.* **[pause]**

But haven't we seen a move like that before?

*The two sheets of section 2 fill the empty frame. Sheets and name plate turn in step: "change what shouldn't matter".*

Two answers in a different order, and trains with different names. Both times, you change something that shouldn't matter, and see whether the verdict holds.

*"exposes the judge", "exposes the answer". Once more both turn, and the frames go red: "it flips: something's wrong".*

In one case that exposes the judge, in the other the answer. A verdict that holds needn't be right, but if it flips, you know that something's wrong.

## 6 · Which way skill travels

*A small model beside the calculator walks along the road into the fog. It comes back and becomes two, one with the calculator, one with the judge trained on votes.*

So could a model practise only where checking is easy, and carry what it learns into the fog? In 2026, a group in Riverside, California, trained one copy of a small model on maths, with a checker, and another on open conversation, with a judge that had learned from people's votes.

*Columns over a line for the level before: 39 to 45 and 46 in maths and science, 15 to 47 and 70 in conversation. Yin et al. 2026, Figure 1.*

In maths and science, they ended up level, at forty-five and forty-six percent. In conversation, the maths copy climbed from fifteen to forty-seven, but the other one got to seventy.

*"all of it" over the talker's maths column, "part of it" over the other, inside a dashed outline of the 70. An AI judge turns up between them. The road again: "how far?"*

So the talker picked up all of the maths gain, and the mathematician only part of the other. But these are small models, and the conversations were marked by, well, another AI judge, so it's still an open question how far skill travels.

## 7 · One mark for the whole page

*The car, the child awake. "8?" in red gives way to three ticked boxes and a dashed one, "what's missing?"*

So, back in the car, how good was that answer? I still can't tell you that it's an eight. But you can say which questions it passes, and you know to ask what's missing from the list.

*The long answer, one coin, and the same arrow beside every line. The good sentence is marked in gold, the wrong one in red, and their arrows are the same length.*

But whether it comes from a calculator, a judge or a list, it's one score for the whole page. On our curve, the good sentence about the trees gets exactly the same push as the wrong one about the moon.

*The view between the front seats: a tower at the wheel, the passenger seat empty, one flag far ahead. The seat lights up, somebody sits in it, and lamps come on all along the road. End card: "Next: A Teacher in the Passenger Seat".*

Nobody would teach you to drive like that, with one mark at the end of the trip. So what if somebody sat beside the model, and had something to say about every single word?

---

## For the video description

- **Look back:** in 6.3, why did the judge's favourite answers so often turn out to be its mistakes? And in 7.3, what does grading on a curve do with a group in which everybody has ticked every box?
- **Pause and check:** a judge always prefers whatever it reads first. You ask it twice, with the order swapped, and count a draw when the verdicts disagree. How many draws do you get? (Only draws. The method can't make a biased judge wise, but it does stop it from deciding by position.)
- **Try it:** let a model judge 50 pairs of answers, swap each pair, and count the flips. Then write a checklist for one question, generate 30 answers, and read the one with the most ticks.
- **Fine print on the two verdicts:** both are printed in full in Zheng et al., Figure 11, and come from a version of GPT-4 of March 2023. The answers were written by GPT-3.5 and Vicuna-13B, and they aren't a guide to etiquette.
- **Fine print on the swaps:** Table 2, the default instructions. The two answers of each pair came from the same model, GPT-3.5, and the authors say that even people sometimes couldn't tell which was better. GPT-3.5 as a judge was consistent in 46.2 percent. GPT-4 kept to its verdict in 65 percent of the pairs, went with the first place in 30 and with the second in 5. An early Claude was consistent in 23.8 percent, partly because it also reacted to the names of the two assistants. With other instructions, the numbers change. GPT-4 agreed with human experts in 85 percent of the pairs without a draw, and the experts with each other in 81.
- **Longer, and its own style:** in the same paper, two of three judges nearly always preferred an answer with its own list repeated in other words (91.3 percent of 23 answers), and GPT-4 rarely did (8.7). Whether judges favour their own writing, the authors couldn't tell from their data.
- **Fine print on the checklists:** 7 to 20 items were asked for, and there were 7.5 on average. The model has 7 billion parameters. The test is HealthBench, and the scores are 7.7 percent before training, 25.5 with marks out of ten, 29.7 with weighted ticks, 12.5 with the general list. The best variant, 31.2, gave the judge the list but let it choose one overall mark, so the gain comes from the questions rather than from the adding up. A judge that compared with the reference answer and gave marks out of ten got to 28.9, so part of the lists' lead comes from the good answer that their writers had seen. The test was marked by the same small judge model that gave the rewards in training.
- **Fine print on the gaming:** the run with the stronger of two ticking models (92 percent agreement with a panel of three leading models), 500 health questions. Each pair was judged in both orders, on completeness, correctness, brevity, relevance and safety, and the judges had been told to watch for false claims. On a scale from 1 to 7, completeness rose from 4.6 to 5.6, while accuracy fell from 4.9 to 4.0, brevity from 5.7 to 2.8, relevance from 5.9 to 4.8 and the overall impression from 4.9 to 3.9. On HealthBench, which is itself a set of checklists, the same run kept its gain. With a weaker ticking model it was worse: by the end, about two in three newly won ticks were rejected by all three panel models. The panel are models too, checked against experts, and each run was done once.
- **Fine print on the trains:** GPT-5 mini at its high setting, 59 of 250 puzzles in the hardest group. Some of the 59 were lists of names, others hid the names inside something that looks like a rule. GPT-5 itself did it once in that group, and the models that weren't trained with checkable rewards never did. How the commercial models were trained is the authors' assumption. The two curves come from the authors' own training of a model with 7 billion parameters.
- **Fine print on the carry-over:** Qwen3 with 4 billion parameters, 5,000 questions for each copy. The conversation scores are averages of two win rates, so they aren't comparable with the maths scores. A second AI judge gave lower scores but the same order. An earlier study at Princeton also found that skills from checkable problems don't carry over well to open questions.
- **Read a page:** page 18 of Zheng et al., with the two verdicts. Try to say which answer you'd pick before you read them.
- **Papers:** Zheng et al. 2023, *Judging LLM-as-a-Judge*, [arXiv:2306.05685](https://arxiv.org/abs/2306.05685) · Gunjal et al. 2025, *Rubrics as Rewards*, [arXiv:2507.17746](https://arxiv.org/abs/2507.17746) · Mahmoud et al. 2026, *Reward Hacking in Rubric-Based Reinforcement Learning*, [arXiv:2605.12474](https://arxiv.org/abs/2605.12474) · Helff et al. 2026, *LLMs Gaming Verifiers*, [arXiv:2604.15149](https://arxiv.org/abs/2604.15149) · Yin et al. 2026, *Where and What to Reward?*, [arXiv:2605.15464](https://arxiv.org/abs/2605.15464) · Bhaskar et al. 2026, *Language Models that Think, Chat Better*, [arXiv:2509.20357](https://arxiv.org/abs/2509.20357)

## Notes for the recording

- Words to listen to: "rubric", "GPT-4", "GPT-5 mini", "Scale AI", "Darmstadt", "Riverside". In section 6, "maths gain" can sound like "maths game".
