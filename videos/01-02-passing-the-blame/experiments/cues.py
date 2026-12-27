"""Check that every word a scene waits for exists in its narration, without rendering:  python experiments/cues.py"""
import json, pathlib, re
here = pathlib.Path(__file__).resolve().parents[1]; W = json.loads((here / "data/word_times.json").read_text())
for f in sorted((here / "scenes").glob("s0*.py")):
    s = f.read_text(); sid = f.name[:3]
    hits = re.findall(r'(?:self\.(?:on|t))\("(\w\d)", "([^"]+)"(?:, (\d+))?', s) + [(l, w, 0) for l, w in re.findall(r'count\(\[[^]]*\], "(\w\d)", "([^"]+)"', s)]
    for l, w, n in hits:
        c = [x for x, _ in W[sid].get(l, [])].count(w)
        if c <= int(n or 0): print(f.name, l, w, n, "->", " ".join(x for x, _ in W[sid].get(l, [])))
