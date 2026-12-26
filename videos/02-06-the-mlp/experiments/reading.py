"""What five of GPT-2 small's neurons do on 20,480 tokens of Wilkie Collins, The Moonstone (Project Gutenberg eBook 155),
and which of them help it to say "Paris".
    OPENBLAS_NUM_THREADS=2 python reading.py <folder with the GPT-2 weights> <the book as a text file>

Nothing is trained. Writes data/reading.json:
  counts    how often the neuron of the script fires, and after what
  examples  for each neuron, the places where it fires hardest, with the word that really came next
  museums   "The ... is a museum in": the first guesses, the neurons' values at the last word, and the guesses with the
            ten neurons switched off that push " Paris" up most after "The Louvre is a museum in" (from one_neuron.py)
"""
import json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
source = (HERE / "one_neuron.py").read_text().split("# 1. Every MLP")[0]  # its settings and run(), not its results
exec(source)
DATA = HERE.parent / "data"
WATCH = [(12, 1680), (10, 2650), (9, 431), (8, 1932), (1, 1900)]  # block and neuron, counted from one

book = pathlib.Path(sys.argv[2]).read_text(encoding="utf8").replace("\r", "")
book = re.sub(r"\n+", "\n", re.sub(r"(?<!\n)\n(?!\n)", " ", book))
fires, ids = [], []
for k in range(40):  # forty stretches, spread evenly over the book
    c = g.encode(book[50000 + k * 26000:52600 + k * 26000])[:512]
    after = run(c)[2]
    fires.append(np.stack([after[b - 1][:, n - 1] for b, n in WATCH], 1)); ids += c
fires = np.concatenate(fires)
out = {"counts": {}, "examples": {}, "museums": []}

hot = np.where(fires[:, 0] > 3)[0]
lead = lambda j: next((w for w in ("as", "so", "such") if w in [word(i).strip().lower() for i in ids[max(0, j - 8):j]]), "none")
leads = [lead(j) for j in hot]
out["counts"] = {"tokens": len(ids), "above_3": len(hot), "above_0": r((fires[:, 0] > 0).mean()),
                 "after": {w: leads.count(w) for w in ("as", "so", "such", "none")},
                 "next_is_as": int(sum(word(ids[j + 1]) == " as" for j in hot if j + 1 < len(ids)))}
print(out["counts"])
for w, (b, n) in enumerate(WATCH):
    best = np.argsort(-fires[:, w])[:15]
    out["examples"][f"{b}/{n}"] = [[r(fires[j, w], 1), g.decode(ids[max(0, j - 7):j + 1]), g.decode(ids[j + 1:j + 2])] for j in best]
    print(b, n, "share above 1:", r((fires[:, w] > 1).mean(), 4)); [print("  ", e) for e in out["examples"][f"{b}/{n}"]]

ten = [(b - 1, n - 1) for b, n, _, _ in json.loads((DATA / "one_neuron.json").read_text())["fact"]["biggest"][:10]]
for t in ("The Louvre is a museum in", "The British Museum is a museum in", "The Rijksmuseum is a museum in", "The Prado is a museum in"):
    x, _, after = run(g.encode(t))
    p, q = probs(x[-1:])[0], probs(run(g.encode(t), ten)[0][-1:])[0]
    out["museums"].append({"text": t, "top": top(p), "top_without_ten": top(q),
                           "london": [r(z[g.encode(" London")[0]], 4) for z in (p, q)],
                           "fires": {f"{b}/{n}": r(after[b - 1][-1, n - 1], 1) for b, n in WATCH}})
    print(out["museums"][-1])
(DATA / "reading.json").write_text(json.dumps(out, ensure_ascii=False))
