"""Collects when each word is heard, from the voice clips' timings, into data/word_times.json."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[3]; here = pathlib.Path(__file__).resolve().parents[1]
out = {f.parent.name.removesuffix("-voxtral"): {k: v["words"] for k, v in json.loads(f.read_text()).items()} for f in sorted((root / "media/voice" / here.name).glob("*-voxtral/timings.json"))}
(here / "data/word_times.json").write_text(json.dumps(out)); print({k: len(v) for k, v in out.items()})
