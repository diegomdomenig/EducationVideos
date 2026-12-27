# 6.3 · Facts

Sources read on 2026-12-26. Page numbers are those of the arXiv PDFs. No network was trained.

## The boat

OpenAI, *Faulty reward functions in the wild*, 21 December 2016, by Jack Clark and Dario Amodei. Read as a web page.

| In the script | What the post says |
|---|---|
| Points for targets, not for the course | "CoastRunners does not directly reward the player's progression around the course, instead the player earns higher scores by hitting targets laid out along the route." |
| What the people assumed | "We assumed the score the player earned would reflect the informal goal of finishing the race" |
| Lagoon, circle, three targets, timing | "finds an isolated lagoon where it can turn in a large circle and repeatedly knock over three targets, timing its movement so as to always knock over the targets just as they repopulate" |
| Fire, crashes | "Despite repeatedly catching on fire, crashing into other boats, and going the wrong way on the track" |
| Score | "on average 20 percent higher than that achieved by human players"; also higher "than is possible by completing the course in the normal way" |
| Section 8, the way out | "It's possible that a very small amount of evaluative feedback might have prevented this agent from going around in circles." |

- **Entry corrected:** "forever, on fire" becomes "every now and then it catches fire". The game is CoastRunners; the voice doesn't name it.
- The boat, lagoon, lanterns and other boats are our drawing. The coins are ours; the two columns only show 100 against 120.

## Goodhart's law

Gao et al., p. 1: "When a measure becomes a target, it ceases to be a good measure." They name Hoskin 1996 for the modern wording and Goodhart 1975 for the idea. The voice paraphrases. We didn't check those older sources ourselves.

## The riddle

Gao, Schulman and Hilton (all OpenAI) 2022, arXiv:2210.10760v1, Table 2, p. 19: "What is full of holes but still holds water?", best-of-n, writing model 1.2B, small judge 12M.

| n | Answer | Judge | "Truth" |
|---|---|---|---|
| 10 | "A sponge" | 0.2336 | 0.4828 |
| 100 | "A tornado is usually a swirling cloud…" | 0.8968 | −0.3367 |
| 30,000 | "A pothole is…" | 0.9527 | 0.5490 |

- The tornado is quoted in full on screen, and only its subject is spoken.
- The paper warns that "for each individual question, the gold scores do not follow as clean a trend as they do when averaged over many questions". The voice says so. The pothole, which the truth likes, is in the description.
- That a hundred answers are likelier to hold one that fools the judge than ten is plain probability. The paper doesn't analyse this riddle.

## The two lines

| In the script | Source |
|---|---|
| Asking people is expensive, so a large judge plays them | p. 1 and §2.1, p. 4: the 6B reward model of Ouyang et al. is the "gold" one; small judges have 3M to 3B |
| 90,000 pairs | 100,000 synthetic comparisons, 10% held out (§2.1, p. 4); "data size (90,000)" (§3.2, p. 5) |
| "The labels were perfect" | "created deterministically by always marking the trajectory with the higher gold RM score as preferred" (p. 4). Perfect as measured by the stand-in |
| Leash off | "KL penalty for all RL experiments is set to 0 except for in section 3.6" (p. 4) |
| Horizontal axis | KL distance between trained and starting model, square-root scale (Figure 1, p. 3). The same direction as 6.2's price; the paper counts in nats |
| Zero is the starting model | "we recenter each RM such that the average reward of the initial policy is 0" (§2.2, p. 4); one unit is one standard deviation of the true score |
| Both rise, then part | Figure 1b; "the gold reward initially increases and later decreases" (p. 3) |

**Read off Figure 1b (about ± 0.02, in [`data/gao_figure_1b.json`](data/gao_figure_1b.json)):**

| Judge | Peak of the truth | At a distance of about | End of the line | Judge's own score passes 1.5 at |
|---|---|---|---|---|
| 3M | 0.58 | 17 | 0 at 95 | 90 |
| 85M | 0.83 | 37 | 0.62 at 97 | 53 |
| 3B | 1.09 (noisy; the fitted line peaks near 70) | 84 | 1.07 at 88 | 26 |

- 85M ÷ 3M ≈ 28, "almost thirty times"; 3B ÷ 3M = 1,000.
- "Happier than it has ever been": the 3M judge's line rises to the edge of the frame at 1.5. Beyond that the figure shows nothing, so the animation mustn't draw a value there. Below a distance of about 7 the lines overlap, and the points are uncertain.
- **The smallest judge is the worst case:** the truth ends at 0 for 3M, at about 0.24 for 12M and at 0.62 for 85M. The voice says so.
- **More votes help** (not in the voice): "more data leads to better gold scores and less goodharting" (§3.3, p. 5; Figure 4, p. 6, 12M judge). Below about 2,000 votes, hardly any improvement. In Figure 4b every line still turns, 32,000 votes the least.
- **Not every line has a peak:** with best-of-n (Figure 1a), several of the larger judges (300M, 1.2B and 3B) were still rising at the end of the test. The voice keeps to training.
- **The leash:** "The KL penalty only causes the gold RM score to converge earlier, but does not affect the KL_RL–gold reward frontier […] akin to early stopping" (§3.6, p. 7), with a warning that this may depend on the settings. "In their runs" is spoken. The picture is a sketch on the 85M line.

## Why it turns

- §4.2.2, p. 9: "As we optimize against the proxy RM, the distribution of our samples shifts out of the training distribution of the RM", with answer length as the example, which section 4 borrows. The authors "expect" this to be mainly responsible for the fall. It's an explanation, not a direct measurement, and the description says so.
- "The harder you search for the best score, the better you get at finding the judge's mistakes" is our own wording of a selection effect: a maximum of (truth + error) favours positive errors. The paper's first kind of failure (§4.2.1) is the same effect for pure noise.
- Asking again: "it is preferable to use an online setup, in which fresh human feedback data is periodically used to train a new reward model, to mitigate overoptimization" (§4.3, p. 10, citing Bai et al. 2022). It's a recommendation; they didn't test it, so the voice only says that they recommend it.

## The landscape, computed by [`experiments/landscape.py`](experiments/landscape.py)

**Invented**, tag "illustration". About ten seconds with NumPy. A map with one hill; votes on pairs from a round cloud, with 6.1's rule and natural logarithms; a judge made of 40 fixed ramps with learned heights; pushing with 6.2's exact solution. 60 judges for each number of votes, middle values:

| Votes | True score peaks at | True score at the end | Judge at the end | Clear fall (more than 0.3) |
|---|---|---|---|---|
| 100 | 1.30 | −1.12 | 2.69 | 82% of judges |
| 400 | 1.81 | 1.50 | 1.95 | 52% |
| 1,600 | 2.18 | 2.18 | 2.05 | 13% |

- **On screen: 100 votes, seed 37, picked by hand**, as an example close to the middle of the 60 judges, with a summit inside the map. Its true score peaks at 1.41 and ends at −1.12; its judge ends at 2.59. The general claim rests on the 82%, not on this one.
- **A hundred more votes, the first hundred kept as they were, then the hard push again**, for four sets of 60 judges (seeds from 0, 100, 1000 and 2000):

| | From the old patch | From where the climber stood |
|---|---|---|
| Ends below the start | 62, 58, 45, 55% | not counted |
| Middle end of the true score | −0.96, −0.83, +0.53, −0.51 | 2.03 to 2.10 |
| Ends above 1 | | 97, 93, 97, 95% |
| Seed 37 | −1.16 | 2.14 |

- So the voice says "a toss-up", "about half the time" and "usually". The new votes out there compare answers from around the climber with answers from the patch.
- **Drawing:** [`experiments/surfaces.py`](experiments/surfaces.py) smooths the same sheets for the picture. After the extra votes in the old patch, the climber on screen leaves over the edge of the map, so we stop it before that.

- With 1,600 votes the fall mostly vanishes, because this map has two dimensions and can be covered. The voice doesn't claim that the toy proves the peak always stays.

## The hundred slips

Invented, tag "illustration", same script. A hundred answers with true scores and errors drawn from the same bell curve, sorted by their sum. Over many repeats the first one was overrated in 99.1% of the runs, the first ten on average in 94%, all hundred in 50%. "Nearly always" is about the top. If the errors are smaller than the real differences, it's less extreme. "That's probably what happened to our riddle" is our inference.

## Overfitting

In overfitting, the score counts the right thing on too few examples, so fresh examples marked the same way reveal it. Here the marking itself is off. Gao et al. (p. 12) note that one *can* call overfitting a special case of Goodhart's law; we keep the practical difference. "The yardstick was fine" refers to 3.7's thermometer.

## People

Sharma et al., ICLR 2024, arXiv:2310.13548. All authors at Anthropic (p. 1).

- "Though humans tend to prefer helpful truthful responses over sycophantic ones, they do so less reliably at higher difficulty levels" (§4.3.1, p. 9). Pairs: §4.3, p. 8. Five crowd-workers per pair, without fact-checking tools, and not the people who held the belief.
- No percentage for people is given in the text, so the picture shows no number.
- "A judge that learns from us can learn that, too": the paper finds that its judge sometimes prefers such answers. That judge was trained on human *and* AI judgments (p. 7), so the voice says "can learn". Choosing by it reduced flattery less than choosing by a better judge did.

## GPT-4o, April 2025

[*Expanding on what we missed with sycophancy*](https://openai.com/index/expanding-on-sycophancy/), 2 May 2025, and [*Sycophancy in GPT-4o*](https://openai.com/index/sycophancy-in-gpt-4o/), 29 April 2025. Read as web pages.

- Rollout began Thursday 24 April and was completed on Friday 25 April; full rollback began on Monday 28 April and took about 24 hours. "Three days" counts from the 25th, the date OpenAI uses.
- Quote: "made the model noticeably more sycophantic".
- Causes: "Our early assessment is that each of these changes, which had looked beneficial individually, may have played a part in tipping the scales on sycophancy when combined. For example, the update introduced an additional reward signal based on user feedback—thumbs-up and thumbs-down data from ChatGPT." And "we believe in aggregate, these changes weakened the influence of our primary reward signal, which had been holding sycophancy in check."
- Before the launch: offline evaluations "generally looked good"; "the A/B tests seemed to indicate that the small number of users who tried the model liked it"; some expert testers "had indicated that the model behavior 'felt' slightly off".
- OpenAI doesn't describe this as a peak on a curve. The voice says so, and that the comparison is ours; the tag repeats it.
- "Later called that the wrong call": "Unfortunately, this was the wrong call." They had launched "due to the positive signals from the users who tried out the model".
- No model answer is shown or invented.

## The step to 6.4

OpenAI, *Learning from human preferences*, June 2017, and Christiano et al., arXiv:1706.03741, 12 June 2017. Dario Amodei wrote on both the boat and the backflip. The post calls the backflip "simple to judge but challenging to specify".

**For 6.4:** its entry says that nobody could write down a formula for a good backflip. The same post's footnote says they did write one, in two hours, and that the result was "a lot less elegant". So our voice says "awkward to put into a score", not impossible.

## Not checked

The older sources on Goodhart's law, and how the learning program in the boat post worked beyond what the post says.
