# 13.4 · Painting with Words: Latents and Guidance

- **Second version, after the audit.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- We trained no network and ran no image generator. Both winds over the beach, every landing place and every count are worked out from 13.3's formula, by [`experiments/guidance.py`](experiments/guidance.py), and carry the tag "our own calculation". The foxes, lighthouses, trays and kites are drawn by us and tagged "illustration". The research is sourced in [`FACTS.md`](FACTS.md).

- **The thread.** The same static becomes a fox or a lighthouse, depending on two words. To steer a wind with words, you ask the network twice, with the words and without, and exaggerate the difference. Done honestly, the wind gives you what the labels really say, wrong ones included. Exaggerated, it always obeys, and the foxes begin to look like brothers. Follow the exaggerated arrow and you see why: it points at a place where no picture ever lay. Why real networks need it at all isn't fully understood, and the film says so.

- **The aha.** The viewer does the subtraction and the multiplication by hand, then sees the grains pile up at the far rim of the foxes, and can say what's wrong with the arrow before the narrator does: it never meant "fox", it means "more fox than this".

- **The place.** A wide beach at low tide, early in the morning, seen from the top of a dune, so that the wet sand fills the frame like a page. Honey-coloured sand with long ripples, a jade-green sea along one edge, a cream sky, marram grass in the corner, driftwood. A woman in yellow boots writes in the sand with a stick. A gull has opinions.

**Objects that run through the video**

- **The tray.** A shallow wooden tray, filled with coloured sand in small squares. One tray is one picture: static at first, then a fox or a lighthouse. Later it's the small code.
- **The kites.** What the tray unfolds into, a large painted kite. Finished pictures fly.
- **The painted shells.** 120 white shells, with a small painting inside each, 60 foxes on the right and 60 lighthouses on the left. They're the training pictures. Every fox is painted by one rule from the place where its shell lies: further right means larger ears and a stronger orange, further up means a higher tail and a lower sun. So neighbours look alike, and the rule can be carried on past the last shell.
- **The two winds.** Streaks of blowing sand over the whole beach, pale for "no words", rust for "a fox". Where they part, the gap between them is gold. All streaks are one array image, and so are the four thousand grains.
- **The dial.** A driftwood post with four notches, 0, 1, 3 and 8, and a brass ring that's pushed up it.
- **The shot to remember.** Section 5: the two winds over each other across the whole beach, the gold between them stretched further and further, and the four thousand grains, which had covered all sixty foxes, sliding together onto a handful of shells at the outermost rim.
- **Colours.** Gold for the difference and for what surprises. Red only for a wrong label. White bars for shares. Orange and teal arrows for questions and keys. No blue, so the sea stays jade.

---

## 1 · Two words in the sand

*Within half a second: a tray of coloured static fills the frame, on wet sand. The stick finishes writing "a fox" beside it. The wind comes up, streaks of sand run over the tray, and the squares begin to drift.*

Here's a tray of coloured sand, scattered completely at random, and next to it, someone has written two words. Watch what the wind does with it.

**[pause, three seconds. A fox settles out of the static, tail up.]**

*The film runs backwards. Every square returns to its old place. The stick rubs out "a fox" and writes "a lighthouse".*

Now I'll put every grain back exactly where it was, and change nothing but the words.

**[pause, three seconds. The same static bends the other way and becomes a striped lighthouse. Both trays side by side, with the same static between them, and two thin paths that part. Tag: "illustration".]**

The sand was the same and so was the network, so it must have been the words. Last time, we saw how a network learns a wind that carries static to a picture, but we had to take whatever it brought. So how do you make a wind listen to words?

*The gull walks across the word "lighthouse". Title over the beach.*

And why do so many of these pictures look alike?

## 2 · The small tray

*The wind pushes the squares of a tray into a fox, as last time. Then a large painted kite of the fox, as tall as the frame. It folds itself up, fold by fold, until it fits into a small tray, where it's a coarse patch of odd colours. Above the tray: "latent code". It unfolds again.*

First, a small correction. Last time, I let the wind push the squares of the picture itself around, but in most of these programs, it works on something smaller. A picture holds far more detail than anybody notices, so two other networks are trained beforehand, one that squeezes it into a small code, called the latent code, and one that unfolds it again.

*Two kites side by side, the original and the unfolded copy. A lens moves over both, and only the whiskers differ. Corner: "Rombach et al., 2021". Then the kite and the tray: 256 × 256 × 3 numbers, and 32 × 32 × 4. Tag: "illustration".*

They practise until you can hardly tell the copy from the original, although the code may have about fifty times fewer numbers. So the wind only has to put the small code in order, and the picture is unfolded at the very end.

## 3 · Two winds in one network

*The tray from above, cut into tiles as in 13.1. The words "a fox" stand beside it as tiles. Orange arrows go out from the tray to the words, teal ones answer from "fox", and the streaks over those tiles turn.*

And the words get in the way you'd expect after Part Two. As the network works out its wind, every tile of the tray can look at the words, through attention, and what it finds there bends the wind.

*A stream of trays with captions passes by. On every tenth or so, the caption is washed away by a wave.*

There's an odd habit in the training, though: perhaps one time in ten, the caption is left blank. So the same network learns two winds, one towards a fox if you ask for a fox, and one towards any picture at all if you say nothing.

*The camera rises to the top of the dune. The whole beach is a map. 120 painted shells lie on it. Then small paper labels: 15 lighthouses wear a red "fox".*

To see both, let's go back to the map, where every spot is a whole picture. I've laid out painted shells to learn from, sixty foxes on the right and sixty lighthouses on the left. And because captions on the web are often wrong, I've mixed up some labels on purpose. One in five shells labelled "fox" is really a lighthouse, and that share is my own choice. For so few shells, I can work out both winds exactly.

*Four thousand grains hang over the beach. The word "a fox" is written in the sand.*

Each grain is now one picture on its way. If I ask for a fox, where should they land?

**[pause, three seconds. The rust wind blows. The grains part and settle. Two white bars: 81 on foxes, 19 on lighthouses. Tag: "our own calculation".]**

Four out of five land on a fox, and the others on a lighthouse. And you can't really blame the wind. That's exactly what shells labelled "fox" look like, so the answer is as accurate as it can be. It just isn't what you wanted.

## 4 · Two arrows

*One grain, large, on squared sand: the ripples form a grid. A pale streamer and a rust one start at the grain. Tag: "round numbers, made up".*

So what can you do, without training anything again? Take a single grain, and ask the network twice. Without any words, the wind would carry it one step to the right and two steps up, and with "a fox", it's three to the right and one up. So how much of that second arrow is due to the word?

**[pause, four seconds. The two streamers flutter. The gap between their tips shimmers.]**

*The gold arrow grows from the tip of the pale one to the tip of the rust one. (3, 1) − (1, 2) = (2, −1).*

You take one arrow away from the other, and that leaves two steps to the right and one down. Whatever the two winds have in common drops out, and what's left is only the word. It's the same trick that we used in Part Eight, when we steered a model from inside.

*The gold arrow is laid end to end three times, starting from the tip of the pale one. The numbers follow: 1 + 6 = 7, 2 − 3 = −1. The camera has to draw back to keep up with it.*

And now you can turn it up, by starting with the plain wind again, but adding the difference three times instead of once. That makes one and six, so seven steps to the right, and two minus three, which is one step down.

*Corner: "Ho and Salimans 2022, Classifier-Free Diffusion Guidance". The brass ring slides up the driftwood post to 3. On the post, small: "our scale: 1 = no exaggeration".*

Jonathan Ho and Tim Salimans at Google came up with this, and it's become the standard way of making pictures follow a prompt. It's usually called guidance.

## 5 · The dial

*The whole beach. The pale wind comes first, then the rust one over it. Over the lighthouses they part widely; far out behind the foxes they run together. The gap fills with gold.*

Here are both winds across the whole beach, the plain one and the one for a fox, and the gold between them is what the word adds. This dial says how many times we add it.

*Notch 0: half the grains on each side. Notch 1: the picture from before. Notch 3: the left side empties, almost. White bars: 50, 81, 98.*

At zero, the word is ignored, and half of the grains end up on lighthouses. One is the honest wind from before, and at three, ninety-eight in a hundred land on a fox, in spite of the wrong labels. That's looking very good, so what do you expect at eight?

**[pause, four seconds. The ring climbs. The gold stretches across the beach, and the grains slide.]**

*The shot to remember. Then the camera goes to the rim. Four shells under heaps of sand, dozens of others bare.*

Now every single one is on a fox, but have a look at which foxes. There are sixty of them on that side, and half of all the grains are lying on just four, right at the outer rim.

*The four are lifted out, and beside them eight foxes from strength one: sleepy, thin, dark, bushy. The four have nearly the same ears, nearly the same orange. Their tails and suns differ, because their shells lie at different heights. The gull looks from one to the next.*

If you hold them side by side, they could be brothers. They carry their tails differently, but they all have very large ears and very bright fur, and the sleepy brown ones have gone.

## 6 · Where does it point?

*Back to the start of the flight, seen from the side of the beach. One gold arrow lies over the sand, from the middle towards the right. Its tip stops at 1, then at 3, just beyond the last shell, then runs on to 8.*

So why do they end up at the rim? Let's follow the very first gust. At strength one, it aims at the near edge of the foxes. At three, it already aims past the last of them, and at eight, all the way over there.

*The camera flies along the arrow: over the foxes, past the last shell, over bare ripples, to the edge of the sea. There the arrow ends. A wave washes over the spot.*

Which picture was lying there for the network to learn from?

**[pause, four seconds. Bare wet sand, the arrow's tip, one gull print.]**

*A lamp of light on the last fox shell, far behind.*

There wasn't one. The last shell is a long way back, and neither of the two winds would've sent anything out here, so we made this place up, with a subtraction and a multiplication. The gold arrow never meant "a fox". It means "more fox than this", and at the start of the trip, it doesn't know where the foxes end.

*The later gusts: the grains curve back to the rim. Then the same flight again, with both winds trembling slightly. At eight, the grains settle on bare sand beyond the last shells. Tag: "our own calculation: one of ten tries, chosen". Ten small beaches in a row, eight of them with a gold heap on bare sand.*

With my exact winds, the later gusts bring the grains back as far as the rim. But a trained network is always a little wrong, and wherever its two winds are wrong in different ways, the multiplication makes that bigger, too. I tried ten different pairs of small errors. In eight of them, most of the grains missed the shells, and I'm showing you one where nearly all of them flew out past the last fox.

*The last fox shell, and beside it a blank one that paints itself by the same rule, carried on: ears like sails, orange that glares, black shadows. The gull takes off. Tag: "illustration: our drawing rule, carried on".*

If I paint the fox that belongs there, by the same rule as all the others, this is what you get. In real programs, too, the colours can get so strong that the picture looks burnt.

## 7 · Obedient, not accurate

*The post with the dial. On one side a small heap of all sixty different foxes and a few lighthouses, on the other the four brothers.*

It's often said that guidance makes a picture more accurate, as if it brought out what the model really knows. But the accurate setting on my beach was one, with all sixty foxes, and the wrong lighthouses as well. Everything above that buys obedience, and you pay for it with variety.

*A page: a hill that's sharpened into a peak. Two pencils cross the peak out, and gold sand piles up at the edge of the hill. Corner: "Bradley and Nakkiran 2024 · Chidambaram et al. 2024".*

The usual explanation is that you're getting a sharpened version of what the model has learned. In 2024, two groups worked through simple cases and showed just how wrong that is, and one of them found the same crowd at the edge.

*The woman takes the red labels off the fifteen lighthouses. Then notch 1 on a tray: a muddle of fox and fence, which clears for a moment at 3. "Not fully understood". Two muddled trays, "no words" and "a fox", and a gold arrow that goes on from the one past the other, to a clear fox. The first is replaced by "a weaker copy", and three different foxes appear. Tag: "illustration". Corner: "Karras et al. 2024".*

So why not leave the dial at one? On my beach, it only had wrong labels to repair, and I put those there myself. But real networks need it even when the labels are good, because at one, their pictures tend to be muddled, and it isn't fully understood why. One idea is that the plain wind, which has to cover every picture there is, is the clumsier of the two, so pushing away from it also pushes away from the clumsiness. A team at NVIDIA then used a weaker copy of the same network in its place, and got cleaner pictures without giving up the variety.

## 8 · Two camps

*The beach divides at a line of driftwood, and the brass ring hangs on a post on both sides. On the left, small square tiles with code numbers are laid down one after the other, and row by row a lighthouse grows.*

The dial isn't tied to the wind. One camp turns pictures into tokens, as we did with the voice, and lets a language model write them one after the other, and most of these models ask twice as well.

*Name cards, only for what a maker has said, each with its year.*

A lab in Beijing built a model called Emu like that, and in 2025, OpenAI said that ChatGPT's image generator also makes a picture piece by piece. About a later version, in April 2026, they wouldn't say.

*On the right, sand drifts into a fox all at once. Then a strip of word tiles ends in a tray, inside one frame: words click in one by one, the sand settles as a whole. Corner: "Tencent 2025, HunyuanImage 3.0".*

The other camp keeps tokens for text and lets the pictures flow. In Tencent's HunyuanImage 3.0, both happen in one network, which writes its words one by one, while the picture drifts into place.

## 9 · Low tide

*The two trays from the beginning, fox and lighthouse. They unfold into two kites and rise over the beach. The tide comes in over the shells and the words.*

So that's how words steer a wind. You ask twice, once with them and once without, and exaggerate the difference. And if you ask for ten foxes and get ten brothers, it doesn't have to mean that the model only knows one kind of fox, because somebody may have turned up the dial.

*From the kites' height, the beach turns out to be the shore of the island beside the city of rings. The city turns slowly, large, and the thirteenth district, the island, lights up piece by piece and glows warm and gold. Label, large: "13 · Beyond Text".*

And that clears the thirteenth district on our map. Tiles of fur, slivers of a voice and trays of sand all turned into lists of numbers, and after that, we mostly needed ideas we already had. The only really new one was the wind.

*One district is still dark. The camera goes to the hills beside the city; lamps light up along the road and stop at a closed gate. End card: "Next: What Actually Made Models Better?"*

There's one district left. We've seen models get bigger, practise more and think for longer, and they did get better, but which of those did the work?

---

## For the video description

- **Look back:** in 8.5, what happened when an arrow made from a difference was pushed a hundred times as hard? And in 13.3, what does a perfectly learned wind bring back?
- **Pause and check:** without words, the wind says (2, 2), and with "a lighthouse", (0, 3). Where does strength 4 point? (The word adds (−2, 1), so 2 − 8 = −6 and 2 + 4 = 6.) And what do you get at strength 1? (The wind with the words, unchanged.)
- **Predict it:** what would the dial do at minus one? (Push away from foxes. Many programs use a relative of this, the "negative prompt", which takes the place of the blank one.)
- **Try it:** run [`experiments/guidance.py`](experiments/guidance.py) and turn the dial. If you trained the small network of 13.3, give it two spirals as two words, leave the word out one time in ten, and see whether the points still land on the curve at strength 8.
- **What's ours:** 120 shells, both winds, 4,000 grains in 100 steps. On foxes: 50 percent at strength 0, 81 at 1, 98 at 3 and all at 8. Shells that hold half of the grains on foxes: 27 of 60 at strength 1, 17 at 3 and 4 at 8. On eight other random beaches it was 4 or 5. The first gust aims at 1.0, 3.0 and 8.0 on a scale where the foxes lie between 0.9 and 2.5. The word can only thin out what differs between the two groups. On our beach that's left and right, so the grains stay more spread out in the other direction.
- **Slightly wrong winds:** a small smooth error for each of the two, ten times with different errors. "On bare sand" means more than 0.2 from any shell. At strength 1, that's 4 percent or fewer. At 3, it's already between 11 and 98 percent, and more than half in six of the ten. At 8, it was 80 percent or more in eight, and 11 and 15 in the other two. In five of the ten, most ended beyond the last fox. We show one of those, where 96 percent did.
- **What if both winds make the same mistake?** Then most of it cancels in the subtraction. With errors that were nine-tenths alike, more than half of the grains missed the shells in only four of ten tries at strength 8, and with exactly the same error in both, it was never more than 39 percent. One network makes both winds, so its errors are surely partly shared. We don't know how much.
- **Fine print on the dial:** we count as most programs do, so that 0 means no words and 1 means no exaggeration. In Ho and Salimans' paper, our 3 is called 2.
- **Without the wrong labels,** strength 1 already brings every grain to a fox, so there's nothing for the dial to repair. The crowding stays: at 8, half of the grains lie on two shells.
- **Fine print on "accurate":** we mean "the same mix as the training pictures with that label". Mild guidance can also improve common scores of picture quality. In Ho and Salimans' tests, the best result on one of them came with very little, 0.1 or 0.3 on their scale.
- **Is the loss of variety unavoidable?** In 2025, a team at Meta and in Paris and Milan argued that the distortion fades for two well separated groups when there are very many dimensions. In a paper for NeurIPS 2026, Ventura and colleagues found that it stays when there are very many kinds of picture. The size of the push needn't be constant either: a 2024 study found it harmful at the beginning of the trip and only useful in the middle. And in August 2026, eight newer recipes were compared on two open models, and none was better than the plain dial across the board.
- **Fine print on the small code:** 256 × 256 squares with three colours are 196,608 numbers, and 32 × 32 × 4 are 4,096, so 48 times fewer. That's one common version. Newer ones squeeze differently, and some models work on pixels. In the Munich team's model, the words come in through attention from the tray to the words. Many newer ones put words and tiles on one strip, so that each can look at the other. The older image network was replaced by a transformer in Peebles and Xie's work.
- **Asking twice costs twice.** That's why many fast versions are trained to imitate the guided result in one go. Then the dial is baked in, and you may not find it in the menu.
- **Who said what:** OpenAI's paper of March 2025 calls 4o image generation "an autoregressive model natively embedded within ChatGPT". "Piece by piece" is our translation. For Images 2.0, in April 2026, its research lead declined to confirm which kind it is, VentureBeat reported, and the announcement of Images 2.5 doesn't mention it. Black Forest Labs says that FLUX 3 is built on flow matching. Google's and Meta's pages on their newest image models that we read don't say it clearly.
- **Papers:** Rombach et al. 2021, *High-Resolution Image Synthesis with Latent Diffusion Models*, [arXiv:2112.10752](https://arxiv.org/abs/2112.10752) · Peebles and Xie 2022, *Scalable Diffusion Models with Transformers*, [arXiv:2212.09748](https://arxiv.org/abs/2212.09748) · Ho and Salimans 2022, *Classifier-Free Diffusion Guidance*, [arXiv:2207.12598](https://arxiv.org/abs/2207.12598) · Bradley and Nakkiran 2024, *Classifier-Free Guidance is a Predictor-Corrector*, [arXiv:2408.09000](https://arxiv.org/abs/2408.09000) · Chidambaram et al. 2024, *What does guidance do?*, [arXiv:2409.13074](https://arxiv.org/abs/2409.13074) · Karras et al. 2024, *Guiding a Diffusion Model with a Bad Version of Itself*, [arXiv:2406.02507](https://arxiv.org/abs/2406.02507) · Kynkäänniemi et al. 2024, [arXiv:2404.07724](https://arxiv.org/abs/2404.07724) · Pavasovic et al. 2025, [arXiv:2502.07849](https://arxiv.org/abs/2502.07849) · Ventura et al. 2026, [arXiv:2602.00716](https://arxiv.org/abs/2602.00716) · Sergievskii et al. 2026, [arXiv:2608.16786](https://arxiv.org/abs/2608.16786) · Zhou et al. 2026, *Demystifying Classifier-Free Guidance for Auto-Regressive Image Generation*, [arXiv:2611.29002](https://arxiv.org/abs/2611.29002) · Zhou et al. 2024, *Transfusion*, [arXiv:2408.11039](https://arxiv.org/abs/2408.11039) · BAAI 2025, *Emu3.5*, [arXiv:2510.26583](https://arxiv.org/abs/2510.26583) · Tencent 2025, *HunyuanImage 3.0*, [arXiv:2509.23951](https://arxiv.org/abs/2509.23951) · Black Forest Labs 2026, [*FLUX 3*](https://bfl.ai/blog/flux-3) · OpenAI 2025, [*Addendum to GPT-4o System Card: Native image generation*](https://cdn.openai.com/11998be9-5319-4302-bfbf-1167e093f1fb/Native_Image_Generation_System_Card.pdf)

## Notes for the recording

- Words to listen to: "Salimans", "Tencent's HunyuanImage", "Emu", "NVIDIA", "latent".
- "More fox than this" is a quotation from an arrow: slightly slower, no wink.
- The two flights in section 1 need the same music, so that only the words seem to change.
