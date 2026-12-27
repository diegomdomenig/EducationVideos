"""What happens to the newest point if a single task is missing?

METR publishes the numbers behind its charts, but states no licence for them, so they are NOT in this folder.
Download the file behind Figure 26 of METR's update of 20 November 2026 and pass its path:

    https://metr.org/assets/images/q4-2026-capability-update/5cdbe6583f0ebb33.json
    python experiments/one_lantern.py <that file>

It refits METR's curve (weighted logistic regression on the logarithm of the time a person needs, with METR's weights),
checks that this gives METR's own 40 and 39 hours, takes tasks away, and draws whole task families again with
replacement, 2,000 times. Only our results are saved: the sums in data/one_lantern.json, and the curves of
the film's two thousand ribbons in data/ribbons.json. The resampling is simpler than METR's,
which also draws runs, so its range is close to METR's and not the same. On screen, the range is always METR's.
"""
import json, math, pathlib, random, sys
import numpy as np


def fit(rows):
    x = np.log([r["task_time_minutes"] for r in rows]); y = np.array([r["success_rate"] for r in rows]); w = np.array([r["fit_weight"] for r in rows])
    X = np.c_[np.ones_like(x), x - 6]; b = np.array([1.0, -0.5])
    for _ in range(60):
        q = 1 / (1 + np.exp(-np.clip(X @ b, -30, 30)))
        step = np.linalg.solve((X * (w * q * (1 - q))[:, None]).T @ X + np.eye(2) * 1e-6, X.T @ (w * (y - q)))
        b = b + np.clip(step, -1, 1)
        if abs(step).max() < 1e-8: break
    return b[0] - 6 * b[1], b[1]


def hours(b, p=0.5):
    return math.exp(min((math.log(p / (1 - p)) - b[0]) / b[1], 40)) / 60 if b[1] < 0 else float("inf")


family = lambda r: r["task"].split("/")[0]
line = lambda b: [round(float(b[0]), 4), round(float(b[1]) * math.log(2), 4)]        # chance = 1 / (1 + exp(-(a + b * log2(minutes))))
out = {"source": "METR, 20 November 2026, data behind Figure 26, standard estimates; refitted by us"}
for i in (0, 3):
    panel = json.loads(pathlib.Path(sys.argv[1]).read_text())["panels"][i]; rows = panel["tables"][0]["rows"]; metr = panel["tables"][1]["rows"][0]
    b = fit(rows); week = [r for r in rows if r["task_time_minutes"] >= 2400]; tasks = sorted({r["task"] for r in week})
    res = {"METR 50% point, hours": round(metr["horizon_minutes"] / 60, 1), "our refit": round(hours(b), 1), "80% point on the same curve, hours": round(hours(b, 0.8), 1),
           "tasks": len({r["task"] for r in rows}), "marks": len(rows), "tasks with a mark at 40 hours or more": tasks, "marks at 40 hours or more": len(week),
           "best success rate at such a mark": {t: max(r["success_rate"] for r in week if r["task"] == t) for t in tasks},
           "50% point without one task": {t: round(hours(fit([r for r in rows if r["task"] != t])), 1) for t in tasks},
           "50% point without one family": {f: round(hours(fit([r for r in rows if family(r) != f])), 1) for f in sorted({family(r) for r in week})}}
    random.seed(7); groups = {}
    for r in rows: groups.setdefault(family(r), []).append(r)
    B = [fit([r for f in random.choices(list(groups), k=len(groups)) for r in groups[f]]) for _ in range(2000)]; H = [hours(b) for b in B]
    if i == 0:
        cut = lambda name: line(fit([r for r in rows if not r["task"].startswith(name)]))
        note = "our own fits to METR's published numbers for GPT-6 Astra: [a, b], chance = 1 / (1 + exp(-(a + b * log2(minutes for a person))))"
        (pathlib.Path(__file__).parents[1] / "data" / "ribbons.json").write_text(json.dumps({"what": note, "all": line(b), "without the training script": cut("budget_nanogpt"), "without the card game": cut("slay_the_spire/win_rate"), "families drawn again": [line(q) for q in B]}) + "\n")
    res["our resampling, families only, hours at 2.5, 25, 50, 75, 97.5 percent"] = [round(float(np.quantile(H, q)), 1) for q in (0.025, 0.25, 0.5, 0.75, 0.975)]
    out[metr["model"]] = res
(pathlib.Path(__file__).parents[1] / "data" / "one_lantern.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out, indent=1))
