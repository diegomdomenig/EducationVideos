"""Collect when each word is heard, from the voice clips, into data/word_times.json.   python experiments/word_times.py"""
import json, pathlib, sys
V = pathlib.Path(__file__).resolve().parents[1]; R = V.parents[1]; sys.path.insert(0, str(R / "tools"))
from speak import canon
out = {}
for f in sorted((R / "media/voice" / V.name).glob("*-voxtral/timings.json")): out[f.parent.name[:-8]] = {k: [[w, t] for w, t in canon([(a, b) for a, b in v["words"]])] for k, v in json.loads(f.read_text()).items()}
(V / "data/word_times.json").write_text(json.dumps(out)); print({k: len(v) for k, v in out.items()})
