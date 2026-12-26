# 4.3 The Mirage: checked facts

Read on 26 December 2026 from the arXiv PDFs. Page numbers refer to those versions.

## Wei et al. 2022, *Emergent Abilities of Large Language Models* (2206.07682v2, TMLR 08/2022)
- Definition: "An ability is emergent if it is not present in smaller models but is present in larger models." (p. 2)
- Calls the pattern "a phase transition" (p. 2).
- Fig. 2 has eight panels, each with models ordered by training compute. On BIG-Bench arithmetic (3-digit addition and subtraction, 2-digit multiplication) GPT-3 stays near zero, then jumps at 13B parameters (p. 3).
- **They raised the metric problem themselves**: exact match "may disguise compounding incremental improvements as emergence". They call it "at best an incomplete explanation", because classification tasks show jumps too (p. 7).
- Appendix A: cross-entropy already improves in small models that score near zero. It also shows an "elbow" where the ability appears (p. 19). Partial-credit metrics did not remove the effect on three generative tasks (p. 22).

## Schaeffer, Miranda & Koyejo 2023, *Are Emergent Abilities of LLMs a Mirage?* (2304.15004v2, NeurIPS 2023)
- Claim: emergent abilities appear "due the researcher's choice of metric rather than due to fundamental changes in model behavior with scale" (abstract; "due the" is their typo).
- Toy model: accuracy on L tokens is about p^L. They note the independence assumption "is not true" (p. 4, footnote 1).
- **Only four GPT sizes**: 350M, 1.3B, 6.7B, 175B (p. 4, footnote 3). Nothing lies between 6.7B and 175B, a factor of 26.
- With more test data, every model scores above chance even on accuracy (p. 6).
- More than 92% of *hand-annotated* emergent abilities on BIG-Bench use Multiple Choice Grade or Exact String Match (p. 6).
- They create "emergence" in vision models: MNIST (LeNet), CIFAR100 autoencoders, Omniglot transformers (pp. 7-8, 14).
- **They don't say emergence is impossible**: "nothing in this paper should be interpreted as claiming that large language models cannot display emergent abilities" (p. 9).

## Du et al. 2024, *Understanding Emergent Abilities from the Loss Perspective* (2403.15796v3, NeurIPS 2024)
- More than 30 models trained from scratch, up to 32B parameters.
- On MMLU, C-Eval, GSM8K and GSM8K-Chinese, scores stay at chance until training loss falls to about 2.2, then climb (p. 4).
- On MMLU and C-Eval the threshold remains with two continuous metrics, the probability of the correct choice and the Brier score (p. 8, Fig. 4).
- Their caveat: loss values can't be compared across different training corpora (p. 10).

## Arithmetic
0.90^10 = 34.9%, 0.95^10 = 59.9%, 0.99^10 = 90.4%. Assumes digits fail independently, which real models don't.

## Our own measurements (scripts in `experiments/`, results in `data/`)
- **Digit readers** (`read_digits.py`): convolutional networks of 12 sizes, 89 to 43,210 parameters, 5 seeds each (3 for the four largest), scored on the 10,000 MNIST test images. Average digits correct runs from 31% to 98.9%. For fifty-digit numbers, whole-number accuracy runs from 0% to 57.5%. That is flat, then a climb, not a vertical cliff.
- The network quoted in section 4 has 818 parameters (4 channels, seed 4): 90.04% per digit, 35.0% predicted, 34.7% measured for ten digits.
- **Adder** (`trace_training.py`): 102,604 parameters, 2,500 steps. The tens digit stays at 0.10 probability until about step 1,500.
- **Six more adders** (`train_adders.py`, `data/trace_seeds.json`): the tens digit is always the last one. In one run it was never learned.
- **Pythia, 14M to 1B** (`eval_pretrained.py`, 200 problems per size): near chance on additions beyond one digit. Too weak for this video. The entry's *Try it* exercise needs stronger models.
- **The hundred threads in scene 4** (`pick_hundred.py`): the same 100 numbers read by three networks scoring 90.0%, 94.6% and 99.0% per digit. 34, 57 and 90 come through without a mistake. The hundred was picked to be typical, meaning close to p^k after every digit.
- **Redrawn paper figures** (`data/paper_figures.json`): read from the vector graphics in the papers' own PDFs, so values are close but not official. Wei et al. Figs. 2 and 5, Schaeffer et al. Fig. 3 (four-digit addition, GPT-3), Du et al. Fig. 4 (MMLU).
- Scenes marked "illustration" use made-up curves: the falling error line, the row of growing models, and the paired curves in scene 7.
- The curves behind the knob in scene 4 are a smooth trend through our averages, raised to the power L.
