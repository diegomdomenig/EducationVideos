"""Place narration clips on the scene's timeline: python tools/mix.py <scene.py> <voice folder> <out.wav>"""
import ast, json, pathlib, re, sys, numpy as np, soundfile as sf
src, voice, out = sys.argv[1:]; code = pathlib.Path(src).read_text()
T = {k: float(v) for k, v in re.findall(r"(\w+)=([\d.]+)", re.search(r"^T = dict\((.*?)\)", code, re.S | re.M).group(1))}
end = float(re.search(r"^END = ([\d.]+)", code, re.M).group(1)); a = np.zeros(int(end * 24000)); last = ("", 0)
for k, t in sorted(T.items(), key=lambda x: x[1]):
    c, sr = sf.read(pathlib.Path(voice) / f"{k}.wav"); i = int(t * sr)
    if t < last[1]: sys.exit(f"{k} starts before {last[0]} ends")
    a[i:i + len(c)] += c[:len(a) - i]; last = (k, t + len(c) / sr)
sf.write(out, a / abs(a).max() * .8, 24000); print("ok, last line ends at", round(last[1], 1), "of", end)
