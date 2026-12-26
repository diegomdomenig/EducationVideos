"""What the pictures of 1.4 need beyond gpt2.json: the whole spread, names from the tail, and where every sampled token fell on the line.
Writes data/pictures.json.   OPENBLAS_NUM_THREADS=2 python picture_data.py <folder with the GPT-2 weights>"""
from choose import *

START = "The ferret chased the"; out = {}
r = Reader(); z = r.read(encode(START))[-1].astype(float); order = np.argsort(-z); p = softmax(z)[order]; cum = p.cumsum()
ranks = np.unique(np.r_[np.arange(200), np.geomspace(200, 50256, 300).astype(int)])       # enough to redraw the spread at any temperature
out["spread"] = {"ranks": ranks.tolist(), "logits": [round(float(z[order[k]] - z[order[0]]), 4) for k in ranks], "cumulative": [round(float(cum[k]), 5) for k in ranks]}
out["top40"] = [[decode([i]), round(float(q), 5)] for i, q in zip(order[:40], p)]
rng = np.random.default_rng(1); first = int(np.searchsorted(cum, .95)) + 1; out["tail_starts_at_rank"] = first
out["tail_tokens"] = [decode([order[k]]) for k in sorted(rng.integers(first, 50257, 60))]          # drawn evenly from the last five percent
out["middle_tokens"] = [decode([order[k]]) for k in np.geomspace(60, first, 40).astype(int)]
two = softmax(Reader().read(encode("The ferret chased the mouse. The ferret chased the"))[-1].astype(float)); o2 = np.argsort(-two)[:40]
out["second_top40"] = [[decode([i]), round(float(two[i]), 5)] for i in o2]

# The first steps of always taking the top token, with the three tallest bars each time
ids, r = encode(START), Reader(); q = r.read(ids)[-1]; out["greedy_steps"] = []
for _ in range(14):
    s = softmax(q.astype(float)); o = np.argsort(-s)[:4]; out["greedy_steps"].append([[decode([i]), round(float(s[i]), 4)] for i in o]); q = r.read([int(o[0])])[-1]


def drops(seed, length, top_p=None):
    """Write as choose.write does, and note where the ball fell (0 to 1), the token's rank, and where its slice starts and ends on the full line."""
    ids, r, rng, log = encode(START), Reader(), np.random.default_rng(seed), []; q = r.read(ids)[-1]
    for _ in range(length):
        s = softmax(q.astype(float)); o = np.argsort(-s); c = s[o].cumsum(); keep = int(np.searchsorted(c, top_p)) + 1 if top_p else len(c)
        u = rng.random(); k = int(np.searchsorted(c[:keep] / c[keep - 1], u, side="right")); i = int(o[k])
        log.append(dict(token=decode([i]), ball=round(u, 5), rank=k + 1, start=round(float(c[k] - s[i]), 5), end=round(float(c[k]), 5), kept=keep, tail=bool(c[k] - s[i] >= .95))); q = r.read([i])[-1]
    return log


out["drops"] = drops(14, 60); out["drops_top_p"] = drops(13, 45, .9)
saved = json.loads((DATA / "gpt2.json").read_text())["samples"]
assert "".join(d["token"] for d in out["drops"]) == saved["temperature 1"]["text"]; assert saved["top-p 0.9"]["text"].startswith("".join(d["token"] for d in out["drops_top_p"]))
(DATA / "pictures.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
print([(d["token"], d["ball"], d["rank"], d["tail"]) for d in out["drops"]]); print(out["tail_tokens"], out["middle_tokens"], out["top40"], out["second_top40"][:12], out["greedy_steps"]); print([(d["token"], d["kept"]) for d in out["drops_top_p"]])
