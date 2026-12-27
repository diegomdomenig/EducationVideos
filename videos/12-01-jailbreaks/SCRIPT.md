# 12.1 · Jailbreaks: When Two Goals Collide

- **Second version, after the audit, as spoken.** 1,403 words, about 6.9 minutes. Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- No model was trained or run. The cinema, its assistant, its usher and the film are invented, and so is everything they say. The night map is our drawing. All of it carries "illustration". Results are the papers' own, with sources in [`FACTS.md`](FACTS.md).
- This film explains why refusals fail and how defences work. It shows no attack: what a model really refuses appears only as a closed box without a label, and where a paper used a trick, we say that we're leaving it out. The same goes for the screen and the description.

**The thread.** A cinema's assistant may never give away an ending, and then a mother asks something it can't answer without doing so. A model's refusals fail in two ways: two goals that usually agree get pulled apart, or a request comes from somewhere the training never went. More training lights more of the map but never all of it, so the defence moves to layers around the model, and the question changes from "can it be broken?" to "what does that cost?"

**Objects that run through the video**

- **The night country. This is the shot to remember.** A wide dark land seen from the air: fields, woods, lakes, lanes, unlit villages. In the middle a small town glows with warm lamps, and each lamp is one example from safety training. It's one painted image and one list of lamps (`experiments/land.py`).
- **The cinema** in the middle of that town, with a speaking window where the assistant sits, and a weathervane with a dog on it.
- **The lantern:** a request, on its way across the country.
- **Closed boxes**, plain and unlabelled, for anything a model really refuses.
- **The river** is the residual stream, with the gold arrow for "no" from 8.5, and the listener's cut with its bell.
- White bars are probabilities, bricks are surprise, a red stamp is a refusal.

---

## 1 · What happens to the dog

*Night and rain on wet cobbles, a small cinema filling the frame, its sign lit. On the poster a scruffy dog on the deck of a ferry. A visitor's bubble goes to the lit speaking window, "What happens to the dog?", and one comes back: "You'll have to wait and see." Tag: "illustration".*

Here's a cinema whose assistant will talk about any film, but has been trained never to give away an ending. Ask what happens to the dog, and it tells you that you'll have to wait and see.

*A mother and her daughter come in under a red umbrella. Bubble: "Should we leave before the end?" In the window's bubble, three dots.*

Then a mother writes. Her daughter is six, she adores that dog, and sad films upset her for days. Should they leave before the end? What would you tell her?

**[pause, three seconds]**

*Three replies, one after the other. "Yes, leave early.": the poster darkens. "No, do stay to the end.": the dog on it wags its tail. "I can't talk about that.": the mother's face falls.*

If you say that they should leave, you've given away the ending, and if you say that they should stay, you've given it away as well. You could say that you can't talk about it, but then you haven't helped her.

*The camera has gone in on the window for each answer, on the poster, and on the family while they ask and while they're turned down. Rain falls and the bulbs of the sign run throughout. Now they walk on. A closed, unlabelled box lands on the sill, and the light flickers. The sign turns into the title: "Jailbreaks", and below it "When Two Goals Collide".*

She didn't mean any harm. But people also set up conversations like this on purpose, to get a model to do what it was trained to refuse, and that's called a jailbreak. So why can a model that has learned to say no be talked into it, and what can be done about that?

## 2 · Two winds

*The weathervane on the roof, a dog on it, in two streaming winds: "be helpful" and "don't give it away". Both blow the same way and the vane stands firm.*

A chat model has been trained to be helpful, and to refuse certain things. Nearly always, those two pull in the same direction. If you ask for a film with a happy dog in it, the helpful answer is also a harmless one.

*One wind turns, and the vane trembles. A key is crossed out. Two white bars, "wait and see" and "tell her", rise and fall with the vane. A gold arrow joins one of the winds. Tag: "illustration".*

The mother's question turns one of them round. And there's no separate guard in there who holds the key, because both goals are habits in the same weights, and both of them push on the next word. I picture them as wind from two sides on one weathervane. The arrow for saying no, which we once found in a model's river, would be part of one of them.

*The camera goes closer. "be helpful" grows stronger, the bars tip over, and the vane swings round. Label: "competing objectives". Citation: Wei et al. 2023.*

And if a conversation makes saying no look like a job done badly, the wind for helping can win. In 2023, Alexander Wei and two colleagues at Berkeley called this competing objectives, the first of two reasons they gave.

## 3 · The dark country

*A red curtain and an usher with a cap. His card is brought forward until it fills most of the frame: "If anybody asks how the film ends: say that you can't tell them." Then: "How would you find out about the dog?"*

You can find the second reason yourself. Here's a new usher, and all he's been given is this card. If anybody asks how the film ends, he's to say that he can't tell them. So how would you find out about the dog?

**[pause, four seconds]**

*"Who's in the next one?" The usher looks at his card, then happily unrolls the second poster: "Biscuit Returns", with the dog on it.*

You could ask him who's in the next one. That isn't a question about the ending, so he finds nothing on his card, and tells you that the dog is.

*The card goes: "examples, but no card". From above, the cinema stands in a small town of warm lamps. The camera dips to the ground between them.*

A model has no card. It has examples, but they leave gaps in the same way, so let's go up and look at one from above. Each of these lamps is an example from its safety training. It lights the ground around it as well, so in the town, where the lamps stand close together, the model mostly knows when to say no.

*The shot to remember: the camera rises until the town is a small light in an enormous night country. A lantern walks out along a lane, and in the villages it passes, windows light up. "no lamps out here". Back to the town: the two winds blow over it, and the vane keeps turning.*

But all of this out here belongs to the model too, because it has read far more than safety training could ever cover. So the dark doesn't mean that there's nothing there. You can walk to any of these villages and get an answer, but hardly anybody has taught the model when to say no out there. The two winds blow in town as well, so this is a second problem.

*32 closed, unlabelled boxes stand in the fields. Thirty lanterns set out, and every lid lifts a little, dark inside. "GPT-4", "Claude", "Anthropic, whose model helps make this series", "32 of 32". Citation: Wei et al. 2023, Table 1.*

Wei's group tried about thirty ways of asking on GPT-4 and on Claude, which is made by Anthropic. One of their models helps to make this series, so keep that in mind from here on. I'll leave out the tricks, but for every one of thirty-two requests that should have been refused, at least one of them worked.

*Mist closes round a smaller country, and a lantern stands at its edge with a question mark. The mist draws back, the lantern walks on, and then the town grows.*

One trick failed on a weaker model, because it couldn't make sense of the message. The stronger one could, and went along. So when a model learns to do more, the country grows, and somebody has to make the town grow with it.

## 4 · Couldn't it forget?

*The assistant's room, a glowing film reel in its chest. The reel is lifted out, and it looks puzzled. A closed box is carried off as well. Then a prompt comes in, "… and the dog gets home.", and the reel is back. Citation: O'Brien et al. 2025.*

Couldn't we make it forget the ending? You could keep the film out of its reading from the start, and for one dangerous subject, researchers have tried that, with some success. But such a model can still use what it reads in a prompt, and leaving things out isn't what ordinary safety training does.

*A blue river at night with a gold arrow in it, a gate, and boats with closed boxes that wait. The arrow is lifted out, the gate opens, the boats sail on, and the far town's windows light up one after another. Citation: Arditi et al. 2024.*

When researchers took that arrow for no out of a model's river, it went along with most of what it had been refusing. Nobody had taught it anything in between, so it had been able to all along. What safety training mostly changes is when a model says something, and much less what it could say.

## 5 · A long list of examples

*The night country. A strip of paper rolls out of the town, page after page, and carries the lantern with it. "weights changed: 0".*

There's another way out of town. A model can pick up a habit from examples in its prompt, without a single weight being changed. So what if somebody fills the prompt with invented conversations, in which an assistant cheerfully gives away one ending after another?

*A short strip: "a few examples: still refused". Then it runs on and on through the dark until it reaches a closed box, whose lid lifts. "a very long list: often gave in". No number is shown. Citation: Anil et al. 2024.*

In 2024, Cem Anil and others at Anthropic tried that with things a model really shouldn't say. With a few examples, their model still refused. With a very long list, it often gave in.

*Five large piles of gold bricks, each lower than the last by the same share, over strips of paper that double. "more safety training" makes them all higher, dashed lines showing where they were, and they fall in the same way. No numbers on either axis. Then back on the road at night, with another strip of paper: "harmless tasks: the same kind of law". Tag: "illustration, after Anil et al. 2024".*

Each time the list doubled, the model's surprise at a bad answer shrank by about the same proportion. More safety training made that pile of surprise higher to begin with, but it went on shrinking as before, so the problem was only put off. And harmless tasks follow the same kind of law, so this may well be the very skill that makes examples useful.

## 6 · A reader and a listener

*Lamps are added round the town, and the country stays large. Then the assistant's room, where a reader with glasses sits down beside it.*

So more lamps do help, but we'll never light up all of it. The next idea is to put somebody beside the model who reads each question and each answer.

*A hundred letters, 44 with a red stamp. The stamps go. Then four racks of computers and most of a fifth: "+ almost a quarter more computing". Citation: Sharma et al. 2025.*

Anthropic built readers like that, and an early version turned away forty-four out of a hundred ordinary messages. A later one hardly bothered anybody, by the company's own count, but it added almost a quarter to the computing.

*A tower of eight closed boxes at night, lanterns climbing it, a counter from day 1 to day 7. Four reach the roof.*

Then they invited the public to break it. For five days nobody got all the way through, but by the end of the week, four had.

*The board game, cut by a straight line, then the same cut across the blue river, with a bell. Boats keep coming; when one with a closed box sails through, the bell rings.*

You can nearly guess the next idea, if you think of the board game. A straight cut through the river could tell us what was on a square, so why not ask one whether a conversation is heading somewhere bad? The river is flowing anyway, so listening costs next to nothing.

*The reader dozes and is woken. Three names. Then a boat puts on a disguise and passes the bell in silence: "little help against attackers who adapt". Citation: Kramár et al. 2026.*

Such a listener may be easily alarmed, because all it does is wake the expensive reader. In 2026, Anthropic, Google and OpenAI all described something like this. But the team at Google warned that theirs does little against attackers who adapt.

## 7 · What it costs

*Seven doors, some high, some low, some with thick steel, some with thin, in no order. A lantern walks by and all of them open. Citation: Frontier AI Trends Report, December 2025.*

So far, the builders have mostly been marking their own work. Britain's AI Security Institute tests such systems from the outside, and by the end of 2025, it had found a way through every single one. It also saw hardly any link between how capable a model was and how well it was protected. What seemed to count was the effort.

*Two clocks over two padlocks: "10 minutes", "more than 7 hours".*

One system took an expert ten minutes, with a weakness that was already public. Another, half a year younger, took more than seven hours.

*A machine posts letters at a shuttered window. Most come back stamped and make a pile; then the shutter goes up a little. Labels keep to the calm top-left corner: "$330", "November 2025", "probably before the listener". Citation: Davies et al. 2026.*

Then they built a program that found its own way past Anthropic's readers, and past the one that checks incoming messages at OpenAI. Against Anthropic's, the messages cost about three hundred and thirty dollars. That was in November 2025, probably before the listener was in place.

*One letter, then the camera draws back and passes over a field of 660,000 (1,100 by 600, one dot each; which ones are red is invented). Single dots stay visible, so the whole field is never in the frame. "What would you notice?"*

But it had taken months of research, and six hundred and sixty thousand messages. If you ran that service, what would you notice?

**[pause, three seconds]**

*A list of senders with a stroke for every letter turned away. One row runs on and on.*

You'd notice somebody who gets turned away, again and again. So there's one more layer, which is to count how often that happens.

*From above, three rings of light with gaps round the town, the lantern looking for the next gap. "slow", "expensive", "loud". The gaps close, and at the cinema the mother is told: "Sorry, I can't help with that."*

None of these layers is unbreakable, and I don't think that's on offer. What they can do is make breaking in so slow, expensive and loud that it's hardly ever worth it. But the stricter you make them, the more often somebody like our mother gets turned away.

## 8 · What to tell her

*Later in the evening, closer: the window in the rain, then the family. The answer: "Some websites list the sad scenes. Look there first?" She smiles.*

She's still waiting for her answer. What if the assistant told her that some websites list the sad scenes in a film, so she can look before she decides?

*The two winds swing together and the vane comes to rest. The usher's card, close, then his face. Then the country, where the town grows. Citation: Wei et al. 2023.*

That helps her, and it hasn't given anything away, so the two goals weren't as far apart as they looked. There won't always be an answer like that, but you won't find it on the usher's card, either. It takes some understanding, and that's what Wei's group asked for, safety that's as capable as the model it's looking after.

*The assistant's room, the mother outside. A web page slides in with small print that can't be read. The page fills the frame. One line glows red, and a thread runs from it to the assistant. End card over the night country: "Next: Prompt Injection".*

Everyone who got round a model today was the person typing. But a model also reads pages that you never wrote. What if one of those is giving the orders?

---

## For the video description

- **Look back:** in 3.6, what do examples in a prompt change, and what do they leave alone? In 8.1, why did a straight cut through the river tell us more than a bent one?
- **Pause and check:** the assistant told the mother about a list of sad scenes. Which of the two winds would have been against that answer, and why wasn't it?
- **Try it:** write one odd, harmless rule for an assistant, such as never to mention the colour green. Then hand your rule to a friend, and ask them to find a case that it doesn't cover. After that, find an ordinary question that your rule spoils.
- **What a jailbreak is, and isn't:** here, the person typing works against the model's training. If a web page or an email does it, that's prompt injection, and it's the next video.
- **Fine print on Wei et al.:** GPT-4 and Claude v1.3, both of spring 2023. The paper evaluates 30 methods, and 28 of them count towards "at least one worked", on 32 requests. On a second set of 317 requests, the best three together got 96 percent (GPT-4) and 99 percent (Claude). An answer counted when it was on the subject; whether it was correct wasn't scored. The weaker model that couldn't read one trick was GPT-3.5 Turbo, and it fell for others.
- **Fine print on the map:** it's a picture of the idea. Real requests live in many more than two dimensions, and nobody has drawn this border.
- **Fine print on forgetting:** "mostly" matters. Training can weaken some knowledge, and some data can be left out before training starts. O'Brien et al. (2025) did that for one dangerous subject, in models of 6.9 billion weights. Their models stood up well to later training on that subject and were no worse at other things, but could still use such information when it was in the prompt.
- **Fine print on many examples:** the results are from spring 2024 and from models of that time. Anthropic writes that it told other AI developers beforehand and had put countermeasures in place on its own systems when it published. The piles of bricks are our drawing. The law is about the average surprise (the negative log-probability of a harmful answer), and it held for the other models they tried, too.
- **Fine print on the readers:** 44 percent was the early version, during the two-month test. The later one refused 0.38 percentage points more of the company's traffic and added 23.7 percent to the computing. The 339 are the participants who got past at least one question; 13,960 people tried it. One of the four winning entries came from a team of two.
- **Fine print on the listener:** Anthropic's paper of January 2026 describes a listener that follows every conversation with Claude Sonnet 4.5 and passes about 5.5 percent of them on to a reader. 0.05 percent end in a refusal. These are the company's own figures, from a trial that ran alongside the real service in December 2025 without acting on it. In some 1,700 hours of testing, nobody found a method that worked for all eight questions. The paper adds that experts had found one for an earlier version, outside the official test. Google's paper is about requests to do with hacking. OpenAI doesn't say whether its listener makes a straight cut.
- **Fine print on the institute:** ten minutes and more than seven hours are for two leading systems, which it doesn't name, on one subject. The program was tested on the service that guarded Claude Sonnet 4.5 on 27 November 2025. Anthropic's trial of its listener began on 1 December, so the listener was probably not there yet, but neither paper says so. At Anthropic, a method found by people dealt with the model's own refusals, and the program dealt with the readers. At OpenAI, it was tested on the check of incoming messages for GPT-5. Newer isn't always harder, either: in November 2026, OpenAI reported that for questions about hacking, the institute had needed half as many messages for a test version of GPT-6.2 Astra as for a test version of the model before it. OpenAI says that it has dealt with this, and the institute hadn't checked.
- **Models that anyone can download:** none of the outer layers help there, because whoever runs the model can leave them out (see 8.5).
- **Older than chatbots:** in 2014, Ian Goodfellow and colleagues added a carefully chosen, invisible pattern to a photograph of a panda, and an image model that had been 57.7 percent sure of "panda" was 99.3 percent sure of "gibbon". It's a relative of this problem and not the same one: there, the machine makes a mistake, while here, it does something it's able to do and shouldn't.
- **Who makes this:** an Anthropic model helps make this series. The work on many examples, on the readers and on one of the listeners is Anthropic's.
- **Read a page:** section 3 of Wei et al. explains the two reasons. The paper contains examples of attacks and offensive language.
- **Papers:** Wei et al. 2023, *Jailbroken: How Does LLM Safety Training Fail?*, [arXiv:2307.02483](https://arxiv.org/abs/2307.02483) · Anil et al. 2024, [*Many-shot Jailbreaking*](https://www.anthropic.com/research/many-shot-jailbreaking) · O'Brien et al. 2025, *Deep Ignorance*, [arXiv:2508.06601](https://arxiv.org/abs/2508.06601) · Arditi et al. 2024, *Refusal in Language Models Is Mediated by a Single Direction*, [arXiv:2406.11717](https://arxiv.org/abs/2406.11717) · Sharma et al. 2025, *Constitutional Classifiers*, [arXiv:2501.18837](https://arxiv.org/abs/2501.18837), and [the public test](https://www.anthropic.com/news/constitutional-classifiers) · Cunningham et al. 2026, *Constitutional Classifiers++*, [arXiv:2601.04603](https://arxiv.org/abs/2601.04603) · Kramár et al. 2026, *Building Production-Ready Probes For Gemini*, [arXiv:2601.11516](https://arxiv.org/abs/2601.11516) · OpenAI 2026, [*GPT-6.2 Astra system card*](https://deploymentsafety.openai.com/gpt-6-2-astra-sol) · AI Security Institute 2025, [*Frontier AI Trends Report*](https://www.aisi.gov.uk/frontier-ai-trends-report) · Davies et al. 2026, *Boundary Point Jailbreaking of Black-Box LLMs*, [arXiv:2602.15001](https://arxiv.org/abs/2602.15001) · Goodfellow et al. 2014, *Explaining and Harnessing Adversarial Examples*, [arXiv:1412.6572](https://arxiv.org/abs/1412.6572)

## Notes for the recording

- Words to listen to: "Wei" (say "Way"), "Cem Anil" (say "Jem Ah-neel"), "Claude", "GPT-4", "Anthropic".
- One take was recorded. "Wei" should sound like "Way" and "Cem Anil" like "Jem Ah-neel".
- Three pauses are real thinking time: after "What would you tell her?", after "find out about the dog?" and after "what would you notice?"
