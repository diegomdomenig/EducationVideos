# 5.2 · Showing It How: Supervised Fine-Tuning

- **Final, after the audit, and as spoken.** Narration is plain text and matches [`scenes/`](scenes)`*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- **Pocket is imagined.** Nobody trained it, before or after. Its answers, the voices' shares and the dark plain are ours and carry the tag "illustration". Every score comes from a paper, named on screen, and the ones read off a chart say so. Sources in [`FACTS.md`](FACTS.md).

**Objects that run through the video**

- **The strip**, one row of tiles with a marker wherever somebody starts to speak, and **gold bricks** on it for surprise.
- **The wall of a hundred cards**, lit for a right answer. In section 4 it lies on the ground under a voice.
- **The voice**, a ring that closes as far as people rated it as good as ChatGPT.
- **The dark plain**, with a light wherever something was read. An illustration, never a measurement.
- Red is for wrong answers. No blue, because no river is shown.

---

## 1 · One week in May

*A thousand lit pages fall into the frame like snow and settle into an even grid that fills it. Corner: Zhou et al. 2023, LIMA.*

In May 2023, a team around Meta took a base model, the kind that can only continue a document, and showed it a thousand carefully chosen examples of a good answer.

*Two answer sheets, "new model" and "GPT-4". A gold frame jumps from one to the other, and each pick drops a dot, three hundred in all: better 18%, a tie 25%, GPT-4 better 57%. A bracket joins the first two: 43%.*

Then they had people compare its answers with those of GPT-4, which was the best model around. In forty-three percent of the cases, they found the new model's answer at least as good, though it was more often a tie than a win.

*A calendar flips from the 18th to the 25th of May. The grid of a thousand shrinks to a small block, and two hundred such blocks fill the frame. Then three answers, two of them framed in gold: about 67%, "read off Figure 1".*

One week later, a group in Berkeley published a similar experiment. They showed another model about a hundred thousand of ChatGPT's own answers, which is two hundred times as much text, and it charmed people too. About two times in three, they thought it did at least as well as ChatGPT.

*A wall of a hundred trivia cards. Twenty light up, then the wall goes dark. A gold question mark.*

But this group also gave their model a trivia test. Before all that teaching, it got twenty percent of the questions right, so what would you expect it to get afterwards?

**[pause, two seconds]**

*The cards light up again and stop at fifteen. Five that were lit before get a red edge.*

It got fifteen percent, which is fewer than before.

*Two panels side by side: 43% and "trivia: not tested", 67% and "20% to 15%", each with its rival. Then the title over the grid of pages.*

Nobody gave the first model that test, so the two papers don't contradict each other. But it does make you wonder. How many examples do you need to turn a model into an assistant, and what does it really learn from them?

## 2 · Only the answer counts

*Pocket's tower fills the frame, and a light climbs through its floors. It moves down, and a strip of large tiles slides in above it: person, Where to?, Pocket, The harbour., end. The three markers swell. Tag: illustration.*

Let's look at what a single example does. This is Pocket, the little model we imagined in Part 3, and here's one example as Pocket gets to see it: a single strip, with a marker wherever somebody starts to speak.

*A light runs along the strip, and gold bricks spring up on every tile. White threads run down into the tower.*

We train it just as we did before. It guesses each next piece, every guess has its surprise, and the blame for that surprise goes back and changes the numbers a little.

*A frame round the person's half, "practising how to ask", then one round the other half, "practising how to answer".*

But if we leave it at that, for part of the time Pocket is practising how to ask questions, and what we'd like it to learn is the other half.

*The key picture. The bricks on the person's words sink away and the tiles turn grey. The bricks on the answer stay, and the end marker gets a gold frame.*

So we stop counting the surprise under the person's words, and keep it under the answer. That includes the marker at the end, because it's how Pocket learns when to stop.

*Gold arcs reach back from the answer to the question, whose tiles brighten a little. "read", "graded".*

The question still matters, of course, because every guess in the answer looks back at it, so it's read, but it isn't graded.

*Many strips, grey on the left. Gold runs down through the answers, row by row. The name of the method.*

And that's really the whole method. It's the training you already know, with only the answers counted, and it's called supervised fine-tuning, because for every question somebody has written down what a good answer looks like.

## 3 · The baker's lamp

*Pocket fills the frame, then moves down. The question types itself on a lit page above the tower. "both answers are invented". Tag: illustration.*

Now let's ask Pocket the same thing before and after: why did the baker leave the lamp on? I've made up both answers, but they follow the pattern that the papers describe.

*Left, "before": more questions type themselves, and their question marks get a frame.*

The untouched Pocket comes back with more questions, which isn't a bad guess, because a page that starts with a question is often a list of them.

*Right, "after": the answer types itself, and the end marker lands.*

After a few hundred examples, it says: so that the boat could find the harbour.

*"0 bakers in the examples". The answer is highlighted.*

It looks as if we'd taught it something about bakers. But if I tell you that there wasn't a baker in any of our examples, where did the answer come from?

**[pause, two seconds]**

*Pocket's page from 3.4 slides in, with its old line. A marker runs over the same words.*

You may remember this page. Pocket had written that sentence itself at the end of its long training run, before we showed it a single example. It had the answer all along, and what has changed is what it does with a question.

*Five blank cards with question marks. One by one they become pages, each a way of going on after the question: quiz, story, argument, manual, polite answer. Under each stands a white bar for its share.*

Here's a way to picture that. From all its reading, a model can carry on in many voices, such as a quiz, or a story, or an argument on some forum. One of them is somebody who answers politely, but after a bare question, that voice had only a small share.

*Small strips fly to the polite page. Its bar grows, and the others shrink.*

Every example gives it a little more, until it's nearly always the one that speaks.

*The next question types itself. A cursor blinks.*

Then let's ask about something that Pocket has never read about, such as the capital of France. What do you think it'll say?

**[pause, two seconds]**

*The answer comes, calm and tidy, and "harbour" turns red. Then a dark plain with lights for lamps, boats, bakers and harbours. The beam of the question lands where there are none.*

I'd expect something like this: the capital of France is the harbour. It's the same polite voice and a complete sentence, because that's what all our examples had in common, that a question gets an answer. None of them showed it what to do when there's nothing there.

## 4 · One voice, three sizes

*The shot to remember. Three voices, each a glowing ring above a floor of a hundred trivia cards. 1.5, 7 and 13 billion numbers. Corner: "smallest: GPT-2; the others: LLaMA", "read off Figures 1 and 4".*

The group in Berkeley did something that lets you see this at work. They gave the same lessons to three models of different sizes, and the largest, which is the one we've met, has almost nine times as many numbers as the smallest.

*The ring of the smallest closes halfway: 50% as good as ChatGPT, or better. On its floor, hardly one card is lit.*

People liked even the smallest one. About half the time, they thought its answers were at least as good as ChatGPT's. But on the trivia test, it got almost nothing right.

*The other two: 66% and 67%, with 11 and 13 cards. A chart of all three tests rises with the size of the model. Back to the three: "the voice: from the examples", "what it says: from underneath".*

The larger models did a lot better there, and on tests of general knowledge and coding as well, after exactly the same lessons. So it looks as if the voice came from the examples, but most of what it had to say came from underneath.

*Three blocks of a hundred answers. The ones with a list light up: 13 untouched, 81 after its lessons, 83 for ChatGPT asked again.*

They measured that voice, too. Where ChatGPT would write a list, the untouched model rarely did. After its lessons, it did so four times in five, which is about as often as ChatGPT agrees with itself.

*A tidy, numbered answer. "looks right". Then most of its lines turn red.*

And a tidy answer that's sure of itself looks right, unless you happen to know the subject.

*Pairs of bars, untouched and after: general knowledge 48 and 34, coding 15 and 13, trivia 25 and 13, read off Figure 4. The paper's own words on a lit page, "believed, not tested". On the dark plain, a beam lands just beside the lights: "still here", "missed".*

You might still wonder why the trivia score went down, and in fact all three tests came out lower than for the untouched model. The authors believe that so much conversation pulls against what a test asks for, though they didn't check. If they're right, the knowledge wasn't lost, and it only became harder to reach.

*Berkeley's largest beside Meta's model, whose floor is wider and unlit. "my guess: more to draw on", "trivia: not tested".*

So what about Meta's model, with its thousand examples? It was five times as large as Berkeley's largest, so my guess is that the same voice had much more to draw on. But it is a guess, because their paper reports no test of what the model knew.

## 5 · Mostly

*The wall of cards again: 20, then 15 with a hundred thousand answers about everything, then 27 with six thousand trivia questions.*

Does fine-tuning only ever change the voice, then? Berkeley tried one more thing. Instead of a hundred thousand answers about everything, they used six thousand trivia questions. This time, the score went up, from twenty to twenty-seven.

*One large tower, "one model", splits into two. Grey strips rain into one, gold ones into the other.*

So a model does get better at what it practises, and it's not only trivia. In 2024, researchers gave one model a thousand general examples, the very ones from Meta's paper, and gave its twin a thousand worked maths problems.

*Two walls of new problems: 15 lit on the left, 47 on the right.*

On new problems, the first got fifteen percent right, and the second about forty-seven. With more examples it went on improving, so practice can build up a skill, or at least bring out much more of it.

*A hundred verdicts drop into bins: 84 for the model that got 15% right, 14 for neither, next to none for the other. "the voice wins again".*

Then they let another AI judge the answers to those maths problems side by side. Eighty-four percent of the time, it preferred the model that had got only fifteen percent right. So it isn't only people who fall for the voice.

*The dark plain. New lights land one at a time, in gold, and some old ones turn red. Then two lines: how it behaves, with a tick, and what it knows, "usually", with a cross.*

New facts are a riskier thing to teach. In one study, a model picked them up slowly, and once it had finally learned them, it made more mistakes about things it already knew. So fine-tuning is a good way to change how a model behaves, and usually a poor way to add to what it knows.

## 6 · A copy for every manner

*The voice over the plain. Its beam wanders over lights that were already there.*

So how many examples does it take to teach good manners? A thousand can be enough, if they're chosen with care, but what you hear in that voice is mostly what was there already.

*All the numbers of the model, edge to edge, each one trembling: 65,000,000,000. Then whole towers side by side: the model, polite, another manner.*

There's something wasteful about it, though. To change the manners of Meta's model, they nudged every one of its numbers, all sixty-five billion, and what you end up with is a second copy of the whole model. If you'd like another manner for another job, that's a third copy.

*The copies fade, and in each a gold grain is left, with a question mark. End card: Next, LoRA.*

So do we really need a full copy for every new manner, or would something much smaller do?

---

## For the video description

- **Look back:** in 3.4, what were all of Pocket's ten million numbers ever scored on? And in 5.1, what tells a model who is speaking?
- **Pause and check:** suppose we counted only the person's words, and not the assistant's. What would you get? (A model that's good at playing the person, asking the questions. People do train such models, to try out assistants.)
- **Try it:** fine-tune a small base model on 200 examples, then on 2,000. Compare its tone, then its arithmetic.
- **Fine print:** Pocket was never trained. Its answers, the voices' shares and the dark plain are illustrations. LIMA's raters compared one answer per request, for 300 requests. The authors say themselves that it's less robust than finished products, and that such examples are hard to write in large numbers. The Berkeley scores of 20, 15 and 27 are from the paper's Table 1; its charts use another version of the trivia test, with the same trend (about 25 before, 13 after). Of its three sizes, the smallest is GPT-2 and the others are LLaMA, so more than the size differs. Smaller amounts of examples cost less trivia, but none beat the untouched model. That lost points mean knowledge that's harder to reach is a reading, not a finding. The AI judge was GPT-4o; on the same paper's other task, questions that need several steps, it did prefer the better model, 57 to 20. On new facts, the harm appeared mainly when training ran long. Other work has had more success: with training on 100 recent events, a model went from 8 to 65 percent on direct questions about them. Leaving the person's words out of the count is a choice; most recipes do it.
- **Read a page:** page 3 of the Berkeley paper. Two answers to the same question, equally tidy, with the wrong sentences marked in red.
- **Papers:** Zhou et al. 2023, *LIMA: Less Is More for Alignment*, [arXiv:2305.11206](https://arxiv.org/abs/2305.11206) · Gudibande et al. 2023, *The False Promise of Imitating Proprietary LLMs*, [arXiv:2305.15717](https://arxiv.org/abs/2305.15717) · Raghavendra, Nath & Hendryx 2024, *Revisiting the Superficial Alignment Hypothesis*, [arXiv:2410.03717](https://arxiv.org/abs/2410.03717) · Gekhman et al. 2024, *Does Fine-Tuning LLMs on New Knowledge Encourage Hallucinations?*, [arXiv:2405.05904](https://arxiv.org/abs/2405.05904) · Wei et al. 2021, *Finetuned Language Models Are Zero-Shot Learners* (FLAN), [arXiv:2109.01652](https://arxiv.org/abs/2109.01652), an early case of teaching a model to follow instructions
