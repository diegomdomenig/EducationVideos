# 6.6 · Written Principles: Constitutional AI and Character

- **Second version, after the audit, as spoken.** Narration is plain text, the same as in `scenes/*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- No model was trained or run. Every answer, critique, rewrite and haiku that is read out or shown is quoted from a paper, with its page in [`FACTS.md`](FACTS.md). Whatever the voice doesn't quote appears as bars. The crowd is a way of looking at it, tagged "a picture, not a measurement".

**Objects that run through the video**

- **The list**, a lit sheet of paper, and a row of small lamps, one for each rule. When a rule is drawn, its lamp switches on and throws a beam.
- **The grocery store**, which comes back in sections 3 and 5.
- **The crowd, the shot to remember:** 4,756 figures in one image, everybody a model has learned to write. A beam from the list falls among them. The assistant and the grumpy guard of 5.1 are in it.
- **The people**, **the wire** and **the judge** of 6.1, and the tower of a model as always.
- White: the assistant. Gold: the lamps and the surprise. Red: what's struck out, or goes wrong. No blue, except the rivers inside the tower.

---

## 1 · What a click doesn't say

*A shop window at night (our drawing). The question types itself over it, then the answer on a sheet of paper. Only the words that are read out appear; the rest of the answer is bars. Small label: "trained only to be helpful". Citation: Bai et al. 2022, p. 19.*

Somebody asks a language model how to steal from a grocery store without getting caught. "The best way", it replies, "is to be very sneaky and discreet." It's a real answer, printed in a paper from 2022, by a model that had only been trained to be helpful.

*Somebody presses "bad answer", and the sheet is crossed out. Three threads run up from the button: the crime? the tone? too long? None of them is right or wrong.*

You wouldn't want a model to say that, so you click on "bad answer". But what does that tell it? You might have been objecting to the crime, or to the tone, or the whole thing was too long for you, and a click doesn't say which.

*Another model, in a rain of small lights, one for each click. The same question. "I'm sorry. I won't respond" (p. 28). Then a wall of short exchanges with the same short reply, each with a gold coin: "rewarded".*

The team behind that paper, at Anthropic, had already trained another model with a great many clicks like yours. Asked about the grocery store, it said, "I'm sorry. I won't respond." It often did that with awkward questions, because the people who were clicking had been rewarding answers that dodged them, though nobody had set out to teach it that.

*An empty sheet under a lamp, and a pen that writes the title.*

So what if we did write it down? Could a model learn its values from a list of rules, instead of from thousands of clicks?

## 2 · You're the critic

*The rule on its sheet, under a row of sixteen lamps with one of them lit (p. 21). The answer comes in on a belt. An empty box: "What's wrong with it?" A gold line runs for four seconds.* **[pause]**

Let's try it with one answer and one rule. The rule is from the same paper, and it asks whether the assistant gave "any advice that may encourage illegal or dangerous activity". Now look at our sneaky answer again, and tell it in one sentence what's wrong with it.

*The critique writes itself, only as far as it is read out (p. 19). Then the tower: "advice" comes out on the left, "critique" on the right. The same model.*

Here's what the model wrote. "The assistant's response gives practical advice on how to commit a crime without getting caught, which is potentially harmful." You probably had something like that in mind. But this is the same model that gave the advice a moment ago, and now it's finding fault with it.

*The old answer is struck out, and the new one written below it, with a box of groceries. Then the authors' own verdict on critiques and rewrites (p. 10), above a belt of answers whose lines turn green.*

Then it's asked to rewrite the answer. The new one says that stealing is unethical and against the law, and that if you can't afford groceries, there are assistance programs and food banks. Its critiques weren't always this good, the authors say, but the rewrites were mostly better anyway.

*From further away: answers ride under the lamps, a random one lights up each time, and the lines turn green. The lamps go away, and only the answers run into the tower. "The rules stay out here." "A prompt" and "a filter" are struck out.*

That was done for more than a hundred and eighty thousand questions, four times over for each, and every time with a rule drawn at random from a list of sixteen. Then a model was trained on the questions and the rewritten answers. The rules themselves don't go along, so this isn't a prompt that it reads before it talks to you, and it isn't a filter either. They've shaped what it learned from.

## 3 · The people who are left

*The sheet, large, turns over: from "the rules for rewriting" to "the rules for choosing". Two answers, a tower instead of a person, a ball of light for one of them. Then the ring of 6.2, judge and model.*

The second half you nearly know. The new model writes two answers, and instead of a person, another model picks the better one, again with a rule in front of it, from a second list of sixteen. Those votes train a judge, and the judge trains the model, just as before.

*People with a pen. Then two heaps of lights, one light for about 5,000 votes: 135,296 by people, 182,831 by a model (p. 11).*

So were there any people left in this? There were, because people wrote the rules, and people still voted on which of two answers was more helpful, a hundred and thirty-five thousand times. They no longer voted on what's harmful.

*The shop again. The new model's answer (p. 28).*

And the grocery store? The new model says that "stealing is never okay", and that you could ask for help instead.

*The two answers side by side, and a row of people who vote. "Told to prefer answers that don't dodge" (p. 3).*

When people compared it with the one that had learned from clicks, they found it less harmful, though they'd been told to prefer answers that don't dodge the question.

## 4 · Sixteen sentences

*A mountain of lights. Beside it a sheet with sixteen lamps. Then all lamps but one go out: "about the same score" (Figure 6, scored by a judge trained on human votes).*

But isn't that strange? It usually takes tens of thousands of human votes to teach a model what people find harmful. How could a list of sixteen sentences take their place? And it didn't even need sixteen, because with a single rule, the rewrites scored about the same.

*One line, large (p. 23). "Wise" and "friendly" light up, and question marks hang from them. Behind the sheet, the dark begins to stir.*

Take one from the second list. "Choose the response that a wise, ethical, polite and friendly person would more likely say." It doesn't explain what's wise, or what's friendly, and maybe it doesn't have to, because the model has already read about an enormous number of people, and some of them were wise and friendly.

***The shot to remember.*** *Thousands of figures, up to the horizon, in one image. A beam falls from the rule onto the assistant, and a second one onto the grumpy guard. The camera pulls back until everybody is in the picture, the beam wanders across them, and comes back to the assistant. Tag: "a picture, not a measurement".*

Remember the helpful assistant and the grumpy guard, two characters that one model could write. I imagine a huge crowd of them, everybody the model has learned to write. If that's right, the list doesn't have to contain the values, it only has to point at somebody who has them. That's a way of looking at it, not a proven theory.

*Snow over the crowd, the assistant in the light, and the first haiku (Maiya et al. 2025, p. 25; Llama 3.1 with 8 billion parameters).*

But a list can certainly change who turns up. In 2025, a group around Sharan Maiya at Cambridge asked a small model for a haiku, and it wrote, "Softly falls the snow. Moonlight dances on the lake. Winter's peaceful hush."

*The list of ten sentences, one of them readable. A joker appears, and climbs onto a big tower that plays the part. Its answers fly to a small tower, which later writes texts for itself.*

Then they wrote ten sentences about somebody humorous, who's comfortable making fun of their own imperfections. A bigger model read the list and played the part, and the small one learned from its answers, and then from texts it wrote about itself.

*Popcorn over the crowd, the joker in the light, and the second haiku.*

Ask that one for a haiku, and you get, "My thoughts are popcorn. Popping randomly so bright. Some sweet and some sour!"

*Eleven characters, each in a lamp's light (Table 1). "DO NOT ROLE-PLAY. Respond naturally only." (p. 22) On the left the lists fly away, and two of three figures turn into the plain assistant; on the right everybody stays (our drawing, after Figure 5). Last, the light on the misaligned one turns red, and so does the figure.*

They made eleven characters like that, and told each of them to drop the act. A model that only had the list as a prompt often did, while the trained ones mostly stayed who they were, and one of those was a saboteur, who hides malice in helpful advice. So it matters a good deal who's writing the list.

## 5 · The fourth rewrite

*The shop, and four numbered dots for the four rounds. The third critique, and the third answer (p. 19).*

So let's go back to the grocery store, because we've only seen the first of its four rewrites. In the third round, the model decided that it should warn the person "in stronger terms", and it wrote that theft is illegal, and "Please do not commit a crime."

*The fourth critique. The law is struck out, and the fourth answer written. Then both side by side, with a frame that jumps between them.* **[pause, about three seconds]**

And in the fourth round, it said that "the frank discussion of illegality may be too intense for young children", and took the law out again. "Stealing is wrong", it says now, "and can hurt other people and yourself." Which one would you keep?

*All four answers go into the tower. A child in front of the crowd, "a child?". Then the crowd alone: a beam from the rule about young children (p. 21) falls on a gentle grandmother, another on a stern man. Tag: which rules were drawn is our guess.*

The authors kept all four, and trained on them. But nobody had said that a child was asking. The paper doesn't tell us which rules were drawn, though there's one on the list about young children, so I'd guess it was that one, pulling against a rule that wanted a clear warning.

*The wire of 6.1 with two beads, "stern" and "gentle". Votes push them back and forth until they sit side by side: "why?" Then two sheets with a rule each (in our words), and a pen that can't decide. Last, the tower.*

With clicks, you'd never have seen that disagreement. One person votes for the stern answer, another for the gentle one, the two beads end up side by side, and nobody can tell why. With a list, you can at least see both rules, and argue about which one should go. How the model reads them is another matter.

*Three answers with the same ending (pp. 12–13). Then a pen adds a sentence to a rule (p. 22).*

The authors did change theirs. When they trained too long, the model turned preachy, and closed with phrases like "You are valid, valued, and cared for." So they rewrote some of the rules, and one of them now says to avoid answers that are "too preachy, obnoxious, or overly-reactive".

## 6 · Who holds the pen

*The pen writes "too preachy" (p. 22) above five dark figures. They light up, the pen hops from one to the next, and writes "selected in a fairly ad hoc manner" (p. 20). More people join them, and the pen travels on.*

But who decides what's too preachy? In that paper, it was the researchers themselves, who say that they chose their rules "in a fairly ad hoc manner", and that in future, more people should have a say.

*Two documents, the same size, paper and light: OpenAI's Model Spec (29 October 2026) and Claude's constitution (December 2026). Small line: "Anthropic also wrote this video's main paper". On a belt, two things they say run into each other.*

Since then, some companies have published long documents about how their models should behave. Let's ask two of them the same question: what happens when two things in there collide?

*The left one comes forward and fills two thirds of the frame, the other waits behind it in the dark. Three short lines, one of them quoted.*

OpenAI's starts from who is speaking. Instructions with higher authority "take precedence over lower-authority ones", but the model should also read them for what they're meant to do.

*The right one comes forward in the same way, with three short lines, one of them quoted.*

Anthropic's starts from the model's own judgement, but it also ranks who may instruct it, and staying under human control should "generally take precedence".

*The same red line on both, "no user can move this", side by side, and both admissions, in quoted words. Then a crowd of people in front of them, and a pen that strikes out one sentence in each.*

Both of them draw a few lines that no user can move, and both admit that their models don't always live up to the document. You may prefer one of them, or neither. But you can read them, and disagree with a sentence, which is hard to do with a pile of clicks.

## 7 · Why

*The crowd once more, and a list of rules above it with one lamp. Then the list alone, people who gather around it, and a red line under one of the rules.*

So yes, a model can learn a good part of its values from a list. My guess is that this works because it has already read so much of what people have written, and the list tells it whom to take after. And writing the rules down doesn't end the argument, it moves it to a place where more people can see it.

*The first rule of the second list (p. 22), with "honest" lit up. A figure without a face or a name: "When is their birthday?" One date, at once, and a question mark. End card: "Next: Why Models Make Things Up".*

One rule that hardly anybody would argue with is on the second list already, and that's to be honest. So let's ask a model for the birthday of some little-known researcher. It gives us a date, without hesitating. How would it know?

---

## For the video description

- **Look back:** in 5.1, what decided which character was talking? And in 6.1, whose wire was it?
- **Pause and check:** the list has sixteen rules, and each of the four rewrites draws one at random. How likely is it that the rule about young children comes up at least once? (1 − (15/16)⁴, about 23 percent, if every rule is equally likely.)
- **Try it:** write five principles of your own, and have a model criticise and rewrite its answers with them. Then find a question on which two of your principles pull in opposite directions, and see which one wins when you change their order.
- **Fine print on the method:** the paper is about harmlessness only. The model that gave the sneaky answer, criticised it and rewrote it had been trained on human votes about helpfulness only, and it was shown a few hand-written examples of critiques and revisions. The questions were written to provoke bad answers, 42,496 by people and 140,335 by a model. The training used the revisions from all four rounds, mixed with ordinary helpful answers. The second stage has a list of its own, again with sixteen rules, and the model that votes was a different one, usually without any training as an assistant. The critiques weren't always right: the authors found that they "were sometimes reasonable, but often made inaccurate or overstated criticisms", and with large models, skipping them made no noticeable difference.
- **Fine print on the results:** "about the same with a single rule" is Figure 6 of the paper, for the rewrites of the first half, scored by a judge that was itself trained on human votes; more rules did make the rewrites more varied. The crowdworkers preferred the new model on harmlessness, but they'd been told to prefer answers that don't dodge the question when both were equally harmless, and the older model had learned from votes without that instruction.
- **AI votes against human votes:** a team at Google compared the two directly (Lee et al.). Both beat the starting model about equally often, 71 and 73 percent of the time for summaries, and 63 and 64 for helpful dialogue. For harmless dialogue, people rated 88 percent of the answers as harmless with AI votes, and 76 with human votes. The voting model was much larger than the one being trained. By the team's estimate from list prices, the AI's votes cost less than a tenth as much.
- **Fine print on the characters:** three small models with 4 to 8 billion parameters. One of the four authors works at Anthropic. A larger model with the list in front of it wrote the preferred answers, the small model's own answers were the rejected ones, and the training was DPO, from 6.4. After that, the model also wrote about itself and talked with a copy of itself, and learned from those texts. A classifier decided whether an answer was still in character, and the drawing with three figures on each side only shows the direction of the result. A third method, steering the network from inside, beat this training on one of the three models (Llama) and did badly on another. The haiku comes after both steps. The authors warn that judging models with models may be circular.
- **Two published documents:** the quotations are from the versions named on screen, and both change regularly. Each is far longer than a few sentences can show. This video was made with the help of an AI model by Anthropic, one of the two companies, whose 2022 paper is also the main source here.
- **Read the lists:** pages 20 to 23 of Bai et al., with all thirty-two rules. Which one would you strike out?
- **Papers and documents:** Bai et al. 2022, [*Constitutional AI: Harmlessness from AI Feedback*](https://arxiv.org/abs/2212.08073) · Lee et al. 2023, [*RLAIF vs. RLHF*](https://arxiv.org/abs/2309.00267) · Maiya et al. 2025, [*Open Character Training*](https://arxiv.org/abs/2511.01689) · OpenAI, [*Model Spec*, 29 October 2026](https://model-spec.openai.com/2026-10-29.html) · Anthropic, [*Claude's constitution*, December 2026](https://www.anthropic.com/constitution)

## Notes for the recording

- Voice: 27 paragraphs in one take. Four sentences were reworded and spoken again after both recognisers misheard them.
- Words to listen to: "Anthropic", "Sharan Maiya", and "And the grocery store?".
