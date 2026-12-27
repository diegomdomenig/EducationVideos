# 6.5 · The Vanishing Constant: DPO

- **Second version, after the audit, and as spoken.** The narration equals `scenes/*.txt`. *Italics* describe the picture.
- Every number about 7 × 8 is ours, computed by [`experiments/balance.py`](experiments/balance.py) and saved in [`data/balance.json`](data/balance.json); it continues the invented toy of 6.2 and agrees with its numbers. The three answers in section 6 are a second invented toy, labelled "illustration". No language model was trained. Sources in [`FACTS.md`](FACTS.md).
- **The picture to remember:** two answers on a balance, each with a sealed crate of the same unknown weight. The crates swell and shrink, the beam doesn't move, and then both come off.
- White: chances. Gold: points, steps and surprise. Red: what's wrong and winning. No blue, except the rivers inside the towers.

## 1 · With a pen

*The three bars of 6.2 with a pen above them. The bar machine runs once: 60, 35, 5 through their factors, then the frame squeezes them to fit 100%. "10 seconds".*

This is the best possible version of our little model on its leash, and working it out took a pen and about ten seconds. Multiply three chances by three factors, and squeeze them until they fit.

*The machinery of a real lab: four towers, the ring, a counter of rounds racing. The pen lies still.*

A real lab gets there with several large models, and a loop that runs thousands of times. So why does nobody use the pen?

*The machine again, stuck at the squeeze: the frame is crossed out. Then the paper, six people, "one page". Title.*

It's because one step in there can't be done for a real model. But in 2023, six researchers at Stanford published a way round it, and the heart of it fits on a single page.

## 2 · Every possible answer

*The egg in its pot. Two answers get their bars, and each is multiplied without trouble.*

Let's try the pen on a real question, how long to boil an egg. Take one answer, look up its chance, multiply by the factor, and that's no trouble at all.

*The frame of the squeeze appears and widens past the edges of the picture. The camera draws back to a landscape of bars.*

Then comes the squeeze, and for that you need the total, of this answer and every other answer that the model could possibly give.

*Notes of nonsense hang above it. "GPT-2: 50,257 pieces".*

And it could give any text at all, even if most of them are nonsense with a tiny chance. GPT-2 picks from about fifty thousand pieces of text at every step.

*A judge flies over the field and lit windows race through it. Three empty tiles: "how long?"*

So suppose we had a judge who could read a million answers a second. How long would it take to get through all the answers that are only three pieces long?

*"4 years".*

About four years.

*With each new tile the whole landscape shrinks into one spot of a larger one: 200,000 years, 10 billion years.*

With one more piece, it's two hundred thousand years, and with five, it's ten billion.

*Hundreds of tiles fill the picture, and a card slides over them: "How long do I cook rice?"*

A proper answer has hundreds of pieces, and after that, somebody asks about rice.

*The ring creeps in small steps through fog towards dashed bars. The total hangs above it as a sealed crate.*

So nobody will ever add up that total, and this is where the loop comes in, because it can creep towards the best model without it.

## 3 · Backwards

*The bar machine runs in reverse. Only "before" and "after" are left, with "? points" over each bar.*

But let's play with our toy a little more, and run it backwards. Suppose I'd only shown you the model before and after, and not the judge's points. Could you work out what they were?

*One more point = × 2.7. The bars turn into heights on a scale of steps.*

The leash gives us a way in. At a beta of one, every extra point paid for a factor of e, so let's call that a step, and count how many steps each answer has grown.

*Flattery grows 1.15 steps, its two coins hang higher, and the gap of 0.85 lights up. Then the same for 56: 0.15 steps, one coin, a gap of 0.85.*

Flattery went from five percent to almost sixteen, which is one point one five steps. But the judge had given it two points, so nought point eight five has gone missing.

*The wrong numbers: 0 points, and yet they sink. "why?"*

Now look at the wrong numbers. They got no points at all, so why did they shrink?

*A heavy frame presses on all three. 0.85, three times.*

It was the squeeze, and nothing else. And they shrank by nought point eight five steps.

*Pressed once more, slowly. Each bite becomes a crate of the same size. points = steps grown + the squeeze.*

The squeeze makes every bar smaller by the same proportion, so it takes the same bite out of all three. An answer's points are the steps it has grown, plus what the squeeze took away.

*The crate alone, with a question mark: the egg, 10 billion years. It gets smaller and larger, and stays shut.*

In our toy, I can tell you that second part. For the egg, it'd take those ten billion years to find out. It may not even weigh much, we just can't open it.

## 4 · The balance

*The points are struck out. Two cards, and people tossing their votes: "this one, or that one?"*

And what did we want the points for? To predict what people choose, and people never gave us any points. They only ever compared two answers to the same question.

*The balance, filling the picture. Each pan gets its steps, 0.15 and 1.15, and a sealed crate to the same scale. A pin holds the beam.*

So let's put two answers on a balance, fifty-six with its nought point one five steps, and flattery with its one point one five, and give each of them its crate.

*"how heavy?" "the same". "how far?"*

Suppose I've no idea how heavy those crates are, except that they're the same. What would I have to find out, before I can tell you how far it tips?

*Silence first, six seconds, with the pin pulled: the beam tips, and both crates swell and shrink together while it doesn't move. Then the answer: "nothing".*

Nothing at all.

*Both crates come off at the same moment. The beam stays where it is.*

It's the same question, so it's the same squeeze and the same crate on both sides, and we can take them both off.

*1.15 − 0.15 = 1 point.*

What's left is something we can read from the model itself, and it's a gap of one point, just as the judge had it.

*The pans become two beads on the wire of 6.1. The whole wire slides, with its "+ ?", and the vote doesn't change.*

And you've seen this before, on the wire that you could slide as far as you liked, because no vote would ever notice. All that the impossible number ever did was to slide the wire.

## 5 · The judge inside

*The paper, with "the partition function cancels" marked, and the crate sinking away under it. Rafael Rafailov. Direct Preference Optimization: DPO.*

In the Stanford paper, that's half a sentence, "the partition function cancels", where the partition function is our total. According to the paper, Rafael Rafailov derived it, and they named the method Direct Preference Optimization, or DPO.

*"a judge" → "the best model", both struck out. The arrow turns round: "any model" → "which judge?" A second of silence.*

But that was the best model for a judge we already had, and now we have neither. So let's ask it the other way round. Take any model you like. Which judge would have been perfectly happy with it, on this leash?

*The scale of steps from section 3, each bar now carrying its own pay: +0.15, −0.85, +1.15.*

We've just worked that out. It's the one who pays every answer for the steps it has grown.

*The tower opens, and a judge works inside it. The paper's subtitle. Votes fly in, and the ring around it goes out.*

So every model carries a judge around inside it, or as the paper's subtitle has it, "Your Language Model is Secretly a Reward Model". And if we change the model until that judge predicts the votes, there's nothing left for the loop to do.

*The frozen start, a cord, and the model. A dial for β: "1 step = β points". It turns, the cord tightens, and the same votes move the model less.*

The leash hasn't gone, either, because we always count from where the model started. And beta says how many points a step is worth, so on a firmer leash, the same votes move the model less.

*Two beads at the same place, 50 and 50. A vote pushes the winner up and the loser down, and below them the layers of the language model light up.*

At the start, nothing has grown yet, so every pair is fifty-fifty. Then a vote comes in, and it pushes the winner up and the loser down, by as much as the model had got it wrong, just as it moved the beads. Only now, the thing we're pushing is the language model itself.

*The machinery of section 1: the ring, the judge and its helper are lifted off, and a stack of pairs is left. Then a wall of a hundred lamps, 58 lit.*

So there's no loop, no sampling, and no separate judge, only a stack of pairs that people have voted on. In a small test of the team's own, people preferred DPO's summaries to the loop's fifty-eight times in a hundred.

*Votes for "What a great question!", and the judge pays for it.*

But if the people who vote enjoy a compliment, so will this judge.

## 6 · The winner that lost

*Arrows, all pointing up: "the winner gets likelier?"*

So it sounds as if every vote makes the winner more likely. Let's check that with a new toy.

*Three bars, tag "illustration": 50, 40, 10.*

This model says "fifty-six" half of the time, "maybe fifty-six" forty percent of the time, and in the last ten, "definitely fifty-four".

*"wins" and "loses". A band above shows the predicted vote as it climbs from 1 to 1 to 10 to 1. Curtains cover the bars. "56." = ?, and three seconds of silence.*

People like the plain fifty-six better than the maybe, so we train on that one pair until the wire predicts ten votes to one. What happens to the plain fifty-six?

*The curtain opens: 56 rises a little, turns, and sinks to 32.*

It drops from fifty percent to thirty-two.

*Maybe 56 has 3. The last curtain opens: "Definitely 54!", 65, red.*

The gap is exactly what we asked for, because the maybe has dropped even further. But a vote says nothing about anything outside the pair, and the definite fifty-four now has sixty-five.

*First with three knobs, where the winner rises. Then one shared knob, "how sure it sounds", with threads to all three bars.*

If every answer had a knob of its own, that couldn't happen. But in a model, the same numbers write all of the answers, like the ferret that learned from the cat. Our two only differed in how sure they sounded, so that's what the model learned, and another answer sounded even more certain.

*Two answers that are alike, with a third one waiting; then two that clearly differ, where the winner rises.*

So it takes two answers that are very alike, and a third one waiting to profit. When the two clearly differ, the winner usually does rise.

*Llama 3 8B and 370 requests, each a pair of small tiles. White refuses, red helps. 262 pairs are white on both sides.*

But it happens in real models, too. A group at Princeton wanted a small Llama 3 to refuse more dangerous requests. The model wrote two answers to each request, and a refusal always won over an answer that helped with the dangerous thing. But most of the time, both of them were refusals.

*"refuses 74%" sinks to 33%.*

Before the training, it refused seventy-four percent of those requests, and afterwards thirty-three.

*Only a few pairs stay lit. The bar rises to almost 100%, tagged as read off Figure 3.*

When they kept only the pairs that were the least alike, it went up instead, to almost a hundred.

## 7 · Nobody's listening

*The model says "Definitely 54!". In the loop, the judge hears it and strikes it out. With DPO there's a stack of pairs, and the model goes on saying it.*

And notice who would have caught our definite fifty-four. The loop keeps sampling what the model says now, and a decent judge would have marked it down. DPO, on a fixed stack of pairs, never hears a word of it, and that's what you give up.

*The balance, with the loop on one pan and DPO on the other. It sways, then tips to the loop.*

How much that matters is still argued about. In 2024, a team around Tsinghua University tuned the loop with great care, and it beat plain DPO every time they compared the two.

*Two walls of a hundred lamps: 15 to 22 for the loop, 15 to 0 for DPO, and 3 with fresh pairs.*

On hard programming contests, the loop could run the real tests, and it raised the model's score from fifteen percent to twenty-two. DPO, on ready-made pairs, solved nothing, and with fresh pairs, only three percent.

*The balance tips the other way. Then the winners as gold balls, sinking, and held up by lifebelts.*

But in the same year, Meta tried both for its large Llama 3 models, and found that DPO needed less computing and did better. They'd changed it a little, though, to keep the winners from sinking.

*A track: first the stack of pairs, then the ring with a calculator in it. The model rides along it.*

So DPO made it far simpler to learn from votes, but it didn't put an end to the loop. Another recipe from that year uses DPO first, and then the loop, for tasks where a program can check the answer.

## 8 · What a vote asks

*The pen in front of the endless landscape, a light racing through it.*

So why does nobody use the pen? Because it asks how good this answer is among all the answers there could ever be.

*The landscape goes dark, and the balance stands in front of it. The crates swell, shrink, and come off.*

A vote asks a much smaller question, which of these two is better, and for that, everything we couldn't know was the same on both sides.

*A row of people tossing votes. "why?" Then a page of written rules. End card: "Next: Written Principles".*

But every one of those votes still has to come from somebody, one click at a time, and a click doesn't say why. So could a model learn its values from a page of written rules instead?

---

## For the video description

- **Look back:** in 6.1, what happened when we slid the whole wire? And in 6.2, why did all three answers end up worth exactly the same?
- **Pause and check:** in the 7 × 8 toy, the wrong numbers went from 35 to 14.9 percent. How many steps is that, and what do you get when you add the crate? (−0.85 steps, plus 0.85 is 0 points, which is what the judge gave.)
- **Try it:** derive the loss yourself with three lines and a pen. Then train on one pair, and plot the chances of both answers, and of a third one, as you go. Ours is [`experiments/balance.py`](experiments/balance.py).
- **The formula:** the best model is π(y) = π₀(y) · exp(r(y)/β) / Z. Turned round, r(y) = β · log(π(y)/π₀(y)) + β · log Z. The chance that the winner w beats the loser l depends only on r(w) − r(l), in which β · log Z cancels. DPO makes the votes as likely as possible: minimise −log σ(β · log(π(w)/π₀(w)) − β · log(π(l)/π₀(l))).
- **Fine print on the crate:** at another β, a step is worth β points. In the toy, the crate weighs ln 2.35 = 0.85. It may well be light: its weight always lies between the lowest and the highest score. What's enormous is the work of finding it. You can estimate the total from samples, but the paper calls that expensive. PPO's loop never needs it.
- **Fine print on "the best model":** the balance is exact for the best possible model. A real one, trained on a limited number of votes, only gets somewhere near it, and with a vote that nobody ever contradicts, the gap would go on growing for ever. The fifty thousand pieces are GPT-2's 50,257, and we count answers of exactly three, four and five pieces.
- **Fine print on "every model carries a judge":** for any model there is a judge for whom it is the best one possible on this leash, the one who pays β points for each step an answer has grown. That's the key insight of the paper's section 4. It doesn't say that this judge is a good one.
- **Fine print on the illustration:** the three answers share one knob, set to 0, 1 and 2, and we stop when the winner has gained a factor of ten on the loser. The plain 56 first rises, to 56 percent, and it's back at 50 when the gap has reached 4 to 1. It needs two answers that are nearly the same, and a third that already has some chance: had "Definitely 54!" started near 1 percent, the plain 56 would have risen to about 78.
- **Fine print on the papers:** the 58 percent come from a small test by volunteers, mostly Stanford students: about 272 judgements on 150 sampled pairs of summaries, two raters each, with ties left out, for models with 6 billion parameters at different sampling temperatures (0.25 and 0). In Razin et al., the model is Llama-3-8B-Instruct. The refusal rates, 74.4 and 33.4, are on the requests it was trained with, and the second is a mean of three runs that differed a lot (the error bar in their Figure 3 spans roughly 26 to 46). Gemma-2B-IT fell from 80.5 to 54.8. The pairs that were kept were the 5 percent least alike by the authors' own measure; "almost 100" is read off that figure. In Xu et al., the contest is CodeContests, with ten submissions chosen from a thousand attempts, and the model has 34 billion parameters. The loop's judge was the real tests, not a guess, and DPO with fresh pairs got 3.2 percent. Meta added a term to DPO's loss that keeps the chosen answers from becoming less likely, and its report gives no numbers for the comparison. The recipe with DPO first and the loop second is Tülu 3.
- **Read a page:** page 4 of Rafailov et al. The whole derivation fits on it.
- **Papers:** Rafailov et al. 2023, [*Direct Preference Optimization: Your Language Model is Secretly a Reward Model*](https://arxiv.org/abs/2305.18290) · Razin et al. 2024, [*Unintentional Unalignment: Likelihood Displacement in Direct Preference Optimization*](https://arxiv.org/abs/2410.08847) · Xu et al. 2024, [*Is DPO Superior to PPO for LLM Alignment? A Comprehensive Study*](https://arxiv.org/abs/2404.10719) · Llama Team 2024, [*The Llama 3 Herd of Models*](https://arxiv.org/abs/2407.21783) · Lambert et al. 2024, [*Tülu 3: Pushing Frontiers in Open Language Model Post-Training*](https://arxiv.org/abs/2411.15124)

## Notes for the recording

- Words to listen to: "Rafael Rafailov", "Tsinghua", "a pen and about" (section 1), "They'd changed" (section 7), "DPO", "beta", "GPT-2".
