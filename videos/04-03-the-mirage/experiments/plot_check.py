"""Working plots for judging the data. Not video frames.   python plot_check.py out.png"""
import json, pathlib, sys, collections
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
D = pathlib.Path(__file__).resolve().parent.parent / "data"
by = collections.defaultdict(list)
for r in json.loads((D / "read_digits.json").read_text())["models"]: by[r["params"]].append(r)
P = sorted(by); plt.style.use("dark_background"); fig, ax = plt.subplots(1, 2, figsize=(15, 5.5))
ax[0].plot(P, [np.mean([r["digit"] for r in by[p]]) for p in P], "o-", color="w", label="digits correct")
for k, c in zip(("5", "10", "20", "50"), plt.cm.plasma(np.linspace(.85, .35, 4))):
    ax[0].plot(P, [np.mean([r["exact"][k] for r in by[p]]) for p in P], "o-", color=c, label=f"all {k} digits correct")
ax[0].set(xscale="log", xlabel="parameters", title="Same networks, same answers, five rulers"); ax[0].legend()
run = json.loads((D / "trace.json").read_text())["runs"][0]["log"]; s = [e["step"] for e in run]
for i, n in enumerate(("ten-thousands", "thousands", "hundreds", "tens", "units")): ax[1].plot(s, [e["prob"][i] for e in run], label=n)
ax[1].plot(s, [np.mean(e["prob"]) for e in run], "w--", label="average"); ax[1].plot(s, [e["exact"] for e in run], color="#FF4D5E", lw=3, label="whole answer")
ax[1].set(title="One adder in training: chance given to the right digit", xlabel="step"); ax[1].legend(fontsize=8)
fig.tight_layout(); fig.savefig(sys.argv[1], dpi=75)
