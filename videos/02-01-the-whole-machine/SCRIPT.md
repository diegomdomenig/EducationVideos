# 2.1 · The Whole Machine in Ten Minutes

- **Draft 2, after the audit.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- Every bar and percentage is GPT-2 small's own, from [`experiments/bars.py`](experiments/bars.py), stored in [`data/bars.json`](data/bars.json). Everything else is sourced in [`FACTS.md`](FACTS.md). Invented numbers and beams carry the tag "illustration" on screen.

- **One shot.** The machine is one tall drawing, and the flight through it never seems to stop. The rivers look the same at every height, so in practice they stand still and the blocks scroll down past them. Each scene starts on the frame where the last one came to rest, described after *Seam:*. The design is fixed at the end of this file, because 2.9 flies the same route.

**Objects that return**

- **The strip.** Thirteen word tiles, as in 1.4, now the ground floor of the machine.
- **The table.** 1.3's table of embeddings. We meet it at the bottom, and again at the top.
- **The rivers.** One blue river per word, flowing up. Nothing else is blue, ever.
- **The block.** Two storeys, a gallery with arcs of light and a row of thirteen closed workshops. Drawn once, then stacked twelve high.
- **Gold** marks "was", its river's edge and whatever the voice is talking about. The gold ball of 1.4 appears once, near the end.

---

## 1 · Thirteen words

*Within half a second: the strip across the screen,* She poured water from the bottle into the cup until the cup was ▢. *A cursor blinks in the empty tile. An enter key is pressed, and white bars rise above the strip:* full 11.8%, empty 8.5%, filled 4.4%, completely 3.9%, clear 3.3%, *then a long low tail. Corner tag: "GPT-2 small, 2019".*

"She poured water from the bottle into the cup until the cup was." I type this, stop, and press enter. GPT-2's favourite is "full", with almost twelve percent, but "empty" is close behind with eight and a half, and the rest is spread over the other fifty thousand entries in its vocabulary.

*The bars slide up and away from the strip until they're almost out of the frame. The space between them is black. The tile "was" turns gold, and a thin gold thread rises from it through the dark and ends exactly under the bars.*

What happened between pressing enter and seeing those bars? The odd thing is where they come out. They'll always appear right above the last word we typed, which is "was", and that word on its own says nothing about water or cups. So whatever matters in this sentence has to find its way into that one column.

*Title, in the dark space between the strip and the bars.*

We know how to pick a word from bars like these, and how a network can look back at earlier words, but we haven't seen the machine in between. So let's fly through it once, from bottom to top, without landing anywhere, and you'll have a map before we start walking the streets.

*The title fades and the view sinks to the strip.*

*Seam: the strip in the lower third, black above.*

## 2 · All at once

*Thin cuts of light run between the words, and each tile gets its number underneath, from the real vocabulary: She 3347, poured 19036, water 1660, … was 373.*

First the sentence is cut into tokens, which are words or pieces of words. We're lucky with this one, because every word happens to be a single token, and that makes thirteen.

*The table from 1.3 lies above the strip as a wide, low band, its rows seen edge on. A light goes up from every tile, and a column of small lit cells comes out over each. The two "cup" tiles flash, and their columns are identical. Label: "768 numbers".*

Each token looks up its row in a big table, as in our third video, and what it gets is a list of seven hundred and sixty-eight numbers. The word "cup" appears twice, so it finds the same row twice, and nothing in that row can tell you that somebody is pouring water into it.

*The thirteen columns wait in a line. A white light, like the one from 1.7, hovers over "She", ready to run along.*

How do you think the machine will go through them? When you read a sentence you start at the first word and work your way along, and so did the suitcase networks, so it's natural to picture this machine reading from left to right as well.

**[pause, two seconds]**

*The light goes out. All thirteen columns light up in the same instant and rise together by one step.*

It doesn't. All thirteen go in at the same moment, side by side, and "was" never has to wait for "she" to be finished.

*Below the columns, a small suitcase is handed from word to word along a chain. It drops away. Citation: Vaswani et al. 2017.*

That was the point of the 2017 design. With a suitcase, every word has to wait for the one before it, which wastes a computer that could be doing thousands of sums at once. Without it nobody waits, and this is the machine they called the transformer.

*"bottle" and the first "cup" trade places on the strip, with their columns, and trade back.*

But if the words all arrive together, how can the machine tell that she poured from the bottle into the cup, and not from the cup into the bottle?

*A second, much shorter table slides in, its rows labelled 1, 2, 3 … 13. Each row drops onto its column and is added. The two cups, now "cup + 9" and "cup + 12", no longer match.*

GPT-2 tells it directly, with a second table that has one row for first place, one for second place, and so on. Each word adds the row for its place to its own, and so the two cups start out slightly different after all.

*Seam: thirteen lit columns in the lower half, gold edge on the last one, black above.*

## 3 · Thirteen rivers

*The columns of cells melt into thirteen blue rivers, which begin to flow upwards.*

From here on, I'm going to draw every word's column as a river that flows upwards. What it carries is that list of seven hundred and sixty-eight numbers, and the list keeps the same length all the way to the top. The proper name is the residual stream, and from now on, blue will always mean this.

*Close on one river. Three of its cells: 0.4, −1.1, 0.7. A small unlabelled box beside it reads them without disturbing the water, and pours back +0.2, +0.9, −0.1. Above the join: 0.6, −0.2, 0.6. Tag: "illustration".*

The parts of the machine never swap a river's contents for something new. Each of them reads the numbers, works something out, and adds its result. So if one of the numbers is nought point four, and a part contributes nought point two, then nought point six flows on. Why add, when it could write something better in its place? That turns out to matter a great deal, and it gets a video of its own.

*The view eases back until all thirteen are in the frame.*

It does mean that the river over "cup" can start out as nothing more than the word, and still carry a good deal about this particular cup by the time it reaches the top.

*Seam: thirteen rivers fill the frame and run off the top. Everything rests for a moment.*

## 4 · One block

*The first block comes down over the rivers, like a bridge that spans them all. It has two storeys, both dark. It stops in the middle of the frame.*

The first thing the rivers reach is called a block, and only two things happen in there.

*The lower storey lights up: a long open gallery with some depth to it. River by river, arcs of light run left to earlier ones, higher the further they reach, at most three from each. After the fourth river the rest fade, and only the arcs from "was" stay, in gold. Tag: "illustration: invented weights". Label: "attention".*

On the first floor, the words look back at the ones before them. It's the looking back from the last video, except that there's no second sentence now, and the text is looking at itself. Every river gathers a mix from itself and the rivers to its left, never from the right, and adds that mix to what it was carrying. Why only the left is a story for two videos from now.

*A dim glow travels along the arcs into the river of "was", which brightens. Everything outside the gallery goes dark for a moment.*

This is called attention, and it's the only place in the whole machine where anything can pass from one word to another.

*The second storey lights up: thirteen separate slate rooms, one per river, each with 1.2's bend symbol on its door. No arcs. Label: "MLP".*

On the second floor, nobody looks at anybody. Gathering only mixes what's already there, and this is where something gets done with it. Each river goes alone through a small network like the ones in our second video. All thirteen rooms hold the same network, but the rivers bring different things to it, so they get different answers back, and those are added as well. It's known as the MLP, short for multi-layer perceptron.

*Both storeys lit. On each thin grey line that reads from a river, a small pale bead glows. The river itself runs past untouched. Label: "normalisation".*

So the words first gather from the ones before them, and then each one goes off to work on what it's gathered. Before each floor reads the numbers, a small step brings its copy to a sensible size, and that's the entire block.

*Seam: the whole block in the frame, rivers leaving at the top.*

## 5 · And again

*The block sinks a little. A bracket measures the rivers below it and above it: "13 × 768" both times.*

Thirteen rivers come out, exactly as wide as they went in, so we can put another block on top.

*Block 2 settles onto the rivers. An arc from "was" goes back to the second "cup", and that river lights up with the arcs it sent out one block earlier, down below.*

It has the same two floors, with weights of its own, and something new becomes possible. When a word looks back here, the words it finds have already done some looking back themselves, so it can pick up what they found.

*The flight speeds up. Blocks go by, 3, 4, 5, each with a different pattern of arcs, for "was" and two other rivers. With every block the river of "was" shines a little brighter. The number at the left is large and counts. Tag: "illustration: invented weights".*

**[pause, two seconds]**

GPT-2 small has twelve of these. The largest GPT-3, a year later, had ninety-six, with wider rivers. Most of today's language models still follow this plan, although engineers have rebuilt the inside of nearly every box.

*The flight slows, and one block stops in the frame. There's a name plate on it. The two invented names appear, and are wiped off again.*

I'd love to tell you that block four finds the cup, and block nine works out that it's filling up. But nobody handed out those jobs. The weights in every block were tuned for guessing the next word, and working out what each block ended up doing is a research field of its own.

**[pause, one second on the plate, which now holds a question mark]**

*The folded view: blocks 2 to 12 close like a telescope into "× 12". The row of rivers grows sideways from 13 towards 1,000, and the machine gets wider and no taller.*

Notice also who has to wait here. The second block needs the results of the first, so the blocks do take turns, but the words don't. If you give it a thousand words instead of thirteen, there's more to do on every floor, but still the same twelve blocks to climb.

*It unfolds. The last blocks go by, the final roof drops away below, and the flight comes to rest.*

*Seam: thirteen rivers rising into open dark, the gold edge on the last one.*

## 6 · The top

*All but the last river dim. A small copy of the tile "was" is pinned at the lower edge, and a gold thread runs from it up along the river, which ends in a single white arrow, the guess of 1.3.*

Now for the river that started out as "was". It has had twelve chances to look back, and it's time to name the next word.

*The table from section 2 comes down from above, the same drawing, turned over. Its rows become a fan of grey answer arrows. Each casts a gold shadow on the white one, and the length of the shadow becomes a score beside the word. Then softmax turns the scores into the bars of section 1:* full 11.8%, empty 8.5%, filled 4.4%, completely 3.9%, clear 3.3%.

You've seen this step before. We treat its final list of numbers as an arrow, and score it with a dot product against the arrow of every entry in the vocabulary. The softmax turns the scores into probabilities, and there are the bars we began with.

*The table at the top and, in a small copy at the bottom, the table we came in by. They slide together and match.*

And in GPT-2 there's a nice twist, because those arrows come from the very same table we used on the way in. At the bottom it turned words into numbers, and up here it turns numbers back into words, which is why this step is called unembedding.

*The other twelve rivers brighten, each with a small set of bars, without words. Only the two cups are labelled:* and 25%, "," 24%, "." 17% *over the first,* was 58%, had 13% *over the second. Thin threads run down from both and meet in one row of the table.*

But what about the other twelve rivers? They made the same journey, and each one ends in a guess about its own next word. Look at the two cups. They came out of the same row of the table, and by now the first one expects something like "and", while the second gives almost fifty-eight percent to "was".

**[pause]**

*The tile "was" slides in beside the second cup's bars. Then all twelve sets grey out and drop away. The last river's arcs light up, running back into the other rivers.*

And "was" is indeed what came next. But we already have those words, so all twelve guesses get thrown away. That sounds like a lot of work for nothing, but think about where the last river got its information. Block after block it has been looking back at the others, and without them it would still know little more than "was". During training even the guesses turn out to be useful, as we'll see two videos from now.

*Seam: the bars over the last river, centred.*

## 7 · Round again

*The bars tip over into the line of 1.4. The gold ball drops on "full". The word falls the whole height of the machine, past all twelve blocks, and lands on the strip as a fourteenth tile.*

Now we roll the dice, and let's say the ball lands on "full". The word joins the text, and the machine runs again, up through all twelve blocks, for the word after that, where its favourite is now a full stop.

*A fourteenth river fills, a pulse of light goes up through all of them, new bars rise over "full":* "." 57%, of 15%, "," 13%, and 9%. *Then the view pulls back until the whole tower stands at the left, its rivers close together, and a pulse goes up for every word that joins the strip at its foot.*

So that's what happens between pressing enter and seeing the next word. The machine reads all of your text at once, but it writes only one word at a time, and every new word takes another trip to the top. If that sounds wasteful, when only one word has changed, there's a neat way around it later in this part.

*Lines lead from the tower to seven names on the right, bottom to top: "tokens 2.11", "word order 2.8", "attention 2.2 to 2.4", "the river 2.5", "MLP 2.6", "normalisation 2.7", "the whole flight again 2.9".*

Here's the whole of it. The words become rivers, and in every block they gather, then work alone, and add what they found. At the top, the last river is compared with every word there is. Over the next videos we'll open these boxes one at a time, and then we'll fly this same route again, with almost every one of them open.

*Back down into the gallery of block 1. The river of "was", with twelve dark rivers to its left. Arcs start out from it, unsure, sweeping across them.*

We'll start with the one our sentence depends on. When "was" looks back, there are twelve earlier words, and some of them matter far more than others. But nobody tells it which ones, so how does it know where to look?

*The arcs freeze halfway. End card: "Next: Queries, Keys and Values".*

---

## For the video description

- **Look back:** what does a dot product measure? And what did the suitcase force every word to do?
- **Predict it:** the text grows from 13 words to 1,000. Which gets longer, the way up or the row of rivers? (Only the row.)
- **Try it:** explore a sentence in [Transformer Explainer](https://poloclub.github.io/transformer-explainer/) and write down three questions about what you see.
- **Fine print:** we say "word" where GPT-2 uses tokens. The beams and the three-number sums are illustrations. GPT-2 small reads at most 1,024 tokens. GPT-2 looks back in twelve ways at once on every attention floor (2.4), and the bend in its MLPs is a smooth version of the one in 1.2. There is one more normalisation step after the last block. Not every model shares one table between bottom and top. The 2017 transformer had two stacks, one reading and one writing, and we show the single stack that GPT-2 uses. When a model writes, it keeps earlier results instead of computing them again (2.10).
- **Papers:** Vaswani et al. 2017, *Attention Is All You Need*, [arXiv:1706.03762](https://arxiv.org/abs/1706.03762) · Radford et al. 2019, [*Language Models are Unsupervised Multitask Learners*](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) · Brown et al. 2020, *Language Models are Few-Shot Learners*, [arXiv:2005.14165](https://arxiv.org/abs/2005.14165)
- **Another way to look inside:** Brendan Bycroft's [LLM visualisation](https://bbycroft.net/llm)

## Notes for later videos: the design of the machine

The code is [`scenes/machine.py`](scenes/machine.py): one picture painted afresh for every frame, in which every part has a number that lights, dims or opens it. Its opening comment lists them. `SEAMS` holds the frames where scenes meet.

**Layout** (Manim units; the normal frame is 14.2 × 8). Words run left to right, depth runs upwards, and the camera is flat and never tilts.

| Part | Where | Looks like |
|---|---|---|
| Strip | y = 0 | Thirteen light grey tiles, centres 0.95 apart, x from −5.7 to 5.7. A fourteenth fits if the camera widens a little |
| Word table and place table | y = 1.0 to 2.4 | Two low bands with visible rows, light grey. The word table returns upside down at the top |
| Rivers | y = 2.4 to 47 | `#3B82F6`, 0.26 wide, soft moving light inside. Never broken: they run through every block, in front of it |
| Block n | starts at y = 3.4 + 3.6 (n − 1), 3.0 high, gap of 0.6 | Thin light outline, rounded corners, number at the left edge |
| Attention storey | lower 1.5 of a block | One long open room across all rivers. Arcs go left only, higher the further they reach, at most three per river, white while closed, thickness for weight |
| MLP storey | upper 1.2 of a block | Thirteen separate slate rooms `#5A6273`, each standing just right of its river, with 1.2's bend symbol on the door |
| Normalisation | a small bead on every reading line | Pale grey. It changes only the copy a storey reads, never the river. One more above block 12, on the way to the scoring |
| Unembedding | y = 47 to 48.5 | The word table turned over, then the fan of grey answer arrows |
| Bars | y = 49 and up | White, over each river. Only the last set stays lit |

**Rules**

- A part reads through a thin grey line with a bead on it, and pours back a short blue stream that ends in a small "+" on the river. It never blocks the river.
- Closed boxes are grey and white. Orange (query), teal (key) and violet (value) appear only once attention is opened, from 2.2 on.
- The last river has a thin gold edge. The water itself stays blue.
- **Two views of the whole:** the far view (a tower with flat storeys and the rivers side by side as one broad ribbon with a gold right edge, plates beside it), in which lines keep a minimum thickness; and the folded view, where blocks 2 to 12 close like a telescope behind block 1, with "× 12" at the side. Use the folded view for any close work.
- **For 2.9:** same path, same speeds, same seams. The code is `scenes/machine.py`. The names on the plates are the video numbers above.
- **Words fixed here:** token, river or residual stream, block, attention, MLP, normalisation, unembedding.
