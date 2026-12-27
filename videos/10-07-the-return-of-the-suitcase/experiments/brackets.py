"""Everything the video computes: the bracket trick by hand, one small table that stores pictures, and random pairs with and without
erasing first. Nothing is trained.   Run: python experiments/brackets.py   -> data/brackets.json, data/pictures.npz"""
import json, pathlib
import numpy as np

here = pathlib.Path(__file__).resolve().parents[1]
rng = np.random.default_rng(7)
out = {}

# 1 · By hand. The labels of 2.2, halved: bottle right, cup up. Values: (fuller, emptier).
bottle, cup, question = np.array([1, 0]), np.array([0, 1]), np.array([1, 2])
fuller, emptier = np.array([1, 0]), np.array([0, 1])
K, V = np.stack([bottle, cup]), np.stack([emptier, fuller])
by_notes, table = (question @ K.T) @ V, K.T @ V
assert (by_notes == question @ table).all()
added = table + np.outer(cup, emptier)                               # later on, the cup is emptied: just add the new note
difference = emptier - cup @ table                                   # or read first, and write the difference
corrected = table + np.outer(cup, difference)
out["by_hand"] = dict(table=table.tolist(), answer=by_notes.tolist(), added=added.tolist(), cup_after_adding=(cup @ added).tolist(), difference=difference.tolist(),
                      corrected=corrected.tolist(), cup_corrected=(cup @ corrected).tolist(), bottle_corrected=(bottle @ corrected).tolist())

# 2 · Sizes. A head's label and value have 128 numbers each, the small model has 32 heads on 32 floors, the book 120,000 tokens, two bytes a number.
n, d, slots = 120_000, 128, 32 * 32
out["sizes"] = dict(left_brackets=n * n, right_brackets=d * d, words_with_the_same_room=d * d / (2 * d), all_tables_mb=slots * d * d * 2 / 1e6,
                    all_notes_gb=slots * n * 2 * d * 2 / 1e9, notes_over_tables=n * 2 * d / (d * d), steps_left=2 * n * n * d, steps_right=2 * n * d * d)

# 3 · Pictures in a table of 64 x 256: labels are 64 random numbers of length one, a picture has 16 x 16 pixels, +1 light, -1 dark.
DRAWN = {
 "cup": "................|................|..##########....|..##########....|..############..|..##########..#.|..##########..#.|..##########..#.|..##########..#.|..############..|..##########....|...########.....|....######......|................|.############...|................",
 "bottle": "......####......|......####......|.......##.......|.......##.......|.......##.......|......####......|.....######.....|....########....|....########....|....#......#....|....#......#....|....#......#....|....########....|....########....|....########....|................",
 "suitcase": "................|.....######.....|.....#....#.....|.....#....#.....|.##############.|.##############.|.##.########.##.|.##.########.##.|.##.########.##.|.##.########.##.|.##.########.##.|.##.########.##.|.##############.|.##############.|...##......##...|................",
 "key": "................|...####.........|..######........|.##....##.......|.##....##.......|.##....##.......|..######........|...####.........|....##..........|....##..........|....##..........|....#####.......|....##..........|....####........|....#####.......|................",
 "fish": "................|................|................|......#####.....|#....########...|##..##########..|###########.###.|################|################|###########.###.|##..##########..|#....########...|......#####.....|................|................|................",
 "house": ".......##.......|......####......|.....######.....|....########....|...##########...|..############..|.##############.|..############..|..##..####..##..|..##..####..##..|..############..|..#####..#####..|..#####..#####..|..#####..#####..|..#####..#####..|................",
 "tree": ".......##.......|......####......|.....######.....|....########....|......####......|.....######.....|....########....|...##########...|.....######.....|....########....|...##########...|..############..|.......##.......|.......##.......|.......##.......|................",
 "moon": "................|.....#####......|...#####........|..####..........|..###...........|.####...........|.###............|.###............|.###............|.####...........|..###.........#.|..####......##..|...##########...|.....######.....|................|................"}
names = list(DRAWN)
icons = np.array([[[1.0 if c == "#" else -1.0 for c in row] for row in DRAWN[k].split("|")] for k in names]).reshape(8, -1)
assert icons.shape == (8, 256)
LABEL = 64
unit = lambda x: x / np.linalg.norm(x, axis=-1, keepdims=True)
like = lambda a, b: float(np.corrcoef(a.ravel(), b.ravel())[0, 1])   # 1 = the same picture, 0 = nothing to do with it


def write(labels, pictures, erase, table=None, strength=1.):
    S = np.zeros((labels.shape[1], pictures.shape[1])) if table is None else table.copy()
    for k, v in zip(labels, pictures): S += np.outer(k, strength * (v - k @ S) if erase else v)
    return S


# 3a · Eight labels whose pictures keep changing: 25 rounds, a new shuffle of the eight pictures in each, 200 writes.
labels = unit(rng.normal(size=(8, LABEL)))
order = [rng.permutation(8) for _ in range(25)]
keys, vals, truth, film, scores = np.tile(labels, (25, 1)), np.concatenate([icons[o] for o in order]), np.zeros((8, 256)), {}, {}
for erase in (False, True):
    S, track = np.zeros((LABEL, 256)), []
    for t in range(200):
        S = write(keys[t:t + 1], vals[t:t + 1], erase, S); truth[t % 8] = vals[t]; now = min(t + 1, 8)
        track.append(np.mean([like(labels[i] @ S, truth[i]) for i in range(now)]))
        if t + 1 in (1, 8, 16, 40, 200): film[f"{'erase' if erase else 'add'}_{t + 1}_table"], film[f"{'erase' if erase else 'add'}_{t + 1}_read"] = S, labels @ S
    scores["read, then write the difference" if erase else "only add"] = {str(t): round(track[t - 1], 2) for t in (1, 8, 16, 24, 40, 100, 200)}
out["eight_labels_changing"] = scores; film["truth_200"] = truth

# 3b · A new label for every picture (random pictures, so that none looks like another), averaged over 40 tries.
new = {}
for n in (8, 16, 32, 64, 128, 256):
    r = {False: np.zeros((40, n)), True: np.zeros((40, n))}
    for trial in range(40):
        k, v = unit(rng.normal(size=(n, LABEL))), rng.choice([-1.0, 1.0], size=(n, 256))
        for erase in r:
            back = k @ write(k, v, erase); r[erase][trial] = [like(back[i], v[i]) for i in range(n)]
    new[str(n)] = {("difference" if e else "add"): dict(average=round(r[e].mean(), 2), oldest_eighth=round(r[e][:, :n // 8].mean(), 2), newest_eighth=round(r[e][:, -(n // 8):].mean(), 2)) for e in r}
out["new_label_every_time"] = new

# 3b' · How strongly to write matters: 128 new pairs, 40 tries, share of the difference that is written.
soft = {}
for b in (1., .7, .5, .3, .2, .1):
    r = []
    for trial in range(40): k, v = unit(rng.normal(size=(128, LABEL))), rng.choice([-1.0, 1.0], size=(128, 256)); back = k @ write(k, v, True, strength=b); r.append([like(back[i], v[i]) for i in range(128)])
    soft[str(b)] = dict(average=round(float(np.mean(r)), 2), oldest_eighth=round(float(np.mean(np.array(r)[:, :16])), 2), newest_eighth=round(float(np.mean(np.array(r)[:, -16:])), 2))
out["new_label_strength_of_writing"] = soft

# 2.2's keys at full length: scores 2 and 4. Softmax against plain shares
e = np.exp([2., 4.]); out["share_of_the_cup"] = dict(softmax=round(float(e[1] / e.sum()), 3), stand_in=round(4 / 6, 3), softmax_halved_keys=round(float(np.exp(2) / (np.exp(1) + np.exp(2))), 3))

# 6 · A gate at a half, then the cup's news is added
gated = .5 * table + np.outer(cup, emptier); out["by_hand"] |= dict(gate_half=gated.tolist())

# 3c · The same with drawings, for the screen: 128 pictures, each with a label of its own, one after another in one table.
k, which = unit(rng.normal(size=(128, LABEL))), np.concatenate([rng.permutation(8) for _ in range(16)])
for erase in (False, True):
    back = k @ write(k, icons[which], erase); film[f"strip_{'erase' if erase else 'add'}"] = back
    out[f"strip_{'difference' if erase else 'add'}"] = {name: round(float(np.mean([like(back[i], icons[which[i]]) for i in part])), 2) for name, part in (("first 16", range(16)), ("middle 16", range(56, 72)), ("last 16", range(112, 128)))}
film["strip_truth"] = icons[which]

# 4 · One write is one step downhill on half the squared error: compare with a numerical slope.
S, k, v = rng.normal(size=(4, 3)), unit(rng.normal(size=4)), rng.normal(size=3)
err, eps = lambda S: 0.5 * np.sum((k @ S - v) ** 2), 1e-6
slope = np.array([[(err(S + eps * np.outer(np.eye(4)[i], np.eye(3)[j])) - err(S - eps * np.outer(np.eye(4)[i], np.eye(3)[j]))) / (2 * eps) for j in range(3)] for i in range(4)])
assert np.allclose(S - slope, S + np.outer(k, v - k @ S), atol=1e-6)

(here / "data").mkdir(exist_ok=True)
(here / "data/brackets.json").write_text(json.dumps(out, indent=1))
np.savez_compressed(here / "data/pictures.npz", icons=icons, labels=labels, **{k: v.astype("float32") for k, v in film.items()})
print(json.dumps(out, indent=1))
