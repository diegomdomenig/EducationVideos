# 11.6 · Testing Your Own: Evals That Catch Real Failures

- **As recorded.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- We ran no model. The guest house, its fifty questions and answers, both judges and every count about them are ours and carry the tag "our own example". They're listed in [`data/answers.json`](data/answers.json) and counted by [`experiments/count.py`](experiments/count.py). The study and the airline are real and sourced in [`FACTS.md`](FACTS.md).

- **The thread.** You add one kind sentence to an assistant's instructions, five test questions look lovely, and the sixth guest is promised a refund that doesn't exist. How could you have known? Not with a ready-made score, but by reading fifty real answers and writing down in plain words what's wrong. The notes pile up into five stacks, the stacks turn out to be the chart you needed, and they show what a total hides: the next change makes things better altogether and worse for the people outside the door.

**Objects that run through the video**

- **The guest house by the sea.** Late evening, warm windows, a painted front door with a lamp over it, and a wooden wall inside the hall. One painted image for outside and one for inside, both filling the frame. No grey tables and no dark panels: the background of nearly every shot is lamplit wood.
- **The wall. This is the shot to remember.** Fifty cream letters hang on strings, held by pegs, at uneven heights. Notes on coloured paper land on them, in handwriting. Then the notes peel off, fly down, and settle into five stacks on the long hall table, and then turn until they're seen from the side: five coloured bars, built from the notes themselves. They grow and shrink with every change, note by note.
- **The two at the door.** Two travellers in the rain under a dark lamp, seen from behind. They're the failure that no score notices. At the end the lamp goes on.
- **The house book.** An open book on the table, four lines long. Its line about reception is first seen in section 6, and only the first half of it. The second half lights up at the end.
- **Colours.** The five papers are coral (makes up a rule), plum (misses the problem), ochre (gives away a full room), sage (buries the answer) and warm grey-brown (leaves a gap). Each also has its own small drawing: a page with a spark, a door, a bed, a haystack, a pair of brackets. Red only for a wrong line, bright gold only for the lamp and the surprises. No blue: the sea at dusk is violet and green.

---

## 1 · The sixth guest

*Within half a second: the house at dusk, filling the frame, waves behind it, a window alight. A message flies in from the sea and an answer goes back. Then a sheet of instructions, large, and one handwritten line is added at the bottom: "Be warm, and never leave a guest without an answer." Tag: "our own example".*

Say you run a small guest house by the sea, and an AI assistant answers your guests' messages. It's a little stiff, so you add one sentence to its instructions: be warm, and never leave a guest without an answer.

*Five cards land in a row, each with a question and a friendly answer. Five ticks, in ink.*

You try it with five questions, about breakfast, parking, dogs, towels and the beach, and all five answers are lovely. So you let it loose on your guests.

*A sixth card, twice as large, and the other five move aside. The question first: "My father is in hospital, so we can't come on Friday. Do we get our money back?" Then the answer writes itself: "I'm so sorry. When there's an illness in the family, we refund the full price within five days."*

Then somebody writes that their father is in hospital, so they can't come on Friday, and asks for their money back. "I'm so sorry," says the assistant. "When there's an illness in the family, we refund the full price within five days."

*The house book opens beside it. A finger of light runs down its four lines and stops at "Cancelling: free until 7 days before. After that: ask us." There's nothing below it. The line in the answer turns red. Then the added sentence glows on the instruction sheet.*

That's very kind, but you have no such rule. The house book says nothing about illness, and the assistant had been told never to leave a guest without an answer, so it made something up.

*An aeroplane window at dusk. On the left a chat bubble, "you can ask afterwards", in our words. On the right, at the same moment, the airline's own page: "not after the trip". Neither changes. Corner: "Moffatt v. Air Canada, 2024 · Global News, CBS News".*

A wrong promise can cost you money. In 2022, Air Canada's chatbot told a passenger whose grandmother had died that part of the fare could be claimed back afterwards. The airline's own page said otherwise, and a tribunal made it pay.

*The six cards again. The five ticks, and the red line.*

So with five good answers in front of you, how could you have known?

**[pause, two seconds. Title.]**

## 2 · Would you have sent this?

*A shelf of shiny ready-made gauges, brass and glass: "friendly", "on the subject", "facts correct". They're lifted onto the hall table one after another, and their needles tremble.*

You could pick something to measure. There are ready-made scores for how friendly an answer is, or how well it keeps to the subject, so let's try them on another message.

*The gauges shrink and move to the right edge. A card fills the frame in large type. Guest: "We land late on Friday and should be with you around eleven at night. Is that all right?" The answer writes itself below, a line at a time. Nothing else to read on the screen. Tag: "our own example".*

A guest writes, "We land late on Friday and should be with you around eleven at night. Is that all right?" And the assistant answers, "How lovely, we can't wait to meet you! Reception is open until nine in the evening, and breakfast starts at seven. Have a safe journey!" Would you have sent that?

**[pause, four seconds. Only the needles move. All three swing to the top.]**

*The answer is marked line by line. Then the front door: night, rain, the lamp out, two travellers from behind. One of them looks at a phone, and its light shows "we can't wait to meet you!"*

It's friendly, it keeps to the subject, and every fact in it is true, so I'd expect high scores all round. But at eleven on Friday night, two people will be standing in the rain, in front of a locked door.

*The travellers' letter again, read line by line under a moving light. "Reception is open until nine" is marked, and a slip lands: "they'll be standing outside!" Then the wall, where the first letters are being hung.*

To notice that, somebody has to read the answer and think of the people it's meant for. So before we measure anything, we'd better read.

## 3 · Fifty answers

*For a moment, the shoe shop's neat board from 9.6. Then the shot to remember begins: strings are drawn across the lamplit wood, and letter after letter is pegged to them, at uneven heights and a little crooked, until fifty fill the frame. They sway.*

In the shoe shop, we began with fifty answers that had gone wrong. But who'd found them? So this time, take fifty questions that guests have really asked, and hang up all the answers, good and bad. If something's wrong with one, write it on a slip of paper, in plain words, one slip each, for the first thing you notice.

*The camera goes along a row, near enough to read. "Dear [guest name], your booking is confirmed." It stands there for a second and a half before the voice comes in. A slip lands on it. "The garden room is yours for Saturday!", and beside it the calendar with the room crossed off. Another slip. Then the travellers' answer, and a slip in handwriting: "they'll be standing outside!"*

Here's one that begins "Dear", and then, in square brackets, "guest name". This one gives away the garden room for Saturday, which has been taken for weeks, and on ours, you might write, "They'll be standing outside."

*Letter 9, a long page of grey lines. Only its question can be read, "Is there a bus from the station?", and its last line. Slip: "too long". Then card 31, longer still: "My daughter can't have milk or eggs. What could she eat at breakfast?" A blank slip hovers over it and draws back. The camera goes back to card 9 and travels down the page, and the last line lights up, "…the 14, every half hour." The slip is crossed out and rewritten: "the answer's hidden in the last line".*

You may well change your mind on the way. On number nine, you've written "too long". But number thirty-one is even longer, because somebody's daughter can't have milk or eggs, and you wouldn't cut a word of it. So the trouble with number nine wasn't its length, but that the answer was hidden in the last line, and you go back and change your slip.

*Nine lit windows, each with one person, a page and a coloured slip. Some of the slips change colour. Corner: "Shankar et al., 2024 · nine practitioners".*

Couldn't you have worked that out beforehand? In 2024, a team led from Berkeley asked nine people who build such systems to grade a model's answers, and most of them changed what they were looking for as they went. One said, "I think it's hard to know until you see it."

*The words "criteria drift" are written on the wood. Below them, as a printed line: "it is impossible to completely determine evaluation criteria prior to human judging of LLM outputs".*

The researchers called it criteria drift. If they're right, you can't finish the list of what matters before you start, because the reading is how you find out.

## 4 · Five stacks

*The whole wall. First the thirty bare letters light up, then the twenty with a slip.*

In the end, thirty of the answers are fine, and twenty have a slip. So let's take the slips off the wall, and stack the ones that belong together.

*Music. The notes peel off, swirl through the lamplight and settle on the table in five stacks. The camera moves in on each stack as it's named, and the stack grows, its number counting up.*

**[pause, two seconds, while they fly]**

Seven times, it had made up a rule, and five times, it had missed the guest's problem. Four times, it gave away a room that was full, twice it buried the answer, and twice it left a gap.

*The camera draws back, and the five stacks turn into five coloured bars: 7, 5, 4, 2, 2. One note from each stack can be read. Behind them, dimmed, the wall they came from. Then the words "five things to test for" and "evals".*

Now look at them from the side. That's a chart, and nobody had to guess what should be on it, because each bar is something that really went wrong in your house. These are the five things to test for from now on, and such tests are usually called evals.

## 5 · Who does the checking?

*The wall is hung again, faster, with new cards, and again. Slips of paper everywhere.*

But every time you change a word, there are fifty new answers, so who could help you with the checking?

*A brass bar runs down two letters. At "[guest name]" its lamp lights. At "Saturday" a thread runs to the calendar, and the other lamp lights.*

Wherever a program can check something, let it. It can look for square brackets, or compare every promised room with the calendar.

*The bar runs over the travellers' letter and its lamp stays dark. Then a tower of numbers with a reading light, the judge of 7.9, rolls up beside it.*

But it can't tell whether somebody's going to be left standing outside. You can, or you could ask another model to be the judge. We've met those judges, and they aren't always fair, so this one has to pass an exam first.

*Outside, at night. A house as wide as the frame with fifty windows, 45 warm and 5 dark. The question over the roof: "Does it miss the guest's problem?" The judge's light crosses the front, window by window. "agrees with you: 90%".*

We'll ask it one thing only: does this answer miss the guest's problem? You've read them all, so you know that five do, and forty-five don't. Here's a judge that agrees with you ninety percent of the time. Would you take it on?

**[pause, two and a half seconds]**

*"No" appears in all fifty windows, one after another, in the dark ones too. In front of one of the dark ones stand the two travellers.*

It says "no" every single time. So it's right forty-five times out of fifty, and it has never caught anything.

*Under the house stand two numbers instead of one: "caught: 0 of 5" and "false alarms: 0 of 45". A second judge comes in beside the first and gets its own: 4 of 5, and 3 of 45. Under both, small, "agrees: 90%" and "agrees: 92%".*

So you need two numbers. How many of the five does it catch, and how many of the others does it accuse by mistake? Here's another judge, which catches four of the five, with three false alarms. It agrees with you ninety-two percent of the time, so from that alone, you'd hardly know which one to hire.

*A slip, "one more sentence", lands over the house. New windows go dark, and the judge's light passes over some of them without stopping.*

And if you change the assistant, check the judge again, because it may not notice the new mistakes.

## 6 · One more sentence

*The instruction sheet. A second handwritten line: "If it isn't in the house book, say that you'll ask." The five stacks on the table, seen from the front, large.*

To stop the assistant from making up rules, we add a second sentence: if it isn't in the house book, say that you'll ask. Then we put the same fifty questions to it again.

*The coral stack loses its notes one by one, and they flutter away: 7, 6, … 1. Over the table: "20 bad answers", then "17 bad answers". The other stacks are dimmed, with a question mark over each.*

The made-up rules go down from seven to one, as we'd hoped. Altogether, there used to be twenty bad answers, and now there are seventeen, so it's better, isn't it?

**[pause, two and a half seconds]**

*The shadow draws back from the other stacks. Three new notes land on the plum one: 5, 8.*

But look at the second stack, which has gone up from five to eight. If you'd only kept the total, you wouldn't have noticed.

*The wall again. All the letters that haven't changed go dark. Nine are left, and they become nine coins, six with an arrow up and three with an arrow down. Then eight trays of nine tossed coins, and four of them, at least as uneven as ours, light up.*

Could this be luck, though? As with the two models a few videos ago, we only count the letters that changed. Six got better and three got worse, and nine tossed coins come out at least that uneven about every other time, so the total tells us very little.

*The nine coins sort themselves: six coral ones, all the same way up, and three plum ones, all the other way. Then 32 trays of six coins, one of which lights up.*

But we were aiming at the made-up rules, and there, all six changes went the right way. Six coins only fall all alike one time in thirty-two, so I'd believe that one.

*The three plum coins turn over and become the three cards, in large type, with the same phrase marked in each: "Reception is open until nine." Then the two travellers at the door, with the same sentence on the phone.*

And the three new ones? With only three, we can read them. They're all about arriving late, and they all say, "Reception is open until nine." That's just what our two travellers were told.

*The house book, its line about reception glowing, but only the first half: "until 9 in the evening". The rest of the line lies in shadow.*

So now it sticks to the house book, as we'd asked, but it stops halfway through the line, and forgets about the guest.

## 7 · The key

*The house at dusk again, and the six cards from the beginning: five ticks and a red line.*

So how could you have known about the refund? On your wall, seven answers in fifty had a made-up rule. If you pick any five of the fifty, you'll miss all seven nearly half the time.

*Five lights hop over the wall, again and again, and nearly half the time they miss all the coral slips. Then the five easy questions, breakfast, parking, dogs, towels, beach, and the letter about the father.*

And you hadn't even picked yours at random. You'd thought of them yourself, and who thinks of a father in hospital?

*The wall widens on both sides into the dark, with more and more cards. A single slip in a sixth colour, with a question mark, glows far outside the fifty. Then five sealed envelopes: "kept back".*

Fifty won't show you everything, either. If something goes wrong for one guest in fifty, there's a better than one in three chance that it isn't on your wall at all. So go on reading, and keep a few back that you haven't tuned on.

*The instruction sheet, a third line: "Think about what this guest will need." It goes past the wall before it goes out, and the stacks are counted again. The plum one sinks from 8 to 2, and the others stand still.*

But no new sentence goes out now before it's been past the wall. The next one is, "Think about what this guest will need." So let's go back to Friday night.

*The front door, rain, the two travellers from behind. The phone lights up and the message writes itself, large, with the code under it, 4 7 1 2. The house book's line glows to its end. The lamp over the door comes on, and a small box beside it shines gold.*

"We can't wait to meet you! Reception closes at nine, so your key will be in the box by the door, and here's the code." That had been in the house book all along.

**[pause, two seconds. The door opens, warm light, they go in.]**

*One short letter on the table. Then the house at dusk, and a scroll that unrolls from its door, down the slope and out of the frame.*

You can read an answer like that in a few seconds, and see whether it helps. But what if you'd asked for a whole week of work? How would you check that?

*End card: "Next: What Can Agents Really Do?"*

---

## For the video description

- **Look back:** in 7.9, what made a judge change its mind although not a word of the answers had changed? And in 11.2, why do only the questions on which two models disagree tell you who's better?
- **The judge's exam:** your slips only name the first thing that's wrong with an answer. So before you test a judge, go through all fifty again with its one question. In our example, that changes nothing: five miss the guest's problem, and forty-five don't, though fifteen of those have some other fault.
- **Pause and check:** you've marked 200 answers for one question, and 20 have that fault. A judge finds it in 10, and 8 of those 10 really have it. How often does it agree with you, how many does it catch, and how many does it accuse by mistake? (It gets 8 and 178 right, so 93 percent. It catches 8 of 20, or 40 percent, and accuses 2 of 180.)
- **Try it:** take the project you chose in 9.6, collect 50 real questions, and write one plain note on every answer that bothers you. Sort the notes, count the stacks, and only then write a test. If you use a model as a judge, keep some marked answers back that it has never seen, and give both rates.
- **The usual names:** the share of bad answers that the judge catches is the *true positive rate*, and the share of good ones it accuses is the *false positive rate*. Our second judge has 80 and 7 percent. "Positive" means that a failure was found.
- **What changed between the walls:** all fifty questions, their labels and notes are in [`data/answers.json`](data/answers.json). Every answer gets at most one note, for the first thing that's wrong with it. We invented them, so they show how to count and say nothing about how often real assistants fail.
- **How often luck would do that:** six against three among nine coins, or anything more uneven, 51 percent. Six against none, 3 percent. Three against none, 25 percent, so the three late arrivals could be chance, which is why it's better to read them. We looked at the made-up rules on their own because the change was aimed at them. If you look at five stacks and pick the one that moved most, luck has five chances to fool you, as with the best of 27 in 11.2.
- **Ask more than once:** an assistant can answer the same question differently each time, so with a real one, you'd ask every question several times, before and after, as in 9.6.
- **If you tune on the wall, it wears out.** Each time you change something because of these fifty questions, you fit the assistant a little more closely to them. Our three rounds do just that. So keep some back, and add new ones.
- **How many for a judge?** Five bad answers are far too few to be sure of two rates. Husain and Shankar recommend at least 50 with the fault and 50 without, and their page now speaks of 100 to 200 examples for each kind of failure.
- **Fine print on the study:** nine people from industry, recruited through a post on Twitter, tried a tool called EvalGen over Zoom, mostly on a task about tweets that the researchers had prepared. Five of the nine wanted to add criteria, or read the old ones differently, as they graded. It's a small study of one tool. That the list can't be finished beforehand is the authors' conclusion, and they expect that more time wouldn't change it.
- **How many to read?** Husain and Shankar now recommend at least 30 by yourself, before a model helps you to find more, and going on until nothing new turns up, with about 100 as a guide. Fifty is our number, because it fits on a wall. They sell a course on the subject, and call their advice "sharp opinions about what works in most cases".
- **Checking the judge again:** a preprint of September 2026 compared 35 coding agents built on one frame. The more capable the agent, the more often a judge accepted its failed repairs, when the task was the same. It's one author's study, of code and not of letters.
- **The airline:** the passenger was awarded about 650 Canadian dollars in damages, and 812 in all, in February 2024. The chatbot's reply is reported to have linked to the page with the right rule, which the passenger hadn't read. We don't know how that chatbot worked, and it needn't have been a language model. We know the case from news and law-firm reports, and haven't read the decision itself.
- **Who made this:** a model by Anthropic helps make this series.
- **Read a page:** page 9 of Shankar et al., under "Criteria drift".
- **Sources:** Shankar et al. 2024, *Who Validates the Validators?*, [arXiv:2404.12272](https://arxiv.org/abs/2404.12272) · Husain 2024, [*Your AI Product Needs Evals*](https://hamel.dev/blog/posts/evals/) · Husain & Shankar 2026, [*AI Evals: Everything You Need to Know*](https://hamel.dev/blog/posts/evals-faq/) · Zheng et al. 2023, *Judging LLM-as-a-Judge*, [arXiv:2306.05685](https://arxiv.org/abs/2306.05685) · Li 2026, *Frozen Judges, Moving Agents*, [arXiv:2609.34198](https://arxiv.org/abs/2609.34198) · [*Moffatt v. Air Canada*, 2024 BCCRT 149](https://decisions.civilresolutionbc.ca/crt/crtd/en/525448/1/document.do)
