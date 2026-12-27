"""Cut the last word off the line that is read in scene 10. The voice can't say an unfinished sentence, so scenes/s10_page.txt has it with "tell?",
and this drops that word from the clip.   .venv/bin/python experiments/who_can.py   (after tools/speak.py for scene 10, before word_times.py)"""
import json, pathlib, numpy as np, soundfile as sf
V = pathlib.Path(__file__).resolve().parents[1]; M = V.parents[1] / "media/voice" / V.name / "s10_page-voxtral"; END = 8.055
T = json.loads((M / "timings.json").read_text()); a, sr = sf.read(M / "b1.wav")
if T["b1"]["words"][-1][0].startswith("tell"):
    a = a[:int(END * sr)].copy(); a[-1200:] *= np.linspace(1, 0, 1200) ** .7; sf.write(M / "b1.wav", a, sr); T["b1"]["words"].pop(); T["b1"]["seconds"] = round(len(a) / sr, 3); (M / "timings.json").write_text(json.dumps(T, indent=1))
print(T["b1"]["words"][-1], T["b1"]["seconds"])
