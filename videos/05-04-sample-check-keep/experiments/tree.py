"""The Countdown tree of Part 5, and "sample, check, keep" on it. Runs in seconds:   python3 experiments/tree.py

Counting. A state is a set of numbers. A move takes two of them and one sign (+, −, ×) and puts back the result.
Subtraction is always larger minus smaller, and a pair counts once, whichever number you name first. So there are
3 pairs × 3 signs = 9 first moves, then 1 pair × 3 signs = 3 second moves: 27 paths. Paths that reach the same
number stay separate. "Equally likely" means every move of a state has the same chance: 1/9 × 1/3.

The loop. The policy is a set of tickets, one per path at the start. A round draws 27 paths, and every winner adds
one ticket for its path. That equals refitting the table to one copy of each path plus all winners kept so far."""
import itertools, json, pathlib, random
from collections import Counter

NUMBERS, TARGET, SIGNS = (3, 5, 7), 22, "+−×"


def moves(state, both_orders=False):
    out = []
    for i, j in itertools.combinations(range(len(state)), 2):
        a, b = max(state[i], state[j]), min(state[i], state[j]); rest = [x for k, x in enumerate(state) if k not in (i, j)]
        for s, v in zip(SIGNS, (a + b, a - b, a * b)): out.append((f"{a} {s} {b} = {v}", tuple(sorted(rest + [v]))))
        if both_orders: out.append((f"{b} − {a} = {b - a}", tuple(sorted(rest + [b - a]))))
    return out


def paths(both_orders=False): return [(m1, m2, s2[0]) for m1, s1 in moves(NUMBERS, both_orders) for m2, s2 in moves(s1, both_orders)]


def run(seed, rounds, start=1, n=27):
    r, tickets, wins = random.Random(seed), start, []
    for _ in range(rounds):
        p = tickets / (26 + tickets); w = sum(r.random() < p for _ in range(n)); tickets += w; wins.append(w)
    return wins


def chances(wins):
    t, out = 1, [1 / 27]
    for w in wins: t += w; out.append(t / (26 + t))
    return out


def story(seed, rounds, n=27):
    """The run shown in the film, attempt by attempt: the same wins as run(seed), and for every miss the path it took."""
    r, other, tickets, out = random.Random(seed), random.Random(1000 + seed), 1, []
    losers = [k for k, p in enumerate(paths()) if p[2] != TARGET]; w0 = next(k for k, p in enumerate(paths()) if p[2] == TARGET)
    for _ in range(rounds):
        p = tickets / (26 + tickets); drawn = [w0 if r.random() < p else other.choice(losers) for _ in range(n)]
        tickets += drawn.count(w0); out.append(dict(chance_before=p, paths=[k + 1 for k in drawn], wins=drawn.count(w0), tickets_after=tickets, chance_after=tickets / (26 + tickets)))
    return out


if __name__ == "__main__":
    P = paths(); win = [k for k, p in enumerate(P) if p[2] == TARGET]
    for k, p in enumerate(P): print(k + 1, *p, "<-- wins" if k in win else "", sep="  |  ")
    ends = Counter(p[2] for p in P); print(len(P), "paths,", len(ends), "different results; reached more than once:", {k: v for k, v in ends.items() if v > 1})
    Q = paths(True); print("if smaller − larger were a move too:", len(Q), "paths, winners:", [q for q in Q if q[2] == TARGET])
    print("no win in 27 tries: %.3f   in 100: %.3f" % ((26 / 27) ** 27, (26 / 27) ** 100))
    R = 12; many = [run(s, R) for s in range(20000)]
    print("mean chance after each round:", [round(sum(c) / len(many), 3) for c in zip(*map(chances, many))])
    first = Counter(next((i for i, w in enumerate(m) if w), R) + 1 for m in many); print("first win in round:", {k: round(first[k] / len(many), 3) for k in sorted(first)})
    print("never starts (winning leaf has no ticket):", sum(run(0, 10000, start=0)), "wins in 270,000 tries")
    for s in range(12): w = run(s, R); print("seed", s, "wins", w, "chance", [round(c, 2) for c in chances(w)])
    film = story(0, 12); assert [x["wins"] for x in film] == run(0, 12)
    pathlib.Path(__file__).parents[1].joinpath("data/run.json").write_text(json.dumps(dict(paths=P, winner=win[0] + 1, rounds=film), ensure_ascii=False, indent=1))
    kept = 0
    for i, x in enumerate(film, 1): kept += x["wins"]; print(f"film round {i:2}: kept {x['wins']:2}, tickets {x['tickets_after']}/{26 + x['tickets_after']}, chance after {x['chance_after']:.1%}, so far {27 * i} tries, thrown away {27 * i - kept}, first winner at", x["paths"].index(win[0] + 1) + 1 if x["wins"] else None, ", began 5 × 3 but lost:", sum(k in (8, 9) for k in x["paths"]))
