"""When each word is heard, from the voice's timings, as data/word_times.json, so that scenes can wait for a word."""
import json, pathlib
V = pathlib.Path(__file__).resolve().parents[1]; M = V.parents[1] / "media/voice" / V.name
(V / "data/word_times.json").write_text(json.dumps({d.name.removesuffix("-voxtral"): {k: [[w, t] for w, t, *_ in x["words"]] for k, x in json.loads((d / "timings.json").read_text()).items()} for d in sorted(M.glob("*-voxtral"))}))
