"""Find short dark blinks in a finished film and turn each into a dissolve:  .venv/bin/python tools/unblink.py film.mp4 out.mp4
For brightly painted films whose scenes fade out to, or up from, the dark background. A film that lives on the dark background
doesn't need it: there the same fades look natural. Length and sound don't change. Prints the time of each blink."""
import subprocess as sp, sys
import numpy as np
F, O = sys.argv[1:3]; W, H = 1920, 1080; SIZE = W * H * 3 // 2
r = sp.run(["ffmpeg", "-v", "error", "-i", F, "-an", "-vf", "scale=64:36,format=gray", "-f", "rawvideo", "-"], stdout=sp.PIPE, check=True).stdout
m = np.frombuffer(r, np.uint8).reshape(-1, 36 * 64).mean(1); dark = m < 45; spans = []; i = 0
while i < len(m):
    if not dark[i]: i += 1; continue
    j = i
    while j < len(m) and dark[j]: j += 1
    if j - i <= 12 and i > 12 and j + 12 < len(m) and m[i - 12:i].max() > 85 and m[j:j + 12].max() > 85:
        a, b = i - 1, j                                            # walk out to the last and first fully lit frames
        while a > i - 12 and m[a - 1] > m[a] + .4: a -= 1
        while b < j + 12 and m[b + 1] > m[b] + .4: b += 1
        spans.append((a, b)); print(f"{i / 30 // 60:.0f}:{i / 30 % 60:04.1f}  frames {a} to {b}", flush=True)
    i = j
src = sp.Popen(["ffmpeg", "-v", "error", "-i", F, "-an", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"], stdout=sp.PIPE)
tags = ["-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv"]
dst = sp.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-i", F, "-map", "0:v", "-map", "1:a", "-c:a", "copy",
                "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", *tags, "-movflags", "+faststart", O], stdin=sp.PIPE)
ends = dict(spans); n = 0
def read(): return src.stdout.read(SIZE)
while len(f := read()) == SIZE:
    dst.stdin.write(f)
    if n in ends:
        k = ends[n] - n
        for _ in range(k): g = read()
        p, q = (np.frombuffer(x, np.uint8).astype(np.float32) for x in (f, g))
        for x in range(1, k):
            u = x / k; u = u * u * (3 - 2 * u); dst.stdin.write(np.rint(p + (q - p) * u).astype(np.uint8).tobytes())
        dst.stdin.write(g); n += k
    n += 1
dst.stdin.close(); assert dst.wait() == 0 and src.wait() == 0 and n == len(m), (n, len(m)); print(f"{len(spans)} blinks, {n} frames")
