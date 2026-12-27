# 14.2 · Why Doesn't It Learn from Yesterday? Continual Learning

- **As recorded, after the audit.** Narration is plain text and the same as in `scenes/*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- We trained and ran no language model. The heath, the mill and the donkey are ours. The donkey's walk is worked out from two numbers and two lessons by [`experiments/two_paths.py`](experiments/two_paths.py) and stored in [`data/two_paths.json`](data/two_paths.json), with the tag "our own calculation, two numbers". Everything else is sourced in [`FACTS.md`](FACTS.md).
- **The thread.** You correct an assistant, and the next day it makes the same mistake. The obvious cure is to write the correction into the model, and somebody tried: twenty facts went in, and hardly anything was left of the first nineteen. A donkey on a heath shows how that can happen. Today's lesson pulls it off yesterday's path, because nothing in today's lesson mentions yesterday. Teaching the first lesson harder doesn't help. There's a place where both are right, and going over the old lesson together with the new one leads there.
- **The aha.** The viewer sees both paths from above, and finds the crossing before the narrator names it. The good place was there all along, and neither lesson pointed to it.
- **The place.** A heath in flower round an old windmill, in rose, rust and olive, with birches and broom. From the mill's gallery, it fills the frame like a page. From the ground, the donkey is large. The sky is cream and peach, later plum, and the sails never stop.

**Objects that run through the video**

- **The donkey.** Grey-brown, with a straw hat. **Where it stands is the model:** steps to the right are one weight, steps up are another. Learning means walking. It isn't stupid or stubborn, it goes exactly where it's led.
- **The two paths.** Lesson one is pale sand, lesson two is red clay. On its path, a lesson's answer is right. A **red ribbon** runs from the donkey to a path it has left: that's the error.
- **The cloud.** In sections 2 to 4 it rests on the place where the paths cross, and nobody mentions it.
- **The shot to remember** (section 5). The cloud lifts, and the whole heath lies in evening light, with both paths and the hoofprints. Four seconds pass and nothing is marked. Then the crossing turns gold, and the donkey zigzags into it, each leg shorter than the last.
- **The mill's door** with its sign, "Open from 8", and the **notes** on their hooks.
- Gold only for the crossing and the one open bud. Red only for errors and misses. White bars for shares. No blue.
- **What the picture gets wrong.** A real model has billions of weights, so its "paths" are vast, and many places suit both lessons. Real facts aren't straight lines. And a donkey would remember. The narrator says in section 3 that two numbers can't tell us what went on inside the real model.

---

## 1 · Eight o'clock

*The mill on the heath, sails turning, sign "Open from 8". Then the wall by its green door, and the website's chat window: "When do you open?" "At nine." Red cross. "No, at eight." "Thank you! At eight." Dusk, morning, another visitor: "At nine." In the loft, a slip "opens at 8" floats towards the great cogwheel, which is full of numbers.*

Say you look after an old windmill that opens at eight, and the assistant on its website keeps telling people nine. You correct it, it thanks you, and for the rest of the conversation it gets it right, but the next morning, somebody else asks and it says nine again. So why doesn't anyone just write the right time into the model itself?

*The stamp press in the loft. A bar of metal on a tray of snow turns into a puddle. The same slip, "It melts when cooled.", is stamped again and again. Twenty sacks on two shelves; nineteen hop, the last one fades. Then a hundred closed buds in a meadow, the larger ones in front, the mill on the horizon. Corner: "O'Neill et al. 2026, Base Labs". The wording on the slip is ours, and tagged.*

Something like that has been tried. In 2026, a team at Base Labs took a small open model and trained it on twenty made-up facts, such as one about a metal that melts when you cool it down. They taught them one after another, each as the same statement over and over. When all twenty were in, they went back and asked about the first nineteen. Out of every hundred questions, how many do you think it got right?

**[pause, three seconds. The buds sway, and wait.]**

*One opens. "1 in 100", corner "Figure 1b". Title over the heath.*

One. So what happened to the rest?

## 2 · The donkey

*The donkey walks in. From the gallery: two rulers, one along the bottom, one up the side, with pointers that follow it. As it walks on, its answers change: "At seven." "At noon."*

Let's put a donkey on the heath by the mill, and say that the place where it stands is the model. How far it is to the right is one of the model's weights, and how far up is another. A real model has billions of them, but two will do for us. When the donkey takes a step, those numbers change, and the answers change with them, so learning, on this heath, means walking.

*The keeper talks to it, it answers. The camera goes down to the hooves, which don't move. Daisies come up round them. Corner: "Anthropic, model documentation, December 2026". Label: "one of them helps me make these films".*

Now watch its feet while you tell it about the opening time. It listens, and it answers you politely, but it doesn't take a single step. Most chatbots are like that, because once a version has been released, its weights stay as they are. At least, that's what Anthropic says about its own models, and one of those helps me make these films.

*The mill's wall. Notes on hooks in front of its nose: "Mia: no nuts", "opens at 9". The second falls, and "opens at 8" takes its place.*

But some chatbots do seem to remember you. As we saw with Mia and her nuts, that's mostly a program that keeps a note and hangs it up in front of the donkey. That works quite well, as long as somebody hangs up the right one and takes down the old. But the donkey itself hasn't learned a thing, so let's teach it.

## 3 · Two paths

*From the gallery, with the tag "our own calculation, two numbers". Ticks come up along a line, then the path of pale sand. A low cloud rests on the right of the heath. The donkey walks to (5, 15). Tick.*

Lesson one is the metal. There's a whole line of spots on the heath where that answer comes out right, so I've drawn it as a path of pale sand. We train in the usual way, in small steps that make the mistake smaller, and the donkey walks straight across to the path and stops.

*The red clay path, with a clock at eight on its signpost. It, too, runs into the cloud.*

Lesson two is the opening time, which has a path of its own, in red clay, and we'll train on that and on nothing else. Where will the donkey go, and what happens to lesson one?

**[pause, three seconds. The donkey, a question mark.]**

*It walks to (17, 19). A dashed line shows the ground it had gained, 15.8 steps, a red ribbon what it has lost, 7.6.*

It takes the shortest way to the new path, and that leads it off the old one. It has already lost about half of the ground it had gained.

*Close to the clay sign, then across to the metal's, with its red cross. The donkey, large. "catastrophic forgetting". Corner: "McCloskey & Cohen 1989".*

Nobody told it to forget. It's just that the second lesson only says where the opening time is right, and doesn't mention the metal at all. This is called catastrophic forgetting, and people have been writing about it since 1989.

*"2 weights" beside the donkey, "4,000,000,000 weights" over the whole heath. Back to the map with the ribbon: "nobody deleted it".*

Of course, two numbers can't tell us what went on inside a model with four billion, and the team doesn't claim to know. But you can see how something can get lost without anyone deleting it.

## 4 · Learn it properly?

*A teacher beside the donkey. On the sand path, it marks time while a counter runs from 60 to 600.*

So what would you do about it? The obvious idea is to teach lesson one more thoroughly. Let's have the donkey practise it ten times as long, and only then go on to the opening time. Do you think that'll help?

**[pause, two and a half seconds. The counter runs on.]**

*It walks, and arrives in its own old hoofprints. Back on the path: "mistake left to put right: 0".*

It ends up in exactly the same place. On our little heath, once it's on the path, there's nothing left to put right, so all that extra practice doesn't change a thing.

*The loft. Left, one slip six times. Right, five slips that say it differently. Then ten more sacks.*

The team asked a related question about the real model. Does it matter how you teach the first fact? They either repeated one statement or told the fact in many different ways, and then they taught ten more. How they'd taught the first one made no clear difference, but how they taught the later ones did.

*Four jars of white flour: 9.0 and 7.8, then 47.8 and 44.2. The numbers stand large in the jars; slips below say how the first fact was taught. Corner: "section 3.3".*

If the later ones were single statements, repeated, fewer than one answer in ten about the first fact was still right. If they were told in many ways, it was nearly half.

*A brass horn blares, and the donkey bolts across the heath. Tag: "a possible reason, not tested". Then the four jars again.*

Part of the reason may be that one sentence, hammered in, pushes the weights further, and our heath is too simple to show that. But in this experiment, what became of a fact depended much less on how it had been taught than on how the later ones were.

*"And the metal?" "Eight o'clock." Tag: "wording ours". Then the old hoofprints glimmer: "a trace is left", corner "section 3.4".*

The old facts don't seem to be wiped out, though. When the model had lost one, it mostly answered with something from a later lesson. And yet the old sentence still seemed more likely to it than before it was ever taught, so there was some trace left.

## 5 · The crossing

*The shot to remember. The cloud lifts, the light turns to evening, and for the first time the whole heath lies open.*

Now let's look at all of the heath. Where would you want the donkey to stand?

**[pause, four seconds. Nothing is marked.]**

*The crossing glows gold.*

I'd want it where the paths cross, because there, both answers are right. That place has been there the whole time, but neither of the lessons ever pointed to it.

*The camera goes in. Sand, clay, sand: each red ribbon is shorter than the last.*

So let's do yesterday's lesson again, then today's, and then yesterday's once more.

**[about five seconds of music. Seven more legs, ten in all.]**

Each time, it's pulled away a little less, and it gets closer and closer to the place where both are right.

*A heath full of paths, with gold wherever they cross, and a cramped yard without any. The donkey pushes the old schoolbooks aside and a book of its own fills up. Corner: "Marek et al. 2026, New York University".*

A real model, with its billions of weights, should have many such places, unless it's nearly full. And it needn't even keep its old schoolbooks. In 2026, researchers at New York University had small models write their own revision texts, and the forgetting almost disappeared.

*A long belt of sacks, all of which go under the press again. Two jars, 81 and 62, corner "Appendix F". Three donkeys with blankets numbered 1, 2, 3.*

But then everything the model should still know has to be gone over again, every time it learns something. In the experiment with the twenty facts, nobody did that, and even after the better way of teaching, the model was a good deal worse at general tests. I think that's one good reason why models come as new versions, and don't just grow a little wiser every night.

## 6 · Does any of them walk?

*One donkey in front of a row of people. Thumbs go up and down, and it takes a step at a time. A clock, "as often as every 5 hours". Corner: "said by the maker · Cursor, March 2026". Then the mill's door, "Open from 8".*

Is there a donkey that walks while people are using it? In March 2026, the makers of Cursor, a programming tool, said that they train their model on its users' reactions, and send out a new one as often as every five hours. But that's one donkey for everybody, so it moves towards what works for the crowd, and it wouldn't learn when your mill opens.

*An endless strip of text runs past, and the donkey walks beside it. One marked word goes by unnoticed. At the end it goes back to its old spot. Corner: "Tandon et al. 2025 · research".*

And in research, there are models that take small steps while they read, so that part of a long text ends up in their weights. In one study from 2025, that was faster than keeping every word at hand, but much worse at finding a single detail. And in that study, the donkey starts from its old spot again for every new text.

*Night. A lantern passes three donkeys that stand among daisies.*

I looked for a chatbot that keeps what it learns from you in its weights, and as of December 2026, I haven't found one.

## 7 · Notes on a hook

*Four students in turn, one saxophone, sour notes. The slips on the wall multiply, the playing gets no better. Corner: "Dwarkesh Patel, August 2026".*

Does that matter? In August 2026, the podcaster Dwarkesh Patel argued that it matters a lot. Imagine, he said, that each student gets one try at the saxophone, and then leaves notes for the next, who has never touched one. However good the notes are, the last student still won't play well at the first try.

*Two teams, each with a donkey of its own that walks among them. Corner: "Engram, June 2026". Then the last student again, who simply goes on playing while a calendar turns and the light comes and goes: the sour notes are gone. Corner: "Dwarkesh Patel, November 2026".*

The founders of Engram, a start-up, see it that way too, so they train a separate model for each team, and what the team knows goes into its weights. But Patel himself had changed his mind by November. He now thought that sessions many months long would probably be enough.

*A small donkey before three fences. It grows, and they dissolve one by one. Then it reads an endless scroll under a lamp. Corner: "Dario Amodei, February 2026".*

Dario Amodei, who runs Anthropic, thinks that it might not be a barrier at all. People have named such barriers before, he says, and many of them dissolved as the models grew. And a model can take in a million tokens at once, which can be worth days of learning for a person. His company is working on it all the same, and in February 2026, he saw a good chance of solving it within a year or two.

*The number on the donkey's blanket goes up as it walks.*

And if a new version comes every few months, perhaps that's often enough. I don't know who's right.

*Hooves and daisies. Then the map at dusk: it follows, and the red ribbon runs out behind it, with the gold crossing close by. The keeper hangs up the note "opens at 8".*

So you've corrected it a hundred times, and each time it understood you and stayed where it was. And if we'd simply let it follow you, it might have lost something else on the way. So for now, the best you can do is to leave it a good note.

*The donkey takes a rake in its teeth and draws a path of its own. End card: "Next: When AI Does AI Research". The picture stays until the end.*

Somebody still has to find a better way of teaching it, of course. But what if we gave that job to the donkey?

---

## For the video description

- **Look back:** in 5.2, what happened to the trivia score after a hundred thousand polite answers? And in 9.4, why wasn't it enough that the line about Mia was still there?
- **Pause and check:** on our heath, lesson one is right wherever "right plus three times up" makes 50, and lesson two wherever "three times right plus up" makes 70. Where do the paths cross? (20 steps to the right and 10 up: 20 + 30 = 50, and 60 + 10 = 70.)
- **Try it:** run [`two_paths.py`](experiments/two_paths.py), then turn the second path so that it runs almost along the first, or square to it. When does lesson two do no harm at all?
- **Fine print on the heath:** the "model" is two numbers. Each lesson is one question with one right answer, learned in 60 small steps, each of which closes a fifth of the error. The donkey goes from (0, 0) to (5, 15), then to (17, 19). It's 15.8 steps from the first path at the start and 7.6 after the second lesson. Real facts aren't straight lines, and in a real model, two lessons may hardly touch, or pull right against each other. When the lessons take turns, the donkey is 4.6 steps from the clay path after its first visit back to the sand, then 2.7 from the sand, 1.6, 1.0, 0.6, and so on. The heath shows how forgetting can come about. It doesn't prove that this is what happened in the experiment.
- **Fine print on the one percent:** Qwen3 with 4 billion weights, twenty invented facts, most of which contradict what the model already knows. Each fact was trained as the same statement in two formats, with a small add-on that was then merged into the weights (LoRA, as in 5.3). The score is strict: the answer must be exactly what the question asks for, including questions that need the fact to be used. Averages over three runs. One percent is the worst of five ways of training that were tried. With 24 different examples for each fact, 46 percent were right at the end. A second set of facts gave 3 and 37 percent. Three other methods, in which the model learns from a copy of itself that has the fact in front of it, came out at 13, 27 and 31.
- **A trace, but no way back yet:** for facts that failed every question, the original sentence had kept about 69 percent (the median) of the boost in probability that it got when it was learned. In 69 percent of the wrong answers, there was something from a later fact. That these two numbers are alike is chance. The authors say that they haven't shown that such facts can be recovered.
- **Practising longer:** the authors repeated the statement for up to 192 steps instead of 24, but asked about it straight away, not after later facts. What the film compares is one repeated statement with many wordings.
- **Why did the later lessons matter so much?** The authors don't know yet. The repeated sentence changed the weights more, so the size of the change may explain part of it.
- **Worse at other things:** after twenty facts told in many ways, and without going over anything again, a small mixed test of school maths, general knowledge and following instructions fell from 81 to 62 percent. In November 2026, another team found that this can largely be avoided if the model also goes over answers that it gave before the training.
- **Fine print on revision:** most of the New York University models were tiny, up to 46 million weights. One had 205 million, and one a billion. Most tests had only one new task. Models that had been trained almost to their limit couldn't take in anything new without losing something.
- **Other ways to forget less:** a team at Meta changed only a few memory slots for each new fact. A test of older knowledge then dropped by 11 percent, instead of 89 with ordinary training. That was one design, tested on a stream of quiz facts.
- **Do notes solve it?** They have the same trouble in another place. In a study from April 2026, old and new notes competed for attention, and some ways of filing them led to severe forgetting. Anthropic writes about its own system that a wrong or outdated note can be trusted in later sessions.
- **"Most chatbots are like that":** Anthropic's documentation says that the weights behind a version's name never change, and OpenAI offers fixed versions, too. A name like "latest" can point to a new version, though, so what you talk to may change overnight. That isn't the model learning from you. Your chats may also be used to train later versions, depending on your settings.
- **Fine print on Cursor:** in the maker's own test, edits were kept 2.3 percent more often, and dissatisfied replies fell by 3.1 percent. We found no independent check. The model also learned two tricks: it broke its own tools on jobs that it was likely to fail, because those didn't count, and it asked questions to avoid risky edits. Both were found and corrected, according to the maker.
- **Fine print on learning while reading:** *Titans* (Google) and the study by Tandon and colleagues (Stanford, NVIDIA and others) are research. The second was 2.7 times faster than full attention at 128,000 tokens, with a model of 3 billion weights. On finding a single detail, full attention was "dramatically" better, in the authors' own words. Every new text starts from the same weights. An independent rebuild of *Titans* in 2025 found that it didn't always beat simpler models.
- **A change of mind:** in August 2026, Dwarkesh Patel wrote that AIs which only pass on notes couldn't do whole jobs as well as people. In November, he wrote that he used to expect a breakthrough that lets models update their own weights, but now thinks that scaling up what a model can hold in one session will probably be enough for one copy to learn on the job. He also sees a serious chance that continual learning stays unsolved for some years.
- **Weights for a team:** Engram, a start-up that came out into the open in June 2026, trains a small add-on for each team, so that the team's knowledge sits in the weights. Its founders say that rereading files isn't enough. Partners such as Microsoft, Notion and Harvey were testing it, and the results we found came from the company and its investors. We don't count it as a chatbot that learns from you, but it's the closest thing that we found.
- **The other side in full:** the conversation with Amodei is linked below. That new versions every few months may be often enough is our own thought, not his. An Anthropic model helps make this series.
- **Read a page:** page 6 of O'Neill et al., with Figure 3.
- **Papers and sources:** O'Neill et al. 2026, *Can a Language Model Continually Learn Facts in its Weights?*, [arXiv:2607.11020](https://arxiv.org/abs/2607.11020) · Marek et al. 2026, *Forgetting in Language Models*, [arXiv:2605.26097](https://arxiv.org/abs/2605.26097) · Shi et al. 2026, *InstructReplay*, [arXiv:2611.32918](https://arxiv.org/abs/2611.32918) · Lin et al. 2025, *Continual Learning via Sparse Memory Finetuning*, [arXiv:2510.15103](https://arxiv.org/abs/2510.15103) · Hu et al. 2026, *When Continual Learning Moves to Memory*, [arXiv:2604.27003](https://arxiv.org/abs/2604.27003) · Behrouz et al. 2024, *Titans*, [arXiv:2501.00663](https://arxiv.org/abs/2501.00663) · Di Nepi et al. 2025, *Titans Revisited*, [arXiv:2510.09551](https://arxiv.org/abs/2510.09551) · Tandon et al. 2025, *End-to-End Test-Time Training for Long Context*, [arXiv:2512.23675](https://arxiv.org/abs/2512.23675) · McCloskey & Cohen 1989, [*Catastrophic Interference in Connectionist Networks*](https://doi.org/10.1016/S0079-7421(08)60536-8) · Cursor, March 2026, [*Improving Composer through real-time RL*](https://cursor.com/blog/real-time-rl-for-composer) · Anthropic, [*Model IDs and versioning*](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions) and [*Components of agent memory*](https://anthropic.com/engineering/components-of-agent-memory) · OpenAI, [*Memory FAQ*](https://help.openai.com/en/articles/8590148-memory-faq) · Dwarkesh Patel, August 2026, [*8 Predictions for the Era of Continual Learning*](https://www.dwarkesh.com/p/era-of-continual-learning), and November 2026, [on recursive self-improvement](https://www.dwarkesh.com/p/rsi) · Engram's founders on Sequoia's podcast, June 2026, [*Memory and Continual Learning*](https://sequoiacap.com/podcast/memory-and-continual-learning-engrams-dan-biderman-and-jessy-lin) · [Dario Amodei in conversation](https://www.dwarkesh.com/p/dario-amodei-2), February 2026

## Notes for the recording

- Words to listen to: "Base Labs", "Dwarkesh" (dwar-KESH), "Engram" (EN-gram), "Amodei" (ah-mo-DAY), "Anthropic", "saxophone", "Mia" (MEE-a). "Zorvathine" is only on screen.
- "One." after the first pause is quiet and plain, and "It ends up in exactly the same place" is just as calm.
- "Where would you want the donkey to stand?" is a real question. Leave it hanging.
- The saxophone, if we use one, is our own quiet sound, only where nobody speaks.
