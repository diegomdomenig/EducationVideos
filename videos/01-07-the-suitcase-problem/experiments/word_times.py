"""When each word is spoken, from the voice's timings, for the scenes' cues.   python3 experiments/word_times.py"""
import json, pathlib, re
V = pathlib.Path(__file__).resolve().parents[1]; M = V.parents[1] / "media/voice" / V.name; out = {}
for f in sorted((V / "scenes").glob("s*.txt")):
    t = M / f"{f.stem}-voxtral/timings.json"
    if t.exists(): out[f.stem] = {k: [[re.sub(r"[^a-z0-9%.,]", "", w.lower()).strip(".,"), s] for w, s in v["words"]] for k, v in json.loads(t.read_text()).items()}
(V / "data/word_times.json").write_text(json.dumps(out)); print({k: len(v) for k, v in out.items()})
