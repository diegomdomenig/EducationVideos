"""Numbers that only the pictures of video 2.6 need.
    OPENBLAS_NUM_THREADS=2 python pictures.py <folder with the GPT-2 weights>

Nothing is trained. Writes data/pictures.json and data/lamps.npz:
  walk    the 768 products of the "as" neuron, added up one by one, with the river and the list they come from, for "She waited as / very patiently"
  halfway "The Louvre is a museum in": the pushes of all 36,864 neurons on " Paris", strongest first, and how many it takes
          to supply half of the upward push
  ship    "The ship sank to the bottom of the", block 9: the guesses before and after its MLP, and its strongest pushes on " ocean"
  smooth  the guesses after "looked as smooth" on the page, with and without the "as" neuron
  pour    the list that the "as" neuron pours, 768 numbers
  paris   the guesses after the Louvre sentence, with and without the strongest neuron
  awake   share of block 12's neurons above zero, for each token of the page
  lamps.npz   page: block 12's 3,072 values for every token of the page (0 to 8 as 0 to 255);
              walls: all twelve blocks at the last token of the Louvre, the capital and the ship sentence
"""
import json, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
exec((HERE / "one_neuron.py").read_text().split("# 1. Every MLP")[0])  # its settings, PAGE and run()
byte = lambda a: (np.clip(a, 0, 8) / 8 * 255 + .5).astype(np.uint8)
out = {}


def reads(ids, block):
    """The normalised copy of the last river that this block's MLP reads, and the river itself."""
    keep = {}
    old = g.layer_norm
    def spy(x, name):
        y = old(x, name); keep[name] = (x[-1].copy(), y[-1].copy()); return y
    g.layer_norm = spy; result = run(ids); g.layer_norm = old
    return *keep[f"h.{block}.ln_2"], result


# the running sum of the worked example
out["walk"] = {}
for w in ("as", "very"):
    _, seen, res = reads(g.encode(f"She waited {w} patiently"), B)
    parts = seen * g.W[f"h.{B}.mlp.c_fc.weight"][:, N]
    out["walk"][w], out["walk"]["river_" + w] = r(parts, 4), r(seen, 2); print(w, "sum", parts.sum() + g.W[f"h.{B}.mlp.c_fc.bias"][N], "biggest steps", np.sort(np.abs(parts))[::-1][:8])
out["walk"]["list"], out["walk"]["constant"] = r(g.W[f"h.{B}.mlp.c_fc.weight"][:, N], 3), r(g.W[f"h.{B}.mlp.c_fc.bias"][N])
diff = np.array(out["walk"]["as"]) - np.array(out["walk"]["very"])
print("numbers that make up most of the difference:", np.argsort(-np.abs(diff))[:8], np.sort(-np.abs(diff))[:8])


def pushes(ids, target):
    """Every neuron's direct push on one word, at the last token."""
    x, _, after = run(ids)
    scale, e = np.sqrt(x[-1].var() + 1e-5), g.W["wte.weight"][target] - g.W["wte.weight"].mean(0); rows = []
    for b in range(12):
        M = g.W[f"h.{b}.mlp.c_proj.weight"]; rows.append(after[b][-1] * (((M - M.mean(1, keepdims=True)) * g.W["ln_f.weight"] / scale) @ e))
    return np.stack(rows), after


P, louvre = pushes(g.encode("The Louvre is a museum in"), PARIS)
order = np.argsort(-P, axis=None); s = P.ravel()[order]; up = s[s > 0]; half = int(np.searchsorted(up.cumsum(), up.sum() / 2) + 1)
out["halfway"] = {"neurons": P.size, "pushing_up": len(up), "for_half": half, "where": [int(i) for i in order[:2000]], "share": r(up.cumsum()[:4000] / up.sum(), 4)}
print("halfway", half, "of", len(up), "that push up; the strongest supplies", up[0] / up.sum())

ids = g.encode("The ship sank to the bottom of the"); before, _, (x, sums, ship) = reads(ids, 8)
M = g.W["h.8.mlp.c_proj.weight"]; later = before + ship[8][-1] @ M + g.W["h.8.mlp.c_proj.bias"]
P9, _ = pushes(ids, g.encode(" ocean")[0]); o = np.argsort(-P9[8])[:12]
out["ship"] = {"before": top(probs(before[None])[0]), "after": top(probs(later[None])[0]), "ocean": [[int(n) + 1, r(ship[8][-1, n], 2), r(P9[8, n], 3)] for n in o]}
print(out["ship"])

ids = g.encode(PAGE); at = [word(i) for i in ids].index(" smooth"); out["smooth"] = [top(probs(run(ids, off)[0][at][None])[0]) for off in ((), [(B, N)])]; print(out["smooth"])
_, _, after = run(ids); _, _, capital = run(g.encode("The capital of France is"))
awake = (after[B] > 0).mean(1); out["awake"] = r(awake, 4); print("awake per token: middle", np.median(awake), "average", awake.mean(), "range", awake.min(), awake.max())
np.savez_compressed(HERE.parent / "data" / "lamps.npz", page=byte(after[B]), **{k: np.stack([byte(a[-1]) for a in v]) for k, v in (("louvre", louvre), ("capital", capital), ("ship", ship))})
out["pour"] = r(g.W[f"h.{B}.mlp.c_proj.weight"][N], 3)
strongest = (int(order[0]) // 3072, int(order[0]) % 3072); ids = g.encode("The Louvre is a museum in"); out["paris"] = [top(probs(run(ids, off)[0][-1][None])[0]) for off in ((), [strongest])]; print(strongest, out["paris"])
(HERE.parent / "data" / "pictures.json").write_text(json.dumps(out, ensure_ascii=False))
