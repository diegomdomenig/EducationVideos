"""Collects when each word is heard, from the recordings, into data/word_times.json (the recordings themselves stay out of the repository).
Run from the repository's folder: python3 videos/10-01-reading-is-fast-writing-is-slow/experiments/word_times.py"""
import json, pathlib
here = pathlib.Path(__file__).resolve().parents[1]; voice = here.parents[1] / "media/voice" / here.name; out = {}
for f in sorted((here / "scenes").glob("s*.txt")):
    out[f.stem.split("_")[0]] = {k: [[w.replace("bite", "byte"), at] for w, at in v["words"]] for k, v in json.loads((voice / f"{f.stem}-voxtral" / "timings.json").read_text()).items()}
(here / "data/word_times.json").write_text(json.dumps(out)); print({k: len(v) for k, v in out.items()})
