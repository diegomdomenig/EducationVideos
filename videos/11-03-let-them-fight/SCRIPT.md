# 11.3 · Let Them Fight: Ranking by Votes

- **Draft 2, after the audit.** Narration is plain text and matches [`scenes/`](scenes)`*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- The two answers about the train, models A, B and C and the net of twelve models are ours and carry the tag "illustration". The real results from 2024, the arena's board of 24 December 2026 and the studies are sourced in [`FACTS.md`](FACTS.md). Our sums are in [`experiments/springs.py`](experiments/springs.py), with the results in [`data/springs.json`](data/springs.json).

- **The thread.** How do you rank models when there's no answer key? Votes on pairs are enough to put every model on one scale, even models that never met, and we can check that on real results. But the scale measures what people pick, and the neat wrong answer from the first minute shows how that can differ from what's right.

**Objects that run through the video**

- **The two answer cards.** Left the neat one, right the short one, and between them the hand from the end of 11.2. They come back in sections 6 and 7.
- **The wire with its glass beads** from 6.1. The beads are models now, and a gap still means odds.
- **The net, the shot to remember.** Twelve glowing beads, tied together by thirty springs. They start in a tangle that fills the frame. Then the net is let go, swings, and settles from left to right into an order. The springs that can't have the length they want keep humming.
- **The board.** The arena's 436 real scores as one glowing band of short bars, without names. One image, not 436 objects.
- **Colours.** Gold marks the surprises: "4 out of 5", "76", and the only model with a place to itself. Red only marks the wrong time and the hidden mistakes. Spring tension is shown by brightness and coil spacing, never by blue or red.

---

## 1 · Which one gets your vote?

*Within half a second: the hand of 11.2 between two large, blank cards. The question types itself above: "My train leaves at 9:40 and takes 2 h 35 min. When do I arrive?" Both cards fill at once. Left, long and neat: "Happy to help!", "Your journey, step by step", "• Departure: 9:40", "• Plus 2 hours: 11:40", "• Plus 35 minutes: 12:05", "**You arrive at 12:05.** Have a wonderful trip!" Right: "At a quarter past twelve." Tag: "illustration".*

Somebody wants to know when they'll arrive, if their train leaves at nine forty and takes two hours and thirty-five minutes. Two models answer, and you can't see their names. The first one goes through it in neat little steps and wishes them a wonderful trip, and the second one only says, at a quarter past twelve. Which one gets your vote?

**[pause, three seconds]**

*The hand sways between the cards during the pause. Then the left card comes closer, and its third step lights up. A clock face beside it runs from 11:40 through 35 minutes, past 12:05, to 12:15. "12:05" gets a red ring.*

If you liked the neat one, I can see why. But look at its last step, where it adds thirty-five minutes to eleven forty and gets to five past twelve. It should have been a quarter past, so the short answer was the right one.

*The clock shrinks away. New questions drop in above the cards, one after another: "a speech for my sister's wedding", "should I take the job?", "explain it to a child". The answer key of 11.1 opens, and its pages are empty.*

I wrote both of these myself, so that you'd be able to check them. But a lot of what people ask for has no answer key at all. All we can do then is ask people which answer they prefer. So how do you turn a heap of votes like that into a ranking?

**[pause, one second. Title.]**

## 2 · Two out of three

*Three large beads, A, B and C. Between A and B, three votes fly in: two to A, one to B. Between B and C the same. Between A and C a dashed line: "never met", "?".*

Let's take three models and small numbers. When people compare A with B, they pick A two times out of three. When they compare B with C, they pick B two times out of three. Nobody has ever compared A with C, so how often do you think A would win?

**[pause, three seconds]**

*A bar over each pair, split 2 to 1. Then a ladder from C up to B and from B up to A, and each rung says "× 2". The odds grow: 1 to 1, 2 to 1, 4 to 1. Five votes for A against C: four and one. "4 out of 5" in gold.*

It should be more than two out of three, because C is weaker than B. We can count it in odds. From C up to B, the odds double, and from B up to A, they double again. So against C, A should win four times for each time that it loses, and that's four out of five.

*The ladder tips over and becomes the wire of 6.1. The egg's two flags flash up for a moment and give way to A, B and C. The numbers on the wire change from 0, 1, 2 to 0, 120, 240, and the beads stay where they are. Small below: the equation from 6.1, with 400 in it.*

You may have done this once before, with two answers about an egg, on a wire where every step to the right doubled the odds. It's the same equation, but now each bead is a whole model. On the usual scale, a hundred and twenty points double the odds.

*Three beads chase each other in a circle: rock, scissors, paper. The wire tries to hold them, bends, and lets go.*

But do people really vote like that? In rock, paper, scissors, each one beats the next, all the way round, and no line could put them in order. So this is a bet about people, and we ought to check it.

## 3 · The pair behind the curtain

*A grid of twelve by twelve tiles, filling the frame, each lit by its win rate. Corner: "Chiang et al. 2024, Chatbot Arena, Figure 2". Two tiles come forward: "GPT-4 Turbo beats GPT-4: 68%" and "GPT-4 beats Claude 2.1: 59%". The third one is behind a small curtain.*

The people behind a website then called Chatbot Arena, where visitors vote on anonymous answers, published a table of real results in 2024. GPT-4 Turbo had beaten the older GPT-4 in sixty-eight percent of their battles, and GPT-4 had beaten Claude 2.1 in fifty-nine percent. If the bet is right, how should GPT-4 Turbo do against Claude 2.1?

**[pause, three seconds]**

*The two odds multiply: 2.1 × 1.4 = 3.1. A bar fills to 75%. Then the curtain goes up: "76%", in gold, "3,053 battles".*

Multiply the odds, and you get about seventy-five percent. The two had really met about three thousand times, and it was seventy-six.

*The curtain wanders over the grid and covers one tile after another, 21 of them. Each time, a hollow ring (predicted) and a solid dot (seen) land side by side on a scale from 50 to 100%. In the end 21 pairs of ring and dot, nearly on top of each other. "typical miss: 2 points. If every pair were called even: 8". Corner: "our analysis of Figure 2".*

That could be a lucky case, so I tried it with every pair that had met at least five hundred times. I hid its result, and predicted it from all of the others. The typical miss was about two points in a hundred. So people's votes do very nearly fit on a line, and two models that never met still get their places, through the others.

## 4 · Let go of the net

*Twelve beads, large, scattered over the whole frame. Thirty springs shoot across between them. Tag: "illustration".*

With more models, the results won't agree so neatly. So picture a spring between any two that have met, and let the votes decide how long it wants to be. A pair that comes out nearly even wants to be close together, and a pair where one side wins almost always wants to be far apart.

*One spring close up: 60 votes run into it, 30 to 30, and it pulls short. A second: 55 to 5, and it pushes long. More votes, and the wire of the spring gets thicker.*

The more votes there are, the stiffer the spring. Here are twelve models that I made up, with thirty springs between them, all in a tangle. So let's let go.

**[pause, one second]**

*The shot to remember. The net is let go. It swings out, overshoots, comes back. The beads slide past each other from left to right, the springs hum and grow calm, until everything hangs in an order. No words for four seconds.*

**[pause, four seconds]**

*A few springs still tremble, some pulled too long, some pressed too short. 36 dashed lines light up between beads that share no spring.*

Not every spring gets the length it wanted, because no order suits them all, but this is where all the pulls balance out. And that's the ranking. Thirty-six of these pairs have never met, and we can read off what to expect from each of them.

## 5 · How far apart is first from second?

*Under the settled net, the true places appear as hollow rings. The first two beads sit the wrong way round. Tag: "illustration".*

Since I made these models up, I know what the right order is, and the net has put the first two the wrong way round. They're really almost equal, so the luck of the votes decided.

*The net swings again, and again, faster and faster, a thousand times. Each bead leaves a trail that becomes a glowing range round its ring.*

If people voted all over again, the beads would settle in slightly different places. After a thousand rounds, each bead has a range, just like the scores in our last video.

*The twelve ranges shrink and move left, and the real board pours in behind them: 436 short bars in one falling band. Corner: "Arena, text, 24 December 2026, names left out". The first two bars come close, with a bracket: "23 points".*

And here's the real thing. The arena is just called Arena now, and this is its board for text on Christmas Eve 2026, with four hundred and thirty-six models. The one at the top is twenty-three points ahead of the next one. How often would you say it wins, when those two meet?

**[pause, three seconds]**

*A hundred votes fall into two stacks: 53 and 47. Then a slider moves along the gap: 100 points, 64 and 36. 10 points, 51 and 49.*

It's about fifty-three times in a hundred. With a hundred points between them, it would be sixty-four, and with ten points, only fifty-one, which is nearly a coin toss.

*The ranges light up on the board. Two of them slide over each other: "may still differ". Then the seventh bar stretches a band of light over the places 6 to 17, and every bar softens over its own possible places, so that the band blurs but keeps its slope. Only the first bar stays sharp, in gold. The tenth and the three hundredth light up, far apart.*

Then there are the ranges. The arena only counts one model as better than another if their ranges don't touch. That's cautious, because two ranges can overlap and there may still be a difference. By that rule, the model in seventh place could be anywhere from sixth to seventeenth, and only the one at the top has a place to itself. But nobody would mistake the tenth for the three hundredth.

## 6 · What gets the votes?

*The two cards from the beginning, with a crowd of small figures below, each with a ball of light in its hand. Then two piles of pages: long ones with red marks that only we can see, and short, clean ones. Below, two bars for the crowd: 1025 and 970. Corner: "Wu & Aji 2023, Style Over Substance".*

So the net finds out what people vote for. But what is it that they vote for? In 2023, two researchers had answers written with mistakes put in on purpose, and paid several hundred people to compare them. Long answers with serious mistakes came out a little ahead of short ones with none.

*A third pile, long and clean, rises above both. The balls of light fly past the red marks without stopping. Then twenty figures with magnifying glasses, and the first two bars change places: 892 and 1029.*

The best of all were long and correct, so it isn't that people like mistakes. The authors think that most people just didn't check. When twenty experts compared some of the same pairs, they put the short correct ones ahead.

*A smiling card and a plain one. A hundred votes: 64 and 36, and the slider from section 5 snaps to "100 points". Corner: "Arena 2025, sentiment control". Then thumbs rise from the crowd, and with each one the smile on the card grows a little too wide. Corner: "OpenAI, May 2025".*

Tone counts as well. In the arena's own votes, very cheerful answers beat neutral ones sixty-four percent of the time, which is about a hundred points. Some of that may be because better models also happen to be more cheerful. But in 2025, OpenAI took back an update that had made ChatGPT too flattering, and said that the thumbs-up from its users had probably played a part.

*The wire with two model beads. A third bead drops onto it, made of lines of text: "length". Smaller ones follow: "lists", "headings", "bold". A vote for a long answer flies in and splits. Part of the push goes to "length", the rest to the model.*

The arena knows about this, and its remedy is to let style compete too. Length gets a score of its own, and so do lists, headings and bold type. If a long answer beats a short one, part of the credit goes to its length, and the model only gets the rest.

*The board twice, side by side, "without" and "with", joined by 436 threads. More than half of them are steep. Then the neat card from the beginning: its length and its bullets are weighed and taken off, and the red "12:05" is still there.*

Length turned out to matter by far the most. This has been the standard ranking since May 2025, and on the board we've just seen, it moves more than half of the models by over ten places. But it can only correct for what it can count, and nobody counted our wrong arrival time.

## 7 · Is the top one the smartest?

*The board, with its gold bar on top. A question mark settles over it. Behind it, the crowd with their questions.*

So is the model at the top the smartest one? What the ranking says is that people there would most likely pick its answer, if all the answers were equally long and laid out alike.

*The wedding speech, read out in a room full of small figures who light up. Then 160 pairs of cards, and two figures with books beside the crowd: "agree with the crowd: about 3 in 4". "GPT-4 Turbo against Llama 2 13B and GPT-3.5 Turbo". Corner: "Chiang et al. 2024".*

And that's well worth knowing, because if nobody likes your wedding speech, it isn't a good one. The crowd isn't careless either. In 2024, the arena asked experts to judge some of the same battles, and to look up the facts, and they agreed with the crowd about three times out of four. Two experts agreed with each other a little more often, mostly, say the authors, because voters slip up.

*The two cards for the last time. The hand of votes points to the neat one, and behind both cards a real train rolls into a station. The station clock says 12:15.*

So votes can tell you which answer people would rather have. But however the vote about our train had gone, it would still have arrived at a quarter past twelve.

*The clock turns into a plain white lamp beside a terminal window. A bug crawls out of a line of code, a test runs, the lamp goes on. Behind it, hundreds of such windows in a grid. End card: "Next: The Rise and Fall of SWE-bench".*

There are questions, though, where we don't have to ask anybody. If a model repairs a broken program, we can run it, and see whether it works. So what if we built a whole exam out of real bugs, from real projects, where a charming answer gets you nowhere?

---

## For the video description

- **Look back:** in 6.1, why does only the gap between two beads mean anything? And in 11.2, why is the best of many tries usually worse than it looks?
- **Pause and check:** A beats B three times out of four, and B beats C two times out of three. How often should A beat C? (Three to one times two to one is six to one, so six times out of seven.)
- **Predict it:** one model leads another by 240 points. How often does it lose? (120 points double the odds, so it's four to one, and it loses one time in five.)
- **Try it:** cover one tile of the table in Figure 2 of the arena's paper and predict it from the others. Our version is [`springs.py`](experiments/springs.py). The arena's own code is called [Arena-Rank](https://github.com/lmarena/arena-rank).
- **The proper names:** the wire is the *Bradley-Terry model*. The chance that A beats B is 1 / (1 + 10^(−gap / 400)), the usual formula for chess ratings. Where 6.1 doubled the odds with every point, here it takes 400 × log₁₀ 2 = 120.4 points. To get the ranges of the made-up models, we held a thousand new votes from their true places. With real models nobody knows those, so the range has to be worked out from the votes themselves.
- **About the springs:** they're a picture of the equation. Each pair pulls by the votes it got minus the votes that the wire expects, so a spring is at rest when the two match, and it gets softer the further it's pulled. With more votes, it pulls harder. A pair in which one side won every single vote would push without end.
- **How we checked the bet:** we took the win rates and the numbers of battles from Figure 2 of Chiang et al., for twelve models and 66 pairs. We hid one pair at a time and placed all twelve by the other 65. For the 21 pairs with at least 500 battles, the median miss was 1.9 points in a hundred and the largest 5.4. For all 66, many with few votes, it was 2.9. Multiplying two odds for GPT-4 Turbo and Claude 2.1 gives 75.4 percent, hiding only that pair 74.1, and the table says 76. The win rates in the figure are rounded, and the paper doesn't say how it counted ties.
- **The board:** Arena's scores for text, all categories, with the correction for style, published on 24 December 2026. The leader has 1552 ± 10 points, the next one 1529 ± 6. The possible places follow the arena's own rule, which counts how many ranges lie wholly above or below. It's a cautious rule: with it, the typical model has 28 possible places, and a rough test pair by pair, as in 11.2, leaves about 20. The scores and the 53 in 100 are for answers alike in length and layout. The data is from the [Arena Leaderboard Dataset](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset) by Arena, under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We left out the names, rounded the scores and worked out the places. Some of the models are the same one at another setting.
- **One number for everything:** a score is an average over all kinds of questions. The board has separate rankings for mathematics, code or writing, and a model can be ahead in one and behind in another.
- **Long and wrong against short and right:** in Wu and Aji's study, 377 people on Mechanical Turk gave 1,025 points to long answers with about three serious errors, 970 to short correct ones, and 1,091 to long correct ones. Twenty experts turned the first two round: 892 and 1,029. The paper gives no ranges for these scores, and the answers were 50 or 100 words long.
- **Flattery:** Sharma et al. (2023) found in a set of preference data that agreeing with the user's views makes an answer a little more likely to be chosen. People usually preferred a helpful correction to a flattering mistake, but less reliably when the matter was hard. In April 2025, OpenAI withdrew an update of GPT-4o that had become too agreeable, and wrote that signals such as thumbs-up from users had probably contributed.
- **The correction for style:** published in August 2024 and standard for text and images since 16 May 2025. The coefficient for length was 0.25, those for lists, headings and bold type 0.02 to 0.03. The arena itself points out that this comes from watching votes, not from an experiment: long answers may also be better ones. Tone and emoji were studied in April 2025; whether they're part of today's correction, we couldn't find out.
- **Experts and the crowd:** 160 battles, GPT-4 Turbo against Llama 2 13B and against GPT-3.5 Turbo, checked by graduate students at Berkeley. These were rather uneven contests, so the crowd may do less well on close ones. They agreed with the crowd in 73 to 83 percent of cases, and with each other in 79 to 90.
- **Can a ranking like this be bent?** By testing many versions and publishing the best, for one. That story, and the arena's reply, is in 11.2.
- **Who runs it:** it began in 2023 as a project of researchers at Berkeley and elsewhere, under the name Chatbot Arena, later became LMArena, and has been called Arena since 28 January 2026. The company behind it is Arena Intelligence. There are boards for code, images, video and agents, too, and the one for agents isn't based on this kind of vote.
- **Read a page:** page 4 of Chiang et al., where the table stands next to the equation.
- **Papers:** Chiang et al. 2024, *Chatbot Arena*, [arXiv:2403.04132](https://arxiv.org/abs/2403.04132) · Wu & Aji 2023, *Style Over Substance*, [arXiv:2307.03025](https://arxiv.org/abs/2307.03025) · Sharma et al. 2023, *Towards Understanding Sycophancy in Language Models*, [arXiv:2310.13548](https://arxiv.org/abs/2310.13548) · Arena 2024, [*Does Style Matter?*](https://arena.ai/blog/style-control/) · Arena 2025, [*Does Sentiment Matter Too?*](https://news.lmarena.ai/sentiment-control) · Arena 2025, [*Arena's Ranking Method*](https://news.lmarena.ai/ranking-method) · OpenAI 2025, [*Expanding on What We Missed with Sycophancy*](https://openai.com/index/expanding-on-sycophancy/)
