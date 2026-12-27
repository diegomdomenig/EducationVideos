"""The beads of 6.1: place answers on a wire from votes between pairs (Bradley-Terry). Runs in a second:   python3 experiments/beads.py
All votes are invented. Every point of gap doubles the odds, the rule of 1.2. Writes data/beads.json."""
import json, math, pathlib, random

LONG, SHORT, DONE = "Seven for soft, ten for hard.", "Seven minutes.", "Until it's done."
VOTES = {(LONG, SHORT): (12, 3), (SHORT, DONE): (10, 5)}       # fifteen people for each pair
COOKS = {(LONG, SHORT): (6, 9), (SHORT, DONE): (12, 3)}        # another imagined crowd, for section 6


def chance(gap): return 1 / (1 + 2 ** -gap)                    # that the first answer beats the second
def bricks(p): return math.log2(1 / p)                         # surprise, in bits


def fit(votes, step=.1, passes=400, seed=0):
    """One vote at a time: the winner moves right by step x (the chance the wire gave to the loser), the loser left by the same.
    The step shrinks with every pass, so that the beads come to rest. Returns the place of every bead after every vote."""
    ballots = [(a, b) for (a, b), (x, y) in votes.items() for _ in range(x)] + [(b, a) for (a, b), (x, y) in votes.items() for _ in range(y)]
    at = {k: 0. for pair in votes for k in pair}; path = [dict(at)]; rng = random.Random(seed)
    for n in range(passes):
        rng.shuffle(ballots)
        for w, l in ballots:
            push = 1 - chance(at[w] - at[l]); s = step / (1 + n / 10)
            at[w] += s * push; at[l] -= s * push; path.append(dict(at))
    return at, path


out = {"rule": "chance = 1 / (1 + 2^-gap)", "chance_by_gap": {g: chance(g) for g in range(5)}}
for name, votes in (("crowd", VOTES), ("cooks", COOKS)):
    exact = {f"{a} > {b}": math.log2(x / y) for (a, b), (x, y) in votes.items()}
    at, path = fit(votes); found = {f"{a} > {b}": at[a] - at[b] for a, b in votes}
    zero = at[SHORT]
    out[name] = {"votes": {f"{a} > {b}": v for (a, b), v in votes.items()}, "exact_gaps": exact, "gaps_vote_by_vote": found,
                 "places_with_short_at_0": {k: round(v - zero, 3) for k, v in at.items()},
                 "long_against_done": {"gap": sum(exact.values()), "chance": chance(sum(exact.values()))}}
    if name == "crowd": out["path_first_10_passes"] = [{k: round(v, 4) for k, v in p.items()} for p in path[:301]]

p = chance(2); h = 1e-6                                        # the push at a gap of two, checked by nudging the winner
out["push"] = {"expected_win": 1 - p, "upset": p, "slope_of_surprise_expected": (bricks(chance(2 + h)) - bricks(chance(2))) / h,
               "slope_of_surprise_upset": (bricks(chance(-2 + h)) - bricks(chance(-2))) / h, "at_start": 1 - chance(0),
               "12_expected": 12 * (1 - p), "3_upsets": 3 * p, "10_and_5_at_gap_1": [10 * (1 - chance(1)), 5 * chance(1)],
               "bricks_expected": bricks(p), "bricks_upset": bricks(1 - p)}
out["slide"] = {str(s): chance((2 + s) - s) for s in (0, 100, -7.5)}
out["people"] = {"best_judge": 12 / 15, "two_people_agree": .8 ** 2 + .2 ** 2}
a = .708                                                        # raters agree this often (Stiennon et al., Table 21): what is the most any judge can reach?
out["ceiling_if_raters_agree_70.8%"] = {"at_most": (1 + math.sqrt(2 * a - 1)) / 2, "at_least": a}
out["chess"] = {"points_that_double_the_odds": 400 * math.log10(2), "chance_200_points_ahead": 1 / (1 + 10 ** (-200 / 400))}
out["with_powers_of_e"] = {"gap_4_to_1": math.log(4), "gap_2_to_1": math.log(2)}
(pathlib.Path(__file__).parent.parent / "data/beads.json").write_text(json.dumps(out, indent=1))
print(json.dumps({k: v for k, v in out.items() if k != "path_first_10_passes"}, indent=1))
e = out["path_first_10_passes"]; print([round(e[i][LONG] - e[i][SHORT], 2) for i in range(0, 301, 30)])
