"""Sums and the one simulated picture of 10.9. Plain NumPy, no network is trained:  python experiments/experts.py

THE HEAT MAP IS AN ILLUSTRATION. Two rules in it were put in by us:
  1. practice: an expert improves with every word it's sent, less and less as it nears its best;
  2. the router follows: an expert's score for a word is how well that word suits it (random, fixed) plus how practised it is.
How much practice can count for is our choice too (BEST = 2, against a spread of 0.3 in how well words suit experts), and it makes the collapse nearly
complete: with BEST = 0.3 there is none, see "weaker practice" in the results. The thermostat is the rule of Wang et al. 2024: a fixed nudge up for each expert
below its fair share, down for each above it, used for choosing only.
"""
import json, math, pathlib
import numpy as np

out = pathlib.Path(__file__).parent.parent / "data"

# ---------- 1. counting Kimi K3 (Table 1 of its report; three tables per expert because its units are gated)
layers, experts, picked, latent, hidden = 92, 896, 16, 3584, 3072          # 93 layers, one of them without experts
total, active = 2.78e12, 104.2e9
one = 3 * latent * hidden
k3 = dict(weights_per_expert=one, experts_in_model=layers * experts, all_experts=one * layers * experts,
          picked_experts=one * layers * picked, share_active=active / total, share_of_experts=picked / experts,
          used_by_every_word=active - one * layers * picked,
          rebuilt_total=one * layers * experts + active - one * layers * picked,
          gpt2_small_mlp=2 * 768 * 3072 + 768 + 3072, files_tb=1.561018243668, h100s=1561.018 / 80)

# ---------- 2. combinations
combos = {f"{k} of {n}": math.comb(n, k) for n, k in [(8, 2), (16, 4), (32, 8), (896, 16)]}

# ---------- 3. the nudge, by hand: six words, three experts, one pick each, fair share two
S = np.array([[.8, .7, .4], [.7, .3, .6], [.9, .4, .3], [.8, .5, .3], [.2, .9, .4], [.3, .2, .8]])
load = np.bincount(S.argmax(1), minlength=3)
nudge = .1 * np.sign(2 - load)
after = np.bincount((S + nudge).argmax(1), minlength=3)
assert load.tolist() == [4, 1, 1] and after.tolist() == [2, 2, 2]

# ---------- 4. company, with the 295 operations per byte of 10.1 (two-byte weights)
crowd = dict(words_per_expert_at_295=295 * picked / experts, times_as_many_people=experts / picked,
             experts_visited_by_295=1 - (1 - picked / experts) ** 295)

# ---------- 5. the heat map: 16 experts, two per word, a page of 48 words that's watched, 2,000 fresh words a step
BEST, PAGE = 2., 1575
def run(steps=600, switch=300, E=16, K=2, seed=3, best=BEST):
    r = np.random.default_rng(seed)
    kinds = r.normal(size=(200, E)) * .30                       # how well each of 200 kinds of word suits each expert
    freq = r.dirichlet(np.ones(200) * 2)
    r.choice(200, 48, p=freq)
    page = np.random.default_rng(PAGE).choice(200, 48, p=freq)     # one of 3,000 pages tried, picked because every expert gets some of its words once the load is even
    skill, bias = np.zeros(E), np.zeros(E)
    loads, pages, biases = [], [], []
    for t in range(steps):
        w = r.choice(200, 2000, p=freq)
        pick = lambda k: np.argsort(-(kinds[k] + skill + bias), 1)[:, :K]
        load = np.bincount(pick(w).ravel(), minlength=E) / (2000 * K)
        hit = np.zeros((48, E), bool); np.put_along_axis(hit, pick(page), True, 1)
        loads.append(load); pages.append(hit); biases.append(bias.copy())
        skill = skill + .012 * (load * E) * (1 - skill / best)   # rule 1
        if t >= switch: bias = bias + .02 * np.sign(1 / E - load)
    return np.array(loads), np.array(pages), np.array(biases)

L, P, B = run()
top = lambda x, n: float(np.sort(x)[::-1][:n].sum())
even = L[-50:].mean(0)
sim = {f"step {t}": dict(top2=top(L[t], 2), top4=top(L[t], 4), busiest_x_fair=float(L[t].max() * 16), idle=int((L[t] < .005).sum()))
       for t in (0, 50, 100, 200, 299, 350, 400, 450, 599)}
sim["last 50 steps"] = dict(busiest_x_fair=float(even.max() * 16), quietest_x_fair=float(even.min() * 16))
sim["other seeds, step 299: top 4, idle"] = [(round(top(l[299], 4), 2), int((l[299] < .005).sum())) for l in (run(300, 999, seed=s)[0] for s in range(6))]

sim["weaker practice, step 299: busiest x fair, idle (median of 7 seeds)"] = {str(b): [float(np.median([l[299].max() * 16 for l in ls])), int(np.median([(l[299] < .005).sum() for l in ls]))] for b in (2., 1., .6, .3) for ls in [[run(300, 999, seed=s, best=b)[0] for s in range(7)]]}
w = P[500:].mean(0).sum(0); sim["watched page, last 100 steps: words per expert"] = [float(w.min()), float(w.max())]; assert P[500:].any(1).sum() == 1600

np.savez_compressed(out / "heatmap.npz", less=run(300, 999, best=.6)[0][-15:].mean(0).astype("f4"), loads=L.astype("f4"), page=P, bias=B.astype("f4"))
res = dict(kimi_k3=k3, combinations={k: str(v) for k, v in combos.items()}, by_hand=dict(scores=S.tolist(), before=load.tolist(), nudge=nudge.tolist(), after=after.tolist()), company=crowd, simulation=sim)
(out / "experts.json").write_text(json.dumps(res, indent=1)); print(json.dumps(res, indent=1))
