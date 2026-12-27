"""Collects when each word is heard, from the recordings, for the scenes' cues:  .venv/bin/python videos/03-05-three-papers-and-a-bet/experiments/word_times.py"""
import json, pathlib
here = pathlib.Path(__file__).resolve().parent.parent; voice = here.parents[1] / "media/voice" / here.name
(here / "data/word_times.json").write_text(json.dumps({d.name[:3]: {k: v["words"] for k, v in json.loads((d / "timings.json").read_text()).items()} for d in sorted(voice.glob("s*-voxtral"))}))
