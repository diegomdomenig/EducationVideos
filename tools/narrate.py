"""Turn a narration file into audio, one clip per line, with timings.

    python tools/narrate.py videos/04-03-the-mirage/scenes/s01_narration.txt

Each non-empty line is "id | text". An optional first line "speed=0.97" sets the pace. Clips and timings.json land in
media/voice/<video>/<file>/. Unchanged lines are reused, so edits are cheap.
"""
import hashlib, json, pathlib, sys
import torch; torch.jit.script = lambda f, *a, **k: f   # gone in torch 2.16; Kokoro only uses it for speed
import numpy as np, soundfile as sf
from kokoro import KPipeline

VOICE, SPEED, SR = "af_heart", 0.92, 24000
src = pathlib.Path(sys.argv[1]).resolve(); root = pathlib.Path(__file__).resolve().parents[1]
out = root / "media" / "voice" / src.parents[1].name / src.stem; out.mkdir(parents=True, exist_ok=True)
index = out / "timings.json"; old = json.loads(index.read_text()) if index.exists() else {}
lines = [l for l in src.read_text().splitlines() if l.strip()]
if lines[0].startswith("speed="): SPEED = float(lines.pop(0).split("=")[1])
pipe, new = None, {}
for line in lines:
    key, text = (x.strip() for x in line.split("|", 1))
    h = hashlib.sha1(f"{VOICE}{SPEED}{text}".encode()).hexdigest()[:10]; f = out / f"{key}.wav"
    if not (old.get(key, {}).get("hash") == h and f.exists()):
        pipe = pipe or KPipeline(lang_code="a", repo_id="hexgrad/Kokoro-82M")
        a = np.concatenate([np.asarray(r.audio) for r in pipe(text, voice=VOICE, speed=SPEED)])
        loud = np.flatnonzero(abs(a) > 0.01); a = a[max(0, loud[0] - 480): loud[-1] + 2400]  # trim silence
        sf.write(f, a, SR)
    new[key] = dict(text=text, hash=h, seconds=round(sf.info(f).duration, 3)); print(f"{key:6s} {new[key]['seconds']:5.2f}s  {text}")
index.write_text(json.dumps(new, indent=1)); print(f"total {sum(v['seconds'] for v in new.values()):.1f}s")
