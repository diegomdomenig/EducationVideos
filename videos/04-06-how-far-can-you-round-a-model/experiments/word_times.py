"""When each word is heard, for the scenes' cues: python word_times.py   Collects the timings of tools/speak.py into data/word_times.json."""
import json, pathlib
V = pathlib.Path(__file__).resolve().parents[1]; R = V.parents[1] / "media/voice" / V.name
out = {f.stem: {k: v["words"] for k, v in json.loads((R / f"{f.stem}-voxtral/timings.json").read_text()).items()} for f in sorted((V / "scenes").glob("s*.txt"))}
(V / "data/word_times.json").write_text(json.dumps(out))
