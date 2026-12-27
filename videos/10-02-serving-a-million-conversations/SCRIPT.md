# 10.2 · Serving a Million Conversations

- **Draft 2, after the audit, as recorded.** Narration is plain text and matches [`scenes/`](scenes)`*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- Nothing was trained or timed by us. The bus and the wall are a toy whose trips and cells are counted in [`experiments/wall.py`](experiments/wall.py) and stored in [`data/wall.json`](data/wall.json); every picture of it carries the tag "illustration". Results from papers and companies are named on screen and sourced in [`FACTS.md`](FACTS.md).

**Objects that return**

- **The passengers.** Twenty chats, numbered, each in one of eight soft colours (rose, coral, lime, mint, lilac, plum, sand, sage). No blue, gold or red among them. The same twenty, in the same order, ride in every version, so the viewer can follow number 3, the long one.
- **The bus**, seen from the side: four large windows. A lit window is writing a word, a dark one has nothing left to write. Under it runs the **trip strip**: one column for each trip, one row for each seat, and the bus paints it as it drives.
- **The wall.** The memory left for notes, 96 cells, twelve wide and eight high, filling the frame. One cell is the notes of one word, the teal and violet pair of 2.10 in tiny form on a tile of the chat's colour. Cells fall in from above, one for each chat on each trip.
- **The door and the chef's column** of 10.1. The weights are a large pale plate behind the bus or the wall, and it flashes once for every trip.
- **Red** hatching marks the empty places that we're hunting, like the waiting in 10.1. Gold is kept for surprises. Teal beams compare, violet comes back, as in 2.2. Blue isn't used.

---

## 1 · The bus

*Within half a second: a bus with four big windows fills the frame, and four coloured passengers get on. The doors slam. Stops fly past, and at each one the lit windows drop a word tile. After the second stop, window 4 goes dark. The passenger stands at the door, and it stays shut. Behind the bus, a queue of sixteen.*

Picture a bus with four seats and a strange rule: once it has set off, the doors stay shut until every passenger has arrived.
Number four wanted to get off after two stops, but number three is going twelve, so they all ride to the end, while sixteen more people stand at the stop and watch a nearly empty bus drive around.

*The passengers turn into speech bubbles, the stops into words. Corner: "Orca, 2022".*

Nobody would run a bus like that. But as late as 2022, it was the usual way to run a language model, with conversations for passengers and one more word at every stop.

*The bus stretches, window after window, until there are about seven hundred. Corner: "DeepSeek, February 2025: each machine that writes, eight chips. Our division."*

Less than three years later, one company was writing to about seven hundred people at once on each of its machines, if I divide their published numbers.

*Title.*

Better chips and models had a part in that, but many of those seats had been on the bus all along, so let's go and look for them.

## 2 · What a trip costs

*The weights stream through the narrow door of 10.1 and flash behind the bus. One window writes a word. Then the same flash, and all four write.*

From the last video, we know why anybody shares a bus at all. For every new word, all of the model's weights have to come through the door, but once they're there, a hundred people can use them on the same trip, and everybody on board gets one word.

*The trip strip under the bus: four rows, twelve columns. The lit places fill in, 3, 5, 12 and 2 of them. The dark ones fill with red hatching: 26 of 48. Tag: "illustration".*

I've picked the lengths myself, and our four passengers want three, five, twelve and two words. Twelve trips with four seats make forty-eight places, and only twenty-two of them write anything, because the rest are taken by people who arrived long ago.

*The whole queue rides, five busloads. The strip runs on to 53, full of red holes.*

If all twenty travel like this, the last one arrives after fifty-three trips. I'm drawing all trips equally long, although a fuller bus takes a bit longer.

## 3 · On and off at every stop

*The same bus. Number 4's window goes dark, and this time the door opens. 4 gets off, 5 gets on. The hole in the strip closes.*

The first repair is the one you've been wanting to make. After every trip, whoever is finished gets off, and the next in the queue takes the seat.

*Four stacks of notes, 9, 8, 21 and 10 high, stand on a loading plate with four equal bays. The plate comes down, and three of them jam or rattle about.*

There was a reason why the usual software didn't do that. These chips like everything in a batch to have the same shape, and now one passenger is on the first word and the next one on the ninth, each with a different number of notes to look back at.

*The trip splits. The weights flash once, across all four. Then four separate teal sweeps, each over its own notes.*

In 2022, a group in Seoul pulled the two apart, in a system called Orca. The weights treat every new word alike, so that part is done together. Only the looking back is done for each passenger separately.

*The strip packs itself: coloured bars slide left and close up until hardly a hole is left. 53 → 29. Label: "continuous batching".*

It's known today as continuous batching. In our example, everybody on board is now writing, and all twenty are done after twenty-nine trips.

*In the time in which the old system finishes one request, Orca finishes nearly thirty-seven. Labels: "NVIDIA's engine, scheduler by the authors" and "Orca"; "invented requests, GPT-3's size, compared at one waiting time".*

In the paper, Orca got through nearly thirty-seven times as many requests as the usual software. That's at one particular waiting time, and its bus also had more seats, so I wouldn't put it all down to the doors.

*The bus with its four full windows. Behind it, the chef's column of 10.1 still shows no more than a spark.*

But the chef is still standing around for most of the trip. So why don't we put in more seats?

**[pause, three seconds]**

## 4 · The wall

*The camera swings round behind the seats. Each has a stack of notes with it. The stacks fly into the wall, 12 × 8 cells, which fills the frame.*

Last time, I let a hundred people on without asking where to put their things. Everybody brings their own notes, the KV cache, and those have to be kept in the same memory as the model. This wall is all the room that's left for them, and each cell holds the notes on one word, whether it was read or written.

*A chat falls in as a coloured outline, 24 cells large. Only the first few cells in it are filled. A second, a third, a fourth, and the wall is closed. The fifth bounces off.*

When a chat gets on, nobody knows how long its answer will be. The old software wanted the notes of one chat in one unbroken piece, so it played safe, and set aside the largest space that any chat could ever need.
Here that's twenty-four cells. Four of those fill the wall, and that's why the bus had four seats.

*The four outlines after the first trip.*

How much of this wall would you say is really in use?

**[pause, three seconds]**

*The outlines vanish. 34 coloured cells remain, and the other 62 fill with red hatching.*

Only thirty-four of the ninety-six cells have anything in them. The wall is full, and about two thirds of it is empty.

*A real bar, the height of the frame: vLLM paper, Figure 2. 20.4% in colour. Above it 13.3, 57.3 and 8.9. Label from the first moment: "the authors' own rebuild of Orca, and their assumptions".*

In 2023, a group at Berkeley built their own version of Orca and let it set aside the full length for everybody. Only a fifth of the memory for notes held any. A little more was waiting for words still to come, but well over half was never going to be used, because the answers turned out shorter.

*A second bar beside it: "knows every length in advance", 38.2%.*

The next bar surprised me. Suppose the system could see the future, and set aside exactly the right length for each chat. It would still only get to thirty-eight percent, because pieces of different sizes leave gaps where nothing fits, and the place for the last word is locked up from the start.

## 5 · Pages

*Two stores in outline: a small bright one, and a large slow drum turning behind it. "Atlas, Manchester, 1962". Both are cut into equal squares, and squares fly from one to the other, into whatever place is free. A list beside them keeps count.*

There's an old way out of this. Around 1960, engineers in Manchester wanted a small, fast memory and a large, slow one to look like a single big one. So they cut both into pages of equal size, put each page wherever there was room, and kept a list of what was where.

*The wall. Thin lines cut it into 24 pages of four cells. The outlines burst.*

So let's cut our wall into pages of four cells, and stop setting anything aside.

*Chats fall in as cells and take whatever page is free. When a page is full and the next word comes, another lights up, often at the far end of the wall. A chat that's done dissolves, and other colours pour into the holes.*

A chat gets its next page only when the last one is full, so the most it can ever waste is the rest of a single page. And when it's over, its pages go straight to whoever comes next, because every page fits every hole.

*One chat, number 3, lights up: its pages are scattered all over the wall. Beside it, its list of pages.*

The notes on one conversation are now lying all over the place. Does that matter for attention?

**[pause, two seconds]**

*A new word's query, one orange beam, splits to the pages. Teal lights up in each, violet comes back into one sum.*

It doesn't, because the new word compares its query with each key by itself and then adds up what comes back, and a sum doesn't care where its parts were stored. Where a word stood in the text was already worked in when its note was written.

*The shot to remember. The whole wall, full frame, trips 1 to 12. Cells rain down in eight colours, pages open and close, chats dissolve, and others pour into the holes. The weights flash behind it like a heartbeat. No narration.*

**[pause, seven seconds]**

*The first trip, twice, side by side: 4 chats and 9 chats. Then the strip: 29 → 19.*

On the very first trip, nine passengers now fit where there used to be four, and the last one arrives after nineteen trips. Most of that comes from not setting anything aside, and pages are what makes it possible.

*The real bars again, and a third one shoots up: 96.3%. Underneath: "against the authors' own rebuild of Orca, 1.7 to 8 times the request rate".*

In the paper, the share that held notes went up to ninety-six percent. Depending on how much the older version set aside, theirs took in between about two and eight times as many requests, with a similar wait.

## 6 · The same first page

*The nine chats of the first trip, each unrolled as a strip. The first four tiles are alike in every one: "Be kind and brief". The nine copies light up.*

There's one more kind of waste on this wall, and it's hiding inside the full cells. A company usually puts the same instructions in front of every chat. Ours are only four words long, but we're keeping them nine times. Are the notes on them really the same, when nine different questions follow?

**[pause, three seconds]**

*2.10's grid with its night. The four rows of the instructions, and everything to the right of them dark. The nine first pages slide on top of each other and match.*

They are, because a word may never look at what comes after it. The notes on these four words were finished before anybody's question came into play.

*One gold-rimmed page stays on the wall. Nine lists point to it, then fourteen. They branch like a tree. Label: "prefix caching"; corner: "SGLang, 2023".*

So we can read the instructions once, keep a single page of notes, and let everybody's list point to it.

*A name drops in at the front of one strip: "Ana:". Every tile behind it changes shade, note after note.*

It only works from the front, though. If you put your name before the instructions, every note after it has heard your name, and there's nothing left to share.

*The strip: 19 → 15. Beside it a counter of words read: 147 → 71.*

Now fourteen of our twenty fit in on the first trip, everybody is done after fifteen, and the chip has only half as many words to read.

*One long chat leaves, and its pages stay on the wall, dimmed. It comes back with a new question, and all its old pages light up at once. Corner: "56.3% of all input · DeepSeek, one day, February 2025".*

The same trick helps when you come back to a long chat with one more question. On one day in February 2025, DeepSeek reported, more than half of all the text its models were given had been read already.

## 7 · Strangers on board

*All four strips, one above the other, same scale, same twenty colours: 53, 29, 19, 15. The red runs out of them from top to bottom. The last strip ends in a thin tail, four chats and fewer, and stays lit for a moment. Tag: "illustration".*

Here are all four versions, with the same passengers, the same answers and the same chip. We started with about two words for every trip, and we've ended up with more than seven. Only the end is still thin, where the longest answers are left over.

*A chat window, "just you", in a dark room. The walls turn to glass: a whole wall of windows, and one flash of weights lights them all.*

You might imagine that your question runs by itself on a machine somewhere, but it shares nearly every step with the questions of strangers. What you share with them is the weights, and perhaps the same first page. Beyond that, everybody looks back only along their own list.

*Three coins in a row, each with a thirteenth of the area of the one before: "2023", "2024", "2025". Label: "the cheapest way to the same score, average rate. Epoch AI, September 2026". For the last sentence, word tiles pour in around the smallest coin until they fill the frame. Corner: "7 × in a year, said by Google, May 2026".*

All this sharing must be part of the reason why the same thing keeps getting cheaper. According to a report by Epoch from September 2026, the cost of reaching a fixed score, averaged over five tests, has fallen about thirteenfold every year since 2023, though better chips and smaller models are in there as well.
Your bill can still go up, because when words get cheap, we ask for more of them. In May 2026, Google was handling seven times as many tokens as a year before.

## 8 · Back at the stop

*The bus of section 1, doors shut, and the wall beside it. The doors open. The two run together, faster and faster, seats and pages filling in the same colours.*

So that's where the seats were. They'd been set aside for passengers who had already arrived, and for words that nobody was ever going to write.

*The queue at the stop. All twenty now wear the same colour, and hold the same sheet of puzzles. A teacher stands at the last stop with a red pen, waiting.*

It works because these passengers have nothing to do with each other, so nobody has to wait for anybody else. But now suppose that all of them are the same model, practising. It writes a thousand answers, and the lesson can't begin until the last one has come in.

*Nineteen arrive, one after another, and sit down. One bubble is still writing. The windows go dark, one by one, until the whole frame is grey but for a single light.*

Then we're back on the first bus, with a very expensive machine waiting for one long answer.

*End card: "Next: Why Reinforcement Learning Became an Engineering Problem".*

---

## For the video description

- **Look back:** in 2.10, why can a note never go out of date? And why does that let thousands of chats share one?
- **Pause and check:** four passengers want 1, 1, 1 and 9 words, and nobody may get off early. How many of the places write something? (12 of 36, a third.)
- **Predict it:** pages of 4 cells or of 24. Which wastes more, and what's the catch with very small pages? (Large ones waste more. Very small ones make long lists and many separate fetches; vLLM settled on 16 tokens.)
- **Try it:** change the lengths in [`wall.py`](experiments/wall.py) and compare how long each passenger waits. When does continuous batching gain nothing? (When all answers are equally long.)
- **The twenty passengers:** we picked their lengths and their order. Shuffle them, and the four versions nearly always finish in the same order, though in over half of all shuffles, the wall runs out of pages at some point and somebody has to step aside. If each chat set aside exactly what it needs, without gaps, all would be done after 22 trips.
- **Fine print:** the bus and the wall are a toy, counted and not timed. All twenty chats wait from the start, reading a question takes no trip of its own, and two pages are kept free as a cushion. Real systems that set nothing aside can run out of pages in the middle of a sentence. Then the latest chat steps aside, and its notes are thrown away and made again later. Trips aren't equally long in real life: a fuller bus takes a little longer, and reading long prompts takes real time, so many systems cut the reading into slices or do it on separate machines. We say "word" where models use tokens. Throwing notes away and making them again changes nothing on paper; in a real computer the company in a batch can change the last digits of the sums (1.4), and with them now and then a word. The seven hundred is our division: 14,800 tokens a second for each machine that writes, at 20 to 22 for each reader. Eighteen such machines work together as one bus, so it holds more than twelve thousand people. The machines that read aren't counted; with them, it's about four hundred for each. That model also needs much smaller notes than older ones (10.5) and uses only part of its weights for each word (10.9). DeepSeek keeps its notes on disk and fetches them from there. Prices aren't costs, and Epoch's figure is an average over five tests, with everything a model writes on the way counted in; the authors say that it shouldn't be read as exact. The fall is much faster for a score that has only just been reached, about 75 times a year, and slower two years later, about 5 times. Google's number says how much its models are used, not what anybody pays.
- **A fast answer can give something away.** If notes are shared between strangers, an answer that starts unusually soon tells you that somebody sent the same text before. In 2025, Gu et al. used this to find seven companies that shared them between users.
- **Read a page:** page 2 of the vLLM paper. Look at Figure 2 and the bar for a system that knows the future.
- **Papers:** Yu et al. 2022, [*Orca*](https://www.usenix.org/conference/osdi22/presentation/yu) · Kwon et al. 2023, *Efficient Memory Management for LLM Serving with PagedAttention*, [arXiv:2309.06180](https://arxiv.org/abs/2309.06180) · Zheng et al. 2023, *SGLang*, [arXiv:2312.07104](https://arxiv.org/abs/2312.07104) · Gu et al. 2025, *Auditing Prompt Caching in Language Model APIs*, [arXiv:2502.07776](https://arxiv.org/abs/2502.07776)
- **More:** DeepSeek, [*Inference System Overview*](https://github.com/deepseek-ai/open-infra-index/blob/main/202502OpenSourceWeek/day_6_one_more_thing_deepseekV3R1_inference_system_overview.md) (2025) · Emberson & Roodman, [*The plunging price of thought*](https://epoch.ai/publications/the-plunging-price-of-thought) (2026)
