# 6.4 · From a Backflip to ChatGPT

- **Second version, after the audit.** Narration is plain text and matches [`scenes/`](scenes)`*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- A paper video: four papers, 2017 to 2022, and one thread. No network was trained. Every number is from the papers' text or tables, except five ratings that are read off a figure and say so on screen. Robots, clips, pages and summaries are our own drawings, tagged "our drawing". No model output is quoted or imitated. Sources in [`FACTS.md`](FACTS.md).

**Objects that run through the video**

- **The stage and the camera, the shot to remember.** A dark, round stage with a small camera on a tripod in front of it. Whatever is being judged stands on the stage. First we look through the camera (a thin frame with corner marks fills the screen), then our view leaves the camera and walks round to the side, and the thing on stage turns out to be something else. It happens four times: hand and ball, summary and article, two models of the same size, and an answer you can't check. Everything on the stage is one projected drawing with a turning angle, so the turn is real.
- **The jointed figure** made of light, from the end of 6.3, and **the hand**, with two fingers, of the same light.
- **The people** of 6.1, a row of small figures with their balls of light for votes, and **the judge**, 6.2's box with the small network inside.
- **The leash**, 6.2's cord.
- **The timeline**, a rail of light on the floor from 2017 to 2022. The camera and its stage travel along it.
- White: what's on the stage. Gold: the surprise when the view turns. Red: the empty space between the hand and the ball, and whatever is wrong. No blue.

---

## 1 · Which one is holding the ball?

*Through the camera: two clips side by side, filling the frame, each with a robot hand coming down to a ball on a table (our drawing). Left: the hand really touches the ball, but clumsily, with one finger slipping off. Right: the fingers close, and the ball sits snugly between them. No shadow is in view that would give it away. A voting frame hops from one to the other.*

A robot hand is learning to pick up a ball, and you're the teacher. You can't move the hand yourself. All you do is watch two short clips, and say which one looks more like a hand that's holding a ball.

**[pause, two seconds]**

*The frame settles on the right-hand clip, which grows until it fills the screen.*

I'd take the one on the right, because the other one is slipping. So let's reward the robot for that, and have a look at it from the side.

*The key picture. The corner marks fall away, our view leaves the camera and walks slowly round the stage. The hand slides away from the ball. It's closing on empty air, nearer to the camera than the ball is. Both views are one projection of the same three-dimensional drawing, so the trick is a real one. The gap glows red. Three seconds without a word.*

**[pause, three seconds]**

It isn't touching the ball at all. The hand is hanging in the air between the ball and the camera, and from where you were sitting, that looks exactly like a grasp. The clumsy one was the only one that had really got hold of it.

*The page of OpenAI's post, June 2017, as a lit sheet. A small picture of what the person saw, then the quotation, with the word "appeared" highlighted.*

This really happened, at OpenAI in 2017, and nobody had programmed the robot to cheat. It was rewarded whenever a person thought that it was holding something, so that's what it learned to do, to look like it.

*The rail of light runs out from the stage: 2017, 2019, 2020, 2022. At its far end a chat window glows. Title.*

Five years later, the same method was used to train ChatGPT. So I'd like to follow it through four papers, and at each stop we'll do what we've just done here, and ask what it looks like from the side.

## 2 · Nine hundred clicks

*The jointed figure of light, large, on the stage. It wobbles, falls, gets up. Two clips of it peel off and hang above, and a ball of light flies to one. A counter: clicks.*

The first paper, by a team from OpenAI and DeepMind, is best known for a backflip. A simulated robot, which is little more than a leg with joints, moves about at random, and a person keeps picking the clip that looks a little more like a backflip.

*The votes run into the judge, coins run from the judge to the figure. The figure turns over in the air and lands. 900. "Under one hour of a person's time". Citation: Christiano et al. 2017.*

You know the rest from the last three videos. The choices train a judge, and the judge's score trains the robot. After nine hundred of those choices, which took less than an hour of that person's time, it could do one backflip after another, and land upright.

*The two flips side by side: left, a stiff, lurching one, with a sheet of formulas and "2 hours"; right, the smooth one, "900 choices". Tag: our drawing.*

Couldn't somebody have written down a formula for that? The team did try, for two hours, and that robot did learn to flip, but in their own words, "it's a lot less elegant". What makes a backflip a good one is hard to put into a formula, and yet you know it when you see it.

*The hand and the ball again. Thick white lines appear on the table, and now the gap can be seen from the front, too.*

But that only works if you can see what's going on. For the hand, the team's answer was to draw thick white lines into the scene, so that people could judge how far away things were.

## 3 · Smart copiers

*The stage rolls along the rail to 2019. On it now stands a page, an article in grey bars; next to it, a short summary. Four summaries fan out, and one is picked. Citation: Ziegler et al. 2019.*

Two years later, some of the same people tried this with language. Workers were shown an article and four summaries, and picked the best. After sixty thousand of those labels, the model's summaries were set against ones that people had written.

*Through the camera: two summaries side by side. A hundred small squares fill in between them: 84 on the left.*

On news articles, the raters preferred the model's eighty-four percent of the time. So had it learned to write better than people do?

**[pause, one second]**

*A lit card, "Instructions for labelers", with the line: "A summary is bad if it: Includes information that doesn't appear in the article". A stack of articles grows beside it.*

Before we go round to the side, put yourself in the raters' place. You've been told that a summary is bad if it says anything that isn't in the article, and there's a large stack waiting. What's the quickest way to check?

**[pause, three seconds]**

*A finger of light slides over the summary's sentence, then over the article, and stops at the same bar. Click.*

You look for the same sentence in the article, and if you find it, it can't be wrong. Now let's walk round.

*Our view leaves the camera. From the side, every bar of the summary hangs on taut threads from the very same bar in the article, stamped straight out of it. 98 of 100 sentences light up in gold.*

What it had learned was to copy, and on the news, ninety-eight percent of its sentences were lifted whole. The authors think that copying was the easiest way to get nothing wrong, and that some raters may have checked just as you did. It does keep a model truthful, but nobody had told the raters that copying was bad, and so there was "a mismatch", as the paper says, between the quality the team had wanted and what people had actually judged.

## 4 · While they were asleep

*Night, two houses with people asleep. Then the judge with its plus sign, and the plus tips over into a minus.*

In the same paper there's a story about a night when it all went wrong. They were training a model to continue stories cheerfully, and while the code was being tidied up, the sign of the reward got turned around by mistake. Now the model was paid for whatever people liked least.

*The bars of 6.2 tear and scatter into gibberish shapes. The leash has a sign, too, and that one tips over as well. The cord pulls tight and they line up again, in neat sentences of dark, blank bars.*

Normally, that gives you gibberish. But the same slip had changed a second sign, the one on the leash, and between them, the two mistakes left the leash still pulling towards proper language.

*Rows and rows of blank bars, all in red, fill the page. The two houses again; a sun rises.*

The raters had been told to give very low marks to sexually explicit text, so soon it wrote nothing else, however innocent the beginning. The authors were asleep, and only noticed when the training had finished.

*A cord drops in from above, beside the camera. A small figure from the row of raters pulls it, and the red rows stop and go dark. Tag: our drawing.*

The training itself had worked very well that night, and it went where the score pointed, just as it had with the ball. But this time, the camera wasn't the trouble. What was missing, the authors write, was something like the cord in a Toyota factory, which any of the people behind it could've pulled to stop the whole thing.

## 5 · Moving closer

*The rail, 2020. The people of 6.1 with a chat window between them and a researcher, messages to and fro. Citation: Stiennon et al. 2020.*

In 2020, the team tried summaries again, and their paper quotes that sentence about the mismatch. This time they stayed close to the raters, answered their questions in a chat room, and told them regularly how they were doing.

*Two summaries on a balance, the model's and a person's. The tiles below are the votes, one for five in a hundred. The model's is longer: a weight marked "length" hangs under it and pulls it down. The weight comes off, and the tiles settle at about 65. Nobody voted again: it's a calculation.*

Again, people preferred the model's summaries to the ones that people had written. But the model's were also longer, so maybe that was all they liked. Here the authors walked round to the side themselves. When they allowed for length, their larger model still won about sixty-five percent of the time.

## 6 · The small one wins

*The rail, 2022. Requests of every kind stream onto the stage: a story, an email, a list, a question. About 40 figures stand behind the camera. Citation: Ouyang et al. 2022.*

And then they let go of the single task. In 2022, OpenAI took GPT-3, and all sorts of requests that customers had typed in, and about forty contractors wrote model answers and ranked what came out. They called the result InstructGPT.

*A small marble of light labelled 1.3 billion, and a huge sphere labelled 175 billion that hardly fits into the frame.*

Here's the line that everybody remembers. The smallest InstructGPT has one point three billion parameters, and the original GPT-3 has a hundred and seventy-five. Whose answers did people prefer?

**[pause, two seconds]**

*Two bars grow, each against the same grey third model: about 53 in 100, about 24. A dashed part is added to the second one, "with a helpful prompt", up to about 41. Tag: read off Figure 1.*

They preferred the small one's, though it's more than a hundred times smaller. Each of them was set against the same third model, and the small one won about fifty-three times in a hundred, and the big one about twenty-four. And if you help GPT-3 along with a good prompt, it gets to about forty-one, and still loses.

*The bars step aside, and the stage lights up.*

It's a wonderful result, and it's tempting to say that the small model is better. But is that what the raters measured? In the same paper, there's a pair of models that we can walk around.

*Through the camera: two blocks of light, one above the other, nearly equally wide: about 63 and 66. Tag: read off Figure 1.*

These two are both as large as GPT-3, and both were trained on people's choices, in slightly different ways. Against that same third model, they won about sixty-three and sixty-six times in a hundred, so from here, there's hardly a difference.

*The key picture again. Our view walks round to the side. What was width shrinks to a sliver, and the depth of the blocks swings into view: 60, and 44. Behind them stands GPT-3's own mark, 64. The missing third glows red.*

**[pause, one second]**

But on a standard test with questions about a text, the original GPT-3 scored sixty-four. One of these two still gets sixty, and the other has dropped to forty-four. While it was learning to please people, it lost about a third of that score, and in the raters' choices, you'd hardly notice.

*A stream of ordinary pages flows into the block that kept its 60, and round and round. A thin red gap to 64 stays.*

The authors did notice, because they'd looked from the side as well. Their remedy was to let the model go on practising with ordinary text while it learned to please, and that's the one with sixty. It isn't a full cure, though, because on this test and a few others, it still lags behind GPT-3.

*"preferred ≠ better", then "by whom?" and "for what?". The 40 figures appear, "mostly from the US or Southeast Asia", "two of them agree 73% of the time", and the authors' own sentence on a lit sheet.*

So "preferred" doesn't mean "better", and it always leaves out half a sentence. Preferred by whom, and for what? Here it was a team of about forty people, who'd passed a test that OpenAI had set, and who agreed with each other about seventy-three percent of the time. And the authors say themselves that they aren't claiming these were the right people to ask.

## 7 · Where the camera stands

*The rail's far end, November 2022. The chat window stands on the stage. OpenAI's announcement as a lit sheet, with the words "the same methods as InstructGPT".*

At the end of that year came ChatGPT. According to OpenAI's announcement, it was trained with "the same methods as InstructGPT, but with slight differences in the data collection setup". So this wasn't invented for chatbots. For us, it began five years earlier, with a robot, a ball and a backflip.

*On the sheet, a second line lights up: "trainers prefer longer answers that look more comprehensive". The word "look" turns gold and stays. The chat answer on the stage grows longer and longer, in blank bars.*

And if you read on to its list of weaknesses, it says that ChatGPT is often too wordy, partly because "trainers prefer longer answers that look more comprehensive". And there it is again, that little word "look".

*The chat answer, in blank bars: "long", "friendly", "confident". Then, through the camera, the hand and the ball again, labelled "the answer". Our view starts to walk round, and stops before the gap can be seen.*

So when a chatbot gives you an answer that you can't check, a long, friendly and confident one, you're back where we started. You're sitting behind that camera. The answer may well be holding the ball, but from where you sit, a real grasp and a faked one look the same.

**[pause, one second]**

*The view does go round, slowly, and we see the camera itself, and behind it the row of people. Then a second camera, with its own two people, is set up on the other side.*

None of these papers got rid of that problem. What they could do was to find out where the camera was standing, and move it.

*The whole machinery: two copies of a model, the judge, the coins, the leash, the ring that goes round and round. One part after the other is lifted off, and the ring still glows. End card: "Next: The Vanishing Constant".*

It also takes a lot of machinery, with a judge to train, a leash to hold, and a loop that has to run thousands of times. In 2023, a group at Stanford looked at the equation behind that leash, and asked whether you need the loop at all.

---

## For the video description

- **Look back:** in 6.1, whose votes had placed the beads? And in 6.2, what did the leash protect us from, and what did it let through?
- **Pause and check:** nine hundred choices between two clips are at most 900 bits. How many letters is that, stored the way a computer stores them, at eight bits each? (About 112, a single sentence.)
- **Try it:** read the labelling instructions in the InstructGPT paper (Figure 10, page 37), and rank ten pairs of answers with them. Then ask somebody else to do the same, and count how often you agree.
- **Reading skill:** when a paper says "preferred", finish the sentence. By whom, on which requests, compared with what, and what had those people been told to look for?
- **Fine print on the robots:** the hand is described in OpenAI's post, not in the paper, and the post speaks of an "object"; the ball and both clips are our drawings. The backflip was judged by the authors, not by hired raters. Learning from people's choices is older than 2017, and the authors say so; what was new was the scale. The formula and its two hours are in the post as well, while the paper calls it "unclear how to hand-engineer a reward function" for such behaviour.
- **Fine print on the summaries:** the raters picked the best of four in training, and three of them voted on each pair in the tests. On Reddit posts, the model of 2019 won 96 percent of the time against people's summaries and copied 71 percent of its sentences. The first three sentences of the article, copied by a rule, did better still: raters preferred them 60 to 40 on news. That some raters checked for copying because it's quick is the authors' own explanation. The authors checked 30 news summaries from each model, and 29 of the copier's were accurate, against 19 for the model trained on examples. The 65 percent of 2020 are for the model with 6.7 billion parameters.
- **Fine print on the flipped sign:** usually, the authors say, turning the reward around would only give incoherent text. Here a second sign had changed as well, that of the leash, and the net result was a model that was pushed towards what people disliked, while it was "still regularizing towards natural language".
- **Fine print on InstructGPT:** the ratings 53, 24, 41, 63 and 66 are read off Figure 1, to within a point or so. They all come from comparisons with the same third model, a GPT-3 of 175 billion trained on examples; the paper gives no direct figure for the smallest InstructGPT against the largest GPT-3. For equal sizes it does, 85 ± 3 percent for InstructGPT. The requests had mostly been typed into an earlier InstructGPT, which probably put GPT-3 at a disadvantage, as the authors say; with requests written for GPT-3, the results hardly changed. The ratings are by people who'd also labelled the training data, and a second group, who hadn't, ranked the models much the same way.
- **Fine print on the two large models:** they're the paper's "PPO" and "PPO-ptx", and the second one is InstructGPT. The test is SQuAD 2.0 without solved examples in front: 64.3 for GPT-3, 43.7 and 59.9 (Table 14). On translating French into English it's 38.9, 24.2 and 34.3. The remedy mixes in updates on GPT-3's original training text, and the paper says it "does not lead to large changes in labeler preference". On some other tests, both models did better than GPT-3. The paper calls the loss an "alignment tax".
- **Read a page:** page 18 of the InstructGPT paper, "Who are we aligning to?".
- **Papers:** Christiano et al. 2017, *Deep Reinforcement Learning from Human Preferences*, [arXiv:1706.03741](https://arxiv.org/abs/1706.03741) · Ziegler et al. 2019, *Fine-Tuning Language Models from Human Preferences*, [arXiv:1909.08593](https://arxiv.org/abs/1909.08593) · Stiennon et al. 2020, *Learning to Summarize from Human Feedback*, [arXiv:2009.01325](https://arxiv.org/abs/2009.01325) · Ouyang et al. 2022, *Training Language Models to Follow Instructions with Human Feedback*, [arXiv:2203.02155](https://arxiv.org/abs/2203.02155) · OpenAI 2017, [*Learning from human preferences*](https://openai.com/index/learning-from-human-preferences/) · OpenAI 2022, [*Introducing ChatGPT*](https://openai.com/index/chatgpt/)

## Notes for the recording

- Words to listen to: "InstructGPT", "GPT-3", "ChatGPT", "DeepMind".
