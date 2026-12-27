# 3.4 · Facts

Sources were read on 2026-12-26: the papers as arXiv PDFs, the logbook and the team's notes from the public [metaseq repository](https://github.com/facebookresearch/metaseq/tree/main/projects/OPT/chronicles). Page numbers are those of the PDFs. Nothing was trained.

## OPT-175B: Meta's logbook

| Claim | Source |
|---|---|
| "Uh oh. The loss exploded. We don't know why." and "Don't panic." | Logbook (`OPT175B_Logbook.pdf`, 114 pages), p. 106, in the guide for people on call. It's a heading, followed by numbered actions |
| Ten minutes, then decide alone; $2,500 an hour | Same page: "If no one responds within 10 minutes, you will have to make a decision by yourself. Letting nodes idle costs $2500/hour" |
| Wait, go back, or turn a dial | Same, pp. 106–107: "Let it keep running another hour or so. Sometimes we recover"; "Requeue … from the last checkpoint"; "Lowering the LR, usually by some factor (0.9x or 0.75x). This is our current default mode of action. As of Dec 7, this seems to buy us a couple days" |
| About a thousand chips | Zhang et al., [arXiv:2205.01068](https://arxiv.org/abs/2205.01068), §2.4: 992 A100 GPUs. Launched in November 2021, finished on 6 January 2022 (final update) |
| Step size: ramp, slope, cliffs, one rise | Same, p. 3, Figure 1, read from the vector lines (`data/opt.json`), in units of 1/10,000. Cuts at 37k (0.92 → 0.69), 38.5k (→ 0.46), 42.5k (→ 0.40), 46k (→ 0.33), 73k (→ 0.25), 91k (→ 0.15). Rise at 61k (0.29 → 0.37) |
| "Lowering the learning rate and restarting from an earlier checkpoint allowed for the job to recover" | Same, p. 3, "Loss Divergences" |
| The line falls faster after the cut, nearly four times | Same, Figure 2 ("Our mid-flight LR changes had clear effects on validation perplexity"), read from the vector lines: 9.18 at 33k, 9.04 at 37k, 8.78 at 39k. That's 0.035 per thousand steps before and 0.13 after, across the two cuts at 37k and 38.5k. The later cuts show no clear bend (fall per thousand steps before and after: 42.5k 0.027 and 0.027; 46k 0.030 and 0.031; 73k 0.026 and 0.014; 91k 0.010 and 0.018), so the script claims it only for the first big cuts |
| Turned up again, and level for about 5,000 steps | Same: 8.28 at 60k, 8.30 at 62k, 63k and 65k, 8.28 at 66k. The rise was made on 10 December (logbook p. 23), "back to 6e-5 (GPT-3's value)", and the first cut on 1 December (p. 43): nine days. A new version of the training software came in at about the same time, so the comparison isn't clean |
| Back to 37,000, and it died in the same place | Logbook pp. 43–47. Run 12.33 ended at step 37,399 on 29 November, run 12.38, restarted from 37,000, at 37,383 on 1 December. "It dies in the exact same places as before (within 10 updates)" |
| The blame spiked at the same places, which points to the pages | Same, p. 45: "Gnorm is spiking in the same places for both (data!)". Charts on pp. 45–46: about 0.2, then a needle, the second one of about 12 (p. 47). Our picture is redrawn, not traced |
| Then only the step size changed, and it went past | Same, p. 44: run 12.39, "ADAM with max LR adjusted to 9e-5" from 1.2e-4, "Keep clip at 0.3", from step 37,000. That it got past is shown by p. 41: the next run was restored from step 38,500 of it |
| Not saved for good | The team went back to 37,000 the next day to try other optimisers, resumed run 12.39 from 38,500 on 3 December with another cut, and cut again on 5 and 6 December. The guide: "this seems to buy us a couple days" |
| The planned slope | Same logbook, run settings: from 1.2e-4 at step 2,000 in a straight line to 6e-6 at step 143,052 |
| The team was surprised | Note of 3 December 2021: "lowering the LR, which seems to have a surprising effect on reducing gradient and activation norms and allowing perplexity to continue dropping steadily" |

## Llama 3 and others

| Claim | Source |
|---|---|
| 419 unplanned stops in 54 days, three with much help from a person (the three only on screen) | Llama 3, [arXiv:2407.21783](https://arxiv.org/abs/2407.21783), §3.3.4, p. 13, and Table 5. There were 47 planned stops besides. 54 × 24 / 419 = 3.1 hours |
| Sixteen thousand chips; one failure can stop everyone | Same page: "16K GPU training", "a single GPU failure may require a restart of the entire job" |
| Warm-up, then cooling (the picture's general shape; the numbers aren't spoken) | Same, §3.4.1, p. 14: warm-up of 8,000 steps, from a peak of 8 × 10⁻⁵ down to 8 × 10⁻⁷ over 1,200,000 steps |
| Spikes often recover by themselves | Wortsman et al., [arXiv:2309.14322](https://arxiv.org/abs/2309.14322), §4, p. 10: "a quick increase in the loss that often eventually recovers" |
| Adam's idea of "usual" is out of date | Same, p. 11: spikes are "sometimes attributed to the adaptive optimizer state becoming 'stale'". A hypothesis with some evidence |
| Growing attention scores (description only) | Same, §3.1.1 and p. 2, footnote 1: the paper is about slow divergence, "not loss spikes" |

## Our own arithmetic

- 64 characters: 26 + 26 + 10 + space + full stop. log₂ 64 = 6 bits. log₂ 50,257 = 15.6 bits, or 10.8 in natural units.
- 124.4 million (2.9) / 10 million is about 12.
- [`experiments/settle.py`](experiments/settle.py): on the walls the ball's average height is s / (2(2 − s)) for step size s and noise of size 1. With 0.8 it's 0.33, with 0.4 it's 0.125, so "less than half". Cut early (after 500 of 3,000 steps) ends at 0.205, cut late (after 2,200) at 0.023, never cut at 0.34, small steps all along at 0.80.
- Section 7's ball uses the same formula with steps of 1.6 and 0.8 and noise of 0.62, so its average height falls from 0.77 to 0.13. The dashed line shows exactly that.

## Illustrations. Label them on screen

- **Everything about Pocket**: its size, its curve (6 → 4.3 → 3.1 → about 1.9 → 1.3 bits), the three step sizes, the leaps, the pages. The writing is ours and uses only its 64 characters. The levels are in the range you'd expect from a small character model.
- The ravine, the balls, and the race between "cut early" and "cut late" (simulated).
- The steep rim in section 3 and the ground that drops away in section 5.
- How the 419 stops are spread over the 54 days. The total is real.

## Not checked, or assumed

- That the third try read the same pages in the same order is inferred: it began at the same save, and earlier tries had failed at the same place. The script says "as far as the log shows".
- What ended these runs was technically the loss scale collapsing (gradient overflow). The loss line barely showed it. A line on screen in section 5 and the description say so.
- In one place the logbook gives 38,414 as "the exact same spot", but its own table gives that step to run 12.37. We use the table.
- Runs 12.36 and 12.37 lay between the two failures, with other optimiser settings that didn't fully take effect because of a bug. They reached 37,725 and 38,414. The script says that some tries got a little further. Run 12.38 also handled the loss scale differently, so it's not an exact repeat.
- That OPT's drop came from settling isn't shown by the team. The script and the screen say "probably" and "nobody there set out to test it".
- The reasons given for the warm-up (steep ground at the start, Adam's averages based on few batches) are standard explanations, not from the papers above.
- "Most runs follow a plan like this one" is general knowledge. Newer methods that do without cooling are only in the description.

## Changes to the curriculum entry

- **Pocket isn't trained.** It's introduced as imagined. The part's introduction and `SERIES-GUIDE.md` now say so too.
- **Five samples of writing instead of ten.**
- **"Spikes come from bad data" is half right.** The logbook shows that pages can be the trigger. The script keeps that, and shows that the step size decides the outcome.
- **"Attention scores growing out of control"** is a documented cause of slow divergence, not of spikes, in the paper the entry names. It's only in the description.
- **Left out:** batch size as a signal-to-noise problem (one line in the description), carrying settings from a small model to a big one, and the debate about cooling.
- **Added:** the on-call guide, the tries from step 37,000, and the drop after the first cuts.
