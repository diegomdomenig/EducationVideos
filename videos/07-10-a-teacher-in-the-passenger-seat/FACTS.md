# 7.10 · Facts

Papers were read on 2026-12-26 as arXiv PDFs, in the versions named below, the post by Thinking Machines on its web page. Page numbers are those of the PDFs. No network was trained and no language model was run by us.

## Made up by us ("illustration")

- **The two sentences about the moon** (section 4) come from the invented long answer in 7.9. The chances are ours: "close" ¼ from the student and ½ from the teacher, one brick up; "never" ½ and 1/16, three bricks down; "wonderful" ¼ and 1/16, two down. The first two are in [`data/two_ways.json`](data/two_ways.json).
- **In section 6,** the 60 cars on each half of the road are spread evenly over their humps, so 22 and 3 of them hit the tree. The two piles of bricks for the leash and the large model's 62 to 38 are drawings.
- **In section 7,** the size of the teacher's own training is unknown, so its column is open and fades away upwards. The columns for the harder Countdown show the gap of 10 to 15 points, not measured heights, and neither do the two level columns for Apple and Duke.
- **Digits:** our own strokes, not pictures from the test. Which of the 1,010 light up is random; how many isn't.
- **The dashed bars after "The trees are"** (section 3).
- **The tree in the road** (section 6), worked out by [`experiments/two_ways.py`](experiments/two_ways.py). Teacher: two humps at ±1, width 0.3. Student: one hump. Tree: −0.5 to +0.5.

| Student learns from | Middle | Width | Hits the tree |
|---|---|---|---|
| the teacher's trips (forward KL) | 0 | 1.05 | 36.4% |
| its own trips (reverse KL) | +1 or −1 | 0.30 | 4.7% |
| (the teacher itself) | | | 4.7% |

  "Best" is found on a grid of steps of 0.05. The best left and right line are equally good.
- **Shapes of the track, the laps and the bundle of light.** Drawings after the paper's description. The paper shows one picture of the game, not the paths.
- That the person stays away from the edge is our reading of the sentence about similar laps, quoted below.

## Ross, Gordon & Bagnell, *A Reduction of Imitation Learning…*, [arXiv:1011.0686](https://arxiv.org/abs/1011.0686) v3 (16 March 2011), AISTATS 2011

| In the script | Source |
|---|---|
| Carnegie Mellon | p. 1 |
| Kart, person drives, program steers from the picture | Section 5.1, p. 6: Super Tux Kart, "A human expert is used to provide demonstrations"; a linear controller, 25 × 19 pixels, five times a second |
| Track floats in space; falls per lap | p. 6: "As this track floats in space, the kart can fall off the track at any point" |
| 3 falls after one lap, about 4 after twenty | Figure 2, p. 6, read by eye: 3.0, 2.85, 3.15, 2.85, 3.95 after 1, 5, 10, 15 and 20 laps; bar at the last point 3.65 to 4.25. One lap is about 1,000 pictures |
| Extra laps didn't help, and why | p. 6: "performance does not improve as more data is collected. This is because most of the training laps are all very similar and do not help the learner to learn how to recover from mistakes it makes." |
| From the second lap on, the program drives | β = I(i = 1), Section 5.1 and Algorithm 3.1: the expert's own lap first, then the program's laps, labelled with the expert's steering. All laps are kept |
| No falls after fifteen | p. 6: "a policy that never falls off the track after 15 iterations of training". Figure 2: about 0.3 after 5, 0.35 after 10 |

## Hinton, Vinyals & Dean, [arXiv:1503.02531](https://arxiv.org/abs/1503.02531) v1 (9 March 2015)

- Threes left out of the lessons: Section 3, p. 4. 206 test errors, 133 of them on the 1,010 threes. With the bias of the class 3 raised by 3.5, "which optimizes overall performance on the test set", 109 errors, 14 on threes. So 877 of 1,010 were right before (86.8%) and 996 after: "98.6% of the test 3s correct despite never having seen a 3 during training".
- A 2 that looks like a 3: p. 2, one version of a 2 with 10⁻⁶ for 3 and 10⁻⁹ for 7. They raise the temperature so that such small chances count. BMW, garbage truck, carrot: p. 2.
- "Distillation" is their word; the idea of handing knowledge to a small model they credit to Caruana and others (p. 1).

## Lu and Thinking Machines, [*On-Policy Distillation*](https://thinkingmachines.ai/blog/on-policy-distillation/), 27 October 2025

- Three corners of the grid: their table "Method, Sampling, Reward signal". The fourth corner isn't in it.
- **Marked page:** section "Illustration". Student Qwen3-4B-Instruct-2507, teacher Qwen3-235B-A22B-Instruct-2507, "which solves this problem correctly"; answer "B. 0". "The final answer, though wrong, isn't penalized—it is entirely predictable conditional on the whole preceding sequence."
- **The colours** in [`data/ice_cubes.json`](data/ice_cubes.json), read from the original drawing. 0 is white, about 1 the darkest red. All eight digits of the four 20s are 0. "all" 0.95, "ice" 0.98, "cubes" 0, "placed" 0; "not" 0.16, "melted" 0.94. Harmless words with red: "the" 0.98, "Final" 0.42, "Answer" 0.80. The words were typed by eye, because the letters are outlines. The scale of the colours isn't given.
- Left out on our page: the signs for bold type and headings, their red included, and the end mark.
- The page begins with "(Start of assistant response truncated)", so what came before isn't known.
- The question, in our words: four cubes at the start of minute one, five at the start of minute two, "some more" in minute three; how many whole ones at the end of minute three. The eleven follows from "average … was five" over four minutes.
- **The leash:** they call their method "a one-line change on top of RL implementations which use KL regularization: we merely swap out the regularizer model". The picture of the cord is ours.
- Each mark as a reward for a word: "We set the per-token advantage to the negative reverse KL".

## Which way round

- Covering against concentrating: Agarwal et al., [arXiv:2306.13649](https://arxiv.org/abs/2306.13649) v3, Section 3.1, p. 5, and Figure A.16, p. 18, where one hump is fitted to a mixture. Less variety with reverse KL: Figure 4, p. 6. They say the best choice depends on the task.
- Page and direction are separate choices: Piskorz et al., p. 4. Agarwal et al.'s Figure 1 uses the student's pages with forward KL in two of three tasks.

## Does it pay?

| In the script | Source |
|---|---|
| Qwen: the small model had already studied a teacher's pages | Table 21, first row, "Off-policy Distillation" |
| Qwen: 55 → 68 or 74, a tenth of the time | Qwen3 report, [arXiv:2505.09388](https://arxiv.org/abs/2505.09388), Table 21, p. 21: AIME 2024 55.0, 67.6, 74.4; 17,920 and 1,800 GPU-hours, Qwen3-8B. Practised on maths and code (p. 20). Said by the makers |
| DeepSeek: more than ten experts, one student | DeepSeek-V4, [arXiv:2606.19348](https://arxiv.org/abs/2606.19348) v1, Section 5.1.2, pp. 32–33: "more than ten teacher models". Experts by fine-tuning and then GRPO, p. 28 |
| Kimi, Nvidia | Kimi K3, [arXiv:2607.24653](https://arxiv.org/abs/2607.24653) v2, Section 4.1.3, pp. 13–14, nine experts (by subject and effort). Nemotron 3 Ultra, [arXiv:2606.15007](https://arxiv.org/abs/2606.15007) v1, Section 3.3, p. 20, "more than ten" |
| Cambridge: 72 and 49, 72 and 73 | Piskorz et al., [arXiv:2609.35259](https://arxiv.org/abs/2609.35259) v1 (28 September 2026), Figure 1, p. 5: mean accuracy over MedReason, Science and Countdown-3, three seeds, Llama 8B to 1B, at learning rates 1e-5 and 5e-5. Reverse KL: the student's pages 72 and 35, the teacher's 35 and 49. Forward KL: the student's 72 and 72, the teacher's 71 and 73. The first script gave only the best overall settings, 72 and 73, which hid that the page matters with reverse KL |
| Harder puzzles | p. 8 and Figure 5: practised on Countdown with three numbers, tested with four from 1 to 10; the student's pages "consistently yielding 10−15% higher pass@k accuracy". The lead didn't reliably last after further reinforcement learning |
| Short pages; longer ones may matter more | p. 9: 94–135 tokens on average; with 622 the student's own pages with reverse KL came first, one run each, "suggestive" |
| Apple and Duke | Xie et al., [arXiv:2610.04272](https://arxiv.org/abs/2610.04272) v1 (3 October 2026): "nearly identical accuracy", p. 1; 14.8 and 23.1 times the training GPU-hours, p. 7. Only successful teachers' pages were kept, learning rates tuned for each method. Models of 1.7 to 8 billion. Teachers' writing time isn't counted. With 8B teachers for a 1.7B student, copying recovered 92.5 and 99.3 percent and the student's own pages 77.4 and 73.3, at the price of more forgetting (Table 3, p. 8) |

## Corrections to the curriculum entry

- **"The empty corner":** two corners of the grid are empty, not one. The other is somebody else's page with one mark, which comes close to 6.5. The description says so.
- **Opening:** instead of the imagined hundred hours of a champion, the kart experiment, which tested that very question.
- **On-policy isn't the same as reverse KL.** The entry lists them side by side; they are separate choices, and the description says so.
- **"Several 2026 open models":** confirmed for DeepSeek-V4, Kimi K3 and Nemotron 3 Ultra. GLM-5 ([arXiv:2602.15763](https://arxiv.org/abs/2602.15763), pp. 13–14) uses the method to win back skills from its own earlier stages, not to merge experts, so the script leaves it out.
- **BMW and carrot** moved to the description. The threes show the same thing and can be tested.

## Not verified

- The falls per lap are read by eye. The voice says "about".
- We didn't check whether the three models that merge experts gain from the student's own pages; their reports don't show a clean comparison that we found.
- Both doubting studies are preprints. We know of no replication.
- Sutton's essay (last lines) wasn't opened for this script. 7.11 does that.
