"""Copies the moment of every spoken word out of the voice folder into data/word_times.json, for the scenes' cues.   python word_times.py <voice folder> <data folder>"""
import json, pathlib, sys
voice, data = map(pathlib.Path, sys.argv[1:])
out = {f.parent.name.replace("-voxtral", ""): {k: v["words"] for k, v in json.loads(f.read_text()).items()} for f in sorted(voice.glob("*/timings.json"))}
(data / "word_times.json").write_text(json.dumps(out)); print({k: len(v) for k, v in out.items()})
