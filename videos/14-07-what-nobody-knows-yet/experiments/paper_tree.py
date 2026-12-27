"""The walnut tree of 14.7: one leaf for every arXiv paper that a SCRIPT.md of this series links to.
    python3 experiments/paper_tree.py
A leaf hangs on the bough of the part in which the paper first appears. Papers without an arXiv number (word2vec's rivals,
GPT-2, blog posts, books) aren't counted, so the true number is a little higher. Writes data/paper_tree.json."""
import collections, json, pathlib, re
HERE = pathlib.Path(__file__).resolve().parent.parent
first, uses = {}, collections.Counter()
for f in sorted(HERE.parent.glob("*/SCRIPT.md")):
    if f.parent == HERE: continue
    for i in sorted(set(re.findall(r"arxiv\.org/abs/(\d{4}\.\d{4,5})", f.read_text(), re.I))):
        first.setdefault(i, f.parent.name[:5]); uses[i] += 1
boughs = collections.Counter(v[:2] for v in first.values())
(HERE / "data").mkdir(exist_ok=True)
(HERE / "data/paper_tree.json").write_text(json.dumps({"papers": len(first), "boughs": dict(sorted(boughs.items())), "leaves": [{"arxiv": i, "first": v, "videos": uses[i]} for i, v in sorted(first.items())]}, indent=0))
print(len(first), "papers;", dict(sorted(boughs.items()))); print("in most videos:", uses.most_common(8))
