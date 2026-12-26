"""Set a scene's T and END from the narration's real lengths.

    python tools/timeline.py <scene.py> <voice folder> "a1=.5 b1=.8" <pause after the last line>
Pauses not listed are 0.45 s. The first line's value is its start time.
"""
import json, pathlib, re, sys
scene, voice, gaps, tail = sys.argv[1:]; g = dict((k, float(v)) for k, v in (x.split("=") for x in gaps.split()))
t, out = 0.0, []
for k, v in json.loads((pathlib.Path(voice) / "timings.json").read_text()).items():
    t += g.get(k, .45); out.append(f"{k}={t:.1f}"); t = round(t, 1) + v["seconds"]
s = pathlib.Path(scene).read_text()
s = re.sub(r"^T = dict\(.*?\)", "T = dict(" + ", ".join(out) + ")", s, count=1, flags=re.S | re.M); s = re.sub(r"^END = .*$", f"END = {t + float(tail):.1f}", s, count=1, flags=re.M)
pathlib.Path(scene).write_text(s); print(" ".join(out), f"END={t + float(tail):.1f}")
