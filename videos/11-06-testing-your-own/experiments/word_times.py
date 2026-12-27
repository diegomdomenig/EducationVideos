"""Collect when each word is heard, for the scenes' cues.   python3 experiments/word_times.py   (after tools/speak.py)"""
import json, pathlib
V = pathlib.Path(__file__).resolve().parents[1]; M = V.parents[1] / "media/voice" / V.name
(V / "data/word_times.json").write_text(json.dumps({f.stem: {k: x["words"] for k, x in json.loads((M / f"{f.stem}-voxtral/timings.json").read_text()).items()} for f in sorted((V / "scenes").glob("s*.txt"))}))
