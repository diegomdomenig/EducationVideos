# 10.9 · Using 4% of the Model: Mixture of Experts

- **Draft 2, after the audit, as spoken.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- We trained nothing. The heat map comes from a light simulation with two rules that we put in ourselves, [`experiments/experts.py`](experiments/experts.py), and carries the tag "illustration" from its first frame. Numbers about real models come from their reports and figures, or are our own sums from them. Everything is sourced in [`FACTS.md`](FACTS.md).

**The thread.** A model has 2.8 trillion weights and uses about 4% of them for each word. The obvious plan is to cut the big room beside the river into many smaller ones, the experts, and let a router pick a few for each word. Left alone, that plan ruins itself, because whoever gets the words gets the practice, until two experts do everything. A thermostat evens it out without touching what the experts say. Then comes the turn: at the same cost, many small experts can be combined in far more ways than a few large ones.

**Objects that run through the video**

- **The room of 2.6**, a wall of lamps behind two doors of dark glass. In a sleeping room the lamps stay dim.
- **The wall of rooms.** All the experts of Kimi K3 as one picture: 92 floors, 896 small windows on each. Dark, until a word climbs past and sixteen light up per floor. Sections 1, 6, 7 and 8. Which windows light up is random, and marked as an illustration.
- **The heat map. This is the shot to remember.** 48 words down the side, 16 experts along the top, two bright spots in every row. It starts as scattered stars, collapses into two blazing columns while training goes on, and spreads out again when the thermostat is switched on. Bars above the columns show each expert's share, averaged over 15 steps, with a thin line at the fair share.
- **The thermostat.** A large dial, and later a small arrow per expert, up or down.
- **The kitchen of 4.4 and 10.1**, for the price in section 7.
- **Colours.** Blue is only the river and what's poured into it, gold is a chosen expert (and what surprises), red is too much or waiting.

---

## 1 · Ninety-six percent dark

*Within half a second: close to a dark façade of small slate windows, a blue river climbs, and on every floor sixteen windows light up gold as it passes. The camera pulls back until all 92 floors with their 896 windows each fill the frame. "Kimi K3", "2.8 trillion weights", "16 × GPT-3".*

This is one word climbing through one of the largest open models of 2026. It's called Kimi K3, and it has 2.8 trillion weights, sixteen times as many as GPT-3.

*The climb runs again. A counter for the weights in use stops at 104 billion. Then the whole model as one bar across the frame, with a thin gold slice: 3.7% for this word. The next word climbs, and other windows light up.*

But for this word it uses only a hundred and four billion of them, which is a little under four percent. The next word uses another four percent, partly the same and partly not.

*The river and the windows go out. "96% dark." "Which rooms?"*

Somebody paid to train all those weights. So why would you leave ninety-six percent of them out, and how does a word know which ones it needs?

**[pause, title over the climbing word.]**

## 2 · Don't open every room

*The room of 2.6 fills the frame. Its two glass doors slide apart: the wall of lamps, changing from word to word, a few of them awake.*

Most of a model lives in the rooms beside the river, the MLPs. When we opened one in Part Two, we found a wall of lamps, each checking the river for a pattern of its own, and for a typical word, only about one in six was awake.

*Grey blocks squeeze through the narrow door, one for every lamp. Most reach their lamp, find nothing, and the lamp goes dark again.*

The trouble is that you only find out which lamps stay dark by asking all of them. And every weight we use has to be carried from the memory through a narrow door.

*The wall is cut into eight upright rooms, which move apart. Their doors close, and for each word two of them open.*

So here's a plan that you might have come up with yourself. Instead of one enormous room, we build eight smaller ones, and in front of them we put something that decides, for each word, which two are worth opening.

*The river flows along under eight lists. The scores rise beside the lists, the two best turn gold, their rooms open and pour, one of them more strongly. The next word changes everything.*

This router has one list of weights for each room, and scores the room by how well the river matches its list. The two best ones open, and the higher score pours more strongly.

*"8 experts", "a mixture of experts". Then floors above and below appear, each with eight rooms of its own.*

The rooms are called experts, and the whole thing is a mixture of experts. They're pieces of a single floor, and every floor has its own set.

## 3 · The favourites

*Two or three words pass the router. Then the heat map builds itself row by row: 48 words down the side, 16 experts along the top, two bright spots in every row. Tag: illustration.*

Nobody tells the router which expert is good at what. At the beginning everything is random, and the experts and the router have to learn together. Here's a page of words, one in each row, with sixteen experts along the top, and the two bright spots show where each word goes.

*Bars grow above the columns, with a thin line at the fair share. The two rules appear on plates and leave again.*

This is a small simulation, and I've put in two rules. An expert gets better with every word that it's sent, and the router leans towards experts that have become good. What do you think this picture will look like after a while?

**[pause, three seconds. Then, without a word, the training runs for five seconds: the scattered spots pull together into two blazing columns, and the view closes in on them.]**

*It runs back to the start. One column stands out and is enlarged. A loop with three stations, more words, more practice, higher score, and one bar that grows a little each time round.*

Let's go back and see how that began. This expert got a few more words than the others, by luck. So it had more practice, which made it a little better, and because it was better, the router sent it more words. The others hardly got any, and so they never had a chance to improve.

*Fourteen dark doors and two bright ones. "14 paid for, hardly trained."*

In the end, nearly every word goes to the same two rooms, and we've paid for fourteen others that hardly learned anything.

*Two sets of bars side by side: the simulation with practice counting for a lot, and for less. Then the line in the paper, "This imbalance is self-reinforcing…", underlined.*

I've made practice count for a lot here, so my collapse is about as bad as it gets. But the loop is real. In 2017, Noam Shazeer and his colleagues at Google saw their router settle on the same few experts, and they called it self-reinforcing.

## 4 · The thermostat

*A field of weights, each pulled to both sides at once, white for the next word, red for keeping everybody busy.*

For years, the usual cure was to punish the model a little for being unfair. It works, but now every weight is pulled in two directions, towards predicting the next word, and towards keeping everybody busy.

*A large dial from "too cold" to "too warm". The needle falls to cold and is nudged back, rises to warm and is nudged back.*

In 2024, a group at DeepSeek tried something more like a thermostat. If it's too cold, you get a bit more heating, and if it's too warm, a bit less.

*Three doors, A, B and C, and the words "She poured water from the bottle". "She" shows its three scores and goes to A. The others follow. 4, 1, 1.*

Let's do one by hand, with six words and three experts, and one expert for each word. This first word has scores of 0.8, 0.7 and 0.4, so it goes to A. When all six have chosen, A has four words, and B and C have one each.

*A gold line at two words. "−0.1" above A, "+0.1" above B and C. Our word lights up, with its old scores beside the nudges.*

A fair share would be two. So A was too busy, and we take a tenth off all its scores, while B and C each get a tenth on top. Where does our word go now?

**[pause, two seconds.]**

*The nudges sink into the scores: 0.7, 0.8, 0.5. "She" walks over to B, "poured" to C. 2, 2, 2.*

It has 0.7 for A and 0.8 for B, so it changes its mind. One other word moves to C, and everybody has two. The words that wanted A by a wide margin have stayed.

*"0.7 + 0.1" opens door B. The sum goes, and B pours into the river with 0.7. Then the dial again, from "too few words" to "too many words": its needle swings to and fro, less each time, while the nudges are counted into the thousands.*

The nudge only helps to choose the door. How strongly B then pours depends on the router's own score, 0.7, and no weight gets pulled towards fairness. Then the thermostat counts again, and nudges again, thousands of times.

*The heat map in its collapsed state. Arrows appear under the columns.*

So let's switch it on in our simulation.

**[six seconds without a word: the two columns let go, and the spots spread over the whole field.]**

*Two bars against the line of the fair share: about 6 × without balancing, 1.04 × with the thermostat. Then "still in use in 2026": DeepSeek-V4, Kimi K3, MiniMax-M4.*

DeepSeek tried it on small language models. Without any balancing, the busiest expert had about six times its fair share, and with the thermostat it was within four percent. The model also predicted a little better than with the punishment, and labs were still using versions of this at the end of 2026.

## 5 · Twenty-eight or one thousand, eight hundred and twenty

*Eight doors. The pairs open one after another, and each leaves a gold square below: 28.*

So now all our experts get their share of the work. But were eight rooms a good idea in the first place? If each word opens two out of eight, there are twenty-eight different pairs.

*Every room is cut in half. Four of sixteen light up, in ever faster changes. "4 of 16: how many?"*

Now I'll cut every room in half, so that we have sixteen small ones, and each word opens four of them. That's just as many weights as before, and just as many of them in use. How many combinations do you think there are now?

**[pause, three seconds.]**

*The 28 as a tiny square, and beside it a field of 1,820 squares of the same size. Then a large room of which a word needs one half, and beside it two small ones that fit.*

There are one thousand, eight hundred and twenty. A large room is a package deal, so a word that only needs half of it still has to take the whole thing. With small ones, it can put together something closer to what it needs.

*Six tests with three bars each, for 15, 31 and 63 experts to choose from. Then only the two tests of facts, large.*

Counting combinations doesn't prove anything, but DeepSeek tried it with small models of the same size and cost, cutting the experts finer and finer. The finest cut did best on all six of their tests, and most clearly when the model was asked for facts.

*Mixtral's eight doors, two open. Beside them one floor of Kimi K3, 896 windows, sixteen gold. Then: "MiniMax-M4, December 2026: 4 of 384 · how many to open isn't settled".*

At the end of 2023, a well-known open model called Mixtral still chose two out of eight. Kimi K3 chooses sixteen out of eight hundred and ninety-six.

## 6 · Is there a law expert?

*A corridor of closed doors. Gold name plates drop onto them: Law, Biology, Physics, History.*

It's very tempting to put name plates on these doors, with one for the law expert and another for biology.

*Three rows of eight bars, for papers on physics, biology and philosophy. They slide into each other, and nearly match. Then a page of code as grey blocks, where the spaces at the start of the lines light up.*

The people who made Mixtral went looking, and they were surprised. Papers on physics, on biology and on philosophy were sent to the eight experts in almost the same proportions. What the router did seem to notice were small things, like the spaces at the start of a line of code.

*Sixty-four doors. One lights up: "grandmother", "brother". Two others: "Then", "Therefore". And two more that lean towards scientific papers.*

But that was one model, with eight large rooms. In a smaller one with sixty-four, called OLMoE, its makers found an expert that got many of the words for family members, and others for words like "then" and "therefore". Some also leaned strongly towards one kind of text, such as scientific papers.

*A wide open room. An unfinished formula, and the brackets that close it in gold. The plate "Law?" drops onto the closed door, and is exchanged for "sounds like a patent". Patents, court papers, "inventor".*

And in 2026, a group in Hamburg found one that closes brackets in formulas, and even one that comes close to our law expert. It wakes up in patents and court papers, and pushes words like "inventor".

*The façade again. A word climbs, and sixteen other windows light up on every floor.*

So experts do specialise, but usually in something much narrower than a school subject. And a word doesn't meet one expert, it meets a new handful on every floor.

## 7 · What it costs

*"96% dark, so 96% free?" One word after another climbs and lights other windows. "All kept ready." Then twenty chips, and grey weights fill their memory, one after another.*

So does the other ninety-six percent come for free? It doesn't, because nobody knows which experts the next word will ask for, so all of them have to be kept ready. The published files weigh almost 1.6 trillion bytes, enough to fill twenty of the chips in our kitchen.

*The engine of 10.1 with 295 rivers. Then the crowd as 295 blue points, which scatter: about five at each door.*

And remember the two hundred and ninety-five people who shared one trip for the weights and kept the chef busy. Here they arrive on a floor and scatter to different experts, so each room gets about five of them.

*The points under every door multiply until the frame is full. "56 × as many people."*

To give every door the crowd we had before, you'd need fifty-six times as many people. So a giant like this pays off for somebody with a great many users.

*One enormous ordinary room behind a dashed line: "never built, as far as we know". Then the smaller comparison as bars: 16 billion and 7 billion weights, and below them the arithmetic, 40%.*

Would an ordinary model of that size be better? Probably, but nobody that we know of has built one. What we do have is a smaller comparison from 2024. It took sixteen billion weights to do about as well as an ordinary model with seven. But it did so with forty percent of the arithmetic, and that's the bargain.

## 8 · Back to the wall

*Our word climbs. Its gold slice, enlarged and cut in two: 55.6 billion shared by every word, 48.6 billion in its own rooms. 104.2 billion in all, marked as our own sum. Then the climb goes on.*

So let's watch our word once more. Part of its four percent is shared by every word, such as the attention. The rest is sixteen rooms on each floor, picked by a router that's been kept in balance, so that there's something worth finding behind every door.

*Word after word, and more and more windows stay lit, until the whole wall glows.*

And if you let enough words go by, the whole wall lights up. The ninety-six percent that our word left dark are there for other words.

*The river from close up, with floors to the left and right that all pour into it. The count runs to 92, and the water gets crowded. "How crowded can a river get?" At the last sentence the river fades, and only a dashed outline of its bed is left.*

But I've drawn one thing the old way. In my picture, everything that anybody pours, on more than ninety floors, is added to the same river. How crowded can a river get? The makers of Kimi K3 didn't leave it at that. They rebuilt the river.

**[pause. End card: Next: Rebuilding the River.]**

---

## For the video description

- **Look back:** in 2.6, why can no word see another inside the room? And in 10.1, what did two hundred and ninety-five people do for the chef?
- **Pause and check:** in our example with six words, a word has the scores 0.6, 0.2 and 0.5. Where does it go before the nudge, and where after it? (First to A, then to C, with 0.6 against A's 0.5.)
- **Predict it:** cut the sixteen rooms in half once more and open eight of thirty-two. How many combinations? (10,518,300.)
- **Try it:** [`experiments/experts.py`](experiments/experts.py) draws the heat map in a second. Lower `BEST`, the best possible skill in rule 1, from 2 to 0.3, so that how well a word suits an expert matters more than practice, and see what's left of the collapse.
- **About our simulation:** no network was trained. The two rules are ours, and we let practice count for far more than how well a word suits an expert, so the collapse is quick and nearly complete. With milder settings you get favourites instead of a wipe-out. The bars are averaged over 15 steps, and the page of 48 words is one on which every expert has work once the balance is restored. In DeepSeek's measurement without balancing it was milder. In real training the thermostat runs from the first step and isn't switched on halfway.
- **What the 4 percent counts:** 104.2 billion of 2.78 trillion weights, 3.7 percent, from Table 1 of the report. By our own sum, the experts hold about 2.72 trillion, and sixteen on each of 92 floors come to 48.6 billion. The other 55.6 billion are used by every word: attention, two experts that are always open, the router, the word table and so on. Of the experts alone, a word uses 1.8 percent. One floor out of 93 has an ordinary room.
- **Fine print on K3's experts:** each has 33 million weights, about seven times GPT-2 small's whole room. They work on a copy of the river squeezed to half its width, which is what makes so many affordable. Its way of keeping the balance is a newer kind that works out the right nudge in one go instead of taking small fixed steps.
- **Fine print on the thermostat:** the fixed step in DeepSeek's test was 0.001, not a tenth, after each batch. When training ends, the nudges are frozen. They do decide who gets practice, so they still shape what the experts learn. DeepSeek's later models keep a small penalty beside it. "A little better": perplexity 9.50 against 9.56 for the model with a billion weights, compared with the usual penalty. Without any balancing it was about 9.54, read off the graph, so in that test lopsided experts did little harm to the predictions. A later test by the same lab got the same loss from a penalty that looks at the whole batch instead of single texts, so part of the gain comes from being fair on a larger scale.
- **Fine print on the finer cut:** the models had two billion weights. The comparison is between 15, 31 and 63 experts to choose from, each time with one more that's always open. In the same paper the mixture came close to an ordinary model of the same total size, two billion weights.
- **Fine print on the price:** the 295 is the H100 of 4.4 and 10.1 with weights of two bytes. K3's experts are stored in about half a byte, so its trip through the door is shorter, and it could do with less company than that. Its files are 1.56 trillion bytes. Twenty chips hold the weights and nothing else, no notes and no working space. "Five at each door" assumes a perfectly even spread.
- **Words and tokens:** we say "word" where models use tokens.
- **"A new handful on every floor":** neighbouring words often do go to the same experts, more often than chance (Mixtral, Table 5).
- **DeepSeek-V4** does without a router on its first three floors: there, a fixed rule sends each token to its experts by its number in the vocabulary.
- **Read a page:** page 23 of the OLMoE paper, Table 8: the words that single experts get.
- **Papers:** Shazeer et al. 2017, *Outrageously Large Neural Networks*, [arXiv:1701.06538](https://arxiv.org/abs/1701.06538) · Fedus, Zoph & Shazeer 2021, *Switch Transformers*, [arXiv:2101.03961](https://arxiv.org/abs/2101.03961) · Jiang et al. 2024, *Mixtral of Experts*, [arXiv:2401.04088](https://arxiv.org/abs/2401.04088) · Dai et al. 2024, *DeepSeekMoE*, [arXiv:2401.06066](https://arxiv.org/abs/2401.06066) · Wang et al. 2024, *Auxiliary-Loss-Free Load Balancing*, [arXiv:2408.15664](https://arxiv.org/abs/2408.15664) · Muennighoff et al. 2024, *OLMoE*, [arXiv:2409.02060](https://arxiv.org/abs/2409.02060) · Herbst, Wermter & Lee 2026, *The Expert Strikes Back*, [arXiv:2604.02178](https://arxiv.org/abs/2604.02178) · Kimi Team 2026, *Kimi K3*, [arXiv:2607.24653](https://arxiv.org/abs/2607.24653) · DeepSeek-AI 2026, *DeepSeek-V4*, [arXiv:2606.19348](https://arxiv.org/abs/2606.19348) · MiniMax 2026, *MiniMax-M4*, [arXiv:2612.11484](https://arxiv.org/abs/2612.11484)

## Notes for the recording

- Words to listen to: Kimi K3, Mixtral, OLMoE (written "Olmo E" for the voice), DeepSeek, Shazeer, and "nought point seven" in section 4.
