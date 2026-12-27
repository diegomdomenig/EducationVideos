# 8.2 · More Ideas Than Dimensions: Superposition

- **Draft 2, after the audit, and as spoken.** Narration is plain text and matches [`scenes/`](scenes)`*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- No large network was trained. The wheel of five arrows is worked by hand. The dial is the recipe of Elhage et al. run again by us, 15 fitted numbers at a time, in [`experiments/five_in_two.py`](experiments/five_in_two.py). The fifty thousand coin-tossed arrows are ours too, in [`experiments/room.py`](experiments/room.py). The names on the five arrows are invented. Sources in [`FACTS.md`](FACTS.md).

**The thread.** One lamp in an image network lights up for cat faces, car fronts and cat legs. Is it broken? To find out, we squeeze five ideas into a river of two numbers. It works, as long as they don't come up together, and a network given a dial for "how often" discovers that by itself. In a real river there's room for tens of thousands, and what fills it up is how many are in there at once. Seen from there, a lamp with several meanings is what you'd expect.

**Objects that run through the video**

- **The sheet.** A river with two numbers, seen from above, large and softly lit. The river's own position is a **blue** arrow, and blue is only that.
- **The wheel.** Five arrows, clockwise from the top: Paris, ferret, satin, rhyme, irony. Each has a lamp at its tip, and the lamp's height is its shadow. The ferret's is gold, as always.
- **The ghost.** A lamp that lights although nobody mentioned its idea. Red. It appears on the wheel as a ferret, and later by the thousand.
- **The dial**, a big ring marked "how often each idea comes up". **The arrows snapping from a right angle to a cross to a pentagon are the shot to remember.**
- **The two-faced lamp** of the opening, which comes back with the wheel behind it.

---

## 1 · Cats and cars

*Within half a second: one lamp, large, dark. Drawn pictures slide past behind it, a bridge, a tree, a cup. At a cat's face it flares. Citation: Olah et al. 2020.*

This is one neuron from a network that sorts photographs, and you can find out what it's looking for by checking which pictures light it up. It responds to the faces of cats. Then it turns out that it also responds to the fronts of cars, and after that, to the legs of cats.

*Three pictures around the lamp, each with a gold thread to it: a cat's face, a car from the front, two furry legs. A question mark.*

What do you think they have in common?

**[pause, two seconds]**

*The cat's eyes slide over the headlights, the whiskers over the grille. They fit rather well. Then they come apart again.*

You might say that headlights look a bit like eyes, and it's a good theory. But Chris Olah and his colleagues at OpenAI, who described this neuron in 2020, had checked for that. It looks for eyes and whiskers, and for furry legs, and for the shiny front of a car, and not for anything the three might share.

*Lamp after lamp lights up behind it, each with several threads to pictures that don't belong together. Tag: "illustration". Title.*

Networks are full of neurons like this one, and it's tempting to call that a mess. But we ended last time with a river that has to find room for everything people write about, and I'd like to convince you that these two puzzles belong together.

## 2 · Two numbers, five ideas

*8.1's crowded river shrinks to a thin stream with two numbers in it. We look down on it, and it opens into a lit sheet. Five arrows wait at the edge, with names.*

Let's make the problem small enough to see. Here's a river with only two numbers in it, so it fits on a flat sheet, and here are five ideas that need room, Paris, a ferret, satin, rhyme and irony. Each will get an arrow of its own. Whenever a text mentions one, its arrow is added to the river, and further up, a reader who sees only where the river ended up has to say what was mentioned.

*Paris goes up, the ferret across. The blue arrow steps up, and it casts no shadow along the ferret's. Then both together: two full shadows.*

We'll read it by shadows, as we always have. If Paris points up and the ferret points across, neither casts any shadow on the other, and you can tell without a mistake whether it was one of them, or both.

*Satin, rhyme and irony try to find a place, and are turned away at each spot. They go dark.*

But now the sheet is full, since there's no third direction at a right angle to these two. As far as this river goes, satin, rhyme and irony don't exist.

*The two arrows lift off. Five loose arrows and an empty sheet.*

Suppose you had to fit in all five, though. Where would you put them?

**[pause, three seconds]**

*They swing out like the spokes of a wheel. Between two of them: 72°.*

I'd spread them out evenly, like the spokes of a wheel, with seventy-two degrees from each one to the next. No two of them are at a right angle now, so every idea leaves some shadow on the rest, and we should find out how much harm that does.

## 3 · The ferret nobody mentioned

*A line of text with "Paris" in it. The blue arrow grows along Paris. Five lamps with their shadows: 1, 0.31, −0.81, −0.81, 0.31.*

Say the text mentions Paris and nothing else. Paris casts its full shadow, which is one. Its two neighbours, the ferret and irony, get about nought point three each, although nobody has mentioned them, and the two on the far side come out below zero.

*The five values as pillars on a floor. The floor rises by a half: the neighbours go under, the far ones vanish. The bend is drawn beside it. Only Paris is lit.*

But we have a tool for that. The bend, from our second video, turns everything below zero into nothing, and if we first take away a half from every reading, the neighbours go under as well. What's left is Paris, only half as bright, but all by itself. It works the same way for the others, so we've put five ideas into two numbers, and can read every one of them.

*The wheel turns once, each lamp lights alone, one after the other. Then a new line of text: satin and Paris, both underlined.*

There has to be a catch, and to see it, let's mention two things at once, satin and Paris. We add up their arrows. What will the reader see?

**[pause, three seconds]**

*The blue arrow goes along satin, then on along Paris, and ends up short, pointing straight at the ferret. Pillars: 0.19, 0.62, 0.19. The floor rises. Paris and satin go out. The ferret's pillar passes the line at a half and turns red, and for a second everything else goes dark.*

These two arrows partly undo each other, so satin and Paris both shrink to about nought point two, and go under. And the spoke right between them, which gets a little from each side, comes out at nought point six. So our reader reports a ghost, a ferret in a text without a ferret in it, and misses both of the things that were there.

*Two wheels, one idea at a time and two at once: one lamp right, one lamp wrong. "How often?"*

So the crowded sheet works well for one idea at a time, and it can go badly wrong for two. Whether it's a good bargain depends on how often they come up together.

## 4 · The dial

*The first page as a lit sheet, a name and the title under the marker. Then five inputs, a narrow neck of two, five outputs. Citation: Elhage et al. 2022.*

In 2022, Nelson Elhage and his colleagues at Anthropic, whom we've met before, let a tiny network strike that bargain by itself. It's given five numbers, one for each idea, has to squeeze them through two, and is asked to get all five back at the other end. Some of them count a bit more than others. And there's a dial, which sets how often each idea comes up at all.

*Three marks light up on the dial: always, 1 in 5, 1 in 10. Citation: Elhage et al., page 2. Then the citation goes, a dozen more marks appear in between, and with them the tag: "their recipe, run again by us. Each setting is a separate run, movement drawn".*

They show three settings of that dial. I ran their recipe again for a few more, so that we can turn it slowly.

*The dial fills the left of the frame, the sheet the right. The needle stands on "every time". Five arrows jitter. Tag: "their recipe, run again by us".*

We begin with every idea present every time.

*From a random start, two arrows grow and settle at a right angle. Three shrink towards the centre, and all but vanish.*

The network keeps the two that count the most, at a right angle, and lets the others go. That's the tidy solution, and here it's the right one. Now let's turn the dial, and make the ideas rarer.

*The needle turns, nine times in ten, eight, seven. The arrows tremble. At "every other time":* **[snap, with a sound. Two more arrows shoot out, and there's a cross. Hold, two seconds]**

By the time each one turns up only every other time, it has squeezed in two more, by pointing them exactly the opposite way. If you mention just one of such a pair, the other falls below zero, and the bend removes it free of charge. They only get lost when both come up, because then they work against each other.

*The needle creeps on: 1 in 3, 1 in 4, 1 in 5. The cross stands perfectly still. Below it a line, "ideas kept", runs flat at 4.*

If we go on, nothing happens for a long time. At one time in five, it's still the same cross. What would you expect at one in ten?

**[pause, two seconds, then the second snap at about 1 in 6: the cross breaks up, the fifth arrow shoots out, and all five swing into a pentagon. Hold, music]**

There's our wheel. Nobody told the network about spokes, or about seventy-two degrees. It found out that five ideas fit into two numbers, provided that they're rare.

*The dial runs back and forth, the figure snaps between the three shapes, and the line below makes its steps: 2, 4, 5. Three small sheets beside it: "the paper: always, 1 in 5, 1 in 10".*

And packing in more ideas than you have numbers, at the price of a little shadow, is what they call superposition.

## 5 · Fifty thousand coin tosses

*The wheel beside GPT-2's river, "768 numbers": "2.5 × 768, about 2,000?" Then the river widens until it fills the frame, and a silver coin turns in it.*

At two and a half ideas for each number, GPT-2's river, with its seven hundred and sixty-eight, would have room for about two thousand. A wide river can do far better, and all we need to see it is a fair coin.

*A block of 768 cells, light for heads, dark for tails, fills faster and faster above a large turning coin. For the second arrow, the coin shrinks between two blocks.*

Let's make an arrow in the laziest way there is, by tossing the coin for each of its numbers, plus one for heads and minus one for tails. Then we do the same for a second arrow. How much shadow does one cast on the other?

*Where the blocks agree they turn gold. A trail climbs for every agreement and falls for every disagreement, then hundreds more fan out: 28 either way. The view opens to the full length, 768, and the fan shrinks to a sliver.*

Number by number, they either agree or disagree, so that's a coin toss, too, and what counts in the end is the agreements minus the disagreements. With seven hundred and sixty-eight tosses, the two very nearly balance, and you're typically off by about twenty-eight, which is less than four percent of the full length.

*Arrows upon arrows into a sphere of light, 50,257. Two of them light up, the closest pair, and between them the angle: 77.5°.*

So two arrows picked blindly are already close to a right angle. I made fifty thousand of them, one for each token that GPT-2 knows, and compared every pair, which is over a billion. Even the closest two are more than seventy-seven degrees apart.

*Twenty-six of the readings as pillars. Idea after idea is added and the small shadows grow. Then only one is in the river, a ring of light runs from it, and beside it a dark lamp: "not there: no shadow".*

There's still a catch, and it's the old one, because small shadows add up. Every idea that's in the river leaves a small shadow on all the others, and one that isn't there leaves none.

*A field of 50,257 dim points fills the frame. Five light up, white, a bar of light sweeps across, and everything else stays dark: "5 at once: 0 ghosts".*

So I picked five of these arrows at random, added them together, and had our reader look for all fifty thousand, with the same half taken away. It found those five and nothing else.

*Ten, drawn four times: at the fourth, one red point. Twenty: red points scattered over the field. Fifty: a red snowstorm.*

With ten there's a ghost now and then. With twenty, there are about fifty ghosts, and with fifty, more than a thousand.

How many do you think there'd be if it had to know a million ideas, but only five came up?

**[pause, two seconds]**

*The field has zoomed out to a million points, five of them lit: "ghosts?" Then "next to none". The river, a few arrows in it, and all the other ideas as dust on its banks. A sentence, bright, among dim words.*

Still next to none. A river fills up with the ideas that are in there at once, and it hardly notices how many others there could have been. That should suit language very well, because nearly everything you know has nothing to do with the sentence you're reading.

## 6 · Back to the lamp

*The wheel again. A lamp is fixed at the end of the "across" axis. The ferret lights it, 0.95, then satin, 0.59. A second lamp for "up". Then the cat, the car and the legs again: "a good guess, not a proof".*

So let's go back to our neuron. In a layer of neurons, each number has its own lamp. Take the wheel once more, and put a lamp on the number that says how far across we are. It lights up for the ferret, and also for satin. That lamp isn't broken. With five ideas and only two lamps, some lamp has to answer to more than one, and a neuron for cats and cars is just what you'd expect to find, although that doesn't prove it's the reason here.

*A clean car lamp with one thread. In the next layer its light splits and runs into four lamps that already have dogs on them. Citation: Olah et al. 2020.*

Chris Olah's team seems to have caught it in the act, though. One layer of that network has a clean detector for cars. In the next one, the car is spread over several neurons that are mostly busy with dogs. Their idea is that this costs very little, as long as cars and dogs don't show up in the same spot.

*Seven phrases and one lamp: long bars for "social security", but for others too. Two more lamps are added end to end, and only one bar reaches far out. Tag: "illustration". Citation: Gurnee et al. 2023.*

And in 2023, Wes Gurnee and others found it in language models. There are neurons that light up for the phrase "social security", but also for all sorts of phrases that have nothing to do with it. Yet if you add up three of them, "social security" stands out from almost everything else.

*The pentagon, perfect, filling the height and turning slowly. The quotation appears beside it word by word. Then it goes crooked, some arrows grow and others shrink, and three light up at once.*

How far the picture goes is still open. Elhage's team wrote that their own shapes seem "too elegant to be true", and may be partly a quirk of the toy. In a real model, some ideas matter far more than others, and many of them turn up together.

*The wheel with its five names. The names go out, one after another. Then the arrows go too, and only the blue one is left, moving.*

On our wheel we knew the five arrows, since we'd put them there ourselves. In a real model, nobody hands you the arrows, or even tells you how many there are. All you ever see is the sum. So could you work out from that what went into it?

*End card: "Next: Un-mixing a Mind".*

---

## For the video description

- **Look back:** in 1.3, what's left of the shadow at a right angle? And in 1.2, what does the bend do to a number below zero?
- **Pause and check:** on the wheel, mention two *neighbours*, Paris and the ferret. What does the reader see? (Both, at 1.31, and nothing else. Trouble comes only from ideas that aren't next to each other.)
- **Try it:** run [`five_in_two.py`](experiments/five_in_two.py), or the authors' [own notebook](https://github.com/anthropics/toy-models-of-superposition), and find the setting at which the cross breaks.
- **Fine print on the dial:** an idea that comes up has a strength anywhere between 0 and 1, and each counts for nine tenths of the one before. Each setting is a separate run, the best of 32 starts, so the movement between shapes is drawn by us. The paper shows three settings: always, one time in five, one time in ten. In our runs, the cross holds from one in two to one in five, and there's a pentagon from about one in six. Between "always" and "half the time" there are in-between shapes with two or three arrows, and at "always" the dropped ideas keep small stumps. The network also learns how much to take away before the bend, and makes its arrows a little longer to make up for it.
- **Fine print on the reader:** it takes a half away from every reading and drops what falls below zero, on the wheel and with the fifty thousand arrows alike.
- **Fine print on the coin tosses:** the fifty thousand arrows are random ones, our calculation, and not GPT-2's own. real arrows aren't tossed, they're trained, and can be placed better than by chance, or worse. The counts are averages over 200 draws. The million is a calculation with the same rule: about 0.0003 ghosts per draw. That room grows so fast holds for a fixed number of ideas at once. If every idea comes up with a fixed chance, more ideas also mean more at once, and the paper points out that the number that fits then grows only in step with the width.
- **Fine print on neurons:** in the river itself no single number is special, so nobody would expect to read it one number at a time. In a neuron layer the bend makes each number special, and some neurons there really do have one clear meaning, like the one for "as" in 2.6. A mixed neuron on its own doesn't prove superposition: two arrows at a perfect right angle, tilted against the two lamps, would light both of them, too (Scherlis et al.). And for the cat-and-car neuron it's the authors' explanation, not something they proved.
- **Fine print on "social security":** three neurons in an early layer of Pythia, a family of open language models. The authors call it, as far as they know, the first example seen in a real language model.
- **More on real models:** in 2025, Liu, Liu and Gore compared the toy with four families of open language models. They looked only at the table that turns the river into scores for the next token, and took each token for one idea, which they call a naive mapping. The arrows there overlap about as much as you'd expect from that many arrows in a river of that width, and less in wider ones ([arXiv:2505.10465](https://arxiv.org/abs/2505.10465)). 
- **Read a page:** page 2 of *Toy Models of Superposition*, with the three shapes side by side.
- **Papers:** Olah et al. 2020, [*Zoom In: An Introduction to Circuits*](https://distill.pub/2020/circuits/zoom-in/) · Elhage et al. 2022, *Toy Models of Superposition*, [arXiv:2209.10652](https://arxiv.org/abs/2209.10652) · Gurnee et al. 2023, *Finding Neurons in a Haystack*, [arXiv:2305.01610](https://arxiv.org/abs/2305.01610) · Scherlis et al. 2022, *Polysemanticity and Capacity in Neural Networks*, [arXiv:2210.01892](https://arxiv.org/abs/2210.01892)
- **Another way to see it:** 3Blue1Brown, [*How might LLMs store facts*](https://www.3blue1brown.com/lessons/mlp), near the end

## Notes for the recording

- Words to listen to: "Olah" (OH-lah), "Elhage", "Gurnee", "Anthropic", "superposition", "satin", "nought point".
