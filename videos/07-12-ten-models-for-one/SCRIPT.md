# 7.12 · After Pretraining: What Labs Do Today

- **Second version, after the audit.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- **As of December 2026.** No model was trained or run by us. The sheet of cloth is our picture of a model's skills, invented from its first frame to its last, and carries the tag "illustration". Every score comes from a report or paper named on screen, and the shares in sections 2, 5 and 6 are checked by [`experiments/shares.py`](experiments/shares.py). Sources in [`FACTS.md`](FACTS.md).

**The thread.** In 2026, a lab trains more than ten experts so that they can all teach one more model. Why ten models on the way to one? Because lessons get in each other's way: teach three in a row, and one of them ends up with little more than half of what an expert gets, most of it never learned. The remedies of 2022 to 2026 are answers to that one trouble, and the ten experts are the newest. Then the viewer learns that they may not even be better, and that part of the reason has to do with the people who do the training.

**Objects that run through the video**

- **The sheet**, silver cloth as wide as the frame, seen at a slant, one shaded image. Its height is how good the model is at that kind of question. A hand of light pulls it up in one place, and folds run through all the rest. In sections 3, 4 and 5, every recipe is something done to this same sheet.
- **The row of lessons**, small glowing stations on a rail, each one an object the viewer knows: the lit page (examples, 5.2), the judge (6.1), the balance (DPO, 6.5), the calculator with its lamp (checker, 5.4), the passenger seat (a teacher, 7.10).
- **The shot to remember** (section 6): a ring of ten sheets hangs in the dark, each pulled up in a single, different peak. A flat eleventh lies in the middle. Pages rise from it, each flies to the sheet whose peak belongs to it, and comes back marked. With every page the flat sheet lifts a little, in ten places at once, until it's a whole mountain range, and the ten around it go out.
- White bars: scores. Gold: the surprise. Red: what was learned and lost again; a dashed outline: what was never learned. Blue only for the tower's river, in the last section.

---

## 1 · Ten for one

*A ring of towers in the dark, eleven of them. Ten light up one after another, each with a sign of its own above the roof: a sum, a program, a speech bubble, a magnifying glass. The eleventh, in the middle, stays dim. Citation: DeepSeek-V4, 2026.*

In 2026, DeepSeek finished a new model in a rather odd way, which we've already met in passing. It trained more than ten experts, one for maths, say, and another for writing programs, and each of them practised its own subject.

*The ten turn towards the middle one, which lights up. Then the ten step back into the dark, and the one in the middle comes forward.*

Then it trained one more, which learned from all the others, and that's the kind you can download.

*The stations of the last three parts slide past under the towers, large: page, judge, balance, calculator, passenger seat.*

By now, you know how each of those steps works. What puzzles me is why anybody would want ten models on the way to one. Couldn't you take a single model, and teach it maths, and then programming, and then whatever comes next?

*The ten towers push together into one, and the title writes itself beside it.*

## 2 · Three lessons in a row

*One tower on a rail. Three stations ahead of it: a list with ticks, a sum, a program with a bug. Citation: Ma et al. 2026, Xiaomi and Peking University.*

A group from Xiaomi and Peking University tried that, too. They took a model that had already seen plenty of good examples, and gave it three more lessons, all of them by trying and being scored. First it learned to follow instructions to the letter, then it practised maths, and then repairing programs.

*Above the rail, three copies of the tower branch off, each stopping at a single station. Three white columns grow behind them, to a dashed line labelled "expert".*

To have something to compare it with, they also gave each of those lessons to a separate copy that practised nothing else, and I'll call those the experts. So if one model takes all three in a row, which lesson do you think will suffer the most?

**[pause, three seconds]**

*The columns for the one model grow beside the dashed lines. The first almost reaches it: 98. The third: 78. The middle one last, in gold: 57. Beneath: "share of the expert's gain".*

I'd have said the first one, because it has had the longest time to fade. But that one kept ninety-eight percent of what its expert had gained. Repairing programs, which came last, got seventy-eight, and the maths in the middle ended up with only fifty-seven.

*The maths column alone, large, beside the expert's. The gap between them splits in two: a tall dashed piece that was never filled, and a thin red one that broke off during the third lesson. Two short lines from the paper's Figure 2, for the maths lesson only: the row starts lower and ends lower.*

You might think that the maths was forgotten during the third lesson, and a little of it was. But most of that gap was there before the third lesson had even begun. The model came to the maths a little worse than it had been at the start, and then it also learned less than the expert did.

*The caveat as three small tiles: "one model", "one order", "about 4 points".*

Now this is one model and one order, and the gap is about four points on sixty exam problems, so I wouldn't bet that the middle one always loses. But it does look as if the lessons get in each other's way. How can one lesson spoil another?

## 3 · One sheet

*The frame fills with the silver sheet, seen at a slant, gently rolling. Lights in the valleys: "maths", "programs", "a poem", "manners". Tag from the first frame: illustration.*

Here's how I picture it. Think of a landscape in which every place is a kind of question, and the height says how good the model is at it. But it isn't solid ground, it's one sheet of cloth, because the same numbers inside the model write all of its answers.

*A hand of light pulls the sheet up over "maths". Folds race outwards. "Programs" rises a little, "a poem" sinks.*

So if you pull it up over maths, everything else moves along, and some of it goes up, and some of it goes down. The next lesson has to start from wherever the last one left the cloth, and it has to pull against all those folds.

*The hand now pulls at "programs"; the maths peak sags. Then back again, twice, faster, like a see-saw. The word appears: "see-saw", MiMo-V2-Flash report, 2026.*

Some of the people who build these models call it the see-saw. You push one skill up, and another one comes down.

## 4 · The same remedy, twice

*The rail returns with three stations, 2022: page, judge, the loop. Citation: Ouyang et al. A white column for the reading test shrinks from 64 to 44.*

This trouble is as old as the recipe. You may remember InstructGPT from 2022, which went from examples to a judge to the loop. One version of it gave answers that people liked much better, and lost about a third of its score on a reading test. The remedy was to let it go on practising with ordinary text all the while.

*Four years rush by along the rail. June 2026, Microsoft, MAI-Thinking-1: a sheet with fine high peaks, and a hand that smooths one last corner, "safety and style".*

Now jump to 2026, when Microsoft has a new model that's almost finished. In the very last stage, it mostly works on being safe, and on its style. What do you think they had to leave in?

**[pause, two seconds]**

*Among many speech bubbles on the pile, a few sums glow. The peaks hold. Without them, a ghost of the sheet sags slowly. The quotation, word for word.*

A small share of maths and programming, because otherwise, they write, its reasoning "degrades slowly over the climb". That's four years later, and it's still the same trouble, with the same remedy.

*The rail between 2022 and 2026. Tülu 3 (2024) and R1 (2025) slide past as two rows of stations, without being named: page, balance, calculator; page, calculator, page, calculator with judge.*

In between, the row of lessons only got longer.

*2026, GLM-5: page, calculator, tools, judge. At the end the tower stops, and two paler copies of itself step out of the earlier stations and take the passenger seat. Its sagging sheet lifts again.*

So early in 2026, when a model called GLM-5 had gone through three kinds of practice, one after another, its makers added one more step. At the very end, it was put beside its own earlier selves, and they marked its pages, to bring back what it had lost on the way.

## 5 · All at once

*The sheet again. Now many small hands of light pull in many places at the same moment.*

But why should the lessons come in a row at all? You could shuffle them, so that you're pulling everywhere at the same time.

*Two lines for Olmo 3's chat score, drawn as directions only: one sinks, "instructions only", one holds, "mixed". Citation: Olmo 3, Figure 20.*

That works rather well. The makers of Olmo 3 found that if their small model practised nothing but following instructions, it got worse at ordinary conversation, and in a mixture it didn't. And in the experiment with the three lessons, mixing them brought eighty-eight percent of what the experts had gained, on average, while the row got to seventy-eight.

*More and more hands appear, and each grows fainter, until the sheet hardly moves under any of them. Citation: Nemotron 3 Ultra, section 3.3.*

But Nvidia describes what happens as you go on adding subjects. Every subject gets only a few pages in each round, so its pull becomes weaker, and it gets harder and harder to keep them all in balance. So they did mix, and then they added something else.

## 6 · Ten sheets

*The shot to remember begins. The one sheet moves back and becomes ten, in a ring. Each gets a single hand, and a single peak, higher than any before. Around it, each sheet crumples as it likes.*

And that's what the ten experts are for. You take ten copies of the sheet, and pull each of them up in just one place, as high as it'll go. If the maths expert forgets how to write a poem on the way, it doesn't matter, because nobody will ever ask it for one.

*A flat sheet in the middle. Pages rise from it and fly to the ring, a sum to the maths peak, a program to its own, and return with marks on every word.*

And then there's one more sheet, the student. It writes its own pages, with a teacher in the passenger seat, but now the seat keeps changing hands. A page about maths goes to the maths expert, and a program goes to the programmer.

**[pause, four seconds, music]**

*The flat sheet lifts in ten places at once and becomes a range, its peaks a little below the ring's and one of them far below. The ring goes dark.*

But isn't that one sheet with ten hands again? It is, only now each hand says something about every single word, where a checker gives one mark for a whole page. So a few pages go a long way.

*White columns: row 78, mixture 88, merged 94. Under them: "measured by the inventors of the merging".*

In the experiment with the three lessons, that brought ninety-four percent, against eighty-eight for the mixture. But those numbers come from the team that came up with this way of merging.

*Two peaks of the ring come back, and beside each the student's. White columns: "repairing programs" 88, "a very hard exam" 17. Citation: Nemotron 3 Ultra, Table 5.*

Not everything comes across, though, and Nvidia has published how much did. When it came to repairing programs, its student picked up eighty-eight percent of the teacher's lead. But on a very hard exam with questions from all sorts of subjects, it was only seventeen. Can you think of a reason?

**[pause, three seconds]**

*The kart of 7.10, on a wide road at night. A side road, brightly lit, turns off. The student drives past it, the teacher's red pen hangs idle over the empty road.*

Nvidia's own guess is this. A teacher in the passenger seat can only mark what you write, and this one had learned from a great many worked solutions that its student had never seen. If the student never sets out on such a road by itself, there's hardly anything to mark. They even showed it a few pages of that kind beforehand, and on this exam, it hardly helped.

## 7 · Ten teams

*A pair of scales of light: on one side a ring of small sheets, on the other a single one with five hands. They hang level. Then the bars for computing time: 100 and 58. Citation: Wang et al. 2026, Samsung Research.*

So are ten experts the better way? Also in 2026, a group at Samsung taught a small model five subjects, and there, the lessons hardly got in each other's way. Mixing them did just as well as training experts and merging them, with fifty-eight percent of the computing time. So the small tests disagree, and I haven't found one in public that compares the two at the size of the big labs' own models.

*The ring of ten sheets. At the foot of each, little lights: people at desks. One sheet tears and goes dark; only its own people start again, and the other nine go on.*

But there's another reason in these reports, and I hadn't expected it. A model like this is made by many teams. If they all share one run, and the maths goes wrong, everybody goes back to the start. With separate experts, only the maths team has to start over.

*The quotation, word for word: "To enable parallel development, we train three domain-specific specialist models". Citation: Microsoft AI 2026, section 3.*

The group at Xiaomi says so, and Microsoft gives working in parallel as its reason for training three of them. So some of what's inside a model like this may be there because of how people like to work.

## 8 · What isn't printed

*The ring of ten for Nemotron 3 Ultra, with its teachers' names. One lights up: "chat", with the judge of 6.1 beside it.*

You'll still hear that chatbots are made with RLHF, by learning from people's choices. In Nvidia's recipe, that's now the main job of one teacher out of more than ten, and a small part of another's.

*Three closed boxes of dark steel, in alphabetical order, same size, same light: Anthropic, Google, OpenAI. As each is named, a slip of paper slides out with its sentence and its date, one each. In small letters: "this video was made with the help of an Anthropic model".*

But that's a lab that prints its recipe. For some of the best-known chatbots, we only have what their makers choose to say. In its newest report, Anthropic writes of "substantial post-training and fine-tuning", towards the values in a document that it calls a constitution. Google names examples, reinforcement learning, and people's preferences. And OpenAI says that its reasoning models "are trained to reason through reinforcement learning".

*Behind the front slips of OpenAI and Anthropic, an older one shows: "GPT-4.5, 2025" and "Opus 4.6, February 2026", both with "RLHF".*

Both OpenAI and Anthropic named more of their methods in earlier reports, and learning from people's choices was among them.

*The three boxes stay shut. In front of them, the stations lie in a loose heap, in no order.*

But none of the three says there in what order things come, or how much there is of each. So if somebody tells you exactly how one of these is made, it's worth asking where they read it.

## 9 · Under the cloth

*Back to the ring of eleven towers from the start. Ten go out, one stays.*

So why would you train ten models to end up with one? Because lessons get in each other's way, and because ten teams can work side by side. Whether it's also the best way, nobody has settled yet.

*The city of rings. The seventh district fills with light, and the camera rises until the whole city is in the frame.*

That clears the seventh district on our map. We came in with a model that did better when it was allowed to write first, and we've seen it practise with a checker, with judges and with teachers.

*The silver sheet once more, tag "illustration". The camera goes up to it, and a hand takes hold of its edge. Under it there's only darkness, and the blue glimmer of a river.*

But all this time, we've only looked at the answers that come out. That sheet of cloth was my own invention, and I can't tell you what a skill looks like in there.

*The cloth is pulled away. A dark tower, with the river inside. At its foot lies a strip of tiles, moves like "D3 C5 F6". An empty square glimmers in the river, with a question mark. End card: "Next: Concepts as Directions".*

So let's open it up. We'll begin with a small model that has never read anything but lists of moves from a board game. Nobody told it that there was a board, so does it have one in there all the same?

---

## For the video description

- **Look back:** in 6.4, how did one version of InstructGPT lose a third of its reading score without the raters noticing? And in 7.10, why does a teacher in the passenger seat have nothing to say about a road you never take?
- **Pause and check:** a model scores 50 before its lessons, and an expert gets to 60. In a row with other lessons, it only gets to 56. What share of the expert's gain is that? (Six out of ten, so 60 percent.)
- **Try it:** take the report of any open model, find its section on post-training, and draw its recipe as a row of stations. Which ones can you name? Which question about it doesn't the report answer?
- **How this will age:** checked on 26 December 2026. The recipes of 2022 to 2025 won't change, the ones of 2026 will be replaced. Three things to check in a year: do most new open reports still merge experts? Has a lab published a test of mixing against merging on one of its large models? Has any of the three closed labs printed an order?
- **Fine print on the three lessons:** Ma et al., Table 2, a model with 30 billion parameters (Qwen3-30B-A3B). The shares are the paper's own measure: 0 is the model before the three lessons, 100 the expert. Maths is the average of two exams of 30 problems, each tried 32 times: 50.0 before, 59.2 for the expert, 55.2 after three lessons in a row, 58.4 after merging. The paper reports one order only, instructions, maths, programs, and gives no margins of error, so we can't say how much is luck or whether the middle always suffers. It comes from the team that proposes the merging. The two exams disagree: 33 percent of the expert's gain on one, 81 on the other. The curves in its Figure 2 wobble by a point or two. Read off that figure, the row began its maths lesson at about 48 and ended it near 56, where the expert ended near 58.6; after the third lesson it was at about 55. The authors themselves speak of maths that "degrades" during the third lesson.
- **Fine print on the sheet:** it's an invention that shows one thing, that all skills share the same numbers. A real model has far more room than a cloth has. In the study by Samsung, practising one subject often *helped* with another, and maths, programming and science helped each other.
- **Fine print on the remedies:** InstructGPT lost 64.3 → 43.7 on SQuAD 2.0 in the version without ordinary text, and got 59.9 with it. The mixture is only part of why Microsoft's model held on to its maths; the authors also name longer texts in training. They don't print numbers for it.
- **Fine print on the rows:** they're simplified. Tülu 3's second stage is DPO, on pairs that were judged by another model instead of people. R1 is the released model, not R1-Zero. They're the two rows on screen between 2022 and 2026. GLM-5's three kinds of practice are for reasoning, for work with tools and for general use, and each is itself a mixture. Its report gives no figure for how much its earlier selves brought back.
- **Fine print on Olmo 3:** the chat score is AlpacaEval, marked by a model. The mixture included such a judge as well, which is how the authors explain it. Figure 20, a model with 7 billion parameters. In the large one, with 32 billion, the same score did fall by about five points during longer mixed practice (p. 38).
- **Fine print on Nvidia's numbers:** SWE-bench Verified, 65.8 → 71.7, teacher 72.5. Humanity's Last Exam without tools, 25.6 → 26.7, teacher 32.1. Before the merging, the student had been through a mixture of all kinds of practice, and then studied a small number of pages from the teachers' training data. On two agent tests that warm-up helped a lot, on the hard exam it gave 26.7 instead of 26.3. On two of eleven tests the student ended up ahead of its teacher. Differences between student and teacher are small numbers, so the shares jump around. The makers' own measurements.
- **Not every lab uses the passenger seat for this.** Microsoft lets one model study its three experts' best pages, and then practise a little more. DeepSeek, Kimi, Nvidia and Xiaomi merge on the student's own pages. In 7.10, studying the experts' best pages did as well as the passenger seat for far less computing; in the experiment with the three lessons, it got 82 percent against 94. DeepSeek's report doesn't say how its student compares with its experts.
- **Fine print on Samsung:** a model with 4 billion parameters. Average over nine tests: 61.2 when mixed, 61.6 with experts and a student in the passenger seat. 10,051 GPU-hours against 17,230. With the same time for both, mixing came out about four points ahead.
- **Fine print on the closed labs:** we quote the sections on training in the GPT-6 Astra system card (September 2026), the Gemini 4 Argon model card (October 2026), and the system card for Claude Opus 5.6 (December 2026). The earlier reports are the GPT-4.5 system card (February 2025), which names supervised fine-tuning and RLHF, and the one for Claude Opus 4.6 (February 2026), which names RLHF and learning from AI feedback. The section on training in the Opus 5.6 card names the values in Claude's constitution as the goal; elsewhere the card mentions reinforcement learning, and people who choose between answers. OpenAI and Google mention more about safety training. Other posts by these companies may say more than these documents. You'll find estimates of how the computing time is split between pretraining and what follows; they come from outside and contradict each other, so we left them out.
- **Who made this:** this video was made with the help of an AI model by Anthropic, one of the three closed labs. We've tried to put all of them in the same light.
- **Read a page:** page 27 of the Nemotron 3 Ultra report, where every column of Table 5 is a stage, and you can follow a skill from left to right.
- **Papers and reports:** Ma et al. 2026, *MOPD*, [arXiv:2606.30406](https://arxiv.org/abs/2606.30406) · DeepSeek-AI 2026, *DeepSeek-V4*, [arXiv:2606.19348](https://arxiv.org/abs/2606.19348) · Xiaomi 2026, *MiMo-V2-Flash*, [arXiv:2601.02780](https://arxiv.org/abs/2601.02780) · Ouyang et al. 2022, *InstructGPT*, [arXiv:2203.02155](https://arxiv.org/abs/2203.02155) · Microsoft AI 2026, [*MAI-Thinking-1*](https://microsoft.ai/wp-content/uploads/2026/06/main_20260602_2.pdf) · Lambert et al. 2024, *Tülu 3*, [arXiv:2411.15124](https://arxiv.org/abs/2411.15124) · DeepSeek-AI 2025, *DeepSeek-R1*, [arXiv:2501.12948](https://arxiv.org/abs/2501.12948) · Olmo Team 2025, *Olmo 3*, [arXiv:2512.13961](https://arxiv.org/abs/2512.13961) · GLM-5 Team 2026, *GLM-5*, [arXiv:2602.15763](https://arxiv.org/abs/2602.15763) · NVIDIA 2026, *Nemotron 3 Ultra*, [arXiv:2606.15007](https://arxiv.org/abs/2606.15007) · Kimi Team 2026, *Kimi K3*, [arXiv:2607.24653](https://arxiv.org/abs/2607.24653) · Wang et al. 2026, *To Mix or To Merge*, [arXiv:2602.12566](https://arxiv.org/abs/2602.12566) · OpenAI 2026, [*GPT-6 Astra System Card*](https://deploymentsafety.openai.com/gpt-6-astra) and [*GPT-4.5 System Card*](https://openai.com/index/gpt-4-5-system-card) (2025) · Google DeepMind 2026, [*Gemini 4 Argon Model Card*](https://deepmind.google/models/model-cards/gemini-4-argon/) · Anthropic 2026, [*System Card: Claude Opus 4.6*](https://www-cdn.anthropic.com/0dd865075ad3132672ee0ab40b05a53f14cf5288.pdf) and [*Claude Opus 5.6 and Sonnet 5.6*](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card)

## Notes for the recording

- Words to listen to: "DeepSeek", "Xiaomi" (shao-mee), "Peking", "InstructGPT", "GLM-5", "Olmo", "Nvidia", "RLHF", "Samsung", "Anthropic".
