"""Who waits for whom? A light simulation of reinforcement learning on 32 writing seats and one learner.   python3 timeline.py

An illustration, not a measurement. Times are in minutes. An answer's length is random (log-normal, cut off at 16.7 minutes),
set so that mean and maximum resemble those of Olmo 3 (14,628 and 32,768 tokens; about 1,000 s to write a batch, 125 s to learn from it).

A  in step        write 32 answers, wait for the last one, learn, start again
B  one behind     the next 32 are written while the learner works on the last 32
C  refill         an empty seat is filled at once; for new weights, boarding stops until every seat is empty
D  in mid-answer  as C, but the new weights go in while the answers are being written
"""
import json, pathlib
import numpy as np

SEATS, BATCH, LEARN, LOAD, CAP, MEDIAN, SIGMA = 32, 32, 2.1, 0.1, 16.7, 6.6, 0.75


class Lengths:
    def __init__(self, seed): self.rng = np.random.default_rng(seed)
    def __call__(self): return float(min(CAP, MEDIAN * np.exp(SIGMA * self.rng.standard_normal())))


def rounds(end, seed, overlap, seats=SEATS):
    """A and B. Returns answers (seat, start, stop), learning (start, stop) and, for each update, how old its answers were."""
    draw, t, ready, write, learn, old = Lengths(seed), 0.0, 0.0, [], [], []
    while t < end:
        ls = [draw() for _ in range(BATCH)]
        write += [(i, t, t + l) for i, l in enumerate(ls)]
        done = t + max(ls)
        s = max(done, ready); ready = s + LEARN; learn.append((s, ready))
        old.append(1.0 if overlap and len(learn) > 1 else 0.0)
        t = (s if overlap else ready) + LOAD
    return write, learn, old


def stream(end, seed, inflight, seats=SEATS):
    """C and D, in steps of 0.01 minutes."""
    draw, dt = Lengths(seed), 0.01
    write, learn, old, queue, loads, parts, oldest = [], [], [], [], [], [], 0
    now = [None] * seats; version, held, learner, drain, pause = 0, 0, None, False, 0.0
    for k in range(int(end / dt)):
        t = k * dt
        for i, a in enumerate(now):
            if a and t >= a["stop"]: write.append((i, a["start"], a["stop"])); parts.append(a["parts"]); queue.append(a); now[i] = None
        if learner and t >= learner[1]: learn.append(learner); learner = None; version += 1
        if learner is None and len(queue) >= BATCH:
            batch, queue = queue[:BATCH], queue[BATCH:]
            # age: updates between writing a token and learning from it, averaged over the tokens
            w = sum(a["stop"] - a["start"] for a in batch)
            old.append(sum(sum(d * (version - v) for v, d in a["parts"].items()) for a in batch) / w); learner = (t, t + LEARN)
            oldest = max([oldest] + [version - min(a["parts"]) for a in batch])
        if version > held and pause <= t:
            if inflight or not any(now):
                held, pause, drain = version, t + LOAD, False; loads.append(t)
                for a in now:
                    if a: a["stop"] += LOAD
            else: drain = True
        if pause <= t:
            for i in range(seats):
                if now[i] is None and not drain: now[i] = dict(start=t, stop=t + draw(), parts={})
                if now[i]: p = now[i]["parts"]; p[held] = p.get(held, 0) + dt
    write += [(i, a["start"], end) for i, a in enumerate(now) if a]
    if learner: learn.append(learner)
    return write, learn, old, dict(loads=loads, oldest=oldest, models_per_answer=float(np.mean([len(p) for p in parts])), several=float(np.mean([len(p) > 1 for p in parts])))


def share(spans, end, start=0.0): return sum(max(0, min(b, end) - max(a, start)) for *_, a, b in spans) / (end - start)


def summary(run, end, seats=SEATS, start=0.0):
    w, l, old = run[:3]
    return dict(writing=share(w, end, start) / seats, learning=share(l, end, start), updates=sum(start < b <= end for a, b in l), age=float(np.mean(old)))


RUNS = {"A": lambda e, s: rounds(e, s, False), "B": lambda e, s: rounds(e, s, True), "C": lambda e, s: stream(e, s, False), "D": lambda e, s: stream(e, s, True)}

if __name__ == "__main__":
    r = Lengths(7); x = np.array([r() for _ in range(200000)])
    m = np.mean(x.reshape(-1, 32).max(1))
    print(f"lengths: mean {x.mean():.2f}, median {np.median(x):.2f}, at the limit {np.mean(x >= CAP):.1%}, longest of 32 {m:.2f}")
    out = {"settings": dict(seats=SEATS, batch=BATCH, learn=LEARN, load=LOAD, cap=CAP, median=MEDIAN, sigma=SIGMA), "two_hours": {}, "long": {}}
    for k, f in RUNS.items():
        two = [summary(f(120, s), 120) for s in range(40 if k in "CD" else 400)]
        out["two_hours"][k] = {q: [float(np.percentile([d[q] for d in two], p)) for p in (10, 50, 90)] for q in two[0]}
        out["two_hours"][k]["mean_writing"] = float(np.mean([d["writing"] for d in two])); out["two_hours"][k]["mean_updates"] = float(np.mean([d["updates"] for d in two]))
        out["long"][k] = summary(f(3000, 5), 3000, start=120)
        out["long"][k]["updates_per_hour"] = out["long"][k]["updates"] / 48
        print(k, {a: np.round(b, 3).tolist() for a, b in out["two_hours"][k].items()}, "| long", {a: round(b, 3) for a, b in out["long"][k].items()})
    # twice the chips: 64 seats, still 32 answers a round
    print("A with 64 seats:", out["long"]["A"]["writing"] / 2)
    # the run that is drawn: the same dice for all four, seed 19, near the median
    out["shown"] = {}
    for k, f in RUNS.items():
        run = f(120, 19); d = summary(run, 120)
        out["shown"][k] = dict(d, write=[[i, round(a, 2), round(min(b, 120), 2)] for i, a, b in run[0] if a < 120], learn=[[round(a, 2), round(b, 2)] for a, b in run[1] if a < 120], loads=[round(t, 2) for t in run[3]["loads"]] if k in "CD" else [])
        print("shown", k, {q: round(v, 3) for q, v in d.items()})
    for k in "CD": extra = RUNS[k](3000, 5)[3]; extra.pop("loads"); out["long"][k].update(extra); print(k, extra)
    print("A, first round:", sorted(round(b, 1) for i, a, b in RUNS["A"](1, 19)[0]))
    print("C, how often the seats ran empty:", len(RUNS["C"](120, 19)[3]["loads"]))
    # rounding to seven binary places, as in a two-byte bfloat16
    def bf(v): e = np.floor(np.log2(v)); return float(np.round(v / 2.0 ** (e - 7)) * 2.0 ** (e - 7))
    c = bf(0.003); one = bf(bf(bf(1 + c) + c) + c); first = bf(1 + bf(bf(c + c) + c)); out["crumbs"] = dict(one_by_one=one, crumbs_first=first); print("crumbs", c, one, first)
    print("that:", np.exp([-0.694, -0.827, -0.577, -0.133]))
    pathlib.Path(__file__).parents[1].joinpath("data/timeline.json").write_text(json.dumps(out, separators=(",", ":")))
