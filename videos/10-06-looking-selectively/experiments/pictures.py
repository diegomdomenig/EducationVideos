"""Data for the scenes: python3 experiments/pictures.py   -> data/wall.json (GPT-2's 144 patterns, as measured for 2.4) and data/word_times.json (when each word is heard)."""
import json, pathlib
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[2]
real = json.loads(next(HERE.parents[1].glob("02-04-*/data/real_heads.json")).read_text())
(HERE.parent / "data/wall.json").write_text(json.dumps({"words": [w.strip() for w in real["tokens"]], "heads": [h for b in real["patterns"] for h in b]}, separators=(",", ":")))
heard = {f.name[:3]: {k: [[w, round(s, 2)] for w, s in v["words"]] for k, v in json.loads((f / "timings.json").read_text()).items()} for f in sorted((ROOT / "media/voice" / HERE.parent.name).glob("s*-voxtral"))}
if heard: (HERE.parent / "data/word_times.json").write_text(json.dumps(heard, ensure_ascii=False))
