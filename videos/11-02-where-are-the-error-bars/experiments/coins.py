"""The sums behind 11.2: one pair of scores, three amounts of disagreement, and the best of 27 equal models.
Everything here is invented or simulated. No language model was run.   python experiments/coins.py"""
import json, math, pathlib
import numpy as np

N, A, B = 500, 400, 385
rng = np.random.default_rng(1102)


def lopsided(a, b):
    """Chance that a fair coin, tossed a + b times, splits at least this unevenly, either way."""
    n, k = a + b, max(a, b)
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(k, n + 1)) / 2 ** n)


def pair(only_a, only_b):
    both = A - only_a
    d, pa, pb = (only_a - only_b) / N, A / N, B / N
    se = math.sqrt(((only_a + only_b) / N - d * d) / N)
    return dict(both_right=both, only_a=only_a, only_b=only_b, both_wrong=N - both - only_a - only_b, differ=only_a + only_b,
                correlation=round((both / N - pa * pb) / math.sqrt(pa * (1 - pa) * pb * (1 - pb)), 3), z=round(d / se, 2),
                chance_of_luck=round(lopsided(only_a, only_b), 4),
                range_points=[round(100 * (d - 1.96 * se), 1), round(100 * (d + 1.96 * se), 1)])


out = {}
pa, pb = A / N, B / N
sa, sb = math.sqrt(pa * (1 - pa) / N), math.sqrt(pb * (1 - pb) / N)
s = math.hypot(sa, sb)
z = (pa - pb) / s
out["unpaired"] = dict(z=round(z, 2), chance_of_luck=round(math.erfc(z / math.sqrt(2)), 3),
                       range_a=[round(100 * (pa - 1.96 * sa), 1), round(100 * (pa + 1.96 * sa), 1)],
                       range_b=[round(100 * (pb - 1.96 * sb), 1), round(100 * (pb + 1.96 * sb), 1)],
                       range_difference=[round(100 * (pa - pb - 1.96 * s), 1), round(100 * (pa - pb + 1.96 * s), 1)])
out["unrelated_models"] = pair(92, 77)   # 400 * 115 / 500 = 92 and 385 * 100 / 500 = 77
out["less_alike"] = pair(50, 35)
out["alike"] = pair(33, 18)

tosses = rng.binomial(51, 0.5, 1_000_000)
out["million_rounds_of_51"] = dict(at_least_33_either_way=round(float(np.mean((tosses >= 33) | (tosses <= 18))), 4))

# 27 models, all truly at 77 percent, each with 500 questions of its own
runs = rng.binomial(N, 0.77, (200_000, 27))
best = runs.max(1)
fresh = rng.binomial(N, 0.77, 200_000)
out["best_of_27_own_questions"] = dict(mean_best=round(float(best.mean()) / 5, 2), best_at_least_80=round(float(np.mean(best >= 400)), 3),
                                       one_at_least_80=round(float(np.mean(runs[:, 0] >= 400)), 3), same_model_fresh_exam=round(float(fresh.mean()) / 5, 2))
one = next(r for r in runs if r.max() == 405 and abs(r.mean() - 385) < 0.5 and (r == 405).sum() == 1)
out["one_typical_run"] = [int(x) for x in one]

# the same 27 on one shared exam: a question's difficulty is shared, tuned so that two models correlate at 0.7 (normal thresholds)
def shared(w, reps=3000):
    cut, m, c, hi = 0.738847, [], [], []           # P(standard normal < cut) = 0.77
    for _ in range(reps):
        x = math.sqrt(w) * rng.standard_normal((N, 1)) + math.sqrt(1 - w) * rng.standard_normal((N, 27))
        r = x < cut
        t = r.sum(0); m.append((t.max() - t.mean()) / 5); hi.append(t.max() >= 400)
        c.append(np.corrcoef(r[:, 0], r[:, 1])[0, 1])
    return float(np.mean(m)), float(np.mean(c)), float(np.mean(hi))


lift, corr, high = shared(0.90)
out["best_of_27_shared_exam"] = dict(correlation=round(corr, 2), best_above_average_points=round(lift, 2), best_at_least_80=round(high, 2))

# our rough check on the arena's two copies, from the 95% ranges in the paper: 1069 (19/23), 1052 (21/22)
se = math.hypot((19 + 23) / 2, (21 + 22) / 2) / 1.96; z = 17 / se
out["two_copies"] = dict(gap=17, standard_error=round(se, 1), z=round(z, 2), chance_of_luck=round(math.erfc(z / math.sqrt(2)), 2))
p = pathlib.Path(__file__).parent.parent / "data" / "coins.json"
p.write_text(json.dumps(out, indent=1)); print(p.read_text())
