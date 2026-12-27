# 4.2 · Two Labs, One Curve: Kaplan vs Chinchilla

- **Draft 2, after the audit, as recorded.** Narration is plain text, word for word that of `scenes/*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- We trained nothing. The dots and slopes of sections 4 to 7 are those of Porian et al. 2024, Figure 1, read out of the paper's own drawing by [`experiments/porian_fig1.py`](experiments/porian_fig1.py) into [`data/porian_fig1.json`](data/porian_fig1.json). The sums are in [`experiments/arithmetic.py`](experiments/arithmetic.py), the sources in [`FACTS.md`](FACTS.md). Clouds, balls and valleys that no paper drew carry the tag "illustration".

**Objects that run through the video**

- **The slab.** 4.1's sheet, turned a quarter: its height is the size of the model, its width is the amount of text, its area is the bill.
- **The chart.** Budget across, best model size up, every gridline ten times more. One dot is the bottom of one valley.
- **The lever, the shot to remember.** The fitted line is a long glowing beam. When the short end lifts a little, the long end comes down through the whole frame.
- **The four suspects.** A dial that turns down (the cooling), a word table (the counting), a ramp (the warm-up), a pile of pages (the text in each step).
- OpenAI is copper, DeepMind silver. Gold is the line being tested, or the surprise. Red is for the slip, and for the four tests that Chinchilla lost.

---

## 1 · Two answers

*A thousand small lights pour together into one slab, "one budget". It splits in two. The left copy is pulled up into a needle, 800 billion, while the camera steps back; the right one stays low and broad, 70 billion.*

Here's one budget, all the computing that DeepMind spent on its largest model in 2021. Ask OpenAI's rule what to build with it, and it says a model with eight hundred billion parameters. Ask DeepMind's own rule, and it says seventy.

*Two clouds of runs, each with its line (illustration). The lines meet at the small end and part at the large one, × 12.*

Both teams had trained a whole range of models and drawn a straight line through their results, and both had been careful. So how do you end up more than ten times apart?

*The title over a shelf with four objects in shadow, which light up one after the other.*

This is a detective story, with four suspects, and you'll get to pick one before the evidence comes in.

## 2 · Tall or wide

*4.1's sheet, with the model across, makes a quarter turn. Its sides get their new names.*

Last time, a budget was a sheet, with the parameters across and the tokens down. Let's turn it a quarter, so that the model is the height, because that's how it'll be on our chart. The area is still the bill.

*One slab of area 1 becomes two of area 10: ×5.4 by ×1.9, and ×3.2 by ×3.2.*

Now somebody gives you ten times as much. OpenAI's rule says to make the model about five times bigger, and to read not quite twice as much text. DeepMind's stretches both sides by the same amount, a bit more than three times.

*Both lines on the chart. One gridline to the right, and an arrow shows how much each climbs: 0.73, 0.50.*

On a chart where every gridline means ten times more, each rule is a straight line. For every gridline you go to the right, OpenAI's climbs almost three quarters of one, and what's left goes into text. DeepMind's climbs half a gridline, so it splits the money evenly.

*The skyline, to scale, on the same narrow width of text: GPT-3, Jurassic, Gopher, Megatron-Turing. Source: Hoffmann et al. 2022, Table 1.*

"Big models may be more important than big data," the OpenAI team wrote, and for two years that's how the largest ones were built. They grew from a hundred and seventy-five billion parameters to five hundred and thirty, while most of them read about the same three hundred billion tokens.

*Gopher's tower pours into a low, broad slab. Then a wall of tiles, one per test, turns gold in a wave: 51 gold, two grey, four red.*

Then DeepMind took the budget of Gopher, its model with two hundred and eighty billion parameters, and spent it on one a quarter of the size, which read more than four times as much. They called it Chinchilla, and it beat Gopher on nearly every test they gave it.

*The chart again. The steep line trembles.*

So the flatter line looks like the better advice, and something must have tilted the steep one.

## 3 · Four suspects

*The four objects, each under its lamp in turn. The cooling: one long plan, with the short runs read off while the steps are still large. The word table drops out of the count.*

Here are four things that OpenAI had done in its own way. There's the cooling at the end of a run, which they'd planned for one very long run, and then read off the shorter ones on the way. There's the word table, which they left out when they counted a model's parameters.

*The ramp, the same under a small and a large model. The same pile of pages for each step.*

There's the warm-up at the start, which was the same for every model. And there's the amount of text in each step, which was also the same for all.

*All four in a row, the dial with a card: "suspected by DeepMind".*

DeepMind's main suspect was the cooling, but which of the four would you pick?

**[pause, about three seconds]**

## 4 · The counting

*Nine hundred thin curves fall across the frame (illustration), "900+ training runs".*

In 2024, Tomer Porian and his colleagues went back to the scene. They repeated the experiment with OpenAI's choices, as closely as they could, and then changed those choices one at a time, in more than nine hundred training runs.

*A valley of model sizes; a gold ball finds the bottom (illustration). That dot flies to the chart, ten more follow, and the line goes through them: 0.84. OpenAI's published 0.73, dashed.*

Every dot here is the bottom of a valley, the best size of model for that budget. With OpenAI's choices, the slope is zero point eight four. That's even steeper than the one OpenAI published, and we'll see why in a moment.

*Two models drawn equally tall. In the smallest, almost everything is word table, and it fades out of the count.*

Let's start with the counting. Their smallest model has five million parameters, but if you leave out the word table at its end, you only write down three hundred thousand. For the largest model, that table is less than a tenth of the whole.

*÷ 16. On the chart, rings show where the dots would lie if the table were counted, and arrows drag them down and to the left (our estimate). The quotation, Kaplan et al. 2020, p. 6.*

So on paper, a tiny model looked sixteen times smaller than it was, and its run sixteen times cheaper, and that drags down the dots at the small end. OpenAI had said openly that they leave the table out, because it "produces significantly cleaner scaling laws".

*The dots glide, the line swings: 0.71. DeepMind's line, dotted.*

Count the table as well, and the slope falls to zero point seven one.

## 5 · The warm-up

*The ramp over a ruler of text: 1.6 billion tokens. A large run, 6.7 billion, goes far beyond it; the best small one stops halfway up, at 0.7.*

Next, the warm-up. It lasted for one and a half billion tokens, which a large run hardly notices, but the best of the small runs were already over by then.

*A slab gets wider and lower: the same bill, a smaller model. The chart: 0.60.*

The only way out of the warm-up is to read more, and what you spend on reading, you can't spend on size. Give each model a warm-up that suits it, and we're down to zero point six.

## 6 · The cooling, and the text in each step

*The dial steps forward with its card, and turns itself down. The line trembles.*

Now for DeepMind's own suspect. This time, every run gets a cooling planned for its length. How far do you think the line will swing?

**[pause, about three seconds]**

*It moves by a hair: 0.57. The card falls off, the dial goes dark.*

To zero point five seven, so it hardly moves. Cooling does make a model better, which is why everybody does it, but it barely changes which size of model wins.

*The pile of pages. One stroke for every step: 317 for a small run, 15,200 for a large one.*

So they took the cooling out again, and turned to the text in each step. If every step reads half a million tokens, a small run is over after a few hundred steps, which is probably too few.

*The line swings and comes to rest on the dotted one: 0.50.*

Give each size its own settings, and the slope comes to rest at zero point five. That's DeepMind's answer, without the thing DeepMind had blamed.

*OpenAI's own two lines, 0.88 and 0.73. Then the shelf: the lamps stay on over the word table and the ramp.*

To be fair to OpenAI, they'd noticed that last problem themselves and corrected for it on paper, which took their slope from zero point eight eight to zero point seven three. So what's left of the quarrel is mostly the counting and the warm-up.

## 7 · The far end

*The first dots and the last, laid over each other. A ring at the right, where they agree; arrows at the left. A pale mark at 8 million, "our estimate".*

But look at which dots have moved between the start and the end. On the right, the best size is about three hundred and seventy million in both. It's on the left that they've moved. The first dot said one million parameters, though with its table that model really had about eight, and now it says twelve.

*The camera pulls back until the whole experiment sits in the lower left. Far out, a post: Chinchilla's budget, × 23,000. The lines set out into the dark.*

And nobody had really asked about budgets like these, because the largest one here is still more than twenty thousand times smaller than Chinchilla's. So let's run both lines on until they get there. What will that tilt have turned into?

**[pause, about three seconds]**

*They reach the post: 3 trillion, 77 billion. Just below, Chinchilla, 70 billion.*

The first line arrives at three trillion parameters, and the last one at seventy-seven billion, right next to the model that DeepMind built.

**The shot to remember.** *The line is a beam on a pivot, with small models on its short end. A push from below lifts them a little, and the far end sinks through the whole frame.*

So a line like this is a lever. Every choice that mattered did its work at the short end, on little models that nobody was ever going to use, and the answer was read off at the long end, where all the money was.

*The sizes each team trained, as two bars on one ruler.*

DeepMind had pointed at that as well. Most of OpenAI's models, they wrote, were much smaller than theirs.

## 8 · Too sure

*Three ranges on one ruler, as bars: 0.488 to 0.502, 0.462 to 0.534, and a hair. Source: Hoffmann et al. 2022, Table 2.*

So DeepMind had the right line, but look at how sure they were of it. They'd worked out the slope in three ways, and each came with a range where the answer should lie. The third range runs from zero point four five four to zero point four five five. Does anything about that bother you?

**[pause, two seconds]**

*Dots under a line that sways (illustration). Four times the dots, half the sway.*

It bothered a group at Epoch AI, because certainty like that is expensive. A line gets steadier when there are more dots under it, but it takes four times as many dots to halve the wobble.

*A figure like DeepMind's, with coloured dots (illustration). A light runs over it and reads them. Two ranges on the ruler: 50 times as wide.*

They recovered two hundred and forty of DeepMind's runs from the coloured dots in a figure, did the fit again, and got a range fifty times as wide. So how many runs would you need to get down to DeepMind's?

**[pause, three seconds]**

*50 × 50 × 240. The frame fills with 600,000 points, and a small lit square holds 400 of them.*

You'd need fifty times fifty, times two hundred and forty, which is something like six hundred thousand training runs. DeepMind reported a little over four hundred.

*The same fit again and again, each time on other dots; each answer drops a tick on the ruler (illustration).*

So where did the certainty come from? To see how much a fit wobbles, you repeat it a hundred times, each time with a different part of your runs, and check how far the answers scatter.

*One ball rolls down into the valley. Then a hundred are set down on the same spot, twitch, and stop in a heap (illustration).*

Each of those fits is a ball rolling downhill, and because of a slip in the code, the balls stopped almost as soon as they'd started. They all agreed because none of them had gone anywhere.

*They roll, and spread out around 0.51. On the ruler, the third range now overlaps the other two.*

One of the authors confirmed it. And if you let the balls roll, the third way gives zero point five one, in line with the other two, so the slip had been hiding how well DeepMind's own answers fitted together.

## 9 · Past the best point

*The two lines, with the flat one lit. A slab swells evenly. "20 tokens for every parameter?"*

So on the main point, DeepMind had read the line correctly, and a growing budget should go into the model and the text alike. That advice is often passed on as a law, twenty tokens for every parameter.

*A ruler of tokens per parameter: 20, then 41 for Llama 3, then Epoch's range from 4 to 40.*

But it depends on the data and on the budget. When Meta drew its own line for the largest Llama 3, it came out at about forty-one, and Epoch found that for the very largest budgets, anything from four to forty could be right.

*The ruler stretches, and the gold dot hops away from the best point to nearly 2,000. A small model gives answer after answer. Then two slabs to scale: Chinchilla's, and a ribbon of 8 billion by 15 trillion.*

And then the industry walked past the best point on purpose, because a small model is cheaper every time somebody uses it. So the small Llama 3, with eight billion parameters, read about fifteen trillion tokens, which is nearly two thousand for each of them.

*The two lines at the far post. The camera glides back along them to the first dots: "what was counted?"*

So that's how two careful teams could measure the same thing and give opposite advice. When somebody shows you a line that runs far beyond its last dot, have a look at the first ones, and ask what was counted.

*The average surprise falls along its line (illustration). A sum, 47 + 38. A new, dark chart, with six dots along the bottom, and a glow where the rest should be. End card: "Next: The Mirage".*

And there's one thing neither team was arguing about. What gets better along these lines is the average surprise, but we'd like a model that can add two numbers. Plot that against its size, and what you see doesn't look like a line at all.

---

## For the video description

- **Look back:** in 3.4, why does a run begin with a warm-up and end with a cooling?
- **Pause and check:** a fit on 400 runs gives a range 0.04 wide. How many runs for a range of 0.01? (Sixteen times as many, 6,400.)
- **Try it:** Epoch AI published the 240 recovered runs with their code. Refit the formula, resample the runs, and see how wide the range gets. Then drop the smallest models and watch the far end of the line.
- **Fine print:** "tokens" are pieces of text, "budget" is computing. OpenAI's rule gives 804 billion at Gopher's budget, not counting the word tables; DeepMind's first two methods give 67 and 63 billion. Gopher and Chinchilla had almost the same budget, and both teams' lines differ a little in height as well as in slope. Porian et al. rebuilt OpenAI's experiment with a modern model and a public dataset, so theirs is a close relative, not a copy. The changes were added one after the other, and in another order each might move the slope by a different amount. The word table is left out of the first set of dots and counted in the last, so the two sets don't measure "size" in the same way: the first dot's one million would be about eight million counted in full, which is our estimate from the paper's Table 2. What they count is the table at the output, which in OpenAI's models is also the table at the input. Tim Pearce and Jinyeop Song came to a similar verdict that same year: they took DeepMind's formula, counted the way OpenAI had, on models as small as OpenAI's, and got 0.74 to 0.78. The settings that were tuned are the batch size, the step size and one constant of Adam, and they were tuned on runs with 20 tokens per parameter, which is DeepMind's own ratio; the authors argue that this matters little. The cooling hardly moves the slope, but run out to Chinchilla's budget it still takes the best size from 292 to 183 billion. Epoch recovered 245 runs and dropped five outliers. Their paper rounds: with its standard error of 0.018, the sum comes to about 510,000 runs, and one line of the paper multiplies 240 by 2,116, which is 507,840 and not 600,000. The order of magnitude is what counts.
- **Read a page:** page 2 of Porian et al., with the five panels.
- **Papers:** Kaplan et al. 2020, *Scaling Laws for Neural Language Models*, [arXiv:2001.08361](https://arxiv.org/abs/2001.08361) · Hoffmann et al. 2022, *Training Compute-Optimal Large Language Models*, [arXiv:2203.15556](https://arxiv.org/abs/2203.15556) · Porian et al. 2024, *Resolving Discrepancies in Compute-Optimal Scaling of Language Models*, [arXiv:2406.19146](https://arxiv.org/abs/2406.19146) · Pearce & Song 2024, *Reconciling Kaplan and Chinchilla Scaling Laws*, [arXiv:2406.12907](https://arxiv.org/abs/2406.12907) · Besiroglu et al. 2024, *Chinchilla Scaling: A Replication Attempt*, [arXiv:2404.10102](https://arxiv.org/abs/2404.10102) · Llama team 2024, *The Llama 3 Herd of Models*, [arXiv:2407.21783](https://arxiv.org/abs/2407.21783)
