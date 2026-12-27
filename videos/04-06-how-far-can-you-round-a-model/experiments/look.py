"""What rounding does to GPT-2 small: the ruler of every table, and the surprise on two short texts.
    OPENBLAS_NUM_THREADS=2 python look.py <folder with the GPT-2 weights>
Writes data/look.json. Surprise is in bits per token."""
import json, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "research" / "toys"))
import numpy as np
import gpt2_numpy as g

TEXT = ("The city sits where two rivers meet, and for most of its history that was the reason it existed. "
        "Boats carried grain down from the hills and salt back up again. When the railway came, the boats "
        "stopped, and people expected the city to shrink. It did not. The warehouses along the water became "
        "workshops, then flats, then offices, and each generation complained that the last one had been "
        "better. What stayed the same was the market, held every Saturday on the same square, in the rain "
        "as often as not. Ask anyone there what makes the place special and they will point at the bridge.")
TWO = ("Most people think of glass as something still, but for a few minutes of its life it moves like honey. "
       "The furnace is lit before dawn, and by the time the first workers arrive, the sand has already melted. "
       "One of them gathers a glowing lump on the end of a long pipe, turns it slowly, and blows. If she stops "
       "turning, it sags to one side. If she waits too long, it hardens and cracks. There is no way to learn "
       "this from a book, she says, because the glass tells you what it wants, and you have to be quick enough to listen.")
CUP = "She poured water from the bottle into the cup until the cup was"
two = g.encode(TWO); ids, cup, W = g.encode(TEXT), g.encode(CUP), dict(g.W)
tables = [n for n, w in W.items() if n.endswith("weight") and w.ndim == 2 and n != "wpe.weight"]
out = {"tokens": [len(ids), len(two)], "tables": {}, "runs": {}}
OUT = HERE.parent / "data" / "look.json"
DONE = json.loads(OUT.read_text())["runs"] if OUT.exists() else {}
save = lambda: OUT.write_text(json.dumps(out, indent=1))


def centred(w, bits):  # one ruler for the table, zero in the middle, so one value stays unused
    d = np.abs(w).max() / (2 ** (bits - 1) - 1); return np.round(w / d) * d


def whole(w, bits):  # one ruler for the table, from its lowest weight to its highest
    lo = w.min(); d = (w.max() - lo) / (2**bits - 1); return np.round((w - lo) / d) * d + lo


def grouped(w, bits, k=32, axis=0):  # the same, with a ruler for every k weights along an axis. Axis 0: weights of the same weighted sum
    f = (w if axis == 1 else w.T); s = f.shape; f = f.reshape(-1); n = len(f); f = np.pad(f, (0, -n % k), "edge").reshape(-1, k); lo = f.min(1, keepdims=True); d = (f.max(1, keepdims=True) - lo) / (2**bits - 1); d[d == 0] = 1
    f = (np.round((f - lo) / d) * d + lo).ravel()[:n].reshape(s); return f if axis == 1 else f.T


def most(q):  # how many weights sit on the busiest mark
    v, c = np.unique(q, return_counts=True); return int(c.max()), float(v[c.argmax()])


blocks = [n for n in tables if n != "wte.weight"]  # the word table stays as it is, as in the GPTQ paper
for n in blocks: w = W[n]; out["tables"][n] = {"shape": w.shape, "lowest": float(w.min()), "highest": float(w.max()), "on one mark, 16 values": most(whole(w, 4))[0] / w.size}

STAR = "h.3.mlp.c_proj.weight"
w = W[STAR]; q = whole(w, 4); m, at = most(q); off = np.abs(q - at) > 1e-3; r, c = np.nonzero(off); g32 = grouped(w, 4); part = w.T.reshape(-1, 32); gap = np.ptp(part, 1) / 15; crowd = np.array([most(x)[0] for x in g32.T.reshape(-1, 32)])
big = np.argsort(-np.abs(w).ravel())[:60]; place = np.array(np.unravel_index(big, w.shape)).T
out["star"] = {"name": STAR, "weights": int(w.size), "lowest": float(w.min()), "highest": float(w.max()), "smaller than 0.2": float((np.abs(w) < .2).mean()), "gap, one ruler": float((w.max() - w.min()) / 15), "busiest mark": at, "elsewhere": int(off.sum()), "elsewhere, in column 447": int((c == 447).sum()),
               "elsewhere without the giant": int((w.size - 1) - most(whole(np.delete(w.ravel(), big[0]), 4))[0]), "middle gap, one ruler per 32": float(np.median(gap)), "groups": len(part), "groups with over half on one mark": int((crowd > 16).sum()), "of these in column 447": int((crowd > 16).reshape(768, 96)[447].sum()),
               "crowd in the giant's group": int(crowd.reshape(768, 96)[447, place[0][0] // 32]), "largest": [[round(float(w.ravel()[b]), 3), int(a), int(z)] for b, (a, z) in zip(big, place)]}
print(out["star"]); save()
v = np.abs(w).T; v = np.minimum(v, .25) / .25; v = v.reshape(384, 2, 1536, 2).mean((1, 3)); bad = np.argwhere((crowd > 16).reshape(768, 96)); rng = np.random.default_rng(3)
np.savez_compressed(HERE.parent / "data" / "table.npz", picture=(v * 255).astype(np.uint8), elsewhere=np.column_stack([r, c]).astype(np.int16), dark=bad.astype(np.int16), sample=rng.choice(w.ravel(), 6000, False).astype(np.float32), far=np.sort(w.ravel()[np.abs(w).ravel() > .5]).astype(np.float32), group=part[rng.integers(len(part), size=90)].astype(np.float32), giants=part.reshape(768, 96, 32)[447, place[0][0] // 32].astype(np.float32), digits=rng.choice(W["h.5.attn.c_attn.weight"].ravel(), 800, False), digits_range=np.array([W["h.5.attn.c_attn.weight"].min(), W["h.5.attn.c_attn.weight"].max()]))


def run(name, f, which=blocks, wte=None):  # a run that's already in look.json is kept
    if name in DONE: out["runs"][name] = DONE[name]; return save()
    for n in tables: g.W[n] = f(W[n]).astype("f4") if f and n in which else wte(W[n]).astype("f4") if wte and n == "wte.weight" else W[n]
    r = {"surprise": float(g.losses(ids).mean() / np.log(2)), "second text": float(g.losses(two).mean() / np.log(2))}; p = g.gpt2(cup)[-1]; r["cup"] = [[g.decode([j]), float(p[j])] for j in np.argsort(-p)[:5]]
    seq = list(cup)
    for _ in range(12): seq.append(int(g.gpt2(seq)[-1].argmax()))
    r["goes on"] = g.decode(seq[len(cup):]); out["runs"][name] = r; print(name, round(r["surprise"], 2), round(r["second text"], 2), r["cup"][:2], repr(r["goes on"]), flush=True); save()


run("as released", None)
for b in (8, 6, 4): run(f"{2**b} values, one ruler per table", lambda w: whole(w, b))
for b in (4, 3, 2): run(f"{2**b} values, one ruler per 32", lambda w: grouped(w, b))
run("16 values, one ruler per 32, across different sums", lambda w: grouped(w, 4, 32, 1))
run("16 values, one ruler per 32, word table too, cut along each word's row", lambda w: grouped(w, 4), wte=lambda w: grouped(w, 4, 32, 1))
run("16 values, one ruler per 32, word table too, cut down its columns", lambda w: grouped(w, 4), wte=lambda w: grouped(w, 4))
run("16 values, one ruler per table, zero in the middle", lambda w: centred(w, 4))
