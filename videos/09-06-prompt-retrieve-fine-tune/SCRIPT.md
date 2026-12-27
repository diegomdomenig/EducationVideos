# 9.6 · Prompt, Retrieve, Fine-Tune or Train?

- **Second version, after the audit, as recorded.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- No model was trained or run by us. The shop, its three bad answers, the fifty cards and the counts 26, 15 and 9 are ours and carry the tag "illustration". Every other score comes from a paper named on screen, with sources in [`FACTS.md`](FACTS.md).

**The thread.** A shop's assistant fails in three ways, and somebody wants to train it on the shop's documents. Before anyone touches the model, the shop asks its fifty failed questions again, and each time lays something different in front of it: first the right page, then a few good answers, and at last nothing new, but ten tries. What makes a failure go away also tells you what was missing. Most of them turn out to need no training, and the training that was proposed would have repaired one of the three at best.

**Objects that run through the video**

- **The wall of fifty. This is the shot to remember.** Fifty large cards fill the frame, each a failed answer, glowing red. The right page is laid on the strip below, and a wave runs up through the wall: twenty-six cards turn over and are white. Three examples, fifteen more. Nine are left, and only five of those ever come right. The picture stands for the whole decision, so there's never a table.
- **The strip and the tower** of 9.1. The strip is what the model reads. The tower is what the model is. Sheets lie on the strip and can be lifted off again.
- **The three customers' cards**: the shoebox, the door sign, the little blue shoe. They sit in the same places on the wall every time.
- **The handbook page** "Refunds" from 9.3, "within thirty days".
- White bars are scores. Pale gold is what works now and then. Red is a wrong answer. Blue is the river, and the shoes are a much duller blue.

---

## 1 · Three bad answers

*The shop's front, as wide as the frame: awning, lit window, shelves of boxes. It dims, and a message lies over it: "How long do I have to send back a pair of shoes?" The answer: "You have 14 days." The handbook's page "Refunds" slides in with "thirty" lit, and the 14 turns red. Tag: illustration.*

A shop has put an assistant on its website, and it isn't going well. Somebody asks how long they have to send back a pair of shoes, and it says fourteen days, although in this shop it's thirty.

*"Are you open on Sunday?" A sign swings in: Sunday, 10 to 4. Then a letter as wide as the frame pours past, five paragraphs long. The one useful word, "yes", lights up in the last. The letter runs back to its first line: "Dear valued customer,"*

Somebody else asks whether the shop is open on Sunday. It is, and the assistant knows it, but it takes five paragraphs to say so, and the first one begins with "Dear valued customer".

*"The blue ones I got for my son in the spring are too small." A wall of drawers, the shop's order book. A light wanders over it, the hand of 9.1 pulls one out, and it holds blue slippers, size 44.*

And then there's a mother who writes that the blue ones she got for her son in the spring are too small. The assistant can look through the shop's orders, but it has to work out which one she means, and it picks the wrong one.

*The three answers as large red cards, side by side. Above them, a sheet: "The plan. Fine-tune it on our documents".*

So the people at the shop sit down together, and one of them says what somebody nearly always says, which is that they should fine-tune the model on their own documents. How many of these three would that repair?

**[pause, two seconds. The three cards wait. Title.]**

## 2 · What it reads, and what it is

*The strip across the whole frame, and the tower on it with the river inside. First the strip lights up, then the tower.*

There are really only two places where you can change something. You can change what the model reads, which is whatever lies on its strip, or you can change what the model is, which means the weights in the tower.

*A sheet lies on the strip, another takes its place, and it's lifted off again. The tower answers each one with a light. Then sheets stream into it, one after another, and don't come out.*

What's on the strip, you can swap in a second, and if it doesn't help, you take it off again. Changing the weights takes examples, and time, and it's much harder to undo.

*The shot to remember begins. Red cards fall into place until fifty fill the frame, five rows of ten. The shoebox, the door sign and the blue shoe are among them. A light goes over all fifty, twice, and different sheets land on the strip. Tag: illustration.*

But the strip can also tell you what's wrong. So before the shop changes anything, it collects fifty answers that went badly, and reads every one of them. Then it asks the same fifty questions again, and each time, it puts something different on the strip.

## 3 · Lay down the page

*Pages of the handbook go past until "Refunds" stays. A hand lays it on the strip. "? of 50".*

The first time, somebody goes through the handbook by hand, finds the right page for each question, and lays it on the strip. How many of the fifty do you think will come right?

**[pause, two and a half seconds]**

*The wave: light opens from the strip, and card after card turns over and is white. Counter: 26. The shoebox comes forward: "You have 30 days." Then eight other shops, all with the same sign: "14 days".*

In my made-up shop, it's twenty-six. Now it says thirty days, so there was nothing wrong with its reading or its thinking. Nobody had ever shown it that page, and fourteen days is just what a lot of other shops say.

*The wall. Then the golden dot of 9.3 falls into its field and lands beside "Refunds".*

So these twenty-six need somebody to find the page and put it there, which is the search that we built three videos ago.

*The plan comes back, and the handbook's pages stream into the tower.*

But you might say, why not train it on the handbook after all? Then it would know all of this for good.

## 4 · Reading isn't knowing

*265 stories and articles stream into a tower. Then the four answers, A to D, and one of them is picked. Citation: Yang et al. 2024, Llama 3, 8 billion weights, 4,609 questions.*

In 2024, a team at Stanford tried just that, with two hundred and sixty-five stories and articles that a small open model hardly knew. I've picked this study because it asked the same model the same questions every time.

*A white bar, 39. A dashed line at 25: "guessing". A second bar rises and falls, with a question mark on it.*

There were four answers to choose from, and to begin with, it got thirty-nine percent right. Then they trained it on all of the texts. What did it get after that?

**[pause, two and a half seconds]**

*The second bar stops at 38, level with the first. A third, 60.*

It got thirty-eight, so reading all of it had done nothing for it. And when the untrained model had a search that laid the right pages in front of it, it got sixty.

## 5 · Known from the front

*A stack of pages and a tower. Then a large Q with three empty places before it.*

How can you read a book and not know what's in it? You can try this on yourself. Which letter comes three places before Q?

**[pause, four seconds]**

*The N appears. The four letters take their places in the alphabet, and a light has to run to them from the A.*

It's N, but I'd guess that you had to run through a piece of the alphabet to get there. You know it perfectly well, only you know it from the front.

*A page of six sentences, and copies of it stream into the tower. The first sentence lights up: 97 of a hundred lamps. Then the others: 53. Citation: Shi et al., December 2026, preprint, a model with 4 billion weights.*

Something like that turned up in another study. In December 2026, researchers fine-tuned small models on short texts, and asked about them. If the answer was in the first sentence of a text, one model got it ninety-seven percent of the time, but if it came any later, only fifty-three.

*A page whose first sentences are given, and the next one writes itself. A block of lamps of its own, 96, with the words "writing on, not answering".*

The rest wasn't lost, though. If they gave it the sentences that came before, and let it write on, the fact turned up ninety-six percent of the time.

*Names of people and things, joined two by two, and every thread becomes a sheet, until sheets fill the frame: "350 times as much". Then four bars: 39, 38, 56, 60.*

So can you teach a model facts by training? You can. The Stanford team had another AI write about how the people and things in those texts are connected, until there was three hundred and fifty times as much to read, and that got it to fifty-six percent.

*The wall, dim, and in front of it the page. A slip with "twenty-one" is laid over "thirty". Then the tower, with "thirty" all over it.*

It's a lot of work, though, to end up just short of a model that can look at the page. And on Monday, the shop decides that thirty days is too generous, and makes it twenty-one. On the page, you change one word. How would you change it in the tower?

**[hold, two seconds]**

## 6 · Show it how

*The wall, 26 white. The door sign comes forward, still red: "Dear valued customer,". An empty place on the strip, with a question mark.*

Which leaves twenty-four. For the question about Sunday, the page is lying there now, and we still get "Dear valued customer". So what would you put on the strip this time?

**[pause, two seconds]**

*Three short, friendly answers, large, then on the strip. The second wave: 15 more turn white. Counter: 41 of 50.*

Three examples of an answer that the shop would've liked, short and friendly. That repairs fifteen more, so it could do this all along. It's just that nobody had told it what they wanted. If that keeps working, the shop is done.

*More and more examples on the strip, and the door sign still turns from white to red and back. Then a few hundred of them stream into the tower.*

But say it still slips back into its old ways, however many examples it reads before every customer. Then it may be worth putting a few hundred of them into the weights, and that's what fine-tuning is good at.

*Ten small towers, one for each tone. Then a bar, 96, and on the other side of a line, another, 11. Citation: Zhao et al. 2025, Gemini 1.5 Pro.*

In 2025, researchers at Google and Berkeley made ten versions of one model, one for each tone of voice, among them formal, sarcastic and melancholic. Another AI could match the answers to the right tone ninety-six percent of the time. When they trained the same model on articles about recent events, it got eleven percent of the questions right.

*A sign over the line: "two different tests". An article is folded into questions with answers. Then two ranges: with a search, 65 to 75, trained on questions and answers, 81 to 88. Citation: Yang et al. 2026, three small models, multiple choice. At the end, the thick handbook beside the tower.*

Those were two different tests, and the same paper found that facts stick much better if you turn them into questions and answers first. In one study, on a multiple-choice test, that even beat a search. So it can be done, but not by handing over the handbook.

## 7 · The blue shoes

*The wall steps back but for nine red cards, and the blue shoe comes forward.*

And now for the last nine, with the blue shoes among them. It has the handbook and the examples, and it still brings the wrong order. We've run out of things to show it, so what else could we find out?

**[pause, two and a half seconds]**

*Ten walls of drawers at once. Seven turn red, three white. One of the three from nearby: children's shoes, March, the right pair. Tag: illustration.*

We can ask it ten times. In seven of them, it goes wrong again, but in three, it looks under children's shoes, then under March, and finds the right pair. So it can do this, only not reliably.

*The wall. Three of the white cards flicker. Then five small dots on every card, one for each try, and they aren't all alike.*

Which also means that some of our white cards may have been luck. So really, you'd ask every question several times, before and after.

*Old orders run through a gate of light, and each gets a tick or a cross.*

The shop also has thousands of old cases, where by now everybody knows which order it was. So we have something that works now and then, and a way of checking it without a person. What does that remind you of?

**[pause, two seconds]**

*The tree of 5.4. Balls climb it, and its golden path swells. Then drawers fall into place inside a dashed frame: "practice world".*

It's what we needed to make twenty-two out of three, five and seven. You let it try, you check, and you reinforce whatever worked. This is the one failure of the three that might be worth a practice world, and as we saw last time, building it is most of the work.

*"The latest order": the same drawer opens again and again, and each time there's a tick. The mother's message fades.*

If nearly all of those old cases happen to be about the customer's latest order, for example, then it'll learn to take the latest order, and never read a word she wrote.

*The ten walls of drawers, all red. Then a small tower grows, and the job is split in three: "Whose shoes?", "Bought when?", "Which pair?"*

And if it hadn't found her shoes even once, there'd be nothing to reinforce. Then you'd try a stronger model, or split the job into easier steps.

## 8 · One at best

*The whole wall once more, in one movement, with music, before anyone speaks: fifty red, the page, 26, the examples, 15, ten tries. Of the nine, five glow in gold, with threads into the tower. Four stay dark. Then the three large cards again, under the plan. The camera goes from one to the next, and each gets its verdict. The refund alone glows. "One at best".*

So let's go back to that meeting, and to the plan of training it on their documents. The refund it might have learned, with a lot of work, and then only until Monday. The handbook can't teach it to be brief, because that's not how handbooks are written. And it doesn't say anything about a mother and a pair of blue shoes. So of the three, it would have repaired one at best.

*Four other walls, with other proportions. Then ours again, and three white cards turn back to red.*

I made up those numbers, of course, and yours will be different. And the three rounds are my own way of sorting them, not a tested recipe. A real search will sometimes bring the wrong page, too, so a few of the twenty-six will come back.

*Everything is lifted off the strip and the wall is red. Then one thing at a time: the page, the examples, ten tries. The last sheet is lifted off again.*

But you'll know which of them to look at, because you changed one thing at a time, and began with what you can take back.

## 9 · The strip

*The city of rings. The ninth district lights up.*

That clears the ninth district on our map.

*The strip runs under everything: words on it, the hand stamping 1743754, the cinema sign turning from 24:25 to 00:25, a marzipan cake and the note "Mia can't have nuts". Then the tower, dim, while the strip shines.*

We came in with a model that can only write the next word. Since then, a hand has done its sums, it has repaired a cinema sign, and it has nearly served marzipan to Mia. And in nearly all of that, nobody touched the tower. What changed was what it had in front of it.

*A street of houses at night. They go dark, each in a single blink, all but one, and the camera goes to it.*

Only with the little house was training the whole point, and we got more than we'd asked for.

*The shop at night. Page after page on the strip, all read in one flash. Then the answer: "Yes, from ten to four. See you then!", word by word.*

There's one thing in this shop that we haven't looked at. For that short answer about Sunday, the assistant had page after page to read, and it was through them in a moment. Then it writes eight words, and you can watch them come in, one after another. It's the same model, on the same chip. So why is it so quick to read, and so slow to write?

**[The cursor blinks. End card: "Next: Reading Is Fast, Writing Is Slow".]**

---

## For the video description

- **Look back:** in 9.3, what does the search bring back if there's no right page? And in 5.4, what happened when the golden strand was missing from the start?
- **Pause and check:** an assistant answers in English although the customers write in Spanish. What would you lay on the strip first, and what would you learn from it? (One sentence that asks for the customer's language, or an example. If that repairs it, it could do it all along. If it answers in Spanish but badly, no sheet will help, and you need another model.)
- **Try it:** take something you'd like a model to do, collect thirty answers that went wrong, and read them all before you change anything. Ask the same questions again without changing anything, several times each, so you know how many come right by luck. Then ask with the right information in front of it, and then with three good examples, again several times each. Count after every step.
- **Where the reading comes from:** Hamel Husain and Shreya Shankar, who teach people to test such systems, recommend looking through at least thirty conversations yourself before anything else, then sorting and counting the failures. Asking again with the right page and with examples is our way of making that visible. It isn't a published test.
- **If the handbook is short:** you may not need a search at all. Anthropic suggested in September 2024 putting everything in, up to about 500 pages. An Anthropic model helps make this series, so take that as one maker's advice, and remember 9.4: a long strip has its price. OpenAI's guide also starts with the prompt, and says that this "may be all you need".
- **How we chose the evidence:** we looked for a study that compares no training, plain training, training on rewritten texts and searching, all with one model and the same questions. That's Yang et al. (Stanford, 2024): 39.5, 38.2, 56.2 and 60.4 percent, with four answers to choose from. The rewriting was done by GPT-4 and turned 1.3 million tokens into 455 million. The new texts are about how the things in the originals are connected. Rewording alone helped much less. With both, training on the rewritten texts and searching, it was 62.6, the best of all. The search nearly always found the right text (99.6 percent), which is kinder than real life.
- **Other studies, for and against:** Ovadia et al. (Microsoft, 2023) asked three small models about events after their training. Mistral 7B went from 48 percent to 50 with plain training, 59 with ten rewordings, and 88 with a search. For Llama 2 it was 35, 22, 39 and 59, for Orca 2 46, 51, 57 and 88. On older school subjects, searching beat plain training in 28 of 30 comparisons. A study from Irvine (January 2026) points the other way: three small models trained on questions with answers, and tested on other questions about the same events, got 81 to 88 percent, and the untrained ones with a search 65 to 75. But there, the trained models only had to pick one of four answers, with a part added for just that, so part of what they learned may be the exam. Meta trained a small model on a trillion generated tokens about Wikipedia in 2025, and it answered factual questions better than some models fifty times its size. So facts can be trained in. It takes far more than handing over the documents.
- **Fine print on the first sentence:** Shi et al. is a preprint from 1 December 2026. The 97 and 53 percent are for Qwen3-4B on short Wikipedia texts, trained with the best earlier method, not the plain one, and asked questions. The 96 percent is something else: the model was given the sentences that came before, even in mixed order, and went on writing the text. So it shows that the fact is in there, not that the model can answer. With sentences from another document instead of its own, it still got 46 percent in the same test. Three other small models show the same drop, by 20 to 30 points on these texts. The alphabet is our comparison, not theirs.
- **Fine print on the ten tones:** Zhao et al., Gemini 1.5 Pro, ten separately trained versions, 500 to 700 short conversations for each tone, with LoRA. The judge was another Gemini model, and with ten tones, guessing would give one in ten. The 11 percent are from a different test, open questions about 259 Wikipedia articles, so the two numbers can't be compared as marks. The authors themselves argue that style against facts is the wrong line to draw: the form of the training texts, their number and the kind of test explain much of the gap. Trained on questions with answers, the same model learned a small set of facts far better than from articles.
- **More reasons to train:** a small model that has learned your manner can be cheaper and faster than a large one with a long prompt. And with 5.3's small files, you can take a manner off again.
- **Can you train the model you're using?** That depends on the maker, and it changes. OpenAI closed its self-service for fine-tuning on 15 December 2026. Models that were fine-tuned there before go on working until their base model is switched off. With a model whose weights you can download, you can always do it yourself.
- **What we left out:** some of an assistant's failures are about a strip that has grown too long (9.4), or a search that finds the wrong page (9.3). Neither goes away with a different model alone.
- **Who made this:** an Anthropic model helps make this series.
- **Read a page:** page 7 of Yang et al., with the curve that climbs as more and more is written about the same texts.
- **Papers and sources:** Yang et al. 2024, *Synthetic Continued Pretraining*, [arXiv:2409.07431](https://arxiv.org/abs/2409.07431) · Shi et al. 2026, *Lost After the First Sentence*, [arXiv:2612.00901](https://arxiv.org/abs/2612.00901) · Zhao et al. 2025, *From Style to Facts*, [arXiv:2503.05919](https://arxiv.org/abs/2503.05919) · Ovadia et al. 2023, *Fine-Tuning or Retrieval?*, [arXiv:2312.05934](https://arxiv.org/abs/2312.05934) · Yang et al. 2026, *Fine-Tuning vs. RAG for Multi-Hop Question Answering with Novel Knowledge*, [arXiv:2601.07054](https://arxiv.org/abs/2601.07054) · Lin et al. 2025, *Learning Facts at Scale with Active Reading*, [arXiv:2508.09494](https://arxiv.org/abs/2508.09494) · Husain & Shankar, [*Why is error analysis so important?*](https://hamel.dev/blog/posts/evals-faq/why-is-error-analysis-so-important-in-llm-evals-and-how-is-it-performed.html) · Anthropic 2024, [*Contextual Retrieval*](https://www.anthropic.com/engineering/contextual-retrieval) · OpenAI, [*Model optimization*](https://developers.openai.com/api/docs/guides/model-optimization) and [*Deprecations*](https://developers.openai.com/api/docs/deprecations)

## Notes on the recording

- Voice: Voxtral, one take, checked with the careful recogniser. Five paragraphs were shortened or reworded and spoken again before any picture was made.
- Words to listen to: "Dear valued customer" (a little stiff, no parody), "Berkeley", "marzipan", "Mia" (MEE-a), "Q" and "N" as clear single letters.
- "Which letter comes three places before Q?" is a real question. It keeps its four seconds.
