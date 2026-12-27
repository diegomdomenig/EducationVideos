# 8.4 · The Network That Reinvented the Clock: Grokking

- **Draft 2, after the audit, as recorded.** 1,558 words, about seven and a half minutes. *Italics* describe the picture.
- No network was trained or run by us. The rings, hands, waves and discs are built from cosines and sines and carry the tag "computed, not trained". Curves, tables of right and wrong answers and the thicket are drawn by hand around moments given in the papers, and carry the tag "illustration". Sources and sums in [`FACTS.md`](FACTS.md).

**The thread.** A tiny network knows its sums by heart, fails at all the others, and thousands of rounds later gets them right. Inside, its numbers sit on several rings with different steps, and the answer is the one hour where all the waves have a crest. The waves could already do the sums while the whole network still got them wrong, so the leap was only sudden from outside. How it combines the two hands, by turning them or by laying them end to end, is still argued about.

**Objects that run through the video**

- **The great clock.** 113 lights and one hand. It opens the video and closes it. Its small sister has the usual twelve hours.
- **The table.** All 12,769 sums as one square image. White is right, red is wrong, dark is not asked.
- **The waves.** The scores of all hours, first round the dial, then unrolled into a strip. **Five waves whose crests lock at nine: this is the shot to remember.**
- **The thicket.** What the network learned by heart, as a grey tangle over the gold waves. It can be lifted off.
- **The disc.** All pairs of hours as one image, a ring when the hand is turned and a disc when the hands are laid end to end.

---

## 1 · Seventeen plus a hundred and five

Seventeen plus a hundred and five makes nine. That's correct, as long as you do it on a clock with a hundred and thirteen hours, where you start again from nought once you've been all the way round.

*The great clock fills the right half, the sum stands large on the left. The hand goes to 17, turns on by 105 past nought, and stops at 9 in gold.*

There are nearly thirteen thousand sums like this one, and a small network was shown thirty percent of them, over and over again. To the network, seventeen and a hundred and five are only names, and nobody told it that there's a clock.

*All 12,769 sums as one square. Thirty percent light up. 17 and 105 turn into two signs without meaning.*

After about fourteen hundred rounds it knew all of its sums by heart, and on the others it was hopeless. You'd normally stop there, because it seems to have learned its answers and nothing else.

*The rounds count up to 1,400, the shown sums turn white. Then the others are asked, and the table goes red. A large "stop?".*

But if you leave it running, it goes on failing for thousands of rounds, and then, somewhere around ten thousand, it gets nearly everything right, including the sums it has never seen.

*The counter runs on, a few more turn white, and near 10,000 nearly all of them do. Then the same as two curves (illustration).*

People noticed this at OpenAI by accident, on a very similar task, because somebody had left the training running. They called it grokking, after a science-fiction word for understanding something through and through. So what had it understood?

*An office at night, one screen still on, the table on it turns white by itself. The word "grokking". The title.*

## 2 · A dial of its own

Neel Nanda, whom we met over the Othello board, took one of these networks apart with four colleagues. For each hour, it keeps a list of a hundred and twenty-eight numbers, which look like noise. If you had to do sums like ours, how would you arrange them?

*The lists of all 113 hours as a wall of noise. One list steps forward: 128 bars. Then 113 points that turn in space. PAUSE two seconds, the cloud keeps turning.*

Seen from the right side, they lie on a ring. Nobody had mentioned circles, and the network had made itself a dial.

*The points swing into a perfect ring (computed, not trained), which becomes a dial.*

Let's do a sum on it, with only twelve hours to keep things small. For ten plus seven, you put the hand on ten, turn it on by seven hours, and it stops at five.

*The small dial: hand on ten, on by seven, five in gold.*

But a network can't look at a dial and see where the hand is pointing. What it can do is give every hour a score, namely the shadow that the hand casts in that direction. Five gets the full shadow, which is one. Four and six get a little less, and the hours on the far side come out below zero.

*The same large dial. The hand's shadow on the ray of every hour, and the scores as pillars on an inner circle.*

And if you go round the dial and join up all the scores, they make a wave, with its crest at the answer.

*The inner circle opens at the top and unrolls into a strip. A line joins up the pillars: a wave.*

## 3 · A faster hand

On the great clock, though, that wave is in trouble. If nine gets a score of one, then eight and ten get nought point nine nine eight, and the smallest wobble would tip it into the wrong answer. We've had this problem before, with the places of words, where a slow hand couldn't tell neighbours apart. So what would you do?

*The wave of the great clock, then close up: 8, 9 and 10 as three pillars of nearly the same height. They shake, and 10 is ahead, in red. Three dials with a slow hand that look alike. "What would you do?" PAUSE three seconds.*

You could add a faster hand, and let it turn five hours for every one. On its dial, one sits at five o'clock, two sits at ten, three comes round to three, and so on until all twelve have a place.

*Two dials. When the left hand moves one hour, the right one jumps five, and leaves the number there.*

It looks like a mess, so would you trust it with our sum? Ten has landed at two o'clock, and seven at eleven. So start at two, and turn on by eleven hours. Where does the hand stop, and which number lives there?

*The jumbled dial, large. The hand starts at two and turns on. PAUSE three seconds, it creeps on.*

It stops at one o'clock, and that's where the five sits. Ten steps and then seven steps are seventeen, and twelve of them, however many hours each one is, bring you back to where you began. So seventeen steps always end where five do.

*It stops at one o'clock, and the five there turns gold. Then the same as steps, drawn as a star: seventeen, twelve, and five more.*

But look at where the neighbours went. On this dial, four and six are nearly opposite five. So if we add up the scores from both, five gets one from each, which makes two. Four got nought point eight seven on the first dial, and exactly as much below zero on the second, so it's left with nothing.

*Four and six light up far from five. The scores of both dials as two rows of pillars, which slide together.*

None of the others gets more than one. So two poor clocks have made one good one.

*The dashed line at one: only the five is above it.*

## 4 · Five waves

And the network had come up with that by itself. Out of fifty-six possible steps, it works with five. On one ring, each number is fourteen hours on from the last, and the others have steps of their own.

*56 pillars, five of them gold: 14, 35, 41, 42, 52. A hand that jumps fourteen hours at a time weaves a ring of threads, then all five rings.*

So let's give all five our sum, seventeen plus a hundred and five. The first wave has fourteen crests, all nearly equally high, and the others are just as undecided. Is there any hour where they all agree?

*The first wave under "17 + 105", then all five lie below one another. A line of light searches for the hour. PAUSE two seconds, music.*

There's exactly one, and it's nine. It scores a full five, while the next best only gets about two point six.

*The shot to remember. The line stops, five crests lock at nine. Below, the sum of the five at every hour: 5 against 2.6.*

That was our own calculation, but the team tested it on the network. When they threw away everything in its scores except for those five waves, it was even a little surer of its answers. And when they shut off the waves and kept the rest, it did no better than guessing.

*The network as a grey thicket with five gold waves, beside it the table. The thicket goes, the table is whiter still. The waves go, the thicket stays, and the table is red.*

## 5 · What the silence hid

So what was happening in those thousands of rounds, when so little seemed to change? Now that the team knew the five waves, they could go back to earlier stages of the training, take them out, and see whether the network still knew its old sums.

*The two curves with the quiet stretch lit up and a question mark. A marker runs back to 1,400.*

At fourteen hundred rounds, that did hardly any harm. But from there on it hurt more and more, so behind a perfect score, the network was steadily moving over from its crib sheet to the waves.

*The waves are lifted out of the thicket. At 1,400 rounds the old sums stay white. The rounds run on without the waves, and more and more of the old sums turn red. Then the thicket thins and the waves grow (illustration, after Figure 7).*

Then they tried it the other way round, and kept nothing but the waves. After about nine and a half thousand rounds, those alone could already do the sums, while the whole network still got the new ones wrong. So the answer was in there, and the remains of the crib sheet were drowning it out.

*The other way round: the thicket is lifted off, and the new sums turn white. It's put back, and they turn red. Once more.*

What tips the balance is weight decay, the little bit by which every weight shrinks after every step. Thousands of separate answers take a lot of weight, and five waves take very little. So as the team reads it, weight decay favours the waves while they grow, and in the end it clears away the rest.

*A pair of scales: thousands of small weights against five waves. Everything shrinks a little at each step. The thicket's side sinks, then it's cleared away.*

Without some pressure of that kind, their network never got there. It isn't the only road, though. In 2025, a group at Imperial College changed how the scores become chances, and got the leap with weights that kept growing.

*The curve that stays at the bottom. Then Prieto et al.: nine bars of scores turn into bars of chances, and a leap with weights that grow.*

So what looks like a leap from outside had been on its way inside for thousands of rounds. But to see it coming, you'd have to know which waves to watch, and they only knew that from the finished network.

*The leap, and under it the waves that had been growing all along. Then 56 trembling pillars, and five of them rise, slowly at first.*

## 6 · Turned, or laid end to end

There's one step that I've hurried past. I keep saying that the hand gets turned, but all the network has is two hands, each written as how far up and how far across. To turn one by the other, it would have to multiply those numbers, and what a network does most easily is add. So what do you get if you just lay the two hands end to end?

*Two hands with their numbers for up and across. A large times sign, then a plus. PAUSE two seconds, the second hand moves to the tip of the first.*

For ten and seven, you get an arrow that points halfway between them, to half past eight. Double that, and you're at seventeen hours, which is five o'clock. Twelve and five point exactly the opposite way, to half past two, and twice that is five as well. So all the pairs that make five lie on one straight line through the middle, and every other answer has a line of its own.

*Ten and seven give half past eight, doubled it's five. Twelve and five give half past two. All pairs that make five on one gold line, then a line for every answer.*

In 2023, Ziqian Zhong and his colleagues at MIT found networks that seem to work this way, and called it the pizza, as opposed to the clock, which turns its hands. You'd get the clock, they said, if the network has real attention, because that's where it can multiply, and their two examples behaved quite differently.

*All 12,769 pairs twice: turned, they're a ring, laid end to end, a disc. Attention, and MIT's test: 33% and 99%.*

Then a group in Montreal opened MIT's own example of a clock, and in its first layer of neurons, they found the pizza. By their measure, the two kinds are nearly the same, and a pure clock doesn't come about by itself. I know of no published answer from MIT.

*MIT's clock is opened, and the ring spreads out into a disc. Then thirty-two discs. "No published answer known".*

I promised you a network that we could follow all the way to the answer, and we nearly can. In those that people have managed to read, there are rings at the start and waves at the end, and what's still being argued about is the step in between.

*Three boxes: rings, a cloud that can't decide between ring and disc, waves. A question mark over the middle.*

## 7 · And the large ones?

You may hear that large language models learn like this, first by heart, until one day it clicks. But that long wait shows up best with a small table, shown again and again. With sixty percent of the sums instead of thirty, there was no wait at all. And a language model sees most of its pages about once, so I wouldn't expect one great click there.

*The leap with "language models too?". The small table, again and again. With 60 percent the curve goes up at once. Pages that stream past.*

But the rings do turn up. In 2025, two researchers at MIT found that three mid-sized language models keep numbers on rings as well, including one with ten steps to a turn, as you'd want for the last digit. They think that these models add like a clock, though they couldn't pin down how the hands get combined, either.

*Numbers 0 to 99 on a coil with ten to a turn. Seen from above it's a dial with the last digits. Two hands and a question mark.*

So that's how a network that has never seen a clock gets from seventeen and a hundred and five to nine. It built its own dials, several of them, because one wasn't enough, long before anybody could tell.

*The great clock once more, with its scores round it. One wave after the other joins in, until only nine stands out.*

So far, we've mostly been reading what's in there. But if a direction inside a network means something, you could also push along it, while the network is talking to you. What would it say?

*The hand is pushed on, the gold spike goes with it, and the network starts to say something. "Next: Steering a Model from Inside".*

---

## For the video description

- **Look back:** in 2.8, why does a row of clocks need slow hands as well as fast ones? And in 8.1, what did it take to show that a model uses its ring of weekdays?
- **Pause and check:** on the second small dial, where each number is five hours on from the last, work out eight plus nine. (Eight sits at four o'clock, nine at nine o'clock. Four plus nine is thirteen, so one o'clock, and that's where the five lives.)
- **Predict it:** what would happen on a twelve-hour dial with a step of six hours? (All the even numbers land on twelve o'clock and all the odd ones on six, so that ring can only tell even from odd. With 113 hours, a prime number, no spacing does that.)
- **Try it:** add up five cosines, cos(2π · k · (9 − c) / 113) for k = 14, 35, 41, 42 and 52, and plot them for c from 0 to 112. Then try other spacings, or only three of them, and see how well the crest stands out.
- **Fine print on the network:** one layer, no normaliser, 128 numbers for each hour, 512 neurons, trained on 30 percent of the 12,769 sums at once in every round, with strong weight decay. The hours run from 0 to 112. Four other runs memorised at about the same time, but leapt at different times and settled on other spacings, three or four of them each. The leap isn't a single step, either: in the paper's Figure 2 the share of right answers creeps up first, and then climbs over a few thousand rounds.
- **Fine print on the holiday:** Quanta Magazine tells it as a holiday, MIT Technology Review as experiments left running for days instead of hours. The film says "somebody had left the training running", "by accident", which both agree on. The paper doesn't mention it. OpenAI's network had two layers and mostly worked with 97 hours. In the paper's most dramatic case, division, the wait was about a thousand times as long as learning by heart.
- **Fine print on the waves:** we give all five the same strength, and in the network they aren't quite equal. The runners-up in our sum are the hours 25 and 106. "A little surer" means that the loss fell by 70 percent, from a tiny value to a tinier one. "No better than guessing": a loss of 5.27, where blind guessing gives 4.73. The network's five steps are 14, 35, 41, 42 and 52.
- **Fine print on the silence:** the three stretches, up to 1,400, 9,400 and 14,000 rounds, are the authors' reading of one network, and four other runs look alike with other times. "Only the waves" is the paper's restricted loss: it's already near 0.01 at about 9,400 rounds, while the loss of the whole network on new sums is still above 1 (read off Figure 7). That weight decay favours the waves and clears up the rest is their interpretation. Without it, or something like it, the waves didn't form at all. In place of weight decay, dropout worked for them in some settings. Prieto et al. trace the wait to scores that keep growing without changing any answer, until the arithmetic breaks down.
- **Fine print on clock and pizza:** the MIT team worked with 59 hours. Only about a third of its one-layer networks had clean rings by its strict test, and it left the others for later. Their two tests came out at 33 percent for the clock against 99 for the pizza, and at 0.85 against 0.17. With an odd number of hours, no two are exactly opposite, only nearly. The doubling is done roughly, by the bends, and the score is lower the further apart the two hands are: that's the pizza's weak spot, because opposite hands cancel. On the great clock other rings can help out. Take two numbers four hours apart. On the ring with step 14 their hands nearly cancel (0.01 of the full length), while on the ring with step 52 they give 0.88. The Montreal group (McGill and Mila) downloaded MIT's own clock model with its 59 hours and looked at what goes into its first layer of neurons. It also compared 703 one-layer networks of four designs. "Nearly the same" is by its own measure of shape: in its appendix, one of MIT's older tests still separates one design better than the others, though neither test always does. What it finds in the first layer is the added hands; later layers can still make a clean circle out of them. We found no published answer from the MIT team.
- **Fine print on large models:** the three are GPT-J, Pythia 6.9B and Llama 3.1 8B. The authors do speak of the clock method, but say they can't isolate the turning itself, and that it could be one method among several. Another group describes arithmetic in such models as a bag of small rules of thumb. A 2025 study of one language model's training reports delayed learning in patches, at different times for different kinds of text, and not one leap.
- **Who tells it too:** Welch Labs has a film on this network, and it's well worth your time. Our addition is what came after, the pizza and the argument about it.
- **Read a page:** page 9 of Nanda et al., "Phases of grokking".
- **Papers:** Power et al. 2022, *Grokking: Generalization Beyond Overfitting on Small Algorithmic Datasets*, [arXiv:2201.02177](https://arxiv.org/abs/2201.02177) · Nanda et al. 2023, *Progress Measures for Grokking via Mechanistic Interpretability*, [arXiv:2301.05217](https://arxiv.org/abs/2301.05217) · Zhong et al. 2023, *The Clock and the Pizza*, [arXiv:2306.17844](https://arxiv.org/abs/2306.17844) · Moisescu-Pareja et al. 2026, *On the Geometry and Topology of Representations: The Manifolds of Modular Addition*, [arXiv:2512.25060](https://arxiv.org/abs/2512.25060) · Prieto et al. 2025, *Grokking at the Edge of Numerical Stability*, [arXiv:2501.04697](https://arxiv.org/abs/2501.04697) · Kantamneni & Tegmark 2025, *Language Models Use Trigonometry to Do Addition*, [arXiv:2502.00873](https://arxiv.org/abs/2502.00873) · Nikankin et al. 2025, *Arithmetic Without Algorithms*, [arXiv:2410.21272](https://arxiv.org/abs/2410.21272) · Li et al. 2025, *Grokking in LLM Pretraining?*, [arXiv:2506.21551](https://arxiv.org/abs/2506.21551) · [Quanta Magazine, 12 April 2024](https://www.quantamagazine.org/how-do-machines-grok-data-20240412/)

## Notes for the recording

- Words to listen to: "nought" (1a), "Neel Nanda" (2a), "surer" (4d), "Ziqian Zhong" (6c, dzih-chyen jong), "grokking" (1e).
