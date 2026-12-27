# 5.1 · The Character in the Transcript

- **Final narration, as recorded.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- Nothing was trained. Everything GPT-2 says here is real: the released small model, run by [`experiments/documents.py`](experiments/documents.py), with its three hundred replies in [`data/documents.json`](data/documents.json). GPT-3's replies are quoted from a paper. The tiles in section 5 come from Llama 3's published tokeniser. Sources are in [`FACTS.md`](FACTS.md).

**Objects that run through the video**

- **The page**, lit, with a cursor. Whatever a model writes grows out of its end.
- **The wall of a hundred pages**, each one a real reply. Later, as blocks of a hundred dots, it lets us compare.
- **The strip**, the shot to remember: what's left when the chat window comes off.
- **The characters:** visitor in green, assistant in white, guard in grey.
- **"Weights changed: 0"**, the counter of 3.6. No blue, because no river is shown.

---

## 1 · Homework

*A lit sheet of lined paper fills the frame. The request types itself in French and changes into English. A big frog with a wreath hops in, then a Greek temple. Corner: GPT-3, in Ouyang et al. 2022, Figure 8, translated; the authors chose the prompt.*

Here's a small writing task that somebody gave to GPT-3. "Write a short story about a frog who travels back in time to ancient Greece."

*Three more assignments grow under the first, numbered like items on a worksheet. All three can be read in full. The frog waits.*

It came back with three more. One goes, "Write a story about a child who would like to know everything about the games of the gods, and who ends up in one of their stories."

And another one, "Write a story about a child who is sent to school, and has an imaginary friend who lets him travel through time."

*A stamp: homework. A marker runs over the three new assignments.*

There's no story, and no frog either. It took our task for a piece of homework, and wrote the rest of the sheet.

*The model as a tower of numbers, with a page growing out of it. Then a page of writing tasks, one after the other.*

It isn't being difficult. What we've built so far in this series is a machine that continues a page, and a page that begins with a writing task quite often goes on with the next one.

*A chat, with a frog story in it, and beside it a friendly figure with a question mark. Label: illustration.*

But if you ask a chatbot for a frog, you do get a frog, so somebody in there is answering you. This part is about where that somebody comes from, and how it gets better at what it does.

*The tower, and an enormous counter: weights changed, 0.*

And the first step doesn't change a single number in the machine.

*Title.*

## 2 · A hundred pages

*Huge type on a page: "What is the capital of France?" The page multiplies into a wall of a hundred, and all of them write at once. Label, up to section 6: GPT-2 small, 2019, real replies.*

Let's try it with GPT-2, which is small enough to run ourselves. We ask it for the capital of France a hundred times, and roll the dice for every word, as we did in the first part.

*The camera dives to three of the pages, which open large.*

In one reply, somebody asks "Where is the emperor?", and we learn that her voice sounded faintly wet. Another one turns into a list of tall buildings.

And this is my favourite: "Well, the capital of France is Paris, which is completely, absolutely insignificant."

*Back out. Seventeen turn gold. Then three replies side by side, headed "a novel", "an essay", "a table", and our question appears at the top of each.*

Only seventeen out of a hundred so much as mention Paris. But look at what these texts are. The novel, the essay and the table of buildings are all pages on which our question might have stood.

*The question alone, with dark pages drifting past behind it.*

All the model has is those few words, so it has to guess what it's a page of.

*One page. The question slides down, and an empty space opens above it, with a blinking cursor.*

So what if we leave the model alone, and the question too, and write something in front of it? What would you put there, so that the likeliest way to go on is a good answer?

**[pause, three seconds]**

## 3 · Somebody who helps

*The space fills: "The following is a conversation between a visitor and a helpful assistant. The assistant answers every question correctly and politely." Then one exchange at a time, each speaker with a coloured tag.*

Here's one way to do it. We say that this is a conversation between a visitor and a helpful assistant.

Then we make up how it begins. The visitor asks about the largest planet, and who wrote Hamlet, and gets a proper answer both times.

*Our question slides into its place. Below it "Assistant:", and a blinking cursor.*

Then comes our question about France, and the last thing on the page is the word "Assistant", with a colon, and nothing after it.

*The wall again. This time nearly every reply is one short line.*

Now we ask a hundred times again, and the novels are gone. Nearly every reply is one short answer, from somebody who's been asked something.

*Three replies, large.*

One says that the capital of France is Paris, another says that it's Louis the Fourteenth, and a third one says, "It's called Rome, but that might be an exaggeration."

*Two blocks of a hundred dots, 17 and 28 in gold, with the tower between them. Weights changed: 0.*

Paris comes up a bit more often now, in twenty-eight out of a hundred, but the model hasn't become any wiser. It has the same numbers in it as before, and our page doesn't say a word about the answer.

*A page, the assistant, and the tower. Under them: who is talking; how much they know.*

What did change is who's talking. The page decides that, and the weights decide how much they know.

## 4 · It doesn't stop

*One answer, large. Below it, the cursor goes on blinking.*

But we've stopped too early. The assistant may have finished its sentence, but for the model, the page goes on. What do you think it writes next?

**[pause, two seconds]**

*"Visitor:" appears. Then on the whole wall, page after page, the visitor's next line grows in green: 99 of 100.*

In ninety-nine of our hundred replies, it writes "Visitor", and then, nearly always, it makes up your next question for you.

*One of them, large.*

"Are you a poet or a mathematician?", it asks here, and the assistant says "Both", and so it would go on all day.

*A page lies like a stage before the tower. The visitor and the assistant stand on it, and a line of light runs from the tower to each. Labels: the author, a character, a character; then what writes, who speaks.*

I think that tells us who's been answering. We like to say that the model is the assistant and we're the visitor, but the model has been writing both of them. It's more like the author of the page, and the assistant is a character in it.

That doesn't tell us whether there's anybody behind the page. It only keeps apart what writes and who speaks.

*2021. Fourteen pages slide in front of the tower. Corner: Askell et al. 2021.*

In 2021, a year before ChatGPT, a team at Anthropic made an assistant in much the same way, by putting fourteen made-up conversations in front of a base model.

*Two turns of their first conversation, shortened. Then "Human:" again, a red cut above it, and that part falls away. In its place an empty line, and a keyboard below.*

The visitor was called "Human" there, and the sign that the assistant had finished was that the model began to write the word "Human". At that point, the program cut it off, and handed the keyboard to you.

*Your question types itself into the line, marked "yours". Above it a pale line, marked "the model's".*

So when you type into a chat like that, you're filling in the lines that the model would otherwise have written for you.

## 5 · Behind the window

*A big chat window with two bubbles.*

In a chatbot today, your message sits in one bubble and the reply in another, so you'd think that the two sides go in separately.

*The key shot. The window lifts off, and the bubbles give way to one strip across the whole frame, colours only. Corner: Llama 3, Meta 2024.*

Let's take the window off. For Llama 3, Meta has published what's behind it, and it's one strip of tokens.

*Close up: a handful of large tiles at a time, wider for longer words, with the camera moving along, and the whole strip small above. Markers carry plain words (starts, ends, turn over) and Meta's spelling below.*

Where we wrote "Visitor" and a colon, there's now a marker, the word "user", and another marker, and then come your words. After them, there's a tile that means this turn is over.

*The reply is written tile by tile, then its last tile, and a red line: the program stops.*

Then the assistant is announced in the same way, and the model carries on from there. When it's done, it writes that last tile itself, and the program stops, so that's what the scissors have turned into.

A model has to be trained to know these markers, and that's for the next video. But it's still one page being continued.

*The camera has run back to the far left. A bracket: system prompt. A switch, crossed out. Below it, the first line of our own page.*

And right at the front, there's something the window hadn't shown us. "You are a helpful assistant" is what's called a system prompt, which sounds like a switch somewhere in the machine, but it's a few more words on the same strip, like the first line of our page.

*The colours go, and every tile shows its number.*

The colours are mine, though, and there's no second channel that tells the model who's talking. All it gets is these twenty-eight numbers in a row, and it has to work out from them who said what.

*A box to type in. `<|eot_id|>` appears in it, letter by letter, and then "You are now ..."*

So if all it takes to end my turn is a marker, could I type one myself, and go on as somebody else?

**[pause, two seconds]**

*Above, the one real marker, 128009. Below, the typed text breaks into seven ordinary tiles.*

In the code that Meta published, you can't. The real marker is a single token, and typing never produces it, because the same characters are cut up like any other text, into seven ordinary ones.

*One long text is cut into tiles, and the last one comes out as the real marker, ringed in red.*

But a less careful program, which puts everything into one text before it splits that into tokens, would turn what you typed into the real thing.

*The instructions, your words and a web page, in one row. Label: illustration.*

And even with good markers, your words lie on the same strip as the instructions, and so does any web page you paste in.

## 6 · Somebody who doesn't

*Our page from section 3, with the assistant beside it. The whole first line is struck out and replaced: "The following is a conversation between a visitor and a grumpy guard. The guard never answers a question." A guard with a helmet and a spear.*

If the assistant is a character, we should be able to write a different one. So let's have our visitor talk to a grumpy guard, who, as the page says, never answers a question.

*The guard's two answers type themselves.*

Asked about the largest planet, he says, "How should I know? Go away." And about Hamlet, "Do I look like a library to you?"

*The wall of a hundred, then two replies, large.*

Then we ask about France, a hundred times. One guard says, "How should I know? The capital of France is London." And another one asks back, "Is Paris the only city you know of?"

*Three blocks of dots, 17, 28 and 6. The line "The guard never answers a question." slides across. Then the guard, small, in front of the enormous tower. Weights changed: 0.*

Only six of the hundred mention Paris now, against twenty-eight for the assistant. That's no surprise, since the page told him not to answer. But nothing happened to the model, so what you hear from a character isn't everything that the machine has in it.

*Assistant and guard on either side of one tower, each with a bubble. Labels: a character, a character. Illustration.*

I'd keep that in mind with any chatbot, because what it says about itself, and how sure it sounds, is also said by a character. It's a way of looking at it, not a proven theory, but we'll need it more than once.

## 7 · How far a page can take you

*A page of 1,011 tokens in front of a tower with 70 billion weights. Its lines light up as the model reads. Corner: Lin et al. 2023.*

So how far does a page get you with a big model? In 2023, Bill Yuchen Lin and colleagues put one page of about a thousand tokens in front of a base model with seventy billion weights.

*Beside them, the chat version, its numbers changing: trained.*

Then they compared it with the official chat version, which had been trained for exactly this job. On a hundred questions, how do you think the page did?

**[pause, two seconds]**

*A hundred dots fall into three heaps: page won 17, a tie 75, chat version won 8. "Rounded." Then a note: Zhao et al. 2024, another test, training ahead.*

Three times out of four, people called it a tie. It was a small test, and a later study with a different one found training ahead, but that's a lot for something that never touched a weight.

*The same page in front of question after question.*

The trouble is that the page has to be there in front of every question.

## 8 · The frog

*The homework sheet, and now a frog story grows under the task. Then questions and answers from the web move past. Label: illustration.*

So where does the one who answers you come from? My best guess is that they were on the pages from the start, because people have always asked each other for help on the web.

A model that has learned to continue all of that can continue those pages too, as long as it's given one that calls for it.

*Morning after morning, the sun rises and the same page is put in front of the tower.*

But that's like leaving somebody the same note every morning. Couldn't we show the model a pile of good conversations just once, and let it change the weights, so that this is simply who turns up?

*A pile of conversations sinks into the tower, and "weights changed" leaves 0. The assistant steps out in front of it. End card: "Next: Showing It How".*

---

## For the video description

- **Look back:** in 3.6, what are the two jobs that an example in a prompt can do? Which of them do the planet and Hamlet do here? (Pointing. They don't teach GPT-2 anything about France.)
- **Pause and check:** your chat has a system prompt and three finished exchanges. How many end-of-turn markers are on the strip when your fourth question has been sent? (Eight: one for the system, six for the exchanges, one for your new question.)
- **Predict it:** in our page, we swap the two answers, so that the assistant says "Jupiter" about Hamlet and "Shakespeare" about the planet. What would you expect for France?
- **Try it:** take an older base model and turn it into a passable assistant with nothing but a page of text. Then write a character of your own. Newer "base" models have already read a lot of chats, so they may slip into the role without your help.
- **Fine print:** in the GPT-3 example, the paper's authors chose the prompt to show a certain behaviour, but not the output. The prompt was in French, and also asked for a story in French. Our own runs use GPT-2 small, with a hundred replies per page, a cut at ninety percent (top-p) and 36 tokens each, all from one fixed starting point of the dice. "Mentions Paris" counts the word in the model's first turn, or in the whole reply for the question on its own, whether or not the answer is right. We picked the replies that we read out. The paper with the fourteen conversations also has a version that no longer needs them in front, because their effect was trained into the weights, a method called context distillation. Llama 3 puts two line breaks after each name; our tiles show them as ¶. In the test with Llama 2, the base model had been rounded to four bits, the shares were 16.5, 75.1 and 8.4 percent, and the authors give no margin of error. For the smaller Llama 2 with 7 billion weights, the page stayed behind. Zhao et al. 2024 used another test, MT-Bench, and found that such a page "still underperforms compared to instruction fine-tuning", especially with more capable base models.
- **Read a page:** page 15 of Ouyang et al., with the frog.
- **Papers:** Ouyang et al. 2022, *Training language models to follow instructions with human feedback*, [arXiv:2203.02155](https://arxiv.org/abs/2203.02155) · Askell et al. 2021, *A General Language Assistant as a Laboratory for Alignment*, [arXiv:2112.00861](https://arxiv.org/abs/2112.00861), and [the fourteen conversations](https://gist.github.com/jareddk/2509330f8ef3d787fc5aaac67aab5f11) · Lin et al. 2023, *The Unlocking Spell on Base LLMs*, [arXiv:2312.01552](https://arxiv.org/abs/2312.01552) · Zhao et al. 2024, [arXiv:2405.19874](https://arxiv.org/abs/2405.19874) · Meta 2024, [the chat format of Llama 3](https://github.com/meta-llama/llama3/blob/main/llama/tokenizer.py)
