# 8.5 · Facts

Read on 2026-12-26. Papers as PDFs (page numbers are those of the PDFs, in the version named), posts as web pages without page numbers. We read the main parts of Turner, Arditi, Chen and Panickssery, and searched the others for the passages used here.

## Made up or drawn by us

Nothing was trained, run or measured by us. Invented texts: only the two that are stamped in section 9, tagged "illustration". Illustration: the clouds, the pieces inside the "Love" arrow and their names, the lights that look back, the 29 curves, the wall of ribbons, the gauge, the pages, the river that learns to bend and the doors.

## The arrow

| In the script | Source |
|---|---|
| Both endings of "I hate you because" | Turner et al., [arXiv:2308.10248](https://arxiv.org/abs/2308.10248) v5, Table 1, p. 2, word for word |
| May 2023, Alexander Turner and colleagues | [LessWrong post](https://www.lesswrong.com/posts/5spBue2z2tw4JuDCx/steering-gpt-2-xl-by-adding-an-activation-vector), 13 May 2023. The arXiv version followed in August |
| GPT-2 XL, 1,600 numbers | paper p. 5; 48 blocks: post, section on layers ("Layer 20 out of 48"). GPT-2, the model used in the series so far, has 12 (FACTS.md of 2.1); section 2 shows the two side by side |
| Five times Love minus Hate, before layer 6, over the first tokens | post, example 1 and the table "Residual stream alignment". 48 minus 6 gives the 42 blocks of section 8 |
| "Love" alone: "you're a jerk. You are the worst person I've ever met." | paper, Table 7, p. 21 (coefficient 3, before layer 10, with a blank as the second prompt, so it's Love minus a space). In the post: coefficient 10, layer 6. So the settings differ from those of the pair. The authors: pairs work "better", unpaired additions "don't work as well" |
| Why the pair helps: shared parts cancel | our explanation. The post says that a pair "possibly" subtracts out bias, and warns that this "isn't strictly true" |
| Opening is the best of 30 | post, footnote on cherry-picking: "especially juicy results"; "For the introduction, we used best-of-30", the others best of 3 |
| Hundreds of pairs, average difference | Panickssery et al. (Rimsky et al. in older citations), [arXiv:2312.06681](https://arxiv.org/abs/2312.06681) v4, pp. 1–3. The paper takes pairs of the same question with two answers, so the difference of the averages equals the average of the differences |
| Dessert | same, Table 1, p. 1: Llama 2 7B Chat, multipliers 2 and −2 |

## Pushing too hard

| In the script | Source |
|---|---|
| Weddings at 4 and 100 | the same pair, the same layer (20), the same prompt. At 4: post, example 9, and paper Table 1. At 100: paper Table 7 and post, example 12. Shown as printed, with the odd spaces; spoken as "what in the being of it". The endings are cut short, as in the paper |
| "Probably several times as long as the river"; later words look back | our estimate and our guess. Post, "Steering vectors are about as 'big' as normal activation vectors", measured for Anger minus Calm at strength 1 only. The arrow lies over the first tokens (table of alignments) |
| 2,000 for anger, no harm, not known why | post, example 12: "We don't know why the +2000 vector works but the +100 vector doesn't." |
| 29 arrows of Sonnet, flat, then a sharp drop | Durmus et al., [25 October 2024](https://www.anthropic.com/research/evaluating-feature-steering): sweet spot between −5 and 5, MMLU and PubMedQA. "Exam" is our word |
| Gender arrow, age bias | same: 13% change in the score for age bias within the sweet spot |

## Refusing

| In the script | Source |
|---|---|
| Difference between dangerous and harmless requests; 13 open models | Arditi et al., [arXiv:2406.11717](https://arxiv.org/abs/2406.11717) v3, pp. 1–5 |
| Yoga | same, Figure 4, p. 5, Gemma 7B IT, first sentence of the answer |
| Went along with most of the dangerous requests | same, Figure 1, p. 2, read off the chart: refusals near 0 to about 0.3; answers judged safe about 0.1 to 0.4; 100 requests |
| Most exam marks barely moved | same, Table 3, p. 7; TruthfulQA falls in all of them by 1 to 3.5 points |
| Not through a chat window | same, p. 10: needs access to the weights |
| The authors' warning; "a thin defence" is our wording | p. 2: "how defenseless current open-source chat models are"; p. 10: "highlights the fragility of current safety mechanisms" |
| Meaning of the arrow unclear (description) | p. 10: "the semantic meaning of these directions remains unclear", could be "harm" or "danger" |
| Asked whether it could cause harm | Zhao et al., [arXiv:2507.11878](https://arxiv.org/abs/2507.11878) v5, NeurIPS 2025, pp. 2 and 8–9, Figure 5 (Qwen 2), others in their appendix. On harmless requests the refusing arrow keeps "No" at 70% or more at every height, the harm arrow drops it to near 0 in the middle. That the harm arrow also makes models refuse: section 3.4, p. 8, up to 94% on Llama 3, much lower on Qwen 2 and Llama 2. The lights example is in Figure 1. Reversed, on dangerous requests, the refusing arrow doesn't produce "No" |
| "Somewhere else entirely", drawn almost at a right angle | same, p. 8: similarity about 0.1 on Llama 2 |
| Description: a cone of arrows | Wollschläger et al. (TU Munich, Google), [arXiv:2502.17420](https://arxiv.org/abs/2502.17420) v2, ICML 2025, pp. 1–2 |

No layers, code, steps or readable dangerous requests appear anywhere in this folder.

## Traits

| In the script | Source |
|---|---|
| Traits, two open models, Anthropic's fellowship programme | Chen et al., [arXiv:2507.21509](https://arxiv.org/abs/2507.21509) v3, pp. 1–4 (Qwen 2.5 7B, Llama 3.1 8B) |
| The shadow gives a fair idea of the answer, if told plainly | p. 5: r = 0.75 to 0.83 before the answer; "less reliable for more subtle behavioral changes" |
| Texts can be picked out beforehand | pp. 9–12; p. 56 says it isn't meant as a practical method |
| Pushing towards the trait while training | p. 8, Figure 7B; better kept MMLU than pushing against it afterwards; not always complete at a single layer |
| Arrows in one programme; Runjin Chen and colleagues | p. 1, Anthropic Fellows Program |
| "Loosely, a vaccine" | [Anthropic's post](https://www.anthropic.com/research/persona-vectors), 1 August 2025: "loosely analogous to giving the model a vaccine" |
| Bad advice spoils the character | 8.3, Wang et al. |

## Hit and miss, and asking

| In the script | Source |
|---|---|
| 36 behaviours, about one in three the wrong way | Braun et al., [arXiv:2505.22637](https://arxiv.org/abs/2505.22637), p. 2: "approximately one-third of all samples"; 3% to 50% by behaviour. Questions with two answers, Llama 2 7B Chat. Tan et al., [arXiv:2407.12404](https://arxiv.org/abs/2407.12404), NeurIPS 2024, p. 5, found the same earlier: almost half for many datasets |
| Asking 0.894, difference of averages 0.239 | Wu et al. (Stanford), [arXiv:2501.17148](https://arxiv.org/abs/2501.17148) v3, Table 2, p. 8: averages over two Gemma 2 models, 500 concepts, harmonic mean of three marks from 0 to 2. The best trained arrow (ReFT-r1): 0.543 |
| The same kind of arrow among the best at spotting a subject | Wu et al., Table 1, p. 7: 0.942, first of all, not significantly ahead of the next two |
| Marks from another language model | same, section 3.3 |
| Description: other tests | Braun et al., [arXiv:2505.24859](https://arxiv.org/abs/2505.24859) v3, EACL Findings 2026, pp. 1, 5, 8–9: summaries, arrows stronger for small models and equal for larger ones. Panickssery et al., Table 3: added on top of a system prompt, for most behaviours. Chen et al., p. 45: stronger than a written instruction for undoing a trait |

## Differences from the curriculum entry

- "Add the difference while it writes": in this experiment it's added over the first few tokens of the prompt only. Later recipes add it at every word of the answer.
- "Its mood shifts in mid-sentence" is fine as a picture, but these are two separate runs of the same beginning.
- "A difference of two averages" isn't true of Love minus Hate, which is one word against one word. The averages came with later work.
- "Removing one direction made them stop refusing": much less, not never. And later work found many such directions, not one.
- "Three strengths: subtle, clear, broken": the paper gives none, clear and broken for one prompt (0, 4, 100), so that's what we show.

## Not verified

- What exactly breaks inside the model at a hundred times, and how long the wedding arrow is. Nobody quoted here shows it.
- Whether these results hold for today's large models.
- That the lights request itself was run with the arrow; it's the example in Zhao et al.'s Figure 1, and the numbers are for sets of requests.
- Pronunciation of Panickssery, Arditi, Jiachen Zhao and Runjin Chen.

**On the opening.** The first ending is shown on screen word for word and isn't read aloud, because the voice service declines to speak it. The narrator says only that it's "about as unkind as you'd expect".
