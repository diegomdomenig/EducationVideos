# 7.7 · Does Reinforcement Learning Teach Anything New?

- **Draft 2, after the audit, as recorded.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- No model was trained or run by us. The two fields of a hundred problems in section 5 are made up and carry the tag "illustration" from their first frame; their chances are exact, computed by [`experiments/illustration.py`](experiments/illustration.py), and the lamps that light up are one typical draw from [`experiments/lamps.py`](experiments/lamps.py). Every other number is from a paper named on screen, and the curves are read out of the papers' own figures by [`experiments/read_figures.py`](experiments/read_figures.py). Sources in [`FACTS.md`](FACTS.md).

**The thread.** A model gets better at maths although its rewards are decided by a coin. We take three suspects one at a time, each with a card that stays in the corner and is turned over at the verdict. The answer (it could do most of this before the training) raises the bigger question about real rewards, and two curves that cross give a first answer, which then has to be taken with care.

**Objects that run through the video**

- **The coin**, large, pale gold, spinning. It lands on answers instead of the calculator's lamp. It returns in every section, and at the end.
- **The ledge.** One tall white column is the untrained model's score, 49. High above it hangs a ledge of light at about 70. The coin's column reaches it, and so, one after another, do others that had no training at all. The column with true rewards goes on above it.
- **The two fields.** Two squares of ten by ten lamps, one for each problem. In the untrained field all hundred glimmer very faintly; in the trained one sixty shine and forty are black. A lamp that has been solved once stays lit. **The shot to remember:** as the tries go by, the dim field catches light all over, until it's brighter than the other one, and the forty black lamps are still black. Each field is one image.
- **The three cards**: the bend, the leaked exam, the way of asking.
- White: the untrained model. Pale gold: the trained one, and rewards. Orange: paid for right answers. Red: errors. No blue.

---

## 1 · The coin

*Sixteen answers to one maths problem hang in the dark, large, working in grey tiles with a result at the end. The checker's lamp from the end of 7.6 hangs above them, dead, and is lifted out of the frame. A great coin spins down in its place, and runs along the row: point, no point, no point, point. Right and wrong results get them alike.*

Here's an experiment that shouldn't work. A language model gets a maths problem and writes sixteen answers, and some of them earn a point, which makes it write more like those, as in GRPO. Only this time, nobody looks at the answers, because every point is decided by the toss of a coin.

*A single white column, "49%", on a floor that runs off to the right: "steps of training". Caption: 500 competition problems.*

Before the training, the model gets forty-nine percent of a maths test right. After three hundred steps with the coin, where would you expect it to be?

**[pause, two seconds]**

*The curve grows out of the column's top. It wobbles for thirty steps, then climbs, and settles at 71. The coin rides on it. Then the curve for true rewards, up to 79. Citation: Shao et al. 2025, Figure 2.*

It's at seventy-one. In 2025, a group in Seattle tried this on a model called Qwen Math, and when they paid it for right answers instead, it got to seventy-nine. So the coin had delivered about three quarters of the gain.

*Two more columns rise out of the dark, "Llama" and "OLMo". The coin rolls over to them, and both sink: 37 to 25, 9 to under 1. Title.*

They gave the same coin to two other models, and those got worse. So what can a model possibly learn from a coin? If we find that out, we'll be closer to an old question: does reinforcement learning teach a model anything new, or does it only bring out what was already there?

## 2 · The first suspect

*Three cards are dealt, face up: "the bend", "the leaked exam", "the way of asking". They shrink into the top right corner, and the first is lit. An answer as a bar of light: the coin pushes it up, then down, and the pushes cancel.*

We've got three suspects, and the first is the training method itself. A coin has no favourites, so an answer that gets pushed up today is as likely to be pushed down tomorrow, and in the long run it should all cancel out.

*Two tall gauges, a rare token and one at 85 percent, each with a line at one fifth more. The rare one is pushed over its line, and there its upward arrow goes out; only the red one is left, and pushes it back. The other token's line lies above 100 percent, outside the gauge.*

Unless something treats the two directions differently, and the bend in PPO does. Once a token has become a fifth more likely than before, praise stops counting, but blame still does, so from there it can only be pushed back.

A rare token gets that far quickly, but one that's already at eighty-five percent never can, because that would take it past a hundred percent. So even a coin gives a small push to whatever the model does most often.

*The model's answers as a hundred small sheets. On 65 of them, lines of code appear among the working. The coin spins above, and more and more sheets turn: 96. Citation: Shao et al. 2025, Section 5.*

And this model does have a habit. In about two out of three answers it writes a little computer program, and those answers are right far more often than the rest. After training with the coin, it was doing that in ninety-six out of a hundred.

*The card grows out of the corner, with the bent line on it. Beside it, two results on a scale that tips to neither side: "no steady gain" and "often better". The card goes back to its corner, half lit.*

So is that our culprit? When they took the bend out, the coin stopped working reliably. But when another group tried the same, it often worked better without, so I'd let this suspect go for now.

## 3 · The second suspect

*The second card lights up. An exam sheet; a shadow covers the end of a problem. The model's cursor blinks at the edge, then writes on, and as the shadow lifts, the two texts lie on each other word for word. (Our own problem, as an illustration.)*

The second suspect is the exam. The problems in this test have been on the internet for years, so a group in Shanghai tried something clever. They showed Qwen Math only the first sixty percent of each problem, and asked it to go on.

*500 problem sheets as a wall, one image. 273 flip to gold. Then the same wall for Llama: 19 flip. Then the new test: none. Citation: Wu et al. 2025, Table 2.*

In more than half of them, it wrote down the missing rest word for word. Llama managed that with one in twenty-six, and on a new test, which came out after Qwen did, the number was nought.

*A machine spits out sums made of random numbers. Two columns: true rewards climb, the coin's trembles and stays. Citation: Wu et al. 2025, Figure 7.*

And when they made up fresh sums that nobody could have seen, true rewards helped a lot, and the coin gave no reliable gain at all.

*The wall with its 273 gold sheets, and in front of it the first column again, 49, with a question mark over the gap.*

That's strong evidence that it had seen the exam. But it leaves something odd, doesn't it? If the model had known those problems all along, why did it get only forty-nine percent before the training?

**[pause, two seconds]**

## 4 · The third suspect

*The third card lights up. The untrained model's column, 49, alone. A padlock closes over it: "no training". A maths problem floats in. Above it, line by line, Latin text writes itself.*

The third suspect is the way of asking, and its clue is tucked away in the appendix of the first paper. They took the model with no training at all, and before each problem, they put a paragraph that has nothing to do with it. It was "Lorem ipsum", the dummy text that printers use to fill a page. What do you think that did to its score?

**[pause, three seconds]**

*The column shoots up: 63, 66, 69. It stops just under the coin's mark. The ledge lights up behind both. A second column rises beside it: "no chat markers, 72". Citations: Shao et al. 2025, Table 5; Wu et al. 2025, Table 4.*

It went from forty-nine to sixty-nine. That's nearly everything the coin had done, and not a single weight had been touched. Not every nonsense text works, but leaving out the markers that turn a problem into a chat got it to seventy-two.

*Coin, Latin, no markers, all standing at the same height. The coin rolls off its column, and the column stays up. The three cards come out of their corner and turn over: "may have helped", "may have helped", "most of it".*

So what did the model learn from the coin? It picked up a habit, but I can't see that it gained an ability, when a bit of Latin does nearly the same. On this test at least, it could already do most of this, and the way it was asked had been holding it back. The other two may have helped to open the door, but what came out had been in the room from the start.

*The fourth column, true rewards, grows past the ledge to 79. Its last stretch glows on its own, with a question mark. Below, two strips of little programs: the coin's fills up to 96 percent, the other thins out to about 40. Citation: Shao et al. 2025, Figure 6, read off.*

True rewards did take it further, though, to seventy-nine, so is that last stretch something new? With the coin, the little programs took over, but with true rewards, they became rarer in the end, so something else seems to happen there. Nobody has settled what, so let's look at other models.

## 5 · A hundred tries

*The field of ten by ten lamps fills the left half, all hundred glimmering at two percent. Tag from the first frame: illustration. Then the second field, right: sixty bright, forty black.*

For that, we need a better test, so here's a made-up example, with a hundred problems, one lamp for each. The untrained model, on the left, has a chance of just two percent with every one. The trained one on the right has become excellent at sixty of them, and gets those right nine times out of ten, but it's lost the other forty.

*"1 try". A flicker passes over both fields. Left, two lamps light up. Right, fifty-four.*

With a single try each, that's two problems against fifty-four. But suppose both of them get a hundred tries, and a problem counts as solved if any one of those answers is right. Who do you think is ahead then?

**[pause, three seconds]**

*The shot to remember. The tries tick up. Right, the last of the sixty light up at once, and then nothing more happens. Left, a lamp here, a lamp there, then all over, like a city at dusk. At 46 tries it goes ahead. At 100: 87 against 60. The forty black lamps stay black.*

It's the untrained one, with eighty-seven to sixty. It goes past the other one after forty-six tries, and keeps climbing, while the trained model never gets any further.

*The fields shrink to two beads, and the beads draw their curves: tries along the bottom, 1, 10, 100, 1,000; problems solved upwards. They cross. Then the made-up curves sink back, dashed, and in the same frame two real ones draw themselves from the paper's figure; the tag "illustration" goes when the dashed curves have gone. New heading: "AIME 2024, Qwen 32B". Citation: Yue et al. 2025, Figure 2, read off.*

My numbers exaggerate, but this is what a group at Tsinghua found with real models in 2025. On a difficult competition, the trained one starts far ahead, with twenty-seven percent against nine. But the lines draw closer, and at just over a hundred tries, they cross. After a thousand, it's ninety for the untrained model against eighty-three.

*The curves step back. Six problems, each a sheet; a reading light passes along them, and five get a tick, the sixth a question mark. Citation: Yue et al. 2025, Appendix C.2 (a 7B model).*

Couldn't that be luck, with a thousand guesses? For a smaller model, the authors read solutions to the hardest problems, and in five out of six, at least one was sound.

*From the start of the trained line, a level beam of light runs to the right until it meets the untrained one, between five and six tries. Two equal counts at its ends: "27%, 1 try" and "27%, 5 to 6 tries".*

You can also read it sideways, because the score that the trained model gets with one try, the untrained one gets with five or six. So a lot of what looks like a new ability is an old one that now comes first time.

## 6 · Two problems

*The right end of the real curves, very large. The gap between them: 90 and 83. Then the axis changes from percent to problems: thirty small sheets, 27 lit on one side, 25 on the other.*

It's tempting to stop here, but have a closer look at that gap on the right. This competition only has thirty problems, so ninety against eighty-three comes down to two of them.

*Three more crossings of the same model: MATH-500, Minerva, Olympiad. The title page of the preprint. Then four gaps as bars, and three of them disappear in haze. Then a field of three thousand points, one image, and a narrow strip of 10 to 17 of them goes out. Citation: Yang 2026, preprint, Table 1 and Section 6.2.*

The same pattern had turned up on other tests, too. But in September 2026, Chen Yang, at Texas A&M, tested four of those models on a thousand problems, and for three of them, the gap was too small to rule out chance.

Then four small models were trained, and given four thousand tries, and all of them ended up behind, by ten to seventeen problems out of three thousand. So the crossing looks real, but small.

*Two identical lamps at 14 of 128. The training runs over them like a wind. One flares up to 105. The other goes out, and on its place the same red tile stamps itself again and again. Citation: Yang 2026, Section 1.*

What I find more interesting is what happens to single problems. Here are two that one of the models found equally hard at first, with fourteen right answers out of a hundred and twenty-eight. After reinforcement learning, it solves the first one a hundred and five times, and the second one never, not once.

*A field of lamps again, now with every lamp changing by itself: most of the dim ones brighten, three go black. Tag: illustration.*

On the whole, the difficult problems got easier, and only two or three in a hundred went dark, usually because the model kept coming back to one wrong answer. That's a price, but a much smaller one than in my example.

## 7 · Two machines

*Six problem sheets, whose lamps light up now and then. Below them, five machines in a row, with a lamp that stays dark, and a question mark. Then the twenty-five machines, and two of them on a belt. Into the first goes "aab", out comes "ab". Into the second goes "ab", out comes "«a»«b»". Tag: our example, their machines.*

All of this was with problems that the untrained model could solve now and then, so what about those it can't? In 2025, another group tested that in a little world of its own, with twenty-five machines that each do one thing to a string of letters. One removes doubled letters, say, and another puts marks around each one.

*The two machines couple up, the output of one feeding the other, with a lamp at the end. Then a chain of five, across the whole frame.*

A model was taught what each machine does, and then it practised with rewards for right answers, on single machines and on two in a row. In the end, it was given five in a row, with machines it had never met in that practice.

*A chain of five runs at the top, and its lamp flashes more and more often. Below it, the tries run from 1 to 1,000, and at each step two columns of lamps grow, white before the practice and gold after it, with one lamp for each percent solved. Together, the columns are the curve: up to 3 lamps and up to 29. Citation: Yuan et al. 2025, Figure 5, read off.*

If the practice had only sharpened what was there, you'd expect the gap to start closing with more tries, but it keeps growing. After a thousand tries, it's three percent before the practice, and twenty-nine after it.

*Two more strings of lamps: "practised on single machines: 4" and "copied correct solutions", far shorter. The second one is on three machines in a row, 3 against 27, and says so.*

Practice on single machines alone brought hardly any gain, and copying correct solutions to the same pairs brought far less, too.

*The coupled chain glows. The coupling between two machines, not the machines, turns gold.*

Is that new? You could say that it knew every machine before. But then, a good deal of what you and I have ever learned was putting together things that we already knew, and I'd be happy to call that learning.

## 8 · What the coin can't tell us

*The coin again, spinning in the dark. Behind it the three pictures in a row, each moving: the ledge, the crossing curves, the chain of machines.*

So does reinforcement learning teach a model anything new? The coin has shown that a better score doesn't prove it, because a model may only be showing what it could do before.

With real rewards and ordinary maths, it mostly seems to get at the first try what used to take several, and a few problems get lost on the way. But where the practice asks for a combination that the model can't manage yet, something does get added.

*A scale of model sizes as towers: 1.5, 7, 8, 32 billion, lit. Then a far taller one behind them, dark, its top out of the frame, and its foot in the fog.*

Nearly all of that comes from models with up to about thirty billion parameters. The group at Tsinghua also tried one commercial model, whose size isn't public, and its lead shrank to almost nothing, but it wasn't overtaken.

To know what the longest training adds, you'd have to compare a thousand tries before and after it, and as of December 2026, I haven't found a lab that has published that for its largest models.

*One of the hundred answers from section 2 comes back, large. A few lines of code, and under them, in the model's own typing: "output: 10.816653826391969". A plug hangs loose beside it: nothing was ever run. Below, the same distance formula once more, by hand, and the final result, 3√13. Citation: Shao et al. 2025, Figure 22.*

There's one thing I passed over, though. Remember the little programs? Nobody was running them. The model typed out the program, and then it typed what the program would have printed, to fifteen decimal places. And then it did the whole sum again by hand, as if the program had never been there.

*The two paths side by side, and the answer above. A light moves from one to the other and can't settle. End card: "Next: Does It Mean What It Thinks?"*

So when a model shows you its working, is that really how it got there?

---

## For the video description

- **Look back:** in 7.2, what's the difference between coverage and the vote? And in 5.8, why does a token stop pulling at the bend?
- **Pause and check:** the untrained model has a two percent chance on every problem. How likely is it to fail a hundred times in a row? (0.98 to the power 100, about 13 percent, so 87 percent of the problems get solved.)
- **Try it:** run [`experiments/illustration.py`](experiments/illustration.py) and give the trained model a chance of one percent on the forty problems it lost. What happens to the crossing? Then, if you trained a small model after 7.5, train it once more with a coin instead of the checker. It's a control that every new reward deserves.
- **Fine print on the coin:** Qwen2.5-Math-7B on MATH-500, 49.4 percent before, 70.8 with random rewards (each answer has a chance of one half), 78.5 with correct ones, after 300 steps of GRPO. Llama is Llama 3.1 8B Instruct, 36.8 before and 11.5 points lower after; OLMo is OLMo 2 7B, 9.0 before and 8.3 points lower after. The general model Qwen2.5-7B gained 16.4 points from the coin. On the smaller Qwen2.5-Math-1.5B, the gain from the coin came later and was smaller.
- **Fine print on the suspects:** without clipping, Shao et al. found no consistent gain, on average over several runs. The first version of their paper (June 2025) left the mechanism open; the second (February 2026, shown at ICML 2026) names clipping. Chen et al. (ICLR 2026) report that switching it off "often results in improvement", and that fewer than 0.2 percent of the tokens ever reach the bend. They also saw gains from random rewards in a strong model of the Llama family, one that had been trained on another model's reasoning, and say that leaked tests can't be the whole explanation. Another group (arXiv:2508.21188) finds that false rewards also work without a leak, as long as the model is already good at the task. And Oertell et al., in a blog post of 2025, found no reliable gain from random rewards; we know that post only through Chen et al., who point out that its settings were quite different.
- **Fine print on the programs:** in the figure, true rewards first raise the share of answers with a program to nearly 90 percent, and then it falls to about 40 by step 200, while the score holds. Read off by eye.
- **Fine print on the leaked exam:** 54.6 percent of the rests were completed exactly by Qwen2.5-Math-7B, 3.8 percent by Llama 3.1 8B, and 0 percent by both on LiveMathBench (May 2025). With the fresh sums, one of two random runs on five-step sums did rise, from about 0.3 to 0.45, and the other didn't; on ten-step sums, both stayed low. True rewards reached about 0.84 and 0.71. Those sums were scored from 0 to 1, by how close the answer came.
- **Fine print on the way of asking:** the Lorem ipsum prompt gave 68.8 percent. The authors say that not every nonsense text helps. 72.2 percent is without the chat template, always taking the likeliest token. And it isn't only this model: Wang et al. 2026 started the answers of a newer one, Olmo 3 7B, with the word "Okay", and it went from 42 to 74.9 percent, against 75 after reinforcement learning.
- **Fine print on the crossing:** the curves are read off Figure 2 of Yue et al.; the paper itself doesn't print these values. A right final answer counts as solved, even if it was a lucky guess, and the answers in this competition are whole numbers from 0 to 999. So the authors took a 7B model, left out the problems that are easy to guess, and read the solutions to the hardest that remained: five of six had at least one sound solution, and the sixth was unclear.
- **Fine print on the thousand problems:** a preprint, by one author, not yet checked by others as far as we know. Half of the problems are from MATH-500, half from another training collection, with up to 128 tries. The 7B model passes the test only narrowly, and no longer once you allow for the number of tests made; the 32B model just misses it (p = 0.050). The four small models start from one with 1.5 billion parameters. They fall behind at around 200 tries and are still behind at 4,096. A fifth, trained by imitation, stayed ahead throughout. On 1,060 new competition problems, two public small models fell behind clearly, and two of 7 billion didn't. The two single problems are from AIME 2024, and the model is ProRL-1.5B.
- **Fine print on the commercial model:** Mistral's Magistral Medium against Mistral Medium 3; its size isn't public. On AIME 2024 it's still slightly ahead after 1,024 tries, 93 to 90 percent; on AIME 2025 the two are level.
- **Fine print on the machines:** the model is Llama 3.1 8B Instruct. The dimmer line is the model after it had been taught the machines and before the practice. The example strings are ours. Copying means repeated training on the model's own correct solutions to the same pairs: on three machines in a row it never got past 2.6 percent, against about 27 with rewards.
- **What we left out:** the "Okay" experiment above, and the slogan "imitation memorises, reinforcement generalises" comes from Chu et al. 2025. A reply by Lin et al. found that imitation keeps up when its examples are varied and show the working. For tasks with tools, Zhai et al. 2026 report an advantage that grows with the number of tries.
- **Read a page:** Table 5 of *Spurious Rewards*, page 26, the one with the Latin.
- **Papers:** Shao et al. 2025, *Spurious Rewards*, [arXiv:2506.10947](https://arxiv.org/abs/2506.10947) · Wu et al. 2025, *Reasoning or Memorization?*, [arXiv:2507.10532](https://arxiv.org/abs/2507.10532) · Chen et al. 2025, *Exploration vs Exploitation*, [arXiv:2512.16912](https://arxiv.org/abs/2512.16912) · Wang et al. 2026, *Base Models Can Reason By Taking a Cue From Training Data*, [arXiv:2610.06851](https://arxiv.org/abs/2610.06851) · Yue et al. 2025, *Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model?*, [arXiv:2504.13837](https://arxiv.org/abs/2504.13837) · Yang 2026, *When Pass@k Crossovers Are Real, and Why*, [arXiv:2609.22547](https://arxiv.org/abs/2609.22547) · Yuan et al. 2025, *From f(x) and g(x) to f(g(x))*, [arXiv:2509.25123](https://arxiv.org/abs/2509.25123) · Chu et al. 2025, [arXiv:2501.17161](https://arxiv.org/abs/2501.17161) · Lin et al. 2025, [arXiv:2510.00237](https://arxiv.org/abs/2510.00237) · Zhai et al. 2026, [arXiv:2604.14877](https://arxiv.org/abs/2604.14877)

## Notes for the recording

- Words to listen to: "Qwen" (kwen), "Llama", "OLMo", "GRPO", "PPO", "Lorem ipsum", "nought" (section 3; it sounds like "not" to the recognisers), "Tsinghua" (ching-hwa), "Chen Yang", "Texas A&M".
