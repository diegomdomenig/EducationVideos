"""When each word is heard, taken from the recordings, for the scenes' cues:   python3 word_times.py"""
import json, pathlib
V = pathlib.Path(__file__).resolve().parents[1]; voice = V.parents[1] / "media/voice" / V.name
(V / "data/word_times.json").write_text(json.dumps({f.parent.name.split("_")[0]: {k: v["words"] for k, v in json.loads(f.read_text()).items()} for f in sorted(voice.glob("*/timings.json"))}))
