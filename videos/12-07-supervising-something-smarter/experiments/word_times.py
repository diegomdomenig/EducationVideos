"""Collect when each word is heard, for the scenes' cues.   ../../.venv/bin/python experiments/word_times.py   (after tools/speak.py)
A line without a recording gets evenly spread, estimated times, so that a draft can be drawn. It is named when this runs, and has to be spoken before the final render.
"""
import json, pathlib
V = pathlib.Path(__file__).resolve().parents[1]; M = V.parents[1] / "media/voice" / V.name; out, lengths = {}, {}


def guess(text, pace=.066, stop=.42):
    t, ws = .05, []
    for w in text.split(): ws.append([w, round(t, 2)]); t += pace * (len(w) + 1) + (stop if w[-1] in ".?!" else .2 if w[-1] in ",;:" else 0)
    return dict(text=text, seconds=round(t, 2), words=ws)


for f in sorted((V / "scenes").glob("s*.txt")):
    lines = [[x.strip() for x in l.split("|", 1)] for l in f.read_text().splitlines() if "|" in l]; got = M / f"{f.stem}-voxtral/timings.json"; got = json.loads(got.read_text()) if got.exists() else {}
    if len(got) < len(lines):          # some paragraphs may be spoken already although the scene isn't complete
        import soundfile as sf
        for k, t in lines:
            if k in got: continue
            p = sorted((M / f"{f.stem}-voxtral/paragraphs").glob(f"{k}_*.wav")); h = p and p[-1].with_suffix(".json"); 
            if p and h.exists(): got[k] = dict(text=t, seconds=round(sf.info(p[-1]).duration, 3), words=[[w, s] for w, s, e in json.loads(h.read_text())])
            else: got[k] = guess(t); print(f"{f.stem} {k}: {'spoken, but not listened to yet' if p else 'NO RECORDING'}, times are estimated")
        got = {k: got[k] for k, _ in lines}
    out[f.stem] = {k: x["words"] for k, x in got.items()}; lengths[f.stem] = {k: x["seconds"] for k, x in got.items()}
(V / "data/word_times.json").write_text(json.dumps(out)); (V / "data/lengths.json").write_text(json.dumps(lengths))
