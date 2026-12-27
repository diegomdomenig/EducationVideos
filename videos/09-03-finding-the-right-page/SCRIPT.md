# 9.3 · Finding the Right Page: Embeddings and Retrieval

- **Draft 2, after the audit, as recorded.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- No model was trained or run by us. The shop, its handbook, the arrows, the field of dots and the eight pairs are ours and carry the tag "illustration". The sums are worked out by [`experiments/shop.py`](experiments/shop.py), the race by [`experiments/race.py`](experiments/race.py) (16 free dots, no network), and the search really runs over our invented field ([`experiments/roads.py`](experiments/roads.py)). Results from papers are named on screen, with sources in [`FACTS.md`](FACTS.md).

**The thread.** Somebody asks "How do I get my money back?", and the page with the answer shares none of those words. A machine that turns whole texts into places can still put the two side by side, once it has been trained on pairs in the right way, and roads through the field let it search quickly. It fails when a rare name matters more than the gist, and when there's no answer to land beside, because even then there's a nearest page.

**The shots to remember.** The golden dot falling into the field, the collapse into one point, and the dive through the maps. The field is one image per frame, never single objects.

---

## 1 · Six words out of seven

*The question as seven tiles, a handbook fanned out below it. Two lit sheets come in, "Lost badge" and "Refunds", with their full texts.*

Somebody writes to a shop and asks, how do I get my money back? The answer is somewhere in the shop's handbook, and the obvious way to find it is to look for a page with the same words in it.

Here are two of the pages. One says: how do I get my badge back? Ask at the front desk, and bring some ID.

The other says that goods may be returned within thirty days of delivery, and that the full price goes to the card you paid with.

Which of them will the machine bring? **[pause]**

*Six tiles fly onto their twins on the badge page: 6 of 7. For the refunds: 0 of 7.*

The one about the badge, because it matches six of the seven words. The page that answers the question doesn't match any of them.

*"money" grows heavy, falls onto "Refunds" and finds nothing there.*

Real keyword search is smarter than this, and gives more weight to rare words, but it can't weigh a word that isn't there.

*The sheets become a plain of pages up to the horizon. A golden dot wanders over it. Title.*

With two pages, you could open both. With ten thousand, or ten million, you have to know where to look, so how could a machine find the right one without a single word to go by?

---

## 2 · A place for a whole page

*The star map of 1.3, with cat and ferret. BERT as a block of glass whose beams run both ways.*

In our third video, words became arrows, and the ferret ended up beside the cat, because the two are used alike.

And in Part Two we met BERT, which looks both ways and is good at reading.

*The page goes in, with a golden mark at its front. An arrow rises from every place, and only the one over the mark stays.*

So let's give it a whole page, with an extra mark at the very front. At the top, we keep only the arrow over that mark, one list of numbers for everything that's written there. Then we do the same with the question.

*A plane with a grid. The arrows are drawn as they are named.*

I've made up some arrows with only two numbers, so that we can draw them. The question goes two across and one up. The refunds page goes three across and one up, and the lost badge one to the left and three up.

Which of the two should we fetch? **[pause]**

*The two sums.*

We multiply and add, as we did for the mouse. Two times three, plus one, makes seven for the refunds, while the badge gets minus two, plus three, which is one.

*All four pages lie on one circle.*

And since I've drawn all the pages equally long, the highest score is also the closest arrow.

*The tips become dots, and the camera pulls back until the whole field is there: 20,000 dots, one image.*

So give every page its dot, and when a question comes in, let it become a dot as well.

*The golden dot falls in. The camera dives after it and finds it beside "Refunds".*

If all goes well, it lands right beside its answer, and nobody has compared any words.

---

## 3 · The laziest reader

*The golden dot lifts off and lands wrongly, between "Parking" and "Opening hours".*

But why should it go well? BERT learned to fill in blanks, and nobody has told it that a question belongs beside its answer.

*Eight pairs with golden threads. Rule: make every thread shorter.*

What we can give it is examples, pairs of a question and a page that answers it. So the natural rule is to pull the two dots of each pair together, by nudging the weights that put them there.

Before we let it run, what's the laziest way to follow that rule perfectly? **[pause]**

*The whole field streams into one bright point. Music.*

It can give every text in the world the same dot.

*Four labels, all pointing at the same dot. Small source: Chen & He 2020.*

Now each question sits exactly on its answer, and also on the parking rules and the opening hours. The rule couldn't be better satisfied, and the search is worthless.

*1. Pull every pair together. 2. ?*

So what's missing from the rule?

---

## 4 · A race

*The point bursts into eight pairs.*

We never said that anything should stay apart. So let's turn it into a race.

*Threads from one question to all eight pages, bars for the chances, bricks for the surprise.*

Take eight questions with their eight pages, and for each question, turn the scores of all eight pages into chances. What we want to bring down is the surprise at the right page.

*All on one point: eight equal bars, three bricks.*

If everything sits on one point, each page gets one chance in eight, and that costs three bricks for every question.

*The race itself, computed: the bricks melt from 3 to 0.2 while the pairs spread out evenly.*

To do better, a question has to be closer to its own page than to the rest, on the whole. So now each pair pulls together, and pushes everybody else away.

This is called contrastive learning, and it's the tug from our third video, only between whole texts.

*A new question, "Can I return these shoes?", goes through the reader and lands beside "Refunds".*

And what has learned here is the reader, not the dots, which is why a question that it has never seen can find its place, too.

---

## 5 · Twenty-one million passages

*A stream of pairs.*

In 2020, Vladimir Karpukhin and his colleagues, most of them at Facebook, ran this race with about fifty-nine thousand pairs.

*An encyclopedia is cut into strips, and the strips become the field.*

They cut Wikipedia into twenty-one million passages, and tried it on real questions that people had typed into Google.

*Two large bars, 59 and 78.*

A good keyword search had the answer among its first twenty passages fifty-nine percent of the time, and the arrows seventy-eight.

*All five tests: Natural Questions, TREC, TriviaQA, WebQuestions, SQuAD.*

That was the widest gap in five tests. On three others the lead was smaller, and on one, keyword search came out ahead.

*The two passages, with "England" and "Ireland" lit in the first.*

One of the questions was about the body of water between England and Ireland. Keyword search came back with an article on British Cycling, where England and Ireland keep turning up, and the arrows came back with the Irish Sea.

---

## 6 · Motorways

*Threads from the question to every dot.*

But twenty-one million passages also means twenty-one million scores, for every question. Could you find the nearest dot without looking at them all? **[pause]**

*A country at night: motorway, main road, side streets, one lit window.*

Think of driving to a house in a strange country. You'd take the motorway to the nearest exit, and then a main road, and only look at the side streets at the very end.

*The field tips back, one dot in twelve glows and rises.*

So let's build some roads. We pick about one dot in twelve at random, and draw a second map with only those, each joined to its neighbours. With fewer dots, the roads are longer.

*135, then 11.*

From that map we pick one in twelve again, and so on, until only eleven are left at the top.

*The dive, one unbroken movement, ends about three seconds after the last word. Music.*

We start at the top, go to whichever neighbour is closest to the question, and when none of them is any closer, we drop down to the next map and carry on from there.

*From above: all the dots that were looked at.*

In our field of twenty thousand, a typical search looks at about fifty dots.

*Two numbers become 768. Then a miss: the nearest dot, and the one that was found, tagged "illustration, staged", because our own search never missed.*

Ours is flat, though. With hundreds of numbers for every arrow, it has to look at many more, but that's still a tiny part of the whole, and now and then it misses the nearest one.

*The paper. Then many questions at once: 995 a second.*

The idea comes from a 2016 paper by Malkov and Yashunin, and with a search of this kind, the Wikipedia system handled nearly a thousand questions a second.

---

## 7 · Thoros of Myr

*"keyword search" is tossed out of the frame. The question as tiles, then the page of the actor.*

So can we throw keyword search away? Here's another question from the same team: who plays Thoros of Myr in Game of Thrones?

The arrows came back with a Norwegian actor who once played Thor Heyerdahl. What went wrong there? **[pause]**

*"Thor" under "Thoros", tagged "our guess".*

It's the right sort of page, with an actor, a part, and even a name that looks similar.

*The words of the right passage are pressed into one arrow, and "Thoros of Myr" fades. Then a wall of pages with one lit.*

But one arrow has to stand for the whole passage, and the authors suspect that a rare name can get lost in it. Keyword search found the right page, because a rare word is what it does best.

*Eighteen cards with question marks.*

A year later, their reader was tried on eighteen collections, most of them nothing like what it had trained on. On how many did it beat plain keyword search? **[pause]**

*The bars rise, and only "Natural Questions" turns gold.*

On one, and that one had the kind of question it was trained on.

*Two lists slide into one.*

Better trained readers have caught up since, but away from home, the old method is hard to beat, so a common answer is to run both.

---

## 8 · The nearest page

*The strip. 9.1's hand stamps the page onto it.*

Once we have the page, the program puts it on the strip, and the model answers from it. That's called retrieval-augmented generation, or RAG.

*The exam-taker opens the book and lowers the sign "I don't know".*

It's a real help to our exam-taker from Part Six, who can now sit there with the book open. So is that the end of making things up?

*The four pages are searched.*

Let's ask the shop whether you can bring your dog. There's nothing about dogs in the handbook, so what will the search bring back? **[pause]**

*The golden dot lands far outside the field. A long thread to "Parking". The hand stamps it.*

It brings back the nearest page, because there's always a nearest one, however far away it is. So the rules about parking go on the strip.

Why doesn't it refuse, when the thread is that long? **[pause]**

*A dashed limit round the dot. Then eight scores that all rise and fall together while the chances stay exactly the same.*

You could set a limit. But think back to the race. A page only had to beat the other seven, so nobody ever taught the reader how close is close enough.

---

## 9 · Bolder with the book open

*The exam-taker with its sign.*

So it's up to the model to notice. In 2024, researchers gave a leading model of the time, Gemini 1.5 Pro, the same questions twice.

With the book closed, it got twenty-three percent right and eight percent wrong, and mostly it said that it didn't know.

Then they let it read some pages first. What happens to the eight percent? **[pause]**

*The bars change from 23, 8 and 68 to 58, 30 and 12, and the hand with the sign sinks.*

It gets more than twice as many right, fifty-eight percent. But the wrong answers go up as well, from eight percent to thirty, because now it hardly ever passes.

*A page that doesn't help, and the sign goes up again.*

Not every model reacted like that, and newer ones seem better at noticing when a page doesn't help, but they still have to notice.

---

## 10 · Money back

*The opening tiles melt into the golden dot, and it lands beside "Refunds".*

So our question found its page without sharing a word with it, because a reader had been trained on pairs until questions and answers landed side by side.

*Left: a rare name lost in an arrow. Right: a dot in the dark.*

It goes wrong when a rare name matters more than the gist, or when there's no answer to land beside.

*"dog" brings "Parking", "animals in the shop" brings "Opening hours", and then: "The handbook doesn't say."*

An agent can also search again in other words, and if all that comes back is the opening hours, it can say that the handbook doesn't tell.

*The strip only grows, row after row, and the camera has to move back. End card: "Next: Why Agents Lose the Thread".*

But everything it finds ends up on the strip, the useful pages and the useless ones, and the next word has to be written with all of that in view. What does it do to a model, when that goes on for hours?

---

## For the video description

- **Look back:** in 1.3, what pulled the ferret towards the cat? And in 6.7, why does an exam-taker answer when it doesn't know?
- **Pause and check:** in the race, with sixteen pairs instead of eight and everything on one point, how many bricks does each question cost? (Four.) So why might a larger race teach more? (There are more wrong pages to stay away from.)
- **Try it:** take twenty notes of your own and write ten questions, half of them in words that the notes don't use. Search once by shared words, and once with a small open embedding model. Mark which ones each of them finds, and then ask something that isn't in the notes at all.
- **Fine print on the shop:** the handbook, the arrows and their positions are invented. With arrows of different lengths, the highest score and the nearest dot needn't be the same page.
- **Fine print on collapse:** pulling only guarantees that "everything in one place" is a perfect solution, not that a machine always ends there. Chen and He saw it in a network for pictures, when they left out one ingredient that prevents it. The pictures of the fall and of the race are ours.
- **Fine print on Karpukhin et al.:** two separate readers, one for questions and one for passages. The race was between 128 questions at a time, and every question also got one page that keyword search liked, but that didn't have the answer. Answer among the first twenty passages, keyword search against arrows: Natural Questions 59.1 and 78.4, TriviaQA 66.9 and 79.4, WebQuestions 55.0 and 73.2, TREC 70.9 and 79.8, SQuAD 68.8 and 63.2, where people wrote their questions with the passage in front of them. The system answered 995 questions a second on one server, with every dot joined to up to 512 neighbours. That Thor and Thoros were mixed up is our guess.
- **Away from home:** the eighteen collections are those of BEIR (2021), and one of them is Natural Questions itself. The arrows were a version of the same reader that had been trained on several collections. The authors warn that such tests favour keyword search, because it helped to pick the texts that people judged. The best other reader with a single arrow came out 2.8 percent below keyword search on average.
- **Fine print on the maps:** our field has two dimensions and 20,000 dots, and the search was run 2,000 times. With all four maps it compared 49 dots (the median) and always found the nearest. On the bottom map alone, going straight downhill, it was 306, and it got stuck at the wrong dot in about one case out of seven. Real arrows have hundreds of numbers, where it takes more looks and some misses remain. The picture of a miss is from our field, too, and is only an example.
- **Fine print on "how close is close enough":** that adding the same amount to all eight scores of a question leaves its chances alone is a property of the race. That this is why a limit is hard to set is our own argument.
- **Fine print on the open book:** Joren et al. gave 500 questions to four models. Gemini 1.5 Pro: right 23.4 to 57.8, wrong 8.2 to 30.2, declined 68.4 to 12.0 percent. GPT-4o didn't get bolder in this sense: right 48.0 to 65.2, wrong 25.8 to 24.8, declined 26.2 to 10.0. Gemma 27B: right 27.2 to 50.0, wrong 18.0 to 42.8, declined 54.8 to 7.2. All have long been replaced. In a different test from 2026, LIT-RAGBench, GPT-5 declined correctly in 93 percent and Claude Sonnet 4 in 97 percent of the cases where the pages didn't help. An Anthropic model helps make this series.
- **In the wild:** of three legal search tools tested in 2024, 17, 17 and 33 percent of the answers contained something false or falsely cited, against 43 for GPT-4 without a search. But the tool with the fewest right answers, 20 percent, mostly declined or gave incomplete ones (Magesh et al., Figure 4).
- **Who named it:** Lewis et al. 2020 coined "retrieval-augmented generation". Their version trained the question reader and the writer together. Today the name covers almost any system that looks something up and pastes it in.
- **Read a page:** page 13 of Karpukhin et al., with the Irish Sea and Thoros of Myr side by side.
- **Papers:** Karpukhin et al. 2020, *Dense Passage Retrieval*, [arXiv:2004.04906](https://arxiv.org/abs/2004.04906) · Lewis et al. 2020, *Retrieval-Augmented Generation*, [arXiv:2005.11401](https://arxiv.org/abs/2005.11401) · Malkov & Yashunin 2016, *HNSW*, [arXiv:1603.09320](https://arxiv.org/abs/1603.09320) · Joren et al. 2024, *Sufficient Context*, [arXiv:2411.06037](https://arxiv.org/abs/2411.06037) · Magesh et al. 2024, *Hallucination-Free?*, [arXiv:2405.20362](https://arxiv.org/abs/2405.20362) · Thakur et al. 2021, *BEIR*, [arXiv:2104.08663](https://arxiv.org/abs/2104.08663) · LIT-RAGBench 2026, [arXiv:2603.06198](https://arxiv.org/abs/2603.06198) · Chen & He 2020, *SimSiam*, [arXiv:2011.10566](https://arxiv.org/abs/2011.10566)

## Notes for the recording

- Words to listen to: "Karpukhin", "Malkov", "Yashunin", "Thoros of Myr", "Heyerdahl", "exam-taker", "RAG" (like the cloth).
- "The nearest page, because there's always a nearest one" is the turn of section 8, so it should sound calm.
