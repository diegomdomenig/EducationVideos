# 8.3 · Un-mixing a Mind: Sparse Autoencoders and Their Limits

- **Draft 2, after the audit.** Narration is plain text, word for word what the voice says (`scenes/*.txt`). *Italics* describe the picture. **[pause]** means real silence.
- No network was trained. The star and the ring are clouds of dots made by us, and the arrows are found again by a small program, [`experiments/star.py`](experiments/star.py). The names on the five arrows are those of 8.2 and invented. Everything about real models comes from a paper or post named on screen. Sources in [`FACTS.md`](FACTS.md).

**The thread.** Last time ended with a question: if you only ever see the sum, can you work out what went into it? If the ideas are rare, the sums form a star, and its spokes are the arrows. A machine that does the same for a real river found millions of entries, one of them for the Golden Gate Bridge. But do it twice and you can get a different list. Spare lamps end up anywhere, and on a ring, where nothing marks where one idea stops and the next begins, chance decides where the cuts go. So a dictionary is one way of cutting up a model, and it has to be judged by what you can do with it. The end answers the question: the common arrows, often, but a complete list, no.

**Objects that run through the video**

- **The star.** Eight thousand dots on a lit sheet that fills the frame. The river's own arrow is **blue**, as always.
- **The dictionary.** A row of lamps, each with a small arrow under it that can turn. In a real model it's a plain of lamps up to the horizon, or a wall.
- **The ring.** Dots without spokes, with 24 hours around them. **The star forming out of raining dots, and two dictionaries, one gold and one white, over one ring, are the shots to remember.**

---

## 1 · Raining dots

*A slip of paper shrinks into a dot. Its river's arrow reaches it in blue, the two white arrows that pushed it there appear and vanish. Meanwhile dots rain onto the sheet until a star with five spokes stands there.*

Each of these dots is a short text, and all I've kept of it is the place where its river ended up. The arrows that pushed it there are gone, and so are their names. How many ideas do you think went into this?

**[pause]**

*Five blank arrows glide out along the spokes, with question marks at their tips. The question marks turn into names: Paris, ferret, satin, rhyme, irony.*

There are five, and you can see which way each of them points, although the dots won't tell you what it's called. I know the names, because these are the five arrows from last time, and I put them there.

*The dots of a single idea turn gold, "80%: a single idea", and a blue arrow runs along the ferret's spoke. Then the dots in between turn gold, and one of them comes apart into two arrows.*

It works because these ideas are rare. Each of them comes up in one text out of ten, so most of the dots that got pushed at all were pushed by a single idea, and a single idea can only push along its own arrow. The dots in between belong to texts that mention two or more.

*8.2's dial, turned from "1 in 10" to "always": the star becomes a smudge, and the arrows flash inside it. The dial goes back and the star returns. Title.*

If we turn the dial up until every text mentions everything, the spokes drown. The same five arrows are still in there, but now you can't see one of them. So the rarity that lets a network crowd its river is also what lets us sort it out again.

---

## 2 · A price on light

*A river fills the frame: "GPT-2: 768 numbers". Below it: "our star: 2 numbers".*

In a real river you can't look, because it has hundreds or thousands of numbers instead of two, so we need a machine that does what your eye just did.

*The star on the left, on the right five lamps, each with an arrow under it. A dot lights up, two lamps burn, their arrows run head to tail to the dot. Then another dot.*

Give it a row of lamps, each with an arrow that points anywhere to begin with. For every dot, it may light some of the lamps, their arrows are added up, and the sum should land as close to the dot as possible.

*The same dot is reached in several ways. A gold bar appears, "the price: all the light together", and grows and shrinks with the lamps.*

That's too easy, since a handful of arrows can reach any dot in countless ways. So we also charge for light. The brighter a lamp burns, the more it costs, and if you know the lasso from statistics, this is a close cousin.

*A dot on a spoke, reached by two arrows. One arrow swings onto the spoke, the other lamp goes out, the bar shrinks. Then the whole star, with five gold arrows clicking into the spokes, and ten small stars, one for each start: "10 starts: always within 1°".*

Now the cheapest way to reach a dot on a spoke is a single lamp whose arrow lies right along it. So as the machine keeps improving its arrows, they swing round to the spokes. I started it from ten random positions, and every time, all five arrows ended up within a degree of ours.

*The dictionary as a page: lamps, arrows, entries. Then the network: river, lamps, river. "sparse autoencoder", with first one half of the word lit, then the other.*

The list of arrows is called a dictionary, and its entries are called features. A small network that learns one this way is a sparse autoencoder, "sparse" because only a few lamps may be lit, and "auto" because it has to give back what it was given.

*Two title pages in front of a plain of lamps: September 2023, October 2023.*

In autumn 2023, a small group around Hoagy Cunningham and a team at Anthropic showed, within weeks of each other, that this works on small language models.

---

## 3 · A lamp for a bridge

*A plain of lamps up to the horizon, a counter that stops at 34 million. Caption: OpenAI, GPT-4, 16 million; Google DeepMind, Gemma 2, open to all. Most lamps go out: "fewer than 300". Many small gold arrows laid head to tail nearly reach the tip of the blue one (illustration). Small at the edge: "an Anthropic model helps make this series".*

The following May, Anthropic tried it on Claude 3 Sonnet, a model in everyday use, with a dictionary of up to thirty-four million entries. At any one word, fewer than three hundred of them were lit on average, and if you add up their arrows, you get most of the river back.

*One large lamp, and light falls on three cards in turn: "Golden Gate Bridge", the same in Chinese, a photograph. Then a slider from "its record" to "10 times", and the model answers with a picture of the bridge.*

One of them lit up for the Golden Gate Bridge. It did so in English and in Chinese, and even for photographs, although the dictionary had only ever been trained on text. And when the team forced that lamp to ten times its record brightness, the model began to say that it was the bridge.

*A wall of lamps, 65% of them dark for good. Then a map with 32 districts lighting up one by one, some only in red (illustration, our map). "bigger = complete?"*

There were gaps as well, and the paper names them. In the largest dictionary, two lamps out of three never came on when they checked. And the model could name every borough of London, but only about sixty percent of them had an entry. So would a bigger dictionary have them all?

---

## 4 · Do it twice

*Two walls of a hundred lamps, one gold, one white. "same model, same texts", "one random start", "another". A large question mark.*

To find out whether there even is a complete list, you can make the dictionary twice, with the same model and the same texts, and only the random start changed. How much of the first one would you expect to find again in the second?

**[pause]**

*Threads between the walls stop at 30%. Every lamp without a partner turns red (illustration).*

In January 2025, Gonçalo Paulo and Nora Belrose at EleutherAI did this with a model called Llama, and they found thirty percent, so seven out of ten entries had no proper counterpart.

*The two recipes as rows of lamps: always the same number, or a bar of price underneath. "changes more, better copy" and "steadier, worse copy". Then 96 cards fanned out, and four lamps, three gold and one flickering red: 75%.*

It depends on the recipe. Theirs was a newer one, with a fixed number of lamps. With a price on light, like ours, the lists come out steadier, but the copies are worse. And in our GPT-2, with a much smaller dictionary, another group found that an entry comes back about three times out of four, and that the ones which do carry most of the load.

*The star with five white arrows, then ten. The five stay, the five gold spares jump from one start to the next (our runs).*

So why would two lists differ at all? One reason is already in our star. I gave the machine five arrows because I knew there were five. If I give it ten, the five still come back every time, but the spares have to go somewhere, and they end up in different places. The second reason is more interesting.

---

## 5 · No spokes

*A ring of seven swarms, Monday to Sunday, melts into an even ring with 24 hours around it.*

Remember the ring of weekdays that Joshua Engels found. Let's make one like it for the time of day, where every hour is as likely as any other, and give our machine eight arrows. Where should it put them?

*Eight pale arrows, evenly spaced. They turn, and turn back, and don't settle.*

Evenly, you might say. But starting where?

**[pause]**

*Eight gold arrows start at random and come to rest. Then eight white ones over them.*

There are no spokes this time, so no place on the ring is better than the next. I ran it from several random starts, and here are two of the results.

*The noon spot glows, and a white arrow lies on it. Then gold's two neighbours light up: 9:51 and 13:22. "rebuilt: 98.8%" on both sides.*

The second dictionary has an entry for noon. The first has nothing at noon, and its nearest entries sit shortly before ten and at twenty past one, yet both of them rebuild the dots equally well.

*Fans that fade into each other instead of sharp wedges, first the gold cut, then the white one. Four arrows, then twelve. San Francisco as one lamp, two, eleven.*

So the ring is really there, and both dictionaries found it, but where one entry fades out and the next one begins was decided by chance. And how many you get is up to you. Sonnet's smallest dictionary had one entry for San Francisco, the next size had two, and the largest had eleven.

*"a ring I made up", then "a real model? a guess". A cloud with one tilted sheet in it: red arrows lie in the sheet, other ones after each start, always the same sheet (illustration). Back to the ring and its fans: "one way of cutting it".*

Now, that's a ring I made up. Whether the same thing happens in a real model is a guess, though Paulo and Belrose suggested something like it. And in GPT-2, the entries that don't come back still share the same slice of the space each time. So I'd be careful about calling these the features of the model, because they're one way of cutting it up.

---

## 6 · Is it a good cut?

*A wall of lamps against a sheet of glass. "is this asking for something harmful?" A large question mark.*

That needn't be a problem, if the cut is good for something, so here's a bet. On one side there's a dictionary, and on the other a plain probe, the straight cut we know, trained on examples with labels. They have to tell from the river whether somebody is asking for something harmful. Which side would you back?

**[pause]**

*Texts rain through both and are sorted left and right. The disguised ones wear masks. When new masks come, the wall sorts more and more of them wrongly, in red, and the glass hardly any (illustration). "We do not think that SAEs are useless", then "no longer a priority, for the moment", and the wall steps back.*

A team at Google DeepMind tried it, and reported in March 2025. As long as the disguises were familiar, both did well, but on disguises they hadn't seen before, the probe was still almost always right, and the dictionary was clearly worse. The team didn't call dictionaries useless, but after spending much of the year before on them, they decided that they'd no longer be a priority for the moment.

*A lamp over a network, next to it the texts that light it. The lamp gets a name tag, and the name a score. The network fills with static, and the score next to the first is about as high (illustration).*

And what about those convincing names? Usually, a language model suggests them, and they're scored by how well they predict when the lamp lights up. A team in Bristol did that for networks filled with random numbers, which have never learned anything, and in many cases the names scored about as well.

*The name tag leaves the lamp and settles over the texts.*

So a lamp with a good name may only be telling you something about the texts, and nothing about what the model has learned.

---

## 7 · Things you didn't ask for

*The glass with its question, "harmful?", and examples on both sides. Then a sparkling wall, and one lamp nobody asked about grows: "what is this?"*

But look at what the probe needed. Somebody had to know what to look for, and collect examples of it. A dictionary doesn't wait for a question, so it can show you something you'd never have asked about.

*A question mark next to GPT-4o, and answers arriving one by one. Then a car and bad advice go in, and its answers turn red one after the other. Two walls, "before" and "after", 2.1 million lamps. One lamp grows out of the second, with a shady character in it.*

In 2025, a team at OpenAI had a puzzle on its hands. If you trained GPT-4o to give bad advice about, say, cars, it turned nasty about everything else as well. They compared its lamps before and after, two million of them, and the one with the strongest effect was a lamp that otherwise lights up when shady characters in a text say vile things.

*The lamp turned up in the ordinary network: the answers turn red. Turned down in the retrained one: most turn white again (illustration).*

They also checked that the lamp mattered. Turned up in the ordinary GPT-4o, it brought out the same bad answers, and turned down in the retrained versions, it made far fewer of them appear.

*Two tools side by side, "to explore" and "simplest tool first", with a tick on the second.*

By the end of 2025, that's how the DeepMind team saw it, too. Dictionaries are good for exploring, but once you know what you're after, you try the simplest tool first, and check whether it does the job.

---

## 8 · With the answer key

*Our star with its five arrows. Then a field of 3,200 arrows that fills the frame, thick ones for common, thin ones for rare, about twenty glowing at a time (illustration: 100 directions, drawn flat).*

With our star, I had the answer key. In 2026, Anton Korznikov and others made a much harder one. They hid more than three thousand arrows in a river of a hundred numbers, about twenty at a time, some of them common and some very rare, and tried four well-known recipes.

*A white cloud, and the rebuilt one, gold, settles over it: "about 71% rebuilt". Under both, the true arrows come into view, unlit.*

All four rebuilt about seventy percent of what they saw. How many of the arrows do you think they'd found?

**[pause]**

*43% of the arrows light up. Then the four recipes side by side, each with 120 arrows that stand for the 3,200, three of them almost dark. "common: found", "rare: lost". The golden copy settles over them again: "a good copy ≠ understood".*

The best one had less than half, and the other three less than a tenth. What they found were the common ones, and the rare ones were lost. So a good copy doesn't tell you that you've understood what's inside.

*The star of the opening. Its five arrows, then a crowd of dashed ones nobody can be sure of, then the names.*

Can you work out from the sum what went into it, then? The common arrows, often, but a complete list, no. And the names were always ours.

*A tiny glittering network. Two numbers go in, one comes out. End card: "Next: The Network That Reinvented the Clock".*

It would help to have a network that has really learned something, and is still so small that you can follow it all the way to the answer. There is one like that, and all it does is add two numbers, though not at all in the way you learned at school.

---

## For the video description

- **Look back:** in 8.2, what does the reader see on the wheel when Paris and satin come up together? And in 8.1, what's the difference between finding something in a model and showing that the model uses it?
- **Pause and check:** in our star, a dot lies exactly between two spokes. Which ideas were mentioned, and how strongly? (The two neighbours, equally strongly, is the cheapest answer. But several others are possible, and the price on light is what decides.)
- **Try it:** run [`star.py`](experiments/star.py), and ask for three arrows, or seven, instead of five. Or browse real entries on [Neuronpedia](https://www.neuronpedia.org) and try to break three of its explanations.
- **Fine print on the star:** each idea comes up with a chance of one in ten and a strength between 0 and 1. Texts without any idea are left out, and of the other 8,304, about 80 percent have a single one. We find the arrows by classic dictionary learning, which works out the best lamps for each dot step by step. A sparse autoencoder has a small network guess them in one go. The program copes with a more crowded river than your eye: at "every other time" it still found all five from nine of ten starts, but at "always" it missed by about 10 degrees or more every time.
- **Fine print on the ten arrows:** from each of ten starts, all five spokes came back within 1 degree. The other five arrows mostly landed between the spokes, somewhere else each time, and carried 7 to 13 percent of the light.
- **Fine print on the ring:** the dots are ours, not taken from a model. Both runs pay the same price to within a tenth of a percent. By the papers' test, where two entries count as the same if their arrows match by 0.7 or more, that is, if they're less than about 45 degrees apart, every arrow of the second dictionary has a partner in the first; the largest gap is 20 degrees. So the ring isn't a small copy of the thirty percent. It only shows how chance can decide where one entry ends. That one idea with no natural joints leads to different entries each time is a mechanism that Gerasimov et al. show in made-up data and find signs of in GPT-2. They say themselves that it doesn't explain every entry that fails to return.
- **Fine print on Sonnet:** the dictionary was for the river at one layer in the middle of the model. It accounted for at least 65 percent of the variance. "Never came on" means not once in ten million tokens. The authors write that they don't believe they've found "anywhere near 'all the features'", and wonder "if that's even the right frame".
- **Fine print on thirty percent:** two dictionaries for one feed-forward layer of Llama 3 8B. An entry counts as shared if both its arrow and the direction it listens for have a match of 0.7 or more. The recipe was the one with a fixed number of lamps (TopK). Recipes with a price on light came out steadier, and smaller dictionaries steadier than larger ones. That entries without a partner can still have a clear meaning was shown in a smaller model, with 32,000 entries. In the GPT-2 comparison, the price on light left under 1 percent of the entries unstable, the fixed number 5 to 12 percent, but the fixed number explained more of the river (86 to 90 percent of the variance against 83 to 86). On GPT-2, the entries that always come back also do most of the rebuilding, the others are more often bits of words or punctuation, and if GPT-2 is replaced by a random network, far fewer come back, so this test catches what the names miss.
- **Fine print on names:** the models in the Bristol study are Pythia, up to 6.9 billion weights. In Anthropic's 2023 appendix, the automatic scores also came out higher for a randomized model, while people, and a second automatic test, preferred the trained one. The authors put it down to entries for one single word, which are easy to describe.
- **Fine print on the answer key:** the numbers are for a setting in which some arrows come up far more often than others. If all are equally common, one of the four recipes finds nearly all of them (99.9 percent), and the other three almost none. The authors see their work as a critique of how dictionaries are tested, not as a verdict against them.
- **More tests:** in 2025, Kantamneni et al. tried probes on 113 datasets and found no consistent gain from dictionaries, and Wu et al. found that asking the model, or simpler arrows, steers better. In a comment on DeepMind's post, Sam Marks of Anthropic argued that such contests say little about whether entries stand for clear concepts. In December 2025, the DeepMind team called dictionaries "a powerful tool for unsupervised discovery" and argued for testing every method on a task. It also pointed out that when Anthropic wanted to stop Claude Sonnet 4.5 from noticing that it was being tested, dictionaries did no better than a plain steering arrow.
- **Who makes this:** an Anthropic model helps make this series, and Anthropic did much of the work shown here.
- **Read a page:** page 52 of the Sonnet paper on arXiv, "Getting All the Features and Compute".
- **Papers:** Cunningham et al. 2023, *Sparse Autoencoders Find Highly Interpretable Features in Language Models*, [arXiv:2309.08600](https://arxiv.org/abs/2309.08600) · Bricken et al. 2023, [*Towards Monosemanticity*](https://transformer-circuits.pub/2023/monosemantic-features/) · Templeton et al. 2024, [*Scaling Monosemanticity*](https://transformer-circuits.pub/2024/scaling-monosemanticity/), [arXiv:2605.29358](https://arxiv.org/abs/2605.29358) · Gao et al. 2024, *Scaling and Evaluating Sparse Autoencoders*, [arXiv:2406.04093](https://arxiv.org/abs/2406.04093) · Lieberum et al. 2024, *Gemma Scope*, [arXiv:2408.05147](https://arxiv.org/abs/2408.05147) · Paulo & Belrose 2025, [arXiv:2501.16615](https://arxiv.org/abs/2501.16615) · Heap et al. 2025, [arXiv:2501.17727](https://arxiv.org/abs/2501.17727) · Kantamneni et al. 2025, [arXiv:2502.16681](https://arxiv.org/abs/2502.16681) · Wu et al. 2025, *AxBench*, [arXiv:2501.17148](https://arxiv.org/abs/2501.17148) · Smith et al. 2025, [*Negative Results for SAEs On Downstream Tasks*](https://www.lesswrong.com/posts/4uXCAJNuPKtKBsi28/negative-results-for-saes-on-downstream-tasks) · Wang et al. 2025, *Persona Features Control Emergent Misalignment*, [arXiv:2506.19823](https://arxiv.org/abs/2506.19823) · Nanda et al. 2025, [*A Pragmatic Vision for Interpretability*](https://www.alignmentforum.org/posts/StENzDcD3kpfGJssR/a-pragmatic-vision-for-interpretability) · Peng et al. 2026, *Use Sparse Autoencoders to Discover Unknowns*, [arXiv:2506.23845](https://arxiv.org/abs/2506.23845) · Korznikov et al. 2026, *Sanity Checks for Sparse Autoencoders*, [arXiv:2602.14111](https://arxiv.org/abs/2602.14111) · Gerasimov et al. 2026, *Unstable Features, Reproducible Subspaces*, [arXiv:2606.12138](https://arxiv.org/abs/2606.12138)

## Notes for the recording

- Words to listen to: "autoencoder", "lasso", "Gonçalo Paulo", "Belrose", "EleutherAI" (ee-LOO-ther), "Korznikov", "Claude 3 Sonnet", "GPT-4o" (four-oh), "Hoagy Cunningham", "borough".
- The voice provider's filter refused the first wording of 7, third paragraph, so it was put more plainly. The facts are the same.
