"""Pieces shared by the scenes of 13.4, painted on the Canvas and Pen of 4.4. Only words outside the pictures are Manim text; words in the sand are painted curves.

    Shore       the beach at low tide, seen from the front: sky, sea, wet sand that mirrors the sky, blowing sand
    Map         the same beach from above, in the numbers of experiments/guidance.py, with 120 painted shells and 4,000 grains
    fox, light  the painting rules: f is the place from left to right, h from bottom to top; f may go past 1
    tray, kite, woman, gull, post, sandword
Gold is the difference between the winds. Paths and shells come from data/paths.npz; everything else is our drawing.
"""
import math, pathlib, sys, types
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools")]


def borrow(folder, file, name):
    """Another video's scene code, unchanged on disk. It looks for its data in our folder."""
    f = HERE.parents[1] / folder / "scenes" / file; m = types.ModuleType(name); m.__file__ = __file__; sys.modules[name] = m; exec(compile(f.read_text(), str(f), "exec"), m.__dict__); return m


borrow("04-04-the-chef-and-the-pantry", "kit.py", "chefkit")
import chefkit
from chefkit import *
C |= {k: rgb(v) for k, v in dict(ink2="#3A241C", sandl="#F3C98C", sand="#C98F58", sandd="#8A5638", cream="#FFF1D2", peach="#FFC993", rose="#EFA08C", mist="#C4D9C2", jade="#5FA38C", jaded="#2F7566", jadel="#A5D3B6", foam2="#FFFAEC", sun="#FFF6D8", shell="#FFFBF0", shelld="#D9BFA4", grain="#FFF6DC", plain="#FFF0CC", rust="#B5442A", rustd="#7E2A1C", trace="#FFC533",
    wood="#9A6B45", woodd="#5E3B26", woodl="#C99A68", brass="#E0B050", brassd="#8A6234", plum="#7C4A74", plumd="#573152", skin="#EFC29A", hair="#5A3326", boot="#F5C12E", bootd="#C08A12", orange="#E9762B", brown="#9C7350", fcream="#FFF0D8", black="#2B1A18", lred="#C9452F", rock="#6E5546", paper="#FBF3E0", teal="#2F8A78", query="#F08A2C").items()}
DARK = "#2E1C16"; GOLDEN = "#FFC533"; PLATE = "#33201A"
sm = lambda a, b, t: float(ease(a, b, t)); mixc = lambda p, q, f: p + (q - p) * float(np.clip(f, 0, 1)); clip1 = lambda x: float(np.clip(x, 0, 1)); S01 = lambda a, b, x: (lambda u: u * u * (3 - 2 * u))(np.clip((x - a) / (b - a), 0, 1))
ILLU, OWN, ROUND = "illustration", "our own calculation", "round numbers, made up"          # tags used in more than one scene


class Sc(chefkit.Sc):
    def swap(self, *ins, keep=(), t=.45):
        self.remove(*[m for m in self.mobjects if isinstance(m, ValueTracker)]); super().swap(*ins, keep=keep, t=t)
    def show(self, canvas, *ins, t=.35):
        """The old words leave first, then the new picture comes over the old one, so that the screen is never empty."""
        ws = [m for m in self.mobjects if not isinstance(m, (Canvas, ValueTracker))]
        if ws: self.drop(*ws, t=.2)
        old = [m for m in self.mobjects if isinstance(m, Canvas)]; self.remove(*[m for m in self.mobjects if isinstance(m, ValueTracker)]); canvas.set_z_index(-4); self.play(canvas.come(t), run_time=t); self.remove(*old); canvas.set_z_index(-5)
        if ins: self.play(*[FadeIn(m) for m in ins], run_time=.25)
    def drop(self, *ms, t=.25): [m.clear_updaters() for m in ms]; self.play(*[FadeOut(m) for m in ms], run_time=t); self.remove(*ms)
    def pop(self, *ms, t=.3): self.play(*[FadeIn(m, scale=.94) for m in ms], run_time=t)
    def go(self, m, t, rate_func=smooth, **k): self.play(*[m.to(a, b) for a, b in k.items()], run_time=t, rate_func=rate_func)
    def hold(self, end, *ms, t=.25):
        """The last picture stays, and the next scene starts by covering it. Only these words leave."""
        self.until(end - t - .05); ms and self.drop(*ms, t=t); self.until(end)


def plate(s, x, y, size=34, color=INK, weight="SEMIBOLD"):
    t = label(s, x, y - .0034 * size, size, color, weight); return VGroup(RoundedRectangle(width=t.width + .46, height=size * .0215 + .16, corner_radius=.12, stroke_width=0, fill_color=PLATE, fill_opacity=.92).move_to([x, y, 0]), t).set_z_index(8)
def foot(s, x, right):
    q = words(s, 25, "#FBEFDD").move_to([x, -3.42, 0], aligned_edge=RIGHT if right else LEFT); return VGroup(RoundedRectangle(width=q.width + .28, height=.48, corner_radius=.09, stroke_width=0, fill_color=PLATE, fill_opacity=.88).move_to(q), q).set_z_index(12)
def src(s): return foot(s, 6.45, True)
def tag(s=ILLU, x=-6.45): return foot(s, x, False)
def tagr(s=ILLU): return foot(s, 6.45, True)          # on the right, where words in the sand fill the left corner
def note(rows, x, y, size=38, gap=.62, color=DARK, weight="SEMIBOLD"):
    """Printed words on a slip of paper, centred."""
    g = VGroup(*[label(s, x, y + ((len(rows) - 1) / 2 - k) * gap - size * .0050, size, color, weight) for k, s in enumerate(rows)]); W = g.width + .8; H = (len(rows) - 1) * gap + size * .0165 + .46
    return VGroup(RoundedRectangle(width=W, height=H, corner_radius=.1, stroke_width=0, fill_color=PLATE, fill_opacity=.35).move_to([x + .07, y - .08, 0]), RoundedRectangle(width=W, height=H, corner_radius=.1, stroke_color="#B98F66", stroke_width=2.4, fill_color="#FBF3E0", fill_opacity=1).move_to([x, y, 0]), g).set_z_index(8)
def card(rows, sizes, y=0., W=None, colors=None):
    """A dark card with a few centred lines: titles and the end card."""
    H = sum(.0225 * s for s in sizes) + .60; g = VGroup(); top = y + H / 2 - .27
    for r, s, c in zip(rows, sizes, colors or [INK] * len(rows)): top -= .0225 * s; g.add(label(r, 0, top + .0055 * s, s, c, "BOLD"))
    return VGroup(RoundedRectangle(width=W or g.width + 1.2, height=H, corner_radius=.22, stroke_width=0, fill_color=PLATE, fill_opacity=.90).move_to([0, y, 0]), g).set_z_index(9)


# ------------------------------------------------------------------ small painting tools
oval = lambda x, y, rx, ry, n=36, a0=0., a1=2 * math.pi: [(x + rx * math.cos(q), y + ry * math.sin(q)) for q in np.linspace(a0, a1, n)]
class At:
    """with At(g, x, y, k, turn) as c: a bare cairo context whose unit is k frame units, y up, middle at (x, y)."""
    def __init__(self, g, x, y, k=1., turn=0., sx=1., sy=1.): self.c = g.c if hasattr(g, "c") else g; self.o = (g.X(x), g.Y(y), k * g.s) if hasattr(g, "c") else (x, y, k); self.q = turn, sx, sy
    def __enter__(self): c = self.c; c.save(); X, Y, s = self.o; c.translate(X, Y); c.rotate(-self.q[0]); c.scale(s * self.q[1], -s * self.q[2]); return c
    def __exit__(self, *_): self.c.restore()
def P_(c, pts, col, a=1.): c.new_path(); [c.line_to(*p) for p in pts]; c.close_path(); c.set_source_rgba(*map(float, np.clip(col, 0, 1)), float(clip1(a))); c.fill()
def L_(c, pts, col, w, a=1.): c.new_path(); [c.line_to(*p) for p in pts]; c.set_line_width(w); c.set_source_rgba(*map(float, np.clip(col, 0, 1)), float(clip1(a))); c.stroke()
def O_(c, x, y, rx, ry, col, a=1., turn=0.): c.save(); c.translate(x, y); c.rotate(turn); c.scale(rx, ry); c.new_path(); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgba(*map(float, np.clip(col, 0, 1)), float(clip1(a))); c.fill()
def B_(c, x0, y0, segs, col, a=1.): c.new_path(); c.move_to(x0, y0); [c.curve_to(*s) for s in segs]; c.close_path(); c.set_source_rgba(*map(float, np.clip(col, 0, 1)), float(clip1(a))); c.fill()


# ------------------------------------------------------------------ the painting rules. Both fill the square from -1 to 1
def fox(c, f, h, plainbg=False):
    """A sitting fox by one rule. f: 0 the leftmost fox, 1 the rightmost: larger ears, stronger orange, wider eyes. h: 0 to 1, the tail and the sun. Past 1 the same rule is simply carried on."""
    e = .30 + .50 * f; over = max(0., f - 1.); fur = mixc(C["brown"], C["orange"], f) if f <= 1 else np.clip(C["orange"] + np.array([.10, -.02, -.17]) * over / .35 * 1.3, 0, 1); deep = fur * (.72 - .55 * min(1, over / .3)); sky0, sky1 = (np.array([1., .93, .76]), np.array([.96, .74, .58])); black = C["black"] * (1 - .8 * min(1, over / .3))
    if over > 0: k = min(1, over / .3); sky0, sky1 = mixc(sky0, np.array([1., .95, .25]), k), mixc(sky1, np.array([1., .45, .10]), k)
    for i in range(24): u = i / 24; c.rectangle(-1.01, 1 - (i + 1) / 12 - .01, 2.02, 1 / 12 + .02); c.set_source_rgb(*map(float, mixc(sky1, sky0, u))); c.fill()
    O_(c, -.62, .72 - .85 * h, .19 + .10 * over, .19 + .10 * over, np.array([1., .98, .86])); P_(c, [(-1.01, -.55), (-.4, -.47), (.3, -.52), (1.01, -.44), (1.01, -1.01), (-1.01, -1.01)], C["jade"] * (.95 - .5 * min(1, over)) if over < .01 else mixc(C["jade"], np.array([.02, .08, .05]), over / .3))
    # tail, body
    lift = -.30 + 1.10 * h; T = [(.30, -.78), (.62, -.80), (.80, -.62 + .30 * lift), (.78, -.25 + .55 * lift), (.66, .02 + .62 * lift)]
    w = (.10, .17, .21, .19, .11); c.set_line_cap(1); [L_(c, [T[i], T[i + 1]], deep if i < 1 else fur * .92, w[i] + w[i + 1]) for i in range(4)]; O_(c, .66, .04 + .62 * lift, .12, .16, C["fcream"], 1, .3)
    B_(c, -.42, -1.01, [(-.50, -.55, -.30, -.25, 0, -.25), (.30, -.25, .50, -.55, .42, -1.01)], deep); B_(c, -.20, -1.01, [(-.24, -.6, -.1, -.45, 0, -.45), (.1, -.45, .24, -.6, .20, -1.01)], C["fcream"])
    # ears, then the face
    for s in (-1, 1): P_(c, [(s * .10, .20), (s * (.34 + .16 * e), .26 + 1.02 * e), (s * .52, .02)], fur); P_(c, [(s * .20, .20), (s * (.345 + .13 * e), .22 + .78 * e), (s * .44, .08)], black, .85)
    B_(c, 0, -.52, [(-.14, -.44, -.34, -.32, -.60, -.10), (-.56, .22, -.30, .32, 0, .32), (.30, .32, .56, .22, .60, -.10), (.34, -.32, .14, -.44, 0, -.52)], fur)
    for s in (-1, 1): B_(c, 0, -.52, [(s * .14, -.44, s * .34, -.32, s * .60, -.10), (s * .42, -.02, s * .22, -.02, s * .10, -.20), (s * .06, -.3, 0, -.3, 0, -.30)], C["fcream"])
    wide = float(S01(.10, .75, f)); r = .085 + .03 * min(f, 1.4)
    for s in (-1, 1):
        if wide < .25: L_(c, [(s * .25 + r * 1.2 * math.cos(q), .02 + r * .6 * math.sin(q)) for q in np.linspace(math.pi, 2 * math.pi, 9)], black, .055)
        else: O_(c, s * .25, .02, r, r * (.35 + .75 * wide), black); O_(c, s * .25 + .03, .02 + r * .35, .028, .028, np.ones(3))
    O_(c, 0, -.47, .095, .072, black)
    if over > 0: [P_(c, [(-.60, -.10), (-.30, -.22), (-.05, -.5), (0, -.52), (-.34, -.32)], black, min(1, over / .3)), P_(c, [(.60, -.10), (.30, -.22), (.05, -.5), (0, -.52), (.34, -.32)], black, min(1, over / .3)), P_(c, [(-.42, -1.01), (-.44, -.6), (-.2, -.5), (-.24, -1.01)], black, min(1, over / .3)), P_(c, [(.42, -1.01), (.44, -.6), (.2, -.5), (.24, -1.01)], black, min(1, over / .3))]


def light(c, f, h):
    """A lighthouse by one rule. f: its height; h: the sun."""
    for i in range(24): u = i / 24; c.rectangle(-1.01, 1 - (i + 1) / 12 - .01, 2.02, 1 / 12 + .02); c.set_source_rgb(*map(float, mixc(np.array([.98, .80, .64]), np.array([1., .95, .82]), u))); c.fill()
    O_(c, .62, .72 - .85 * h, .18, .18, np.array([1., .99, .9])); c.rectangle(-1.01, -1.01, 2.02, .55); c.set_source_rgb(*map(float, C["jade"])); c.fill(); [L_(c, [(x, y), (x + .3, y)], C["jadel"], .05) for x, y in ((-.95, -.62), (.6, -.6), (.68, -.84))]
    B_(c, -.85, -1.01, [(-.7, -.55, -.4, -.50, 0, -.50), (.4, -.50, .7, -.55, .85, -1.01)], C["rock"]); top = .10 + .42 * f; n = 5; X = lambda u: .34 - .13 * u
    for i in range(n): u, v = i / n, (i + 1) / n; y0, y1 = -.55 + (top + .55) * u, -.55 + (top + .55) * v; P_(c, [(-X(u), y0), (X(u), y0), (X(v), y1), (-X(v), y1)], C["lred"] if i % 2 == 0 else C["foam2"])
    P_(c, [(.2, top + .12), (1.01, top + .38), (1.01, top - .10)], np.array([1., .97, .72]), .85); c.rectangle(-.17, top, .34, .25); c.set_source_rgb(1., .88, .45); c.fill(); c.rectangle(-.28, top - .04, .56, .08); c.set_source_rgb(*map(float, C["black"])); c.fill(); P_(c, [(-.24, top + .24), (.24, top + .24), (0, top + .46)], C["lred"] * .8)


def raster(draw, n, z=8):
    """A painting as n x n x 3 squares, row 0 at the top."""
    m = n * z; b = np.zeros((m, m, 4), np.uint8); s = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, m, m); c = cairo.Context(s); c.translate(m / 2, m / 2); c.scale(m / 2, -m / 2); draw(c); s.flush(); return b[..., 2::-1].reshape(n, z, n, z, 3).mean((1, 3)).astype(np.float32) / 255
N40 = 40; FOX40, LIGHT40 = raster(lambda c: fox(c, .80, .75), N40), raster(lambda c: light(c, .8, .25), N40)
_q = np.random.default_rng(7); STATIC = _q.random((3, N40, N40, 3)).astype(np.float32); STATIC = np.clip(.5 + (STATIC - .5) * 1.0, 0, 1) * np.array([1., .86, .74], np.float32) + np.array([0., .02, .02], np.float32)          # sand has no pure blue
def codeof(img, n=20):
    """An odd-looking small code of a picture: averages of small patches, their colours mixed and their contrast raised. A drawing of what such a code looks like, not a real one."""
    k = len(img) // n; a = img.reshape(n, k, n, k, 3).mean((1, 3)); a = (a - a.mean((0, 1))) @ np.array([[1.5, -.9, .3], [-.6, 1.6, -.5], [.7, .6, -1.2]], np.float32); r = np.random.default_rng(5).normal(0, .05, a.shape); q = np.array([.62, .50, .40]) + a * np.array([.75, .55, .30]) + r; return np.clip(q, [.16, .14, .12], [.96, .82, .58]).astype(np.float32)
FOXC, LIGHTC = codeof(FOX40), codeof(LIGHT40)


# ------------------------------------------------------------------ sand, water, sky
_r = np.random.default_rng(1304)
def _tex(s, n=256): a = gaussian_filter(_r.normal(0, 1, (n, n)), s, mode="wrap"); return (a / abs(a).max()).astype(np.float32)
N1, N2, N3 = _tex(14), _tex(5), _tex(1.2)
def tex(n, x, y):
    i, j = np.floor(x).astype(np.int32), np.floor(y).astype(np.int32); u, v = x - i, y - j; a = lambda dj, di: n[(j + dj) & 255, (i + di) & 255]; return (a(0, 0) * (1 - u) + a(0, 1) * u) * (1 - v) + (a(1, 0) * (1 - u) + a(1, 1) * u) * v
_grit = _r.normal(0, 1, (1200, 2200)).astype(np.float32)
def fill(g, img, noise=.014):
    """Puts a small colour image under everything, enlarged, with grains of sand at full size."""
    im = np.asarray(Image.fromarray((np.clip(img, 0, 1) * 255 + .5).astype(np.uint8)).resize((g.w, g.h), Image.BICUBIC), np.float32); im = im + _grit[:g.h, :g.w, None] * noise * 255; g.surf.flush(); g.buf[..., 2::-1] = np.clip(im, 0, 255).astype(np.uint8); g.surf.mark_dirty()


def wetsand(wx, wy, amp, mirror, freq=1., dry=0.):
    """Sand colour, and where the water film lies. (wx, wy): the place on the beach in ripples; amp: 0 where ripples are too far away to see; mirror: the sky colour that the film shows."""
    p = 2 * np.pi * freq * (wy + 1.05 * tex(N1, wx * 13, wy * 5) + .34 * tex(N2, wx * 13, wy * 4)); k = tex(N1, wx * 4 + 90, wy * 4 + 30); q = tex(N2, wx * 5 + 31, wy * 5 + 77); s = np.sin(p); lit = np.cos(p + .4) * amp * (.70 + .5 * q)
    b = np.clip(.50 + .44 * lit + .20 * k + .10 * q, 0, 1)[..., None]; col = np.where(b < .5, C["sandd"] + (C["sand"] - C["sandd"]) * b * 2, C["sand"] + (C["sandl"] - C["sand"]) * (b * 2 - 1))
    film = S01(.30, -.55, s * amp * .85 + .95 * k + .40 * q + .22 + dry); rim = np.exp(-((film - .45) / .22) ** 2) * .30; col = col + (mirror - col) * (film * .80)[..., None]; return col + rim[..., None] * (C["cream"] - col), film


class Shore(Canvas):
    """The beach from the front. hy: the horizon; sx: where the sun stands; blow: how much sand is in the air; dim."""
    base = dict(hy=2.35, sx=3.6, blow=1., dim=0., drift=0., tide=0.)
    def setup(self): self.key = None
    def ground(self, g, v, t):
        h, w = g.h // 3, g.w // 3; X = ((np.arange(w) + .5) / w * W_ - W_ / 2)[None].astype(np.float32); Y = (H_ / 2 - (np.arange(h) + .5) / h * H_)[:, None].astype(np.float32); hy, sx = v["hy"], v["sx"]; key = (h, hy, sx, v["drift"], v["tide"])
        if key != self.key:
            self.key = key; top = H_ / 2 - hy; u = np.clip((Y - hy) / max(top + 1.2, .5), 0, 1); sun = np.hypot((X - sx) * .8, Y - hy - .75); sky = C["peach"] + (C["cream"] - C["peach"]) * S01(0, .5, u)[..., None]; sky = sky + (C["mist"] - sky) * (S01(.45, 1.1, u) * .8)[..., None]; cl = S01(.12, .55, tex(N1, X * 7 + 40, Y * 46) + .3 * tex(N2, X * 9, Y * 60)) * S01(0, .15, u); sky = sky + (np.array([1., .80, .70]) - sky) * (cl * .75)[..., None]
            sky = sky + (C["sun"] - sky) * np.clip(1.0 * np.exp(-(sun / 1.1) ** 2) + S01(.42, .36, sun), 0, 1)[..., None]
            dy = np.maximum(hy - Y, .02); d = (hy + 4) / dy; wx = X * d * .34 + v["drift"]; wy = d * 3.3 + .10 * wx; amp = S01(5.2, 2.2, d); m = dy / (hy + 4); mir = C["peach"] + (C["rose"] - C["peach"]) * S01(.0, .30, m)[..., None]; mir = mir + (C["mist"] - mir) * S01(.35, 1.0, m)[..., None]; col_ = np.exp(-((X - sx * (1 - .1 * m)) / (.6 + 1.5 * m)) ** 2); mir = mir + (C["sun"] - mir) * (col_ * .9)[..., None]
            sand, film = wetsand(wx, wy, amp, mir, 1.0); far = S01(.16, .02, m + .02 * tex(N1, X * 12, 0 * Y + 5))[..., None]; sand = sand + (mir - sand) * (far * .7); self.film = film * (1 - far[..., 0] * .3); self.d, self.m, self.X, self.Y, self.col = d, m, X, Y, col_
            edge = .62 + .06 * np.sin(X * .9) + .03 * np.sin(X * 2.3 + 1) + v["tide"] * (hy + 4.4); self.sea = S01(edge + .02, edge - .02, dy); self.edge = edge; self.dy = dy; self.sand = sand; self.sky = sky; self.land = (Y < hy)
        d, X, Y, m, dy = self.d, self.X, self.Y, self.m, self.dy; tw = tex(N3, X * 13 + 2 * np.sin(t * .4), Y * 34 + t * 1.5); gl = S01(.30, .62, tw) * self.film * (self.col * .9 + .10); sand = self.sand + (C["foam2"] - self.sand) * gl[..., None]
        wave = np.sin(26 * d ** .55 + 1.2 * np.sin(X * .7 / 1) + t * 1.1 + 2 * tex(N1, X * 5, d * 3)); se = C["jade"] + (C["jadel"] - C["jade"]) * (.5 + .5 * wave)[..., None]; se = se + (C["jaded"] - se) * S01(-.5, -1, wave)[..., None] * .5; se = se + (C["sun"] - se) * np.clip(self.col * (.35 + .8 * S01(.2, .6, tw)), 0, .95)[..., None]
        rim = np.exp(-((dy - self.edge - .03 * np.sin(t * .7 + X)) / (.030 + .05 * v["tide"])) ** 2) + .7 * np.exp(-((dy - self.edge * .72 - .04 * np.sin(t * .5 + X * 1.3)) / .022) ** 2) * (np.sin(X * 1.7 + 2) > -.4); a = self.sea[..., None]; out = sand + (se - sand) * a; out = out + (C["foam2"] - out) * np.clip(rim, 0, .95)[..., None]; out = np.where(self.land[..., None], out, self.sky); fill(g, out)
    def draw(self, g, v, t):
        self.ground(g, v, t); self.under(g, v, t); v["blow"] > .01 and blowing(g, t, v["blow"], v["hy"])
        if v["dim"] > .01: g.rect(-7.3, -4.2, 7.3, 4.2, C["ink2"], v["dim"], 0, 0)
        self.over(g, v, t)
    def under(self, g, v, t): pass
    def over(self, g, v, t): pass


BL = _r.random((40, 6)); BI = _r.random((40, 9, 3))
def blowing(g, t, k, hy=2.35, col=None, a=.60, low=-4.):
    """Veils of sand that run over the beach from left to right, each a bundle of fine lines on the same wave."""
    c = g.c; n = int(len(BL) * min(1, .15 + .55 * k)); col = C["foam2"] if col is None else col
    for band, wd in ((0, .014), (1, .022), (2, .034)):
        c.new_path()
        for q, sub in zip(BL[:n], BI):
            y0 = low + (hy - .85 - low) * q[1] ** .75; s = .25 + .75 * (hy - y0) / (hy - low); head = -11 + ((q[0] * 24 + t * (2.6 + 2.4 * q[2]) * s * (.7 + .6 * k)) % 24)
            for u in sub[band::3]:
                x1 = head + 2.4 * s * (u[0] - .5); L = (1.2 + 2.6 * u[2]) * s * (.6 + .5 * k); y = y0 + .55 * s * (u[1] - .5); xs = [x1 - L * (1 - e / 5) for e in range(6)]; pts = [(x, y + .17 * s * math.sin(.75 * x / (.4 + .6 * s) + q[3] * 6 + .5 * t) + .05 * s * math.sin(2.1 * x + q[1] * 5 + .6 * u[1])) for x in xs]
                c.move_to(g.X(pts[0][0]), g.Y(pts[0][1]))
                for (xa, ya), (xb, yb) in zip(pts, pts[1:]): c.curve_to(g.X(xa + (xb - xa) / 3), g.Y(ya + (yb - ya) * .2), g.X(xa + 2 * (xb - xa) / 3), g.Y(ya + (yb - ya) * .8), g.X(xb), g.Y(yb))
        c.set_line_width(wd * g.s); c.set_source_rgba(*map(float, col), float(min(1, a * min(1, k) * (.85 - .2 * band)))); c.stroke()


# ------------------------------------------------------------------ words written in the sand
class Word:
    """Text as painted curves round its middle."""
    def __init__(self, s, size=54, weight="BOLD"):
        m = words("x" + s, size, INK, weight); foot_ = m[0].get_bottom()[1]; m.remove(m[0]); m.shift([-m.get_center()[0], -foot_, 0]); self.s, self.w, self.cap = s, m.width, size * .0100; self.parts = [q.get_subpaths() for q in m.family_members_with_points()]
    def path(self, c):
        c.new_path()
        for q in self.parts:
            for p in q:
                c.move_to(*p[0][:2]); [c.curve_to(*p[i + 1][:2], *p[i + 2][:2], *p[i + 3][:2]) for i in range(0, len(p) - 3, 4)]; c.close_path()
    def draw(self, g, x, y, k=1., col=None, a=1., turn=0.):
        if a > .01:
            with At(g, x, y, k, turn) as c: c.translate(0, -self.cap / 2); self.path(c); c.set_source_rgba(*map(float, C["ink2"] if col is None else col), float(clip1(a))); c.fill()
    def sand(self, g, x, y, k=1., on=1., a=1., turn=0., flat=.80, col=None):
        """A groove in the wet sand. on: how much is written, from left to right. It keeps its water, so it mirrors the bright sky at its lower edge."""
        if a < .01 or on < .005: return
        with At(g, x, y, k, turn, 1., flat) as c:
            c.rectangle(-self.w / 2 - .3, -1.5, (self.w + .6) * on, 3.); c.clip(); c.translate(0, -self.cap / 2); d = .045 / max(k, .4) ** .5
            for dx, dy, q, al, lw in ((d, -d * 1.3, C["foam2"], .75, .07), (-d * .5, d * .8, C["ink2"], .45, .09), (0, 0, C["sandd"] * .62 if col is None else col, 1., .035)): c.save(); c.translate(dx, dy); self.path(c); c.set_source_rgba(*map(float, q), float(al * a)); c.set_line_width(lw); c.fill_preserve(); c.stroke(); c.restore()
AFOX, ALIGHT, FOXW, NOTHING = Word("a fox", 120), Word("a lighthouse", 120), Word("fox", 60), Word("", 60)


# ------------------------------------------------------------------ the tray, the kite
def soft(g, x, y, rx, ry, a=.30, n=5):
    for i in range(n): g.poly(oval(x, y, rx * (1 + .12 * i), ry * (1 + .12 * i), 30), C["ink2"], a / n * 1.5)
GRAIN40 = np.random.default_rng(3).normal(0, .045, (120, 120, 1)).astype(np.float32)
def tray(g, x, y, h, img, a=1., glow=0., gap=.10, plain=False):
    """A shallow wooden box of coloured sand. (x, y): its middle; h: the height of the sand; img: rows x columns x 3."""
    r = h / 2; b = .062 * h + .05
    if a <= .01: return
    for i in range(4): g.rect(x - r - b - .02 * i + .05 * h, y - r - b - .055 * h - .03 * i, x + r + b + .05 * h + .02 * i, y + r + b - .06 * h, C["ink2"], .11 * a, 0, .10)
    if glow > .01: [g.rect(x - r - b - q, y - r - b - q, x + r + b + q, y + r + b + q, C["trace"], .22 * glow * a, .2 * glow, .16) for q in (.16, .10, .05)]
    g.rect(x - r - b, y - r - b, x + r + b, y + r + b, C["wood"], a, 0, .10); g.rect(x - r - b, y + r + b * .45, x + r + b, y + r + b, C["woodl"], .75 * a, 0, .10); g.rect(x - r - b, y - r - b, x + r + b, y - r - b * .55, C["woodd"], .75 * a, 0, .10)
    [g.line([(x - r - b * .8, y + s * (r + b * .5) + e), (x + r + b * .8, y + s * (r + b * .5) + e + .01)], C["woodd"], .010, .35 * a) for s in (-1, 1) for e in (-.03, .035)]; g.rect(x - r - .03, y - r - .03, x + r + .03, y + r + .03, C["woodd"] * .7, a, 0, .03)
    n = len(img); big = n <= 40 and g.s * h > 200
    if big: k = 3; im = np.repeat(np.repeat(img, k, 0), k, 1) * (1 + (GRAIN40[:n * k, :n * k] if n * k <= 120 else 0)); e = np.ones((n * k, n * k, 1), np.float32); e[k - 1::k] *= .84; e[:, ::k] *= .92; e[::k] *= 1.07; im = im * e; g.tiles(im, (x - r, y - r, x + r, y + r), 0., a)
    else: g.tiles(img, (x - r, y - r, x + r, y + r), 0., a)
    g.shade([(x - r, y + r), (x + r, y + r), (x + r, y + r - .06 * h), (x - r, y + r - .06 * h)], x, y + r, x, y + r - .06 * h, C["ink2"], .38 * a, 0)
def flight(k, pic, u): return STATIC[k] + (pic - STATIC[k]) * float(clip1(u))


def sprite(draw, m):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, m, m); c = cairo.Context(s); c.set_line_cap(1); c.set_line_join(1); c.translate(m / 2, m / 2); c.scale(m / 2, -m / 2); draw(c); s.flush(); return s
BIGFOX, BIGLIGHT = sprite(lambda c: fox(c, .80, .75), 900), sprite(lambda c: light(c, .8, .25), 900)
def pasted(c, s, a=1.):
    """A sprite over the square from -1 to 1 of a context whose y points up."""
    m = s.get_width(); c.save(); c.scale(2 / m, -2 / m); c.set_source_surface(s, -m / 2, -m / 2); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint_with_alpha(float(clip1(a))); c.restore()


def kite(g, x, y, k, img, t=0., turn=0., fx=0., fy=0., tail=1., a=1., string=None):
    """A square painted kite. k: half its side; fx, fy: how far it is folded like a paper fan, first sideways, then up and down."""
    if a < .01: return
    if string is not None: q_ = lambda u: (x + (string[0] - x) * u ** 1.5, y - k * .9 + (string[1] - y + k * .9) * u); g.line([q_(u) for u in np.linspace(0, 1, 14)], C["cream"], .03, .9 * a)
    n = 8; cx, cy = 1 - .80 * fx, 1 - .80 * fy
    with At(g, x, y, k, turn) as c:
        if tail > .01:
            T = [(.75 + .55 * u + .10 * math.sin(6 * u - 3 * t) * u, -1.0 - 1.0 * u + .05 * math.sin(4 * u - 2 * t)) for u in np.linspace(0, 1, 16)]; L_(c, T, C["cream"], .02, tail * a)
            for i in (3, 6, 9, 12, 15): q = .4 * math.sin(3 * t + i); P_(c, [(T[i][0] - .10, T[i][1] + .06 + .05 * q), (T[i][0] + .10, T[i][1] - .06 + .05 * q), (T[i][0] + .10, T[i][1] + .06), (T[i][0] - .10, T[i][1] - .06)], C["rust"] if i % 2 else C["brass"], tail * a)
        c.rectangle(-cx * 1.05 + .06, -cy * 1.05 - .08, 2.10 * cx, 2.10 * cy); c.set_source_rgba(*map(float, C["ink2"]), .25 * a); c.fill(); c.rectangle(-cx * 1.05, -cy * 1.05, 2.10 * cx, 2.10 * cy); c.set_source_rgba(*map(float, C["paper"]), float(a)); c.fill(); m = img.get_width()
        c.save(); c.scale(cx, cy); pasted(c, img, a); c.restore()
        for i in range(n):
            s = (1 if i % 2 else -1); w = 2 * cx / n; X0 = -cx + i * w; bil = .10 * math.sin(1.5 * t + i * .8) * (1 - fx)
            if fx > .02 or abs(bil) > .004: sh = .42 * fx * s + bil * .5; c.rectangle(X0, -cy, w, 2 * cy); c.set_source_rgba(*((1, 1, .95) if sh > 0 else (.15, .06, .03)), float(abs(sh) * a)); c.fill()
            if fy > .02: h = 2 * cy / n; c.rectangle(-cx, -cy + i * h, 2 * cx, h); c.set_source_rgba(*((1, 1, .95) if s > 0 else (.15, .06, .03)), float(.36 * fy * a)); c.fill()


# ------------------------------------------------------------------ the people of the beach
def woman(g, x, y, s=1., t=0., look=1., stick=0., walk=0., a=1.):
    """The woman in yellow boots. (x, y): the sand under her; about 3.4 high at s = 1. stick: where its tip is, sideways."""
    soft(g, x, y + .02, .75 * s, .13 * s, .35 * a); b = .02 * math.sin(1.7 * t)
    with At(g, x, y, s, 0, look) as c:
        w = .16 * math.sin(7 * t) * walk
        for q, k in ((-.20, -w), (.22, w)): B_(c, q - .17 + k, 0, [(q - .17 + k, .4, q - .15 + k * .5, .75, q - .15 + k * .4, .85), (q, .88, q + .1, .88, q + .15 + k * .4, .85), (q + .15 + k, .5, q + .12 + k, .22, q + .36 + k, .16), (q + .42 + k, .08, q + .36 + k, 0, q - .17 + k, 0)], C["boot"], a); L_(c, [(q - .15 + k * .5, .80), (q + .15 + k * .5, .80)], C["bootd"], .05, a)
        tip = (1.15 + stick, -.10 + .05 * math.sin(9 * t) * (abs(stick) > .001)); hand = (.74 + .25 * stick, 1.62 + b); L_(c, [(hand[0] - .10, hand[1] + .75), hand, tip], C["woodd"], .075, a); L_(c, [(hand[0] - .10, hand[1] + .75), hand, tip], C["woodl"], .035, a)
        B_(c, -.52, .78, [(-.62, 1.4, -.42, 2.15, -.26, 2.36), (-.1, 2.44, .12, 2.44, .28, 2.36), (.46, 2.1, .60, 1.4, .56, .78), (.2, .70, -.2, .70, -.52, .78)], C["plum"], a); B_(c, -.52, .78, [(-.62, 1.4, -.42, 2.15, -.26, 2.36), (-.36, 1.9, -.30, 1.2, -.20, .73), (-.3, .73, -.4, .75, -.52, .78)], C["plumd"], a); L_(c, [(.03, 2.3), (.05, .74)], C["plumd"], .03, a); [O_(c, .12, q, .035, .035, C["brass"], a) for q in (1.1, 1.45, 1.8)]
        L_(c, [(.22, 2.15), (.42, 1.72 + b), (hand[0] - .03, hand[1])], C["plumd"], .24, a); L_(c, [(.22, 2.15), (.42, 1.72 + b), (hand[0] - .03, hand[1])], C["plum"], .19, a); O_(c, *hand, .10, .10, C["skin"], a)
        blow_ = .10 * math.sin(2.3 * t); B_(c, -.32, 2.75, [(-.7, 2.9, -.85 + blow_, 2.6, -1.02 + blow_, 2.42 + blow_), (-.75, 2.35, -.5, 2.2, -.1, 2.3), (.2, 2.4, .2, 2.6, -.32, 2.75)], C["hair"], a); O_(c, .02, 2.72 + b, .37, .40, C["skin"], a); B_(c, -.37, 2.72 + b, [(-.45, 3.2, .05, 3.28, .26, 3.05), (.1, 3.0, -.05, 2.95, -.12, 2.62), (-.2, 2.45, -.34, 2.5, -.37, 2.72)], C["hair"], a)
        P_(c, [(-.30, 2.42), (.30, 2.40), (.26, 2.24), (-.28, 2.26)], C["brass"], a); L_(c, [(-.26, 2.33), (-.62, 2.20 + blow_)], C["brass"], .13, a); bl = (t * .27) % 1 < .04; [O_(c, e, 2.74 + b, .035, .045 if not bl else .01, C["ink2"], a) for e in (.08, .27)]; L_(c, [(.10 + .13 * math.cos(q), 2.60 + b + .06 * math.sin(q)) for q in np.linspace(3.6, 6.0, 7)], C["rust"], .028, a); O_(c, .06, 2.62 + b, .05, .035, np.array([.93, .60, .50]), .6 * a)


def gull(g, x, y, s=1., t=0., look=1., walk=0., fly_=0., tilt=0., a=1.):
    """A gull with opinions. fly_: 1 with its wings spread."""
    if fly_ < .5: soft(g, x, y, .55 * s, .09 * s, .30 * a)
    with At(g, x, y, s, 0, look) as c:
        w = math.sin(8 * t) * walk; bob = .05 * abs(w)
        if fly_ < .5: [L_(c, [(q, .55 + bob), (q + .10 * k * w, .28), (q + .18 * k * w, .03), (q + .18 * k * w + .16, .0)], C["orange"], .055, a) for q, k in ((-.08, 1), (.12, -1))]
        c.translate(0, bob); f = math.sin(6 * t) if fly_ > .5 else 0
        if fly_ > .5: P_(c, [(-.25, .95), (-.75, 1.55 + .5 * f), (-1.35, 1.75 + .9 * f), (-.70, 1.25 + .3 * f), (.20, .95)], C["shelld"] * .8, a)
        B_(c, -.85, .72, [(-.45, .45, .15, .40, .38, .72), (.52, .95, .50, 1.05, .30, 1.10), (-.05, 1.12, -.45, .98, -.85, .72)], C["shell"], a); B_(c, -1.02, .78, [(-.6, .62, -.2, .62, .10, .80), (.0, 1.05, -.45, 1.02, -1.02, .78)], C["mist"] * .72, a); P_(c, [(-1.12, .82), (-.70, .70), (-.72, .82)], C["ink2"], a)
        hx, hy = .42 + .05 * tilt, 1.24 + .03 * math.sin(3 * t); L_(c, [(.28, .92), (hx, hy)], C["shell"], .30, a); O_(c, hx, hy, .22, .20, C["shell"], a); P_(c, [(hx + .15, hy + .07), (hx + .50, hy - .04 - .06 * tilt), (hx + .46, hy - .10 - .06 * tilt), (hx + .15, hy - .08)], C["query"], a); O_(c, hx + .08, hy + .05, .035, .035, C["ink2"], a); L_(c, [(hx + .0, hy + .13), (hx + .15, hy + .10)], C["ink2"], .022, a)
        if fly_ > .5: P_(c, [(-.35, .98), (-.55, 1.6 + .6 * f), (-1.05, 2.05 + 1.1 * f), (-.30, 1.45 + .4 * f), (.18, 1.0)], C["mist"] * .85, a); P_(c, [(-.72, 1.8 + .85 * f), (-1.05, 2.05 + 1.1 * f), (-.60, 1.66 + .7 * f)], C["ink2"], a)


def gullprint(g, x, y, s=1., turn=0., a=1.):
    with At(g, x, y, s, turn, 1, .85) as c:
        for q in (-.55, 0, .55): e = (.62 * math.sin(q), .62 * math.cos(q)); L_(c, [(.03, -.04), (e[0] + .03, e[1] - .04)], C["foam2"], .10, .6 * a); L_(c, [(0, 0), e], C["sandd"] * .55, .09, a)
        L_(c, [(0, 0), (0, -.18)], C["sandd"] * .55, .09, a)


# ------------------------------------------------------------------ the dial: a driftwood post with four notches and a brass ring
NOTCH = {0: 0., 1: 1., 3: 2., 8: 3.}; DIGITS = {k: Word(k, 74) for k in ("0", "1", "3", "8")}
def notch(s): return float(np.interp(s, (0, 1, 3, 8), (0, 1, 2, 3)))
def post(g, x, y, h, s, a=1., t=0., glow=.5):
    """(x, y): its foot; h: its height; s: the strength where the ring sits."""
    if a < .01: return
    w = .080 * h + .10; g.poly(oval(x + .15, y, 2.1 * w, .32 * w), C["ink2"], .30 * a); up = lambda k: y + h * (.14 + .25 * k)
    L = [(x - w * (.50 + .05 * math.sin(u * 9)), y + h * u) for u in np.linspace(0, 1, 16)]; R_ = [(x + w * (.50 + .05 * math.sin(u * 11 + 1)), y + h * u) for u in np.linspace(1, 0, 16)]; g.poly(L + [(x - .2 * w, y + h * 1.035), (x + .3 * w, y + h * 1.02)] + R_, C["wood"], a); g.poly([(p + .62 * w, q) for p, q in L] + R_, C["woodd"], .55 * a); [g.line([(x + w * e + .02 * math.sin(k * 2 + e * 9), y + h * k / 10) for k in range(1, 10)], C["woodl"], .018, .6 * a) for e in (-.32, -.12, .02)]
    for i, k in enumerate(("0", "1", "3", "8")): Y = up(i); on = clip1(1 - 2.2 * abs(notch(s) - i)); g.line([(x - .55 * w, Y), (x + .55 * w, Y)], C["ink2"], .05, a); g.disc(x + w * 1.55 + .10, Y, .055 * h + .02, mixc(C["paper"], C["trace"], on), a, .12 * on); DIGITS[k].draw(g, x + w * 1.55 + .10, Y, .095 * h ** 1. / 1. * .82 if h < 6 else .5, None, a)
    Y = up(notch(s)); glow > 0 and g.disc(x, Y, .9 * w, C["trace"], .22 * glow * a, .25 * glow); g.poly(oval(x, Y - .02, .82 * w, .30 * w), C["brassd"], a); g.rect(x - .80 * w, Y - .15 * w, x + .80 * w, Y + .20 * w, C["brass"], a, .08, .10); g.rect(x - .72 * w, Y + .05 * w, x + .1 * w, Y + .14 * w, C["cream"], .8 * a, 0, .04)


def bent(g, pts, col, w=.09, a=1., lamp=0.):
    """An arrow along a line of points, with one dark outline round shaft and head."""
    pts = [np.asarray(p, float) for p in pts]; d = pts[-1] - pts[max(0, len(pts) - 3)]; full = sum(math.hypot(*(q - p)) for p, q in zip(pts, pts[1:])); L = math.hypot(*d)
    if full < .06 or L < 1e-6 or a < .01: return
    u = d / L; n = np.array([-u[1], u[0]]); h = min(.55 * full, 3.6 * w); base = pts[-1] - u * h; q = h * .52; ow = .30 * w; body = [p for p in pts[:-1] if (p - base) @ u < 0 or p is pts[0]] + [base + u * .02]
    g.line(body, C["ink2"], w * 1.7, .8 * a); g.poly([pts[-1] + u * ow * 2, base + n * (q + ow * 1.6) - u * ow, base - n * (q + ow * 1.6) - u * ow], C["ink2"], .8 * a); g.line(body, col, w, a, lamp); g.poly([pts[-1], base + n * q, base - n * q], col, a, lamp)
def arrow(g, x0, y0, x1, y1, col, w=.09, a=1., lamp=0.): bent(g, [(x0, y0), (x1, y1)], col, w, a, lamp)
def bar(g, x, y, w, h, a=1., col=None): g.rect(x - w / 2 + .05, y - .04, x + w / 2 + .05, y + h - .04, C["ink2"], .3 * a, 0, .04); g.rect(x - w / 2, y, x + w / 2, y + h, C["foam2"] if col is None else col, a, .06, .04)
NUMW = {ch: Word(ch, 40) for ch in "0123456789%"}
def printed(g, s, x, y, k=1., col=None, a=1.):
    """A printed number inside a painted picture, centred at (x, y)."""
    ws = [NUMW[ch] for ch in s]; W = sum(w.w for w in ws) + .05 * (len(ws) - 1); X = x - W * k / 2
    for w in ws: w.draw(g, X + w.w * k / 2, y, k, col, a); X += (w.w + .05) * k
def shares(g, a, f, x=0., y=-2.02, H=3.25):
    """Two white bars on a dark slip: how many grains lie on foxes, how many on lighthouses. f in percent."""
    if a < .01: return
    g.rect(x - 1.86, y - 1.36, x + 1.86, y + H + .86, C["ink2"], .88 * a, 0, .16)
    for k, (v, s) in enumerate(((f, BIGFOX), (100 - f, BIGLIGHT))):
        X = x - .88 + 1.76 * k; bar(g, X, y, 1.0, max(.03, H * v / 100), a); printed(g, f"{v:.0f}%", X, y + H * v / 100 + .38, 1.12 if v < 99.5 else 1.0, C["foam2"], a)
        with At(g, X, y - .70, .54) as c: O_(c, 0, 0, 1.12, 1.12, C["shell"], a); c.arc(0, 0, 1, 0, 7); c.clip(); pasted(c, s, a)


# ------------------------------------------------------------------ the beach from above
Z = np.load(DATA / "paths.npz"); SHELLS, FOX, SAYS = Z["shells"].astype(float), Z["fox"], Z["says_fox"]; TIMES, FOUR = Z["times"].astype(float), Z["four"]; SX, SY = 2.62, 2.36
FOXF = lambda x: (x - .9) / (2.46 - .9); FOXH = lambda y: (y + 1.15) / 2.3
def _near(p): d = np.hypot((p[:, None, 0] - p[None, :, 0]) * SX, (p[:, None, 1] - p[None, :, 1]) * SY); np.fill_diagonal(d, 9); return d.min(1)
RAD = np.clip(_near(SHELLS) * .62, .25, .37); JIT = np.random.default_rng(2).normal(0, 1, (4000, 2)).astype(np.float32)
def scallop(c, a=1.):
    """A white shell with room for a painting."""
    n = 11; q = [(1.13 + .09 * abs(math.sin(u * n / 2))) for u in np.linspace(0, 2 * math.pi, 89)]; pts = [(k * math.cos(u), k * math.sin(u) - .02) for k, u in zip(q, np.linspace(0, 2 * math.pi, 89))]; P_(c, [(x + .07, y - .13) for x, y in pts], C["ink2"], .34 * a); P_(c, [(-.42, -1.05), (-.52, -1.40), (.52, -1.40), (.42, -1.05)], C["shelld"], a); P_(c, pts, C["shell"], a)
    for u in np.linspace(0, 2 * math.pi, n + 1)[:-1]: L_(c, [(.98 * math.cos(u), .98 * math.sin(u)), (1.15 * math.cos(u), 1.15 * math.sin(u))], C["shelld"], .035, a)
def painted_shell(rule, f, h):
    def go(c): c.scale(.70, .70); scallop(c); c.save(); c.arc(0, 0, .98, 0, 7); c.clip(); c.scale(1.02, 1.02); rule(c, f, h); c.restore(); c.new_path(); c.arc(0, 0, .98, 0, 7); c.set_source_rgba(*map(float, C["woodd"]), .5); c.set_line_width(.04); c.stroke()
    return go
RULE = lambda i: painted_shell(fox, FOXF(SHELLS[i, 0]), FOXH(SHELLS[i, 1])) if FOX[i] else painted_shell(light, clip1((SHELLS[i, 0] + 2.5) / 1.6), FOXH(SHELLS[i, 1]))
SPR = [(sprite(RULE(i), 110), sprite(RULE(i), 420)) for i in range(120)]
def shell(g, i, x, y, r, a=1., spr=None):
    """Shell number i, with its painting r wide from the middle."""
    s = (spr or SPR[i])[1 if r * g.s > 44 else 0]
    with At(g, x, y, r / .70) as c: pasted(c, s, a)


def grains(g, X, Y, size=2.6, a=1., glow=.0, col=None, shadow=.5):
    """All the grains as one image, each with a small shadow. size: pixels of a 1080p frame."""
    X, Y = np.asarray(X, np.float32), np.asarray(Y, np.float32); ok = (abs(X) < 7.3) & (abs(Y) < 4.2); X, Y = X[ok], Y[ok]
    if not len(X) or a < .01: return
    col = C["grain"] if col is None else col; g.surf.flush(); k = g.h / 1080; px, py = g.X(X), g.Y(Y); r = max(size * k, .75); m = int(math.ceil(r)) + 1; bx, by = np.floor(px).astype(int), np.floor(py).astype(int); d = np.zeros(g.w * g.h, np.float32); dk = np.zeros(g.w * g.h, np.float32); off = 1.5 * k + .5
    for dy in range(-m, m + 3):
        for dx in range(-m, m + 3):
            o = (bx + dx >= 0) & (bx + dx < g.w) & (by + dy >= 0) & (by + dy < g.h); at = (by[o] + dy) * g.w + bx[o] + dx; ex, ey = bx[o] + dx + .5 - px[o], by[o] + dy + .5 - py[o]; d += np.bincount(at, np.clip(r + .5 - np.hypot(ex, ey), 0, 1), g.w * g.h).astype(np.float32); dk += np.bincount(at, np.clip(r + 1.0 - np.hypot(ex - off, ey - off), 0, 1), g.w * g.h).astype(np.float32)
    buf = g.buf[..., 2::-1].astype(np.float32) / 255; d = d.reshape(g.h, g.w); dk = np.clip(dk, 0, 1).reshape(g.h, g.w, 1); buf = buf + (C["ink2"] - buf) * dk * shadow * a; heap = np.clip(d - np.roll(d, (max(1, int(3 * k)), max(1, int(2 * k))), (0, 1)), -3, 3)[..., None]; q = np.clip(col * (.90 + .05 * heap), 0, 1); buf = buf + (q - buf) * np.clip(d, 0, 1)[..., None] * a
    g.buf[..., 2::-1] = np.clip(buf * 255 + .5, 0, 255).astype(np.uint8); g.surf.mark_dirty()
def film(kind, t):
    """Where the grains of one flight are at moment t of the trip."""
    p = Z_[kind]; k = float(np.interp(t, TIMES, np.arange(len(TIMES)))); i = min(int(k), len(p) - 2); return p[i] + (p[i + 1] - p[i]) * (k - i)
Z_ = {k: Z[k].astype(np.float32) for k in ("s0", "s1", "s3", "s8", "w3", "w8", "ends")}


class Map(Canvas):
    """cx, cy, z: the camera. shells, wrong: how many shells and wrong labels show (0 to 1). grain: the grains; time: their trip; kind: which flight (a class value or self.kind). blow: plain streaks."""
    base = dict(cx=0., cy=0., z=1., shells=1., wrong=0., grain=0., time=0., blow=.35, dim=0., bars=0., pct=81., heap=1.)
    kind = "s1"; size = 3.7; sea = 8.25
    def setup(self): self.key = None
    def P(self, x, y, v=None): v = v or self; return (np.asarray(x) - v["cx"]) * SX * v["z"], (np.asarray(y) - v["cy"]) * SY * v["z"]
    def ground(self, g, v, t):
        h, w = g.h // 3, g.w // 3; z = v["z"]; key = (h, v["cx"], v["cy"], z)
        if key != self.key:
            self.key = key; X = ((np.arange(w) + .5) / w * W_ - W_ / 2)[None].astype(np.float32); Y = (H_ / 2 - (np.arange(h) + .5) / h * H_)[:, None].astype(np.float32); wx, wy = X / (SX * z) + v["cx"], Y / (SY * z) + v["cy"]; X, Y = X + 0 * Y, Y + 0 * X
            e = np.clip((Y + 4) / 8 + .10 * (X / 7), 0, 1); mir = C["mist"] + (C["rose"] - C["mist"]) * S01(0, .55, e)[..., None]; mir = mir + (C["peach"] - mir) * S01(.5, .95, e)[..., None]; self.sunny = np.exp(-(((X - 4.6) / 3.2) ** 2 + ((Y - 2.6) / 2.4) ** 2)); mir = mir + (C["sun"] - mir) * (self.sunny * .8)[..., None]
            sand, self.film = wetsand(wx * .30, wy * 1.0 + .22 * wx, 1. * .85, mir, 2.4); self.sand = sand * (.86 + .10 * self.sunny[..., None]); still = wetsand(wx * .30, wy * 1.0 + .22 * wx, .22, mir, 2.4)[0]; self.still = (still + (C["sand"] * .80 + C["rose"] * .10 - still) * .45) * (.79 + .08 * self.sunny[..., None]); self.X, self.Y, self.wx, self.wy = X, Y, wx, wy
        tw = tex(N3, self.X * 13 + 2 * np.sin(t * .4), self.Y * 15 + t * 1.3); q = self.calm(v); gl = S01(.32, .62, tw) * self.film * (self.sunny * .8 + .20) * (1 - .8 * q); base = self.sand + (self.still - self.sand) * q; out = base + (C["foam2"] - base) * gl[..., None]
        wob = .035 * np.sin(self.wx * 3 + t * .8) + .02 * np.sin(self.wx * 7.1 - t * .6); dist = np.maximum(self.wy - 1.585 - .05 * np.sin(self.wx * 1.3) - wob * .7, (self.wx - self.sea - .10 * np.sin(self.wy * 2.1 + 1) - 2 * wob - .10 * math.sin(t * .8)) * .9)
        if dist.max() > -.2:
            wave = np.sin(dist * 34 - t * 1.4 + 3 * tex(N1, self.wx * 9, self.wy * 9)); se = C["jade"] + (C["jadel"] - C["jade"]) * (.5 + .5 * wave)[..., None] * .8; a = S01(-.012, .012, dist)[..., None]; out = out + (se - out) * a; out = out + (C["foam2"] - out) * np.clip(np.exp(-(dist / .022) ** 2) + .55 * np.exp(-((dist - .10 - .03 * np.sin(self.wx * 5)) / .016) ** 2), 0, .95)[..., None]; out = out * (1 - .22 * np.exp(-((dist + .07) / .06) ** 2))[..., None]
        fill(g, out)
    def shellrow(self, g, v, t):
        X, Y = self.P(SHELLS[:, 0], SHELLS[:, 1], v); z = v["z"]
        for n, i in enumerate(np.argsort(-SHELLS[:, 1])):
            a = clip1(v["shells"] * 14 - 13 * ((i * 37) % 120) / 120) if v["shells"] < 1 else 1.
            if a < .01 or abs(X[i]) > 8 or abs(Y[i]) > 5: continue
            q = a * (1 + .25 * math.sin(math.pi * a)); shell(g, i, X[i], Y[i], RAD[i] * z ** .85 * q)
        W = np.flatnonzero(SAYS & ~FOX)
        for n, i in enumerate(W):
            a = clip1(v["wrong"] * len(W) - n)
            if a > .01:
                with At(g, X[i] + .06 * z, Y[i] - RAD[i] * z ** .85 * .92 + .5 * (1 - a), .50 * z ** .8, .12 * math.sin(i * 3 + 1.1 * t)) as c: c.rectangle(-.60 + .04, -.27 - .05, 1.2, .54); c.set_source_rgba(.2, .1, .08, .35 * a); c.fill(); c.rectangle(-.60, -.27, 1.2, .54); c.set_source_rgba(*map(float, C["foam2"]), a); c.fill(); FOXW.path_at(c, 0, 0, .75, rgb(WRONG) * .86, a)
    def calm(self, v):
        """How far the ripples are smoothed: whenever grains fly, so that they stand out."""
        return clip1(v["grain"])
    def where(self, v): return film(self.kind, v["time"])
    def spread(self, v): return .050 * v["heap"] * v["time"] ** 6
    def draw(self, g, v, t):
        self.ground(g, v, t); self.under(g, v, t); v["blow"] > .01 and blowing(g, t, v["blow"], 4.9, None, .45, -4.2); self.shellrow(g, v, t)
        if v["dim"] > .01: g.rect(-7.3, -4.2, 7.3, 4.2, C["ink2"], v["dim"], 0, 0)
        self.between(g, v, t)
        if v["grain"] > .01: p = self.where(v); p = p + JIT[:len(p)] * self.spread(v) * [1, 1.1]; X, Y = self.P(p[:, 0], p[:, 1], v); hang = .05 * (1 - v["time"]); grains(g, X + hang * np.sin(t * 1.3 + JIT[:len(p), 0] * 3), Y + hang * np.cos(t * 1.1 + JIT[:len(p), 1] * 3), self.size * v["z"] ** .5, v["grain"])
        self.over(g, v, t)
        if v["bars"] > .01: shares(g, v["bars"], v["pct"])
    def under(self, g, v, t): pass
    def between(self, g, v, t): pass
    def over(self, g, v, t): pass
def _at(self, c, x, y, k, col, a=1.): c.save(); c.translate(x, y - self.cap * k / 2); c.scale(k, k); self.path(c); c.set_source_rgba(*map(float, col), float(clip1(a))); c.fill(); c.restore()
Word.path_at = _at


# ------------------------------------------------------------------ the two winds, for the streamers
def average(x, t, shells):
    l = -((x[:, None] - t * shells[None]) ** 2).sum(-1) / (2 * (1 - t) ** 2); l -= l.max(1, keepdims=True); w = np.exp(l); w /= w.sum(1, keepdims=True); return w @ shells
def winds(x, t): x = np.asarray(x, float); return average(x, t, SHELLS) - x, average(x, t, SHELLS[SAYS]) - x


class Twice(Shore):
    """The same static, once beside each pair of words. Before: one large tray, words, the woman. u: the trip; which: 0 fox, 1 lighthouse; on: how much of the words is written; both: the two finished trays with the static between them; bent: the two paths."""
    base = Shore.base | dict(u=0., which=0., on=1., both=0., bent=0., gull=-9., rise=0., woman=1., tray=1.)
    def over(self, g, v, t):
        q = v["both"]; W, PIC = (AFOX, FOX40) if v["which"] < .5 else (ALIGHT, LIGHT40)
        if q < .99:
            a = 1 - clip1(1.35 * q); W.sand(g, -3.85, -2.75, 1.05 if v["which"] < .5 else .54, v["on"], a); writing = 1. if .01 < v["on"] < .99 else 0.
            tray(g, 2.05, -.72, 5.0, flight(0, PIC, v["u"]), a * v["tray"]); woman(g, -5.3 + (2.6 * v["on"] if writing else 2.6 * (v["on"] > .5)) * .55, -1.75, 1.02, t, 1, .12 * writing * math.sin(5 * t) + .001, 0, a * v["woman"])
        if q > .01:
            a = clip1(1.5 * q - .3) if q < 1 else 1.
            for s, W, PIC, k in ((-1, AFOX, FOX40, .52), (1, ALIGHT, LIGHT40, .43)):
                if v["bent"] > .01: b = clip1(v["bent"]); arrow(g, s * 1.25, .1, s * (1.25 + .95 * b), .1, C["cream"], .13, a)
                tray(g, s * 4.35, .10, 3.35, PIC, a); W.sand(g, s * 4.35, -2.62, k, 1, a)
            tray(g, 0, .10, 1.75, STATIC[0], a)
        if v["gull"] > -8: gull(g, v["gull"], -2.75, 1.05, t, 1, 1. if abs(math.sin(.5)) and v["gull"] < 6.9 else 0)
