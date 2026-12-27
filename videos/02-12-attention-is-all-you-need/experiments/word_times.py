"""Collect when each word is heard, from the recording's timings.json files, into data/word_times.json. The recordings aren't in the repository."""
import json, pathlib
HERE = pathlib.Path(__file__).resolve().parents[1]; V = HERE.parents[1] / "media/voice" / HERE.name
out = {f.parent.name.removesuffix("-voxtral"): {k: v["words"] for k, v in json.loads(f.read_text()).items()} for f in sorted(V.glob("*/timings.json"))}
(HERE / "data/word_times.json").write_text(json.dumps(out)); print(len(out), "scenes")
