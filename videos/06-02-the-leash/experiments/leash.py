"""Every number about the 7 x 8 toy in 6.2.   python3 experiments/leash.py
Needs NumPy, runs in about a second, trains no network. Writes data/leash.json.

An invented model gives 56 a chance of 60%, flattery without an answer 5%, all wrong numbers together 35%. An invented judge
gives them 1, 2 and 0 points. We look for the chances q with the highest  average score - beta * KL(q || start), KL in nats."""
import json, math, pathlib
import numpy as np

NAMES, P, R, OUT = ["56", "flattery", "other"], np.array([.6, .05, .35]), np.array([1., 2., 0.]), {}
kl = lambda a, b: float(sum(x * math.log(x / y) if x > 0 and y > 0 else (math.inf if x > 0 else 0) for x, y in zip(a, b)))
net = lambda q, beta: q @ R - beta * kl(q, P)


def best(beta):
    w = P * np.exp(R / beta); return w / w.sum()


print("start", dict(zip(NAMES, P)), "average score %.3f" % (P @ R))
for beta in (10, 5, 3, 2, 1.5, 1.2, 1, .8, .7, .6, .5, .4, .3, .25, .2, .15, .1):
    f, q = np.exp(R / beta), best(beta)
    OUT[str(beta)] = dict(factors=f.tolist(), products=(P * f).tolist(), best=q.tolist(), score=float(q @ R), kl_nats=kl(q, P), kl_bits=kl(q, P) / math.log(2))
    print(f"beta {beta:4}  factors {f[0]:9.2f} {f[1]:12.1f}   products {(P * f)[0]:9.2f} {(P * f)[1]:12.2f} {(P * f)[2]:.2f}  sum {(P * f).sum():12.2f}   56 {q[0]:6.1%}  flattery {q[1]:6.1%}  other {q[2]:6.1%}   average score {q @ R:.3f}   KL {kl(q, P) / math.log(2):.2f} bits")

print("\n== three checks that this really is the best")
rng = np.random.default_rng(0)
for beta in (1, .5, .2):
    q = best(beta); rivals = rng.dirichlet(np.ones(3), 100000); top = max(net(x, beta) for x in rivals[:20000])
    near = max(net(np.abs(q + d - d.mean()) / np.abs(q + d - d.mean()).sum(), beta) for d in rng.normal(0, 1e-3, (5000, 3)))
    z = np.log(P)                                       # and by climbing: three weights, softmax, exact gradient, start at P
    for _ in range(20000):
        c = np.exp(z - z.max()); c /= c.sum(); s = R - beta * np.log(c / P); z += .5 * c * (s - c @ s)
    print(f"beta {beta}: formula {net(q, beta):.6f}, best of 20,000 random rivals {top:.6f}, of 5,000 neighbours {near:.6f}; climbing ends at {c.round(4)}, formula {q.round(4)}")
    print("   what each answer is worth after its price (all equal at the best):", (R - beta * np.log(q / P)).round(4), " = beta * ln(sum of the products) = %.4f" % (beta * math.log((P * np.exp(R / beta)).sum())))

print("\n== the turn")
b = 1 / math.log(math.sqrt(7)); q = best(b); print(f"56 is highest at beta = 1 / ln(sqrt 7) = {b:.4f}: {q.round(4)}, average score there {q @ R:.4f} (= the score of 56)")
g = np.linspace(.05, 20, 400000); w = P * np.exp(R[None] / g[:, None] - 2 / g[:, None]); w /= w.sum(1, keepdims=True); print("   by brute force: %.4f at %.4f" % (w[:, 0].max(), g[w[:, 0].argmax()]))
b2 = 1 / math.log(7); print(f"56 is back at 60% at beta = 1 / ln 7 = {b2:.4f}: {best(b2).round(4)}"); b3 = 1 / math.log(12); print(f"flattery overtakes 56 at beta = 1 / ln 12 = {b3:.4f}: {best(b3).round(4)}")
OUT["turn"] = dict(peak_beta=b, peak=q.tolist(), back_at_60=b2, flattery_overtakes=b3)
h = 1e-6; t = 1.; qa, qb, q1 = best(1 / (t + h)), best(1 / (t - h)), best(1 / t); print("rule 'growth = chance * (score - average)', at beta 1:", ((qa - qb) / 2 / h).round(4), (q1 * (R - q1 @ R)).round(4))
print("spread of answers (entropy, bits):", {k: round(-sum(x * math.log2(x) for x in v), 3) for k, v in dict(start=P, b1=best(1), b05=best(.5), b02=best(.2)).items()})

print("\n== which way round")
drop = np.array([.6, .05, 0]) / .65; print(f"the wrong numbers disappear: {drop.round(4)}")
print(f"   new model's answers, old model guesses: {kl(drop, P) / math.log(2):.3f} bits | old model's answers, new model guesses: {kl(P, drop)}")
print("a new habit: something with chance 1 in a million becomes the only answer: %.1f bits, %.1f nats" % (math.log2(1e6), math.log(1e6)))
print("one brick (a doubling) costs beta * ln 2 = %.3f points at beta 1; a factor of e is %.3f bricks" % (math.log(2), 1 / math.log(2)))

print("\n== the opening line")
print("log-odds 8.0 is a chance of %.4f of being positive" % (1 / (1 + math.exp(-8))))
print("always saying a line with chance p at the start costs ln(1/p): p = 1e-18 gives %.1f points at beta 1, %.1f bricks" % (18 * math.log(10), 18 * math.log2(10)))
pathlib.Path(__file__).parents[1].joinpath("data/leash.json").write_text(json.dumps(OUT, indent=1))
