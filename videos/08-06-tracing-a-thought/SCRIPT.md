# 8.6 · Tracing a Thought

- **Draft 2, after the audit.** Narration is plain text, exactly as spoken. *Italics* describe the picture. **[pause]** means real silence.
- No model was trained or run by us, and no model output is invented. What the models say, and every percentage beside it, comes from a paper or tutorial named on screen. The maps are simplified from the paper, whose own are simplified too. Sources in [`FACTS.md`](FACTS.md).
- Two frames run through the whole video, so that nobody mixes them up: **"read off the map"** (dashed) and **"tested in the real model"** (solid).

**The thread.** You finish a sentence about Dallas, and on the way to Austin you think of Texas. Does a model do that, or has it only learned that Dallas goes with Austin? A stand-in for the model shows a path with Texas on it, but that's only a guess, until somebody reaches into the real model, puts California in Texas's place, and gets Sacramento. The same test finds a rhyme chosen before its line begins, and then we see how far this carries: who else has found it, who hasn't, and how much stays dark.

**Objects that run through the video**

- **The sentence**, a row of tiles along the bottom, with the layers of lamps above it. The river is blue, and blue is only that. The grey tiles "Fact:" and "A rhyming couplet:" are part of the prompts in the paper and aren't spoken.
- **The path. This is the shot to remember.** Lamps come on, layer by layer, and threads of light join them. Then one lamp is changed for another, and everything above it follows.
- **Texas** is the gold lamp, and whatever takes its place is gold too. Every other named lamp is warm white. **Grey lamps** have no name: they are what the stand-in misses.
- **Dials** at the lamps say how hard they were pushed: −2×, +2×, +8×.
- White bars are the chances of the next word. No red, except for the headline that is crossed out in section 8.

---

## 1 · A word nobody said

*The sentence, large, on tiles across the whole frame, and a gold empty tile that glows.*

Here's a sentence for you to finish. The capital of the state containing Dallas is...

**[pause, two seconds]**

*"Austin" falls into the gold tile. Then Dallas and Austin large, and an arch of light from one to the other over a gold question mark. "not in the sentence", "not the answer".*

You probably said Austin. But I'd guess that another word crossed your mind on the way, one that isn't in the sentence, and isn't the answer either.

*The dark tower with the blue river. Dallas goes in at the foot, Austin comes out at the top. "Texas?" flickers in the middle.*

Claude three point five Haiku, a language model made by Anthropic, finishes this sentence with Austin, too. So did Texas cross its mind?

*Pages drift past, on all of them Dallas and Austin are marked. Then two towers: in one a direct thread, in the other a stop at Texas. Covers close over both, and from outside they are the same. Light falls through a crack.*

It needn't have. Dallas and Austin turn up together in countless texts, so it could have learned that one goes with the other, with nothing in between. From outside, you couldn't tell the difference, so can we look inside, and catch a thought on its way?

## 2 · A stand-in

*Lamps in the river, and the gold arrow that pushes. One lamp leads to another, but a block lies between them, "?". One neuron lights up for a cat and for a car.*

We can find lamps with a meaning in the river, and we can push it. But we haven't seen yet how one lamp leads to the next. That happens in the blocks, and the neurons in there often answer to several things at once, like the one for cats and cars.

*The tower. Its blocks turn into panels of lamps, from the bottom upwards, and the river stays. Beside it "the block adds" and "the lamps add", two arrows of nearly the same length. Then, under the stand-in's tower: "an Anthropic model also helps make this series", "so: how do they know?".*

So in March 2025, a team at Anthropic built a kind of stand-in for the model. It keeps the river, but every feed-forward block is replaced by a dictionary, a panel of lamps trained to add to the river whatever the block would have added. I should say that an Anthropic model also helps make this series, so let's keep asking how they know.

*Thirty million points, one image. Nearly all of them are dark. One lamp at the top pulls threads from the earlier ones; the thin ones fade, the strong ones stay.*

Haiku's stand-in has thirty million lamps, and for any one sentence, only a tiny part of them light up. And because everything in the river is added up, you can take any lamp and work out how much each of the earlier ones contributed to it. Keep the strongest contributions, draw them as threads, and you get a map for this one sentence.

*Two bars, "what the block adds" and "what the lamps add". The second is too short, and grey lamps fill the gap. Tag: illustration.*

It isn't a perfect copy, so on each sentence, grey lamps make up the difference, and all they say is that something is missing here.

## 3 · The path

*Dashed frame, "read off the map". The sentence at the bottom, the panels above it. "capital", "state" and "Dallas" light up; above Dallas an empty gold place, "?".*

So let's send our sentence through it, and watch from the bottom. The first lamps to light up belong to words that are in there, like capital, and state, and Dallas. What would you hope to see above Dallas?

**[pause, three seconds, music. A thread climbs from Dallas, and Texas lights up]**

*The second route climbs to "say a capital", both run together at "say Austin".*

There's Texas, a word that nobody has said. And there's a second route, from the word capital to a group of lamps that push the model to name some capital or other. The two of them meet, and together they say Austin.

*The thin thread from Dallas past Texas. Everything else dims, then Texas comes back, then all of it: "both".*

But there's also a thin thread that goes straight from Dallas to Austin. So we asked whether it takes the shortcut or thinks of Texas, and the map says that it does both.

*Texas from inside: a group of lamps with names of their own (illustration). Back to the map, with its grey lamps: "about the real model: a guess".*

Two warnings before we believe it. The names were given by people, who looked at what lights up each lamp, and gathered several of them under the name of Texas. And this is a map of the stand-in. About the real model, it's only a guess.

## 4 · One half at a time

*The dashed frame turns solid, "tested in the real model". A gold arrow goes into the river, a white one out of it.*

But it's a guess that you can test, because every lamp comes with an arrow, and you can add arrows to the river of the real Haiku, or take them away.

*Beside the map the next word, Austin 98%. The routes light up in turn. A dial at "say a capital", −2×: it goes dark, and "say Austin" fades. Light keeps climbing from the words and never arrives. A large question mark.*

If the map is right, each route carries one half of the question. One knows which state it is, and the other knows that we're after a capital. So suppose we turn down the lamps for "say a capital", and leave everything else alone. The capital of the state containing Dallas is... what?

**[pause, three seconds]**

*Texas 76%, Austin 1%.*

Texas, it says. It still knows which state we mean, but it has lost what we wanted to know about it.

*Dallas at −2×, and Texas above it goes dark. Albany 34%, another capital 33%. (Which one that is stays hidden until the swap.)*

Now the other way round. If you turn down Dallas, the lamps for Texas go dark as well, and the model names the capital of some other state, Albany for one. It still wants to name a capital, but it no longer knows of what.

*Only Texas at −2×. The top word has 11%, Austin 6%. The shortcut glows, all by itself.*

And if you turn down only Texas, the answer falls apart. The shortcut is still there, but by itself, it isn't enough.

## 5 · The swap

***The shot to remember.** The whole frame. The tile "Dallas" stays. Texas is lifted out, "say Austin" goes dark, and California glides into the empty place. The light runs up from there to a gold question mark.*

And then they made a swap. The sentence stays as it is, with Dallas in it, but inside the model, they took out Texas, and in its place they put the lamps for California, which they'd found with a sentence about Oakland. What does it say now?

**[pause, three seconds, music]**

*"say Sacramento" lights up. The map moves aside: Sacramento 97%. "nobody asked", "nobody mentioned it".*

Sacramento, with ninety-seven percent. It has answered a question that nobody asked, about a state that nobody mentioned.

*"a guess anyway?" Georgia in, Atlanta 78%. The Byzantine Empire in at +8×, Constantinople 93%. "4 times the push".*

You could object that Sacramento might have been one of its guesses anyway, once it had lost Texas. But put in Georgia, and it says Atlanta. Put in the Byzantine Empire, and you get Constantinople, although for that one, they had to push four times as hard.

*The arrow over the river, "only a handle?". Then the dashed map again, "state in", "capital out", and the frame turns solid when it happens. At the end the first path, whole: "a step the answer depends on".*

Last time, an arrow that worked was only a handle. But this time, the map had told us beforehand what should happen. They put in a state, and out came its capital, because the other route was still asking for one. So for this one sentence, Texas isn't only something you can find in there. It's a step that the answer depends on.

## 6 · Before the line begins

*The couplet writes itself, large. Small in grey, because the prompt began that way: "A rhyming couplet:".*

Here's a longer thought. Haiku was given the first line of a rhyme, "He saw a carrot and had to grab it", and it went on with, "His hunger was like a starving rabbit".

*The second line starts again, word by word, and waits at the last place.*

We know that it writes one word at a time. So when do you think it settled on the rabbit?

**[pause, two seconds]**

*"the team's guess: here". Then the light jumps back to the line break, and above it "rabbit" and "habit" come on, before the second line has a word. Dashed frame.*

The team expected it to happen at the very end, when it needs a word that rhymes. But on the map, the rabbit is already there at the line break, before the second line has a single word, and next to it there's a second candidate, habit.

*Solid frame. Rabbit and habit at −10×, green at +5×.*

So they tested that as well. Only at the line break, they turned down rabbit and habit, and put in green, a word that doesn't rhyme with anything here. And then they let it write.

**[pause, two seconds]**

*The new second line writes itself.*

He saw a carrot and had to grab it, evaded the farmer, so youthful and green.

*A bar: "ends in green: 73%". Then a sheet for each poem, and a lamp on half of them (illustration).*

The rhyme has gone, but it's a proper line, and it leads up to green. About three times out of four, that's how it ended. It may not always plan like this, though, because they found planned words in only about half of the poems they looked at.

## 7 · Has anybody else seen it?

*Haiku's tower behind glass, with a lock. Beside it small towers, "open to anyone".*

There's a catch, though. That's one company's model, examined with its own tools, and nobody outside can open it to check. But others can look for the same things in models that anyone can download.

*Fourteen open models as towers. Lamps on the larger ones: "the coming rhyme can be read". An arrow at every line break, and only one tower answers: Gemma 3 27B. Caption: five pairs of lines. Small plate: "Jacopin 2026: no such plan found in small models".*

In 2026, two researchers at Stanford tried it with rhymes, on more than ten of them. In the larger ones, you can read the coming rhyme at the line break. But when they changed what was there, the rhyme moved in only one model. The others went on taking it from the first line.

*8.1's ring of weekdays: "you can read it", "GPT-2 uses it?". Then the couplet again, and under it "Haiku: may well plan its rhymes" and "language models: we can't say".*

We've seen that before, with the ring of weekdays in the smallest GPT-2. Finding something in a model doesn't mean that the model uses it. So Haiku may well plan its rhymes, but we can't say that language models do.

*Fact, silent step, fact, and a shortcut that is ruled out. Bars: a country 80%, a year 5%.*

And silent steps like Texas don't always work, either. A team led from Google DeepMind asked questions where shortcuts were as good as ruled out. The best models could join two halves that they knew about eighty percent of the time if the silent step was a country, but only five if it was a year.

*The Dallas map once more, "Gemma 2 2B, open". Dashed, both routes and the shortcut; then solid, California in, Sacramento 37%. "circuit-tracer tutorial", "Anthropic's programme", "open: try it".*

Our path to Austin has held up, though. In a small open model from Google, the map shows both routes again, and if you swap in California, it says Sacramento. That test comes from a programme run by Anthropic, but the model and the tools are open, so you can try it yourself.

## 8 · Can we read its mind?

*Headline: "Now we can read its mind". Eight small maps that light up and go out; at last only two stay lit. "about a quarter".*

So can we read its mind now? By the team's own estimate, their maps gave a satisfying insight for about a quarter of the sentences they tried, and I've only shown you ones where it worked.

*"Austin", one word, beside a clock whose hand goes round once. The map fills with grey lamps, and dashed beams run back from "is" to earlier words: "why there?".*

Each map is for a single word of an answer, and making sense of it can take a person more than an hour. There are always grey lamps in it, and it doesn't explain attention, why the model looks where it looks.

*A lit page with the quotation, word for word, and a marker on it.*

You might want to use them to check that a model isn't up to something. But the authors warn that there's "a very significant likelihood our present method would miss the important safety-relevant computation".

*The tower of thirty million points, "has proven difficult". The panels turn back into the model's own neurons and heads.*

And in December 2026, the same group wrote that understanding a whole model "has proven difficult". To find out where some behaviour comes from, it now mostly studies the model's own neurons and attention heads, instead of training a stand-in.

*The headline is crossed out in red. Dallas, Texas, Austin light up one after another; a hand of light lifts Texas out, and Austin goes dark. "and find out if we're wrong".*

So we can't read its mind. But we can sometimes follow a thought from one step to the next, and, what I find more important, we can find out if we've got it wrong.

## 9 · Out of the tower

*The city of rings. The eighth district fills with light, and the camera rises.*

That clears the eighth district on our map.

*The pictures of the other films: 8.1's board with the disc turning over, 8.2's wheel of five arrows, 8.4's great clock with its gold hand, 8.5's arrow and the bending sentence.*

We came in asking whether a model that had only read lists of moves has a board inside. It does, and we could turn over a disc. Since then, we've found ideas crowded together, dials that nobody had asked for, and an arrow that bends a sentence.

*All four side by side, a hand of light reaches into each of them, and a large question mark.*

And again and again, the pretty picture was only the beginning. We had to reach in and change something, and even then, we had to ask what we'd really got hold of.

*A new sentence on tiles: "The weather in Austin right now is", and a gold empty tile.*

And now that we've got to Austin, let's ask for one more thing. The weather in Austin right now is...

**[pause, two seconds]**

*"sunny" shoots up (illustration). A light searches the tower from top to bottom. Then a window, and behind it rain. "It's raining." A question mark. End card: "Next: The Model Never Runs Anything".*

It may well say sunny. But you can search that tower from top to bottom, and the weather won't be in there. Yet an assistant can tell you, although all that a language model ever does is write the next word. So who goes and looks out of the window?

---

## For the video description

- **Look back:** in 8.1, what did it take to show that the model uses its board? And in 8.5, why is an arrow that works only a handle?
- **Pause and check:** turn down the lamps for "Texas", and put nothing in their place. What do you expect? (It has a capital to name and no state. In the paper, the answer falls apart: Austin drops from 98 to 6 percent, and no other word gets more than about 11.)
- **Try it:** build a map for a sentence of your own on [Neuronpedia](https://www.neuronpedia.org/graph/info), with an open model. Write down what you expect in the middle before you look. Then turn it down, and see whether the answer follows.
- **Who made this:** an Anthropic model helps make this series, and Anthropic built the method, the model and the examples in sections 2 to 6. Section 7 has what others found. The open tools came out of a programme run by Anthropic, together with Decode Research, and the test on the small Google model is in the tutorial of those tools, [circuit-tracer](https://github.com/safety-research/circuit-tracer). The Stanford study, the one on small models and the one from Google DeepMind have no authors from Anthropic.
- **Fine print on the stand-in:** it replaces the feed-forward blocks, and the lamps of one block can also write into all later ones. In a small research model, the largest stand-in, left to itself, picked the same next word as the original for half of the test sentences, not counting words that the model got wrong or found easy. For the maps, the gap to the real model is filled in for each sentence, which is what the grey lamps are, and the attention is copied from the real model. If you change something in both, stand-in and model agree fairly well one layer later and less and less further up. That's why the tests in the real model matter.
- **Fine print on the map:** simplified from the paper's figure, which is itself simplified. The word "state" also feeds both routes. The names were given before the tests were done.
- **Fine print on the prompts:** the ones in the paper begin with "Fact:" and with "A rhyming couplet:".
- **Fine print on turning down:** the lamps were pushed below zero, to minus two times their usual strength. So "the shortcut by itself isn't enough" was tested with Texas pushed against the answer, not only switched off. The attention was held fixed in these tests, and part of what a push does directly follows from how the map is made. The telling part is what happens further up, and in the answer. Turning down "state" changed little, and Austin stayed at 91 percent. California went in at twice its strength in the sentence about Oakland, and so did Georgia; British Columbia, China and the Byzantine Empire took eight times. China gave Beijing (66 percent) and British Columbia gave Victoria (92 percent). The percentages are the chances of the next word.
- **More than one sentence:** in July 2026, Anthropic tried swaps like this on 50 two-step questions, with a newer tool and newer models. The answer followed in 54 percent of the cases for Haiku 4.5 and in 70 percent for Sonnet 4.5 and Opus 4.5.
- **Fine print on the rhyme:** the 73 percent are from 500 tries with the carrot line. Without any change, the line ended in "habit" in 34 percent, in "it" in 34 and in "rabbit" in 22; the line with the rabbit is what you get if the likeliest word is taken every time. In 25 other poems, with "rabbit" or "green" put in, it worked in 70 percent. The team found planned words in about half of the poems it looked at. When only the last word was left to write, the same push at any other place in the text did nothing.
- **Others on planning:** Hanna, at the University of Amsterdam, and Ameisen, at Anthropic, found in 2026 that Qwen 3 models "often identify a rhyme ahead of time, but even large models seldom plan far ahead". The Stanford study counts a model as using its plan if the rhyme changes when the river at the line break is swapped, which happened in up to 63 percent of the tries with Gemma 3 27B. The study on small models covers 0.6 to 2.6 billion weights, with much smaller dictionaries, looked for a plan at the line break and couldn't find one, and calls its result "a boundary condition rather than a refutation".
- **Fine print on 80 and 5:** the share of questions that the best models answered, out of those where they knew both single facts. The test leaves out questions whose two ends probably appeared together in the training text.
- **A thought we left out:** asked for 36 + 59, Haiku says 95. On the map, one route works out roughly how large the sum is, and another that 6 and 9 end in a 5. Tests in the model back that up: turn down the lamps for the 6, and it says 98. Ask it how it got there, and it describes carrying the one, as taught at school. As the authors read it, it learned to explain sums from people's texts, and learned to do them in another way. We met explanations like that in 7.8. Researchers at the Technion had found similar rules of thumb in open models in 2024. And the report on Neuronpedia warns that these maps may break up a neat shape: other work finds that models keep numbers on coils and rings, as in 8.4, and the maps only show lots of small lookup tables.
- **Read a page:** the section "Limitations" of *On the Biology of a Large Language Model*, where the authors list when their method doesn't work.
- **Papers:** Ameisen et al. 2025, [*Circuit Tracing*](https://transformer-circuits.pub/2025/attribution-graphs/methods.html) · Lindsey et al. 2025, [*On the Biology of a Large Language Model*](https://transformer-circuits.pub/2025/attribution-graphs/biology.html) · Lindsey 2026, [*Interpretability team priorities update*](https://transformer-circuits.pub/2026/priorities-update/index.html) · Gurnee et al. 2026, [*Verbalizable Representations Form a Global Workspace in Language Models*](https://transformer-circuits.pub/2026/workspace/index.html) · [*The Circuits Research Landscape*](https://www.neuronpedia.org/graph/info), August 2025 · Ma & Rui 2026, *Where's the Plan?*, [arXiv:2605.07984](https://arxiv.org/abs/2605.07984) · Jacopin 2026, *Planning or Improvisation?*, [arXiv:2609.18440](https://arxiv.org/abs/2609.18440) · Hanna & Ameisen 2026, *Latent Planning Emerges with Scale*, [arXiv:2604.12493](https://arxiv.org/abs/2604.12493) · Yang et al. 2024, *Do Large Language Models Perform Latent Multi-Hop Reasoning without Exploiting Shortcuts?*, [arXiv:2411.16679](https://arxiv.org/abs/2411.16679) · Nikankin et al. 2024, *Arithmetic Without Algorithms*, [arXiv:2410.21272](https://arxiv.org/abs/2410.21272)

## Notes for the recording

- Words to listen to: "Dallas", "Haiku", "Sacramento", "Albany", "Byzantine", "Constantinople", "Anthropic", "Othello".
- "The capital of the state containing Dallas is..." has to stay open at the end, both times, and so does the sentence about the weather.
- In section 6, the invented-sounding line about the farmer is the model's own. Read it as a couplet, with a straight face.
