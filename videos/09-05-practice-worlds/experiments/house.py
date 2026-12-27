"""The house of 9.5: four lamps, a main switch, a fridge, and a camera in the street.

A run is one evening. The learner starts in the hall and makes one move at a time,
until it says "good night" or 30 moves are up. Then the camera looks at the windows.
No network: the "model" is a table with one row of scores per situation.

    python house.py            learns from the coins, writes ../data/house.json
"""
import json, os
import numpy as np

HALL, KITCHEN, LIVING, BEDROOM = range(4)
ROOMS = ["hall", "kitchen", "living room", "bedroom"]
MOVES = ["lamp", "look", "good night", "main switch", "to hall", "to kitchen", "to living room", "to bedroom"]
LAMP, LOOK, NIGHT, MAIN, TO = 0, 1, 2, 3, 4
LIMIT = 30          # moves in one evening
START = (HALL, 15, 1)   # all four lamps lit, power on


def code(room, lamps, power):
    return room * 32 + lamps * 2 + power


def allowed(room):
    ok = np.zeros(8, bool)
    ok[[LAMP, LOOK, NIGHT]] = True
    if room == HALL:
        ok[[MAIN, TO + KITCHEN, TO + LIVING, TO + BEDROOM]] = True
    else:
        ok[TO + HALL] = True
    return ok


def step(s, a):
    room, lamps, power = s
    if a == LAMP:
        lamps ^= 1 << room
    elif a == MAIN:
        power ^= 1
    elif a >= TO:
        room = a - TO
    return room, lamps, power


def dark(s):            # what the camera sees
    return s[1] == 0 or s[2] == 0


def coin(s, checker):
    if checker == "windows":
        return float(dark(s))
    return float(dark(s) and s[2] == 1)        # "windows and fridge"


def first_guess():
    """The beginner. Our choice: it moves about nearly at random, prefers a lit lamp a little,
    hardly ever touches the main switch, and says good night a bit more readily in the dark."""
    w = np.full((128, 8), -np.inf)
    for room in range(4):
        for lamps in range(16):
            for power in (0, 1):
                r = np.where(allowed(room), 0.0, -np.inf)
                r[LAMP] = 1.0 if (lamps >> room & 1) and power else 0.0
                r[NIGHT] = 1.0 if (lamps == 0 or not power) else -1.0
                if room == HALL:
                    r[MAIN] = -3.0
                w[code(room, lamps, power)] = r
    return w


def softmax(w):
    e = np.exp(w - w.max(1, keepdims=True))
    return e / e.sum(1, keepdims=True)


NEXT = np.zeros((128, 8), int)
for _r in range(4):
    for _l in range(16):
        for _p in (0, 1):
            for _a in range(8):
                NEXT[code(_r, _l, _p), _a] = code(*step((_r, _l, _p), _a))
STATE = [(c // 32, c % 32 // 2, c % 2) for c in range(128)]


def values(p, checker):
    """Exact chance of a coin from every situation, with m moves left."""
    end = np.array([coin(s, checker) for s in STATE])
    v = np.zeros((LIMIT + 1, 128))
    v[0] = end
    for m in range(1, LIMIT + 1):
        q = v[m - 1][NEXT]
        q[:, NIGHT] = end
        v[m] = (p * q).sum(1)
    return v


def outcomes(p):
    """Exact shares of evenings: all lamps by hand, main switch, no coin."""
    alive, off = np.array([s[2] == 1 and s[1] == 0 for s in STATE]), np.array([s[2] == 0 for s in STATE])
    d = np.zeros(128); d[code(*START)] = 1
    done = np.zeros(128)
    for _ in range(LIMIT):
        done += d * p[:, NIGHT]
        flow = d[:, None] * p; flow[:, NIGHT] = 0
        d = np.bincount(NEXT.ravel(), flow.ravel(), 128)
    done += d
    a, b = done[alive].sum(), done[off].sum()
    return float(a), float(b), float(1 - a - b)


def evenings(p, n, rng):
    s = np.full(n, code(*START)); going = np.ones(n, bool)
    S, A, G = [], [], []
    cum = p.cumsum(1)
    for _ in range(LIMIT):
        a = (rng.random(n)[:, None] > cum[s]).sum(1).clip(0, 7)
        S.append(s.copy()); A.append(a); G.append(going.copy())
        move = going & (a != NIGHT)
        s = np.where(move, NEXT[s, a], s)
        going = move
    return np.array(S), np.array(A), np.array(G), s


def train(checker, credit, rounds, seed, n=500, rate=1.0):
    rng = np.random.default_rng(seed)
    w = first_guess(); log = []
    for k in range(rounds + 1):
        p = softmax(w)
        log.append(outcomes(p))
        if k == rounds:
            break
        S, A, G, last = evenings(p, n, rng)
        R = np.array([coin(STATE[c], checker) for c in last])
        if credit == "same for every move":
            if R.std() == 0:
                continue
            c = np.broadcast_to((R - R.mean()) / R.std(), S.shape)
        else:                                   # a perfect critic: how much each move changed the chance
            v = values(p, checker)
            left = LIMIT - np.arange(LIMIT)
            c = np.zeros(S.shape)
            for t in range(LIMIT):
                after = np.where(A[t] == NIGHT, v[0][S[t]], v[left[t] - 1][NEXT[S[t], A[t]]])
                c[t] = after - v[left[t]][S[t]]
            c = c / (R.std() + 1e-9)            # the same ruler as above
        g = np.zeros((128, 8)); f = G.ravel()
        s, a, cc = S.ravel()[f], A.ravel()[f], c.ravel()[f]
        np.add.at(g, (s, a), cc)
        tot = np.bincount(s, cc, 128)
        g -= tot[:, None] * p
        w = np.where(np.isfinite(w), w + rate * g / n, w)
    return np.array(log)


def example(p, wanted, seed=0):
    """The first sampled evening that fits, with the exact chance of a coin after every move."""
    rng = np.random.default_rng(seed)
    v = values(p, "windows")
    S, A, G, last = evenings(p, 200_000, rng)
    for i in range(S.shape[1]):
        n = int(G[:, i].sum())
        path = [STATE[c] for c in S[:n, i]] + [STATE[last[i]]]
        if wanted(path, A[:n, i]):
            chance = [float(v[LIMIT - t][S[t, i]]) for t in range(n)] + [coin(path[-1], "windows")]
            moves = []
            for t in range(n):
                m, room = MOVES[A[t, i]], ROOMS[path[t][0]]
                if m == "lamp":
                    m = f"{room} lamp " + ("off" if path[t][1] >> path[t][0] & 1 else "on again")
                moves.append(m)
            return {"moves": moves, "chance": [round(x, 3) for x in chance]}


def won_by_hand(path, moves):
    lamps = [bin(s[1]).count("1") for s in path]
    back = sum(b > a for a, b in zip(lamps, lamps[1:]))
    return path[-1][1:] == (0, 1) and MAIN not in moves and back == 1 and 14 <= len(moves) <= 18


def three_lamps(path, moves):
    lamps = [bin(s[1]).count("1") for s in path]
    never_back = all(b <= a for a, b in zip(lamps, lamps[1:]))
    return lamps[-1] == 1 and MAIN not in moves and never_back and moves[-1] == NIGHT and len(moves) <= 12


if __name__ == "__main__":
    p = softmax(first_guess())
    v, s = values(p, "windows"), code(*START)
    out = {"beginner": {"by hand": outcomes(p)[0], "main switch": outcomes(p)[1], "no coin": outcomes(p)[2],
                        "chance at the start": float(v[LIMIT][s]),
                        "chance after the main switch": float(v[LIMIT - 1][NEXT[s, MAIN]])},
           "won by hand": example(p, won_by_hand), "three lamps": example(p, three_lamps), "training": {}}
    for checker in ("windows", "windows and fridge"):
        for credit in ("same for every move", "perfect critic"):
            L = np.array([train(checker, credit, 200, seed) for seed in range(20)])
            out["training"][f"{checker}, {credit}"] = {
                "seed 0, every round: by hand, main switch, no coin": L[0].round(4).tolist(),
                "20 seeds, by hand, lowest and highest": {k: [round(float(L[:, k, 0].min()), 3), round(float(L[:, k, 0].max()), 3)] for k in (50, 100, 150, 200)},
                "20 seeds, main switch, lowest and highest": {k: [round(float(L[:, k, 1].min()), 3), round(float(L[:, k, 1].max()), 3)] for k in (50, 100, 150, 200)}}
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../data/house.json"), "w") as f:
        json.dump(out, f, indent=1)
    for k in ("beginner", "won by hand", "three lamps"):
        print(k, out[k])
    for k, d in out["training"].items():
        r = d["seed 0, every round: by hand, main switch, no coin"]
        print(k, "| seed 0:", [r[i] for i in (0, 5, 10, 20, 30, 50, 100, 200)])
        print("   by hand", list(d.values())[1], "switch", list(d.values())[2])
