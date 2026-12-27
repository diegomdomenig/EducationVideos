"""Collect when each word is heard, from the voice clips, into data/word_times.json.   python experiments/word_times.py"""
import json, pathlib
V = pathlib.Path(__file__).resolve().parents[1]; out = {}
for f in sorted((V.parents[1] / "media/voice" / V.name).glob("*-voxtral/timings.json")): out[f.parent.name.removesuffix("-voxtral")] = {k: v["words"] for k, v in json.loads(f.read_text()).items()}
(V / "data/word_times.json").write_text(json.dumps(out)); print({k: len(v) for k, v in out.items()})
