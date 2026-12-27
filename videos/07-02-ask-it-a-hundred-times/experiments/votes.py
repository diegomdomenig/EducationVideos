"""The vote numbers of 7.2, exact, and the simulated draws shown on screen.   python experiments/votes.py   (no packages needed)
A question is a list of chances: first the right answer, then each wrong one. Every try is an independent draw.
The answer with the most votes wins. A tie for first place is settled by lot among the tied answers."""
import json, pathlib, random
from collections import Counter
from math import exp, lgamma, log


def win(n, chances, tie="lot"):
    """Exact chance that the right answer (the first) wins n votes. tie: 'lot', 'lose' or 'win' for the right answer."""
    total = 0.
    for k in range(1, n + 1):                                    # k votes for the right answer; no wrong one may have more
        ways = {(0, 0): 1.}                                      # (votes used by wrong answers, how many of them tie at k) -> weight
        for p in chances[1:]:
            new = {}
            for (used, tied), w in ways.items():
                for j in range(min(k, n - k - used) + 1):
                    key = used + j, tied + (j == k); new[key] = new.get(key, 0.) + w * exp(j * log(p) - lgamma(j + 1))
            ways = new
        for (used, tied), w in ways.items():
            if used == n - k: total += w * exp(lgamma(n + 1) - lgamma(k + 1) + k * log(chances[0])) * {"lot": 1 / (tied + 1), "lose": float(tied == 0), "win": 1.}[tie]
    return total


def spread(m, right=.4): return [right] + [(1 - right) / m] * m


def draw(rng, n, chances): return rng.choices(range(len(chances)), chances, k=n)


def verdict(rng, votes):
    c = Counter(votes); top = max(c.values()); return rng.choice(sorted(a for a in c if c[a] == top))


def typical(m, wins, n=40):
    """First seed whose hundred elections give the expected number of wins and whose first election is typical (16 right, right verdict for its kind)."""
    for seed in range(100000):
        rng = random.Random(seed); first = draw(rng, n, spread(m)); c = Counter(first)
        if c[0] != 16 or (m > 1 and max(c[a] for a in range(1, m + 1)) > 8): continue
        wall = [first] + [draw(rng, n, spread(m)) for _ in range(99)]; won = [verdict(rng, v) == 0 for v in wall]
        if sum(won) == wins: return {"seed": seed, "first": first, "wall": [[Counter(v)[a] for a in range(m + 1)] for v in wall], "won": won}


if __name__ == "__main__":
    out = {"exact_40": {}, "by_votes": {}}
    print("40 votes, 40% right; mistakes spread evenly.   tie by lot | tie lost | tie won")
    for m in (6, 3, 2, 1):
        r = [round(100 * win(40, spread(m), t), 2) for t in ("lot", "lose", "win")]; out["exact_40"][m] = r; print(f"  over {m}:", *r)
    counts = [1, 3, 5, 10, 20, 40, 70, 100]
    for m in (6, 1): out["by_votes"][m] = {n: round(100 * win(n, spread(m)), 2) for n in counts}; print(f"  by number of votes, over {m}:", out["by_votes"][m])
    rng = random.Random(0); N = 20000
    print("check by simulation:", {m: round(100 * sum(verdict(rng, draw(rng, 40, spread(m))) == 0 for _ in range(N)) / N, 1) for m in (6, 3, 2, 1)})
    out["pears"], out["hill"] = typical(6, 99), typical(1, 10)
    for q in ("pears", "hill"): print(q, "seed", out[q]["seed"], "first election:", out[q]["wall"][0], "wins of 100:", sum(out[q]["won"]))
    (pathlib.Path(__file__).parents[1] / "data/votes.json").write_text(json.dumps(out))
