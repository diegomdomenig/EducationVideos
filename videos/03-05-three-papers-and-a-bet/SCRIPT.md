# 3.5 · Three Papers and a Bet: GPT-1, GPT-2, GPT-3

- **Draft 1, before the audit.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- Every score is the papers' own, copied into [`data/papers.json`](data/papers.json). Values read off a figure are drawn as open dots and tagged "read off the figure". The ruler in section 4 is ours, from [`experiments/ruler.py`](experiments/ruler.py). Nothing was trained. Sources are in [`FACTS.md`](FACTS.md). Invented pictures carry the tag "illustration" on screen.

**Objects that return**

- **The chart.** One reading test, the size of the model to the right, and the score upwards. It's the shot to remember. It appears in section 4 with four dots and an empty right half, fills up from the left, and comes back in sections 5, 6 and 7. The two families of dots are never joined to each other.
- **The gold question mark**, which the viewer places before every reveal. It hangs in the empty part of the chart and drifts up and down.
- **The suitcase** of 1.7, here with 4,096 cells, a glowing field of 64 by 64 (one image). One cell is gold.
- **The next word**, an empty tile with a gold rim at the end of a text, as in 2.13.
- **The page**, a lit sheet, and the red pen.
- **Colours.** Gold marks what the voice is talking about. GPT-2's dots are pale grey, GPT-3's gold. Red only for the pen and the overlaps. No blue, because the river isn't in this video.

---

## 1 · One number in four thousand

*Within half a second: a review types itself across the frame, letter by letter, and the suitcase below it flickers with every letter. Behind it, a wall of reviews streams past. Citation: Radford, Jozefowicz & Sutskever 2017.*

In 2017, Alec Radford and two colleagues at OpenAI took eighty-two million Amazon reviews, and trained a network to read them and guess the next letter. That was the whole exercise.

*The suitcase opens into its field of 4,096 cells, all shimmering. The view glides over them and stops at one, which turns gold.*

It was a network of the older kind, with a suitcase that held about four thousand numbers. And when they looked inside, they found that one of those numbers was behaving very strangely.

*The gold cell becomes a needle under a new review. The text passes, and the needle rises over "charming" and "full of fun", and sinks over "waste of my time". Words from two film reviews in the paper, Figure 4.*

It went up while a review was happy, and down when it turned sour. On film reviews that the network had never seen, this one number can sort the good from the bad about ninety-two times in a hundred.

*A hand slides the needle up and holds it: "Best hammock ever!" Down: "They didn't fit either." Both are the network's own, from Table 5.*

They could even take hold of it. With the number held high, the network wrote "best hammock ever", and with it held low, "they didn't fit either".

*The review again, with an empty tile at its end. Two fans of possible next words, one friendly, one angry.*

Nobody had asked for any of this. But if you have to guess how a review goes on, it helps to know whether its writer is angry.

*The empty tile stays. Three lit pages rise behind it: 2018, 2019, 2020. Title.*

So what else would a machine have to pick up, if all you ever asked was what comes next? Could that one exercise even be enough? Three papers went after this, GPT-1, 2 and 3, and in each of them there's a line on a chart. Before we follow it, you'll get to say where it goes.

## 2 · A small plot on page seven

*A small tower reads a stream of books. Then a tray slides under it with marked examples, and a new top layer lights up. Three trays, three slightly different towers.*

GPT-1 came out in 2018, and it starts with the same exercise, on some seven thousand books. Then comes a second step, called fine-tuning, in which you train the machine a bit further for every task, on examples with the right answers. That worked very well, and on nine of twelve tests it beat everything before it.

*Page 7 on a lit sheet. The view passes the big table and closes in on a small plot at the bottom right.*

But on page seven there's a small plot about something else. What can the machine do before that second step, when all it has ever done is guess words?

*A film review as tiles, "very" drops in behind it, and then the empty tile. Two white bars grow: positive, negative. Illustration.*

You have to be a little cunning to find out. To ask it about a film review, they put the word "very" at the end, and looked at which word it thought more likely to come next, "positive" or "negative".

*The plot, rebuilt large. Axes first, each labelled as it's named. The line for film reviews creeps along the bottom and stops at ten thousand steps. The gold question mark drifts in the empty right half. Citation: Radford et al. 2018, Figure 2; read off the figure.*

To the right is training, and upwards is how well it does, where zero is blind guessing, and one is the best system anybody had built for that job. For the first ten thousand steps, on film reviews, it hardly does better than a coin. So where does this line go?

**[pause, three seconds]**

*The line shoots up and levels out at about 0.68. Then three thinner lines draw themselves: pronouns, grammar, exam questions, ending at about 0.54, 0.43 and 0.25.*

It takes off, and ends up about two thirds of the way to the best. Three other tasks climb as well, though not as far, and it hadn't been trained for any of them.

*The fine-tuned result as a bright bar far above the lines. Then the bar dims, and the lines glow.*

Fine-tuning still did a lot better, so you could take this for a curiosity. Or you could wonder whether the second step is needed at all, or whether the first one just hasn't gone far enough.

## 3 · A question is an unfinished text

*GPT-1's tower, and BERT's slides past it on a ruler. A third tower rises behind them, and the tray with the marked examples is carried off.*

A few months later, BERT was beating GPT-1 at those tests. And when Radford's group came back in 2019 with GPT-2, they didn't even try to win them back, and left the second step out.

*A page of English web text. The view closes in on one line from Table 1:* I hate the word 'perfume,' Burr says. It's somewhat better in French: '▢

Why should that work? Have a look at this line, from one of the eight million web pages it had read, in which somebody called Burr hates the word "perfume", and says that it's somewhat better in French. So what comes next?

**[pause, two seconds]**

*The tile turns over: parfum. Then more lines from the same table light up all over a wall of pages, each with a small gold tile.*

It's "parfum", and to guess that word you have to translate. Nobody meant this as a French lesson, but the web is full of such accidents, for all sorts of tasks.

*A short story about water, a bottle and a cup, then "Q: What did she pour?", then "A:" and the empty tile. It turns over: water. Illustration.*

So a question is only a text that hasn't been finished yet. You write down a story and a question about it, then the letter A and a colon, and with luck the likeliest next word is the answer.

*Three panels fill the frame, one after the other. French: a dictionary's bar, just above GPT-2's. Summaries: three slips drawn at random, and a bar that's barely higher. Trivia: a hundred lamps, four lit, then seventeen for Radford.*

And how well did that go? On most tests, it went badly. Turning English into French, it was a bit worse than swapping the words one by one, and its summaries hardly beat three sentences picked at random. Of a set of trivia questions, it got four in a hundred right, while Radford, who sat the same test, gave himself seventeen.

*The unicorn story on a lit page, headlines sliding over it, "too dangerous to release". The pen underlines OpenAI's own words: "concerns about malicious applications". Four sizes of tower are handed out, February to November.*

What went round the world was a story it wrote, about unicorns that speak perfect English, and the news that it was too dangerous to release. That was the headlines' phrase, though, while OpenAI spoke of "concerns about malicious applications", and put the model out in steps until November.

*The caption under the story, with the pen beside it: "Cherry pick of 10 samples". Nine grey stories fan out behind the one.*

But the caption says that the unicorns were picked from ten attempts, so that's a demonstration, which tells you what can happen. The claim is in another figure, and it's a slope.

## 4 · Where does it land?

*The chart. One gridline after another lights up to the right: a hundred million, a billion, ten billion, a hundred billion. A dashed line at 89: people.*

This is a test with stories and questions, like the one we just made up. Upwards is the score, where people get about eighty-nine, and to the right is the size of the model, with every gridline ten times larger than the last.

*Four pale dots drop in, three of them open: 26, 44, 50, 55. A line joins them. Citation: Radford et al. 2019, Figure 1; read off the figure.*

They built GPT-2 in four sizes, and the smallest, which is about as big as GPT-1, scores twenty-six. The next ones get forty-four and fifty, and the largest, with one and a half billion parameters, gets fifty-five.

*The right half is empty. The gold question mark appears far out, at 175 billion, and drifts up and down.*

So let's say it's 2019, and the next one is yours. You can make it more than a hundred times as large, but it's so expensive that you'll only train it once. Where does it land?

**[pause, four seconds]**

*A ruler is laid through the four dots. It runs out of the top of the chart. Tag: "our ruler: 110".*

If you lay a ruler through these dots, it leaves through the ceiling, at a hundred and ten on a test that stops at a hundred. So the line has to bend somewhere, and for all you know, it's about to.

*The ruler falls away. Seven gold dots drop in from the left, faster and faster: 35, 55, 62, 65, 71, 73, 76. The line stops at 13 billion, with a wide gap before 175. Citation: Brown et al. 2020, Table H.1.*

OpenAI made that bet, and called the result GPT-3. Tom Brown and his colleagues trained seven smaller ones beside it, so that you can see the whole line, and the one with thirteen billion parameters gets seventy-six. So what about the one with a hundred and seventy-five billion?

**[pause, three seconds]**

*The gold dot falls, and the chart shakes a little as it lands: 81.5. The line is drawn to it. Then a second dot just above, 85, and a small stack of solved examples beside it.*

It gets eighty-one and a half, without any fine-tuning at all. And if they put a few solved questions in front, it even gets eighty-five, which isn't far below people.

## 5 · What would have proved it wrong?

*The left half of the chart, close up. Two dots at nearly the same size, one pale at 55, one gold at 65. The pen draws a bracket: "+10".*

But look at the left side for a moment. Here are two models of nearly the same size, one from each family, and the newer one is already ten points ahead.

*Two piles of text beside the two dots, of different make and height. A dashed line tries to join the families, and the pen strikes it out.*

So it can't all be size. The new family had also read other text, and that's why I haven't joined the two lines. You can only read off what size does along one line, where the rest stayed nearly the same.

*The chart slides aside. Two sentences on cards, and an arrow between them that flips: follows, contradicts, neither. Illustration.*

And you could ask what would have proved the bet wrong. That's a line which stays flat, and the paper has one. In this test you get two sentences, and have to say whether the second follows from the first, contradicts it, or neither. With three answers, blind guessing gets you a third.

*A new chart on the same sizes, with a dashed line at 33. Eight gold dots drop in, one after another, and all of them land on the dashed line. Citation: Brown et al. 2020, Table H.1, ANLI, round 1.*

**[pause, two seconds]**

All eight of them sit there, from the smallest to the largest. With examples in front, the big one gets a little off the ground, but not far. So size paid on many tests, though not on all of them.

## 6 · Had it seen the exam?

*A wall of text fills the frame, web pages by the thousand (one image). A search light sweeps over it and cuts out exam questions. It flickers, and passes over some of them, which glow red.*

One more thing ought to worry you. If a machine has read a good part of the web, then it may have read the exam. The authors searched their training text and tried to cut out every test, and then the paper says that "a bug in the filtering caused us to ignore some overlaps".

*Page 9, with the sentence marked, and the half behind it: "due to the cost of training it was not feasible to retrain the model".*

By then the model was finished, and they couldn't afford to train it again.

*Back to the chart. The gold dot opens into a field of 7,983 points, one per question. 5,107 of them turn red.*

On our reading test, nearly two thirds of the questions share a run of words with something it had read. So is our last dot worth anything?

**[pause, three seconds]**

*The red points drop out of the field. The 2,876 that are left close up, and the score is worked out again: 86 for all, 87 for these. Citation: Table C.1, with a few examples.*

You can check, because you can score only the questions that are left. In that run, it got eighty-six on the whole test, and eighty-seven on the clean part. So here at least, it doesn't seem to have cheated.

*Two other dots sink by three points and get a red asterisk. A few whole charts are taken off the wall.*

On two other tests the score did drop by a few points, and in the paper they carry an asterisk. A few more were so badly spoiled that they left them out altogether.

## 7 · Was it enough?

*The chart at full size, all dots. It shrinks into the end of a longer line: at its left, the suitcase with its one gold number.*

So was that one exercise enough? In 2017 it gave us a single number that could tell happy from angry, and three years later, it got close to people on a reading test. I don't think anyone could have proved that beforehand. They had a line that hadn't stopped yet, and they bet on it.

*Page 34. The pen underlines "is likely to hit limits". Beyond 175 billion the chart goes on into the dark, with a gold question mark.*

And the people who won that bet didn't think it would go on for ever. In the same paper they write that training on nothing but prediction "is likely to hit limits", and that something else will have to be added. We'll get to that in Part 5.

*The three trays of section 2 with their three towers melt into one tower with a text in front of it.*

But something changed on the way that's easy to miss on a chart. GPT-1 had to be trained again for every job, and GPT-3 only has to be asked.

*The trivia test again, a hundred lamps. With one line of instruction, 15 light up. Then 64 solved questions stream in ahead of it, and 30 light up. Beside them the tower, with a counter: "weights changed: 0". Citation: Brown et al. 2020, Table 3.3.*

Take the trivia questions again. If you only tell GPT-3 what to do, it gets about fifteen in a hundred, but if you put sixty-four solved ones in front, it gets thirty.

*The tower stays quite still. The solved questions glow, and the empty tile waits at the end.*

It's the same model, and not one of its weights has moved in between. So if it has learned something, where did it put it?

*End card: "Next: Learning Without Learning".*

---

## For the video description

- **Look back:** in 2.13, what did a reader need for every new job, and what does a writer need? And in 1.7, what was in the suitcase?
- **Predict it:** the smallest and the largest GPT-3 on a test with three possible answers. What would you expect of each? (33% and 35%.)
- **Try it:** give GPT-2 and a newer base model the same prompt with three solved examples and compare. Then look for a web page that teaches a task by accident.
- **Reading skill:** tell the demonstration from the claim. A demonstration shows what can happen. A claim says what usually happens, so ask what would have proved it wrong, and whether the paper shows you that case.
- **Fine print:** we say "word" and "letter" where the models use tokens and bytes. The one number of 2017 reaches 92.3% once a cut-off has been set on labelled reviews; what the network learned, it learned without labels. The reading test is CoQA, development set, scored by overlap with the right words (F1), and both papers give the model the story and the conversation so far. GPT-2's first three scores are read off its Figure 1, so they may be off by half a point; its paper prints only the 55. On the same page, a fourth line, for summaries, is flat between the two largest models. The ruler goes through all four dots; through the last three alone, it would reach 91. GPT-3's eight sizes had all read the same amount of text, but the two papers differ in text, context length and in how the answer is picked. The flat test is ANLI, round 1, a set written on purpose to trip up earlier models. With examples in front, the largest model reaches 37 there, and 40 on the third round. "Overlap" means a run of thirteen words in common with the training text. On three other reading tests, the authors looked by hand and found the stories in there, but not the questions with their answers. They also warn that the clean part of a test may simply be easier. The trivia questions are Natural Questions. GPT-2's four in a hundred was measured on another part of that set and with some examples in front, so don't put it on one line with GPT-3's fifteen and thirty. Radford's seventeen is from a footnote, which adds that he "actually only got 14 right".
- **Read a page:** page 7 of the GPT-1 paper, with Figure 2 on the right. Then page 2 of the GPT-2 paper, and find the line that doesn't rise.
- **Papers:** Radford et al. 2017, *Learning to Generate Reviews and Discovering Sentiment*, [arXiv:1704.01444](https://arxiv.org/abs/1704.01444) · Radford et al. 2018, [*Improving Language Understanding by Generative Pre-Training*](https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf) · Radford et al. 2019, [*Language Models are Unsupervised Multitask Learners*](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) · Brown et al. 2020, *Language Models are Few-Shot Learners*, [arXiv:2005.14165](https://arxiv.org/abs/2005.14165) · OpenAI 2019, [*Better Language Models and Their Implications*](https://openai.com/index/better-language-models/)
