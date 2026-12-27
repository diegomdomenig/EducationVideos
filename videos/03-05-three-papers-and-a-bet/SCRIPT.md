# 3.5 · Three Papers and a Bet: GPT-1, GPT-2, GPT-3

- **As recorded, after the audit.** Narration is plain text. *Italics* describe the picture.
- Every score is the papers' own, copied into [`data/papers.json`](data/papers.json). Values read off a figure are drawn as open dots or tagged "read off the figure". The rulers in section 4 are ours, from [`experiments/ruler.py`](experiments/ruler.py), and the voice says so. Nothing was trained. Sources are in [`FACTS.md`](FACTS.md). Invented pictures carry the tag "illustration" on screen.

**Objects that return**

- **The chart.** One reading test, the size of the model to the right, and the score upwards. It's the shot to remember: four dots, and an empty right half. The two families of dots are never joined to each other.
- **The gold question mark**, which hangs where the next dot will land and drifts up and down before the reveal.
- **The suitcase** of 1.7, here with 4,096 cells, painted as one picture. One cell is gold.
- **The blank**, an empty tile with a gold rim at the end of a text, as in 2.13.
- **The wall of pages** from 3.1, the lit sheet, and the red pen.
- **Colours.** Gold marks what the voice is talking about. GPT-2's dots are pale, GPT-3's gold. Red only for the pen and the overlaps.

---

## 1 · One number in four thousand

*A review types itself across the frame, letter by letter, over a flickering field of 4,096 cells.*

In 2017, Alec Radford and two colleagues at OpenAI took eighty-two million Amazon reviews, and trained a network to read them and guess the next letter. That was the whole exercise.

*The field gets a handle and becomes the suitcase. The view closes in until one cell turns gold.*

It was a network of the older kind, with a suitcase that held about four thousand numbers. And when they looked inside, they found that one of those numbers was behaving very strangely.

*A gold line runs under two reviews from the paper, up for the first and down for the second. Then a hundred cards are sorted to the left and right of one gate, and eight end up on the wrong side.*

It went up while a review was happy, and down when it turned sour. On film reviews that the network had never seen, this one number can sort the good from the bad about ninety-two times in a hundred.

*A slider is pushed up, and the network writes "Best hammock ever!" It is pulled down: "They didn't fit either."*

They could even take hold of it. With the number held high, the network wrote "best hammock ever", and with it held low, "they didn't fit either".

*The suitcase with "reviews" and "letters" above it, and "mood" struck out. Then an unfinished review with two fans of next words, one friendly, one angry.*

They'd picked reviews because they were interested in mood, but nobody had ever told the network that there was such a thing. It's only that if you have to guess how a review goes on, it helps to know whether its writer is angry.

*The blank grows, and things a guesser might have to know gather around it.*

So what else would a machine have to pick up, if all you ever asked was what comes next? Could that one exercise even be enough?

*Three pages, 2018, 2019 and 2020, each with a line that stops at a question mark. Title.*

Three papers went after this, GPT-1, 2 and 3, and each of them has a line on a chart. You'll get to say where it goes.

## 2 · A small plot on page seven

*Books run into a tower. Then three stacks of marked examples arrive, and for each one the tower gets another gold cap.*

GPT-1 came out in 2018, and it starts with the same exercise, on some seven thousand books. Then comes a second step, called fine-tuning, in which you train the machine a bit further for every task, on examples with the right answers.

*Twelve tests, nine gold ticks.*

That worked very well, and on nine of twelve tests it beat everything before it.

*Page seven on a lit sheet. The pen circles a small plot, and the view closes in.*

But on page seven there's a small plot about something else. What can the machine do before that second step, when all it has ever done is guess words?

*A review, the word "very", and the blank. Two bars grow, positive and negative.*

To ask it about a film review, they put the word "very" at the end, and looked at which word it thought more likely to come next, "positive" or "negative".

*The plot, rebuilt large. Each axis appears as it's named.*

Here's the plot. To the right is training, and every gridline is ten times more of it. Upwards is how well it does, where zero is blind guessing, and one is the best system anybody had built for that job.

*The line for film reviews creeps along the bottom and stops. The gold question mark drifts in the empty part.*

Up to ten thousand steps, on film reviews, it hardly does better than a coin. So where does this line go?

*It takes off. Three more lines follow.*

It takes off, and ends up about two thirds of the way to the best. Three other tasks climb as well, though not as far, and it hadn't been trained for any of them.

*A white line far above the others, "after fine-tuning". The pen strikes it out, with a question mark.*

Fine-tuning still did a lot better, so you could take this for a curiosity. Or you could wonder whether the second step is needed at all.

## 3 · A text that isn't finished

*GPT-2 as a tower. The sign "fine-tuning" slides out of the frame.*

A year later, Radford's group came back with GPT-2, and this time they left the second step out. Why should that work?

*The wall of pages. The view dives in, and one line lights up, with a blank at its end.*

Have a look at this line, from one of the eight million web pages it had read, in which somebody called Burr hates the word "perfume", and says that it's somewhat better in French. So what comes next?

*The blank turns over: "parfum". An arrow runs to it from "perfume". Two more lines from the paper's own table.*

It's "parfum", and to guess that word you have to translate. Nobody meant this as a French lesson, but the web is full of such accidents.

*A story about a plant and a cup of tea, a question, "A:", and the blank. Three candidates, and the likeliest one fills it.*

So a question is only a text that hasn't been finished yet. You write down a story and a question about it, then you write "answer", and stop, and with luck the likeliest next word is the right one.

*Eight lamps, seven of them lit. Below, four jobs, and the pen strikes out three.*

And how well did that go? At guessing words, it broke records, but at the jobs you'd actually want done, it mostly went badly.

*Two fields of a hundred lamps: 4 lit, and 17.*

Of a set of trivia questions, it got four in a hundred right, while Radford, who sat the same test, gave himself seventeen.

*The unicorn and its sentence, as the machine wrote it. Under it, a headline of February 2019.*

What went round the world was a story it wrote, about unicorns that speak perfect English, and the news that it was too dangerous to release.

*The headline dims, and OpenAI's own words come in. Four towers appear, from the smallest in February to the largest in November.*

That was the headlines' phrase, though, while OpenAI spoke of "concerns about malicious applications", and put the model out in steps until November.

*The caption: "Cherry pick of 10 samples". Nine grey sheets around the unicorn. They go, and four pale dots appear between two axes.*

And under the story, it says that it was picked from ten attempts. That shows you what can happen once. What they claimed is somewhere else, in a plot of four dots.

## 4 · Where does it land?

*The story from section 3 on its sheet. The axes grow around it, each as it's named, and a dashed line for people.*

This is a test with stories and questions, like the one we just made up. Upwards is the score, where people get about eighty-nine, and to the right is the size of the model, with every gridline ten times larger than the last.

*Four pale dots drop in. The right half stays empty.*

They built GPT-2 in four sizes, and the smallest, which is about as big as GPT-1, scores twenty-six. The next ones get forty-four and fifty, and the largest, with one and a half billion parameters, gets fifty-five.

*An arrow, "100 times as large", and the gold question mark, which drifts up and down.*

So let's say it's 2019, and the next one is yours. You can make it a hundred times as large, but you can only afford to train it once. Where does it land?

*A see-through ruler lies along four dots and leaves through the ceiling at 110. Tag: "our rulers, not the paper's".*

I've tried it with a ruler. If I lay it through all four dots, it leaves through the ceiling, at a hundred and ten on a test that stops at a hundred.

*The first dot dims, and the ruler tips down to 91. A third, dashed line goes flat.*

But the first step was the steepest, and if I leave that dot out, my ruler ends at ninety-one. So it depends on which dots you trust, and the line may be about to go flat.

*The rulers go. Seven gold dots drop in, on a line of their own.*

OpenAI made that bet, and called the result GPT-3. Tom Brown and his colleagues trained seven smaller ones beside it. They'd all read other text than GPT-2, so this is a new line, and it starts higher.

*The thirteen-billion dot gets its number, and the question mark is back.*

The one with thirteen billion parameters gets seventy-six. So what about the one with a hundred and seventy-five billion?

*The eighth dot lands. A step under it: 5 points more, 13 times the size.*

It gets eighty-one and a half, without any fine-tuning at all. That's five more points, for thirteen times the size, so the line has bent, but it hasn't stopped.

*Solved questions fly into the dot, and it rises to 85.*

And with a few solved questions in front, it gets eighty-five, which isn't far below people.

## 5 · A flat line

*Two dots at the same height, joined by a level line.*

But look at the left side for a moment. Here's a GPT-3 with only three hundred and fifty million parameters, and it scores as much as the largest GPT-2, which is more than four times its size.

*Two unequal stacks of text. A dashed line tries to join the two families, and the pen crosses it out.*

So size isn't everything. Something else had changed as well, most likely the text it had read, and that's why I haven't joined the two lines.

*Two small charts. The pen circles "reading". In "summaries", it frames the flat end.*

And I should own up to something. I picked this test because both papers ran it. For summaries, GPT-2's line had already gone flat.

*A hopeful dashed line is crossed out over a level one.*

So what would have proved the bet wrong? A line that stays flat all the way, and the third paper has one.

*Two sentences and three answers.*

In this test you get two sentences, and have to say whether the second follows from the first, contradicts it, or neither. With three answers, blind guessing gets you a third.

*Eight dots drop onto the line of blind guessing. The reading test appears above them, for comparison.*

All eight of them sit there, from the smallest to the largest. So size paid on many tests, though not on all of them.

## 6 · Had it read the exam?

*A search light over the wall of pages. It finds an exam.*

One more thing ought to worry you. If a machine has read a good part of the web, then it may have read the exam.

*Exams are struck out one by one. Two are missed, and the paper's own words appear above them.*

The authors searched their training text and tried to cut out every test, and then the paper says that "a bug in the filtering caused us to ignore some overlaps".

*And below them, the rest of the sentence.*

By then the model was finished, and they couldn't afford to train it again.

*The last dot opens into 7,983 questions, and 5,107 of them turn red.*

On our reading test, nearly two thirds of the questions share a run of words with something it had read. So is our last dot worth anything?

*The red ones fall away. Two bars, 86 and 87.*

You can check, because you can score only the questions that are left. In that run, it got eighty-six on the whole test, and eighty-seven on the clean part. So here at least, it doesn't seem to have cheated.

*Three tests. The stories are marked as found, the answers stay blank.*

On three similar tests they looked by hand, and found the stories in there, but not the answers.

*Two pairs of bars, everyday physics and pronouns. The clean bars are a little lower, and two red asterisks land.*

On some other tests the score did drop, and two of them carry an asterisk in the paper.

## 7 · Was it enough?

*The suitcase with its one gold cell fills the frame, then moves to the left and makes room for the finished chart.*

So was that one exercise enough? In 2017 it gave us a single number that could tell happy from angry, and three years later, it got close to people on a reading test.

*Four dots, three dashed ways to go on, and a coin.*

I don't think anyone could have proved that beforehand. They had some lines that hadn't stopped yet, and they bet on them.

*A curve flattens and runs into the dark, under the paper's own words. Two tiles: Part 5, Part 6.*

And the people who won that bet didn't think it would go on for ever. In the same paper they write that training on nothing but prediction "is likely to hit limits", and that something else will have to be added. We'll get to that in Parts 5 and 6.

*Three towers that were each trained again, and one that is only asked.*

But something changed on the way that's easy to miss on a chart. GPT-1 had to be trained again for every job, and GPT-3 only has to be asked.

*A question, and 15 of a hundred lamps. Sixty-four solved ones fill the sheet above it, and 30 lamps are lit.*

Take trivia questions. If you just put the question, GPT-3 gets about fifteen in a hundred right. But if you write sixty-four solved ones in front of it, it gets thirty.

*The tower with a counter, "weights changed: 0". The question mark hangs inside it. End card: "Next: Learning Without Learning".*

It's the same model, and not one of its weights has moved in between. So if it has learned something, where did it put it?

---

## For the video description

- **Look back:** in 2.13, what did a reader need for every new job, and what does a writer need? And in 1.7, what was in the suitcase?
- **Predict it:** the smallest and the largest GPT-3 on a test with three possible answers. What would you expect of each? (33% and 35%.)
- **Try it:** give GPT-2 and a newer base model the same prompt with three solved examples and compare. Then look for a web page that teaches a task by accident.
- **Reading skill:** tell the demonstration from the claim. A demonstration shows what can happen. A claim says what usually happens, so ask what would have proved it wrong, and whether the paper shows you that case.
- **Fine print:** we say "word" and "letter" where the models use tokens and bytes. The authors chose reviews because they were interested in mood, but gave the network no labels. The one number reaches 92.3% once a cut-off has been set on labelled reviews. In GPT-1's plot, training runs on a logarithmic axis, and the line "after fine-tuning" is our sum from the paper's Table 4. The reading test is CoQA, development set, scored by overlap with the right words (F1). "Without examples" means that no other story was shown; earlier questions about the same story, with their answers, were. GPT-2's first three scores are read off its Figure 1, so they may be off by half a point. Both rulers are ours: through all four dots it reaches 110, through the last three 91. We use GPT-2's sizes as its paper prints them (117 million to 1.542 billion); OpenAI corrected them later, see 2.9. The two families read different text, saw different lengths of it and picked their answers differently, so their lines aren't joined. The 85 needs five solved examples, and the 86 and 87 come from another run with other examples. An overlap is a run of thirteen words that also occurs in the training text. The three tests checked by hand are QuAC, SQuAD and DROP; CoQA itself wasn't among them, and the authors warn that the clean part may simply be easier. The two asterisks are for PIQA and Winograd; a few other scores drop on the clean part too, such as German to English. The trivia questions are Natural Questions, and those on the cards are ours. GPT-2 saw some examples before its 4 percent. So don't put it on one line with GPT-3's 15 and 30. Radford's 17 is from a footnote, which adds that he "actually only got 14 right". The flat test is ANLI, round 1, written on purpose to trip up earlier models. With examples in front, the largest model reaches 37 there, and 40 on the third round.
- **Read a page:** page 7 of the GPT-1 paper, with Figure 2 on the right. Then page 2 of the GPT-2 paper, and find the line that doesn't rise.
- **Papers:** Radford et al. 2017, *Learning to Generate Reviews and Discovering Sentiment*, [arXiv:1704.01444](https://arxiv.org/abs/1704.01444) · Radford et al. 2018, [*Improving Language Understanding by Generative Pre-Training*](https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf) · Radford et al. 2019, [*Language Models are Unsupervised Multitask Learners*](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) · Brown et al. 2020, *Language Models are Few-Shot Learners*, [arXiv:2005.14165](https://arxiv.org/abs/2005.14165) · OpenAI 2019, [*Better Language Models and Their Implications*](https://openai.com/index/better-language-models/)
