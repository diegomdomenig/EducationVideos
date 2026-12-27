# 10.11 · How a Frontier Model Is Built Today

- **Draft 2, after the audit.** Narration is plain text and matches [`scenes/`](scenes)`*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- We trained and ran nothing. Sizes come from the model's published sheet and report, or are our own divisions of them. Test results come from the labs named on screen. Everything is sourced in [`FACTS.md`](FACTS.md). Invented pictures carry the tag "illustration".

**The thread.** We open the specification sheet of Kimi K3, which would have been noise at the start of the series, and build that model out of GPT-2, one click at a time. Meanwhile the viewer bets on what will still be there at the end. It isn't the attention or the river. It's the two ends and the game between them, guessing the next piece of text, and then even the counting machine of the first film turns up again, as a table inside some of K3's rivals. At the end one line of the sheet has changed, and the viewer reads it alone.

**Objects that run through the video**

- **The sheet.** A tall lit page, seven printed lines in large type, word for word from the model's page. Every line has an empty square beside it. With each click a square fills with a small moving picture, and at the end all of them move.
- **The tower. This is the shot to remember.** 2.9's drawing of GPT-2, open from the side and as high as the frame: strip, word table, small place table, river, gallery, room, roof with white bars. At each click, one part slides out to the left, goes grey and stays there in a row, and its replacement drops into the same socket with a dull thud. The drawing around it never moves. In section 5 everything that was swapped fades to an outline, and only the two ends are left, exactly where they stood in the first frame.
- **The door of 10.1**, at the foot of the tower in section 10.
- **The table of phrases.** A slab beside a rival's tower, taller than the frame, drawn to scale beside GPT-3's city map from 2.9. A gold frame three tiles wide runs along the strip, the same one that ran over the letters in 1.1.
- **Colours.** Blue is only the river. Teal and violet are notes, orange asks, white bars are chances and test results. Gold is the part that has just been swapped, a chosen expert, and what surprises.

---

## 1 · A sheet of paper

*Within half a second: the lit sheet fills the frame. Its lines print themselves from top to bottom, large: "Total parameters 2.8T · Activated parameters 104B · Number of layers 93 · Attention-layer composition 69 KDA + 24 Gated MLA · Number of experts 896 · Selected experts per token 16 · Vocabulary size 160K". Corner: "Kimi K3, Moonshot AI, July 2026, model page".*

This is the specification sheet of a language model called Kimi K3, which came out in July 2026. It has two point eight trillion weights, and it's one of the largest you can download.

*A loupe slides over two lines, and the type swells: "69 KDA + 24 Gated MLA", then "896 … 16".*

Let's try a line: sixty-nine KDA, plus twenty-four gated MLA. Or this one, further down, which says eight hundred and ninety-six experts, sixteen selected per token.

*1.1's tiles, THE BUTLER DID IT, run across the sheet, and the print behind them blurs into static. Then it comes back, sharp.*

When this series began, with a sentence about a butler, all of that would have been noise. By now I think you can read nearly every line of it, and we'll find out by building this model from one that you know.

*The sheet moves to the right edge. At the left, 2.9's tower of GPT-2 rises from the foot, floor by floor, and fills the height.*

That's GPT-2, which we put together in Part Two. We'll pull out its old parts one at a time and put in what's used today, and when we're done, something will still be standing exactly where it was. What would you bet on?

**[pause, three seconds. Title.]**

## 2 · The old machine

*The tower, close. A light climbs from the strip, and each part glows as it's named: word table, place table, gallery with its arcs, room, river, roof with bars.*

At the foot, the text is cut into tokens, each one looks up its row in the word table, and a second, smaller table tells it its place. On every floor there's a gallery, where the words look back at earlier ones, and a room, where each word is worked on by itself. Whatever comes out is added to the river, and at the roof, the river turns into chances for the next word.

*The camera pulls back while the tower shoots up: 12 floors, 93. The river widens in the same movement. "768 → 7,168".*

The building has to grow first, from the twelve floors of the small GPT-2 to ninety-three. The river gets nine times as wide, and there are more than twenty thousand times as many weights.

## 3 · Suitcases and notes

*First click. The gallery of one floor slides out, its teal and violet notes pouring after it until they bury the foot of the tower. Label on the grey part: "attention, every word, every floor".*

Our first click is for the galleries. In GPT-2, every head on every floor can look back at every earlier word, so it needs notes on all of them. But K3 is meant to read up to a million tokens, and we've seen what so many notes do to a pantry.

*10.7's suitcase drops into the empty socket, with its gate and a gold "±". Then the same on the next two floors, and the pattern runs up the tower with a rattle. Counter: 69.*

So on three floors out of four, there's now a suitcase, a table that never grows. KDA is Kimi's name for it. A gate lets the old contents fade, and what goes in is only the difference, or delta, which is the D in the name.

*Every fourth floor: 10.5's short shimmering summaries in a row, a full orange beam over them, and 10.6's volume slider beside it. Counter: 24. In the sheet, the square beside the line fills with three cases and a row of notes.*

The other twenty-four floors still keep notes on every word. Those notes are the short summaries, MLA, and "gated" is the volume control, for a head that has nothing to say. So our line means sixty-nine floors with a suitcase, and twenty-four with notes.

## 4 · Dog bites man

*Second click. The small place table at the foot slides out. Its socket stays open, dark. Beside it, 2.8's clock hovers and waits.*

Next is the little table that tells every word its place. Since GPT-2, most models have replaced it with the clock hands from Part Two. So which of them does K3 use?

**[pause, one second]** *The clock turns away and leaves. The socket closes, empty. A drawn dog and a drawn man stand above three large tiles, "dog bites man", and both the figures and their words change places.*

It uses neither of them, on any floor. So how can it tell "dog bites man" from "man bites dog"?

**[pause, three seconds]**

*Two strips, one above the other. A suitcase is handed from tile to tile. In the upper one, the lamp for "dog" goes in first and has dimmed twice by the end, and "man" is bright. In the lower one, it's the other way round. The two cases end side by side under their little scenes, and they don't match. Tag: "illustration".*

You may remember that the mask alone can give a little of it away. But K3 has something better, and that's the suitcases. They're handed on from word to word, and at each step the older contents can fade a little before the news goes in. So if the dog came first, the dog has faded more, and nobody has to number the words.

## 5 · What's left

*Third click, and nobody speaks. The room slides out. 10.9's wall of small windows folds into the socket: 896, sixteen of them gold. The squares beside "896" and "16" fill.* **[pause, two and a half seconds]**

Where every word used to go through the whole of one large room, a router now opens sixteen out of eight hundred and ninety-six small ones.

*Fourth click, again without a word. The river itself lifts out, one plain blue band, and a new one takes its place, 10.10's: beside the tower hang bundles of streams, one for every twelve floors, and from a floor near the top gold beams fall back down onto them, some bright, some faint.* **[pause, two and a half seconds]**

And the river used to be one long sum, while here each floor looks back down, at bundles of twelve floors, and takes more from some than from others.

*Four grey parts in a row at the left. The tower beside them, glowing. Then everything that was swapped fades to an outline.*

So we've swapped the galleries, the places, the rooms and the river. Did your part survive?

**[pause, two seconds]**

*The shot to remember. Only two things are still solid: at the foot the strip, cut into tokens, with the word table, and at the roof the comparison with the vocabulary and the white bars. The outline between them flickers from GPT-2's insides to K3's and back, faster and faster, and the two ends don't move. Three seconds of music.*

Look at the two ends. At the foot, a text is still cut into tokens, and each of them looks up a row in a table. At the roof, every entry in the vocabulary still gets a score, and a softmax makes chances of them. The tables are larger, and there's a second entrance for pictures, but the plan is GPT-2's.

*The next tile lies face down above the bars. It flips. Gold bricks drop, and white blame arrows run down through the outline. Beside it a second tile lies face down, further ahead, and flips too.*

And it's still the old game, where you cover the next piece of a text, let the machine guess, and make it pay for its surprise. In training, K3 also practises guessing one piece further ahead, but that's the same game. Everything in the middle was rebuilt to play it better, or at a lower price.

## 6 · What the sheet leaves out

*The sheet turns over: the back is blank. The report slides in beside it, and 3.1's stream of pages runs through its gates into the dark tower, whose windows come on one by one.*

The sheet doesn't say how the weights got in there, but there's a report that does, and you can read that too.

*3.3's needle opens into the ring, then many small rings side by side, one per head. Then 7.12's stations: a page to copy, nine small sheets in three rows of three, and one student sheet that rises in nine places. Labels: "low, high, max".*

The text was sifted, and Muon moved the weights. Then came examples, and nine specialists, for three kinds of work at three levels of effort, and in the end one student learned from all nine.

*Two gaps in the report glow red: "tokens read: ?" and "cost: ?". Then two areas to scale, 2.8 trillion weights beside 32 billion, and three crates that fill: texts, code, unfinished models. Corner: "Olmo 3, Allen Institute for AI, 2025".*

I couldn't find how much text it read, though, or what the training cost. So you can download the weights, but not the whole recipe. For that there's Olmo 3 from the Allen Institute, a much smaller model, which comes with its texts, its code, and the unfinished models along the way.

## 7 · An old acquaintance

*Three towers side by side, as high as the frame. Kimi K3: suitcases and notes. NVIDIA: Mamba on 48 floors, notes on 12. DeepSeek: no case anywhere, clocks beside every gallery, 10.10's four braided channels. Corner: "as of December 2026".*

Not everybody builds them this way. In NVIDIA's largest model, Mamba sits on four of every five floors. The newest one from DeepSeek has no suitcase anywhere, it still uses the clocks, and its river runs in four channels.

*The camera moves past DeepSeek's tower. A slab stands beside it and goes on and on, past the top of the frame. GPT-3's map is laid against it and is smaller. "196 billion", "GPT-3: 175 billion".*

Next to that tower stands something K3 doesn't have, a table with a hundred and ninety-six billion numbers in it, which is more than there are in the whole of GPT-3. What do you think they've put in there?

**[pause, three seconds]**

*A strip: "Only Alexander the Great could tame the horse". A gold frame three tiles wide slides along it. At "Alexander the Great" a row in the slab lights up. Then, in the same frame, 1.1's letters E, space, B, U, T, and the page of The Moonstone behind them.*

It takes the last two, three or four tokens, and nothing else, and looks up what's stored for that stretch of text. And that's how our very first machine worked, the one that read The Moonstone.

*The row leaves the slab as a strip of cells, reaches a small gate, and pours into the river. Every tile of the sentence takes the shade it has in the paper: dark at "Only", "the", "Great" and the second "the", pale at "could tame". Corner: "Cheng et al., DeepSeek and Peking University, 2026, after Figure 7, gates chosen by the authors".*

But every row holds learned numbers now, as in the word table, and a gate decides how much of them goes into the river. In a picture from DeepSeek's paper, it opens when a name is complete, like "Alexander the Great".

*Two small towers with the same weights and the same lit part. One hands over some of its experts and gets a slab. White bars: 57 and 60. Corner: "their own test, 27 billion weights, MMLU".*

Without the table, the team argues, it takes several floors to work out that these three words are one man. They compared two models of the same size, where one had given up some of its experts for such a table, and on a broad exam it got sixty percent instead of fifty-seven. That's a lab testing its own idea, but Alibaba and Tencent now use such tables too.

*1.1's branch, thinning into the dark, and the empty column at THE BUT. Then the slab and the tower side by side: a known phrase lights a row in the slab and opens the gate. A new one brings up a pale row, the gate stays shut, and the tower lights up.*

Our counting machine failed because it had nothing to say about anything new. But now it isn't alone, so the table can look after what's been seen before, while the tower gets on with the rest.

## 8 · Blank sheets

*7.12's three closed steel boxes, Anthropic, Google, OpenAI, same size, same light. Before them stands a sheet like ours, with the lines printed and the values missing. The light that read K3's sheet runs down it and finds nothing. In small letters: "this video was made with the help of an Anthropic model". Then the 2023 page with the quotation, word for word. Citation: OpenAI 2023, GPT-4 Technical Report, page 2.*

All of these can be opened, but for the best-known chatbots, most of the sheet is blank. When OpenAI presented GPT-4 in 2023, it wrote that its report "contains no further details about the architecture (including model size)".

*Google's sheet gets one entry: "mixture of experts". The other two stay empty.*

Google does say that its newest model is a mixture of experts, but not how large. In the newest reports from OpenAI and Anthropic, I found neither the number of floors nor of weights. So if somebody gives you an exact figure, you can't check it.

## 9 · Read it yourself

*Back to K3's sheet, full frame. From top to bottom, line after line is touched by light, and its square starts to move: the wall with its gold slice, the tower, the cases, the sixteen windows, the tokens. Three seconds without words.*

But this sheet, you can read, and there's one more line I'd like to try with you.

*A second sheet slides over the first, the same lines in the same places. One grows until it fills the frame: "24 Gated MLA" becomes "24 Gated DSA". Back on the sheet, a new line prints itself: "DSA Index Top-K 2048". Its square is empty. Corner: "Kimi K3.1 Pro, November 2026".*

In November, a successor came out, with just as many floors and experts. But where it used to say twenty-four gated MLA, it now says gated DSA, and there's a new line with a number that you've met before, two thousand and forty-eight. What did they change?

**[pause, four seconds]**

*In the empty square, a pale light starts to run along a row of notes. The square grows until it fills the frame: 10.6's corridor, 2,048 notes lit, the orange beams landing on them.*

It's the scout, which runs along the notes and gives each of them a mark, so that the heads only read the best two thousand and forty-eight.

## 10 · One word, going up

*One movement without a cut. 9.6's chat window with its blinking cursor. It turns to glass, and behind it is the door of 10.1, pale weights streaming through, the meter for the door full.*

This part began with the question why a model is so quick to read and so slow to write. It was because of the door, since for every new word, the weights have to come through it again.

*A word starts to climb. Strangers' rivers rise beside it. Four words in pencil slip in behind it. The camera rises with them: cases on three floors, on the fourth a row of thin summaries with the scout running along, sixteen gold windows on every floor, and beams reaching back down the river. The meter for the door sinks, floor by floor.*

Now watch one word go up. Strangers share its trip, and a few guessed words ride along in pencil. On most floors, it finds a suitcase instead of a stack of notes, and where there are still notes, they've been squeezed, and a scout picks the ones worth reading. And of all those rooms, only a few are opened.

*The word reaches the roof. The white bars rise, one tile drops onto the strip below. The view goes on rising until the tower is one light among many: the city of rings. The tenth district fills with light.*

And that clears the tenth district on our map.

*Page one of K3's report as a lit sheet: a wall of small bar charts, model against model. It begins close, on a few pairs of bars, and pulls back to the whole page. Then a line for closed models and one for open ones, a gap between them: "4 months", and then "6 months, if the open model has to score strictly higher". Corner: "Epoch AI, May 2026, an index built from many tests".*

There's one page of K3's report that we can't read yet. It sets K3 beside its rivals in one exam after another, and its makers say that it still trails the two strongest closed models. In May 2026, the research group Epoch put the best open models about four months behind. With a stricter rule, it was six.

*11.1's exam sheet: the question about a virus that spreads globally, four answers. The pen waits in the empty corner, away from them, and ticks nothing. The key lies face down beside it. End card: "Next: The Exam with Wrong Answers".*

And all of it rests on exams that somebody had to write, together with the answers. So how do we know that one model is better than another?

---

## For the video description

- **Look back:** in 10.7, what did "write only the difference" mean? And in 2.9, which table did GPT-2 use twice and pay for once?
- **Pause and check:** another model's page says "36 layers: 27 Gated DeltaNet + 9 Gated Attention, 256 experts, 8 per token". What does its tower look like? (Three floors in four have a suitcase with a gate that writes the difference, every fourth keeps notes and has a volume control. On each floor, a router opens eight of 256 small rooms.)
- **Try it:** open the page of any recent model on Hugging Face, find its summary table or its `config.json`, and draw a small picture beside each line. Where you can't, you've found the next thing to read about. Sebastian Raschka's [LLM Architecture Gallery](https://sebastianraschka.com/llm-architecture-gallery/) has drawings to compare with.
- **Why Kimi K3?** Nearly every part of it had a film in this part of the series, and its report describes them one by one. Olmo 3 is documented more completely, but its insides are closer to GPT-2's.
- **What we shortened on the sheet:** we show seven of its lines, word for word, and leave out others, among them the 96 heads, the "latent dimension" of 3,584 (the experts work on a copy of the river squeezed to half its width), two experts that every word uses, one floor with an ordinary room, and the part that sees pictures.
- **Guessing further ahead:** K3 was pre-trained with one extra layer that guesses the token after the next. It later became the helper that writes ahead in pencil (10.4).
- **"Unchanged" means the plan:** K3 has about 160,000 entries in its vocabulary instead of 50,257, and separate tables for the way in and the way out, where GPT-2 uses one for both. Before the comparison at the roof, its last step also looks back at the groups of floors below. Pictures come in through a small network of their own. The rule against peeking at later words hasn't changed either.
- **Other things that changed:** K3's normalisers only divide by the size (2.7), and its experts use a gated bend with a limit on how large the numbers can get.
- **Fine print on the river:** inside a group of twelve floors, K3 still adds things up. It's between the groups that each step chooses, with a learned question, how much to take from which.
- **Fine print on the order of words:** the report says that K3 has no position encoding and that the places are carried by the gates and the fading in its suitcases. Our picture with "dog" and "man" is a simplification. The suitcases also mix each word with its nearest neighbours before writing.
- **Fine print on the phrase table:** DeepSeek calls it Engram. Many phrases have to share a row, so each one looks up eight rows for every length, in tables of about 16 million rows, and the gate can close when what comes back doesn't fit. In DeepSeek-V4.1-Flash there are two such tables, on the second and the fifteenth floor. The published test was done in January 2026 with models of 26.7 billion weights, and the one with the table (5.7 billion of its weights) did better in every line of the paper's Table 1, sometimes by very little. The authors are more struck by the gains in reasoning than by those in knowledge: on a collection of puzzles called BBH, 50.9 became 55.9. When the team switched the finished table off, the model kept only 29 percent of its score on TriviaQA, a quiz about facts. It had learned to rely on the table, so that isn't what a model without one would score. The reports of the large models don't show what the table is worth there. Alibaba's Qwen4-35B-A3B has 20 billion weights in such a table, and Tencent's Hy4.1 flash 63.5 billion.
- **Closed models:** we looked at OpenAI's system card for GPT-6.2 (November 2026), Anthropic's for Claude Opus 5.6 and Sonnet 5.6 (December 2026), and Google's model cards. The newest of those, for Gemini Helium (December 2026), refers back through two others to the one for Gemini 4 Argon, which says "mixture-of-experts". An Anthropic model helps make this series.
- **Four months or six:** Epoch's average since January 2026, published on 29 May 2026, before Kimi K3. It's four if the open model only has to be level within the uncertainty of the scores, and six if its score has to be strictly higher. Epoch adds that the true gap may be larger.
- **Read a page:** page 3 of the Kimi K3 report. Its Figure 2 is the whole model on one page, and you can now find every part in it.
- **Papers and pages:** Kimi Team 2026, *Kimi K3*, [arXiv:2607.24653](https://arxiv.org/abs/2607.24653) · the pages of [Kimi K3](https://huggingface.co/moonshotai/Kimi-K3) and [Kimi K3.1 Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) · Radford et al. 2019, [*Language Models are Unsupervised Multitask Learners*](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) · Olmo Team 2025, *Olmo 3*, [arXiv:2512.13961](https://arxiv.org/abs/2512.13961) · Cheng et al. 2026, *Conditional Memory via Scalable Lookup*, [arXiv:2601.07372](https://arxiv.org/abs/2601.07372) · DeepSeek-AI 2026, *DeepSeek-V4.1-Flash*, [arXiv:2609.19969](https://arxiv.org/abs/2609.19969) · NVIDIA 2026, *Nemotron 3 Ultra*, [arXiv:2606.15007](https://arxiv.org/abs/2606.15007) · OpenAI 2023, *GPT-4 Technical Report*, [arXiv:2303.08774](https://arxiv.org/abs/2303.08774) · Google DeepMind 2026, [*Gemini 4 Argon model card*](https://deepmind.google/models/model-cards/gemini-4-argon/) · Epoch AI 2026, [*Open models lag state-of-the-art closed models by 4 months*](https://epoch.ai/data-insights/open-closed-eci-gap)

## Notes for the recording

- Single letters, evenly: "K-D-A", "M-L-A", "D-S-A". Kimi ("Kimmy"), Moonshot, DeepSeek, Olmo, Tencent, Alibaba, Epoch ("EE-pock").
- "Did your part survive?" and "What did they change?" are real questions. Leave the silence.
