# 13.1 · How a Language Model Learned to See

- **Draft 2, after the review.** Narration is plain text. *Italics* describe the picture as it's built in [`scenes/`](scenes/).
- No language model and no image model was run. The gallery, its paintings and labels are ours and carry the tag "illustration". The light on the wall is worked out by [`experiments/labels.py`](experiments/labels.py), a toy of two small tables without any pictures in it, and stored in [`data/labels.json`](data/labels.json). Everything else is sourced in [`FACTS.md`](FACTS.md).

**The thread.** The best chatbots of 2024 knew a dog when they saw one and stumbled over two crossing lines. To find out why, we have to ask how something that reads words can see at all. Cutting a picture into tiles is the easy half. The hard half is that a tile's numbers have nothing to do with any word, until millions of labels, right ones and wrong ones, force them to. Then comes the turn: in the small models that were tested, the crossing does reach the language model, and it's the reading that fails.

**The aha.** It comes twice, as one idea. Numbers mean nothing until something has learned to read them. First for the fur and the word "dog", where a dog and a fox in the same snow do the teaching, and then for the two lines.

**The place.** A small picture gallery on a rainy evening: bottle green walls, a worn wooden floor, brass picture lamps, tall windows with rain running down. An attendant with grey hair and a mustard cardigan looks after it.

**Objects that run through the video**

- **The dog on the red chair,** with a yellow jug on the windowsill behind it.
- **The two lines,** one ochre and one dark green, crossing twice.
- **Eight paintings and eight brass labels:** a dog on a red chair, a cat on a red chair, a dog in the snow, a fox in the snow, a boat in a harbour, a lighthouse at night, oranges in a bowl, an umbrella in the rain. On the wall, the labels are engraved signs, as words would be too small to read.
- **The wall of lamps,** the shot to remember.
- **The strip and the rivers** of Part Two. Blue is only the river. White bars are chances and shares. Gold is the diagonal, the crossings and lines to compare with. Red marks what's wrong.

---

## 1 · Two paintings

*The gallery fills the frame, rain on the window. The camera goes in on the dog, whose side goes up and down, then swings over to the two lines.*

Here are two paintings in a small gallery. One shows a dog asleep on a red chair, with rain on the window behind it, and the other is nothing but two bent lines.

*Small notes settle round the dog: dog, asleep, red chair, rain. Then the two lines and "How often do they cross?". Beside the painting, a plate: "43% wrong". Corner: "Rahmanzadehgervi et al. 2024 · four models, on average".*

Four leading chatbots of 2024 could have told you a good deal about the first one. But when they were asked how often two lines like these cross, they were wrong, on average, more than four times in ten.

*The attendant, seen from behind, looks from one painting to the other. Word tiles come up along the floor: "a language model only ever reads words". The title is painted over the dimmed gallery.*

So how can something recognise a sleeping dog and stumble over two lines? I think we have to begin with an odder question, which is how it can see anything at all. As far as we've got in this series, a language model only ever reads words.

## 2 · A sentence made of tiles

*The word table as a wall of cells. Four rows light up, and each becomes a column of numbers over its word, then a river.*

Let's go back to what happens to a word. Its number picks a row in a table, seven hundred and sixty-eight numbers long in the smallest GPT-2, and from there on, the machine never meets the word again, only those numbers.

*The words fade and the columns stay. The dog comes in beside them and turns into coloured dots.*

So perhaps we don't have to turn our picture into words. We need lists of numbers in a row, and a picture is made of numbers already.

*The painting fills the frame. Cuts run across it, the tiles spring apart. Plate: "14 × 14 = 196 tiles".*

So take the dog, shrink it to a small square, and cut it into fourteen rows of fourteen tiles, a hundred and ninety-six in all.

*One tile of fur grows until it fills the frame: 16 dots by 16, each split into red, green and blue. "16 × 16 dots × 3 colours = 768". Its column stands beside the word's, just as tall.*

Each tile is sixteen dots wide and sixteen high, and every dot has its amounts of red, green and blue. Multiply that out, and one tile is seven hundred and sixty-eight numbers. It's a coincidence, but a tile of fur is exactly as long as a word.

*Tiles hop off the painting, pass one learned table and get their place on the strip. The painting and the table are cleared away, and blue rivers rise: "a sentence made of tiles". Corner: "Dosovitskiy et al. 2020". Then four paintings with one-word labels.*

Now send every tile through one learned table, tell it its place, and lay them all on a strip. In 2020, a team at Google gave a transformer just that, a sentence made of tiles. After enough labelled pictures, it could keep up with the best networks designed for images.

## 3 · What has fur to do with a word?

*Five tiles of fur take the empty place in "The … is asleep". The rivers don't mind.*

So could we put these lists into a chatbot now, right in between the words? They'd go in, but look at the two of them side by side, the list for a tile of fur and the one for the word "dog".

*Two columns. Scraps of text gather round "dog", spots of brown round the fur. A thread leaves the fur, looks for the word and drops.*

The word got its numbers from the company it keeps, over an enormous number of sentences. The fur got its own from how brown a few dots happen to be. Why should the one have anything to do with the other?

*The tile turns over: a sign from an unknown script. "Numbers mean nothing until something has learned to read them." At the end, the attendant stands before 196 tiles, each with a tiny empty label.*

As things stand, I can't see any reason. To the language model, the fur would be a word from a language that it has never heard, because numbers mean nothing until something has learned to read them. And nobody's going to sit down with millions of pictures and write on every tile what it is.

## 4 · The wall of lamps

*Pictures with scraps of text, more and more of them, until they fill the frame like grain. Corner: "Radford et al. 2021, CLIP". Then the eight paintings with short brass labels, such as "dog, snow".*

But people have been putting words under pictures all along. By 2021, a team at OpenAI had collected four hundred million images from the web, each with the text that came with it, and we can play what they did here in the gallery.

*The labels fall off the wall. One white arrow appears under each painting and one over each label. Every painting is held against every label, and small lamps show the scores.*

Say that all the labels have come off. One network, our reader of tiles, gathers every painting into a single arrow, and a second one does the same for every label. Then we score each painting against each label, as we once did with questions and pages.

***The shot to remember.** The wall: eight paintings down the side in two staggered columns, eight engraved labels along the top, sixty-four panes of amber glass flickering at random.*

That gives us a wall of sixty-four lamps, one for every painting with every label. In the beginning neither network knows anything, so they glow at random. Which of them should be bright?

*The diagonal is framed, a row and then a column light up. At "pulled together" the diagonal begins to glow and the camera draws back: the gallery, rain in both windows, the attendant, eight golden steps. Eight seconds of music.*

The ones on the diagonal, where a painting meets its own label, and all the others should be dark. So it's the race of Part Nine again, run along every row and down every column, where the right pair is pulled together and the wrong ones are pushed apart.

## 5 · The last two lamps

*The race runs back a little, and the camera goes in on the four panes of the two snow paintings. Then the four of them, large, with a question mark in each.*

It looks like a memory game, but see what it takes to win. The last lamps to go out were these two, because here's a dog in the snow, and here's a fox in the snow. What could tell the machine which label goes where?

*"In the snow" fades from both labels, and the snow from both paintings. On a dial, the arrow of the painted dog and the arrow of the word turn until they point the same way, and the fox's do it on the other side.*

The snow is no use, because it's in both. The labels only differ in one word, and the paintings only in the animal. So to win, both networks have to agree on a direction: whatever looks like a dog goes where the word "dog" goes.

*Four paintings; the two dogs stay lit, on the chair and in the snow, tied to the word "dog". Under them, the wrong labels that are nearly right, with only one word struck out.*

And over on the red chair, the dog turns up again, without any snow. So nobody ever pointed at the dog. It came out because it turns up with and without the snow, and because some of the wrong labels are nearly right.

*Threads run from all the tiles to one arrow. Then four tiles with their columns; the fur lights up, and the way is fur, arrow, "dog".*

The race only ever scores the one arrow for the whole picture. But that arrow is gathered from the tiles, so the lists over the tiles have to learn something, too, and those are the ones we'll need. That's how a bit of fur comes to have something to do with the word "dog".

## 6 · Among the words

*Two rooms and a doorway: the eye, the language model. In each, the word "dog" lies in another direction. In the doorway, a question mark: a translator.*

So now we have an eye that has learned something about words. But they were the words of its own partner, and our language model grew up somewhere else, with directions of its own, so we need a translator between the two.

*One table of numbers. The dog's tiles go through it with their columns and settle on the strip. Corner: "Liu et al. 2023, LLaVA".*

It can be surprisingly small. In 2023, a model called LLaVA got by with one table of numbers. Every tile's list goes through that table, and what comes out is laid on the strip, among the words.

*Painting, eye, table, language model, and white bars for the missing word of a caption. The blame runs back as a white arrow. Two padlocks close, and only the table goes on changing.*

To train it, you show it pictures, and let the language model guess the caption. Whenever it's surprised, the blame runs back down through the whole machine, but at first, only that little table is allowed to change.

*The slip with the caption, the question about the windowsill, and the slip is crossed out.*

You might picture the eye writing a caption, which the language model then reads. But suppose you ask what's standing on the windowsill. A caption like that would've been written before anybody knew what you'd ask, and this one doesn't mention it.

*Tiles and question on one strip, each with its river. Arrows go back from "windowsill" to the tiles; the two with the jug light up, in the painting, too.*

Nothing on this strip has been put into words. All the tiles are lying there, each with its river, and your question can look back at any of them, just as one word looks back at another.

## 7 · Who loses the crossings?

*The two lines are drawn slowly on the empty canvas. A pause to count.*

So why is it so hard to count how often two lines cross? How many times do these?

*Two gold rings, "twice". Then four paintings: three have captions, the label of the lines has only three dots.*

They cross twice, and if a model can't tell, I'd have blamed the eye. It learned from captions, and hardly anybody writes under a picture how often two lines cross, so the race never asked for it.

*Painting, eye, its numbers, and a simple judge. Pictures of lines run past below; the counts appear on them once the judge is trained. A question mark. Corner: "Rahmanzadehgervi et al. 2025 · two small open models".*

The people who had made that test looked into it. In two small models, they caught the numbers just as they came out of the eye. Then they trained a very simple judge, on thousands of such pictures, to read the answer from them. How often would you expect it to be right?

*A large canvas in a gilt frame, under a picture lamp. White bars for both models: the eye 99.5 and 100, the translator 99.6 and 100. The third place holds a question mark.*

More than ninety-nine times in a hundred. Behind the translator, it was all still there. So the eye has it, and the translator has it. Where does it get lost?

*The whole model: 33 and 38, with a line for guessing at one third. Then the strip with the tiles of the lines: a faint pattern over all the rivers, and a question mark at the language model.*

When they asked the complete models, those were right about one time in three, which is roughly what guessing would give you. So at least in these two, the crossings had arrived on the strip, and the language model couldn't turn them into an answer.

*A tile of fur and a tile of lines, each with its column. What the judge practised on, and, tagged "our guess", what the language model had mostly seen.*

It's the tile of fur all over again. The numbers are there, but they mean nothing until something has learned to read them. The judge had practised on pictures like these. The language model, I'd guess, had seen plenty of dogs, and hardly any crossings.

*Seven lines close together. One is followed, and it gets paler with the others. Corner: "Hong et al. 2026".*

It isn't always the reader's fault, though. In other tests, where a model has to follow one line past others that run close by, the trail is already getting fainter in the eye.

## 8 · A new label

*Three visual puzzles of ours, being solved. Then a canvas under a picture lamp, with bars from left to right: January 50, adults 94. Corner: "BabyVision, Chen et al. 2026 · xbench, Sept 2026".*

And has this blindness gone? In January 2026, on a set of visual puzzles that need hardly any words, the best model got half of them right, and adults nearly all.

*September: OpenAI 89, five points under the line for adults. Then Google 73, ByteDance 67, Alibaba 63, Anthropic 46, Zhipu 37, DeepSeek 30, xAI 25, each name beside its bar. All but Anthropic dim, and a line says: "one of Anthropic's models helps make this series".*

By September, a model from OpenAI had come within about five points of the adults, on the board of a group that helped to make the test. Most of the others on that board were still far behind, and the best one from Anthropic got just under half. I should add that one of Anthropic's models helps make this series.

*The way once more: the dog in tiles, the wall lighting up, the strip. Over the fur stands "dog", over the lines a question mark.*

So how do you show a picture to something that only reads words? The usual way is to cut it into tiles, and let millions of labels, right ones and wrong ones, teach an eye which looks go with which words. Then you lay what it sees on the strip, and from there on, it depends on what the language model has learned to read in it.

*The attendant hangs a new label under the lines, and the camera goes in on it: "Two lines, crossing twice." Then the rain on a wide window; its drops line up and become a waveform. "Next: Everything Is a Token."*

And if a picture can be cut up like that, what about something that never holds still? You've been listening to a voice all this time, so could a model listen to it, too?

---

## For the video description

- **Look back:** in 9.3, what's the laziest way to pull every pair together, and what stops it? And in 2.11, what else does a chatbot know only from hearsay?
- **Pause and check:** a picture of 224 by 224 dots is cut into tiles of 32 by 32. How many tiles is that, and how many numbers are in each? (7 × 7 = 49, and 3,072.) What would get harder to see?
- **Predict it:** if no two paintings on the wall shared anything, would the machine still have to learn what a dog looks like? (No. Any difference would do, for instance the colour of the background.)
- **Try it:** use an open CLIP model to search your own photos by description. Then stick a paper label with the wrong word on a mug and search again. In 2021, researchers at OpenAI fooled CLIP by sticking the word "iPod" on an apple.
- **Fine print on the four in ten:** GPT-4o, Gemini 1.5 Pro, Claude 3 Sonnet and Claude 3.5 Sonnet, right in 41.6, 66.9, 43.4 and 75.4 percent. The lines cross zero, one or two times, so guessing gives 33. The lines in the film are ours. All four models have long been replaced.
- **Fine print on the tiles:** the original vision transformer, ViT-B/16. It keeps one extra place at the front, whose arrow stands for the whole picture, and it looks in both directions, as BERT does. It only caught up with the older networks after learning from very many labelled pictures, 14 to 300 million. Its lists are 768 numbers long in the smallest version.
- **Fine print on the wall:** CLIP ran its race with 32,768 pairs at a time. Our toy has eight, and no pictures at all: each painting is a list of two things, such as "dog" and "snow". The dog and the fox in the snow stay the brightest wrong pair from the fifth step to the end. When we took all other dogs off the wall, and the cat, too, the painted dog found its word in only 40 of 100 tries, against 100 of 100 with all eight paintings. Real networks of this kind also mix up who does what to whom, because a caption can often be found from its words without their order (Yuksekgonul et al. 2022, [arXiv:2210.01936](https://arxiv.org/abs/2210.01936)).
- **Who gets the arrow?** The race works on one arrow for the whole picture. LLaVA doesn't use that one, but the lists that stand over the single tiles one layer before the end.
- **Fine print on LLaVA:** the first stage used 595,000 pictures with captions, with the eye and the language model held still. In the second, which the film leaves out, the language model changed too, with 158,000 examples of talk about pictures. That talk was written by a version of GPT-4 that couldn't see, from captions and lists of where things are. So captions do teach such a model. They just aren't what it reads when you ask it something. A model can still describe a picture in its notes before it answers.
- **Fine print on the hidden crossings:** both models are small, LLaVA-OneVision with half a billion and Phi-3.5 with 4.2 billion numbers. The judge was trained on 4,410 pictures of this one task, and the language models weren't. So it shows that the information is there and easy to get at, and it doesn't prove the same for large models. Fu et al. 2025 found the same pattern in other open models and other visual tasks. Tong et al. 2024 found the opposite kind of failure as well, pairs of photos that differ visibly and look nearly the same to CLIP. Hong et al. 2026 saw the information that's needed to follow a line get weaker, beginning in the eye.
- **Do crossings still matter?** In a test from April 2026 with six models, among them Gemini 3.1 Pro, GPT-5.4 and Claude Opus 4.6, following a path went steadily until the line first crossed itself, and then dropped sharply. Gemini 3.1 Pro got 82 percent of the paths completely right, GPT-5.4 78 and Claude Opus 4.6 only 13.
- **Fine print on the puzzles:** BabyVision has 388 questions. In January, the best was Gemini 3 Pro Preview with 49.7 percent, and adults had 94.1. In September, xbench, which helped to create the test and is run by the investment firm HSG, reported 88.9 for GPT-6 Astra, 73.5 for Gemini 3.7 Flash, 66.9 for Doubao-Seed-2.1-pro and 46.4 for Claude Fable 5.1. Its scores can be lower than the makers' own: for Qwen3.8-Max, listings give 82.0 as Alibaba's number, against 63.4 there. Makers have published such numbers partly with tools that let the model zoom and measure. The test has been public since January, so some of the gain may come from training for it.
- **Without an eye:** some of the newest models have no separate eye. In 2026, Google's Gemma 4 with 12 billion numbers took tiles of 48 by 48 dots through a single table, and its sister models kept their vision transformers. When researchers looked inside such models, the first layers had taken on the work of an eye.
- **Who made this:** a model by Anthropic helps make this series.
- **Read a page:** page 22 of Rahmanzadehgervi et al., version 6, Table 5: the eye, the translator and the whole model in one row.
- **Papers:** Dosovitskiy et al. 2020, *An Image is Worth 16x16 Words*, [arXiv:2010.11929](https://arxiv.org/abs/2010.11929) · Radford et al. 2021, *CLIP*, [arXiv:2103.00020](https://arxiv.org/abs/2103.00020) · Liu et al. 2023, *Visual Instruction Tuning (LLaVA)*, [arXiv:2304.08485](https://arxiv.org/abs/2304.08485) · Rahmanzadehgervi et al. 2024, *Vision language models are blind*, [arXiv:2407.06581](https://arxiv.org/abs/2407.06581) · Tong et al. 2024, *Eyes Wide Shut?*, [arXiv:2401.06209](https://arxiv.org/abs/2401.06209) · Fu et al. 2025, *Hidden in plain sight*, [arXiv:2506.08008](https://arxiv.org/abs/2506.08008) · Chen et al. 2026, *BabyVision*, [arXiv:2601.06521](https://arxiv.org/abs/2601.06521) · Petrova et al. 2026, *TraversalBench*, [arXiv:2604.10999](https://arxiv.org/abs/2604.10999) · Hong et al. 2026, *VLMs Trace Without Tracking*, [arXiv:2605.15672](https://arxiv.org/abs/2605.15672) · Gemma Team 2026, *Gemma 4*, [arXiv:2607.02770](https://arxiv.org/abs/2607.02770) · Harwath et al. 2026, *Encoder-Free Multimodal LLMs Learn Implicit Encoders*, [arXiv:2610.24239](https://arxiv.org/abs/2610.24239) · xbench, [*Leaderboard Update, September 2026*](https://xbench.substack.com/p/leaderboard-update-sept-2026) · Goh et al. 2021, [*Multimodal Neurons*](https://distill.pub/2021/multimodal-neurons/)

## Notes for the recording

- Words to listen to: "odder" and "got in" (scene 1), "learned table" (scene 2), "happen" and "going to" (scene 3), "LLaVA got by" (scene 6). One take of Voxtral; one paragraph was reworded and spoken again, as "LLaVA made do" came out wrong.
- "Nobody ever pointed at the dog" is calm. The lighting of the wall gets eight seconds with music and no voice.
- The labels falling, the rain and the lamp switches are our own quiet sounds, and only where nobody speaks.
