"""Gathers when each word is spoken, for the scenes:  python word_times.py   (reads media/voice/05-03-lora)"""
import json, pathlib
H = pathlib.Path(__file__).resolve(); V = H.parents[3] / "media/voice" / H.parents[1].name
(H.parents[1] / "data/word_times.json").write_text(json.dumps({d.name[:-8]: {k: v["words"] for k, v in json.loads((d / "timings.json").read_text()).items()} for d in sorted(V.glob("*-voxtral"))}))
