"""Puts the layered recordings where the tools expect them, so that they are mixed and timed like any line of narration.

    python place.py [loudest]        after every tools/speak.py on a scene of this video, before tools/timeline.py and tools/mix.py

1. rounds the exhibit sentence in layers (layers.py). loudest: 1.6 is in the film; 1.2 and 0.9 make the first layer harder to understand
2. copies them into the voice folders as x1.wav, x2.wav, ... and adds them to timings.json in their place
3. saves the same sounds for the picture in data/exhibit.npz, and the times of all words in data/word_times.json
All three settings stay in media/voice/13-02-everything-is-a-token/exhibit-choices/loudest_<setting>/ to listen to.
data/exhibit.npz holds a real recording of the narrator, so git ignores it: it never goes online without permission.
"""
import json, pathlib, shutil, sys
import numpy as np, soundfile as sf
import layers

HERE = pathlib.Path(__file__).resolve().parents[1]; ROOT = HERE.parents[1]; VOICE = ROOT / "media/voice" / HERE.name; OUT = VOICE / "exhibit-choices"
WHERE = dict(s01_line=[("a1", "x1", 1), ("x1", "x2", 1)], s03_layers=[("a1", "x1", 1), ("b1", "x2", 2), ("d1", "x3", 3), ("e1", "x4", 4)], s06_again=[("a1", "x1", 1)])      # after which line, key, how many layers
loudest = float(sys.argv[1]) if len(sys.argv) > 1 else layers.LOUDEST
for l in sorted({loudest, 1.6, 1.2, .9}): layers.main(VOICE / "exhibit-voxtral/q1.wav", OUT / f"loudest_{l}", l)
use = OUT / f"loudest_{loudest}"; words = {}
for f in sorted((HERE / "scenes").glob("s[0-9]*.txt")):
    d = VOICE / f"{f.stem}-voxtral"; t = {k: v for k, v in json.loads((d / "timings.json").read_text()).items() if k[0] != "x"}
    for after, key, n in WHERE.get(f.stem, []):
        shutil.copy(use / f"layer_{n}.wav", d / f"{key}.wav"); new = {}
        for k, v in t.items():
            new[k] = v
            if k == after: new[key] = dict(text=f"[layers 1 to {n}]", seconds=round(sf.info(d / f"{key}.wav").duration, 3), words=[])
        t = new
    (d / "timings.json").write_text(json.dumps(t, indent=1)); words[f.stem] = {k: v["words"] for k, v in t.items()}
(HERE / "data").mkdir(exist_ok=True); (HERE / "data/word_times.json").write_text(json.dumps(words))
waves = [sf.read(use / f"{n}.wav")[0] for n in ("layer_1", "layer_2", "layer_3", "layer_4", "whole")]
np.savez_compressed(HERE / "data/exhibit.npz", waves=np.round(np.array(waves) * 32767).astype(np.int16), loudest=loudest); print("in the film:", use.name, "| words of the exhibit:", json.loads((VOICE / "exhibit-voxtral/timings.json").read_text())["q1"]["words"])
