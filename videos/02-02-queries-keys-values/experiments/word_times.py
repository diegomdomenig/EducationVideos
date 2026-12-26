"""Collects when each word is heard, from the recordings, into data/word_times.json, so that scenes can cue on words anywhere.
    python3 experiments/word_times.py <folder with one voice folder per scene>"""
import json, pathlib, sys
out = {f.parent.name.removesuffix("-voxtral"): {k: v["words"] for k, v in json.loads(f.read_text()).items()} for f in sorted(pathlib.Path(sys.argv[1]).glob("*/timings.json"))}
(pathlib.Path(__file__).resolve().parent.parent / "data/word_times.json").write_text(json.dumps(out)); print(list(out))
