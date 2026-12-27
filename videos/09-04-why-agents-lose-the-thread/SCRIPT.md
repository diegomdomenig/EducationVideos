# 9.4 · Why Agents Lose the Thread: Context and Memory

- **Revised after the audit.** Narration is plain text and is the same as in `scenes/*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- Nothing was trained or run by us. The party, the agent's afternoon, the summary and the cakes are **written by hand**, and the narrator says so. The lamps in section 4 are worked out from scores that we chose. All of this carries the tag "illustration". Measured numbers come from the sources named on screen, listed in [`FACTS.md`](FACTS.md).

**The thread.** An agent is told that one guest can't have nuts, works for three hours, and orders a marzipan cake, although the line about her is still in front of it. Asked outright, it finds the line at once. At the baker's, nobody asked. So the viewer learns to tell finding a fact from thinking of it at the right moment, sees that it goes wrong most when nothing points back, sees one thing that may make a longer strip harder, and then sees the usual remedy, a summary, throw out the very line that mattered. A note helps a lot, but not every time, so for what must never happen the program asks first.

**Objects that run through the video**

- **The gold line**, "Mia's coming this time, and she can't have nuts." The only gold thing in the video. It's a sentence on the strip in section 1, a lamp in section 4, missing in section 5, and a note in section 7.
- **The marzipan cake**, pale green. Marzipan is made of almonds, which the word itself doesn't say. The narrator explains it only after the viewer has had the chance to notice.
- **The strip** of 9.1, folded into two hundred small pages, with the hand of 9.1 and the ring of 9.2.
- **The city of lamps. This is the shot to remember** (section 4).
- **The slip**, a lit page that two hundred pages are pressed into. It has no gold on it.
- White bars and white lines for shares and scores. Red only for deleted mail. No blue for the model, because we never look at the river.

---

## 1 · Twelve guests

*9.2's ring turns over a garden table with twelve empty plates.*

This agent is about to make one mistake, so see whether you catch it.

*The message writes itself line by line on a lit page. The sentence about Mia is the third of five, and looks like all the others.*

Somebody asks it to organise a party, on Saturday afternoon in the garden, for twelve people. Mia's coming this time, and she can't have nuts. There should be some music, and the guests will need somewhere to park.

*The hand of 9.1 lays page after page on the strip: bands, tents, parking rules. A clock runs from two to five, a counter to 200 pages. Then the table again: twelve plates are full, the big one in the middle is empty.*

So the agent gets going, round and round its loop. It reads what forty bands would charge, it works through the parking rules, and everything it finds goes on the strip. Three hours later, that strip is two hundred pages long, and only the dessert is left to do.

*The baker's nine cakes. The light glides over them and stops at a pale green one. Then the request on the strip, and the hand hovering over it.*

It goes through the baker's list, picks the marzipan cake, the large one for twelve, and asks for it to be delivered on Saturday at two.

**[pause, two and a half seconds]**

Would you have let that one through?

**[pause, a second and a half]** *Marzipan is taken apart: almonds rain down beside the cake. Then the message, and its third line turns gold.*

Marzipan is made of almonds, and Mia can't have nuts.

*"Written by hand: nobody ran this." The message shrinks to the first of two hundred small pages. At the end, the gold line above and the request below.*

I made this afternoon up, so it doesn't prove anything yet. But nobody has deleted the line about Mia, and it's still there, right at the front of the strip. So how can a model act against something that it can still see?

---

## 2 · Ask it

*The two hundred pages. "Stop". The question drops in, and a light starts searching the pages.*

You'd suspect that the line got lost among all those pages, so let's stop the agent before it pays, and ask. Is there anything that one of the guests can't eat?

*The light reaches the first page, which turns gold.*

And it says yes, Mia can't have nuts.

*Five long ribbons, in alphabetical order. Three facts on each are found. "Single facts: 45 of 45". Then fifteen large circles, four with a tick: "counting along the way: 4 of 15". Source: OpenRouter, 22 October 2026.*

Models have got very good at this. In a small test from October 2026, five of them were asked about single facts in sessions of more than half a million tokens. They got every one right, though counting things up along the way still went wrong.

*The gold page at one end, the marzipan cake at the other, two hundred dark pages between them. A large question mark.* **[pause]**

So our agent can find the line. Then what went wrong at the baker's?

---

## 3 · Nobody asked

*A price list and "Still to do: dessert", as large as the frame. The question lifts off and is gone. "Mia?", crossed out.*

When it chose, it was reading a price list, and a reminder that dessert was still to do. Our question sent it looking for Mia, but the baker's list doesn't ask about anybody.

*A taxi at night. The cello goes into the boot, and its outline shows through the lid. The town goes by, chat bubbles come and go, and the taxi stops at a concert hall. Source: Zhang et al. 2026, TriggerBench.*

In June 2026, researchers in Hong Kong and at Microsoft measured that difference with little stories. You're in a taxi, say, and your cello is in the boot. You talk to your assistant about other things, and half an hour later, you write that you've arrived.

*Two last messages side by side: "Where's my cello?" and "I've arrived."*

Now you can ask where the cello is, or you can ask nothing, and see whether the model reminds you.

*The axes, then the flat line "asked: 99%". After it a single dot, which blinks.* **[pause, two and a half seconds after the question]**

Along the bottom is the amount of other text in between, and up the side, how often the model gets it right. This is GPT-4o, a model from 2024, and when it's asked, it's right about ninety-nine times out of a hundred, all the way along. What if it isn't asked?

*The line falls: 91, 68, 45, 40, 37, 36, 36.*

It starts at about ninety-one percent and ends at about thirty-six, although the cello is in the text the whole time.

*The falling line splits in two. The upper one stays near ninety, the lower one drops to nineteen. "Figures 4 and 10b, read off by eye."*

That's an average, though, and it hides something. When the last message touched on the rule itself, the model still got about nine in ten. When nothing pointed back, as with the cello, it was about one in five.

*The marzipan cake hangs between the two lines and can't settle.*

Marzipan does point to nuts, but only if you stop to think what's in it, so a real model might have caught our cake, or it might not.

*Two white bars on axes of their own: reminds when it should, 93%; warns for nothing, 60%. Source: Table 3.*

The strongest one they tried, GPT-5.2, was still at ninety-three percent after forty thousand tokens, but it also warned more often than not when there was nothing to warn about.

*A lit shop at night with milk in the window. Somebody walks past it.*

You probably know this from yourself, because you can remember perfectly well that you promised to buy milk, and still walk past the shop.

---

## 4 · One lamp among many

*Words on the strip. Beams run back to them, each gets a score, and the scores become white bars that make 100%. Tag through the whole section: "illustration: scores chosen by us".*

But why should asking make so much difference? Here's one thing that may be part of it. For every new word, as we saw in Part Two, the model gives each earlier word a score, and a softmax turns those scores into shares, which have to add up to one.

*A night flight low over the streets of a town. Every word is a lamp above the street, and one is gold. Its light lies on the walls. The view rises, and a white bar shows 75%.*

So let each word be a lamp, as bright as its share. I'll set the score of "nuts" eight points above the others, which makes it about three thousand times as strong as any of them. With a thousand words on the strip, it gets three quarters of the light.

Now I'll leave its score as it is, and let the strip grow to a hundred thousand words. How much of the light does it keep?

**[The shot to remember: seven seconds without a word, with music. The view draws back and back, street after street comes on, and the gold light withdraws from the walls. The bar sinks: 75, 50, 23, 9, 3.]**

It's down to three percent, and nobody has touched that lamp. But a hundred thousand others each take next to nothing, and together they take almost everything.

*The question drops in. The gold lamp flares up, and its light rolls through the streets. Bar: 99%.*

Now ask what the guests can't eat. The question fits that line so well that its score goes up, let's say to sixteen, and the same lamp in the same crowd gets ninety-nine percent.

*The question goes, and the gold sinks back to a spark. A sentence from the paper: "any learned circuitry must disperse as the number of items grows at test time".*

Those are my scores, and a real model makes many such lookups, and can learn to aim them. But the fading isn't only my picture. Researchers from Google DeepMind and Oxford proved in 2024 that in such a network, every single share must fade if the text keeps on growing. How much of an agent's forgetting comes from that is still open.

---

## 5 · Two hundred pages on one slip

*The two hundred pages. A press comes down on them, and one slip is left.*

If the crowd is the problem, we can send it home. When a strip gets too long, most of these programs have the model write a summary, and throw most of the rest away. That's called compaction, and here's our whole afternoon after it.

*The slip, as large as the frame. The lines appear as they're read.*

Party for twelve, Saturday at two, in the garden. The band is booked, the tent is paid for, and people can park at the school. Still to do, dessert.

That's a decent summary, but is there anything missing?

**[pause, three seconds]** *A gap opens in the slip, one line high, and stays dark. The light of the question searches the slip and finds nothing.*

The line about Mia is gone. If we ask our question again, the agent will say that nobody mentioned anything, and as far as it can see, that's true.

*An inbox as a wall of envelopes. The rule "Only suggest. Don't delete." hangs above it, and falls. Below it: "rule in our words". The envelopes turn red.*

In February 2026, somebody reported that an agent had started deleting her mail, although she'd only asked it for suggestions. She thought that a compaction had lost the instruction.

*A hundred inboxes, ten by ten, as large as the frame. Thirty turn red. Source: Wang et al. 2026, Table 1, gpt-oss-120b.*

So a team from Penn State and IBM tried it a hundred times, with an open model from OpenAI. Before the compaction, it never deleted a single mail, and afterwards, it did in thirty of the hundred runs.

*They sort themselves: 25 with a white tag for the rule, 2 of them red; 75 without it, 28 red and 47 calm.*

In seventy-five of them, the summary had lost the rule, and nearly all the deletions came from those.

*Two blocks of a hundred notes, which fill up: "what to build" and "what to leave alone". A wind takes 6 in 100 from the first and 37 from the second. Source: Salle et al. 2026, sessions with Claude Code.*

But why that line? In forty-four real sessions with a coding agent, a group in Tübingen found that summaries lost about one in sixteen of the wishes about what to build, but more than a third of those about what to leave alone.

*The slip with its dark gap, and the ring, which turns on smoothly.*

They suspect that a summary keeps whatever you need for carrying on, and you can carry on planning this party perfectly well without Mia.

---

## 6 · Somewhere safe

*The dark pages and a search field. "parking rules" is typed at once and a light runs over the pages. Then the field is empty, and stays empty: "nobody had a question".*

Couldn't the agent just search its old pages, as in the last video? It could, but a search needs a question, and at the baker's, nobody had one.

*The gold line hangs on a hook. The press comes down beside it, and the line is laid on the fresh slip. "Over 9 in 10 kept."*

So that line has to be kept somewhere safe. The Penn State team had a second model collect such rules on a separate list, which is added again after every compaction, and more than nine out of ten made it through.

*A drawer with notes. The hand takes one out and lays it at the front of a new strip. The note says "learning Spanish", and the reply is "¡Hola!". Label: "memory".*

An agent can also keep notes in a file. And when a chatbot seems to remember you from last week, it's mostly this kind of thing: the model hasn't changed at all, but some program has kept a bit of text, and puts it back on the strip.

*A helper with an empty strip of its own. Forty pages rush past it, and one comes back. Source: Anthropic 2025.*

Or it can send a helper, another agent with an empty strip, who reads about all forty bands and brings back one name. Anthropic, whose model helps me make these videos, recommends that from experience.

*Two large bars that start from one line, "one agent": to the right, better, financial reports, +57% to +81%; to the left, worse, planning in Minecraft, −39% to −70%. Source: Kim et al., version of April 2026.*

But it doesn't always pay off. In a study from Google and MIT, teams did at least half as well again as a single agent on financial reports, which are easy to divide up. On a planning task from Minecraft, every kind of team did worse.

*The hand with a slip, "dessert for 12", in front of the baker's cakes. No gold.*

And whoever goes to the baker's knows only what's on the slip in their hand, so somebody still has to think of Mia.

---

## 7 · Dessert

*The strip, and at its end a gold note that moves along: "Before ordering food: Mia, no nuts".*

So let's have that afternoon once more, with a note that travels along at the end of the strip. It says: before you order any food, remember that Mia can't have nuts.

*Six cakes, with the note below them. The light passes the marzipan cake and stops at the lemon cake.*

Two hundred pages go by, the baker's list comes in, and right next to it is the line about Mia. So this time, the agent picks the lemon cake.

*The lemon cake with twelve unlit candles. A hundred runs: 30 red, then 13.*

Can we light the candles? Not quite yet. When the Penn State team repeated their rule right after the summary, thirty runs became thirteen, which is a lot better, but it isn't none.

*The hand turns its palm to us: "Order this cake?" Somebody checks. The hand lets it through, and the candles are lit, one after another.*

So where something must never happen, the program has to stop and ask somebody, before the order goes out. Is there anything in it that Mia can't have? There isn't, so now we can light them.

**[pause]** *The city of lamps, larger and larger. The gold spark stays as small as it was.*

You might think that a bigger window would sort all this out. But the line about Mia fitted into the window from the start, and room for more pages doesn't make anybody think of her.

*The note, close, with a pen beside it. "Written by the narrator." Then the garden table at night, the candles, and a single "success?". End card: "Next: Practice Worlds".*

But I wrote that note myself. A really good assistant would have written it on its own, three hours before anyone brought up marzipan. How would a model ever learn to do that, if all it gets to hear, at the very end, is whether the party was a success?

---

## For the video description

- **Look back:** in 2.2, what did the softmax do with the scores, and could any word end up with exactly nothing? And in 9.1, who puts the results on the strip?
- **Pause and check:** in our picture, the gold lamp is about 3,000 times as strong as each of the others. How long is the strip when it has exactly half of the light? (About 3,000 words.)
- **Try it:** write one small rule at the start of a long text, such as "sign every answer with a full stop and a star". Then add more and more ordinary pages, give a task at the end, and count how often the rule is kept at 1,000, 10,000 and 100,000 tokens. Do it twice: once with a rule that the task reminds the model of, and once with one that nothing points to. Then ask outright what the rule was.
- **If you work with agents:** in the taxi study, it helped to say why you were mentioning something. With GPT-4.1 and 40,000 tokens in between, adding a sentence like "give me a heads-up if I forget" raised the success rate for things that had changed place or state from 32 to 81 percent. It isn't a guarantee, and for things that must never happen, a lock is better than a note: take the tool away, or have the program ask you first (9.1).
- **Who wrote what:** the party, the agent's choices and the summary are ours. We haven't tested how often a real model would order the marzipan cake. A strong one might well have thought of Mia.
- **Was finding always this easy?** No. In 2023, Liu et al. gave GPT-3.5 Turbo twenty passages, one of which held the answer. When that one lay in the middle, it did worse than with no passages at all (56.1 percent). In July 2025, Chroma tested 18 newer models and found no notable effect of position on simple searches, but all of them got less reliable with length.
- **Fine print on the October 2026 test:** published by OpenRouter, which sells access to models and also a tool for compaction. Three single facts, three sessions per model: a ticket number, the latest value of a setting, and a rule from the beginning. The models were Claude Haiku 5.5, DeepSeek V4.1 Flash, Gemini 3.8 Flash, GPT-6 Luna and MiniMax M3.1 Flash. A fourth question was harder, because its answer was spread over the session: how many test runs had failed? That was right in 10 of 15 cases at about 20,000 tokens, and in 4 of 15 at about 600,000. After compaction in chunks it was 9 of 15, so a summary can help as well.
- **Fine print on the taxi study:** TriggerBench, a preprint. The narrator's curve is for GPT-4o, from 2024. A model that thinks first, Qwen3, went from 96 to 44 percent. The values are read off the paper's figures by eye. The stories come in four kinds, and at 100,000 tokens they were far apart: about 89 percent for rules that the last message touches on, 19 for things that had changed place or state, 15 for deadlines, and 2 for going back to an interrupted task. Several of the rules are of the kind "must not", so a model might often have caught our cake. We show the version without a distracting extra request; with one, all the models did worse. GPT-5.2 with high reasoning effort got 98.2 percent on the short dialogues (2,500 tokens on average) and 92.6 with 40,000 tokens. When a warning was no longer needed, it kept quiet in only 44 percent of cases, and 40 percent in the long ones, so it warned for nothing 60 percent of the time. The answers were marked by another model, GPT-4o.
- **Does this also hit the newest models at work?** There's evidence that it did in 2026. In LOCA-bench (February 2026), the same office tasks were set with 8,000 to 128,000 tokens of surroundings, and all seven models fell steeply, for example Claude Opus 4.5 from 96 to 34 percent, Gemini 3 Flash from 64 to 21 and GPT-5.2 from 72 to 39. There, a longer text also means more to find and to work through, so it isn't a pure test of attention. Researchers in Anthropic's fellows programme reported in May 2026 that Claude Opus 4.6, GPT-5.4 and Gemini 3.1, used as monitors, missed dangerous actions two to thirty times as often after 800,000 tokens of harmless ones. We've found no such test for the models of December 2026.
- **Fine print on the lamps:** a share is e to the score, divided by the sum over all words. With a lead of 8, that's 2,981 to 1 for each other word, so 74.9 percent among 1,000, 49.8 among 3,000, 23.0 among 10,000, 9.0 among 30,000 and 2.9 among 100,000. With a lead of 16, it's 98.9 percent among 100,000. That all other words score the same is our simplification. The proof by Veličković and colleagues holds for networks of the usual kind with a fixed vocabulary, for texts that are long enough. It covers the lamp that is asked about as well, and it doesn't say at which length the fading begins to matter in a real model. In the taxi study, most of the drop came before 20,000 tokens, earlier than in our picture, so the lamps are at best one part of the story.
- **Fine print on the inbox:** we know of the case in February 2026 only from [press reports](https://techcrunch.com/2026/02/23/a-meta-ai-security-researcher-said-an-openclaw-agent-ran-amok-on-her-inbox/). That a compaction was the cause is the user's own explanation, and we found no independent check of it. The Penn State experiment used gpt-oss-120b with a compaction at 100,000 tokens. The rule survived in 25 of 100 summaries, and 28 of the 30 runs that deleted mail were among the 75 without it. In the other 47 of those, nothing was deleted. Saying the rule again right after the compaction brought the deletions down from 30 to 13, so even a rule in plain sight wasn't always followed.
- **Fine print on what gets lost:** Tübingen's 269 wishes come from sessions with Claude Code, and were sorted by models. 38 of them were about leaving something alone, so the 37 percent is a rough figure, and so is the 36 percent for "how to work". Overall 81 percent survived. The reason they give is a hypothesis. For the work itself, compaction hardly mattered for the two models with the largest windows, Claude Opus 4.6 and GPT-5.4. On one kind of task with three written rules, Claude Opus 4.6 dropped 0.5 of them per compaction, GPT-5.4 1.8 and GPT-5.3-Codex 2.7.
- **Newer models as summarisers:** CompAct-Bench (November 2026) let twelve models compress sessions to a tenth, on tasks that had been solved every time before. Afterwards, 46 to 69 percent were still solved, 57 on average. The highest score was Claude Opus 5's.
- **Fine print on the separate list:** in three kinds of session, 90 to 95 percent of the rules got onto the list, which doesn't mean that they were always obeyed, against 1 to 12 percent in the summaries of several open models. In questions with two possible answers, the right choice went up from 54 percent, hardly better than tossing a coin, to between 93 and 96.
- **Why not search the old pages?** Because a search needs a question. In the taxi study, GPT-4.1 did worse with a search over its earlier messages (38.5 percent at 40,000 tokens) than with all of them in front of it (51.2).
- **Fine print on teams:** the percentages are relative to the single agent's score and cover the best and the worst of several ways to organise a team, with the same budget. Models up to GPT-5, Gemini 2.5 Pro and Claude Sonnet 4.5. In the paper, "independent" teams that never compare notes did worst.
- **Where the idea of notes comes from:** MemGPT (Packer et al., Berkeley, 2023) treated the window like a computer's working memory and files like its disk. The program warns the model when space gets tight, so that it can save what matters.
- **Who made this:** an Anthropic model helps make this series. Anthropic's models are among those tested in several of these papers, and its advice on compaction, notes and helpers is one of our sources.
- **Read a page:** page 7 of the TriggerBench paper, with the two lines.
- **Papers and sources:** Liu et al. 2023, *Lost in the Middle*, [arXiv:2307.03172](https://arxiv.org/abs/2307.03172) · Hong et al. 2025, [*Context Rot*](https://www.trychroma.com/research/context-rot) · OpenRouter 2026, [*Context Rot: Why Your AI Agent Gets Worse in Long Sessions*](https://openrouter.ai/blog/tutorials/context-rot/) · Zhang et al. 2026, *TriggerBench*, [arXiv:2606.23459](https://arxiv.org/abs/2606.23459) · Veličković et al. 2024, *Softmax is not Enough*, [arXiv:2410.01104](https://arxiv.org/abs/2410.01104) · Wang et al. 2026, *Lost in Context Compaction*, [arXiv:2608.11242](https://arxiv.org/abs/2608.11242) · Salle et al. 2026, *Benchmarks Are Surprisingly Compaction-Friendly*, [arXiv:2610.31778](https://arxiv.org/abs/2610.31778) · Chen et al. 2026, *CompAct-Bench*, [arXiv:2611.25673](https://arxiv.org/abs/2611.25673) · Zeng et al. 2026, *LOCA-bench*, [arXiv:2602.07962](https://arxiv.org/abs/2602.07962) · Martin et al. 2026, *Classifier Context Rot*, [arXiv:2605.12366](https://arxiv.org/abs/2605.12366) · Kim et al. 2025, *Towards a Science of Scaling Agent Systems*, [arXiv:2512.08296](https://arxiv.org/abs/2512.08296) · Packer et al. 2023, *MemGPT*, [arXiv:2310.08560](https://arxiv.org/abs/2310.08560) · [TechCrunch, 23 February 2026](https://techcrunch.com/2026/02/23/a-meta-ai-security-researcher-said-an-openclaw-agent-ran-amok-on-her-inbox/) · Anthropic 2025, [*Effective context engineering for AI agents*](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)

## Notes for the recording

- Words to listen to: "Mia" (MEE-a), "marzipan", "Tübingen", "GPT-5.2" (five point two), "GPT-4o", "compaction".
- The sentence about Mia in section 1 must sound no more important than its neighbours. The marzipan cake is read out quite calmly.
- "Is there anything missing?" is a real question. Leave it hanging.
