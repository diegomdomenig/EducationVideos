"""Make the thumbnails from frames of the finished films:  .venv/bin/python tools/thumbnails.py [01-01 05-03 ...]
tools/thumbnails.txt has one line per video:  01-01 | second | crop x0 y0 x1 y1 (0 to 1) | side of the words: L R T B, or a corner TL TR BL BR over the full picture | WORDS / *GOLD WORDS*
Writes thumbnails/<name of the film>.jpg, 1280 x 720."""
import subprocess as sp, sys, io
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.ndimage import gaussian_filter
W, H = 1280, 720; BG = (18, 20, 28); INK, GOLD = (250, 248, 242), (255, 226, 92); OUT = Path("thumbnails"); FONT = "/System/Library/Fonts/Avenir Next.ttc"


def frame(film, t):
    r = sp.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", film, "-frames:v", "1", "-f", "image2pipe", "-c:v", "png", "-"], stdout=sp.PIPE, check=True).stdout
    return Image.open(io.BytesIO(r)).convert("RGB")


def lettering(lines, w, h):
    """The largest size at which the lines fit in w x h."""
    for size in range(190, 30, -2):
        f = ImageFont.truetype(FONT, size, index=8); f_w = max(f.getlength(s) for s, _ in lines); step = size * 1.02
        if f_w <= w and step * len(lines) <= h: return f, size, step, f_w
    raise SystemExit(f"doesn't fit: {lines}")


def make(film, t, crop, side, text):
    im = frame(film, t); a, b, c, d = crop; im = im.crop((round(a * im.width), round(b * im.height), round(c * im.width), round(d * im.height)))
    lines = [(s.strip().replace("*", ""), s.strip()) for s in text.split("/")]; M = 46
    if len(side) == 2:                                       # words over the full picture
        z = max(W / im.width, H / im.height); im = im.resize((round(im.width * z), round(im.height * z)), Image.LANCZOS)
        x = (im.width - W) // 2; y = (im.height - H) // 2; out = im.crop((x, y, x + W, y + H)); box = (W * .62 if side != "BC" and side != "TC" else W - 2 * M, H * .52)
        f, size, step, tw = lettering(lines, *box); th = step * len(lines)
        x = M if side[1] == "L" else W - M - tw if side[1] == "R" else (W - tw) / 2; y = M - size * .12 if side[0] == "T" else H - M - th - size * .16
        m = np.zeros((H, W), np.float32); m[max(0, int(y - 10)):int(y + th + 14), max(0, int(x - 40)):int(x + tw + 40)] = 1; m = gaussian_filter(m, 60) ** .8 * .55
        k = np.asarray(out, np.float32) * (1 - m[..., None]) + np.array(BG, np.float32) * m[..., None]; out = Image.fromarray(k.astype(np.uint8))
    else:                                                    # words beside the picture, which melts into the background
        s = {"L": (.40, 0), "R": (.40, 0), "T": (0, .30), "B": (0, .30)}[side]
        pw, ph = (W * .62 - 20, H - 40) if s[0] else (W - 40, H * .68)
        z = min(pw / im.width, ph / im.height); im = im.resize((round(im.width * z), round(im.height * z)), Image.LANCZOS); iw, ih = im.size
        if s[0]: tw_, th_ = max(W - iw - M - 50, 560), H - 2 * M; px = W - iw - 20 if side == "L" else 20; py = (H - ih) // 2
        else: tw_, th_ = W - 2 * M, H - ih - 50; px = (W - iw) // 2; py = H - ih - 16 if side == "T" else 16
        e = 26; m = np.zeros((ih, iw), np.float32); m[e:-e, e:-e] = 1; m = np.clip(gaussian_filter(np.pad(m, 1), 11)[1:-1, 1:-1], 0, 1)
        yy, xx = np.mgrid[0:H, 0:W]; cx, cy = px + iw / 2, py + ih / 2; g = np.exp(-(((xx - cx) / 620) ** 2 + ((yy - cy) / 400) ** 2)); base = np.array(BG, np.float32) * .8 + g[..., None] * np.array([20, 24, 38], np.float32)
        base[py:py + ih, px:px + iw] = base[py:py + ih, px:px + iw] * (1 - m[..., None]) + np.maximum(np.asarray(im, np.float32), base[py:py + ih, px:px + iw]) * m[..., None]
        out = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)); f, size, step, tw = lettering(lines, tw_, th_); th = step * len(lines)
        x = M if side == "L" else W - M - tw if side == "R" else (W - tw) / 2; y = (H - th) / 2 - size * .1 if s[0] else (8 + (H - ih - 24 - th) / 2 if side == "T" else ih + 10 + (H - ih - 20 - th) / 2) - size * .08
    out = Image.fromarray(np.clip((np.asarray(out, np.float32) - 12) * 1.13 + 12, 0, 255).astype(np.uint8))
    shade = Image.new("L", (W, H), 0); d = ImageDraw.Draw(shade); pos = []
    for i, (s_, col) in enumerate(lines):
        lx = x if (side in "L" or side[-1] == "L") and len(side) <= 2 and side not in "TB" else x + tw - f.getlength(s_) if side[-1] == "R" and len(side) == 2 else x + (tw - f.getlength(s_)) / 2 if side in ("T", "B", "BC", "TC") else x
        pos.append((lx, y + i * step)); d.text(pos[-1], s_, font=f, fill=255, stroke_width=6)
    shade = shade.filter(ImageFilter.GaussianBlur(9)).point(lambda v: min(255, int(v * 1.5))); out.paste(Image.new("RGB", (W, H), (6, 7, 12)), (0, 0), shade); d = ImageDraw.Draw(out)
    for (lx, ly), (_, marked) in zip(pos, lines):
        for n, part in enumerate(marked.split("*")): d.text((lx, ly), part, font=f, fill=GOLD if n % 2 else INK, stroke_width=3, stroke_fill=(8, 9, 14)); lx += f.getlength(part)
    return out


OUT.mkdir(exist_ok=True); films = {f.stem[:5]: f for f in Path("media/finished").glob("*.mp4")}; jobs = []
for l in Path("tools/thumbnails.txt").read_text().splitlines():
    if not l.strip() or l.startswith("#"): continue
    k, t, crop, side, text = (x.strip() for x in l.split("|"))
    if len(sys.argv) > 1 and k not in sys.argv[1:]: continue
    if k not in films: print("no film:", k); continue
    jobs.append((films[k], float(t), [float(v) for v in crop.split()], side, text))
def one(j): make(str(j[0]), *j[1:]).save(OUT / f"{j[0].stem}.jpg", quality=92)
with ThreadPoolExecutor(4) as ex: list(ex.map(one, jobs))
print(len(jobs), "thumbnails")
