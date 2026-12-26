"""Check that every word a scene waits for exists in its narration, without rendering:  python experiments/cues.py"""
import json, pathlib, re
here = pathlib.Path(__file__).resolve().parents[1]; W = json.loads((here / "data/word_times.json").read_text())
for f in sorted((here / "scenes").glob("s0*.py")):
    s = f.read_text(); sid = re.search(r'sid = T, "(\w+)"', s).group(1)
    for l, w, _, n in re.findall(r'(?:self\.(?:on|t)|count)\((?:\[[^]]*\], )?"(\w\d)", "([^"]+)"(, (\d+))?', s):
        c = [x for x, _ in W[sid][l]].count(w)
        if c <= int(n or 0): print(f.name, l, w, n, "->", " ".join(x for x, _ in W[sid][l]))
