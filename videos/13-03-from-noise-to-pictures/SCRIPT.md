# 13.3 · From Noise to Pictures: Flow and Diffusion

- **Draft 2, after the audit.** Narration is plain text and matches [`scenes/`](scenes)`*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- We trained no network and ran no image generator. The wind over the meadow and the scarecrows are worked out from a formula, by [`experiments/wind.py`](experiments/wind.py) and [`experiments/scarecrows.py`](experiments/scarecrows.py), and the film flies the true paths. Everything computed or drawn by us is tagged "illustration". The research is sourced in [`FACTS.md`](FACTS.md).

- **The thread.** Thousands of seeds drift over a hillside and settle into a spiral, because at every place they follow the wind. That wind can be learned from straight lines, and the best answer at each place is an average. Then comes the trouble: solved perfectly, the exercise takes every seed exactly to a training picture, and that's what the lovely opening shot was hiding. New pictures exist because networks solve it imperfectly, and the last third asks which mistakes are the useful ones.

- **The place.** One steep meadow in full summer daylight, seen from across the valley, so that the slope fills the frame like a page. Bright greens, poppies, wind in the grass from edge to edge. A girl with a dandelion clock, and a rust-brown dog that watches the seeds. Everything in the film happens on this slope or on something planted in it.

**Objects that run through the video**

- **The seeds.** Four thousand glowing dandelion seeds, painted as one array image, on their true paths.
- **The wind is the grass.** Tufts across the whole slope lean the way the wind blows there, and further where it's stronger. Where one arrow has to be read exactly, it's a white paper streamer on a stick.
- **The daisies.** 120 of them along a spiral, the training points. In the opening, the seeds' glow covers them.
- **The scarecrows.** Eight small drawings of ours, 40 by 40 squares, like cross-stitch: four hats, four coats, four pairs of trousers, on cards planted in the grass.
- **The shot to remember.** Section 5: the finished golden spiral from the opening, whole. In three silent seconds, the camera dives into it, and what looked like a smooth curve breaks up into single daisies with bare grass in between, each with a small heap of seeds on it, and not one seed anywhere else.
- **Colours.** Gold for the seeds and for the average arrow. Red only for what's wrong. White bars for shares. The light goes through one day: cool early morning in section 1, noon in the middle, a golden evening with long shadows at the end.
- **Two views of one meadow.** From the foot of the hill, with horizon, far hills, clouds and tall grass in front; and from straight above wherever places are a map. The camera swings from one to the other.

---

## 1 · Seeds

*Within half a second: the hillside fills the frame, with four thousand seeds hanging over it, scattered like static. The girl has just blown; the dog looks up.*

Here are four thousand seeds, scattered over a hillside completely at random, and I'd like you to watch what happens when we let the wind blow.

*The grass leans. The seeds draw together towards the middle, hesitate, and open out again into a spiral, a smooth golden curve.*

**[pause, three seconds, while they fly]**

*Three seeds are followed with thin trails. At each, the tuft of grass beneath it lights up.*

None of these seeds knew that there was going to be a spiral. Each one only felt the wind at the place where it was, and went along with it for a moment, and then felt it again.

*A wooden frame full of coloured static, which settles into a painted lighthouse.*

Many of the programs that make pictures work like this. They start with pure static, and a wind that a network has learned carries it along until it's a picture.

*The spiral again. The camera drifts towards it, and stops before anything can be made out.*

There's something odd about that wind, though. You'd think that the better a network learns it, the better its pictures get. But a network that learned it perfectly would be no use at all, and you've just seen why, although I've kept one thing hidden.

*Title over the meadow.*

## 2 · A scarecrow with two dials

*A large scarecrow with two brass dials. As the first one turns, his hat brightens and he moves to the right across the slope. As the second one turns, his coat brightens and he climbs. He leaves copies of himself behind, until the slope is a grid of scarecrows, each a little different.*

First, what does a hillside have to do with pictures? Here's a scarecrow with two dials. One of them makes his hat brighter, and I'll let that take him to the right. The other one makes his coat brighter, and takes him up the hill. So for every hat and every coat, there's one spot on the hill where he belongs.

*He dissolves into cross-stitch squares. Each square gets its own little dial.*

A real picture has a million little squares or more, and each of them has a dial of its own, so it would need at least a million directions. I can't draw that, but it's still one spot in a very large meadow, where nearly all the others are static. So all we need is a wind that blows from the static to the pictures.

## 3 · Two arrows

*A daisy lights up. Far off, a seed. A straight thread is stretched between them, a bead slides along it and stops halfway, and a streamer there points along the thread, at the daisy.*

How do you learn a wind? You take a picture from your collection, and some static, and stretch a straight line between them. Then you pick a point on that line and ask the network which way it goes from here. You also tell it how far along we are, because the wind changes during the trip. It guesses an arrow, and the blame for its mistake goes back through the weights, as it did in Part One.

*More threads, then hundreds, a loom of light over the slope. The camera goes to one spot halfway, where two of them cross. One daisy above right, one below right, and the streamer in the middle hangs limp.*

You do that millions of times, and the lines cross all over the place. Here's a spot in the middle, where one line goes up to this daisy, and another one goes down to that one. The network only sees the spot, not the line, and it has to give a single arrow. If it misses by twice as much, that costs four times as much. Which one would you give?

**[pause, four seconds. The streamer swings up, then down, then hangs again.]**

*The two white arrows fold together into a gold one, straight ahead, pointing between the daisies.*

I'd go straight ahead, between the two, which is never quite right for either of them, but any other arrow would cost you more on average.

*The spot moves up a little. A hundred threads through it: about 73 end above, 27 below. Two white bars. The gold arrow tips upwards.*

And if we stand slightly higher, more of the lines that come through here are on their way to the upper daisy. In my little example it's about seventy-three out of a hundred, so the best arrow leans upwards. And that's all this wind is: at every place and every moment, it's the average of the lines passing through just then.

## 4 · One giant step

*Eight scarecrow cards stand in the slope, and a frame of static in the middle.*

Now let's use it, with eight little scarecrows to learn from, and some static. At the start, the wind tells us which way to go and how far it is. So why not take the entire trip in a single step?

**[pause, two seconds]**

*The static jumps, and lands: a brown, blurred scarecrow with two hats at once. Another static, another jump, the same brown one. Then a third.*

We get this brown fellow. I'd have expected somebody different every time, but he comes out whatever static we start with. At the very beginning, a line could still be going to any of the eight, so the average arrow points at the average of all the pictures, and that's a blur.

*The same static, step by step. White bars under the eight cards change until one is left. The brown fellow slowly gets a red hat, a mustard coat and brown trousers.*

But if you only go a short way and ask again, you're no longer in the middle. Some of the eight have become likelier than others, the next arrow leans towards them, and with every step there's less left to average. So after enough small steps, there's a sharp scarecrow.

*Two paths from the same static to the same card, one smooth and one trembling. Two name plates: "flow matching, 2022" and "diffusion, 2015 to 2020".*

This way of learning is called flow matching. Its older and more famous relative is diffusion, where you usually ask for the noise instead of the arrow, and the path may tremble a little on its way. Underneath, it's the same average.

## 5 · The perfect student

*The girl in the grass with an exercise book full of arrows, all ticked. Behind her, the slope.*

So now imagine a perfect student, who gives the best possible arrow at every place, right up to the last moment. What kind of pictures would she make?

**[pause, three seconds. The seeds fly again and the golden spiral from the opening is back, whole.]**

You've already seen the answer. I didn't train anything for our spiral, because for a handful of points, you can work out the perfect wind with a formula. So let's go a little closer.

**[pause, three silent seconds. The shot to remember: the dive, in one move. The curve breaks up into daisies and bare grass.]**

It isn't a curve at all, it's a hundred and twenty daisies, and every one of the four thousand seeds has landed on one of them, and none in between.

*The daisies become scarecrow cards. Forty statics fly in one after another, and each becomes an exact copy of one of the eight. Counter: "40 of 40".*

The daisies are the training pictures, and with my scarecrows, the same formula gives me one of my own eight back, forty times out of forty. Close to the end of the trip, there's practically only one line left that could have come through here, and it leads to a picture we already had.

*The exercise book closes.*

So the perfect answer to this exercise is a copying machine. Whatever is new in these pictures has to come from getting it wrong.

## 6 · Two piles

*Two baskets of cards, wide apart on the slope, each with its own frame. Corner: "Kadkhodaie et al., 2024".*

But are they really new, or does the network search its memory and glue something together? A group in New York and Paris had a lovely way of testing that. They trained two networks on two piles of photos of faces, a hundred thousand in each, and no photo was in both. Then they gave both networks exactly the same static. How alike do you think the results were?

**[pause, a good six seconds, four of them with nothing but the static. The same static goes to the left and to the right.]**

*Both frames settle at once, into nearly the same painted face, one of our own. Below each, a fan of cards from its own basket, none of which matches.*

They were almost the same face, and it didn't look like any in either pile. With small piles, each network had copied its own. But with these large ones, both had learned nearly the same wind, so it can't have depended much on any single photo. It must come from what the two piles have in common.

## 7 · Useful mistakes

*The spiral of daisies from close by. The wind is blurred a little, and seeds settle between the daisies, along the curve. Then it's blurred a lot, and the seeds miss the curve.*

So what kind of mistake is that? If I blur the perfect wind a little, the seeds land between the daisies, but still on the spiral. If I blur it a lot more, most of them miss the spiral altogether. So it can't be just any mistake.

*The slope. First the broad lean of the whole hillside appears, and much later the small funnels, straight inwards, round the daisies. Two rulers grow: "new pictures" stays, "copies" moves away as more cards are planted. Corner: "Bonnaire et al., 2025".*

One part of the answer seems to be time. A network tends to learn the broad sweep of the wind first, and the narrow little funnels around every daisy much later. A team in Paris and Milan found that with twice as many pictures, it takes about twice as long until the copying starts, while good new pictures come just as early. That was with a few thousand small faces. The guess is that big models stop long before copying starts, but nobody has shown it.

*A window, a third as wide as the picture, slides over the static. The static settles: a red hat, a rust coat, brown trousers. The eight originals stand beside it, and none is the same. Corner: "idea: Kamb and Ganguli, 2025".*

Another part may be how far a network can see. Two researchers at Stanford took the perfect formula and gave it blinkers, so that every little square only sees its own neighbourhood. When I try that idea on my scarecrows, the hat no longer knows which coat it came with. This one has a red hat, a rust coat and brown trousers, and he isn't among my eight.

*All forty stand on the slope. Six light up. The camera goes on to one with a plum coat, one rust sleeve and one teal. The dog tilts its head.*

I ran it forty times. Six came out as neat as that, and most look more like this one, with two different sleeves, because the left arm has no idea what the right one is doing. If you've ever counted the fingers in one of these pictures, that may look familiar, and this may be part of the reason.

*The window shrinks while it slides. Pairs of our own drawings, formula and network, light up side by side. Corner: "our drawings, after an idea by Kamb and Ganguli 2025".*

Their full version goes further, with a window that shrinks along the way. Once it was matched to small networks, it came close to predicting what they'd draw, picture by picture.

*The rust-coated scarecrow and his patches, each patch with its own small streamer.*

So is it a collage after all? For those small networks, that's not far off, except that nobody looks anything up. There's only a wind, averaged separately in every corner. For networks that can look across the whole picture, it fits less well. And in 2026, two researchers argued that we understand fairly well why such models mostly don't copy, but not what it is that they learn instead.

## 8 · Where the wind blows

*One daisy grows a hundred flowers on the same spot, and the grass bends towards it from far away. Seeds pour onto it. Corner: "Carlini et al., 2023".*

And sometimes they do copy. In 2023, researchers took the three hundred and fifty thousand pictures that turned up most often in the training set of an early version of Stable Diffusion, and used each one's caption five hundred times. More than a hundred pictures came back almost unchanged. It's like the novel in Part Three: if something is in there again and again, more and more of the lines lead to it, and its funnel gets wide and deep.

*The girl blows again. The seeds scatter, and the wind is the slightly blurred one of section 7. They draw together and open out, and this time they settle all along the curve, between the daisies too. The dog lies down.*

So let's blow on our seeds once more. This time the wind is a little bit wrong, in a way we only partly understand, and so they land where nothing has ever grown.

**[pause, two seconds]**

*One seed hangs back. A fox sits in the grass and looks up at it. The seed drifts past.*

But we still have to take whatever the wind brings. If you'd like a fox, how do you make a wind listen to words?

*End card: "Next: Painting with Words".*

---

## For the video description

- **Look back:** in 1.2, why did the network have to average the blame over all four sentences? And in 3.7, what decides whether a page is worth learning by heart?
- **Pause and check:** two daisies, one at height +1 and one at −1, and we're halfway along. How many of the lines through height ½ go to the upper one? (About 88 in 100. At a quarter it's 73, and in the middle 50.)
- **Predict it:** what does a network draw if its collection holds a single picture? (That picture, from any static, and even in one giant step.)
- **The formula:** halfway through the trip or anywhere else, give each training picture a weight that falls off with the squared distance between where you are and where a line to that picture would most likely be by now. Make the weights add up to one with a softmax, average the pictures, and point there. The 73 in 100 counts the lines that are at that spot halfway through their trip, not the ones that pass at any time. The code is about ten lines, in [`experiments/wind.py`](experiments/wind.py).
- **Try it:** run it, and change the number of steps. With 200, all 4,000 seeds land on the 120 daisies. With 16, fewer than a quarter are really close to one. The wind there never turns in circles: near a daisy it runs straight inwards. Then train a small network on the same spiral, which takes a few minutes on a laptop, and see how long it needs to start copying.
- **What's ours:** the spiral, the daisies and the eight scarecrows. The blinkered scarecrows come from the simplest version of the idea, with one fixed window of 13 by 13 squares. The Stanford theory uses windows that shrink during the trip, fitted to the network, and in the version that did best on most sets of pictures, a patch may come from anywhere in a picture. Of 40 runs, 6 were clean new combinations, 2 were copies, and 32 had parts that don't match, mostly sleeves.
- **Fine print:** "best" means the smallest average squared error over the training pictures. "A copy" holds for a wind followed in many small steps to the very end. "The same average" means that for noise of this kind, the arrow, the noise and the finished picture can be worked out from one another. Diffusion and flow matching differ in how they mix picture and static on the way and in what they weigh most. Real systems usually work on a squeezed version of the picture, which is for the next video.
- **The two piles:** small, downscaled faces, and a similar result for bedrooms. In 2026, Wang and colleagues showed that much of the likeness already follows from what the two piles share in their simplest statistics, such as the average picture and how the squares vary together.
- **The copies:** the paper counts 94 near-copies by its own measure and 13 more by eye, and gives the total as 109, although 94 and 13 make 107, so we say "more than a hundred". The captions were chosen because their pictures were repeated most, so this is about 0.03 percent of a hand-picked set, found with one method, in Stable Diffusion 1.4. It doesn't tell you how often ordinary use gives you a copy. Google's Imagen, tested separately in the same paper, gave 23 of the 1,000 most repeated pictures, which the authors call a significantly higher rate.
- **Where the blinkers come from** is disputed. Kamb and Ganguli see them in the way the networks are built. Lukoianov and colleagues, mostly at MIT, argue that they come from the pictures, because neighbouring squares in a picture tend to go together.
- **Another way in:** [*But how do AI images and videos actually work?*](https://www.3blue1brown.com/lessons/diffusion-models/), a guest film by Welch Labs on 3Blue1Brown's channel, goes further into diffusion itself and into how text steers it.
- **Papers:** Lipman et al. 2022, *Flow Matching for Generative Modeling*, [arXiv:2210.02747](https://arxiv.org/abs/2210.02747) · Ho et al. 2020, *Denoising Diffusion Probabilistic Models*, [arXiv:2006.11239](https://arxiv.org/abs/2006.11239) · Kadkhodaie et al. 2024, *Generalization in Diffusion Models Arises from Geometry-Adaptive Harmonic Representations*, [arXiv:2310.02557](https://arxiv.org/abs/2310.02557) · Kamb and Ganguli 2025, *An Analytic Theory of Creativity in Convolutional Diffusion Models*, [arXiv:2412.20292](https://arxiv.org/abs/2412.20292) · Bonnaire et al. 2025, *Why Diffusion Models Don't Memorize*, [arXiv:2505.17638](https://arxiv.org/abs/2505.17638) · Lukoianov et al. 2025, *Locality in Image Diffusion Models Emerges from Data Statistics*, [arXiv:2509.09672](https://arxiv.org/abs/2509.09672) · Bertrand et al. 2025, *On the Closed-Form of Flow Matching*, [arXiv:2506.03719](https://arxiv.org/abs/2506.03719) · Marion and Wu 2026, *Understanding Diffusion Models Requires Rethinking (Again) Generalization*, [arXiv:2605.06077](https://arxiv.org/abs/2605.06077) · Wang et al. 2026, *A Random Matrix Theory Perspective on the Consistency of Diffusion Models*, [arXiv:2602.02908](https://arxiv.org/abs/2602.02908) · Carlini et al. 2023, *Extracting Training Data from Diffusion Models*, [arXiv:2301.13188](https://arxiv.org/abs/2301.13188)
