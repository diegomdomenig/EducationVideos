"""The hammer on a cracked stone, ours: a short, dry "tock".   python experiments/knock.py   puts it beside the voice clips as k1.wav of scenes 4 and 9.
It stands in the scene's T like a spoken line, so tools/mix.py places it. The stone made of pages gives no sound at all.
"""
import pathlib
import numpy as np, soundfile as sf
V = pathlib.Path(__file__).resolve().parents[1]; SR = 24000; t = np.arange(int(.22 * SR)) / SR; rng = np.random.default_rng(12)
x = sum(g * np.sin(2 * np.pi * f * t + .3 * k) * np.exp(-r * t) for k, (f, g, r) in enumerate(((310, .9, 42), (735, 1., 60), (1190, .55, 85), (2150, .22, 130)))) + .5 * rng.normal(0, 1, len(t)) * np.exp(-420 * t)
x *= np.clip(t / .0008, 0, 1) * np.clip((.22 - t) / .06, 0, 1); x *= .30 / abs(x).max()
for s in ("s04", "s09"): f = next((V.parents[1] / "media/voice" / V.name).glob(f"{s}_*-voxtral")); sf.write(f / "k1.wav", x, SR)
print("peak .30,", len(t) / SR, "s")
