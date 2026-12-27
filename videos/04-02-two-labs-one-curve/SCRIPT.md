# 4.2 · Two Labs, One Curve: Kaplan vs Chinchilla

- **Draft 1, before the audit.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- We trained nothing. The dots and slopes of sections 4 and 5 are those of Porian et al. 2024, Figure 1, read out of the paper's own drawing by [`experiments/porian_fig1.py`](experiments/porian_fig1.py) into [`data/porian_fig1.json`](data/porian_fig1.json). The sums are in [`experiments/arithmetic.py`](experiments/arithmetic.py), the sources in [`FACTS.md`](FACTS.md). Clouds, balls and balances that no paper drew carry the tag "illustration".

**Objects that run through the video**

- **The slab.** A budget is a glowing slab of glass: its height is the size of the model, its width is the amount of text, its area is the computing. It gets taller, it gets wider, but for one budget the area stays the same. Real models are drawn to scale with each other.
- **The chart.** Budget across, best model size up, every gridline ten times more. One dot is the winner of one competition. It fills the frame.
- **The lever, the shot to remember.** The fitted line is a long glowing beam that runs far out past its last dot. When the small end lifts, the far end comes down by trillions.
- **The line-up.** Four large objects on a lit shelf: a dial that turns down (the cooling), a word table (the counting), a ramp (the warm-up), a scoop full of page tiles (the settings). Whoever is being questioned steps forward.
- OpenAI's line is dashed, DeepMind's is dotted, both pale. Gold is only for the line being tested. Red is only for a slip. No blue.

---

## 1 · Two answers

*Within half a second: a dark hall of processors, a thousand small lights in one image, humming. The lights pour together into one flat slab of light that fills the frame. Over it a tall question mark that keeps changing its height.*

Suppose somebody lends you an enormous computer for a few months, and all you have to decide is how big your model should be. In 2020, a team at OpenAI published a rule for that, and in 2022, a team at DeepMind published another.

*The slab is stamped "the budget of Gopher, DeepMind, 2021". It splits into two copies. The left one is pulled up into a needle that leaves the frame, and the camera has to follow it. The right one stays low and broad. The two heights write themselves: 800 billion, 70 billion.*

Let's give both rules the same budget, the one DeepMind had already spent on its largest model. OpenAI's rule tells you to build something with about eight hundred billion parameters. DeepMind's tells you seventy.

**[pause, two seconds]**

*Behind each slab its cloud of training runs lights up, with a straight line through it (illustration). The two lines slide over each other and form a pair of scissors.*

Both teams had trained a whole range of models and drawn a straight line through their results, and both had been careful. So how do you end up more than ten times apart?

*Title. Under it, four objects on a dark shelf, still in shadow.*

It's a detective story, so I'll show you the suspects first, and you can pick one before the evidence comes in. The first explanation anybody gave didn't hold up.

## 2 · Tall or wide

*One slab, turning slowly in the light. Its sides get their names: "model", "text". The left hand stretches it, it gets thinner, and the area stays the same.*

From the last video we know that the computing is six times the parameters times the tokens. So you can picture a budget as a slab, where the height is the model, the width is the text, and the area is fixed.

*The area grows tenfold. Two copies: one shoots up, ×5.4 by ×1.9, one swells evenly, ×3.2 by ×3.2.*

Now somebody gives you ten times as much. OpenAI's rule says to make the model about five times bigger, and to read not quite twice as much text. DeepMind's rule stretches both sides by the same amount, a bit more than three times.

*The slabs shrink to dots and land on the chart. Two long straight lines grow through them: "slope 0.73", "slope 0.50".*

If you plot the best size of model against the budget, with every gridline meaning ten times more, each rule becomes a straight line. The steeper it is, the more of your next budget goes into the model. OpenAI's line has a slope of 0.73, and DeepMind's has one half.

*The sentence from page 19 on a lit sheet. Then a skyline, true to scale: GPT-3, Gopher, Megatron-Turing, ever taller, all standing on nearly the same narrow width of text. Citation: Hoffmann et al. 2022, Table 1.*

"Big models may be more important than big data," the OpenAI team wrote, and for two years that's how the largest ones were built. They grew from a hundred and seventy-five billion parameters to five hundred and thirty, while most of them read about the same three hundred billion tokens.

*Gopher's tower tips over and pours into a low, broad slab of the same area: 70 billion by 1.4 trillion. Then a wall of small tiles, one per test, turns gold in a wave; a few stay dark.*

Then DeepMind took the budget of Gopher, with its two hundred and eighty billion parameters, and spent it on a model of a quarter the size, which read more than four times as much. They called it Chinchilla, and it beat Gopher on nearly every test they gave it.

*The chart again. The steep line flickers, a question mark at its hinge.*

So the flatter line looks like the better advice, and something must have tilted the steep one.

## 3 · Four suspects

*The shelf lights up. The dial steps forward and turns itself down, and a ball in a ravine sinks to the floor. Then a long dial path for one very long run, with short runs cut off near its start, where the dial is still high.*

DeepMind already had a suspect, and it was the cooling. Towards the end of a run you turn the steps down, as we did with Pocket, so that the model can settle. OpenAI had planned that for one very long run, and then read off the shorter ones along the way, before they'd been cooled at all.

*The word table, tall and full of rows. A hand puts it behind a curtain. A page: "this produces significantly cleaner scaling laws", with a citation: Kaplan et al. 2020, p. 6.*

The second suspect is the counting, because when OpenAI wrote down the size of a model, they left out the table of words. They said so openly, and their reason was that it made the curves line up better.

*The ramp: the dial climbing from zero, the same long ramp under a tiny model and under a big one. Then the scoop, the same load of pages dropped on each of them.*

The third is the warm-up, where the steps start tiny and grow. Every model got the same one, whatever its size. And the fourth is the other settings, above all how much text goes into each step, because that was the same for everyone too.

*All four in a row, each under its lamp, large. The dial has a card round its neck: "accused by DeepMind".*

DeepMind blamed the first one, but which of the four would you pick?

**[pause, three seconds]**

## 4 · One at a time

*Hundreds of thin curves fall across the frame (illustration), "over 900 runs". They bundle up by budget, and each bundle leaves one glowing dot. Citation: Porian et al. 2024, Figure 1.*

In 2024, Tomer Porian and his colleagues went back to the scene. They repeated the experiment with OpenAI's choices, and then changed those choices one at a time, in more than nine hundred training runs.

*Zoom into one dot: a column of model sizes, one of them the lowest in its valley, and that one flies up to the chart. Eleven dots, a gold line through them: 0.84.*

Every dot is the winner of a small competition. For this budget they tried models of many sizes, and the dot marks the best one. With OpenAI's choices the slope is 0.84, so the steep line is back.

*The curtain opens. The smallest model: a tiny tower of 0.3 million beside a word table of 4.8 million. The largest: a huge tower with a thin strip beside it. A price tag on the tiny one: "looks 16 times cheaper".*

Let's start with the counting. Their smallest model has five million parameters, but if you leave out the table of words at its end, you only write down three hundred thousand. For their largest, that table is less than a tenth of the whole. So on paper a tiny model looked sixteen times cheaper than it was, and at the small budgets, tiny models were winning competitions they should have lost.

*The table is counted. The dots glide to their new places, the beam swings: 0.71.*

Count the table as well, and the slope falls to 0.71.

*The ramp, laid out along a ruler of text: 1.6 billion tokens. The best small run is a short bar that ends halfway up the ramp: 0.7 billion.*

Next, the warm-up. It lasted for one and a half billion tokens, which a large run hardly notices, but the best of the small runs were already over by then. To get out of it you had to read more, and on a fixed budget, more text means a smaller model.

*The ramp shrinks to suit each model. The dots at the left rise, the beam swings: 0.60.*

With a warm-up to suit each model, we're down to 0.60.

*The dial steps forward, its card still on. The beam trembles.*

Now for DeepMind's own suspect, so this time every run gets a cooling planned for its length. How far do you think the line will swing?

**[pause, three seconds]**

*The beam moves by a hair: 0.57. The card falls off the dial.*

To 0.57, so it hardly moves. Cooling does make a model better, which is why everybody does it, but it barely changes which size of model wins.

*The dial goes back on the shelf. The scoop: a huge load of pages, and a small run that is over after a few strokes. The scoops shrink to fit. The beam swings and comes to rest on the dotted line: 0.50.*

So they took the cooling out again and turned to the settings. If every step reads half a million tokens, a small run is over after a few hundred steps, which is probably too few. Give each size its own settings, and the slope comes to rest at 0.50. That's DeepMind's answer, and it got there without the thing DeepMind had blamed.

*OpenAI's page 16: the raw line, 0.88, and the corrected one, 0.73. Beside it a second small sheet: Pearce & Song 2024, 0.51 → 0.78.*

To be fair to OpenAI, they'd noticed that last problem themselves and corrected for it on paper, which took their slope from 0.88 to 0.73. That mostly leaves the counting and the warm-up. And the counting was caught twice. That same year, Tim Pearce and Jinyeop Song took DeepMind's formula, counted the way OpenAI had, on models as small as OpenAI's, and came out close to OpenAI's slope.

## 5 · The far end

*The first set of dots and the last, laid over each other. Everything else goes dark. At the right the two sets touch. At the left they stand far apart, and an arrow grows between them: from 1 million to 12 million.*

But look at which dots have moved between the start and the end. On the right, the best size is about three hundred and seventy million in both. It's on the left that everything has changed, from one million parameters, on OpenAI's count, to twelve.

*The camera pulls back. The whole experiment shrinks into the lower left corner, and dark empty chart opens to the right. Far out, a slim gold post: "Chinchilla's budget". A counter along the floor: ×10, ×100, ×1,000, ×10,000, ×23,000.*

And nobody really wanted to know about these budgets, because the largest one here is still more than twenty thousand times smaller than Chinchilla's. So let's run both lines on until they get there. What will that tilt have turned into?

**[pause, three seconds. The two beams grow out into the dark, apart, and apart.]**

*They hit the post. High above the frame's middle: 3 trillion. Far below: 77 billion. A small light between the lower beam and the floor: Chinchilla, 70 billion.*

The first line arrives at three trillion parameters, and the last one at seventy-seven billion, right next to the model that DeepMind built.

*The shot to remember. The line becomes a real beam on a pivot at the right-hand dots. A fingertip lifts the small end by a little, with tiny models sitting on it. At the far end, a tower of three trillion sinks through the whole height of the frame.*

So a line like this is a lever. Every choice that mattered did its work at the short end, on little models that nobody was ever going to use, and it was read off at the long end, where all the money was.

## 6 · Too sure

*DeepMind's Table 2 on a lit sheet, three rows. The marker runs over the ranges: 0.488 to 0.502, 0.462 to 0.534, 0.454 to 0.455. The last one is drawn beside the others on one ruler: it's a hair. Citation: Hoffmann et al. 2022, p. 8.*

I could stop here, but DeepMind's paper had a slip of its own, and it's one you can catch without a computer. They'd worked out their slope in three ways, each with a range that says how sure they are, and the third range runs from 0.454 to 0.455. Does anything about that bother you?

**[pause, two seconds]**

*A cloud of dots with a line that trembles (illustration). Four times the dots, and the fan of lines closes to half its width. Again four times, half again.*

It bothered a group at Epoch AI, because certainty like that is expensive. A line gets steadier when there are more dots under it, but it takes four times as many dots to halve the wobble, and a hundred times as many to make it ten times smaller.

*DeepMind's coloured figure. A magnifier runs over the dots, each colour turns into a number, and 240 of them drop into a table. The refit: a range of 0.05. DeepMind's hair laid into it, fifty times.*

They recovered two hundred and forty of DeepMind's runs from the coloured dots in a figure, did the fit again, and got a range about 0.05 wide. DeepMind's was fifty times narrower. So how many runs would you need for that?

**[pause, three seconds. 50 × 50 = 2,500. × 240.]**

*The frame fills with runs, a dense dust of 600,000 points in one image. Somewhere in it a small lit square: "over 400".*

You'd need fifty times fifty, times two hundred and forty, which is six hundred thousand training runs. DeepMind reported a little over four hundred.

*A landscape. A hundred balls are set down on the same ledge, to roll to a valley far below. They twitch and stop, all in one tight heap (illustration). A gauge above: "how far apart?" "hardly at all".*

So where did all that certainty come from? To see how much a fit wobbles, you repeat it a hundred times, each time with a different part of your runs, and check how far the answers scatter. Each of those fits is a ball rolling downhill, and because of a slip in the code, the balls stopped almost as soon as they'd started. They all agreed because none of them had gone anywhere.

*The brake lets go. The balls run down and spread out over the valley floor, centred on 0.51. On the ruler the third range opens up and now overlaps the other two.*

One of the authors confirmed it. And if you let the balls roll, the third way gives 0.51, in line with the other two, so the slip had been hiding how well DeepMind's own answers fitted together.

## 7 · Past the best point

*The two lines, and the flat one stays lit. The even slab swells: model and text together. On it the engraving "20 tokens per parameter", like a commandment in stone.*

So on the main point, DeepMind had read the line correctly, and a growing budget should go into the model and the text alike. That advice is often passed on as a law, twenty tokens for every parameter.

*The engraving cracks: 41 for Llama 3. Then Epoch's fan at a giant budget opens like a cone of light, from 4 to 40.*

But it depends on the data and on the budget. When Meta drew its own line for the largest Llama 3, it came out at about forty-one. And with error bars of an honest width, Epoch found that for the very largest budgets, anything from four to forty could be right.

*A small tower. People stream past, each pulling one answer out of it, thousands, a river of tiles. Its running cost ticks. Then its slab is drawn wider, and wider, until the text runs out of both sides of the frame: 8 billion by 15 trillion.*

And then the industry walked past the best point on purpose. The rule finds the cheapest way to train a model once, but a model that people use has to answer again and again, and every answer costs less if the model is small. So the smallest Llama 3, with eight billion parameters, read about fifteen trillion tokens, which is nearly two thousand for each of them.

*Back to the opening: the needle and the slab, and between them the lever, lying still. The camera glides along the beam from the far end to the first small dots.*

So that's how two careful teams could measure the same thing and give opposite advice. When somebody shows you a line that runs far beyond its last dot, have a look at the first ones, and ask what was counted.

*Along the floor the label "average surprise" lights up. It breaks open into cards: a sum, a translation, an exam. Each draws its first few dots along the bottom of a new, dark chart, and stops before anything happens. End card: "Next: The Mirage".*

There's one thing neither team was arguing about, though. What gets better along these lines is the average surprise, while what we'd like is a model that can add two numbers or pass an exam. And if you plot that against the size of the model, what you see doesn't look like a line at all.

---

## For the video description

- **Look back:** in 3.4, why does a run begin with a warm-up and end with a cooling?
- **Pause and check:** a fit on 400 runs gives a range 0.04 wide. How many runs for a range of 0.01? (Sixteen times as many, 6,400.)
- **Try it:** Epoch AI published the 240 recovered runs with their code. Refit the formula, resample the runs, and see how wide the range gets. Then drop the smallest models and watch the far end of the line.
- **Fine print:** "tokens" are pieces of text, "budget" is computing. OpenAI's rule gives 804 billion at Gopher's budget, not counting the word tables; DeepMind's first two methods give 67 and 63 billion. Gopher and Chinchilla had almost the same budget, and both teams' lines differ a little in height as well as in slope. Porian et al. rebuilt OpenAI's experiment with a modern model and a public dataset, so theirs is a close relative, not a copy. The changes were added one after the other, and in another order each might move the slope by a different amount. They left the size of the word table out of the first set of dots and counted it in the last, so the two sets don't measure "size" in quite the same way. What they count is the table at the output, which in OpenAI's models is also the table at the input. DeepMind's paper also named a second reason for the disagreement, OpenAI's small models, and that one points the right way. The settings that were tuned are the batch size, the step size and one constant of Adam. Epoch's paper rounds: with its standard error of 0.018, the sum comes to about 510,000 runs, and one line of the paper multiplies 240 by 2,116, which is 507,840 and not 600,000. The order of magnitude is what counts.
- **Read a page:** page 2 of Porian et al., with the five panels.
- **Papers:** Kaplan et al. 2020, *Scaling Laws for Neural Language Models*, [arXiv:2001.08361](https://arxiv.org/abs/2001.08361) · Hoffmann et al. 2022, *Training Compute-Optimal Large Language Models*, [arXiv:2203.15556](https://arxiv.org/abs/2203.15556) · Porian et al. 2024, *Resolving Discrepancies in Compute-Optimal Scaling of Language Models*, [arXiv:2406.19146](https://arxiv.org/abs/2406.19146) · Pearce & Song 2024, *Reconciling Kaplan and Chinchilla Scaling Laws*, [arXiv:2406.12907](https://arxiv.org/abs/2406.12907) · Besiroglu et al. 2024, *Chinchilla Scaling: A Replication Attempt*, [arXiv:2404.10102](https://arxiv.org/abs/2404.10102) · Llama team 2024, *The Llama 3 Herd of Models*, [arXiv:2407.21783](https://arxiv.org/abs/2407.21783)
