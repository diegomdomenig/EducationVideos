"""Turn the dark dip at each scene change into a short dissolve, without rendering again:  .venv/bin/python tools/dissolve.py videos/13-04-painting-with-words [frames=9]
Scenes that fade up from the dark background blink on a bright film. This replaces the first frames of each finished clip
with a blend from the last frame of the clip before to the first fully lit frame. Lengths don't change, so the voice still fits.
Run it after the final clips have arrived and before tools/build.sh. Running it twice does no harm."""
import subprocess as sp, sys, tempfile
from pathlib import Path
import numpy as np
V = Path(sys.argv[1]); N = int(sys.argv[2]) if len(sys.argv) > 2 else 9
M = Path("media") / V.name; W, H = 1920, 1080
clips = [M / f"{s.stem}.mp4" for s in sorted((V / "scenes").glob("s[0-9]*.py"))]
def ff(*a, **k): return sp.run(["ffmpeg", "-v", "error", "-y", *map(str, a)], check=True, **k)
def raw(*a): return np.frombuffer(ff(*a, "-f", "rawvideo", "-pix_fmt", "yuv444p", "-", stdout=sp.PIPE).stdout, np.uint8).reshape(-1, 3, H, W)
for a, b in zip(clips, clips[1:]):
    last = raw("-sseof", "-0.5", "-i", a)[-1].astype(float); lit = raw("-i", b, "-frames:v", N + 1)[N].astype(float)
    u = (np.arange(1, N + 1) / (N + 1)); u = u * u * (3 - 2 * u)
    mix = np.stack([np.rint(last + (lit - last) * x) for x in u]).astype(np.uint8).tobytes()
    out = b.with_name("dissolve_" + b.name)
    ff("-i", b, "-f", "rawvideo", "-pix_fmt", "yuv444p", "-s", f"{W}x{H}", "-r", 30, "-i", "-", "-filter_complex", "[1:v]setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709[m];[0:v][m]overlay=eof_action=pass:format=yuv420[v]", "-map", "[v]", "-map", "0:a?", "-c:a", "copy",
       "-c:v", "libx264", "-preset", "medium", "-crf", 18, "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-video_track_timescale", 15360, out, input=mix)
    out.replace(b); print(b.stem)
