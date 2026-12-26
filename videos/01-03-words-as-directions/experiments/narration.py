"""Cut SCRIPT.md into one narration file per scene, so that the script and the recording can't drift apart.

    python experiments/narration.py            writes scenes/sNN_name.txt  ("id | sentence"; one letter per paragraph)
"""
import pathlib, re

V = pathlib.Path(__file__).resolve().parent.parent
CUTS = [("s01_card", "Here's the counting model"), ("s02_strangers", "In the first video, we patched"), ("s03_places", "What if words could"),
        ("s04a_machine", "First, the machine"), ("s04b_shadow", "We want a high score"), ("s05_tug", "Now, how do the words"),
        ("s06_curve", "Let's scale up"), ("s07_ferret", "So let's ask again"), ("s08a_lists", "Our sky was an"), ("s08b_shadows", "One more warning"), ("s09_limits", "A table of embeddings")]
JOIN = {"s01_card": ["b1 b2 b3", "c1 c2", "e1 e2 e3"], "s02_strangers": ["a2 a3"], "s03_places": ["c2 c3"], "s04b_shadow": ["c1 c2 c3"], "s05_tug": ["e1 e2 e3"], "s08b_shadows": ["e2 e3"]}   # sentences too close together to cut apart cleanly
SAY = {"GPT-2's": "GPT Two's", "GPT-2": "GPT Two", "2003": "two thousand and three", "2011": "twenty eleven"}   # how the voice should read it
body = (V / "SCRIPT.md").read_text().split("\n---\n")[1]; scenes, cuts = {}, list(CUTS); pause = True
for p in (x.strip() for x in body.split("\n\n")):
    if p.startswith("**[pause"): pause = True
    if not p or p[0] in "*#": continue
    if cuts and p.startswith(cuts[0][1]): name = cuts.pop(0)[0]; scenes[name] = []; pause = True
    if pause or len(p.split()) > 7 or not scenes[name]: scenes[name].append([])       # very short paragraphs join the one before
    scenes[name][-1] += re.split(r"(?<=[.?!])\s+(?=[A-Z\"])", p); pause = False
assert not cuts, cuts
for name, paragraphs in scenes.items():
    out = []
    for letter, ss in zip("abcdefghijklmnopqrstuvwxyz", paragraphs):
        for k, s in enumerate(ss):
            for a, b in SAY.items(): s = s.replace(a, b)
            out.append(f"{letter}{k + 1} | {s.rstrip(',') + '...' if s.endswith(',') else s}")
    text = dict(l.split(" | ") for l in out)
    for j in (g.split() for g in JOIN.get(name, [])): text[j[0]] = " ".join(text.pop(k) for k in j)
    out = [f"{k} | {text[k]}" for k in sorted(text)]
    (V / "scenes").mkdir(exist_ok=True); (V / "scenes" / f"{name}.txt").write_text("\n".join(out) + "\n")
print({k: sum(map(len, v)) for k, v in scenes.items()})
