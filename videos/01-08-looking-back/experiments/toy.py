"""The hand-made numbers of 1.8. Scores and lamps are chosen by hand; nothing is trained.   python experiments/toy.py"""
import json, math, pathlib

words, scores = ["European", "Economic", "Area"], [-2, 1, 2]
lamps = [[.1, .9, .5], [.2, .3, .9], [.9, .2, .1]]          # three lamps in each kept case
def softmax(s): e = [math.exp(x) for x in s]; return [x / sum(e) for x in e]
def blend(w): return [round(sum(a * c[k] for a, c in zip(w, lamps)), 3) for k in range(3)]
def hard(s): return lamps[s.index(max(s))]
w = softmax(scores); nudged = [-2, 1.2, 2]                  # nudge the score of "Economic" by 0.2
out = {"words": words, "scores": scores, "weights": [round(x, 3) for x in w], "lamps": lamps, "blend": blend(w), "pick_best": hard(scores),
       "nudged_scores": nudged, "nudged_weights": [round(x, 3) for x in softmax(nudged)], "nudged_blend": blend(softmax(nudged)), "nudged_pick_best": hard(nudged)}

# Kernel regression (Nadaraya-Watson) on eight invented points: the estimate at x is an average of all y, weighted by closeness
xs, ys = [0, 1, 2, 3, 4, 5, 6, 7], [1.0, 1.6, 1.4, 2.6, 3.1, 2.7, 1.9, 1.2]
def estimate(x, h=.8): k = softmax([-((x - a) / h) ** 2 / 2 for a in xs]); return round(sum(a * b for a, b in zip(k, ys)), 3)
out["kernel"] = {"x": xs, "y": ys, "width": .8, "curve": [[i / 10, estimate(i / 10)] for i in range(71)]}
s = "An admitting privilege is the right of a doctor to admit a patient to a hospital or a medical centre to carry out a diagnosis or a procedure, based on his status as a health care worker at a hospital."
out["doctor_sentence_words"] = len(s.split())
json.dump(out, open(pathlib.Path(__file__).parent.parent / "data/toy.json", "w"), indent=1)
print({k: v for k, v in out.items() if k != "kernel"})
