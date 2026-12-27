"""Motorways, main roads and side streets over an invented field of 20,000 dots.

A small version of the idea in Malkov & Yashunin (arXiv:1603.09320), in two dimensions:
every dot is on the bottom map; one in twelve is also on the next map up, and so on.
On each map a dot is joined to at most 8 near neighbours in different directions
(their Algorithm 4). A search walks to whichever neighbour is closest to the question,
and drops one map when no neighbour is closer. Two simplifications: each map is built
in one go instead of dot by dot, and only the bottom map is searched with a list of
candidates (their "ef"). The field is random clumps, not real pages.
"""
import heapq
import json
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree

N, UP, M, EF, ASKED = 20_000, 12, 8, 10, 2_000
rng = np.random.default_rng(39)


def field():
    centres = rng.uniform([-6.4, -3.5], [6.4, 3.5], (70, 2))
    share = rng.dirichlet(np.full(70, 1.5))
    which = rng.choice(70, N, p=share)
    spread = rng.uniform(0.15, 0.6, 70)[which, None]
    dots = centres[which] + rng.normal(size=(N, 2)) * spread
    loose = rng.random(N) < 0.08
    dots[loose] = rng.uniform([-6.6, -3.7], [6.6, 3.7], (loose.sum(), 2))
    edge = np.array([6.65, 3.75])
    return np.sign(dots) * (edge - np.abs(edge - np.abs(dots)))      # what falls outside is folded back in


def roads(dots, on_map):
    """Neighbour lists on one map: near ones, but not two in the same direction."""
    here = dots[on_map]
    _, near = cKDTree(here).query(here, k=min(40, len(on_map)))
    links = {int(i): set() for i in on_map}
    for a, row in enumerate(near):
        kept = []
        for b in row:
            if b == a:
                continue
            d = np.hypot(*(here[a] - here[b]))
            if all(d < np.hypot(*(here[b] - here[c])) for c in kept):
                kept.append(b)
                links[int(on_map[a])].add(int(on_map[b]))
                links[int(on_map[b])].add(int(on_map[a]))
            if len(kept) == M:
                break
    return links


def walk(dots, links, start, q, seen):
    """Greedy: move to the closest neighbour until none is closer. Returns the path."""
    path, d = [start], np.hypot(*(dots[start] - q))
    seen.add(start)
    while True:
        best = None
        for b in links[path[-1]]:
            seen.add(b)
            e = np.hypot(*(dots[b] - q))
            if e < d:
                best, d = b, e
        if best is None:
            return path
        path.append(best)


def look_around(dots, links, start, q, seen):
    """The bottom map, keeping the EF best dots so far."""
    d = float(np.hypot(*(dots[start] - q)))
    todo, best, been = [(d, start)], [(-d, start)], {start}
    while todo:
        d, a = heapq.heappop(todo)
        if d > -best[0][0]:
            break
        for b in links[a]:
            if b in been:
                continue
            been.add(b)
            seen.add(b)
            e = float(np.hypot(*(dots[b] - q)))
            if len(best) < EF or e < -best[0][0]:
                heapq.heappush(todo, (e, b))
                heapq.heappush(best, (-e, b))
                if len(best) > EF:
                    heapq.heappop(best)
    return max(best)[1]


def story(dots, maps, links, enter, here):
    """One search that shows well on screen, and everything the pictures need: data/field.npz."""
    r, best = np.random.default_rng(1), None
    for a in r.choice(N, 4000, replace=False):
        q = dots[a] + r.normal(size=2) * 0.03
        if not (2.6 < q[0] < 5.0 and -2.0 < q[1] < 2.2):
            continue
        seen, at, paths = set(), enter, []
        for k in range(len(maps) - 1, -1, -1):
            paths.append(walk(dots, links[k], at, q, seen))
            at = paths[-1][-1]
        steps = [len(x) - 1 for x in paths]
        crowd = (np.hypot(*(dots - q).T) < 0.4).sum()
        score = sum(min(x, y) for x, y in zip(steps, (3, 3, 3, 3))) + min(crowd, 160) / 160 - 0.3 * max(0, sum(steps) - 12)
        if min(steps) > 0 and (best is None or score > best[0]):
            best = score, q, paths, sorted(seen), steps
    _, q, paths, _, steps = best
    seen, at = set(), enter
    for k in range(len(maps) - 1, 0, -1):
        at = walk(dots, links[k], at, q, seen)[-1]
    got = look_around(dots, links[0], at, q, seen)
    flat = lambda k: np.array([(a, b) for a, bs in links[k].items() for b in bs if a < b], np.int32)
    np.savez_compressed(here / "field.npz", dots=dots.astype(np.float32), level=levels(maps),
                        q=q, path=np.concatenate(paths), path_map=np.concatenate([[len(maps) - 1 - i] * len(x) for i, x in enumerate(paths)]),
                        seen=np.array(sorted(seen)), got=got, **{f"roads{k}": flat(k) for k in range(len(maps))})
    print("story: hops from the top", steps, "looked at", len(seen), "question at", q.round(2), "found", got == paths[-1][-1])


def levels(maps):
    up = np.zeros(N, np.int8)
    for m in maps[1:]:
        up[m] += 1
    return up


def main():
    dots = field()
    level = np.floor(-np.log(rng.random(N)) / np.log(UP)).astype(int)
    maps = [np.flatnonzero(level >= k) for k in range(level.max() + 1)]
    while len(maps[-1]) < 5:
        maps.pop()
    links = [roads(dots, m) for m in maps]
    enter = int(maps[-1][np.argmin(dots[maps[-1]][:, 0])])
    tree = cKDTree(dots)

    asked = dots[rng.choice(N, ASKED)] + rng.normal(size=(ASKED, 2)) * 0.05
    truth = tree.query(asked)[1]
    compared, hops, right, streets_hops, streets_compared, streets_right = [], [], 0, [], [], 0
    for q, t in zip(asked, truth):
        seen, at, steps = set(), enter, 0
        for k in range(len(maps) - 1, 0, -1):
            path = walk(dots, links[k], at, q, seen)
            at, steps = path[-1], steps + len(path) - 1
        got = look_around(dots, links[0], at, q, seen)
        compared.append(len(seen)); hops.append(steps); right += got == t
        seen = set()
        path = walk(dots, links[0], enter, q, seen)
        streets_hops.append(len(path) - 1); streets_compared.append(len(seen))
        streets_right += path[-1] == t
    out = {
        "dots": N, "on_each_map_bottom_first": [len(m) for m in maps], "searches": ASKED,
        "with_maps": {"compared_median": float(np.median(compared)),
                      "compared_90th": float(np.percentile(compared, 90)),
                      "steps_above_ground_median": float(np.median(hops)),
                      "nearest_found_percent": round(100 * right / ASKED, 1)},
        "side_streets_only": {"steps_median": float(np.median(streets_hops)),
                              "compared_median": float(np.median(streets_compared)),
                              "nearest_found_percent": round(100 * streets_right / ASKED, 1)},
    }
    here = Path(__file__).resolve().parent.parent / "data"
    (here / "roads.json").write_text(json.dumps(out, indent=1))
    story(dots, maps, links, enter, here)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
